#!/usr/bin/env python3
"""DRAFT SFT launcher for Vivy JA casual dialogue style (text-only).

Status: scaffolding only. Does NOT run training unless:
  1) notes/vivy_growth/state.md has 允許訓練=是
  2) --i-know-what-im-doing is passed
  3) torch / a base model / GPU (or --allow-cpu) are available

This script never clones voices, never loads audio, and never pushes upstream.
Data expected: data/processed/vivy_ja_style.jsonl (short JA utterances + labels).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

STATE_PATH = Path("notes/vivy_growth/state.md")
DEFAULT_DATA = Path("data/processed/vivy_ja_style.jsonl")

ALLOW_TRAIN_RE = re.compile(r"允許訓練\s*\|\s*\*\*(是|否)\*\*")


def read_allow_train(state_path: Path) -> bool:
    if not state_path.exists():
        return False
    text = state_path.read_text(encoding="utf-8")
    m = ALLOW_TRAIN_RE.search(text)
    return bool(m and m.group(1) == "是")


def load_rows(path: Path) -> list[dict]:
    rows: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        if obj.get("label") in (None, "meta"):
            continue
        text = (obj.get("text") or "").strip()
        if not text:
            continue
        rows.append(obj)
    return rows


def check_env(allow_cpu: bool) -> list[str]:
    problems: list[str] = []
    try:
        import torch  # noqa: F401
    except Exception:
        problems.append("torch not installed")
        return problems
    import torch

    if not torch.cuda.is_available() and not allow_cpu:
        problems.append("CUDA unavailable (pass --allow-cpu to override for dry smoke)")
    return problems


def print_plan(rows: list[dict], args: argparse.Namespace) -> None:
    from collections import Counter

    labels = Counter(r.get("label") for r in rows)
    sources = Counter(r.get("source") for r in rows)
    print("=== SFT draft plan (not executed unless gates pass) ===")
    print(f"data: {args.data}  n={len(rows)}")
    print(f"labels: {dict(labels)}")
    print(f"sources: {dict(sources)}")
    print(f"base_model: {args.base_model or '<REQUIRED: set --base-model>'}")
    print(
        "suggested hyperparams: epochs=1-2 lr=1e-5..2e-5 lora_rank=8-16 "
        "max_samples=2000-5000 relation_default=first_time"
    )
    print("excluded: ASDC main body, lyrics, anime full dialogue, voice audio")
    print("output dir (suggested): data/processed/sft_runs/<timestamp>/")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", type=Path, default=DEFAULT_DATA)
    ap.add_argument("--state", type=Path, default=STATE_PATH)
    ap.add_argument("--base-model", default="", help="HF model id or local path")
    ap.add_argument(
        "--dry-run",
        action="store_true",
        default=True,
        help="Only validate gates + print plan (default)",
    )
    ap.add_argument(
        "--no-dry-run",
        action="store_true",
        help="Attempt real training path (still gated)",
    )
    ap.add_argument(
        "--i-know-what-im-doing",
        action="store_true",
        help="Required second confirm to leave dry-run",
    )
    ap.add_argument("--allow-cpu", action="store_true")
    args = ap.parse_args()
    dry = not args.no_dry_run

    if not args.data.exists():
        print(f"ERROR: missing data file {args.data}", file=sys.stderr)
        return 2
    rows = load_rows(args.data)
    if len(rows) < 50:
        print(f"ERROR: too few rows ({len(rows)}); expected style draft", file=sys.stderr)
        return 2

    allow = read_allow_train(args.state)
    print(f"state allow-train: {'是' if allow else '否'} ({args.state})")
    print_plan(rows, args)

    if dry:
        print("RESULT: dry-run only → 待人工啟動訓練")
        return 0

    if not allow:
        print("REFUSED: state.md 允許訓練≠是 → 待人工啟動訓練", file=sys.stderr)
        return 3
    if not args.i_know_what_im_doing:
        print("REFUSED: pass --i-know-what-im-doing to confirm", file=sys.stderr)
        return 3
    if not args.base_model:
        print("REFUSED: --base-model required", file=sys.stderr)
        return 3

    problems = check_env(args.allow_cpu)
    if problems:
        print("REFUSED env:", "; ".join(problems), file=sys.stderr)
        return 4

    # Intentionally unimplemented: keep draft safe until human fills trainer body.
    print(
        "STUB: gates passed, but trainer body is not implemented yet. "
        "Wire peft/trl here manually; do not push to Open-LLM-VTuber upstream.",
        file=sys.stderr,
    )
    return 5


if __name__ == "__main__":
    raise SystemExit(main())
