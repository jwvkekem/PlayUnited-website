# Website PlayUnited

De website van PlayUnited voor besturen van tennis- en padelverenigingen. Los van de app (repo Clubapp).

## Pagina's
- `index.html` – Home
- `demo.html` – Demo aanvragen (formulier "demo")
- `contact.html` – Contact (formulier "contact")
- `bedankt.html` – na het versturen van een formulier
- `favicon.svg` – het PlayUnited-logo (zelfde als in de app)

## Waar komt het vandaan
Het ontwerp staat op het canvas "Website PlayUnited" in Claude Design. Daar wordt gewerkt; deze pagina's worden daaruit gemaakt. Pas teksten dus op het canvas aan, niet alleen hier, anders gaan ze bij de volgende keer verloren.

Afspraken en besluiten: projectdocument `claude/playunited-website.md` (project "AI PlayUnited").

## Online
Netlify, gekoppeld aan deze repo (branch `main`), zonder bouwstap. Elke push naar `main` zet de site bij.

- Formulieren via Netlify Forms (`data-netlify="true"`, honeypot-veld `bot-veld`).
- Tijdelijk `noindex` in elke pagina, zolang de contactgegevens nog niet zijn ingevuld. Bij de echte livegang weghalen.
