"""Deterministic acting beats at scene rate. No Blender dependency."""
from math import isfinite, sin, pi
from bisect import bisect_right

# Response delay at 24 fps, brow bias, head follow, chest response, breath period.
PROFILES = {
    'Nella': (4,.14,.82,.75,3.6), 'Oren': (6,-.08,.65,.48,5.1),
    'Ruth': (5,.09,.72,.63,4.6), 'Silas': (3,-.16,.9,.74,3.7),
    'Mae': (3,.24,.86,.69,4.2), 'Amir': (6,-.15,.94,.65,4.1),
    'Coral': (4,.17,.7,.52,4.3), 'Bram': (5,-.07,.68,.93,5.0),
    'Ada': (4,.11,.72,.61,4.7), 'Kito': (2,-.22,1,.91,3.1),
    'Bea': (3,.18,.82,.94,3.8), 'Hari': (5,-.1,.62,.56,4.5),
    'Alba': (3,.12,.96,.76,4.8), 'Tomas': (6,-.12,.67,.53,4.9),
    'Edith': (4,.19,.79,.72,4.4), 'Idris': (3,-.14,.91,.59,3.9),
    'Lin': (2,.17,.98,.84,3.2), 'Dev': (4,-.18,.78,.87,3.5),
    'Iris': (5,.21,.68,.54,4.0), 'Anton': (6,-.11,.63,.87,5.2)
}

# Jaw, press, smile, frown, brow rise, knit, cheek, pitch, lean and lid tension.
INTENTS = {
    'listen':   (.03,0,0,0,.14,0,0, .01,.014,.04),
    'search':   (.06,0,0,0,.27,.14,.05, .026,.026,.08),
    'doubt':    (0,.37,0,.13,.26,.46,.1, -.025,-.012,.19),
    'surprise': (.34,0,0,0,.82,0,0, -.06,-.039,0),
    'hurt':     (.07,.18,0,.41,.19,.46,.07, .074,-.02,.16),
    'regret':   (.03,.24,0,.31,.09,.33,.12, .1,.027,.22),
    'resolve':  (0,.57,0,0,.02,.55,.14, -.035,.032,.14),
    'relief':   (.08,0,.55,0,.11,0,.46, .035,.006,.1),
    'joy':      (.17,0,.78,0,.23,0,.61, -.019,.018,.17),
    'neutral':  (0,0,0,0,0,0,0,0,0,0),
}
MOUTH = ('jawOpen','purse','stretch','press','lipBite','upperLip','lowerLip')
CUES = {
    'A':(0,0,0,.83,0,0,0), 'B':(.12,0,.28,0,0,0,0),
    'C':(.39,0,.22,0,0,0,0), 'D':(.73,0,0,0,0,0,.17),
    'E':(.35,.51,0,0,0,0,0), 'F':(.16,.84,0,0,0,0,0),
    'G':(.07,.09,0,0,.68,0,0), 'H':(.26,0,0,0,0,.12,0),
    'X':(0,0,0,0,0,0,0)
}


def smooth(x):
    x=max(0.,min(1.,x))
    return x*x*(3-2*x)


def cue_track(cues, fps, offset, last):
    """Convert Rhubarb seconds to frame centres. Keep even short bilabial closures."""
    result={}
    end=0
    for c in cues:
        a,b,code=c['start'],c['end'],c['value']
        if not (end<=a<b and isfinite(b) and code in CUES):
            raise ValueError('Invalid or overlapping speech cue')
        end=b
        first=offset+round(a*fps)
        stop=offset+round(b*fps)
        if first>last or stop>last+1:
            raise ValueError('Speech exceeds acting range')
        for f in range(first,max(first+1,stop)):
            if result.get(f)!='A':
                result[f]=code
    if not result:
        return {}
    track={}
    for f in range(min(result),max(result)+1):
        code=result.get(f,'X')
        prev=result.get(f-1,'X')
        nxt=result.get(f+1,'X')
        # A is a full seal and X is actual silence, never smear either.
        w=0 if code in 'AX' else .12
        v=[(1-2*w)*x+w*(y+z) for x,y,z in zip(CUES[code],CUES[prev],CUES[nxt])]
        track[f]=dict(zip(MOUTH,v))
    return track


