// Vercel Serverless Function: /api/admin
// Hardened admin authentication & data vault reader backed by Supabase Postgres.
// Zero secrets in code — configure all credentials in Vercel Environment Variables:
//   - ADMIN_PASSWORD_HASH    (generated via: node study2/generate_admin_secrets.mjs)
//   - ADMIN_SESSION_SECRET   (>= 32 chars random hex/base64)
//   - SUPABASE_URL           (https://<project>.supabase.co)
//   - SUPABASE_SERVICE_ROLE_KEY (server-only Supabase service_role key)
//   - ADMIN_TOTP_SECRET      (optional Base32 secret for 6-digit Google Authenticator 2FA)

import crypto from "node:crypto";

const COOKIE_NAME = "rp_admin_sess";
const SESSION_TTL_SEC = 3600; // 1 hour
const MAX_LOGIN_ATTEMPTS = 5;
const LOCKOUT_MS = 15 * 60 * 1000;
const BASE32_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";

// In-memory brute-force tracker per warm serverless instance
const loginAttempts = new Map();

function setSecurityHeaders(res) {
  res.setHeader("Cache-Control", "no-store, no-cache, must-revalidate, private");
  res.setHeader("Pragma", "no-cache");
  res.setHeader("X-Robots-Tag", "noindex, nofollow, noarchive");
  res.setHeader("X-Content-Type-Options", "nosniff");
  res.setHeader("X-Frame-Options", "DENY");
  res.setHeader("Referrer-Policy", "no-referrer");
}

function getClientIp(req) {
  const fwd = req.headers["x-forwarded-for"];
  if (typeof fwd === "string" && fwd.length > 0) {
    return fwd.split(",")[0].trim();
  }
  return req.socket?.remoteAddress || "unknown";
}

function isRateLimited(ip) {
  const now = Date.now();
  const entry = loginAttempts.get(ip);
  if (!entry) return { limited: false, retryAfterSec: 0 };
  if (entry.lockUntil && now < entry.lockUntil) {
    return { limited: true, retryAfterSec: Math.ceil((entry.lockUntil - now) / 1000) };
  }
  if (entry.lockUntil && now >= entry.lockUntil) {
    loginAttempts.delete(ip);
  }
  return { limited: false, retryAfterSec: 0 };
}

function recordFailedAttempt(ip) {
  const now = Date.now();
  if (loginAttempts.size > 1000) loginAttempts.clear();
  const cur = loginAttempts.get(ip) || { count: 0, lockUntil: 0 };
  cur.count += 1;
  if (cur.count >= MAX_LOGIN_ATTEMPTS) {
    cur.lockUntil = now + LOCKOUT_MS;
  }
  loginAttempts.set(ip, cur);
}

function clearAttempts(ip) {
  loginAttempts.delete(ip);
}

/** Verify scrypt$<saltHex>$<hashHex> password hash in constant time. */
export function verifyPassword(password, storedHash) {
  if (typeof password !== "string" || typeof storedHash !== "string") return false;
  const parts = storedHash.trim().split("$");
  if (parts.length !== 3 || parts[0] !== "scrypt") return false;
  const [, saltHex, hashHex] = parts;
  if (!saltHex || !hashHex) return false;
  try {
    const salt = Buffer.from(saltHex, "hex");
    const expected = Buffer.from(hashHex, "hex");
    if (salt.length < 16 || expected.length < 32) return false;
    const derived = crypto.scryptSync(password, salt, expected.length, { N: 16384, r: 8, p: 1 });
    return crypto.timingSafeEqual(derived, expected);
  } catch {
    return false;
  }
}

export function hashPassword(password) {
  const salt = crypto.randomBytes(16);
  const derived = crypto.scryptSync(password, salt, 64, { N: 16384, r: 8, p: 1 });
  return `scrypt$${salt.toString("hex")}$${derived.toString("hex")}`;
}

