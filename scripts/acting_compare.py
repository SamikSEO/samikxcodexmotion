"""Review matched takes frame by frame. Reports diagnostics without auto-approving art."""
import cv2 as cv
import numpy as np, json, sys, argparse
from pathlib import Path

def compare(ref,candidate,out):
    a,b=[cv.VideoCapture(str(x)) for x in (ref,candidate)]
    if not a.isOpened() or not b.isOpened():raise ValueError("Cannot open input")
    fps=a.get(cv.CAP_PROP_FPS)
    if fps<=0 or abs(fps-b.get(cv.CAP_PROP_FPS))>.001:raise ValueError("Align frame rates first")
    out.mkdir(parents=True,exist_ok=False)
    records=[]
    prev=None
    peak=-1
    while True:
        ra,x=a.read();rb,y=b.read()
        if ra!=rb:raise ValueError('Duration mismatch')
        if not ra:break
        if x.shape!=y.shape:raise ValueError('Raster mismatch')
        X,Y=[cv.cvtColor(z,cv.COLOR_BGR2GRAY) for z in (x,y)]
        ex,ey=[cv.Canny(z,60,140) for z in (X,Y)]
        delta=cv.absdiff(X,Y)
        err=float(delta.mean())
        luma=float(Y.mean()-X.mean())
        contours=float(cv.absdiff(ex,ey).mean()/255)
        temporal=0.
        if prev is not None:
            temporal=float(cv.absdiff(cv.absdiff(X,prev[0]),cv.absdiff(Y,prev[1])).mean())
        prev=X,Y
        score=err+temporal+contours*100
        flags=[k for k,v in [('lighting',abs(luma)>7),('edges',contours>.04),('timing',temporal>4),('image',err>10)] if v]
        records.append(dict(frame=len(records)+1,mae=err,luma_shift=luma,edge_delta=contours,motion_delta=temporal,flags=flags))
        if score>peak:
            peak=score
            worst=len(records)
            stripe=np.hstack([x,y,cv.applyColorMap(cv.convertScaleAbs(delta,alpha=4),cv.COLORMAP_INFERNO)])
    a.release();b.release()
    if not records or len(records)!=round(cv.VideoCapture(str(ref)).get(cv.CAP_PROP_FRAME_COUNT)):raise ValueError("Incomplete decode")
    cv.imwrite(str(out/'peak.png'),stripe)
    summary=dict(fps=fps,frames=len(records),peak_frame=worst,flagged=sum(bool(x['flags']) for x in records),decision='Manual performance and continuity review required')
    (out/'review.json').write_text(json.dumps(dict(summary=summary,frames=records),indent=2))
    print(summary)
if __name__=='__main__':
    cv.setNumThreads(2)
    compare(*map(Path,sys.argv[1:]))
