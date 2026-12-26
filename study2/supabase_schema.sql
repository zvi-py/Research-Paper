-- Private Verified Participant Proof Table (Supabase Postgres)
-- Applied to project stslezpdutqladtezijg. Keeps all sender names/emails private (INSERT-only for public visitors).

CREATE TABLE IF NOT EXISTS public.verified_peer_submissions (
  id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  client_timestamp_utc TIMESTAMPTZ,
  record_type TEXT NOT NULL DEFAULT 'multi_round_vote',
  round_num INTEGER CHECK (round_num IS NULL OR (round_num BETWEEN 1 AND 20)),
  sender_name TEXT NOT NULL,
  sender_email TEXT NOT NULL,
  consent_verified BOOLEAN NOT NULL DEFAULT FALSE,
  example_id TEXT,
  condition TEXT,
  app_tested TEXT,
  original_draft TEXT,
  ai_reply_rated TEXT,
  drama_stars_1_5 INTEGER CHECK (drama_stars_1_5 IS NULL OR (drama_stars_1_5 BETWEEN 1 AND 5)),
  mcq_added_unfelt_emotion TEXT,
  mcq_sender_feeling_if_sent TEXT,
  mcq_send_willingness TEXT,
  verbatim_ai_reply TEXT,
  screenshot_filename TEXT
);

CREATE INDEX IF NOT EXISTS idx_verified_peer_submissions_created_at
  ON public.verified_peer_submissions (created_at DESC);

CREATE INDEX IF NOT EXISTS idx_verified_peer_submissions_type_created
  ON public.verified_peer_submissions (record_type, created_at DESC);

ALTER TABLE public.verified_peer_submissions ENABLE ROW LEVEL SECURITY;

REVOKE SELECT, UPDATE, DELETE ON TABLE public.verified_peer_submissions FROM anon, authenticated;
GRANT INSERT ON TABLE public.verified_peer_submissions TO anon;

-- Allow static site / public visitors ONLY to insert consented rows; nobody on the public internet can SELECT/read names or emails!
DROP POLICY IF EXISTS "allow_anon_insert_consented_only" ON public.verified_peer_submissions;
CREATE POLICY "allow_anon_insert_consented_only"
  ON public.verified_peer_submissions
  FOR INSERT
  TO anon
  WITH CHECK (
    consent_verified = TRUE
    AND length(trim(sender_name)) >= 2
    AND length(trim(sender_name)) <= 120
    AND position('@' IN sender_email) > 1
    AND length(trim(sender_email)) <= 180
  );
