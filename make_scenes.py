from pathlib import Path
import xml.etree.ElementTree as ET
import random, math
ET.register_namespace('', 'http://www.w3.org/2000/svg')
out=Path('assets/scenes');out.mkdir(parents=True,exist_ok=True)
original=Path('assets/teddy-garden.svg').read_text(encoding='utf-8-sig')
defs=original[original.index('<defs>'):original.index('</defs>')+7]
root=ET.fromstring(original)
bear=ET.tostring(next(x for x in root if x.attrib.get('stroke-linejoin')=='round'),encoding='unicode')
extra='''<defs>
<radialGradient id="night"><stop stop-color="#a14d7c"/><stop offset=".52" stop-color="#683356"/><stop offset="1" stop-color="#31172f"/></radialGradient>
<radialGradient id="roseGlow"><stop stop-color="#ffd9dd" stop-opacity=".75"/><stop offset="1" stop-color="#f18aaa" stop-opacity="0"/></radialGradient>
<radialGradient id="moon"><stop stop-color="#fff8d7"/><stop offset=".7" stop-color="#f8d8a2"/><stop offset="1" stop-color="#e5a579"/></radialGradient>
<linearGradient id="gold" x2=".8" y2="1"><stop stop-color="#fff1bb"/><stop offset=".45" stop-color="#e7b975"/><stop offset="1" stop-color="#b47758"/></linearGradient>
<radialGradient id="petal" cx="40%" cy="25%" r="78%"><stop stop-color="#ffc5d1"/><stop offset=".5" stop-color="#ed779d"/><stop offset="1" stop-color="#a82c61"/></radialGradient>
<linearGradient id="silk" x2=".8" y2="1"><stop stop-color="#fff0df"/><stop offset=".5" stop-color="#f9aabe"/><stop offset="1" stop-color="#c95280"/></linearGradient>
<g id="rose"><g fill="url(#petal)" stroke="#b84a70" stroke-width="1.1">
<ellipse cy="-15" rx="17" ry="24"/><ellipse cy="-15" rx="17" ry="24" transform="rotate(60)"/><ellipse cy="-15" rx="17" ry="24" transform="rotate(120)"/><ellipse cy="-15" rx="17" ry="24" transform="rotate(180)"/><ellipse cy="-15" rx="17" ry="24" transform="rotate(240)"/><ellipse cy="-15" rx="17" ry="24" transform="rotate(300)"/>
<path d="M-22 3 Q-27 -17 -9 -23 Q9 -30 23 -12 Q30 4 14 18 Q-4 30 -18 15Z"/>
<path d="M-13 5 Q-20 -10 -5 -15 Q12 -21 17 -5 Q20 10 5 15 Q-8 18 -13 5Z"/>
<path d="M-8 1 Q-8 -10 3 -9 Q13 -7 9 3 Q4 12 -5 7 Q-10 3 -4 -2 Q2 -7 5 0" fill="none" stroke="#ad3e65" stroke-width="2"/>
</g></g>
<g id="sprig"><path d="M0 0 Q-10 -52 -38 -92 M-5 -25 Q18 -49 31 -66" stroke="#ac9879" stroke-width="3" fill="none"/>
<g fill="url(#leaf)"><ellipse cx="-20" cy="-43" rx="8" ry="19" transform="rotate(-46 -20 -43)"/><ellipse cx="-31" cy="-67" rx="7" ry="17" transform="rotate(-38 -31 -67)"/><ellipse cx="12" cy="-43" rx="7" ry="18" transform="rotate(46 12 -43)"/><ellipse cx="-7" cy="-52" rx="6" ry="15" transform="rotate(18 -7 -52)"/></g>
<use href="#rose" transform="translate(-39 -95) scale(.67)"/><use href="#rose" transform="translate(33 -67) scale(.45)"/></g>
<g id="glint" fill="url(#gold)"><path d="M0 -14 Q2 -2 12 0 Q2 2 0 14 Q-2 2 -12 0 Q-2 -2 0 -14Z"/></g>
</defs>'''
def starfield(seed):
 r=random.Random(seed); a=[]
 for i in range(130):
  x=r.randint(40,720);y=r.randint(30,650);rad=r.choice([.8,1,1.3,1.7,2])
  a.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{r.choice(["#f9d5ad","#ffe8dc","#eab1d0"])}" opacity="{r.uniform(.28,.8):.2f}"/>')
 for i in range(15):
  x=r.randint(75,685);y=r.randint(60,610);s=r.uniform(.3,.8)
  a.append(f'<use href="#glint" transform="translate({x} {y}) scale({s:.2f})"/>')
 return ''.join(a)
