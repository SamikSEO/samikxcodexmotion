"""Build a curated 24 fps performance library from the pinned local CMU checkout."""
import argparse, csv, os, re, json, sys
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
MOTION=Path(os.getenv('SAMIK_MOTION',Path.home()/'Documents/Codex/SamikMotion'))
INDEX=ROOT/'assets/acting/takes.csv'
def prepare(src,dest,pair):
    text=src.read_text(encoding='ascii')
    header,raw=text.split('MOTION',1)
    lines=raw.strip().splitlines()
    frames=int(lines[0].split(':')[-1])
    dt=float(lines[1].split(':')[-1])
    n=sum(int(c) for c in re.findall(r'CHANNELS\s+(\d+)',header))
    if n!=96 or len(re.findall(r'CHANNELS . .*rotation',header))!=31:raise ValueError(src)
    data=np.fromstring(' '.join(lines[2:]),sep=' ').reshape(frames,n)
    if not np.isfinite(data).all() or frames<4 or dt<=0:raise ValueError(src)
    # Frame one is a calibration pose. Preserve paired origins and the shared clock.
    poses=data[1:].copy()
    if not pair:poses[:,[0,2]]-=poses[0,[0,2]]
    poses[:,3:]=np.degrees(np.unwrap(np.radians(poses[:,3:]),axis=0))
    # Zero-phase low pass at capture frequency before interpolation.
    steps=max(1,round(1/(24*dt)))
    radius=steps//2
    if radius:
        pad=np.pad(poses,((radius,radius),(0,0)),mode="edge")
        win=np.hanning(2*radius+3)[1:-1]
        poses=sum(w*pad[j:j+len(poses)] for j,w in enumerate(win/win.sum()))
    t=np.arange(round((len(poses)-1)*dt*24)+1)/(dt*24)
    t=np.clip(t,0,len(poses)-1)
    i=t.astype(int)
    out=poses[i]+(poses[np.minimum(i+1,len(poses)-1)]-poses[i])*(t-i)[:,None]
    if len(out)<2:raise ValueError(src)
    speed=np.linalg.norm(np.diff(out[:,:3],axis=0),axis=1)*.0564444444*24
    with dest.open('x',encoding='ascii',newline='\n') as f:
        f.write(header+'MOTION\nFrames: %d\nFrame Time: 0.041666666667\n'%len(out))
        np.savetxt(f,out,fmt='%.6f')
    return dict(frames=len(out),distance_m=round(float(speed.sum()/24),3),
                max_speed_mps=round(float(speed.max()),3),check_root=bool(speed.max()>6))
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('destination',type=Path,nargs='?')
    ap.add_argument('--find',nargs='+')
    ap.add_argument('--clip',action='append')
    a=ap.parse_args()
    rows=list(csv.DictReader(INDEX.read_text(encoding='utf8').splitlines()))
    if len(rows)!=200 or len({r['id'] for r in rows})!=200:raise ValueError('Unexpected catalogue')
    if a.find:
        for r in rows:
            if all(w.lower() in str(r).lower() for w in a.find):print(r)
        return
    if not a.destination:ap.error('Choose an unused output directory')
    from motion_setup import check
    check(MOTION/'cmu')
    if a.clip:
        ids=set(a.clip)
        if ids-{r['id'] for r in rows}:ap.error('Unknown clip ID')
        ids.update(r['pair'] for r in rows if r['id'] in ids and r['pair'])
        rows=[r for r in rows if r['id'] in ids]
    a.destination.mkdir(exist_ok=False,parents=True)
    results=[]
    for r in rows:
        name=r['id']
        src=MOTION/'cmu/data'/name.split('_')[0].zfill(3)/(name+'.bvh')
        results.append({**r,**prepare(src,a.destination/src.name,r['pair'])})
    (a.destination/'take-report.json').write_text(json.dumps(results,indent=2),encoding='utf8')
    print(len(results),'clips',sum(r['frames'] for r in results),'frames')
if __name__=='__main__':main()
