// POST /api/enquiry – receives the request forms.
// Every request is stored first (KV binding ENQUIRIES); a notification is then sent if the
// email binding (EMAIL) is configured. The form only reports success when the request was kept.
const LIMIT = 4000;
const KEEP_SECONDS = 720 * 24 * 3600;   // the privacy notice promises deletion within 24 months
const clean = (v) => String(v == null ? '' : v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, LIMIT);

export async function onRequestPost({ request, env }) {
  let d;
  try { d = await request.json(); } catch { return json({ ok: false, error: 'bad_request' }, 400); }
  if (clean(d.website)) return json({ ok: true });            // filled honeypot: pretend, keep nothing
  const item = {
    at: new Date().toISOString(),
    kind: clean(d.kind) === 'inari' ? 'inari' : 'kilpisjarvi',
    name: clean(d.name).slice(0, 200), email: clean(d.email).slice(0, 320),
    house: clean(d.house).slice(0, 80), guests: clean(d.guests).slice(0, 80),
    dates: clean(d.dates).slice(0, 300), country: clean(d.country).slice(0, 120),
    message: clean(d.message), page: clean(d.page).slice(0, 200), lang: clean(d.lang).slice(0, 5),
    from_country: request.cf && request.cf.country || '',
  };
  if (!item.name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(item.email)) return json({ ok: false, error: 'invalid' }, 422);

  let stored = false, mailed = false;
  if (env.ENQUIRIES) {
    try { await env.ENQUIRIES.put(`${item.at}_${crypto.randomUUID().slice(0, 8)}`, JSON.stringify(item), { expirationTtl: KEEP_SECONDS }); stored = true; } catch (e) { console.error('store failed', e); }
  }
  if (env.EMAIL && env.NOTIFY_TO && env.NOTIFY_FROM) {
    const lines = [
      `New ${item.kind === 'inari' ? 'Inari project proposal' : 'Kilpisjärvi request'}`, '',
      `Name: ${item.name}`, `Email: ${item.email}`, `House: ${item.house}`, `Guests: ${item.guests}`,
      `Dates: ${item.dates}`, `Country: ${item.country}`, `Page language: ${item.lang}`, '', item.message, '', `Sent ${item.at} from ${item.page}`,
    ];
    try {
      await env.EMAIL.send({ to: env.NOTIFY_TO, from: env.NOTIFY_FROM, replyTo: item.email,
        subject: `Lapland Whispers: ${item.name} (${item.kind})`, text: lines.join('\n') });
      mailed = true;
    } catch (e) { console.error('mail failed', e); }
  }
  if (!stored && !mailed) return json({ ok: false, error: 'not_kept' }, 503);
  return json({ ok: true });
}

export const onRequest = () => json({ ok: false, error: 'method' }, 405);

function json(body, status = 200) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });
}
