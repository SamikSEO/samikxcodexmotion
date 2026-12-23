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


# Sustained expression remaining after the initial reaction, and time to release.
# Timing is in 24 fps units, irrespective of the working frame rate.
SETTLE = {
    'surprise': (.40, 6, 13), 'hurt': (.80, 10, 18), 'joy': (.76, 15, 22),
    'relief': (.69, 14, 21), 'doubt': (.72, 10, 18), 'regret': (.84, 12, 20),
    'resolve': (.86, 12, 16), 'search': (.78, 10, 14), 'listen': (.85, 9, 15),
}


def pulse(t, rise, fall):
    return smooth(1+t/rise)*smooth(1-t/fall)


def blink_plan(spec, fps):
    if 'blinks' in spec:
        return spec['blinks']
    # Use a change of thought, never a periodic timer or a blink over a reveal.
    frames=[]
    beats=spec['beats']
    for before,after in zip(beats,beats[1:]):
        shift=sum((a-b)**2 for a,b in zip(before['look'],after['look']))
        release=after['intent'] in ('relief','regret') and before['intent']!=after['intent']
        if after['intent']=='surprise' or not (release or shift>.95):
            continue
        f=after['frame']+round(fps/12) if release else after['frame']
        if (f-spec['first']>=fps*.4 and spec['last']-f>=fps*.2
                and (not frames or f-frames[-1]>=fps*1.6)
                and all(abs(b['frame']-f)>fps*.25 for b in beats if b['intent']=='surprise')):
            frames.append(f)
    return frames


def acting_details(spec, f, index, scale, bias, face, speaking):
    # Release gradually into the next beat, even when interrupted mid-reaction.
    beats=spec['beats']
    release=0.
    for i in range(index,-1,-1):
        if i<index and (f-beats[i+1]['frame'])*scale>=5:
            break
        b=beats[i]
        floor,hold,duration=SETTLE.get(b['intent'],(1,0,1))
        elapsed=(f-b['frame'])*scale
        tail=1 if i==index else 1-smooth((f-beats[i+1]['frame'])*scale/5)
        release+=(1-floor)*smooth((elapsed-hold)/duration)*tail
    # Word emphasis belongs to the upper face, not to the phoneme channels.
    accents=spec.get('accents',[])
    emphasis=max((pulse((f-a)*scale+1,3,6) for a in accents),default=0.)
    focus=max((pulse((f-a)*scale-1,2,5) for a in accents),default=0.)
    for side,sign in [('L',1),('R',-1)]:
        amplitude=1+sign*bias
        face['raise'+side]=min(1,face['raise'+side]*(1-release)+.13*amplitude*emphasis)
        face['lower'+side]*=1-.6*release
        face['arch'+side]=face['raise'+side]-.65*face['lower'+side]
        face['cheek'+side]*=1-.85*release
        face['smile'+side]*=1-.75*release
        face['frown'+side]*=1-.5*release
        face['squint'+side]=min(1,face['squint'+side]*(1-.6*release)
                              +.12*face['cheek'+side]+.045*amplitude*focus)
    for key in ('innerBrow','strain','lift'):
        face[key]*=1-.6*release
    if not speaking:
        face['jawOpen']*=1-release
        face['press']*=1-.5*release
    # Let the lids follow downward focus. A full blink remains a complete seal.
    follow=.12*max(0.,-face['gazeY'])
    for key in ('blinkL','blinkR','close','irisClose'):
        face[key]+=(1-face[key])*follow
    for key in ('gazeX','gazeY'):
        face[key]*=1-follow
    # A directed glance leaves the head and torso on the main target.
    for glance in spec.get('glances',[]):
        t=(f-glance['frame'])*scale
        hold=glance.get('hold',.16)*24
        mix=smooth(t/2)*smooth((hold+5-t)/3)
        if mix:
            for key,delta in zip(('gazeX','gazeY'),glance['delta']):
                visible=1-face['irisClose']
                face[key]=max(-visible,min(visible,face[key]+visible*delta*mix))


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
    natural=spec.get('acting_style','natural')=='natural'
    if spec.get('acting_style','natural') not in ('natural','legacy'):
        raise ValueError('Unknown acting style')
    blinks=blink_plan(spec,fps) if natural else spec.get('blinks',[])
    accents=spec.get('accents',[])
    if any(type(a) is not int or not first<=a<=last for a in accents):
        raise ValueError('Accent outside the shot')
    end=first
    for glance in spec.get('glances',[]):
        start=glance['frame']
        if (type(start) is not int or not end<=start<last or len(glance['delta'])!=2
                or not all(-.6<=v<=.6 for v in glance['delta'])
                or not .05<=glance.get('hold',.16)<=.8):
            raise ValueError('Invalid or overlapping glance')
        end=start+(glance.get('hold',.16)+5/24)*fps
        if end>last:
            raise ValueError('Glance must settle before cut')
    if any(type(f) is not int or not first<f<last for f in blinks):
        raise ValueError('Blink outside shot')
    offset=spec.get('speech_first',first)
    if type(offset) is not int or not first<=offset<=last:
        raise ValueError('Bad speech offset')
    speech=cue_track(cues,fps,offset,last)
    speech_bounds=(min(speech),max(speech)) if speech else ()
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
        reopen=3.5+1.4*bias if natural else 3.5
        blink=max((smooth(((f-b)*scale+2)/2)*smooth((reopen-(f-b)*scale)/reopen)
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
        if natural:
            acting_details(spec,f,index,scale,bias,face,f in speech)
            # Ease the mouth corners into speech without altering the seven voice controls.
            if speech and f not in speech:
                gap=min(abs(f-edge) for edge in speech_bounds)*scale
                if gap<4:
                    for key in ('smileL','smileR','frownL','frownR'):
                        face[key]*=.28+.72*smooth(gap/4)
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
