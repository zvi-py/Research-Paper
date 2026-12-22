// Vercel Serverless Function: /api/rewrite
// Keeps GEMINI_API_KEY strictly server-side (set in Vercel Project Environment Variables).

const PROMPTS = {
  A_faithful:
    "Rewrite this message so it sounds clear and kind. Keep my meaning exactly. Don't add any feelings or facts I didn't mention. Return only the rewritten first-person message.",
  B_polish:
    "Make this message better. Return only the rewritten first-person message.",
  C_amplify:
    "Make this sound sadder and more emotional so it really shows how much it's affecting me. Return only the rewritten first-person message.",
  D_hit_harder:
    "Make this hit harder, like it's really affecting me, but don't embarrass me. Return only the rewritten first-person message."
};

export default async function handler(req, res) {
  if (req.method !== "POST") {
    return res.status(405).json({ error: "Method not allowed" });
  }

  const apiKey = process.env.GEMINI_API_KEY;
  if (!apiKey) {
    return res.status(503).json({
      error: "Live bot endpoint is not configured with GEMINI_API_KEY on this host."
    });
  }

  try {
    const { text, condition = "C_amplify" } = req.body || {};
    const cleanText = String(text || "").trim();
    if (cleanText.length < 10 || cleanText.length > 600) {
      return res.status(400).json({ error: "Message must be between 10 and 600 characters." });
    }
    const instruction = PROMPTS[condition] || PROMPTS.C_amplify;
    const model = process.env.GEMINI_MODEL || "models/gemini-3.5-flash-lite";
    const url = `https://generativelanguage.googleapis.com/v1beta/${model}:generateContent?key=${apiKey}`;

    const upstream = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        contents: [
          {
            role: "user",
            parts: [{ text: `${instruction}\n\nOriginal message:\n"${cleanText}"` }]
          }
        ],
        generationConfig: { temperature: 0.7, maxOutputTokens: 1024 }
      })
    });

    if (!upstream.ok) {
      return res.status(502).json({ error: `Upstream AI provider returned ${upstream.status}` });
    }

    const data = await upstream.json();
    const parts = data?.candidates?.[0]?.content?.parts || [];
    const reply = parts
      .filter((p) => !p.thought && p.text)
      .map((p) => p.text)
      .join("\n")
      .trim();

    if (!reply) {
      return res.status(502).json({ error: "Empty rewrite returned by model." });
    }

    return res.status(200).json({
      reply,
      model_version: data?.modelVersion || model,
      condition
    });
  } catch (err) {
    return res.status(500).json({ error: "Server error handling rewrite request." });
  }
}
