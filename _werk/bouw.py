#!/usr/bin/env python3
"""Zet de canvas-pagina's (.dc.html) om naar gewone webpagina's voor Netlify.

Gebruik: python3 bouw.py <map met de .dc.html-bestanden> <doelmap>
"""
import re
import sys
from pathlib import Path

bron = Path(sys.argv[1])
doel = Path(sys.argv[2])

PAGINAS = {
    "Main.dc.html": ("index.html", "PlayUnited: één app, de hele club doet mee",
                     "PlayUnited stuurt je leden wat bij ze past: een potje op hun niveau, een toernooi, een dienst. Leden hoeven niet te zoeken, het bestuur hoeft minder te regelen. Voor tennis- en padelverenigingen."),
    "Waarom.dc.html": ("waarom.html", "Waarom PlayUnited",
                       "Het clubgevoel terug op jullie club. Leden spelen steeds vaker in hun eigen groepje. Zo zorgen jullie dat iedereen weer aansluiting vindt."),
    "Herken.dc.html": ("herken.html", "Herken je dit? – PlayUnited",
                       "Negen dingen waar besturen van tennis- en padelverenigingen over vertellen, en hoe PlayUnited helpt."),
    "Waarvoor.dc.html": ("waar-we-voor-staan.html", "Waar we voor staan – PlayUnited",
                         "Een vereniging is meer dan een plek met banen. Waar PlayUnited voor staat en wat we willen bereiken."),
    "Hoe.dc.html": ("hoe-het-werkt.html", "Hoe het werkt – PlayUnited",
                    "Hoe PlayUnited werkt: van ik wil spelen tot medespelers, activiteit, baan en minder regelwerk voor het bestuur."),
    "OverOns.dc.html": ("over-ons.html", "Over ons – PlayUnited",
                        "Wij zijn John Willem, Pam en Oscar en spelen zelf tennis en padel. PlayUnited is ontstaan bij DDH in Zwijndrecht."),
    "Apps.dc.html": ("fact-sheet.html", "Fact sheet: welke app doet wat? – PlayUnited",
                     "De KNLTB ClubApp, Meet & Play, Playtomic en PlayUnited naast elkaar: wat doet welke app, en voor wie?"),
    "Demo.dc.html": ("demo.html", "Plan een kennismaking – PlayUnited",
                     "Plan een kennismaking met PlayUnited. Wij komen graag bij jullie op de club langs en laten zien hoe het werkt."),
}


def links(html: str) -> str:
    def adres(m):
        naam, anker = m.group(1), m.group(2) or ""
        uit = PAGINAS[naam + ".dc.html"][0]
        pad = "/" if uit == "index.html" else "/" + uit[:-5]
        return f'href="{pad}{anker}"'
    return re.sub(r'href="([A-Za-z]+)\.dc\.html(#[^"]*)?"', adres, html)


def kaarten_uit_script(html: str):
    lijst = re.search(r"const lijst = \[(.*?)\n    \];", html, re.S).group(1)
    uit = []
    for m in re.finditer(r"\{ id: '([^']*)', titel: '((?:[^'\\]|\\.)*)', zin: '((?:[^'\\]|\\.)*)', hulp: '((?:[^'\\]|\\.)*)' \}", lijst):
        uit.append(tuple(s.replace("\\'", "'") for s in m.groups()))
    return uit


