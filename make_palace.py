from pathlib import Path
import math,random
out=Path(__file__).resolve().parent/'assets'
defs='''<defs>
<linearGradient id="wall" x2=".8" y2="1"><stop stop-color="#ffd2df"/><stop offset=".32" stop-color="#e88bb0"/><stop offset=".72" stop-color="#b54c7d"/><stop offset="1" stop-color="#733153"/></linearGradient>
<linearGradient id="edge" x2="1" y2=".7"><stop stop-color="#ffe4bd"/><stop offset=".25" stop-color="#eab082"/><stop offset=".53" stop-color="#a75c62"/><stop offset=".76" stop-color="#f8c394"/><stop offset="1" stop-color="#b77363"/></linearGradient>
<linearGradient id="metal" x2="1" y2="1"><stop stop-color="#ffc0d4"/><stop offset=".26" stop-color="#db719c"/><stop offset=".53" stop-color="#96375f"/><stop offset=".75" stop-color="#f39bb9"/><stop offset="1" stop-color="#a5436d"/></linearGradient>
<radialGradient id="sky"><stop stop-color="#f6a2b9"/><stop offset=".48" stop-color="#bb5e8c"/><stop offset="1" stop-color="#572643"/></radialGradient>
<radialGradient id="light"><stop stop-color="#ffe4c7"/><stop offset=".36" stop-color="#f6a4b8"/><stop offset="1" stop-color="#9c4775"/></radialGradient>
<linearGradient id="floor" x2=".1" y2="1"><stop stop-color="#dc87a8"/><stop offset="1" stop-color="#572440"/></linearGradient>
<radialGradient id="gem"><stop stop-color="#ffe7eb"/><stop offset=".3" stop-color="#ff94b9"/><stop offset=".75" stop-color="#d84d8a"/><stop offset="1" stop-color="#92285e"/></radialGradient>
<g id="fl" fill="url(#metal)" stroke="url(#edge)" stroke-width="1.2">
<ellipse cy="-8" rx="5.5" ry="10"/><ellipse cy="-8" rx="5.5" ry="10" transform="rotate(60)"/><ellipse cy="-8" rx="5.5" ry="10" transform="rotate(120)"/><ellipse cy="-8" rx="5.5" ry="10" transform="rotate(180)"/><ellipse cy="-8" rx="5.5" ry="10" transform="rotate(240)"/><ellipse cy="-8" rx="5.5" ry="10" transform="rotate(300)"/><circle r="4" fill="url(#edge)"/></g>
<g id="spark" fill="url(#edge)"><path d="M0 -12 Q2 -2 10 0 Q2 2 0 12 Q-2 2 -10 0 Q-2 -2 0 -12Z"/></g>
</defs>'''
def wrap(view,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">{defs}{body}</svg>'
r=random.Random(36)
bg=['<rect width="1600" height="900" fill="url(#sky)"/>',
 '<ellipse cx="800" cy="375" rx="460" ry="430" fill="url(#light)" opacity=".7"/>',
 '<path d="M0 654 Q380 610 800 643 Q1220 610 1600 654 V900 H0Z" fill="url(#floor)"/>']
for _ in range(220):
 x=r.randrange(1600);y=r.randrange(650);s=r.choice([1,1.5,2,3])
 bg.append(f'<circle cx="{x}" cy="{y}" r="{s}" fill="#ffddbd" opacity="{r.uniform(.18,.68):.2f}"/>')
# Palace wings and recessed jali windows.
for side in [False,True]:
 bg.append('<g '+('transform="translate(1600 0) scale(-1 1)"' if side else '')+'>')
 bg.append('<path d="M0 358 L510 405 V650 H0Z" fill="url(#wall)" stroke="url(#edge)" stroke-width="5"/>')
 bg.append('<path d="M0 350 L514 396 V414 L0 369Z" fill="url(#edge)"/>')
 for x in range(12,500,73):
  y=411+x*.08
  bg.append(f'<g transform="translate({x} {y:.1f})"><path d="M0 170 V48 A30 30 0 0 1 60 48 V170Z" fill="#753252" stroke="url(#edge)" stroke-width="4"/><path d="M7 163 V49 A23 23 0 0 1 53 49 V163Z" fill="url(#light)" opacity=".8"/>')
  for xx in [15,25,35,45]:bg.append(f'<path d="M{xx} 39 V162" stroke="#a95776" stroke-width="1.5"/>')
  for yy in range(57,163,14):bg.append(f'<path d="M8 {yy} H52" stroke="#a95776" stroke-width="1.5"/>')
  bg.append('</g>')
 # Domed chhatris
 for x,y,sc in [(35,292,1.3),(244,320,.92),(402,359,.64)]:
  bg.append(f'<g transform="translate({x} {y}) scale({sc})"><path d="M-42 30 H42 V83 H-42Z" fill="url(#wall)" stroke="url(#edge)" stroke-width="3"/><path d="M-31 76 V46 A12 12 0 0 1 -7 46 V76 M7 76 V46 A12 12 0 0 1 31 46 V76" fill="#783252" stroke="url(#edge)" stroke-width="2"/><path d="M-53 29 Q-48 4 -21 -7 Q-4 -16 0 -33 Q4 -16 21 -7 Q48 4 53 29Z" fill="url(#metal)" stroke="url(#edge)" stroke-width="3"/><path d="M-56 30 H56 M0 -33 V-48" stroke="url(#edge)" stroke-width="4"/><circle cy="-48" r="4" fill="url(#edge)"/></g>')
 bg.append('</g>')
for y in [670,694,725,765,817,880]:
 bg.append(f'<path d="M0 {y} Q800 {y-30} 1600 {y}" fill="none" stroke="#f6a9be" stroke-width="2" opacity=".36"/>')
for x in range(-400,2100,150):bg.append(f'<path d="M800 640 L{x} 900" stroke="#e997af" stroke-width="1.5" opacity=".22"/>')
(out/'palace-backdrop.svg').write_text(wrap('0 0 1600 900',''.join(bg)),encoding='utf-8')
# The arch and glowing courtyard remain in place while the two doors swing out.
portal=['<path d="M94 640 V307 A216 216 0 0 1 526 307 V640Z" fill="url(#light)"/>',
 '<circle cx="310" cy="262" r="102" fill="#ffd9c6" opacity=".36"/>',
 '<path d="M104 506 Q160 465 202 481 L202 421 Q224 390 245 421 V473 H275 V395 Q310 358 345 395 V473 H375 V421 Q396 390 418 421 V481 Q460 465 516 506 V640 H104Z" fill="#a34e76" opacity=".65"/>',
 '<path d="M104 568 Q310 521 516 568 V640 H104Z" fill="#b96385"/>',
 '<path d="M104 610 Q310 570 516 610 M104 625 Q310 594 516 625" stroke="#f8b9bc" fill="none" stroke-width="2" opacity=".7"/>',
 '<path d="M59 650 V310 A251 251 0 0 1 561 310 V650 H516 V310 A206 206 0 0 0 104 310 V650Z" fill="url(#wall)" stroke="url(#edge)" stroke-width="4"/>',
 '<path d="M72 642 V310 A238 238 0 0 1 548 310 V642 M87 641 V310 A223 223 0 0 1 533 310 V641" fill="none" stroke="url(#edge)" stroke-width="3"/>']
for deg in range(0,181,10):
 a=math.radians(deg);x=310+229*math.cos(a);y=310-229*math.sin(a)
 portal.append(f'<use href="#fl" transform="translate({x:.1f} {y:.1f}) scale(.48)"/>')
for x in [58,516]:
 portal.append(f'<g transform="translate({x} 0)"><rect x="-5" y="298" width="51" height="340" rx="6" fill="url(#wall)" stroke="url(#edge)" stroke-width="3"/><rect x="4" y="318" width="32" height="302" rx="10" fill="url(#metal)" stroke="url(#edge)" stroke-width="2"/>')
 for xx in [11,20,29]:portal.append(f'<path d="M{xx} 330 V608" stroke="#ffb3ca" stroke-width="2" opacity=".62"/>')
 for yy in [294,307,621,636]:portal.append(f'<rect x="-10" y="{yy}" width="61" height="10" rx="3" fill="url(#edge)"/>')
 portal.append('</g>')
portal.append('<path d="M40 650 H580 L602 668 H18Z" fill="url(#wall)" stroke="url(#edge)" stroke-width="3"/><path d="M10 670 H610 L619 684 H1Z" fill="url(#metal)" stroke="url(#edge)" stroke-width="2"/>')
portal.append('<g transform="translate(310 55)"><path d="M-34 12 L-42 -14 L-20 -2 L0 -26 L20 -2 L42 -14 L34 12Z" fill="url(#edge)" stroke="#f6b7bd" stroke-width="2"/><rect x="-35" y="10" width="70" height="9" rx="4" fill="url(#metal)" stroke="url(#edge)" stroke-width="2"/><circle cy="-26" r="5" fill="url(#gem)"/><circle cx="-41" cy="-14" r="4" fill="url(#gem)"/><circle cx="41" cy="-14" r="4" fill="url(#gem)"/></g>')
for x in [76,544]:
 portal.append(f'<use href="#fl" transform="translate({x} 299) scale(1.05)"/><use href="#fl" transform="translate({x} 631) scale(.8)"/>')
(out/'palace-portal.svg').write_text(wrap('0 0 620 700',''.join(portal)),encoding='utf-8')
# One continuous gate drawing, clipped into two matching hinged leaves.
door=['<path d="M104 640 V310 A206 206 0 0 1 516 310 V640Z" fill="#8c345b" opacity=".43"/>']
for mirror in [False,True]:
 door.append('<g '+('transform="translate(620 0) scale(-1 1)"' if mirror else '')+'>')
 door.append('<path d="M109 633 V310 A201 201 0 0 1 306 109 V633Z" fill="none" stroke="url(#edge)" stroke-width="7"/>')
 for x in [124,151,178,205,232,259,286]:
  top=310-math.sqrt(max(0,198**2-(x-310)**2))
  door.append(f'<path d="M{x} {top:.1f} V630" stroke="#833554" stroke-width="7"/><path d="M{x-1} {top:.1f} V630" stroke="url(#metal)" stroke-width="4"/><path d="M{x-1} {top:.1f} V630" stroke="#f7b3bf" stroke-width="1"/>')
 for yy in [305,326,505,527,613]:
  door.append(f'<path d="M112 {yy} H305" stroke="#823350" stroke-width="10"/><path d="M112 {yy-2} H305" stroke="url(#edge)" stroke-width="4"/>')
 # paired scrollwork in two panels
 for cy in [250,416,567]:
  for cx in [162,230,280]:
   door.append(f'<g transform="translate({cx} {cy})"><path d="M0 40 C-28 19 -28 -18 -8 -22 C8 -26 18 -10 9 0 C2 8 -9 2 -6 -5 M0 40 C28 19 28 -18 8 -22 C-8 -26 -18 -10 -9 0" fill="none" stroke="#78304f" stroke-width="6"/><path d="M0 40 C-28 19 -28 -18 -8 -22 C8 -26 18 -10 9 0 C2 8 -9 2 -6 -5 M0 40 C28 19 28 -18 8 -22 C-8 -26 -18 -10 -9 0" fill="none" stroke="url(#edge)" stroke-width="2.5"/></g>')
 for cx in [135,190,245,295]:
  door.append(f'<use href="#fl" transform="translate({cx} 316) scale(.46)"/>')
 door.append('</g>')
door.append('<path d="M310 426 C292 407 263 391 263 367 C263 342 292 338 310 360 C328 338 357 342 357 367 C357 391 328 410 310 426Z" fill="url(#gem)" stroke="url(#edge)" stroke-width="6"/><path d="M310 412 C295 397 275 383 275 368" fill="none" stroke="#ffd5dd" stroke-width="2" opacity=".8"/>')
(out/'palace-door-left.svg').write_text(wrap('0 0 620 700','<defs><clipPath id="half"><rect width="310" height="700"/></clipPath><clipPath id="arch"><path d="M104 640 V310 A206 206 0 0 1 516 310 V640Z"/></clipPath></defs><g clip-path="url(#half)"><g clip-path="url(#arch)">'+''.join(door)+'</g></g>'),encoding='utf-8')
(out/'palace-door-right.svg').write_text(wrap('0 0 620 700','<defs><clipPath id="half"><rect x="310" width="310" height="700"/></clipPath><clipPath id="arch"><path d="M104 640 V310 A206 206 0 0 1 516 310 V640Z"/></clipPath></defs><g clip-path="url(#half)"><g clip-path="url(#arch)">'+''.join(door)+'</g></g>'),encoding='utf-8')
# A portrait composition keeps the palace details visible on narrow screens.
mobile=['<rect width="440" height="900" fill="url(#sky)"/>',
 '<ellipse cx="220" cy="400" rx="220" ry="390" fill="url(#light)" opacity=".45"/>',
 '<path d="M0 650 Q220 610 440 650 V900 H0Z" fill="url(#floor)"/>']
for _ in range(95):
 x=r.randrange(440);y=r.randrange(680)
 mobile.append(f'<circle cx="{x}" cy="{y}" r="{r.choice([1,1.5,2])}" fill="#ffd8b2" opacity=".55"/>')
for flip in [False,True]:
 mobile.append('<g '+('transform="translate(440 0) scale(-1 1)"' if flip else '')+'>')
 mobile.append('<path d="M0 364 L54 386 V665 H0Z" fill="url(#wall)" stroke="url(#edge)" stroke-width="3"/>')
 mobile.append('<path d="M-28 350 Q-27 331 -6 317 Q8 306 12 287 Q16 306 30 317 Q53 331 52 350Z" fill="url(#metal)" stroke="url(#edge)" stroke-width="3"/>')
 mobile.append('<path d="M-30 353 H55 M-25 362 H57 M12 289 V279" stroke="url(#edge)" stroke-width="4"/>')
 for x in [1,24]:
  for y in [389,480,570]:
   mobile.append(f'<path d="M{x} {y+70} V{y+18} A10 10 0 0 1 {x+20} {y+18} V{y+70}Z" fill="url(#light)" stroke="url(#edge)" stroke-width="2"/><path d="M{x+10} {y+12} V{y+69} M{x+1} {y+35} H{x+19}" stroke="#9b496b" stroke-width="1.5"/>')
 mobile.append('<path d="M0 380 L57 393 M0 469 L57 482 M0 560 L57 573 M0 654 L57 668" stroke="url(#edge)" stroke-width="5"/>')
 # Hanging gilded lanterns.
 mobile.append('<path d="M27 0 V151 M58 0 V100" stroke="url(#edge)" stroke-width="1.5" opacity=".85"/>')
 for x,y,s in [(27,157,1),(58,105,.65)]:
  mobile.append(f'<g transform="translate({x} {y}) scale({s})"><ellipse cy="18" rx="25" ry="37" fill="url(#light)" opacity=".55"/><path d="M-15 3 L0 -10 L15 3 L11 8 H-11Z" fill="url(#edge)"/><path d="M-11 8 L-8 33 L0 40 L8 33 L11 8Z" fill="url(#gem)" stroke="url(#edge)" stroke-width="2"/><path d="M0 8 V39 M-8 33 H8" stroke="url(#edge)" stroke-width="2"/><circle cy="43" r="3" fill="url(#edge)"/></g>')
 mobile.append('</g>')
for y in [688,722,770,834,895]:
 mobile.append(f'<path d="M0 {y} Q220 {y-27} 440 {y}" fill="none" stroke="#ef9db4" stroke-width="1.5" opacity=".45"/>')
(out/'palace-mobile.svg').write_text(wrap('0 0 440 900',''.join(mobile)),encoding='utf-8')
print('Built palace artwork')