function decodeBase32(str) {
  const clean = String(str || "").toUpperCase().replace(/[^A-Z2-7]/g, "");
  let bits = 0;
  let value = 0;
  const bytes = [];
  for (const ch of clean) {
    const idx = BASE32_ALPHABET.indexOf(ch);
    if (idx === -1) continue;
    value = (value << 5) | idx;
    bits += 5;
    if (bits >= 8) {
      bytes.push((value >>> (bits - 8)) & 0xff);
      bits -= 8;
    }
  }
  return Buffer.from(bytes);
}

export function computeTotpCode(secretBase32, counter) {
  const key = decodeBase32(secretBase32);
  const buf = Buffer.alloc(8);
  buf.writeBigUInt64BE(BigInt(counter));
  const hmac = crypto.createHmac("sha1", key).update(buf).digest();
  const offset = hmac[hmac.length - 1] & 0x0f;
  const binary =
    ((hmac[offset] & 0x7f) << 24) |
    ((hmac[offset + 1] & 0xff) << 16) |
    ((hmac[offset + 2] & 0xff) << 8) |
    (hmac[offset + 3] & 0xff);
  return String(binary % 1_000_000).padStart(6, "0");
}

/** Verify 6-digit RFC 6238 TOTP code across [-1, 0, +1] 30s steps in constant time. */
export function verifyTotp(code, secretBase32, nowMs = Date.now()) {
  if (!secretBase32) return true;
  const clean = String(code || "").replace(/\s+/g, "");
  if (!/^\d{6}$/.test(clean)) return false;
  const step = Math.floor(nowMs / 1000 / 30);
  const codeBuf = Buffer.from(clean, "utf8");
  let matched = false;
  for (const offset of [-1, 0, 1]) {
    const expected = Buffer.from(computeTotpCode(secretBase32, step + offset), "utf8");
    if (crypto.timingSafeEqual(codeBuf, expected)) {
      matched = true;
    }
  }
  return matched;
}

export function signSessionToken(secret, nowSec = Math.floor(Date.now() / 1000)) {
  const payload = {
    sub: "admin",
    iat: nowSec,
    exp: nowSec + SESSION_TTL_SEC,
    jti: crypto.randomBytes(12).toString("hex")
  };
  const payloadB64 = Buffer.from(JSON.stringify(payload), "utf8").toString("base64url");
  const sigB64 = crypto.createHmac("sha256", secret).update(payloadB64).digest("base64url");
  return `${payloadB64}.${sigB64}`;
}

export function verifySessionToken(token, secret, nowSec = Math.floor(Date.now() / 1000)) {
  if (typeof token !== "string" || !secret || secret.length < 32) return null;
  const parts = token.split(".");
  if (parts.length !== 2) return null;
  const [payloadB64, sigB64] = parts;
  if (!payloadB64 || !sigB64) return null;
  try {
    const expectedSig = crypto.createHmac("sha256", secret).update(payloadB64).digest("base64url");
    const a = Buffer.from(sigB64, "utf8");
    const b = Buffer.from(expectedSig, "utf8");
    if (a.length !== b.length || !crypto.timingSafeEqual(a, b)) return null;
    const payload = JSON.parse(Buffer.from(payloadB64, "base64url").toString("utf8"));
    if (!payload || payload.sub !== "admin" || typeof payload.exp !== "number") return null;
    if (nowSec >= payload.exp) return null;
    return payload;
  } catch {
    return null;
  }
}

function parseCookies(req) {
  const raw = req.headers.cookie || "";
  const out = {};
  for (const part of raw.split(";")) {
    const idx = part.indexOf("=");
    if (idx === -1) continue;
    const k = part.slice(0, idx).trim();
    const v = part.slice(idx + 1).trim();
    if (k) out[k] = decodeURIComponent(v);
  }
  return out;
}

function isHttpsRequest(req) {
  const proto = req.headers["x-forwarded-proto"];
  return proto === "https" || process.env.VERCEL === "1";
}

function buildCookieHeader(value, maxAge, req) {
  const attrs = [
    `${COOKIE_NAME}=${encodeURIComponent(value)}`,
    "HttpOnly",
    "SameSite=Strict",
    "Path=/api",
    `Max-Age=${maxAge}`
  ];
  if (isHttpsRequest(req)) attrs.push("Secure");
  return attrs.join("; ");
}