def frame(seed):
 return '''<path d="M111 592 V293 A269 269 0 0 1 649 293 V592 Q380 657 111 592Z" fill="url(#night)" stroke="url(#gold)" stroke-width="3"/>
 <path d="M122 588 V293 A258 258 0 0 1 638 293 V588" fill="none" stroke="#f6c6a3" stroke-width="1.5" opacity=".75"/>
 <path d="M132 580 V295 A248 248 0 0 1 628 295 V580" fill="none" stroke="#f6c6a3" stroke-width="1" stroke-dasharray="2 6" opacity=".7"/>'''
def floral():
 a=[]
 for side in [0,1]:
  tr='translate(760 0) scale(-1 1)' if side else ''
  a.append(f'<g transform="{tr}">')
  for x,y,s,rot in [(148,603,1.0,-18),(107,556,.9,-12),(99,501,.72,-12),(179,626,.8,35),(224,641,.62,50),(123,455,.58,8)]:
   a.append(f'<use href="#sprig" transform="translate({x} {y}) rotate({rot}) scale({s})"/>')
  for x,y,s in [(139,565,.95),(109,530,.74),(165,602,.78),(200,620,.58)]:
   a.append(f'<use href="#rose" transform="translate({x} {y}) scale({s})"/>')
  a.append('</g>')
 return ''.join(a)
def hang():
 a=[]
 for x,y,s in [(177,230,.75),(220,160,.55),(540,190,.65),(585,260,.8),(480,122,.45)]:
  a.append(f'<path d="M{x} 115 V{y-12}" stroke="#e5b77f" stroke-width="1" opacity=".65"/><use href="#glint" transform="translate({x} {y}) scale({s})"/>')
 return ''.join(a)
moon='''<circle cx="282" cy="199" r="170" fill="url(#roseGlow)"/><circle cx="282" cy="199" r="116" fill="url(#moon)" opacity=".97"/><circle cx="282" cy="199" r="108" fill="none" stroke="#fff0bd" stroke-width="2" stroke-dasharray="2 6" opacity=".8"/><g fill="#c98b76" opacity=".22"><circle cx="245" cy="130" r="10"/><circle cx="221" cy="157" r="5"/><circle cx="262" cy="118" r="4"/><circle cx="199" cy="185" r="8"/></g>'''
def plush_detail():
 r=random.Random(42); marks=[]
 for _ in range(1150):
  x=r.uniform(193,428);y=r.uniform(132,310)
  radius=((x-310)/120)**2+((y-226)/95)**2
  if not (.54<radius<.94 or (y<177 and radius<.94)):continue
  dx=r.uniform(1,2.4);dy=r.uniform(1.5,3.2)
  color=r.choice(['#fff0ce','#a66548','#ffe0af'])
  marks.append(f'<path d="M{x:.1f} {y:.1f} q{dx:.1f} -1 {dx:.1f} {dy:.1f}" stroke="{color}" stroke-width=".7" opacity=".38" fill="none"/>')
 return ''.join(marks)
