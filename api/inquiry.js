// Vercel serverless function: receives the audit form, saves it to Supabase, emails Pete via Resend.
// Needs these environment variables in Vercel (Project Settings > Environment Variables):
//   SUPABASE_URL, SUPABASE_KEY (publishable key; table allows insert only), RESEND_API_KEY, NOTIFY_TO (your inbox), NOTIFY_FROM (e.g. leads@marketreadyiq.com)
export const config = { api: { bodyParser: false } };

const FIELDS = ['company', 'name', 'email', 'chat', 'category', 'need', 'url', 'message', 'lang'];
const clip = (v, n = 2000) => String(v ?? '').trim().slice(0, n);
const esc = s => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  let data;
  try {
    const form = await new Request('http://x', { method: 'POST', headers: req.headers, body: req, duplex: 'half' }).formData();
    data = Object.fromEntries(FIELDS.map(k => [k, clip(form.get(k))]));
    if (clip(form.get('website'))) return res.status(200).json({ ok: true }); // honeypot: bots fill hidden field
    if (clip(form.get('consent')) !== 'yes') return res.status(400).json({ ok: false }); // privacy and cross-border transfer consent (see /en/privacy/)
  } catch { return res.status(400).json({ ok: false }); }
  if (!data.company || !data.name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(data.email)) return res.status(400).json({ ok: false });

  const db = await fetch(`${process.env.SUPABASE_URL}/rest/v1/inquiries`, {
    method: 'POST',
    headers: { apikey: process.env.SUPABASE_KEY, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
    body: JSON.stringify(data)
  });
  if (!db.ok) return res.status(500).json({ ok: false });

  const rows = FIELDS.map(k => `<tr><td><b>${k}</b></td><td>${esc(data[k])}</td></tr>`).join('');
  const consent = `<tr><td><b>consent</b></td><td>yes, ticked on the form at ${new Date().toISOString()} (privacy and transfer to the US)</td></tr>`;
  await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: process.env.NOTIFY_FROM, to: process.env.NOTIFY_TO, reply_to: data.email, subject: `New audit request: ${data.company}`, html: `<table>${rows}${consent}</table>` })
  }).catch(() => {}); // lead is already saved even if email fails
  return res.status(200).json({ ok: true });
}
