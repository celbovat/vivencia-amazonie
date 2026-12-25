// Cloudflare Pages Function: brožura únorové cesty za e-mail.
//
// Nic neukládá ani neposílá sama. Předá e-mail funkci na hlavním webu
// (curadafloresta-novy-web/functions/api/brozura.js), která kontakt zapíše do
// Breva a pošle odkaz na PDF. Text e-mailu i seznam kontaktů tak zůstávají na
// jednom místě. Přímo z prohlížeče to nejde, je to jiná doména (CORS).

const WEB = 'https://www.curadafloresta.org';

const orez = (v, max) => String(v == null ? '' : v).trim().slice(0, max);

export async function onRequestPost({ request }) {
  const json = (obj, status = 200) =>
    new Response(JSON.stringify(obj), {
      status,
      headers: { 'Content-Type': 'application/json' },
    });

  let telo;
  try { telo = await request.json(); } catch { return json({ error: 'bad-json' }, 400); }
  if (!telo || typeof telo !== 'object') return json({ error: 'bad-json' }, 400);

  let res;
  let data;
  try {
    res = await fetch(`${WEB}/api/brozura`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email: orez(telo.email, 254),
        company: orez(telo.company, 120),
        // Ověření člověka (Turnstile) vyhodnotí hlavní web. Bez něj vrátí PDF
        // a e-mail neposílá.
        token: orez(telo.token, 2048),
        lang: telo.lang === 'en' ? 'en' : 'cs',
      }),
    });
    data = await res.json();
  } catch (e) {
    console.error('Brožura, hlavní web neodpověděl:', e.message);
    return json({ error: 'upstream' }, 502);
  }
  // Když e-mail neodešel, vrací hlavní web cestu k PDF. Tady musí být celá.
  if (data && typeof data.pdf === 'string') data.pdf = new URL(data.pdf, WEB).href;
  return json(data, res.status);
}
