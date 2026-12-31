from pathlib import Path
import random
hero=Path('assets/scenes/01-bear.svg').read_text(encoding='utf-8')
hero=hero.replace('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 700" role="img">','<svg x="-30" y="485" width="1140" height="1050" viewBox="0 0 760 700">',1)
r=random.Random(21)
stars=[]
for i in range(210):
 x,y=r.randint(18,1062),r.randint(35,1890)
 stars.append(f'<circle cx="{x}" cy="{y}" r="{r.uniform(1,2.5):.1f}" fill="#f6cb9b" opacity="{r.uniform(.18,.65):.2f}"/>')
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">
<defs><radialGradient id="wpBackground" cx="52%" cy="43%" r="70%"><stop stop-color="#a3547f"/><stop offset=".45" stop-color="#6b3058"/><stop offset="1" stop-color="#28152e"/></radialGradient>
<linearGradient id="wpGold" x2="1" y2="1"><stop stop-color="#fff0c4"/><stop offset="1" stop-color="#df9d82"/></linearGradient></defs>
<rect width="1080" height="1920" fill="url(#wpBackground)"/>
<rect x="27" y="28" width="1026" height="1864" rx="42" fill="none" stroke="#efbd8f" stroke-width="2" opacity=".65"/>
'''+''.join(stars)+'''
<g text-anchor="middle" font-family="Segoe UI,Arial,sans-serif" fill="#f6c99d" font-size="23" letter-spacing="7"><text x="540" y="226">A NEW YEAR LOVE STORY</text></g>
<path d="M390 264 H690" stroke="#efbd8f" stroke-width="2" opacity=".8"/>
<g text-anchor="middle" font-family="Georgia,Times New Roman,serif">
<text x="540" y="365" font-size="88" fill="#fff1e0" letter-spacing="-4">Happy New Year</text>
<text x="540" y="474" font-size="108" font-style="italic" fill="#ffabc5" letter-spacing="-5">My Rusmlai</text>
</g>
'''+hero+'''
<path d="M345 1558 Q540 1592 735 1558" fill="none" stroke="#edbb93" stroke-width="2"/>
<g text-anchor="middle" fill="#ffe3e7">
<text x="540" y="1653" font-family="Georgia,Times New Roman,serif" font-size="42" font-style="italic">Forever, my love.</text>
<text x="540" y="1722" font-family="Nirmala UI,Mangal,sans-serif" font-size="31">तुम्हारे साथ हर नया साल खूबसूरत है।</text>
<text x="540" y="1793" font-family="Segoe UI,Arial,sans-serif" fill="#f6c99d" font-size="25" letter-spacing="7">✦  2027  ✦</text>
</g></svg>'''
Path('assets/wallpaper.svg').write_text(svg,encoding='utf-8')
print('Built assets/wallpaper.svg')
