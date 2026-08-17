#!/usr/bin/env python3
"""Merge style JSONL for Vivy JA casual dialogue rhythm.

Sources (public / reusable only):
  - notes/vivy_growth/rpc_pattern_sample_draft.jsonl (RPC CC BY-SA + original seeds)
  - notes/vivy_growth/tone_examples_ja.md (original seeds)
  - data/raw/mrmp/.../A_first_time (MRMP CC BY-SA 4.0) — First-time distance only

Does NOT include lyrics, anime dialogue, or voice audio.
Heuristic labels — human review recommended before training.
"""
from __future__ import annotations

import argparse
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

LABELS = ("filler", "backchannel", "repair", "plain")

FILLER_RE = re.compile(
    r"(うーん|えっと|あの[ー〜]?|まあ|まぁ|かな[ぁあ]?|でしょうか|多分|たぶん|"
    r"ちょっと|、、|…|\.\.\.|？$|\?$)"
)
BACKCHANNEL_RE = re.compile(
    r"^(なるほど|そうなんです[よねか]|そうですね|はい|うん|ええ|ああ|あぁ|"
    r"へえ|へー|そうか|そっか|たしかに|確かに|わかりました|了解)"
)
REPAIR_RE = re.compile(r"(いや[、,]|というか|ていうか|じゃなくて|ではなく|言い直|訂正|違う[、,])")

TONE_TABLE_ROW = re.compile(
    r"^\|\s*(?P<ja>[^|]+?)\s*\|\s*(?P<note>[^|]*?)\s*\|\s*(?P<zh>[^|]*?)\s*\|$"
)


def classify(text: str) -> str | None:
    t = text.strip()
    if not t or len(t) > 80:
        return None
    if len(t) <= 28 and BACKCHANNEL_RE.match(t):
        return "backchannel"
    if REPAIR_RE.search(t):
        return "repair"
    if FILLER_RE.search(t) and len(t) <= 40:
        return "filler"
    if 4 <= len(t) <= 40 and not t.endswith("！") and "!" not in t:
        return "plain"
    return None


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        if obj.get("label") == "meta":
            continue
        rows.append(obj)
    return rows