function isSameOriginPost(req) {
  const host = req.headers.host;
  const origin = req.headers.origin;
  if (!origin) return req.headers["x-requested-with"] === "fetch";
  try {
    const u = new URL(origin);
    return u.host === host;
  } catch {
    return false;
  }
}

function csvEscape(val) {
  let s = val === null || val === undefined ? "" : String(val);
  // Prevent CSV formula injection in Excel / Sheets
  if (/^[=+\-@\t\r]/.test(s)) {
    s = "'" + s;
  }
  return `"${s.replace(/"/g, '""')}"`;
}

function rowsToCsv(rows) {
  const cols = [
    "id",
    "created_at",
    "client_timestamp_utc",
    "record_type",
    "round_num",
    "sender_name",
    "sender_email",
    "consent_verified",
    "example_id",
    "condition",
    "app_tested",
    "drama_stars_1_5",
    "mcq_added_unfelt_emotion",
    "mcq_sender_feeling_if_sent",
    "mcq_send_willingness",
    "original_draft",
    "ai_reply_rated",
    "verbatim_ai_reply",
    "screenshot_filename"
  ];
  const header = cols.join(",");
  const body = rows.map((row) => cols.map((c) => csvEscape(row[c])).join(",")).join("\n");
  return `${header}\n${body}\n`;
}

function computeSummary(rows) {
  const emails = new Set();
  const stars = [];
  let liveAiCount = 0;
  let voteCount = 0;
  const byCondition = {};

  for (const r of rows) {
    if (r.sender_email) emails.add(String(r.sender_email).trim().toLowerCase());
    if (typeof r.drama_stars_1_5 === "number") stars.push(r.drama_stars_1_5);
    if (r.record_type === "live_ai_paste" || r.record_type === "external_screenshot") {
      liveAiCount += 1;
    } else {
      voteCount += 1;
    }
    const cond = r.condition || "unspecified";
    byCondition[cond] = (byCondition[cond] || 0) + 1;
  }

  const avgStars = stars.length
    ? Number((stars.reduce((a, b) => a + b, 0) / stars.length).toFixed(2))
    : null;

  return {
    total_rows: rows.length,
    unique_participants: emails.size,
    vote_rows: voteCount,
    live_ai_rows: liveAiCount,
    avg_drama_stars: avgStars,
    by_condition: byCondition
  };
}

