"""Extract one performer's motion or expression coefficients from a local video."""
from pathlib import Path
import os,shutil,json,sys,subprocess,numpy as np,mediapipe as mp
from mediapipe.tasks.python import BaseOptions,vision
def track(src,out,mode):
 folder=Path.home()/'AppData/Local/CodexVideoTools/zelva-integrations/capture-models'
 root=Path(os.getenv('SAMIK_MOTION',Path.home()/'Documents/Codex/SamikMotion'))
 model=root/'models'/('pose_landmarker_full.task' if mode=='body' else 'face_landmarker.task')
 if not model.exists():model=folder/(mode+'.task')
 args=dict(base_options=BaseOptions(model_asset_path=str(model)),running_mode=vision.RunningMode.VIDEO)
 task=vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(**args)) if mode=='body' else vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(**args,output_face_blendshapes=True))
 from fractions import Fraction
 bin=Path.home()/'.faceless-shorts/bin'
 meta=json.loads(subprocess.check_output([shutil.which('ffprobe') or str(bin/'ffprobe.exe'),'-v','error','-select_streams','v:0','-show_streams','-of','json',str(src)]))['streams'][0]
 fps=float(Fraction(meta['avg_frame_rate']))
 if not 0<fps<1000:raise ValueError('Use constant frame rate input')
 w,h=meta['width'],meta['height']
 k=min(1,640/max(w,h));w,h=round(w*k),round(h*k)
 video=subprocess.Popen([shutil.which('ffmpeg') or str(bin/'ffmpeg.exe'),'-v','error','-noautorotate','-i',str(src),'-map','0:v:0','-vf',f'scale={w}:{h}','-pix_fmt','rgb24','-f','rawvideo','pipe:1'],stdout=subprocess.PIPE)
 rows=[];missing=[]
 with task:
  while True:
   buf=video.stdout.read(w*h*3)
   if not buf:break
   i=len(rows);result=task.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(buf,dtype=np.uint8).reshape(h,w,3).copy()),round(i*1000/fps))
   data=result.pose_world_landmarks if mode=='body' else result.face_blendshapes
   if not data:missing.append(i);rows.append(None);continue
   if mode=='body':
    rows.append([[round(p.x,5),round(-p.y,5),round(-p.z,5),round(p.visibility,3)] for p in data[0]])
   else:
    v={s.category_name:s.score for s in data[0]}
    def mean(prefix):return (v.get(prefix+'Left',0)+v.get(prefix+'Right',0))/2
    rows.append(dict(blinkL=v['eyeBlinkLeft'],blinkR=v['eyeBlinkRight'],jawOpen=v['jawOpen'],smile=mean('mouthSmile'),purse=v['mouthPucker'],frown=mean('mouthFrown'),browUp=v['browInnerUp'],browDown=mean('browDown')))
 if video.wait() or not rows:raise ValueError('Decode failed')
 with Path(out).open('x') as f:json.dump(dict(fps=fps,mode=mode,missing=missing,frames=rows),f)
 print(len(rows),'frames;',len(missing),'missing')
if __name__=='__main__':track(sys.argv[1],sys.argv[2],'body')
