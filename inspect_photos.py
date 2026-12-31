from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import json,tempfile
import cv2,numpy as np
root=Path(__file__).resolve().parent
manifest=json.loads((root/'photo_sources.json').read_text(encoding='utf-8-sig'))
downloads=Path.home()/'Downloads'
sources=[downloads/'Mobile Devices'/n for n in manifest['mobile']]+[downloads/'Photo_Cleaned'/n for n in manifest['cleaned']]
tiles=[]
for i,p in enumerate(sources,1):
 if not p.is_file():raise FileNotFoundError(p)
 with Image.open(p) as im:
  im=ImageOps.exif_transpose(im).convert('RGB')
  im.thumbnail((160,200))
  tiles.append((str(i),im.copy()))
 print(i,p.name)
for i,n in enumerate(manifest['videos'],1):
 p=downloads/'Mobile Devices'/n
 cap=cv2.VideoCapture(str(p))
 count=int(cap.get(cv2.CAP_PROP_FRAME_COUNT));fps=cap.get(cv2.CAP_PROP_FPS)
 print('video',i,'frames',count,'fps',fps)
 for j,fraction in enumerate([.2,.5,.8]):
  cap.set(cv2.CAP_PROP_POS_FRAMES,int(count*fraction))
  ok,frame=cap.read()
  if ok:
   im=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB));im.thumbnail((160,200));tiles.append((f'V{i}-{j+1}',im))
 cap.release()
sheet=Image.new('RGB',(6*180,((len(tiles)+5)//6)*235),'#27192e')
draw=ImageDraw.Draw(sheet)
for k,(label,im) in enumerate(tiles):
 x=(k%6)*180;y=(k//6)*235
 sheet.paste(im,(x+(180-im.width)//2,y+5))
 draw.text((x+8,y+208),label,fill='white')
dest=Path(tempfile.gettempdir())/'rusmlai-contact.jpg'
sheet.save(dest,quality=90)
print('Contact sheet:',dest)
