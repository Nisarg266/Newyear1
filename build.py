from pathlib import Path
import base64,json,re,io,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
template=(root/'index.template.html').read_text(encoding='utf-8-sig')
style=(root/'style.css').read_text(encoding='utf-8-sig')
gate_style=(root/'gate.css').read_text(encoding='utf-8-sig')
app=(root/'app.js').read_text(encoding='utf-8-sig')
gate_app=(root/'gate.js').read_text(encoding='utf-8-sig')
tracks=list((root/'assets').glob('*.mp3'))
if len(tracks)!=1:raise ValueError('Expected one user-supplied MP3 in assets/')
template=template.replace('{{PALACE_AUDIO}}','data:audio/mpeg;base64,'+base64.b64encode(tracks[0].read_bytes()).decode('ascii'))
for name in ['palace-backdrop','palace-mobile','palace-portal','palace-door-left','palace-door-right']:
 path='assets/'+name+'.svg'
 uri='data:image/svg+xml;base64,'+base64.b64encode((root/path).read_bytes()).decode('ascii')
 template=template.replace('src="'+path+'"','src="'+uri+'"')
photo_map=json.loads((root/'photos.json').read_text(encoding='utf-8-sig'))
page_ids=['welcome','letter','smile','memories','promises','wishes','dreams','flowers','together','forever']
files=sorted((root/'assets/scenes').glob('*.svg'))
if len(files)!=len(page_ids):raise ValueError('Expected ten scene illustrations')
assets={};photo_pages=[]
ET.register_namespace('','http://www.w3.org/2000/svg')
teddy_root=ET.parse(root/'assets/teddy-garden.svg').getroot()
teddy=ET.tostring(next(x for x in teddy_root if x.attrib.get('stroke-linejoin')=='round'),encoding='unicode')
def photo_data(photo, optimize=False, portrait=False):
 path=(root/photo).resolve()
 if not path.is_relative_to(root):raise ValueError('Photo must be inside the project: '+photo)
 mime={'.jpg':'image/jpeg','.jpeg':'image/jpeg','.png':'image/png','.webp':'image/webp'}.get(path.suffix.lower())
 if not mime:raise ValueError('Use JPG, PNG or WebP: '+photo)
 raw=path.read_bytes()
 if optimize or portrait:
  try:
   from PIL import Image,ImageOps
  except ImportError:pass
  else:
   with Image.open(io.BytesIO(raw)) as image:
    image=ImageOps.exif_transpose(image).convert('RGB')
    if portrait:
     w,h=image.size;ratio=322/398
     if w/h>ratio:
      cw=int(h*ratio);left=(w-cw)//2
      image=image.crop((left,0,left+cw,h))
     else:
      ch=int(w/ratio);top=int((h-ch)*.42)
      image=image.crop((0,top,w,top+ch))
    limit=1400 if portrait else 1050
    image.thumbnail((limit,limit),Image.Resampling.LANCZOS)
    buffer=io.BytesIO();image.save(buffer,format='JPEG',quality=90 if portrait else 87,optimize=True)
    raw=buffer.getvalue();mime='image/jpeg'
 return 'data:'+mime+';base64,'+base64.b64encode(raw).decode('ascii')
for page,p in zip(page_ids,files):
 svg=p.read_text(encoding='utf-8-sig')
 photo=photo_map.get(page)
 if photo:
  data=photo_data(photo,portrait=True)
  frame=f'''<g transform="rotate(-5 380 350)">
  <rect x="205" y="112" width="350" height="460" rx="14" fill="#fff0d9" stroke="url(#gold)" stroke-width="5"/>
  <defs><clipPath id="photoClip"><rect x="219" y="126" width="322" height="398" rx="5"/></clipPath></defs>
  <image href="{data}" x="219" y="126" width="322" height="398" preserveAspectRatio="xMidYMid slice" clip-path="url(#photoClip)"/>
  <path d="M343 548 H417" stroke="#d69f85" stroke-width="2" stroke-linecap="round"/>
  </g>'''
  if page in ('welcome','forever'):
   frame+='<g transform="translate(95 410) scale(.40)">'+teddy+'</g>'
  svg,n=re.subn(r'<!-- PHOTO_START -->.*?<!-- PHOTO_END -->',lambda _:frame,svg,flags=re.S)
  if n!=1:raise ValueError('Photo frame markers missing in '+p.name)
  photo_pages.append(page)
 assets[p.stem]='data:image/svg+xml;base64,'+base64.b64encode(svg.encode('utf-8')).decode('ascii')
template=template.replace('<link rel="stylesheet" href="style.css">','<style id="storyStyle">'+style+'</style>')
template=template.replace('<link rel="stylesheet" href="gate.css">','<style id="gateStyle">'+gate_style+'</style>')
finale_files=photo_map.get('finale',[])
if not isinstance(finale_files,list):raise ValueError('finale must be a list of photo paths')
finale_files=finale_files or [photo_map[p] for p in page_ids if photo_map.get(p)]
last_photo=photo_map.get('finaleLast')
if last_photo:finale_files=[*finale_files,last_photo]
finale_photos=[photo_data(p,optimize=True) for p in finale_files]
data='window.SCENE_ASSETS='+json.dumps(assets,separators=(',',':'))+';window.PHOTO_PAGES='+json.dumps(photo_pages)+';window.FINALE_PHOTOS='+json.dumps(finale_photos,separators=(',',':'))+';window.FINALE_LAST='+json.dumps(bool(last_photo))+';'
template=template.replace('<script src="app.js"></script>','<script id="sceneAssets">'+data+'</script>\n<script id="storyApp">'+app.replace('</script','<\\/script')+'</script>')
template=template.replace('<script src="gate.js"></script>','<script id="gateApp">'+gate_app.replace('</script','<\\/script')+'</script>')
(root/'index.html').write_text(template,encoding='utf-8')
print('Built standalone index.html with',len(assets)+1,'pages,',len(photo_pages),'photo pages and',len(finale_photos),'finale photos')
