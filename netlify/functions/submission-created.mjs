// Stuurt elk bericht van het formulier "demo" (Plan een kennismaking) per mail door (S-211a, 21 dec 2026; sleutel ingesteld 21 dec).
// Netlify roept deze functie vanzelf aan na elke goedgekeurde inzending (de naam van het bestand bepaalt dat).
// Instellingen in Netlify (Project configuration > Environment variables), nooit in de code:
//   BREVO_API_KEY  sleutel van Brevo (verplicht)
//   MAIL_FROM      afzender, een in Brevo goedgekeurd adres (standaard info@play-united.nl)
//   MAIL_TO        ontvanger (standaard info@play-united.nl)
const VELDEN = [
  ["naam", "Naam"], ["vereniging", "Vereniging"], ["functie", "Functie"], ["leden", "Aantal leden"],
  ["email", "E-mail"], ["telefoon", "Telefoon"], ["sport", "Sport"], ["bericht", "Bericht"],
];
const schoon = (v) => String(v ?? "").replace(/[\u0000-\u0008\u000b-\u001f]/g, "").trim().slice(0, 4000);

export const handler = async (event) => {
  let p;
  try { p = JSON.parse(event.body || "{}").payload || {}; } catch { return { statusCode: 400, body: "geen geldige inzending" }; }
  if (p.form_name && p.form_name !== "demo") return { statusCode: 200, body: "ander formulier, niets gedaan" };
  const sleutel = process.env.BREVO_API_KEY;
  if (!sleutel) { console.log("BREVO_API_KEY ontbreekt: geen mail verstuurd"); return { statusCode: 200, body: "geen sleutel" }; }
  const d = p.data || {};
  const aan = (process.env.MAIL_TO || "info@play-united.nl").trim();
  const van = (process.env.MAIL_FROM || "info@play-united.nl").trim();
  const regels = VELDEN.map(([k, label]) => [label, schoon(d[k])]).filter(([, v]) => v).map(([l, v]) => `${l}: ${v}`);
  const test = /test--/.test([p.site_url, event.headers?.host, process.env.DEPLOY_PRIME_URL, process.env.DEPLOY_URL].join(" ")) && !/^main$/.test(process.env.BRANCH || "");
  const antwoord = schoon(d.email);
  const mail = {
    sender: { email: van, name: "Website PlayUnited" },
    to: [{ email: aan }],
    subject: (test ? "TEST · " : "") + "Kennismaking aangevraagd" + (schoon(d.vereniging) ? ": " + schoon(d.vereniging).slice(0, 80) : ""),
    textContent: "Nieuw bericht via het formulier op play-united.nl\n\n" + regels.join("\n") + "\n\nBeantwoord deze mail om direct te reageren. Het bericht staat ook in Netlify onder Forms.",
  };
  if (/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(antwoord)) mail.replyTo = { email: antwoord, name: schoon(d.naam).slice(0, 80) || antwoord };
  const r = await fetch("https://api.brevo.com/v3/smtp/email", {
    method: "POST",
    headers: { "api-key": sleutel, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify(mail),
  });
  if (!r.ok) console.log("Brevo weigerde de mail:", r.status, (await r.text()).slice(0, 300));
  return { statusCode: 200, body: r.ok ? "verstuurd" : "niet verstuurd" };
};
