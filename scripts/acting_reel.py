"""Encode five silent 4-second facial acting studies at 1080 x 1920."""
from pathlib import Path
import numpy as np, subprocess, sys, csv
from PIL import Image,ImageDraw,ImageFont
root=Path(__file__).resolve().parents[1]
folder=Path(sys.argv[1]).resolve()
font=ImageFont.truetype(sys.argv[2],50)
title=ImageFont.truetype(sys.argv[2],29)
pairs=[('The last seed','She had buried it.','It had taken root.'),
       ('Platform seven','He heard the whistle.','Her seat was empty.'),
       ('The missing page','His name was gone.','She knew it by heart.'),
       ('The signal','One light meant danger.','Two meant home.'),
       ('The watch','It had stopped for years.','Then came a tick.')]
files=[]
for i,r in enumerate(list(csv.DictReader((root/'assets/acting/cast.csv').read_text('utf8').splitlines()))[:5]):
    name=r['name']
    file=name+'.mp4'
    head,a,b=pairs[i]
    layers=[]
    for msg in (a,b):
        im=Image.new('RGBA',(1080,390))
        draw=ImageDraw.Draw(im)
        for y in range(390):draw.line((0,y,1080,y),fill=(14,13,22,int(234*min(1,y/240))))
        draw.text((540,138),f'0{i+1}    /    {head.upper()}',font=title,anchor='mm',fill='#e9be77')
        draw.text((540,224),msg,font=font,anchor='mm',fill='#fff1d5')
        layer=np.asarray(im)
        layers.append((layer[:,:,2::-1],layer[:,:,3:].astype('f')/255))
    proc=subprocess.Popen(['ffmpeg','-loglevel','error','-n','-f','rawvideo','-pix_fmt','bgra','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',file],cwd=folder,stdin=subprocess.PIPE)
    for t in range(96):
        frame=np.fromfile(folder/f'{name}-{t:03d}.raw',np.uint8).reshape(1920,1080,4)
        rgb,mask=layers[t>=48]
        mask=mask*min(1,(t%48+1)/4,(48-t%48)/4)
        frame[-390:,:,:3]=frame[-390:,:,:3]*(1-mask)+rgb*mask
        proc.stdin.write(frame)
    proc.stdin.close()
    if proc.wait():raise RuntimeError(file)
    files.append("file '"+file+"'")
(folder/'concat.txt').write_text('\n'.join(files))
subprocess.run(['ffmpeg','-v','error','-n','-f','concat','-i','concat.txt','-c','copy','-movflags','+faststart','Acting.mp4'],cwd=folder,check=True)
