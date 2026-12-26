"""Studio's local film delivery gate. No downloads, renders or inferred approvals."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
import tempfile
from fractions import Fraction

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
AREAS=('identity','anatomy','expressions','hair_cloth','body_motion','contact','camera',
       'lighting_ink','continuity','audio_lips','reference_match','flag_resolution')
INDEX='c88ff9244fbc5c492845d20eaf092bb10108252f6e80c427da2ea72e2752a9c9'


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):
            h.update(b)
    return h.hexdigest()


def fingerprint(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,allow_nan=False).encode()).hexdigest()


def run(cmd):
    return sp.run(cmd,check=True,stdout=sp.PIPE,stderr=sp.STDOUT,
                  text=True,encoding='utf8',errors='replace').stdout


def setup():
    import cinematic, portraits, production_setup
    index=portraits.ROOT/'index.json'
    need(hashlib.sha256(index.read_bytes().replace(b'\r\n',b'\n')).hexdigest()==INDEX,
         'Portrait catalogue differs from approved version')
    need(len(portraits.CAST)==20 and 'Mae' in portraits.CAST,'Incomplete Portrait set')
    for name in portraits.CAST:
        portraits.verified(name)
    cinematic.portable()
    pack=production_setup.PACK
    registry=json.loads((pack/'index.json').read_bytes())
    for name in ('samikcodex',*production_setup.CORE,*production_setup.SOUND):
        production_setup.payload(name,registry)
    return {'edition':'Studio','actors':20,'Mae':portraits.CAST['Mae']['sha256'],
            'status':'ASSETS VERIFIED ONLY'}


def tools():
    from production_setup import locate
    import cv2, numpy
    paths={}
    versions={}
    for key in ('blender','ffmpeg','ffprobe'):
        exe=os.getenv('BLENDER_EXE') if key=='blender' else None
        paths[key]=exe or locate(key)
        need(paths[key],'Missing '+key)
        version=run([paths[key],'--version' if key=='blender' else '-version']).splitlines()[0]
        versions[key]=version
    version=re.search(r'Blender (\d+)\.(\d+)\.(\d+)',versions['blender'])
    need(version and tuple(map(int,version.groups()))>=(5,3,1),'Use Blender 5.3.1 or newer with rig checks')
    versions.update(cv2=cv2.__version__,numpy=numpy.__version__)
    return paths,versions


def meaningful(value):
    return isinstance(value,str) and len(value.strip())>=12 and value.strip().lower() not in (
        'not applicable','not reviewed','to be decided','not available')


def validate(j):
    need(j['edition']=='Studio','Studio required for production')
    for k in ('width','height','fps','frames'):
        need(type(j[k]) is int and j[k]>0,'Invalid '+k)
    need(min(j['width'],j['height'])>=1080 and max(j['width'],j['height'])>=1920 and j['fps']>=24,
         'Below Studio resolution or frame rate')
    if 'ink_queue' in j:
        need(type(j['ink_queue']) is bool,'ink_queue must be boolean')
    if j.get('ink_queue'):
        need(all(name in j.get('dependencies',[]) for name in ('render_scene.py','ink.dll','images.json')),
             'Pin ink queue renderer, library and seed metadata')
    need(type(j['audio']) is bool and meaningful(j['brief']),'Declare the actual brief and audio requirement')
    need(isinstance(j['shots'],list) and j['shots'],'Empty shot list')
    cursor=1
    for st in j['shots']:
        start,end=st['first'],st['last']
        need(type(start) is type(end) is int and start==cursor and end>start,'Check shot ranges (minimum two frames)')
        cursor=end+1
        need(math.isfinite(st['ref_time']) and st['ref_time']>=0,'Invalid reference offset')
        need(isinstance(st['actors'],list) and isinstance(st['holds'],list),'Declare actors and holds')
        if not st['actors']:
            need(meaningful(st.get('no_actors')),'Explain unoccupied shots')
        if not st['holds']:
            need(meaningful(st.get('no_holds')),'Explain absence of contact')
        for a in st['actors']:
            need(a['rig'] and a['face'] and type(a['acting']) is bool and type(a['speaking']) is bool,'Actor mapping')
            need(isinstance(a['controls'],list) and a['controls'],'Face key names required')
            if not a['acting']:
                need(meaningful(a.get('still_reason')),'Explain static expression')
            need(not a['speaking'] or (a['acting'] and j['audio']),'Dialogue requires acting and audio')
        for h in st['holds']:
            need(type(h['first']) is type(h['last']) is int and start<=h['first']<=h['last']<=end,
                 'Hold outside shot')
            need(h['mesh'] and h['prop'] and isinstance(h['groups'],list) and h['groups'],'Hold lacks pads')
    from dialogue_check import lines
    list(lines(j))
    need(cursor==j['frames']+1,'Shot plan does not cover entire timeline')


def probe(movie,j,paths):
    meta=json.loads(run([paths['ffprobe'],'-v','error','-show_streams','-of','json',movie]))
    v,=[stream for stream in meta['streams'] if stream['codec_type']=='video']
    need((v['width'],v['height'])==(j['width'],j['height']),'Delivery raster mismatch')
    need(v.get('sample_aspect_ratio','1:1') in ('1:1','N/A') and
         not any(item.get('rotation',0) for item in v.get('side_data_list',[])),'Unexpected rotation or stretch')
    need(Fraction(v['avg_frame_rate'])==j['fps'],'Delivery rate mismatch')
    frames=json.loads(run([paths['ffprobe'],'-v','error','-select_streams','v:0',
        '-show_frames','-show_entries','frame=best_effort_timestamp_time,width,height','-of','json',movie]))['frames']
    need(len(frames)==j['frames'],'Decoded frame count differs from brief')
    for i,f in enumerate(frames):
        need(abs(float(f['best_effort_timestamp_time'])-i/j['fps'])<.001 and
             (f['width'],f['height'])==(j['width'],j['height']),f'Bad timing or resolution at {i+1}')
    streams=[a for a in meta['streams'] if a['codec_type']=='audio']
    need(bool(streams)==j['audio'],'Audio presence differs from brief')
    for a in streams:
        need(abs(float(a['duration'])-j['frames']/j['fps'])<.1 and
             abs(float(a.get('start_time',0)))<.1,'Audio timing mismatch')
    run([paths['ffmpeg'],'-v','error','-xerror','-i',movie,'-map','0:v','-map','0:a?','-f','null','-'])
    if streams:
        peaks=run([paths['ffmpeg'],'-hide_banner','-nostats','-i',movie,'-vn','-af','volumedetect','-f','null','-'])
        db=re.search(r'max_volume: (-?[\d.]+) dB',peaks)
        need(db and float(db[1])>-90,'Audio track is effectively silent')


def review(report,notes):
    need(notes['fingerprint']==fingerprint(report),'Outdated review. Reinspect current inputs.')
    need(isinstance(notes.get('reviewer'),str) and len(notes['reviewer'].strip())>=2,
         'Identify reviewer')
    need(notes['decision']=='PASS' and notes['unresolved']==[],'Review missing or unresolved issues')
    need(len(notes['shots'])==len(report['shots']),'Incomplete shot reviews')
    for row,shot in zip(notes['shots'],report['shots']):
        need(row['first']==shot['first'] and row['decision']=='PASS','Shot missing or held')
        need(all(meaningful(row.get(k)) for k in AREAS),'Missing shot-specific observations')
        need(len({row[k].strip().casefold() for k in AREAS})==len(AREAS),'Duplicated review boilerplate')
        need(row['reviewed_flags']==shot['flags'],'Resolve all flagged frames')


def evaluate(job,preflight=False):
    from reference_motion import compare
    from render_schedule import schedule,available_ram
    import cv2
    j=json.loads(job.read_text('utf-8-sig'))
    validate(j)
    def local(path):
        return (job.parent/path).resolve(strict=True)
    assets=setup()
    paths,versions=tools()
    import dialogue_check
    speech=any(dialogue_check.lines(j))
    if speech:
        recognizer=dialogue_check.locate()
        versions['rhubarb_sha256']=digest(recognizer)
    scene=local(j['scene'])
    need(scene.suffix.lower()=='.blend','Native Blender scene required')
    inputs={'scene':scene}
    for i,path in enumerate(j.get('dependencies',[])):
        inputs['dependency'+str(i)]=local(path)
    for i,shot in enumerate(j['shots']):
        inputs[str(i)]=local(shot['reference'])
        if preflight:
            cap=cv2.VideoCapture(str(inputs[str(i)]))
            try:
                fps=cap.get(cv2.CAP_PROP_FPS)
                seconds=(shot['last']-shot['first']+1)/j['fps']
                count=int(seconds*min(fps,j['fps']))
                need(cap.isOpened() and fps>0 and count>=2,'Invalid or too short reference interval')
                begin=round(shot['ref_time']*fps)
                final=round((shot['ref_time']+(count-1)/min(fps,j['fps']))*fps)
                need(final<cap.get(cv2.CAP_PROP_FRAME_COUNT),'Reference interval too short')
                for n in (begin,final):
                    cap.set(cv2.CAP_PROP_POS_FRAMES,n)
                    need(cap.read()[0],'Reference frame unavailable')
            finally:
                cap.release()
    if not preflight:
        inputs['candidate']=local(j['candidate'])
    else:
        ram=available_ram()
        need(ram is not None,'Unable to measure available RAM')
        plan=schedule(1,j['frames'],os.cpu_count() or 1,ram,shutil.disk_usage(job.parent).free,
                      j['width'],j['height'],j['fps'])
        need(not plan['holds'],f"{plan['holds']} Available RAM {ram/2**30:.2f} GiB (minimum 2 GiB), "
             f"free storage {plan['free_bytes']/2**30:.2f} GiB (required {plan['required_bytes']/2**30:.2f} GiB). "
             "No render started. Recheck later without reducing quality.")
    hashes={k:digest(p) for k,p in inputs.items()}
    if not preflight:
        need(all(hashes[str(i)]!=hashes['candidate'] for i in range(len(j['shots']))),
             'Candidate cannot be its own benchmark')
    with tempfile.TemporaryDirectory() as tmp:
        temp=Path(tmp)
        run([paths['blender'],'-b','--factory-startup','--disable-autoexec','--python-exit-code','1',
             '-P',HERE/'portrait_check.py','--','Mae'])
        measured=temp/'scene.json'
        run([paths['blender'],'-b','--factory-startup','--disable-autoexec',scene,'--python-exit-code','1',
             '-P',HERE/'studio_scene.py','--',job,measured])
        result=json.loads(measured.read_text('utf8'))
        need(len(result)==len(j['shots']),'Missing Blender evaluation')
        if not preflight:
            movie=inputs['candidate']
            probe(movie,j,paths)
            for i,(st,row) in enumerate(zip(j['shots'],result)):
                secs=(st['last']-st['first']+1)/j['fps']
                comp=compare(inputs[str(i)],movie,temp/f'{i}.json',st['ref_time'],
                             (st['first']-1)/j['fps'],secs,st.get('roi',(0,0,1,1)))
                row['flags']=[st['first']+round(t*j['fps']) for t in comp['review_seconds']]
                row['peak_motion_lag_s']=round(comp['peak_motion_lag_s'],5)
                row['motion_samples']=len(comp['samples_reference_then_candidate'])
                if any(a['acting'] for a in st['actors']):
                    need(max(pair[1][0] for pair in comp['samples_reference_then_candidate'])>.01,
                         f"No detectable motion in acting shot {st['first']}")
                need(max(pair[1][2] for pair in comp['samples_reference_then_candidate'])>1,
                     'Blank or near-uniform shot')
        if speech:
            dialogue_check.audit(j,job.parent,result,paths['ffmpeg'],recognizer,inputs.get('candidate'))
            need(digest(recognizer)==versions['rhubarb_sha256'],'Speech recognizer changed')
        need(hashes=={k:digest(p) for k,p in inputs.items()} and j==json.loads(job.read_text('utf-8-sig')),
             'Inputs changed during checks')
    return dict(job=j,inputs=hashes,tools=versions,assets=assets,shots=result,
                policy={k:digest(HERE/k) for k in ('studio_gate.py','studio_scene.py','reference_motion.py',
                        'portrait_check.py','portrait_grade.py','portrait_ink.py','performance.py','secondary_motion.py','strand_contact.py','wardrobe.py','render_schedule.py','render_queue.py','dialogue_check.py','acting_score.py','anatomy.py')})


def check_receipt(report,receipt):
    prior=json.loads(json.dumps(report))
    del prior['inputs']['candidate']
    for row in prior['shots']:
        for line in row.get('dialogue',[]):
            del line['mix_windows_ms_score']
        for field in ('flags','peak_motion_lag_s','motion_samples'):
            del row[field]
    need(receipt['status']=='SCENE CHECKED' and receipt['fingerprint']==fingerprint(prior),
         'Preflight evidence changed. Recheck the scene and produce a new candidate.')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('phase',choices=['assets','preflight','inspect','release'])
    ap.add_argument('job',nargs='?',type=Path)
    ap.add_argument('--report',type=Path)
    ap.add_argument('--receipt',type=Path)
    ap.add_argument('--review',type=Path)
    ap.add_argument('--output',type=Path)
    a=ap.parse_args()
    if a.phase=='assets':
        print(json.dumps(setup()))
        return 0
    need(a.job,'Job file required')
    job=a.job.resolve(strict=True)
    need(a.receipt,'Supply --receipt PATH for preflight, inspect and release')
    if a.phase!='preflight':
        receipt=json.loads(a.receipt.read_text('utf-8-sig'))
        movie=job.parent/json.loads(job.read_text('utf-8-sig'))['candidate']
        need(movie.stat().st_mtime_ns>=a.receipt.stat().st_mtime_ns,'Candidate predates preflight')
    if a.phase=='release':
        need(a.output and a.review,'Review and fresh output path required')
        need(not os.path.lexists(a.output),'Output already exists')
    report=evaluate(job,a.phase=='preflight')
    if a.phase=='preflight':
        need(not (job.parent/report['job']['candidate']).exists(),'Reserve a fresh candidate path before production')
        with a.receipt.open('x',encoding='utf8') as f:
            json.dump(dict(status='SCENE CHECKED',fingerprint=fingerprint(report),evidence=report),f,indent=2)
        print('SCENE CHECKED. Delivery remains on HOLD.',json.dumps(report['shots']))
        return 0
    check_receipt(report,receipt)
    if report['job'].get('ink_queue'):
        from render_queue import layout,verify_complete,exclusive
        key=receipt['fingerprint']
        root=layout(job,key)
        with exclusive(root):
            report['staged_frames']=verify_complete(root,report['job'],key)
    if a.phase=='inspect':
        need(a.report,'Supply --report NEW.json')
        template=dict(fingerprint=fingerprint(report),reviewer='',decision='HOLD',unresolved=[],
            shots=[dict(first=r['first'],decision='HOLD',reviewed_flags=[],**dict.fromkeys(AREAS,'')) for r in report['shots']])
        with a.report.open('x',encoding='utf8') as f:
            json.dump(dict(evidence=report,review_template=template),f,indent=2,allow_nan=False)
        print('HOLD pending visual review:',a.report)
        return 2
    review(report,json.loads(a.review.read_text('utf-8-sig')))
    src=job.parent/report['job']['candidate']
    need(src.suffix.lower()==a.output.suffix.lower(),'Preserve the verified container')
    with tempfile.TemporaryDirectory(dir=a.output.parent) as tmp:
        staged=Path(tmp)/'verified'
        shutil.copyfile(src,staged)
        need(digest(staged)==report['inputs']['candidate'],'Candidate changed')
        if os.name=='nt':
            staged.rename(a.output)  # Windows rename rejects existing destinations.
        else:
            os.link(staged,a.output)
    print('PASS',a.output,report['inputs']['candidate'])
    return 0


if __name__=='__main__':
    try:
        sys.exit(main())
    except sp.CalledProcessError as err:
        print('HOLD',str(err),str(err.stdout)[-1500:],file=sys.stderr)
        sys.exit(2)
    except Exception as err:
        print('HOLD',str(err),file=sys.stderr)
        sys.exit(2)
