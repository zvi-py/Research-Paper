/**
 * Google Sheets Auto-Collector for Dear Research Paper Web App (Free Forever)
 *
 * HOW TO SET UP IN 2 MINUTES (ZERO COST):
 * 1. Create a new blank Google Sheet in your Google Drive (e.g., "AI_Psychology_Study_Proofs").
 *    KEEP THIS SHEET PRIVATE (only you should view it, since it contains participants' real names & emails).
 * 2. In the Google Sheet menu, click: Extensions -> Apps Script.
 * 3. Delete any default code, paste this entire file, and click Save.
 * 4. Click Deploy -> New deployment -> Select type: Web app:
 *      - Description: "Study Form Collector"
 *      - Execute as: Me (your Gmail)
 *      - Who has access: Anyone
 *    Click Deploy, authorize when Google prompts, and copy the Web app URL (ends in /exec).
 * 5. Open index.html in this repo, paste that URL into:
 *      const SHEET_WEBHOOK_URL = "YOUR_COPIED_EXEC_URL_HERE";
 *    Commit and push. Every vote & screenshot from then on appends automatically as a new row!
 */

const SHEET_NAME = "Verified_Submissions";
const HEADERS = [
  "server_received_utc",
  "client_timestamp_utc",
  "record_type",
  "round_num",
  "sender_name",
  "sender_email",
  "consent_verified",
  "example_id",
  "condition",
  "app_tested",
  "original_draft",
  "ai_reply_rated",
  "drama_stars_1_5",
  "mcq_added_unfelt_emotion",
  "mcq_sender_feeling_if_sent",
  "mcq_send_willingness",
  "verbatim_ai_reply",
  "screenshot_filename"
];

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    let sheet = ss.getSheetByName(SHEET_NAME) || ss.getSheets()[0];
    if (!sheet) {
      sheet = ss.insertSheet(SHEET_NAME);
    }
    if (sheet.getName() !== SHEET_NAME && sheet.getLastRow() <= 1) {
      sheet.setName(SHEET_NAME);
    }
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(HEADERS);
      sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight("bold");
    }

    const raw = (e && e.postData && e.postData.contents) ? e.postData.contents : "{}";
    const data = JSON.parse(raw);

    if (!data.sender_name || !data.sender_email || !data.consent_verified) {
      return ContentService
        .createTextOutput(JSON.stringify({ ok: false, error: "Missing required proof fields (name, email, consent)." }))
        .setMimeType(ContentService.MimeType.JSON);
    }

    sheet.appendRow([
      new Date().toISOString(),
      data.timestamp_utc || "",
      data.record_type || "multi_round_vote",
      data.round_num || "",
      String(data.sender_name).trim(),
      String(data.sender_email).trim().toLowerCase(),
      Boolean(data.consent_verified),
      data.example_id || "",
      data.condition || "",
      data.app_tested || "",
      data.original_draft || "",
      data.ai_reply_rated || "",
      data.drama_stars_1_5 || "",
      data.mcq_added_unfelt_emotion || "",
      data.mcq_sender_feeling_if_sent || "",
      data.mcq_send_willingness || "",
      data.verbatim_ai_reply || "",
      data.screenshot_filename || ""
    ]);

    return ContentService
      .createTextOutput(JSON.stringify({ ok: true }))
      .setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService
      .createTextOutput(JSON.stringify({ ok: false, error: String(err) }))
      .setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}
