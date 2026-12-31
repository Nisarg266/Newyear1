from pathlib import Path
import random
random.seed(12)
p=Path("assets"); p.mkdir(exist_ok=True)
defs='''<defs>
<radialGradient id="back" cx="45%" cy="36%" r="70%"><stop stop-color="#fff8e9"/><stop offset=".62" stop-color="#ffdce1"/><stop offset="1" stop-color="#f3b4c6"/></radialGradient>
<radialGradient id="fur" cx="33%" cy="23%" r="80%"><stop stop-color="#f8d5a5"/><stop offset=".43" stop-color="#eab783"/><stop offset=".78" stop-color="#d19461"/><stop offset="1" stop-color="#ad6848"/></radialGradient>
<radialGradient id="cream" cx="35%" cy="25%" r="85%"><stop stop-color="#fff0d2"/><stop offset=".7" stop-color="#f3cea1"/><stop offset="1" stop-color="#d89b6f"/></radialGradient>
<linearGradient id="heart" x2=".8" y2="1"><stop stop-color="#ff9db4"/><stop offset=".42" stop-color="#ed6089"/><stop offset="1" stop-color="#be3868"/></linearGradient>
<linearGradient id="ribbon" x2=".7" y2="1"><stop stop-color="#ffc4d2"/><stop offset=".5" stop-color="#f2739a"/><stop offset="1" stop-color="#b93565"/></linearGradient>
<linearGradient id="leaf" x2="1" y2="1"><stop stop-color="#9eac7d"/><stop offset="1" stop-color="#587452"/></linearGradient>
<radialGradient id="blush"><stop stop-color="#f47d84" stop-opacity=".82"/><stop offset="1" stop-color="#f47d84" stop-opacity="0"/></radialGradient>
<filter id="shadow" x="-30%" y="-30%" width="160%" height="170%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".48" numOctaves="3" stitchTiles="stitch"/></filter>
<path id="h" d="M0 8 C-24 -7 -22 -23 -10 -25 C-3 -27 1 -22 3 -17 C8 -28 21 -27 26 -18 C34 -3 12 12 3 18 Z"/>
<g id="flower"><g fill="#fff2dd" stroke="#edb8ac" stroke-width=".7"><ellipse cy="-10" rx="5" ry="9"/><ellipse cy="-10" rx="5" ry="9" transform="rotate(60)"/><ellipse cy="-10" rx="5" ry="9" transform="rotate(120)"/><ellipse cy="-10" rx="5" ry="9" transform="rotate(180)"/><ellipse cy="-10" rx="5" ry="9" transform="rotate(240)"/><ellipse cy="-10" rx="5" ry="9" transform="rotate(300)"/></g><circle r="5" fill="#e9ac52"/><circle cx="-1" cy="-1" r="2" fill="#ffe1a1"/></g>
<g id="spark" fill="#d39951"><path d="M0 -12 Q2 -2 10 0 Q2 2 0 12 Q-2 2 -10 0 Q-2 -2 0 -12Z"/></g>
</defs>'''
bear='''<g stroke-linejoin="round">
<ellipse cx="310" cy="477" rx="155" ry="24" fill="#a65d60" opacity=".22" filter="url(#shadow)"/>
<!-- ears -->
<g fill="url(#fur)" stroke="#bf8057" stroke-width="2"><ellipse cx="214" cy="177" rx="48" ry="49" transform="rotate(-19 214 177)"/><ellipse cx="405" cy="177" rx="48" ry="49" transform="rotate(19 405 177)"/></g>
<g fill="url(#cream)" stroke="#c58c66" stroke-width="1.5"><ellipse cx="215" cy="177" rx="28" ry="29" transform="rotate(-19 215 177)"/><ellipse cx="404" cy="177" rx="28" ry="29" transform="rotate(19 404 177)"/></g>
<!-- body -->
<ellipse cx="310" cy="367" rx="103" ry="104" fill="url(#fur)" stroke="#b97850" stroke-width="2"/>
<ellipse cx="310" cy="374" rx="69" ry="75" fill="url(#cream)" opacity=".85"/>
<g fill="url(#fur)" stroke="#b97850" stroke-width="2"><ellipse cx="216" cy="349" rx="34" ry="67" transform="rotate(28 216 349)"/><ellipse cx="403" cy="349" rx="34" ry="67" transform="rotate(-28 403 349)"/></g>
<!-- head -->
<path d="M190 226 C190 163 237 128 309 128 C380 128 429 170 430 230 C434 286 384 318 310 320 C236 320 188 286 190 226Z" fill="url(#fur)" stroke="#bd8059" stroke-width="2"/>
<path d="M207 213 Q215 155 292 141" fill="none" stroke="#ffe5be" stroke-width="4" stroke-linecap="round" opacity=".65"/>
<g fill="url(#blush)"><ellipse cx="231" cy="258" rx="28" ry="18"/><ellipse cx="387" cy="258" rx="28" ry="18"/></g>
<g fill="#38262a"><ellipse cx="259" cy="224" rx="9" ry="12"/><ellipse cx="361" cy="224" rx="9" ry="12"/></g>
<g fill="#fff4e2"><circle cx="256" cy="220" r="3"/><circle cx="358" cy="220" r="3"/></g>
<ellipse cx="310" cy="261" rx="42" ry="29" fill="url(#cream)" stroke="#d9a676" stroke-width="1"/>
<path d="M296 248 Q296 242 310 242 Q325 242 324 248 Q320 256 311 259 Q303 257 296 248Z" fill="#573336"/>
<path d="M302 246 Q309 243 316 246" stroke="#a66d63" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M310 257 V264 Q300 277 290 265 M310 264 Q321 277 331 265" fill="none" stroke="#80504a" stroke-width="2.2" stroke-linecap="round"/>
<!-- bow -->
<g fill="url(#ribbon)" stroke="#b9466c" stroke-width="1.4"><path d="M306 315 Q281 296 263 307 Q253 319 266 332 Q284 337 308 322Z"/><path d="M315 315 Q339 296 357 307 Q367 320 353 332 Q333 337 313 322Z"/><path d="M300 321 L283 351 L299 346 L306 354 L315 325Z"/><path d="M319 322 L339 350 L324 345 L316 353 L307 325Z"/><ellipse cx="310" cy="319" rx="12" ry="11"/></g>
<!-- heart cushion -->
<path d="M309 443 C294 429 249 403 249 375 C249 349 278 338 298 353 L310 366 C326 341 355 342 370 359 C395 390 354 423 309 443Z" fill="url(#heart)" stroke="#bd4770" stroke-width="2"/>
<path d="M261 374 Q263 357 280 355" stroke="#ffc0d0" stroke-width="4" fill="none" stroke-linecap="round"/>
<path d="M263 384 Q269 408 308 433 Q344 413 362 385" fill="none" stroke="#ffd0db" stroke-width="1.6" stroke-dasharray="3 5" opacity=".85"/>
<g fill="url(#fur)" stroke="#b97850" stroke-width="1.8"><ellipse cx="248" cy="384" rx="27" ry="24" transform="rotate(-24 248 384)"/><ellipse cx="372" cy="384" rx="27" ry="24" transform="rotate(24 372 384)"/>
<ellipse cx="237" cy="447" rx="47" ry="42" transform="rotate(-18 237 447)"/><ellipse cx="383" cy="447" rx="47" ry="42" transform="rotate(18 383 447)"/></g>
<g fill="url(#cream)" stroke="#c98f67" stroke-width="1.3"><ellipse cx="234" cy="451" rx="29" ry="25" transform="rotate(-18 234 451)"/><ellipse cx="386" cy="451" rx="29" ry="25" transform="rotate(18 386 451)"/></g>
<g fill="#d8a078" opacity=".7"><ellipse cx="222" cy="442" rx="5" ry="6"/><ellipse cx="234" cy="439" rx="5" ry="6"/><ellipse cx="246" cy="442" rx="5" ry="6"/><ellipse cx="374" cy="442" rx="5" ry="6"/><ellipse cx="386" cy="439" rx="5" ry="6"/><ellipse cx="398" cy="442" rx="5" ry="6"/></g>
<path d="M198 240 Q199 263 212 276 M408 278 Q424 260 423 239" stroke="#a9694b" fill="none" stroke-width="1.4" stroke-dasharray="3 4" opacity=".7"/>
</g>'''
scene=['''<ellipse cx="315" cy="281" rx="235" ry="241" fill="url(#back)"/>
<ellipse cx="315" cy="281" rx="225" ry="231" fill="none" stroke="#fff1dc" stroke-width="2" stroke-dasharray="3 7"/>
<path d="M105 463 Q308 438 518 463 Q469 510 309 517 Q151 508 105 463Z" fill="#eeb2b6" opacity=".65"/>''']
for x,y,s in [(102,143,.75),(500,111,1),(535,211,.6),(132,259,.55),(452,70,.5),(83,337,.7),(526,326,.8),(166,91,.5),(465,285,.5)]:
 scene.append(f'<use href="#spark" transform="translate({x} {y}) scale({s})"/>')
