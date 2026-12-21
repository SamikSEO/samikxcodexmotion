"""Compare aligned reference and candidate beats at equal elapsed times."""
import argparse,cv2 as cv,numpy as np,json
from pathlib import Path

def compare(ref,take,output,ref_time=0,take_time=0,seconds=1.0,roi=(0,0,1,1)):
    if min(ref_time,take_time)<0 or seconds<=0:raise ValueError('Invalid interval')
    x,y,w,h=roi
    if min(x,y)<0 or min(w,h)<=0 or max(x+w,y+h)>1:raise ValueError('Use normalized x y width height')
    caps=[cv.VideoCapture(str(path)) for path in (ref,take)]
    fps=[cap.get(5) for cap in caps]
    if min(fps)<=0:raise ValueError('Cannot open clips')
    rate=min(fps)
    count=int(seconds*rate)
    if count<2:raise ValueError('Compare at least two frames')
    prev=[None,None]
    rows=[]
    for i in range(count):
        pair=[]
        for j,cap in enumerate(caps):
            index=round(((ref_time,take_time)[j]+i/rate)*fps[j])
            if round(cap.get(1))!=index:cap.set(1,index)
            ok,a=cap.read()
            if not ok:raise ValueError('Incomplete interval at frame '+str(index))
            H,W=a.shape[:2]
            g=cv.cvtColor(cv.resize(a[int(y*H):int((y+h)*H),int(x*W):int((x+w)*W)],(180,320)),cv.COLOR_BGR2GRAY)
            motion=0.
            if i:
                flow=cv.calcOpticalFlowFarneback(prev[j],g,None,.5,3,17,3,5,1.2,0)
                motion=float(np.percentile(np.linalg.norm(flow,axis=2),90)*rate)
            prev[j]=g
            pair.append([motion,float(g.mean()),float(g.std()),float(cv.Canny(g,55,140).mean()/255)])
        rows.append(pair)
    for c in caps:c.release()
    a,b=np.array(rows).transpose(1,0,2)
    diff=np.abs(a-b)
    flags=diff>np.maximum([20,20,14,.045],np.abs(a)*.45)
    report=dict(sample_fps=rate,roi=roi,fields=['motion_px_s','luma','contrast','edge_fraction'],
        peak_motion_lag_s=float((b[:,0].argmax()-a[:,0].argmax())/rate),
        review_seconds=[i/rate for i in np.where(flags.any(axis=1))[0].tolist()],
        samples_reference_then_candidate=rows)
    with Path(output).open('x') as f:json.dump(report,f,indent=2)
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ['ref','take','output']:p.add_argument(arg)
    for arg in ['ref_time','take_time','seconds']:p.add_argument('--'+arg,type=float,default=1 if arg=='seconds' else 0)
    p.add_argument('--roi',nargs=4,type=float,default=(0,0,1,1))
    print(compare(**vars(p.parse_args()))['review_seconds'])
