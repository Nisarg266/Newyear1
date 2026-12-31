from pathlib import Path
from PIL import Image,ImageOps,ImageEnhance,ImageFilter
import json,hashlib
import cv2,numpy as np
root=Path(__file__).resolve().parent
manifest=json.loads((root/'photo_sources.json').read_text(encoding='utf-8-sig'))
downloads=Path.home()/'Downloads'
sources=[downloads/'Mobile Devices'/n for n in manifest['mobile']]+[downloads/'Photo_Cleaned'/n for n in manifest['cleaned']]
out=root/'assets/photos';out.mkdir(parents=True,exist_ok=True)
def clean(im,video=False):
 im=ImageOps.exif_transpose(im).convert('RGB')
 im.thumbnail((1600,1600),Image.Resampling.LANCZOS)
 a=np.asarray(im)
 # Blend a light denoise into the original to retain skin and hair detail.
 den=cv2.bilateralFilter(a,5,13 if video else 9,3)
 im=Image.fromarray(cv2.addWeighted(a,.68 if video else .80,den,.32 if video else .20,0))
 lum=np.asarray(im.convert('L'))
 median=float(np.median(lum))
 if median<95:
  gamma=max(.82,min(1,1-(95-median)/260))
  lut=[round(255*(i/255)**gamma) for i in range(256)]
  im=im.point(lut*3)
 contrast=ImageOps.autocontrast(im,cutoff=.3)
 im=Image.blend(im,contrast,.12)
 return im.filter(ImageFilter.UnsharpMask(radius=1.15,percent=48 if video else 42,threshold=3))
seen={}
for i,path in enumerate(sources,1):
 digest=hashlib.sha256(path.read_bytes()).hexdigest()
 if digest in seen:
  print('Duplicate',i,'matches',seen[digest]);continue
 seen[digest]=i
 with Image.open(path) as im:clean(im).save(out/f'portrait-{i:02d}.jpg',quality=89,optimize=True,subsampling=0)
 print('Prepared',i,flush=True)
for i,name in enumerate(manifest['videos'],20):
 cap=cv2.VideoCapture(str(downloads/'Mobile Devices'/name))
 count=int(cap.get(cv2.CAP_PROP_FRAME_COUNT));best=None;best_score=-1
 for n in range(max(1,int(count*.12)),max(2,int(count*.88)),max(1,count//18)):
  cap.set(cv2.CAP_PROP_POS_FRAMES,n);ok,frame=cap.read()
  if not ok:continue
  gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
  sharp=cv2.Laplacian(gray,cv2.CV_64F).var()
  score=sharp*min(1,float(gray.mean())/85)
  if score>best_score:best_score=score;best=frame.copy()
 cap.release()
 if best is None:raise RuntimeError('Could not read '+name)
 im=Image.fromarray(cv2.cvtColor(best,cv2.COLOR_BGR2RGB))
 clean(im,True).save(out/f'video-still-{i-19:02d}.jpg',quality=88,optimize=True)
 print('Prepared video still',i-19,flush=True)
