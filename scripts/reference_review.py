"""Verify the local benchmark and export every frame group for a shot review."""
import argparse, hashlib, json, os
from pathlib import Path
import cv2 as cv
import numpy as np

SHA = 'ab5ef1d48f0bb9fdf5d7bbc1c6c07df75a770451eb3fc771d0cff4227ff02201'
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--zelva', action='store_true', help='use the secondary benchmark')
p.add_argument('--reference', type=Path)
p.add_argument('--start', type=int, default=None, help='zero-based reference frame')
p.add_argument('--first', type=int, default=1, help='first production frame label')
p.add_argument('--baseline', type=Path)
p.add_argument('--candidate', type=Path)
p.add_argument('--out', type=Path)
args = p.parse_args()
default = Path.home() / 'Documents/Codex/SamikXCodexmotion-References/Zelva-reference.mp4'
ref = args.reference or Path(os.environ.get('SAMIK_ZELVA_REFERENCE') or default)
if not args.zelva:
    from cinematic import library, manifest
    name, SHA = next((k,v) for k,v in manifest()['files'].items() if k.endswith('.mp4'))
    ref = args.reference or library()/name
if args.start is None:
    args.start = 1677 if args.zelva else args.first-1
if not ref.is_file() or hashlib.sha256(ref.read_bytes()).hexdigest() != SHA:
    p.error('Original benchmark missing or changed. Use the verified local copy or report an unverified review.')
def video(path):
    cap = cv.VideoCapture(str(path))
    if not cap.isOpened() or abs(cap.get(cv.CAP_PROP_FPS)-24) > .001:
        p.error(f'Expected a readable constant 24 fps review copy of {path.name}')
    return cap
r = video(ref)
n = int(r.get(cv.CAP_PROP_FRAME_COUNT))
print('Verified Zelva reference' if args.zelva else 'Verified Cinematic Edition', n, 'frames at 24 fps')
if not any([args.baseline,args.candidate,args.out]):
    raise SystemExit(0)
if not (args.baseline and args.candidate and args.out) or args.start < 0:
    p.error('Provide both trimmed takes, a fresh output directory and a nonnegative start')
a,b = video(args.baseline),video(args.candidate)
count = int(a.get(cv.CAP_PROP_FRAME_COUNT))
if count <= 0 or count != int(b.get(cv.CAP_PROP_FRAME_COUNT)) or args.start+count > n:
    p.error('Use equal-length shots and a reference span that fits')
if not r.set(cv.CAP_PROP_POS_FRAMES,args.start):
    p.error('Cannot seek reference')
args.out.mkdir(parents=True, exist_ok=False)
def panel(cap, label):
    ok, frame = cap.read()
    if not ok:
        raise RuntimeError('Decode failed at '+label)
    h,w = frame.shape[:2]
    k = min(360/w,640/h)
    tile = np.zeros((680,360,3),np.uint8)
    dest = cv.resize(frame,(round(w*k),round(h*k)),interpolation=cv.INTER_AREA)
    y,x = 40+(640-len(dest))//2,(360-dest.shape[1])//2
    tile[y:y+len(dest),x:x+dest.shape[1]]=dest
    cv.putText(tile,label,(12,27),cv.FONT_HERSHEY_SIMPLEX,.61,(160,209,254),1,cv.LINE_AA)
    return tile
for i in range(count):
    f = args.first+i
    row = np.hstack([panel(r,f'REFERENCE  {args.start+i}'),panel(a,f'BASELINE  {f}'),panel(b,f'CANDIDATE  {f}')])
    if not cv.imwrite(str(args.out/f'{f:06d}.jpg'),row,[cv.IMWRITE_JPEG_QUALITY,95]):
        raise IOError('Frame write failed')
(args.out/'coverage.json').write_text(json.dumps(dict(sha256=SHA,frames=count,first=args.first,reference_start=args.start,fps=24,status='decoded only, visual review pending'),indent=2))
print('Exported',count,'groups. Inspect before approving.')