for x,y,s,r in [(104,206,.48,-20),(500,183,.52,18),(148,130,.32,-15),(477,244,.34,12)]:
 scene.append(f'<use href="#h" fill="url(#heart)" transform="translate({x} {y}) rotate({r}) scale({s})"/>')
scene.append(bear)
# botanical sprays at edges
for side in [0,1]:
 scene.append('<g transform="'+('translate(620 0) scale(-1 1)' if side else '')+'">')
 scene.append('<path d="M185 486 Q117 470 89 394 M161 479 Q107 465 78 442 M143 472 Q118 440 119 411" fill="none" stroke="#718561" stroke-width="3" stroke-linecap="round"/>')
 for x,y,r in [(99,411,-55),(106,426,30),(116,443,-48),(124,452,35),(137,465,-60),(91,451,-60),(108,461,25),(122,427,30),(153,474,30)]:
  scene.append(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="13" fill="url(#leaf)" transform="rotate({r} {x} {y})"/>')
 for x,y,s in [(88,395,.82),(78,441,.68),(118,407,.66),(144,455,.53)]:
  scene.append(f'<use href="#flower" transform="translate({x} {y}) scale({s})"/>')
 scene.append('</g>')
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 550" role="img" aria-label="A plush teddy bear holding a pink heart among flowers">'+defs+''.join(scene)+'</svg>'
(p/'teddy-garden.svg').write_text(svg,encoding='utf-8')
# Individual illustrated stationery icons for the other chapters
icons={
'letter': '<g transform="rotate(-8 150 150)"><rect x="65" y="65" width="170" height="145" rx="9" fill="#fff4dc" stroke="#c98d74" stroke-width="3"/><path d="M85 91 H210 M85 105 H180 M85 119 H199" stroke="#d3a690" stroke-width="4" stroke-linecap="round"/><path d="M46 125 L150 184 L254 125 V230 Q254 240 244 240 H56 Q46 240 46 230Z" fill="#f49eb5" stroke="#b96a83" stroke-width="3"/><path d="M47 234 L122 174 M253 234 L179 174" stroke="#c97690" stroke-width="3"/><use href="#h" transform="translate(147 180) scale(.68)" fill="url(#heart)"/></g>',
'memories':'<g transform="rotate(-12 150 150)"><rect x="58" y="51" width="164" height="188" rx="7" fill="#fff8e9" stroke="#c8977f" stroke-width="3"/><rect x="70" y="65" width="140" height="132" rx="3" fill="#f8bfca"/><circle cx="174" cy="94" r="17" fill="#fff1c7"/><path d="M70 181 Q106 123 142 165 Q177 126 210 164 V197 H70Z" fill="#d88da2"/><path d="M70 191 Q106 154 155 179 Q181 157 210 176 V197 H70Z" fill="#b5748b"/><path d="M105 215 H174" stroke="#d9a894" stroke-width="4" stroke-linecap="round"/></g>',
'wishes':'<g><path d="M150 209 L87 156 Q50 112 84 85 Q113 61 150 102 Q185 61 215 85 Q249 113 212 156Z" fill="url(#heart)" stroke="#bf5075" stroke-width="3"/><path d="M83 110 Q88 91 107 90" stroke="#ffc5d1" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M150 211 Q132 239 153 253" fill="none" stroke="#ac7880" stroke-width="3"/></g>',
'promise':'<g><path d="M66 165 L91 120 L124 135 L150 113 Q163 107 179 119 L216 144 L237 134 L253 167 L220 187 L191 170 L158 204 Q148 214 136 202 L107 179 L92 187Z" fill="#efb58e" stroke="#b67d60" stroke-width="3"/><path d="M150 114 L129 135 Q116 150 129 158 Q137 163 152 149 L166 138 L208 175 M135 179 L158 201 M149 168 L174 191 M165 158 L191 179" stroke="#b67d60" stroke-width="3" fill="none" stroke-linecap="round"/><use href="#h" transform="translate(147 78) scale(.7)" fill="url(#heart)"/></g>',
'dreams':'<g><path d="M171 53 A88 88 0 1 0 240 191 A77 77 0 0 1 171 53Z" fill="#f6d38f" stroke="#c99853" stroke-width="3"/><use href="#spark" transform="translate(197 95) scale(1.4)"/><use href="#spark" transform="translate(231 126) scale(.8)"/><use href="#spark" transform="translate(170 148) scale(.7)"/></g>',
'flowers':'<g><path d="M150 232 Q146 152 106 105 M151 232 Q184 153 198 102 M150 231 Q150 145 150 83" stroke="#728361" stroke-width="5" fill="none"/><g fill="url(#leaf)"><ellipse cx="123" cy="172" rx="12" ry="28" transform="rotate(-48 123 172)"/><ellipse cx="177" cy="171" rx="12" ry="28" transform="rotate(48 177 171)"/></g><use href="#flower" transform="translate(105 105) scale(2.1)"/><use href="#flower" transform="translate(198 101) scale(2.1)"/><use href="#flower" transform="translate(150 80) scale(2.3)"/><path d="M119 206 L150 246 L181 206Z" fill="#ef9ab1" stroke="#c56b89" stroke-width="2"/></g>'
}
for name,art in icons.items():
 (p/(name+'.svg')).write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300">'+defs+'<circle cx="150" cy="150" r="130" fill="url(#back)"/><circle cx="150" cy="150" r="119" fill="none" stroke="#fff4df" stroke-width="2" stroke-dasharray="3 6"/>'+art+'<use href="#spark" transform="translate(48 98) scale(.6)"/><use href="#spark" transform="translate(249 205) scale(.6)"/></svg>',encoding='utf-8')
