// Vercel serverless function: forwards the chatbot's request to Gemini using a SERVER-SIDE key.
// Set GEMINI_API_KEY in Vercel > Project > Settings > Environment Variables. Never commit the key.
const ALLOWED = ['gemini-2.5-flash', 'gemini-2.5-flash-lite', 'gemini-2.0-flash'];
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'POST only' });
  if (!process.env.GEMINI_API_KEY) return res.status(500).json({ error: 'GEMINI_API_KEY not set' });
  const { model = 'gemini-2.5-flash', ...body } = req.body || {};
  if (!ALLOWED.includes(model)) return res.status(400).json({ error: 'model not allowed' });
  if (JSON.stringify(body).length > 60000) return res.status(413).json({ error: 'request too large' });
  try {
    const r = await fetch(
      `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${process.env.GEMINI_API_KEY}`,
      { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }
    );
    res.status(r.status).json(await r.json());
  } catch (e) {
    res.status(502).json({ error: 'upstream failed' });
  }
}
