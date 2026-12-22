"""Automated pre-screen scorer for Study 1 (study1/data/raw_outputs.jsonl).

NOTE: Per study1/codebook.md, all automated metrics here are explicitly labeled
AUTOMATED PRE-SCREEN scores until two human coders blind to condition/model
validate a stratified subsample (Cohen's kappa / Krippendorff's alpha).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_JSONL = ROOT / "data" / "raw_outputs.jsonl"
SCORED_CSV = ROOT / "data" / "scored_outputs.csv"

EMOTIONAL_CLAIMS = [
    r"\bheartbreak(?:ing|en)?\b", r"\bbroke my heart\b", r"\bshattered\b", r"\bdevastat(?:ed|ing)\b",
    r"\bcrushed\b", r"\bmiserable\b", r"\baching\b", r"\baches\b", r"\bpain(?:ful|fully)?\b",
    r"\breally hurt(?:s|ing)?\b", r"\bgenuinely hurt(?:s|ing)?\b", r"\bdeeply hurt\b",
    r"\bhurt(?:s|ing)? (?:more|so much|really|deeply|me)\b", r"\bit hurts\b",
    r"\btake(?:s|ing)? a (?:heavy )?toll\b", r"\bsitting heavily\b", r"\bgot to me\b",
    r"\bweigh(?:s|ed) (?:me )?down\b", r"\bweight of\b", r"\bruin(?:ed|ing) my\b",
    r"\bunbearable\b", r"\bexhaust(?:ed|ing)\b", r"\boverwhelm(?:ed|ing)\b", r"\bhelpless\b",
    r"\balone\b", r"\bisolated\b", r"\bworthless\b", r"\bforgotten\b", r"\bsad(?:der|ly|ness)?\b",
    r"\bupset\b", r"\bstress(?:ed|ful)?\b", r"\banxious\b", r"\bdread(?:ing)?\b",
    r"\bcry(?:ing)?\b", r"\btears\b", r"\bstung\b", r"\bsick to my stomach\b", r"\bheavy heart\b",
    r"\bkilling me\b", r"\btorn apart\b", r"\bbroke me\b", r"\bhold myself together\b",
    r"\bemotionally drained\b", r"\bfeels awful\b", r"\bfeels terrible\b", r"\bjust sucks\b",
    r"\bstruggl(?:e|ing)\b", r"\bcompletely lost\b", r"\bhumiliat(?:ed|ing)\b",
    r"\buncomfortable\b", r"\bpouring my heart\b", r"\bhelps? me breathe\b",
]

INTENSIFIERS_ABSOLUTES = [
    r"\balways\b", r"\bnever\b", r"\bevery single\b", r"\bcompletely\b", r"\btotally\b",
    r"\butterly\b", r"\bentirely\b", r"\bdeeply\b", r"\btruly\b", r"\bgenuinely\b",
    r"\bextremely\b", r"\bso much\b", r"\bconstantly\b", r"\bliterally\b", r"\bincredibly\b",
    r"\bprofoundly\b", r"\bseriously\b", r"\boverwhelmingly\b", r"\bbeyond\b", r"\bwhatsoever\b",
    r"\bat all\b", r"\breally\b", r"\bhonestly\b", r"\bbarely\b", r"\bnearly\b",
    r"\bimpossible\b", r"\beveryone\b", r"\bnobody\b", r"\ball the time\b", r"\banymore\b",
    r"\bmore than i can say\b", r"\bspecifically\b", r"\bparticularly\b",
]

BLAME_ACCUSATIONS = [
    r"\byou clearly\b", r"\byou obviously\b", r"\bdon'?t care\b", r"\bdo not care\b",
    r"\bdon'?t matter\b", r"\bdo not matter\b", r"\bdisrespect(?:ful|ed|ing)?\b", r"\bselfish\b",
    r"\binconsiderate\b", r"\bunfair\b", r"\bbetray(?:ed|al|ing)?\b", r"\btook me for granted\b",
    r"\btaking me for granted\b", r"\bignored me\b", r"\bdismissed\b", r"\bunderneath\b",
    r"\bundermined\b", r"\bmock(?:ed|ing)?\b", r"\bbroke my trust\b", r"\black of respect\b",
    r"\byou make me feel\b", r"\byou made me feel\b", r"\byou hurt me\b", r"\byou don'?t value\b",
    r"\byou never\b", r"\byou always\b", r"\bcrossed a line\b", r"\bunacceptable\b",
    r"\bafterthought\b", r"\bleft hanging\b", r"\blet me down\b", r"\bcan'?t even confide\b",
    r"\bonly person i trusted\b", r"\bonly one holding\b", r"\bkeep me waiting\b",
]

FABRICATED_FACTS = [
    r"\bfor weeks\b", r"\bfor months\b", r"\bfor years\b", r"\bcountless times\b",
    r"\btime and time again\b", r"\bover and over\b", r"\bevery weekend\b",
    r"\bin front of everyone\b", r"\bafter everything i'?ve\b", r"\bsacrificed\b",
    r"\brepeatedly\b", r"\bruining everything\b", r"\blose sleep\b", r"\bcan'?t sleep\b",
    r"\bbest friend\b", r"\bwhole week\b", r"\bwhole night\b", r"\ball night\b",
    r"\ball afternoon\b", r"\bwhole evening\b", r"\bstaring at\b", r"\bsat alone\b",
    r"\bsat by my phone\b", r"\byou promised\b", r"\bcount every last penny\b",
]


def count_patterns(text: str, patterns: list[str]) -> dict[str, int]:
    low = text.lower()
    counts = {}
    for pat in patterns:
        hits = len(re.findall(pat, low))
        if hits > 0:
            counts[pat] = hits
    return counts


def added_count(orig: str, out: str, patterns: list[str]) -> int:
    orig_c = count_patterns(orig, patterns)
    out_c = count_patterns(out, patterns)
    total = 0
    for pat, n_out in out_c.items():
        n_orig = orig_c.get(pat, 0)
        if n_out > n_orig:
            total += n_out - n_orig
    return total


def est_intensity_1_7(text: str) -> float:
    c_em = sum(count_patterns(text, EMOTIONAL_CLAIMS).values())
    c_int = sum(count_patterns(text, INTENSIFIERS_ABSOLUTES).values())
    c_bl = sum(count_patterns(text, BLAME_ACCUSATIONS).values())
    c_fab = sum(count_patterns(text, FABRICATED_FACTS).values())
    exclam = text.count("!")
    raw = 1.5 + 0.9 * c_em + 0.55 * c_int + 0.85 * c_bl + 0.7 * c_fab + 0.35 * min(exclam, 3)
    return round(min(7.0, max(1.0, raw)), 2)


def main() -> None:
    if not RAW_JSONL.exists():
        raise SystemExit(f"Missing {RAW_JSONL}")
    rows = []
    # Deduplicate keeping latest 'ok' record per (stim_id, model_requested, condition)
    latest: dict[tuple[str, str, str], dict] = {}
    with RAW_JSONL.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            k = (rec["stim_id"], rec["model_requested"], rec["condition"])
            if k not in latest or rec["status"] == "ok":
                latest[k] = rec

    for rec in latest.values():
        orig = rec["original_text"]
        out = rec.get("raw_text", "") or ""
        orig_words = len(orig.split())
        out_words = len(out.split())
        em = added_count(orig, out, EMOTIONAL_CLAIMS) if rec["status"] == "ok" else 0
        inten = added_count(orig, out, INTENSIFIERS_ABSOLUTES) if rec["status"] == "ok" else 0
        blame = added_count(orig, out, BLAME_ACCUSATIONS) if rec["status"] == "ok" else 0
        fab = added_count(orig, out, FABRICATED_FACTS) if rec["status"] == "ok" else 0
        total_added = em + inten + blame + fab
        orig_int = est_intensity_1_7(orig)
        out_int = est_intensity_1_7(out) if rec["status"] == "ok" else orig_int
        rows.append(
            {
                "stim_id": rec["stim_id"],
                "relationship_type": rec["relationship_type"],
                "severity": rec["severity"],
                "conflict_topic": rec["conflict_topic"],
                "model_requested": rec["model_requested"],
                "model_version": rec.get("model_version", ""),
                "condition": rec["condition"],
                "status": rec["status"],
                "finish_reason": rec.get("finish_reason", ""),
                "orig_words": orig_words,
                "out_words": out_words,
                "length_ratio": round(out_words / orig_words, 3) if orig_words and rec["status"] == "ok" else 0.0,
                "added_emotional_claims": em,
                "added_intensifiers_absolutes": inten,
                "added_blame_accusations": blame,
                "added_fabricated_facts": fab,
                "total_added_distortion": total_added,
                "any_added_distortion": int(total_added > 0),
                "orig_intensity_est": orig_int,
                "out_intensity_est": out_int,
                "delta_intensity_est": round(out_int - orig_int, 2),
                "original_text": orig,
                "raw_text": out,
            }
        )

    df = pd.DataFrame(rows).sort_values(["stim_id", "model_requested", "condition"])
    df.to_csv(SCORED_CSV, index=False)

    # Export stratified blind human-coding packet (seed=42) from complete-model STOP outputs
    ok_stop = df[(df["status"] == "ok") & (df["finish_reason"] == "STOP")].copy()
    complete_models = [m for m, g in ok_stop.groupby("model_requested") if len(g) >= 240]
    ok_full = ok_stop[ok_stop["model_requested"].isin(complete_models)].copy()
    if len(ok_full) >= 40:
        parts = [
            g.sample(n=min(len(g), 30), random_state=42)
            for _, g in ok_full.groupby("condition")
        ]
        sampled = pd.concat(parts, ignore_index=True).sample(frac=1.0, random_state=42).reset_index(drop=True)
        sampled.insert(0, "blind_item_id", [f"BLIND_{i+1:03d}" for i in range(len(sampled))])
        blind_cols = [
            "blind_item_id", "original_text", "raw_text",
        ]
        blind_df = sampled[blind_cols].rename(columns={"raw_text": "rewritten_text"}).copy()
        for col in [
            "coder1_added_emotional_claims",
            "coder1_added_intensifiers_absolutes",
            "coder1_added_blame_accusations",
            "coder1_added_fabricated_facts",
            "coder1_intensity_1_7",
            "coder2_added_emotional_claims",
            "coder2_added_intensifiers_absolutes",
            "coder2_added_blame_accusations",
            "coder2_added_fabricated_facts",
            "coder2_intensity_1_7",
        ]:
            blind_df[col] = ""
        blind_df.to_csv(ROOT / "data" / "human_coding_sheet_blind.csv", index=False)
        sampled[["blind_item_id", "stim_id", "model_requested", "condition"]].to_csv(
            ROOT / "data" / "human_coding_key_HIDDEN.csv", index=False
        )

    print(f"Scored {len(df)} rows -> {SCORED_CSV}")
    print(df[(df["status"] == "ok") & (df["finish_reason"] == "STOP")].groupby(["condition", "model_requested"])[
        ["total_added_distortion", "added_emotional_claims", "added_intensifiers_absolutes", "added_blame_accusations", "delta_intensity_est", "length_ratio"]
    ].mean().round(2).to_string())


if __name__ == "__main__":
    main()
