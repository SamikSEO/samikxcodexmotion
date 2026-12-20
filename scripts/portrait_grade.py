"""Grade 1080 x 1920 ink frames to lossless PNG files."""
import sys
from pathlib import Path
import cv2 as cv
import numpy as np

def grade(a):
 img=np.ascontiguousarray(a[:,:,:3])
 bg=cv.resize(cv.GaussianBlur(cv.resize(img,(270,480)),(17,17),3),(1080,1920))
 k=cv.LUT(a[:,:,3],np.minimum(1,np.arange(256,dtype='f')/160)*.86)
 k[1300:]*=fade
 k=cv.merge((k,k,k))
 diff=cv.subtract(bg,img,dtype=cv.CV_32F)
 f=cv.add(img,cv.multiply(diff,k),dtype=cv.CV_8U)
 return cv.transform(f,np.diag([1.01,1.035,1.025]))
fade=np.linspace(1,.08,620,dtype='f')[:,None]**3

if __name__=='__main__':
    folder,out=map(Path,sys.argv[1:])
    frames=sorted(folder.glob('1080-*.raw'))
    if not frames:raise FileNotFoundError('No portrait frames')
    out.mkdir(parents=True,exist_ok=False)
    for path in frames:
        a=np.fromfile(path,'uint8').reshape(1920,1080,4)
        if not cv.imwrite(str(out/(path.stem+'.png')),grade(a)):
            raise IOError(path)
