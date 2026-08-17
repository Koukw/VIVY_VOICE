#!/usr/bin/env python3
"""Sample short JA utterances from local RealPersonaChat mirror.

License: RealPersonaChat is CC BY-SA 4.0 (nu-dialogue).
Heuristic labels only — human review recommended before training.
Does NOT copy full dialogues; emits short utterances with attribution.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from ja_style_classify import LABELS, classify  # noqa: E402


def load_existing(path: Path) -> list[dict]:
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        if obj.get("label") == "meta":
            continue
        rows.append(obj)
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--rpc-dir",
        default="data/raw/real-persona-chat/real_persona_chat/dialogues",
    )
    ap.add_argument(
        "--out",
        default="notes/vivy_growth/rpc_pattern_sample_draft.jsonl",
    )
    ap.add_argument("--per-label", type=int, default=50)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--max-files", type=int, default=2500)
    ap.add_argument(
        "--rebuild",
        action="store_true",
        help="Drop existing real-persona-chat rows and resample with current classifier",
    )
    args = ap.parse_args()

    random.seed(args.seed)
    rpc_dir = Path(args.rpc_dir)
    out = Path(args.out)
    existing = load_existing(out)
    if args.rebuild:
        existing = [r for r in existing if r.get("source") != "real-persona-chat"]

    by_label: dict[str, list[dict]] = defaultdict(list)
    seen_text = set()
    for row in existing:
        lab = row.get("label")
        if lab in LABELS:
            # Re-validate seed labels with current rules when rebuilding
            if args.rebuild and row.get("source") != "real-persona-chat":
                new_lab = classify(row.get("text", "")) or lab
                row = {**row, "label": new_lab}
                lab = new_lab
            by_label[lab].append(row)
            seen_text.add(row.get("text", "").strip())

    files = sorted(rpc_dir.glob("*.json"))
    random.shuffle(files)
    files = files[: args.max_files]

    buckets: dict[str, list[dict]] = defaultdict(list)
    for fp in files:
        try:
            data = json.loads(fp.read_text(encoding="utf-8"))
        except Exception:
            continue
        did = data.get("dialogue_id", fp.stem)
        for utt in data.get("utterances", []):
            text = (utt.get("text") or "").strip()
            if not text or text in seen_text:
                continue
            lab = classify(text)
            if not lab:
                continue
            buckets[lab].append(
                {
                    "id": f"rpc-{did}-u{utt.get('utterance_id')}",
                    "text": text,
                    "label": lab,
                    "source": "real-persona-chat",
                    "dialogue_id": str(did),
                    "license": "CC-BY-SA-4.0",
                    "lang": "ja",
                    "notes": "heuristic label from local mirror; attribution nu-dialogue/real-persona-chat",
                }
            )

    added = Counter()
    for lab in LABELS:
        need = max(0, args.per_label - len(by_label[lab]))
        cand = buckets[lab]
        random.shuffle(cand)
        for row in cand:
            if need <= 0:
                break
            if row["text"] in seen_text:
                continue
            by_label[lab].append(row)
            seen_text.add(row["text"])
            added[lab] += 1
            need -= 1

    seeds = [r for r in existing if r.get("source") != "real-persona-chat"]
    rpc_rows = []
    for lab in LABELS:
        rpc_rows.extend(
            [r for r in by_label[lab] if r.get("source") == "real-persona-chat"]
        )
    final = []
    seen_id = set()
    for row in seeds + rpc_rows:
        rid = row.get("id")
        if rid in seen_id:
            continue
        seen_id.add(rid)
        final.append(row)

    counts = Counter(r["label"] for r in final)
    meta = {
        "id": "_meta",
        "text": "",
        "label": "meta",
        "source": "batch_O_classifier_fix",
        "lang": "ja",
        "notes": (
            f"Batch O rebuild={args.rebuild} {args.per_label}/label. "
            f"counts={dict(counts)}; added={dict(added)}. "
            "Classifier: no bare というか/ちょっと; attribution nu-dialogue/real-persona-chat."
        ),
    }
    lines = [json.dumps(r, ensure_ascii=False) for r in final]
    lines.append(json.dumps(meta, ensure_ascii=False))
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", out)
    print("counts", dict(counts))
    print("added", dict(added))


if __name__ == "__main__":
    main()