def score(spec,fps,cues=()):
    name=spec['actor']
    delay,bias,follow,weight,period=PROFILES[name]
    first,last=spec['first'],spec['last']
    beats=spec['beats']
    if not (isfinite(fps) and fps>=24 and type(first) is type(last) is int and last-first>=10 and beats):
        raise ValueError('Need a timed performance and a Studio frame rate')
    starts=[b['frame'] for b in beats]
    if (any(type(f) is not int for f in starts) or starts!=sorted(set(starts))
            or starts[0]<first or starts[-1]>=last):
        raise ValueError('Use ordered unique beat frames inside the shot')
    for b in beats:
        if b['intent'] not in INTENTS or len(b['look'])!=2 or not all(-1<=v<=1 for v in b['look']):
            raise ValueError('Invalid intent or eyeline')
        if not 0<=b.get('strength',1)<=1:
            raise ValueError('Strength outside 0..1')
    locks=spec.get('protect',[])
    if any(not first<=a<=b<=last for a,b in locks):
        raise ValueError('Invalid protected interval')
    blinks=spec.get('blinks',[])
    if any(not first<f<last for f in blinks):
        raise ValueError('Blink outside shot')
    offset=spec.get('speech_first',first)
    if type(offset) is not int or not first<=offset<=last:
        raise ValueError('Bad speech offset')
    speech=cue_track(cues,fps,offset,last)
    scale=24/fps
    # Interrupted beats start where the previous response actually reached.
    channels={}
    def response(key,target,lag,duration):
        start,value,goal=channels.get(key,(0,0.,0.))
        if target!=goal:
            start,value,goal=time,previous.get(key,0.),target
            channels[key]=(start,value,goal)
        current=value+(goal-value)*smooth((time-start-lag)/duration)
        previous[key]=current
        return current
    previous={}
    for f in range(first,last+1):
        time=(f-first)*scale
        index=bisect_right(starts,f)-1
        beat=beats[index] if index>=0 else dict(intent='neutral',look=(0,0))
        intensity=beat.get('strength',1)
        gaze_x,gaze_y=beat['look']
        jaw,press,smile,frown,raise_,knit,cheek,pitch,lean,lid=INTENTS[beat['intent']]
        fast=beat['intent']=='surprise'
        x=response('x',gaze_x,0,2)
        y=response('y',gaze_y,0,2.6)
        turn=response('turn',gaze_x,delay,8)
        nod=response('nod',gaze_y,delay+1,9)
        tilt=response('tilt',pitch*intensity,delay,5 if fast else 11)
        brow=response('rise',raise_*intensity,1,3 if fast else 6)
        strain=response('strain',knit*intensity,2,6)
        tension=response('lid',lid*intensity,1,7)
        blink=max((smooth(((f-b)*scale+2)/2)*smooth((3.5-(f-b)*scale)/3.5)
                   for b in blinks),default=0.)
        close=blink+(1-blink)*tension
        face=dict(blinkL=close,blinkR=close,innerBrow=strain,close=close,irisClose=close,
                  gazeX=max(-1,min(1,x-.58*turn))*(1-close),
                  gazeY=max(-1,min(1,y-.55*nod))*(1-close),shift=0.,
                  strain=strain,lift=brow)
        for side,sg in [('L',1),('R',-1)]:
            side_lag=1.4 if sg*bias<0 else 0
            factor=1+sg*bias
            for label,target,lag,duration in [('smile',smile,4,10),('cheek',cheek,2,9),
                    ('raise',raise_,1,3 if fast else 6),('lower',knit,2,7),
                    ('squint',lid,2,7),('frown',frown,3,8)]:
                key=label+side
                face[key]=response(key,min(1,target*factor*intensity),lag+side_lag,duration)
            face['arch'+side]=face['raise'+side]-.65*face['lower'+side]
        face.update(dict.fromkeys(MOUTH,0.))
        face['jawOpen']=response('jaw',jaw*intensity,2,4 if fast else 7)
        face['press']=response('press',press*intensity,3,6)
        if f in speech:
            face.update(speech[f])
            for key in ('smileL','smileR','frownL','frownR'):
                face[key]*=.28
        guard=min((smooth(max(a-f,f-b,0)*scale/5) for a,b in locks),default=1.)
        breath=sin(2*pi*time/(24*period))*smooth(time/8)
        settle=response('weight',lean*intensity,delay+3,13)
        chest=response('chest',gaze_x,delay+5,13)
        body={
            'Head':(tilt-.086*nod,.033*bias*4*strain,.174*follow*turn),
            'Neck':(.36*tilt-.036*nod,0,.062*follow*turn),
            'Spine2':(guard*weight*(settle+.009*breath),0,guard*.046*chest),
        }
        for side,sg in [('Left',1),('Right',-1)]:
            shrug=response(side,(-lean+.018*raise_)*intensity,delay+(3 if sg*bias>0 else 5),9)
            body[side+'Shoulder']=(0,-sg*guard*weight*(shrug+.012*breath),guard*.013*chest)
        yield f,face,body