export default async function handler(req, res) {
  setSecurityHeaders(res);

  const sessionSecret = process.env.ADMIN_SESSION_SECRET || "";
  const passwordHash = process.env.ADMIN_PASSWORD_HASH || "";
  const totpSecret = process.env.ADMIN_TOTP_SECRET || "";
  const sbUrl = process.env.SUPABASE_URL || "";
  const sbServiceKey = process.env.SUPABASE_SERVICE_ROLE_KEY || "";

  const authConfigured = Boolean(sessionSecret.length >= 32 && passwordHash.startsWith("scrypt$"));
  const supabaseConfigured = Boolean(sbUrl && sbServiceKey);

  const urlObj = new URL(req.url, `http://${req.headers.host || "localhost"}`);
  const action = urlObj.searchParams.get("action") || (req.method === "POST" ? req.body?.action : "status");

  // Status endpoint (never leaks secrets)
  if (req.method === "GET" && (action === "status" || !action)) {
    const cookies = parseCookies(req);
    const sess = authConfigured ? verifySessionToken(cookies[COOKIE_NAME], sessionSecret) : null;
    return res.status(200).json({
      authenticated: Boolean(sess),
      auth_configured: authConfigured,
      totp_required: Boolean(totpSecret),
      supabase_configured: supabaseConfigured,
      expires_at: sess ? sess.exp : null
    });
  }

  // Logout
  if (req.method === "POST" && action === "logout") {
    if (!isSameOriginPost(req)) {
      return res.status(403).json({ error: "Invalid request origin." });
    }
    res.setHeader("Set-Cookie", buildCookieHeader("", 0, req));
    return res.status(200).json({ ok: true });
  }

  // Fail closed if auth env vars are missing
  if (!authConfigured) {
    return res.status(503).json({
      error: "Admin security credentials (ADMIN_PASSWORD_HASH, ADMIN_SESSION_SECRET) are not configured on the server."
    });
  }

  // Login
  if (req.method === "POST" && action === "login") {
    if (!isSameOriginPost(req)) {
      return res.status(403).json({ error: "Invalid request origin." });
    }
    const ip = getClientIp(req);
    const rl = isRateLimited(ip);
    if (rl.limited) {
      res.setHeader("Retry-After", String(rl.retryAfterSec));
      return res.status(429).json({
        error: `Too many failed attempts. Locked for ${Math.ceil(rl.retryAfterSec / 60)} min.`
      });
    }

    const { password, totp } = req.body || {};
    const passOk = verifyPassword(password, passwordHash);
    const totpOk = verifyTotp(totp, totpSecret);

    if (!passOk || !totpOk) {
      recordFailedAttempt(ip);
      await new Promise((r) => setTimeout(r, 450));
      return res.status(401).json({
        error: totpSecret ? "Invalid password or authenticator code." : "Invalid admin password."
      });
    }

    clearAttempts(ip);
    const token = signSessionToken(sessionSecret);
    res.setHeader("Set-Cookie", buildCookieHeader(token, SESSION_TTL_SEC, req));
    return res.status(200).json({
      ok: true,
      expires_at: Math.floor(Date.now() / 1000) + SESSION_TTL_SEC
    });
  }

  // All remaining routes require an authenticated session cookie
  const cookies = parseCookies(req);
  const sess = verifySessionToken(cookies[COOKIE_NAME], sessionSecret);
  if (!sess) {
    return res.status(401).json({ error: "Authentication required or session expired." });
  }

  if (req.method === "GET" && action === "data") {
    if (!supabaseConfigured) {
      return res.status(503).json({
        error: "Supabase server credentials (SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY) are not configured."
      });
    }

    const rawLimit = Number(urlObj.searchParams.get("limit") || 500);
    const limit = Number.isFinite(rawLimit) ? Math.min(Math.max(Math.trunc(rawLimit), 1), 2000) : 500;
    const rawOffset = Number(urlObj.searchParams.get("offset") || 0);
    const offset = Number.isFinite(rawOffset) ? Math.max(Math.trunc(rawOffset), 0) : 0;
    const filter = urlObj.searchParams.get("filter") || "all";
    const format = urlObj.searchParams.get("format") || "";

    let filterQuery = "";
    if (filter === "votes") {
      filterQuery = "&record_type=eq.multi_round_vote";
    } else if (filter === "live_ai") {
      filterQuery = "&record_type=in.(live_ai_paste,external_screenshot)";
    }

    try {
      const endpoint = `${sbUrl.replace(/\/$/, "")}/rest/v1/verified_peer_submissions?select=*&order=created_at.desc&limit=${limit}&offset=${offset}${filterQuery}`;
      const r = await fetch(endpoint, {
        headers: {
          apikey: sbServiceKey,
          Authorization: `Bearer ${sbServiceKey}`,
          Accept: "application/json"
        }
      });
      if (!r.ok) {
        return res.status(502).json({ error: `Database query failed (${r.status}).` });
      }
      const rows = await r.json();

      if (format === "csv") {
        res.setHeader("Content-Type", "text/csv; charset=utf-8");
        res.setHeader("Content-Disposition", `attachment; filename="verified_study_data_${new Date().toISOString().slice(0, 10)}.csv"`);
        return res.status(200).send(rowsToCsv(rows));
      }
      if (format === "json") {
        res.setHeader("Content-Type", "application/json; charset=utf-8");
        res.setHeader("Content-Disposition", `attachment; filename="verified_study_data_${new Date().toISOString().slice(0, 10)}.json"`);
        return res.status(200).send(JSON.stringify(rows, null, 2));
      }

      return res.status(200).json({
        summary: computeSummary(rows),
        rows
      });
    } catch {
      return res.status(500).json({ error: "Server error reading study database." });
    }
  }

  return res.status(400).json({ error: "Unsupported action." });
}
