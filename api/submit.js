// Vercel Serverless Function: /api/submit
// Safely stores verified submissions to server-side backups (Google Sheets webhook + Supabase Postgres)
// using secret environment variables configured in Vercel Project Settings.

export default async function handler(req, res) {
  if (req.method !== "POST") {
    return res.status(405).json({ error: "Method not allowed" });
  }

  const data = req.body || {};
  if (!data.sender_name || !data.sender_email || !data.consent_verified) {
    return res.status(400).json({ error: "Missing required proof fields (sender_name, sender_email, consent_verified)." });
  }

  const results = { sheet: "skipped", supabase: "skipped" };

  // Backup 1: Google Sheets Apps Script Webhook (server-side secret env var)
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

  // Backup 2: Supabase Postgres (server-side service role or anon insert-only key)
  const sbUrl = process.env.SUPABASE_URL;
  const sbKey = process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.SUPABASE_ANON_KEY;
  if (sbUrl && sbKey) {
    try {
      const row = {
        client_timestamp_utc: data.timestamp_utc || null,
        record_type: data.record_type || "multi_round_vote",
        round_num: data.round_num || null,
        sender_name: String(data.sender_name).trim(),
        sender_email: String(data.sender_email).trim().toLowerCase(),
        consent_verified: true,
        example_id: data.example_id || null,
        condition: data.condition || null,
        app_tested: data.app_tested || null,
        original_draft: data.original_draft || null,
        ai_reply_rated: data.ai_reply_rated || null,
        drama_stars_1_5: data.drama_stars_1_5 || null,
        mcq_added_unfelt_emotion: data.mcq_added_unfelt_emotion || null,
        mcq_sender_feeling_if_sent: data.mcq_sender_feeling_if_sent || null,
        mcq_send_willingness: data.mcq_send_willingness || null,
        verbatim_ai_reply: data.verbatim_ai_reply || null,
        screenshot_filename: data.screenshot_filename || null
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

  return res.status(200).json({ ok: true, results });
}