motifs={
'letter':'''<g transform="translate(0 5) rotate(-8 380 340)"><rect x="230" y="206" width="300" height="236" rx="14" fill="#fff0d5" stroke="url(#gold)" stroke-width="5"/><path d="M258 245 H487 M258 266 H460 M258 287 H475" stroke="#d4a58a" stroke-width="5" stroke-linecap="round"/><path d="M200 301 L380 397 L560 301 V477 Q560 490 546 490 H214 Q200 490 200 477Z" fill="url(#silk)" stroke="#b75b78" stroke-width="4"/><path d="M203 480 L330 378 M557 480 L430 378" stroke="#b75b78" stroke-width="3" fill="none"/><use href="#h" transform="translate(376 397) scale(1.7)" fill="url(#heart)"/></g>''',
'smile':'''<g transform="translate(0 -20)"><circle cx="380" cy="337" r="150" fill="url(#moon)" stroke="url(#gold)" stroke-width="5"/><circle cx="380" cy="337" r="137" fill="none" stroke="#c48d69" stroke-width="2" stroke-dasharray="3 6"/><ellipse cx="327" cy="320" rx="10" ry="15" fill="#78424b"/><ellipse cx="433" cy="320" rx="10" ry="15" fill="#78424b"/><path d="M322 364 Q380 428 438 364" fill="none" stroke="#78424b" stroke-width="8" stroke-linecap="round"/><ellipse cx="297" cy="350" rx="24" ry="13" fill="url(#blush)"/><ellipse cx="463" cy="350" rx="24" ry="13" fill="url(#blush)"/></g>''',
'memory':'''<g transform="rotate(-12 380 350)"><rect x="218" y="179" width="270" height="350" rx="12" fill="#fff0d9" stroke="url(#gold)" stroke-width="4"/><rect x="236" y="199" width="234" height="260" rx="4" fill="#df91ad"/><circle cx="404" cy="251" r="34" fill="#ffe0a5"/><path d="M236 422 Q298 305 363 384 Q414 318 470 376 V459 H236Z" fill="#a96791"/><path d="M236 446 Q309 383 371 418 Q428 368 470 410 V459 H236Z" fill="#785272"/></g><g transform="rotate(13 470 420)"><rect x="408" y="313" width="130" height="174" rx="8" fill="#fff1dd" stroke="#c99876" stroke-width="3"/><rect x="420" y="326" width="106" height="125" fill="#d992b0"/><circle cx="473" cy="376" r="23" fill="url(#heart)"/></g>''',
'promise':'''<g transform="translate(380 335)"><circle r="118" fill="none" stroke="url(#gold)" stroke-width="22"/><circle r="91" fill="none" stroke="#f7d6a6" stroke-width="2"/><circle cx="60" cy="38" r="111" fill="none" stroke="url(#gold)" stroke-width="18"/><path d="M-42 -126 L0 -163 L42 -126 L0 -83Z" fill="url(#silk)" stroke="url(#gold)" stroke-width="4"/><path d="M-42 -126 H42 M0 -163 L-14 -126 L0 -83 L15 -126Z" fill="none" stroke="#fff2db" stroke-width="2"/></g>''',
'wish':'''<g transform="translate(380 335)"><path d="M0 -157 L35 -49 L149 -49 L57 20 L91 129 L0 61 L-91 129 L-57 20 L-149 -49 L-35 -49Z" fill="url(#moon)" stroke="url(#gold)" stroke-width="5"/><path d="M0 -127 L26 -36 L119 -36 L44 17 L73 105 L0 51 L-73 105 L-44 17 L-119 -36 L-26 -36Z" fill="none" stroke="#fff0bf" stroke-width="2" stroke-dasharray="4 6"/></g>''',
'dream':'''<g transform="translate(380 335)"><path d="M27 -150 A154 154 0 1 0 145 82 A128 128 0 0 1 27 -150Z" fill="url(#moon)" stroke="url(#gold)" stroke-width="5"/><use href="#glint" transform="translate(75 -83) scale(2.1)"/><use href="#glint" transform="translate(117 -29) scale(1.1)"/><use href="#glint" transform="translate(25 -33) scale(.8)"/></g>''',
'flower':'''<g transform="translate(0 8)"><path d="M380 513 Q351 390 286 291 M380 513 Q420 377 476 270 M380 513 V257" stroke="#86956e" stroke-width="9" fill="none"/><use href="#rose" transform="translate(284 283) scale(2.0)"/><use href="#rose" transform="translate(473 264) scale(2.0)"/><use href="#rose" transform="translate(380 225) scale(2.5)"/><path d="M282 415 Q380 451 478 415 L380 542Z" fill="url(#silk)" stroke="#b75b78" stroke-width="4"/><path d="M335 465 Q380 442 425 465 L414 483 Q380 468 346 483Z" fill="url(#gold)"/></g>''',
'heart':'''<g transform="translate(380 330) scale(5.2)"><use href="#h" fill="url(#heart)" stroke="#ffb7cc" stroke-width=".6"/></g>'''}
def make(i,key):
 art=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 700" role="img">',defs,extra]
 palettes=[('#a14d7c','#683356','#31172f'),('#bb6686','#78415d','#42243c'),('#c88082','#875064','#503047'),('#b06b9a','#70466f','#382544'),('#b68079','#795061','#493049'),('#aa6fa2','#6d467c','#382648'),('#8c75ae','#594876','#302746'),('#bf758e','#834762','#48283f'),('#bd7888','#78465e','#41283b'),('#a14d7c','#683356','#31172f')]
 for old,new in zip(['#a14d7c','#683356','#31172f'],palettes[i-1]):
  art[2]=art[2].replace(old,new)
 art.append(frame(i));art.append(starfield(45+i));art.append(moon if key=='bear' else '<circle cx="380" cy="320" r="205" fill="url(#roseGlow)"/>')
 art.append(hang())
 art.append('<!-- PHOTO_START -->')
 if key=='bear':
  art.append('<path d="M151 593 Q380 552 609 593 Q545 635 380 643 Q218 635 151 593Z" fill="#a96582" opacity=".8"/>')
  art.append('<g transform="translate(-51 -13) scale(1.38)">'+bear+plush_detail()+'</g>')
 else: art.append(motifs[key])
 art.append('<!-- PHOTO_END -->')
 art.append(floral())
 art.append('<path d="M228 644 Q380 678 532 644" fill="none" stroke="url(#gold)" stroke-width="2" opacity=".8"/></svg>')
 (out/f'{i:02d}-{key}.svg').write_text(''.join(art),encoding='utf-8')
for i,k in enumerate(['bear','letter','smile','memory','promise','wish','dream','flower','heart','bear'],1):make(i,k)
