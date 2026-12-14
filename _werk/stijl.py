#!/usr/bin/env python3
"""Zet de pagina's van de site in de nieuwe (speelse) stijl. Alleen vorm; teksten blijven letterlijk.
Gebruik: python3 stijl.py <map met oude .dc.html> <doelmap>   (Home komt uit maak3.py)"""
import re,sys,html
from pathlib import Path
bron,doel=Path(sys.argv[1]),Path(sys.argv[2])
home=(doel/'Main.dc.html').read_text(encoding='utf-8')
bal=re.search(r'<image href="(data:image/webp;base64,[^"]+)"',home).group(1)
D="font-family: 'Bricolage Grotesque', 'Outfit', sans-serif"
CSS='''
.s-kaart{transition:transform .18s ease, box-shadow .18s ease}
a.s-kaart:hover{transform:translateY(-5px) rotate(-1deg);box-shadow:0 20px 38px rgba(18,38,63,.14)}
.s-knop{transition:transform .18s ease}
.s-knop:hover{transform:translateY(-2px) rotate(-1deg)}
.s-bal{animation:s-val 2.2s .3s both}
.s-schaduw{animation:s-schaduw 2.2s .3s both}
@keyframes s-val{0%{transform:translateY(-520px) rotate(200deg);animation-timing-function:ease-in}40%{transform:translateY(0) rotate(90deg);animation-timing-function:ease-out}58%{transform:translateY(-90px) rotate(50deg);animation-timing-function:ease-in}76%{transform:translateY(0) rotate(20deg);animation-timing-function:ease-out}87%{transform:translateY(-26px) rotate(8deg);animation-timing-function:ease-in}100%{transform:none}}
@keyframes s-schaduw{0%{transform:scale(.4);opacity:.15}40%{transform:none;opacity:1}58%{transform:scale(.8);opacity:.7}76%{transform:none;opacity:1}87%{transform:scale(.93);opacity:.9}100%{transform:none;opacity:1}}
@media (prefers-reduced-motion: reduce){.s-bal,.s-schaduw{animation:none}}
@media (max-width: 820px){.s-balvak{display:none}}
'''
DECOR=f'''<svg aria-hidden="true" viewBox="0 0 1440 520" preserveAspectRatio="xMidYMid slice" style="position: absolute; inset: 0; width: 100%; height: 100%">
<g transform="rotate(-10 720 260)" fill="none" stroke="#0E7C66" stroke-opacity=".14" stroke-width="4"><rect x="130" y="40" width="1320" height="580"></rect><path d="M790 40V620M330 40V620M1250 40V620M330 330H1250"></path></g>
<circle cx="1330" cy="40" r="230" fill="#D5EDDD"></circle>
</svg>
<div class="s-balvak" aria-hidden="true" style="position: absolute; right: max(40px, calc(50% - 500px)); bottom: 78px; width: 96px">
<svg class="s-bal" width="96" height="96" viewBox="0 0 100 100" style="display: block"><image href="{bal}" x="0" y="0" width="100" height="100"></image></svg>
<span class="s-schaduw" style="display: block; width: 62px; height: 7px; margin: 0 auto; border-radius: 50%; background: rgba(18,38,63,.16)"></span>
</div>'''
def tekst(s):
    s=s[s.index('</helmet>'):s.index('</x-dc>')]
    s=re.sub(r'<svg.*?</svg>','',s,flags=re.S); s=re.sub(r'<br ?/?>',' ',s)
    return [t for t in (html.unescape(x).replace('\xa0',' ').strip() for x in re.split(r'<[^>]+>',s)) if t]
