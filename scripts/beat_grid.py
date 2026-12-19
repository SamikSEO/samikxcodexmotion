"""Local audio analysis for Zelva shot lists. No network or generation."""
import sys,json,math,argparse
from pathlib import Path
import numpy as np,librosa
p=argparse.ArgumentParser()
p.add_argument('track');p.add_argument('output',type=Path);p.add_argument('--fps',type=float,default=24)
args=p.parse_args()
if not math.isfinite(args.fps) or args.fps<=0:p.error('Provide a positive frame rate')
y,sr=librosa.load(args.track,sr=22050,mono=True)
hop=256
env=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
tempo,beats=librosa.beat.beat_track(onset_envelope=env,sr=sr,hop_length=hop)
onsets=librosa.onset.onset_detect(onset_envelope=env,sr=sr,hop_length=hop)
def frames(t):return sorted(set(min(math.ceil(len(y)*args.fps/sr)-1,round(float(x)*hop*args.fps/sr)) for x in t))
data=dict(fps=args.fps,seconds=round(len(y)/sr,5),estimated_bpm=round(float(np.asarray(tempo).flat[0]),3),beats=frames(beats),onsets=frames(onsets))
with args.output.open('x',encoding='utf8') as f:json.dump(data,f,indent=2)
print(len(data['beats']),'beats,',len(data['onsets']),'onsets')