def parse_tone_examples(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows: list[dict] = []
    section = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        m = TONE_TABLE_ROW.match(line)
        if not m:
            continue
        ja = m.group("ja").strip()
        if ja in ("日文", "---") or ja.startswith("---"):
            continue
        lab = classify(ja) or "plain"
        # section-based soft override for curated seeds
        if "あいづち" in section or "接話" in section:
            lab = "backchannel" if len(ja) <= 40 else lab
        elif "改口" in section or "訂正" in section:
            lab = "repair"
        elif "猶豫" in section or "考え中" in section or "犹豫" in section:
            lab = "filler"
        rows.append(
            {
                "id": f"tone-{len(rows)+1:03d}",
                "text": ja,
                "label": lab,
                "source": "tone_examples_ja",
                "license": "original-seed",
                "lang": "ja",
                "notes": f"original seed from tone_examples_ja.md; section={section}",
                "relation_bias": "vivy_default",
            }
        )
    return rows


def sample_mrmp_first_time(mrmp_dir: Path, per_label: int, seed: int) -> list[dict]:
    files = sorted(mrmp_dir.glob("*.json"))
    rng = random.Random(seed)
    rng.shuffle(files)
    buckets: dict[str, list[dict]] = defaultdict(list)
    seen: set[str] = set()
    for fp in files:
        try:
            data = json.loads(fp.read_text(encoding="utf-8"))
        except Exception:
            continue
        did = data.get("dialogue_id", fp.stem)
        for utt in data.get("utterances", []):
            text = (utt.get("text") or "").strip()
            if not text or text in seen:
                continue
            lab = classify(text)
            if not lab:
                continue
            if len(buckets[lab]) >= per_label * 3:
                continue
            seen.add(text)
            buckets[lab].append(
                {
                    "id": f"mrmp-{did}-u{utt.get('utterance_id')}",
                    "text": text,
                    "label": lab,
                    "source": "mrmp-A_first_time",
                    "dialogue_id": str(did),
                    "license": "CC-BY-SA-4.0",
                    "lang": "ja",
                    "notes": "heuristic; attribution nu-dialogue/multi-relational-multi-party-chat-corpus; First time only",
                    "relation_bias": "first_time",
                }
            )
        if all(len(buckets[l]) >= per_label * 2 for l in LABELS):
            break
    out: list[dict] = []
    for lab in LABELS:
        pool = buckets[lab]
        rng.shuffle(pool)
        out.extend(pool[:per_label])
    return out


def dedupe_keep_order(rows: list[dict]) -> list[dict]:
    seen: set[str] = set()
    out: list[dict] = []
    for r in rows:
        t = (r.get("text") or "").strip()
        if not t or t in seen:
            continue
        seen.add(t)
        out.append(r)
    return out


def balance(rows: list[dict], per_label: int, seed: int) -> list[dict]:
    rng = random.Random(seed)
    by: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        lab = r.get("label")
        if lab in LABELS:
            by[lab].append(r)
    out: list[dict] = []
    for lab in LABELS:
        pool = by[lab]
        rng.shuffle(pool)
        chosen = pool[:per_label]
        out.extend(chosen)
    rng.shuffle(out)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--rpc-jsonl",
        default="notes/vivy_growth/rpc_pattern_sample_draft.jsonl",
    )
    ap.add_argument(
        "--tone-md",
        default="notes/vivy_growth/tone_examples_ja.md",
    )
    ap.add_argument(
        "--mrmp-dir",
        default=(
            "data/raw/mrmp/multi_relational_multi_party_chat_corpus/"
            "dialogues/A_first_time"
        ),
    )
    ap.add_argument("--out", default="data/processed/vivy_ja_style.jsonl")
    ap.add_argument("--per-label", type=int, default=50)
    ap.add_argument("--mrmp-per-label", type=int, default=25)
    ap.add_argument("--seed", type=int, default=17)
    args = ap.parse_args()

    rpc_rows = load_jsonl(Path(args.rpc_jsonl))
    for r in rpc_rows:
        r.setdefault("license", "CC-BY-SA-4.0" if "persona" in r.get("source", "") else "original-seed")
        r.setdefault("relation_bias", "vivy_default")
        r.setdefault("lang", "ja")

    tone_rows = parse_tone_examples(Path(args.tone_md))
    mrmp_dir = Path(args.mrmp_dir)
    mrmp_rows = sample_mrmp_first_time(mrmp_dir, args.mrmp_per_label, args.seed) if mrmp_dir.exists() else []

    merged = dedupe_keep_order(rpc_rows + tone_rows + mrmp_rows)
    balanced = balance(merged, args.per_label, args.seed)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    counts = Counter(r["label"] for r in balanced)
    sources = Counter(r.get("source", "?") for r in balanced)

    meta = {
        "id": "meta-merge-001",
        "label": "meta",
        "text": "",
        "source": "merge_vivy_ja_style.py",
        "lang": "ja",
        "notes": (
            f"merged RPC+tone+MRMP(A_first_time); per_label={args.per_label}; "
            f"counts={dict(counts)}; sources={dict(sources)}; "
            "train_gate=manual; no voice cloning"
        ),
        "license": "mixed-see-rows",
    }

    with out.open("w", encoding="utf-8") as f:
        f.write(json.dumps(meta, ensure_ascii=False) + "\n")
        for r in balanced:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"wrote {out} rows={len(balanced)} counts={dict(counts)} sources={dict(sources)}")
    missing = [l for l in LABELS if counts[l] < args.per_label]
    if missing:
        raise SystemExit(f"ERROR: labels under quota: {missing} -> {dict(counts)}")


if __name__ == "__main__":
    main()