for naam in 'Waarom Herken Waarvoor Hoe OverOns Apps Demo'.split():
    s=(bron/f'{naam}.dc.html').read_text(encoding='utf-8'); oud=s
    def om(a,b,n=None,minstens=1):
        global s
        k=s.count(a)
        assert (k==n) if n is not None else (k>=minstens),(naam,a,k)
        s=s.replace(a,b)
    om('family=Outfit:wght@300;400;500;600;700&amp;family=Inter:wght@400;500;600;700&amp;display=swap','family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&amp;family=Outfit:wght@300;400;500;600;700&amp;family=Inter:wght@400;500;600;700&amp;display=swap',1)
    om('</style>',CSS+'</style>',1)
    # koppen
    om("max-width: 774px; font-family: 'Outfit', sans-serif; font-size: clamp(36px, 4.32vw, 58px); line-height: 1.1; font-weight: 300; letter-spacing: -0.02em",f"max-width: 820px; {D}; font-size: clamp(38px, 5.2vw, 70px); line-height: 1; font-weight: 800; letter-spacing: -0.035em",1)
    om("font-family: 'Outfit', sans-serif; font-size: clamp(29px, 3.06vw, 40px); line-height: 1.15; font-weight: 300; letter-spacing: -0.015em",f"{D}; font-size: clamp(30px, 3.9vw, 52px); line-height: 1.02; font-weight: 800; letter-spacing: -0.03em",minstens=0)
    for px in ('23px','25px'):
        s=s.replace(f"font-family: 'Outfit', sans-serif; font-size: {px}; line-height: 1.25; font-weight: 400; letter-spacing: -0.01em",f"{D}; font-size: {px}; line-height: 1.2; font-weight: 700; letter-spacing: -0.02em")
    # opening: baanlijnen, vallende bal, schuine onderkant
    a='<header style="position: relative; overflow: hidden; background: #E4F4EA; padding-top: 74px">'
    i=s.index(a); j=s.index('<div style="position: relative;',i)
    assert re.fullmatch(r'\s*(<div aria-hidden="true"[^>]*></div>\s*)*',s[i+len(a):j]),naam
    s=s[:i]+'<header style="position: relative; overflow: hidden; background: #E4F4EA; padding-top: 74px; padding-bottom: 44px; clip-path: polygon(0 0, 100% 0, 100% calc(100% - 52px), 0 100%)">\n'+DECOR+'\n'+s[j:]
    om('letter-spacing: .06em; font-size: 14px; padding: 8px 14px; border-radius: 899px">','letter-spacing: .14em; font-size: 13px; padding: 8px 14px; border-radius: 899px">',minstens=0)
    # kaarten: zachte schaduw in plaats van lijn
    for r in ('18px','22px'):
        s=s.replace(f'background: #fff; border: 1px solid #E3EAE5; border-radius: {r}',f'background: #fff; border: 1px solid #EEF3EF; box-shadow: 0 12px 28px rgba(18,38,63,.07); border-radius: {r}')
    s=re.sub(r'<a (href="[^"]*") style="(color: #12263F; text-decoration: none; background: #fff; border: 1px solid #EEF3EF;)',r'<a \1 class="s-kaart" style="\2',s)
    # slotblok: groen en licht gekanteld in plaats van donkerblauw
    if naam!='Demo':
        om('<div style="background: #12263F; color: #fff; border-radius: 29px; padding: 47px; display: flex; flex-wrap: wrap; align-items: center; gap: 25px; position: relative; overflow: hidden">','<div style="background: #0E7C66; color: #fff; border-radius: 29px; padding: 47px; display: flex; flex-wrap: wrap; align-items: center; gap: 25px; position: relative; overflow: hidden; transform: rotate(-1deg); box-shadow: 0 22px 44px rgba(14,124,102,.22)">',1)
        s=s.replace('border-radius: 50%; background: #1B3550;','border-radius: 50%; background: #17917A;')
    assert tekst(oud)==tekst(s),naam
    (doel/f'{naam}.dc.html').write_text(s,encoding='utf-8')
    print(naam,'ok',len(tekst(s)),'tekstdelen gelijk; navy over:',s.count('background: #12263F'))