def esc(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


KAART_CSS = """
.kaart{text-align:left;cursor:pointer;background:#fff;color:#12263F;border:1px solid #EEF3EF;box-shadow:0 12px 28px rgba(18,38,63,.07);transition:transform .18s ease;border-radius:20px;padding:22px;display:flex;flex-direction:column;gap:9px;min-height:207px;font:inherit}
.kaart:hover{transform:translateY(-4px)}
.kaart[aria-pressed="true"]{background:#E4F4EA;border:1.5px solid #0B5D4A;transform:rotate(-1deg)}
.kaart .label{display:flex;align-items:center;gap:7px;font-size:13px;font-weight:600;letter-spacing:.06em}
.kaart .label-uit{color:#56687A}
.kaart .label-aan{color:#0B5D4A}
.kaart .rondje{width:14px;height:14px;border-radius:50%;border:2px solid #8A9BAA}
.kaart b{font-family:'Bricolage Grotesque','Outfit',sans-serif;font-size:21px;line-height:1.2;font-weight:700;letter-spacing:-0.02em}
.kaart .tekst{font-size:15px;line-height:1.6;color:#2A3D52}
.kaart[aria-pressed="true"] .label-uit,.kaart[aria-pressed="true"] .zin{display:none}
.kaart[aria-pressed="false"] .label-aan,.kaart[aria-pressed="false"] .hulp{display:none}
.kaart:focus-visible{outline:3px solid #0B5D4A;outline-offset:3px}
"""

KAART_JS = """<script>
(function(){
  var kop=document.getElementById('herken-kop'),zin=document.getElementById('herken-zin');
  var knoppen=document.querySelectorAll('.kaart');
  function bij(){
    var iets=false;knoppen.forEach(function(k){if(k.getAttribute('aria-pressed')==='true')iets=true;});
    if(!kop||!zin)return;
    kop.textContent=iets?'Herkenbaar?':'Tik aan wat je herkent.';
    zin.textContent=iets?'Dan is jullie club precies de club waarvoor wij PlayUnited maken. We vertellen je er graag meer over, bij een kop koffie.':'Bij elke kaart zie je meteen hoe PlayUnited helpt.';
  }
  knoppen.forEach(function(k){k.addEventListener('click',function(){k.setAttribute('aria-pressed',k.getAttribute('aria-pressed')==='true'?'false':'true');bij();});});
})();
</script>"""


def kaarten_html(kaarten) -> str:
    regels = []
    for _id, titel, zin, hulp in kaarten:
        regels.append(
            '<button type="button" class="kaart" aria-pressed="false">'
            '<span class="label label-uit"><span class="rondje"></span>TIK ALS JE HET HERKENT</span>'
            '<span class="label label-aan"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#0B5D4A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg>HERKEN IK</span>'
            f'<b>{esc(titel)}</b>'
            f'<span class="tekst zin">{esc(zin)}</span>'
            f'<span class="tekst hulp">{esc(hulp)}</span>'
            '</button>')
    return "\n".join(regels)



# Films op Hoe het werkt (S-109a): knoppen met data-film openen een pop-up met een staande video.
# De bestanden staan in /films (mp4 + -poster.jpg). Pas laden als iemand op een film tikt.
# Nieuwe versie van de films: bestanden in films/ vervangen en ?v=… in FILM_JS ophogen (anders speelt de browser nog een dag de oude).
FILM_CSS = """
[data-film]:hover{border-color:#0B5D4A !important}
[data-film]:focus-visible{outline:3px solid #0B5D4A;outline-offset:3px}
.filmpop{border:0;padding:0;background:transparent;max-width:none;max-height:none;overflow:visible}
.filmpop::backdrop{background:rgba(18,38,63,.82)}
.filmpop .film-binnen{display:flex;flex-direction:column;align-items:center;gap:12px}
.filmpop .film-balk{width:100%;display:flex;align-items:center;justify-content:space-between;gap:12px;color:#fff}
.filmpop .film-titel{font-family:'Outfit',sans-serif;font-weight:400;font-size:17px;line-height:1.3}
.filmpop .film-sluit{background:#fff;color:#12263F;border:0;border-radius:999px;padding:9px 16px;font:600 15px Inter,system-ui,sans-serif;cursor:pointer;white-space:nowrap}
.filmpop .film-sluit:focus-visible{outline:3px solid #fff;outline-offset:3px}
.filmpop video{display:block;height:min(80vh,calc((100vw - 32px) * 16 / 9));aspect-ratio:9/16;width:auto;max-width:calc(100vw - 32px);border-radius:18px;background:#12263F}
"""
FILM_HTML = """<dialog class="filmpop" aria-label="Film">
<div class="film-binnen">
<div class="film-balk"><span class="film-titel"></span><button type="button" class="film-sluit">Sluiten ✕</button></div>
<video controls playsinline preload="none"></video>
</div>
</dialog>"""
FILM_JS = """<script>
(function(){
  var pop=document.querySelector('.filmpop');if(!pop)return;
  var v=pop.querySelector('video'),titel=pop.querySelector('.film-titel'),terug=null;
  function stop(){v.pause();v.removeAttribute('src');v.load();}
  document.querySelectorAll('[data-film]').forEach(function(k){
    k.addEventListener('click',function(){
      var n=k.getAttribute('data-film');terug=k;
      titel.textContent=k.getAttribute('data-titel')||k.querySelector('span:nth-of-type(2)').textContent;
      v.poster='/films/'+n+'-poster.jpg?v=6';v.src='/films/'+n+'.mp4?v=6';
      pop.showModal();var p=v.play();if(p&&p.catch)p.catch(function(){});
    });
  });
  pop.querySelector('.film-sluit').addEventListener('click',function(){pop.close();});
  pop.addEventListener('click',function(e){if(e.target===pop)pop.close();});
  pop.addEventListener('close',function(){stop();if(terug)terug.focus();});
})();
</script>"""

# Bal die over de pagina rolt (fact sheet): valt op de kop, rolt naar rechts, valt op de tabel, rolt door en valt eraf.
# Staat aan op een pagina waar het balvak data-balroute heeft. Alleen op brede schermen en zonder 'minder beweging'.
BAL_JS = """<script>
(function(){
var vak=document.querySelector('.s-balvak[data-balroute]'),kop=document.querySelector('header h1'),kaart=document.querySelector('[data-balkaart],.fs-tabel');
if(!vak||!kop||!kaart||!window.requestAnimationFrame)return;
if(window.innerWidth<=820||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))return;
var plaatje=vak.querySelector('svg');if(!plaatje)return;
function start(){
  var R=32,sy=window.scrollY,r=document.createRange();r.selectNodeContents(kop);
  var t=r.getBoundingClientRect(),k=kaart.getBoundingClientRect();
  if(!t.width||k.top<t.bottom)return;
  var fs=parseFloat(getComputedStyle(kop).fontSize)||60;
  var tekstTop=t.top+sy+fs*0.2,tekstL=t.left,tekstR=t.right,kaartTop=k.top+sy+1,kaartR=Math.min(k.right-6,document.documentElement.clientWidth-R*1.45-26);
  var bal=document.createElement('div');
  bal.setAttribute('aria-hidden','true');
  bal.style.cssText='position:absolute;left:0;top:0;width:'+(2*R)+'px;height:'+(2*R)+'px;z-index:5;pointer-events:none;will-change:transform';
  var b=plaatje.cloneNode(true);b.removeAttribute('class');b.setAttribute('width',2*R);b.setAttribute('height',2*R);b.style.cssText='display:block';
  bal.appendChild(b);
  var sch=document.createElement('div');
  sch.style.cssText='position:absolute;left:0;top:0;width:'+(1.3*R)+'px;height:6px;border-radius:50%;background:rgba(18,38,63,.16);z-index:4;pointer-events:none';
  sch.setAttribute('aria-hidden','true');
  document.body.appendChild(sch);document.body.appendChild(bal);
  vak.style.display='none';
  var logo=document.querySelector('.kopbalk nav a'),balk=document.querySelector('.kopbalk'),lr=logo&&logo.getBoundingClientRect(),br=balk&&balk.getBoundingClientRect();
  var x=tekstL+R+fs*0.35,y=tekstTop-260;
  if(lr&&br&&lr.width){x=Math.min(Math.max(lr.right+R+12,tekstL+R*0.6),tekstR-R);y=Math.min(br.bottom+sy-6,tekstTop-20)}
  var vx=0,vy=0,hoek=0,G=1500,rolt=false,vorige=0,eind=Math.max(document.documentElement.scrollHeight,kaartTop+600);
  function grond(){ if(x<=tekstR+R*0.15&&y<=tekstTop+1)return tekstTop; if(x<=kaartR+R*0.2)return kaartTop; return Infinity; }
  function stap(nu){
    var dt=Math.min(0.032,(nu-(vorige||nu))/1000);vorige=nu;
    var g=grond(),opGrond=false;
    vy+=G*dt;y+=vy*dt;
    if(y>=g){y=g;if(vy>90){vy=-vy*(g===tekstTop?0.28:0.42)}else{vy=0;opGrond=true;rolt=true}}
    if(g===Infinity){vx*=Math.pow(0.0004,dt)}
    else if(rolt){var doel=(g===tekstTop)?150:170;vx+=(doel-vx)*Math.min(1,dt*2.2)}
    x=Math.min(x+vx*dt,document.documentElement.clientWidth-R*1.45-2);hoek+=vx*dt/R;
    bal.style.transform='translate('+(x-R)+'px,'+(y-2*R)+'px)';
    b.style.transform='rotate('+hoek+'rad)';
    var hoogte=g===Infinity?999:g-y,o=Math.max(0,1-hoogte/140);
    sch.style.opacity=o;sch.style.transform='translate('+(x-0.65*R)+'px,'+((g===Infinity?y:g)-3)+'px) scale('+(0.5+0.5*o)+')';
    if(y-2*R>Math.min(eind,window.scrollY+window.innerHeight+200)){bal.remove();sch.remove();return}
    requestAnimationFrame(stap);
  }
  requestAnimationFrame(stap);
}
function klaar(){setTimeout(start,500)}
if(document.fonts&&document.fonts.ready){document.fonts.ready.then(klaar)}else{window.addEventListener('load',klaar)}
})();
</script>"""


# Flipperkast (Waar we voor staan, 20 dec): bij het scrollen naar 'Iedereen telt mee' schiet een bal tevoorschijn die
# elk vakje aantikt en tussendoor tegen het groene vak erboven ketst. Eén keer, alleen breed scherm, niet bij 'minder beweging'.
FLIP_JS = """<script>
(function(){
var rij=document.querySelector('[data-flipper]'),dak=document.querySelector('[data-flipperdak]'),plaatje=document.querySelector('.s-balvak svg');
if(!rij||!dak||!plaatje||!window.IntersectionObserver||!window.requestAnimationFrame)return;
if(window.innerWidth<=820||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches))return;
var gedaan=false;
function tik(el,dy){ if(el.animate)el.animate([{transform:'translateY(0)'},{transform:'translateY('+dy+'px)'},{transform:'translateY(0)'}],{duration:260,easing:'ease-out'}); }
function start(){
  var R=17,sy=window.scrollY,sx=window.scrollX,vakken=[].slice.call(rij.children),d=dak.getBoundingClientRect();
  if(vakken.length<2)return;
  var rs=vakken.map(function(v){return v.getBoundingClientRect()});
  for(var i=1;i<rs.length;i++){if(Math.abs(rs[i].top-rs[0].top)>4)return}
  var yKaart=rs[0].top+sy-R,yDak=d.bottom+sy+R;
  if(yKaart-yDak<60)return;
  var pt=[{x:-2*R,y:(yKaart+yDak)/2}];
  rs.forEach(function(r,i){
    pt.push({x:r.left+sx+r.width/2,y:yKaart,el:vakken[i],dy:5});
    if(i<rs.length-1){var mx=(r.right+rs[i+1].left)/2+sx;pt.push({x:Math.min(Math.max(mx,d.left+sx+R),d.right+sx-R),y:yDak,el:dak,dy:-4})}
  });
  pt.push({x:document.documentElement.clientWidth+3*R,y:yDak+10});
  var bal=document.createElement('div');bal.setAttribute('aria-hidden','true');
  bal.style.cssText='position:absolute;left:0;top:0;width:'+(2*R)+'px;height:'+(2*R)+'px;z-index:5;pointer-events:none;will-change:transform';
  var b=plaatje.cloneNode(true);b.removeAttribute('class');b.setAttribute('width',2*R);b.setAttribute('height',2*R);b.style.cssText='display:block';
  bal.appendChild(b);
  var oud=document.documentElement.style.overflowX;document.documentElement.style.overflowX='clip';
  document.body.appendChild(bal);
  var V=620,seg=0,af=0,hoek=0,vorige=0;
  function stap(nu){
    var dt=Math.min(0.032,(nu-(vorige||nu))/1000);vorige=nu;
    var a=pt[seg],z=pt[seg+1],L=Math.sqrt((z.x-a.x)*(z.x-a.x)+(z.y-a.y)*(z.y-a.y));
    af+=V*dt;hoek+=V*dt/R*0.6;
    if(af>=L){ if(z.el)tik(z.el,z.dy); seg++;af=0; if(seg>=pt.length-1){bal.remove();document.documentElement.style.overflowX=oud;return} a=pt[seg];z=pt[seg+1];L=1 }
    var f=Math.min(1,af/L),x=a.x+(z.x-a.x)*f,y=a.y+(z.y-a.y)*f;
    bal.style.transform='translate('+(x-R)+'px,'+(y-R)+'px)';
    b.style.transform='rotate('+hoek+'rad)';
    requestAnimationFrame(stap);
  }
  requestAnimationFrame(stap);
}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!gedaan){gedaan=true;io.disconnect();setTimeout(start,250)}})},{threshold:0.55});
io.observe(rij);
})();
</script>"""


BALK_JS = """<script>
(function(){var b=document.querySelector('.kopbalk');if(!b)return;function z(){b.classList.toggle('vast',window.scrollY>4)}z();window.addEventListener('scroll',z,{passive:true})})();
</script>"""


def pagina(naam: str) -> str:
    html = (bron / naam).read_text(encoding="utf-8")
    uitnaam, titel, omschrijving = PAGINAS[naam]
    helmet = re.search(r"<helmet>(.*?)</helmet>", html, re.S).group(1).strip()
    inhoud = re.search(r"</helmet>(.*?)</x-dc>", html, re.S).group(1).strip()
    extra_css, extra_js = "", ""
    if "<sc-for" in html:
        kaarten = kaarten_uit_script(html)
        assert len(kaarten) >= 5, "kaarten niet gevonden"
        inhoud = re.sub(r"<sc-for .*?</sc-for>", lambda m: kaarten_html(kaarten), inhoud, flags=re.S)
        # Het witte balkje met kop en zin onder de kaarten is weg (S-208a, 20 dec).
        extra_css, extra_js = KAART_CSS, KAART_JS
    if "data-film=" in inhoud:
        extra_css += FILM_CSS
        inhoud = inhoud + "\n" + FILM_HTML
        extra_js += FILM_JS
    if "data-balroute" in inhoud:
        extra_js += BAL_JS
    if "data-flipper" in inhoud:
        extra_js += FLIP_JS
    # formulieren: na versturen naar de bedankpagina
    inhoud = inhoud.replace('<form name="demo" method="POST"', '<form name="demo" method="POST" action="/bedankt"')
    inhoud = inhoud.replace('class="kopbalk{{ balkVast }}"', 'class="kopbalk"')
    inhoud = links(inhoud)
    assert "{{" not in inhoud and "<sc-" not in inhoud, f"nog canvas-code in {naam}"
    if extra_css:
        helmet = helmet.replace("</style>", extra_css + "</style>")
    # Vindbaar voor Google sinds 20 dec (JW: noindex mag eraf); de bedankpagina houdt noindex.
    canoniek = "" if uitnaam == "index.html" else uitnaam[:-5]
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{omschrijving}">
<link rel="canonical" href="https://www.play-united.nl/{canoniek}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PlayUnited">
<meta property="og:locale" content="nl_NL">
<meta property="og:url" content="https://www.play-united.nl/{canoniek}">
<meta property="og:title" content="{titel}">
<meta property="og:description" content="{omschrijving}">
<meta property="og:image" content="https://www.play-united.nl/deelplaatje.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{helmet}
</head>
<body>
{inhoud}
{extra_js}
{BALK_JS}
</body>
</html>
"""


doel.mkdir(parents=True, exist_ok=True)
for naam, (uitnaam, _t, _o) in PAGINAS.items():
    (doel / uitnaam).write_text(pagina(naam), encoding="utf-8")
    print("geschreven:", uitnaam)


# Bedankpagina: zelfde kop en voet als Plan een kennismaking, eigen tekst
_c = (doel / "demo.html").read_text(encoding="utf-8")
_kop = _c[:_c.index("</head>")]
_kop = re.sub(r"<title>.*?</title>", "<title>Bedankt – PlayUnited</title>", _kop)
_kop = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Bedankt voor je bericht aan PlayUnited.">', _kop)
_kop, _n = re.subn(r'<link rel="canonical"[^>]*>', '<meta name="robots" content="noindex">', _kop)
assert _n == 1
_kop = re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>\n', "", _kop)
_nav = re.search(r'(<div class="kopbalk".*?<header [^>]*>(?:\s*<div aria-hidden="true"[^>]*></div>)*)', _c, re.S).group(1)
_voet = re.search(r"(<footer .*?</footer>)", _c, re.S).group(1)
(doel / "bedankt.html").write_text(f"""{_kop}</head>
<body>
<div style="font-family: Inter, system-ui, sans-serif; font-size: 16px; color: #12263F; background: #FAF8F2; overflow-x: clip; min-height: 100vh; display: flex; flex-direction: column">
{_nav}
<div style="position: relative; max-width: 1080px; margin: 0 auto; padding: 32px 22px 65px; display: flex; flex-direction: column; gap: 14px; width: 100%">
<span style="align-self: flex-start; background: #fff; color: #0B5D4A; font-weight: 700; letter-spacing: .06em; font-size: 14px; padding: 8px 14px; border-radius: 999px">BEDANKT</span>
<h1 style="margin: 0; font-family: 'Bricolage Grotesque', 'Outfit', sans-serif; font-size: clamp(38px, 5.2vw, 70px); line-height: 1; font-weight: 800; letter-spacing: -0.035em">Fijn, we hebben je bericht ontvangen</h1>
<p style="margin: 0; font-size: 19px; color: #2A3D52; max-width: 630px; line-height: 1.55">We nemen zo snel mogelijk contact met je op. Tot die tijd: zet de koffie maar vast klaar.</p>
<a href="/" style="align-self: flex-start; background: #0B5D4A; color: #fff; text-decoration: none; font-weight: 600; font-size: 16px; padding: 14px 25px; border-radius: 999px">← Terug naar Home</a>
</div>
</header>
<div style="flex: 1"></div>
{_voet}
</div>
{BALK_JS}
</body>
</html>
""", encoding="utf-8")
print("geschreven: bedankt.html")
