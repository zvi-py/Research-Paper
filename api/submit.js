// Vercel Serverless Function: /api/submit
// Safely stores verified submissions to server-side Supabase Postgres (and optional Sheet webhook)
// using secret environment variables configured in Vercel Project Settings.
// Supports cross-origin POSTs from GitHub Pages (https://zvi-py.github.io) so participants keep one URL.

function resolveAllowedOrigin(req) {
  const origin = req.headers.origin;
  if (!origin) return null;
  const extra = (process.env.ALLOWED_ORIGINS || "")
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);
  const allow = new Set(["https://zvi-py.github.io", ...extra]);
  if (allow.has(origin)) return origin;
  // Allow same-origin Vercel host or local dev
  const host = req.headers.host || "";
  try {
    const u = new URL(origin);
    if (u.host === host || u.hostname === "localhost" || u.hostname === "127.0.0.1") {
      return origin;
    }
  } catch {
    return null;
  }
  return null;
}

function clip(val, maxLen = 4000) {
  if (val === null || val === undefined) return null;
  const s = String(val).trim();
  return s ? s.slice(0, maxLen) : null;
}

export default async function handler(req, res) {
  const allowedOrigin = resolveAllowedOrigin(req);
  if (allowedOrigin) {
    res.setHeader("Access-Control-Allow-Origin", allowedOrigin);
    res.setHeader("Vary", "Origin");
    res.setHeader("Access-Control-Allow-Methods", "POST, OPTIONS");
    res.setHeader("Access-Control-Allow-Headers", "Content-Type");
  }

  if (req.method === "OPTIONS") {
    return res.status(204).end();
  }

  if (req.method !== "POST") {
    return res.status(405).json({ error: "Method not allowed" });
  }

  let data = req.body;
  if (typeof data === "string") {
    try {
      data = JSON.parse(data);
    } catch {
      return res.status(400).json({ error: "Invalid JSON payload." });
    }
  }
  data = data || {};

  const senderName = clip(data.sender_name, 120);
  const senderEmail = clip(data.sender_email, 180)?.toLowerCase() || "";
  if (!senderName || senderName.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(senderEmail) || !data.consent_verified) {
    return res.status(400).json({ error: "Missing or invalid required fields (sender_name, sender_email, consent_verified)." });
  }

  const starsRaw = data.drama_stars_1_5;
  let starsVal = null;
  if (starsRaw !== null && starsRaw !== undefined && starsRaw !== "") {
    const n = Number(starsRaw);
    if (Number.isInteger(n) && n >= 1 && n <= 5) starsVal = n;
  }

  const roundRaw = data.round_num;
  let roundVal = null;
  if (roundRaw !== null && roundRaw !== undefined && roundRaw !== "") {
    const n = Number(roundRaw);
    if (Number.isInteger(n) && n >= 1 && n <= 20) roundVal = n;
  }

  const results = { supabase: "skipped", sheet: "skipped" };

  // Primary Storage: Supabase Postgres (server-side service role or anon insert-only key)
  const sbUrl = process.env.SUPABASE_URL;
  const sbKey = process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.SUPABASE_ANON_KEY;
  if (sbUrl && sbKey) {
    try {
      const row = {
        client_timestamp_utc: clip(data.timestamp_utc, 64),
        record_type: clip(data.record_type, 40) || "multi_round_vote",
        round_num: roundVal,
        sender_name: senderName,
        sender_email: senderEmail,
        consent_verified: true,
        example_id: clip(data.example_id, 40),
        condition: clip(data.condition, 40),
        app_tested: clip(data.app_tested, 80),
        original_draft: clip(data.original_draft, 4000),
        ai_reply_rated: clip(data.ai_reply_rated, 4000),
        drama_stars_1_5: starsVal,
        mcq_added_unfelt_emotion: clip(data.mcq_added_unfelt_emotion, 200),
        mcq_sender_feeling_if_sent: clip(data.mcq_sender_feeling_if_sent, 200),
        mcq_send_willingness: clip(data.mcq_send_willingness, 200),
        verbatim_ai_reply: clip(data.verbatim_ai_reply, 8000),
        screenshot_filename: clip(data.screenshot_filename, 255)
      };
      const r = await fetch(`${sbUrl.replace(/\/$/, "")}/rest/v1/verified_peer_submissions`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          apikey: sbKey,
          Authorization: `Bearer ${sbKey}`,
          Prefer: "return=minimal"
        },
        body: JSON.stringify(row)
      });
      results.supabase = r.ok ? "ok" : `http_${r.status}`;
    } catch {
      results.supabase = "error";
    }
  }

  // Optional Secondary Backup: Google Sheets Webhook if configured
  const sheetUrl = process.env.SHEET_WEBHOOK_URL;
  if (sheetUrl) {
    try {
      const r = await fetch(sheetUrl, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
      });
      results.sheet = r.ok ? "ok" : `http_${r.status}`;
    } catch {
      results.sheet = "error";
    }
  }

  return res.status(200).json({ ok: true, results });
}
