#!/usr/bin/env python3
"""Zet de canvas-pagina's (.dc.html) om naar gewone webpagina's voor Netlify.

Gebruik: python3 bouw.py <map met Main/Demo/Contact.dc.html> <doelmap>
"""
import re
import sys
from pathlib import Path

bron = Path(sys.argv[1])
doel = Path(sys.argv[2])

PAGINAS = {
    "Main.dc.html": ("index.html", "PlayUnited – Samen spelen, samen club",
                     "Zorg dat leden elkaar vinden, niet alleen hun baan. PlayUnited helpt tennis- en padelverenigingen: leden vinden nieuwe spelers en spelen samen, de vereniging houdt de regie en de organisatie gaat zoveel mogelijk automatisch."),
    "Waarom.dc.html": ("waarom.html", "Waarom PlayUnited",
                       "Het clubgevoel is niet weg. Het zit in tientallen appgroepjes, en niet iedereen zit erin. Waarom PlayUnited."),
    "Herken.dc.html": ("herken.html", "Herken je dit? – PlayUnited",
                       "Negen dingen waar besturen van tennis- en padelverenigingen over vertellen, en hoe PlayUnited helpt."),
    "Waarvoor.dc.html": ("waar-we-voor-staan.html", "Waar we voor staan – PlayUnited",
                         "Een vereniging is meer dan een plek met banen. Waar PlayUnited voor staat en wat we willen bereiken."),
    "Hoe.dc.html": ("hoe-het-werkt.html", "Hoe het werkt – PlayUnited",
                    "Hoe PlayUnited werkt: van ik wil spelen tot medespelers, activiteit, baan en iets terugdoen voor de club."),
    "OverOns.dc.html": ("over-ons.html", "Over ons – PlayUnited",
                        "Wij zijn John Willem, Pam en Oscar en spelen zelf tennis en padel. PlayUnited is ontstaan bij DDH in Zwijndrecht."),
    "Demo.dc.html": ("demo.html", "Plan een kennismaking – PlayUnited",
                     "Plan een kennismaking met PlayUnited. Wij komen graag bij jullie op de club langs en laten zien hoe het werkt."),
    "Contact.dc.html": ("contact.html", "Contact – PlayUnited",
                        "Vragen over PlayUnited? Neem contact op met John Willem, Pam en Oscar."),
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
.kaart{text-align:left;cursor:pointer;background:#1B3550;color:#fff;border:1.5px solid #2C4A68;border-radius:24px;padding:22px;display:flex;flex-direction:column;gap:10px;min-height:230px;font:inherit}
.kaart[aria-pressed="true"]{background:#B9DC3A;color:#12263F;border-color:#B9DC3A}
.kaart .label{display:flex;align-items:center;gap:8px;font-size:13px;font-weight:700;letter-spacing:.06em}
.kaart .label-uit{color:#9FB3C2}
.kaart .rondje{width:16px;height:16px;border-radius:50%;border:2px solid #9FB3C2}
.kaart b{font-size:20px;line-height:1.25}
.kaart .tekst{font-size:15px;line-height:1.5}
.kaart .zin{color:#C9D6DF}
.kaart[aria-pressed="true"] .label-uit,.kaart[aria-pressed="true"] .zin{display:none}
.kaart[aria-pressed="false"] .label-aan,.kaart[aria-pressed="false"] .hulp{display:none}
.kaart:focus-visible{outline:3px solid #B9DC3A;outline-offset:3px}
"""

KAART_JS = """<script>
(function(){
  var kop=document.getElementById('herken-kop'),zin=document.getElementById('herken-zin');
  var knoppen=document.querySelectorAll('.kaart');
  function bij(){
    var iets=false;knoppen.forEach(function(k){if(k.getAttribute('aria-pressed')==='true')iets=true;});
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
            '<span class="label label-aan"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#12263F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg>HERKEN IK</span>'
            f'<b>{esc(titel)}</b>'
            f'<span class="tekst zin">{esc(zin)}</span>'
            f'<span class="tekst hulp">{esc(hulp)}</span>'
            '</button>')
    return "\n".join(regels)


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
        inhoud = inhoud.replace("{{ kop }}</b>", "Tik aan wat je herkent.</b>")
        inhoud = inhoud.replace('<b style="font-family: \'Barlow Condensed\', sans-serif; font-size: 30px; line-height: 1.1">Tik aan',
                                '<b id="herken-kop" style="font-family: \'Barlow Condensed\', sans-serif; font-size: 30px; line-height: 1.1">Tik aan')
        inhoud = inhoud.replace('<span style="font-size: 17px; color: #4A5A6A; line-height: 1.5">{{ zin }}</span>',
                                '<span id="herken-zin" style="font-size: 17px; color: #4A5A6A; line-height: 1.5" aria-live="polite">Bij elke kaart zie je meteen hoe PlayUnited helpt.</span>')
        extra_css, extra_js = KAART_CSS, KAART_JS
    # formulieren: na versturen naar de bedankpagina
    inhoud = inhoud.replace('<form name="demo" method="POST"', '<form name="demo" method="POST" action="/bedankt"')
    inhoud = inhoud.replace('<form name="contact" method="POST"', '<form name="contact" method="POST" action="/bedankt"')
    inhoud = links(inhoud)
    assert "{{" not in inhoud and "<sc-" not in inhoud, f"nog canvas-code in {naam}"
    if extra_css:
        helmet = helmet.replace("</style>", extra_css + "</style>")
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titel}</title>
<meta name="description" content="{omschrijving}">
<meta name="robots" content="noindex">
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


# Bedankpagina: zelfde kop en voet als Contact, eigen tekst
_c = (doel / "contact.html").read_text(encoding="utf-8")
_kop = _c[:_c.index("</head>")]
_kop = re.sub(r"<title>.*?</title>", "<title>Bedankt – PlayUnited</title>", _kop)
_kop = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Bedankt voor je bericht aan PlayUnited.">', _kop)
_nav = re.search(r'(<div class="kopbalk".*?<header [^>]*>(?:\s*<div aria-hidden="true"[^>]*></div>)*)', _c, re.S).group(1)
_voet = re.search(r"(<footer .*?</footer>)", _c, re.S).group(1)
(doel / "bedankt.html").write_text(f"""{_kop}</head>
<body>
<div style="font-family: Barlow, system-ui, sans-serif; color: #12263F; background: #FBFCF7; overflow-x: clip; min-height: 100vh; display: flex; flex-direction: column">
{_nav}
<div style="position: relative; max-width: 1200px; margin: 0 auto; padding: 48px 24px 96px; display: flex; flex-direction: column; gap: 18px; width: 100%; box-sizing: border-box">
<span style="align-self: flex-start; background: #fff; color: #0E7C66; font-weight: 700; letter-spacing: .06em; font-size: 14px; padding: 8px 14px; border-radius: 999px">BEDANKT</span>
<h1 style="margin: 0; font-family: 'Barlow Condensed', sans-serif; font-size: clamp(44px, 5.6vw, 68px); line-height: 1; font-weight: 800">Fijn, we hebben je bericht</h1>
<p style="margin: 0; font-size: 20px; color: #2E4257; max-width: 620px; line-height: 1.5">We nemen zo snel mogelijk contact met je op. Tot die tijd: zet de koffie maar vast klaar.</p>
<a href="/" style="align-self: flex-start; background: #0E7C66; color: #fff; text-decoration: none; font-weight: 700; font-size: 18px; padding: 16px 28px; border-radius: 999px">← Terug naar Home</a>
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
