from pathlib import Path
import subprocess,sys,json,shutil
from fractions import Fraction
import cv2,numpy as np
probe=shutil.which('ffprobe') or str(Path.home()/'.faceless-shorts/bin/ffprobe.exe')
src=sys.argv[1]
streams=json.loads(subprocess.check_output([probe,'-v','error','-show_streams','-of','json',src]))['streams']
v=next(x for x in streams if x['codec_type']=='video')
a=next((x for x in streams if x['codec_type']=='audio'),None)
fps=float(Fraction(v['avg_frame_rate']));cap=cv2.VideoCapture(src)
n=0;prev=None;still=0;dark=[];holds=[];issues=[]
while True:
 ok,im=cap.read()
 if not ok:break
 gray=cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(90,160),interpolation=cv2.INTER_AREA)
 if gray.mean()<12:dark.append(n)
 still=still+1 if prev is not None and np.mean(cv2.absdiff(prev,gray))<.3 else 0
 if still==round(fps*.5):holds.append(n-still)
 prev=gray;n+=1
cap.release()
if not n or int(v.get('nb_frames',n))!=n:issues.append('decode count')
if a and abs(float(a.get('duration',n/fps))-n/fps)>max(.05,1/fps):issues.append('stream duration drift')
if a and abs(float(a.get('start_time',0))-float(v.get('start_time',0)))>1/fps:issues.append('stream offset')
print(json.dumps(dict(size=[v['width'],v['height']],frames=n,fps=fps,audio=bool(a),issues=issues,dark_frames=dark[:50],check_holds=holds)))
sys.exit(int(bool(issues)))
