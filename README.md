# Website PlayUnited

De website van PlayUnited voor besturen van tennis- en padelverenigingen. Los van de app (repo Clubapp).

## Pagina's
- `index.html` – Home
- `demo.html` – Demo aanvragen (formulier "demo")
- `contact.html` – Contact (formulier "contact")
- `bedankt.html` – na het versturen van een formulier
- `favicon.svg` – het PlayUnited-logo (zelfde als in de app)
- `films/` – de vier films voor "Kijk even mee" op Hoe het werkt (mp4 + startbeeld `-poster.jpg`; nu versie 3). Op het canvas zijn het knoppen met `data-film="<naam>"`; het bouwscript zet er een pop-up bij. Een nieuwe versie van een film: het bestand hier vervangen (zelfde naam) en `?v=` in `_werk/bouw.py` ophogen.

## Waar komt het vandaan
Het ontwerp staat op het canvas "Website PlayUnited" in Claude Design. Daar wordt gewerkt; deze pagina's worden daaruit gemaakt. Pas teksten dus op het canvas aan, niet alleen hier, anders gaan ze bij de volgende keer verloren.

Afspraken en besluiten: projectdocument `claude/playunited-website.md` (project "AI PlayUnited").

## Bijwerken vanaf het canvas ("zet de site bij")
1. De drie canvasbestanden (`project/Main.dc.html`, `Demo.dc.html`, `Contact.dc.html`) opnieuw ophalen.
2. `python3 _werk/bouw.py <map met de canvasbestanden> .` maakt index.html, demo.html en contact.html opnieuw. bedankt.html en favicon.svg blijven zoals ze zijn.
3. Lokaal bekijken, committen en pushen naar `test`. Naar `main` alleen na "ja".

## Branches en online
- **`test`**: hier wordt gebouwd. Netlify zet hem neer als branch deploy op `test--<sitenaam>.netlify.app`.
- **`main`**: de echte site (productie, straks play-united.nl). Alleen bijwerken na het uitdrukkelijke "ja" van John Willem: dan `test` samenvoegen in `main`. Tot de eerste livegang staat op `main` een tijdelijke pagina.
- Netlify zonder bouwstap; elke push zet de bijbehorende omgeving bij.

- Formulieren via Netlify Forms (`data-netlify="true"`, honeypot-veld `bot-veld`).
- Tijdelijk `noindex` in elke pagina, zolang de contactgegevens nog niet zijn ingevuld. Bij de echte livegang weghalen.
