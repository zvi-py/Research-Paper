#!/usr/bin/env node
/**
 * Generate server-side credentials for /api/admin (Vercel Environment Variables).
 * Runs completely offline on your computer; secrets are NEVER saved in Git.
 *
 * Usage:
 *   node study2/generate_admin_secrets.mjs
 */

import crypto from "node:crypto";
import readline from "node:readline";

const BASE32_ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";

function toBase32(buf) {
  let bits = 0;
  let value = 0;
  let out = "";
  for (const b of buf) {
    value = (value << 8) | b;
    bits += 8;
    while (bits >= 5) {
      out += BASE32_ALPHABET[(value >>> (bits - 5)) & 31];
      bits -= 5;
    }
  }
  if (bits > 0) out += BASE32_ALPHABET[(value << (5 - bits)) & 31];
  return out;
}

const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
const ask = (q) => new Promise((resolve) => rl.question(q, resolve));

try {
  const pw = (await ask("Choose a strong admin password (min 12 chars): ")).trim();
  if (pw.length < 12) {
    console.error("Error: please use at least 12 characters.");
    process.exit(1);
  }
  const want2fa = (await ask("Enable 2FA Authenticator App (y/N)? ")).trim().toLowerCase() === "y";

  const salt = crypto.randomBytes(16);
  const derived = crypto.scryptSync(pw, salt, 64, { N: 16384, r: 8, p: 1 });
  const passwordHash = `scrypt$${salt.toString("hex")}$${derived.toString("hex")}`;
  const sessionSecret = crypto.randomBytes(32).toString("hex");

  console.log("\n=== COPY INTO VERCEL -> PROJECT SETTINGS -> ENVIRONMENT VARIABLES ===\n");
  console.log(`ADMIN_PASSWORD_HASH=${passwordHash}`);
  console.log(`ADMIN_SESSION_SECRET=${sessionSecret}`);

  if (want2fa) {
    const totpSecret = toBase32(crypto.randomBytes(20));
    console.log(`ADMIN_TOTP_SECRET=${totpSecret}`);
    console.log("\nAdd to Google Authenticator / Authy (Time-based, 6 digits):");
    console.log(`otpauth://totp/ResearchVault:Admin?secret=${totpSecret}&issuer=ResearchVault`);
  }
  console.log("\nAlso add your Supabase server keys (from Supabase -> Project Settings -> API):");
  console.log("SUPABASE_URL=https://YOUR_PROJECT_ID.supabase.co");
  console.log("SUPABASE_SERVICE_ROLE_KEY=your_service_role_key_here\n");
} finally {
  rl.close();
}
