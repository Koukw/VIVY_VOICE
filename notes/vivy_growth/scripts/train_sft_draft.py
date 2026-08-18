#!/usr/bin/env python3
"""DRAFT SFT launcher for Vivy JA casual dialogue style (text-only).

Status: peft/trl body is wired, but does NOT run training unless:
  1) notes/vivy_growth/state.md has 允許訓練=是
  2) --no-dry-run AND --i-know-what-im-doing
  3) --base-model is set
  4) torch (+ preferably CUDA) / transformers / peft / trl / datasets are available

This script never clones voices, never loads audio, and never pushes upstream.
Data expected: data/processed/vivy_ja_style.jsonl (short JA utterances + labels).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

STATE_PATH = Path("notes/vivy_growth/state.md")
DEFAULT_DATA = Path("data/processed/vivy_ja_style.jsonl")
DEFAULT_OUT_ROOT = Path("data/processed/sft_runs")

ALLOW_TRAIN_RE = re.compile(r"允許訓練\s*\|\s*\*\*(是|否)\*\*")

LABEL_HINT = {
    "filler": "短いフィラー／ためらい。短く、押し出さない。",
    "backchannel": "あいづち。相手の話を促す短い反応。",
    "repair": "言い直し・訂正。明確に撤回してから言い直す。",
    "plain": "自然な雑談応答。丁寧すぎず、ぶっきらぼうでもない。",
}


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


def check_train_deps() -> list[str]:
    missing: list[str] = []
    for mod in ("transformers", "peft", "trl", "datasets"):
        try:
            __import__(mod)
        except Exception:
            missing.append(mod)
    return missing


def rows_to_sft_records(rows: list[dict], max_samples: int) -> list[dict]:
    out: list[dict] = []
    for r in rows:
        if len(out) >= max_samples:
            break
        label = str(r.get("label") or "plain")
        text = (r.get("text") or "").strip()
        hint = LABEL_HINT.get(label, LABEL_HINT["plain"])
        relation = r.get("relation_bias") or "first_time"
        prompt = (
            "あなたは Vivy。日本語の自然な口語で短く返す。"
            f"関係性の目安: {relation}。"
            f"狙いの話し方: {hint}"
            "歌詞・アニメ台詞の複製はしない。"
        )
        # Causal SFT: single-turn completion on assistant utterance.
        out.append(
            {
                "text": f"### 指示\n{prompt}\n\n### 応答\n{text}",
                "label": label,
                "source": r.get("source"),
                "id": r.get("id"),
            }
        )
    return out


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
        f"max_samples={args.max_samples} relation_default=first_time"
    )
    print("excluded: ASDC main body, lyrics, anime full dialogue, voice audio")
    print(f"output dir (suggested): {args.output_dir or DEFAULT_OUT_ROOT / '<timestamp>'}/")
    deps = check_train_deps()
    if deps:
        print(f"train deps missing (ok for dry-run): {', '.join(deps)}")
    else:
        print("train deps: transformers/peft/trl/datasets importable")


def run_lora_sft(rows: list[dict], args: argparse.Namespace) -> int:
    """Minimal LoRA SFT via trl.SFTTrainer. Text-only; gated by caller."""
    missing = check_train_deps()
    if missing:
        print(
            "REFUSED deps: missing " + ", ".join(missing) + " (pip install then retry)",
            file=sys.stderr,
        )
        return 4

    import torch
    from datasets import Dataset
    from peft import LoraConfig
    from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments
    from trl import SFTTrainer

    records = rows_to_sft_records(rows, args.max_samples)
    if len(records) < 16:
        print(f"REFUSED: too few sft records ({len(records)})", file=sys.stderr)
        return 2

    out_dir = args.output_dir
    if out_dir is None:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        out_dir = DEFAULT_OUT_ROOT / stamp
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"loading base model: {args.base_model}")
    tok = AutoTokenizer.from_pretrained(args.base_model, use_fast=True)
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token

    dtype = torch.float16 if torch.cuda.is_available() else torch.float32
    model = AutoModelForCausalLM.from_pretrained(
        args.base_model,
        torch_dtype=dtype,
        device_map="auto" if torch.cuda.is_available() else None,
    )
    if not torch.cuda.is_available():
        model = model.to("cpu")

    lora = LoraConfig(
        r=args.lora_rank,
        lora_alpha=max(16, args.lora_rank * 2),
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=args.lora_targets.split(","),
    )

    ds = Dataset.from_list([{"text": r["text"]} for r in records])
    # Keep run tiny by default; human can raise epochs/max_samples.
    targs = TrainingArguments(
        output_dir=str(out_dir),
        num_train_epochs=args.epochs,
        per_device_train_batch_size=args.batch_size,
        gradient_accumulation_steps=args.grad_accum,
        learning_rate=args.lr,
        logging_steps=10,
        save_strategy="epoch",
        report_to=[],
        fp16=torch.cuda.is_available(),
        bf16=False,
        remove_unused_columns=False,
    )

    # trl API differs across versions; try modern then older kwargs.
    try:
        trainer = SFTTrainer(
            model=model,
            args=targs,
            train_dataset=ds,
            peft_config=lora,
            processing_class=tok,
            dataset_text_field="text",
            max_seq_length=args.max_seq_length,
        )
    except TypeError:
        trainer = SFTTrainer(
            model=model,
            args=targs,
            train_dataset=ds,
            peft_config=lora,
            tokenizer=tok,
            dataset_text_field="text",
            max_seq_length=args.max_seq_length,
        )

    print(f"starting LoRA SFT → {out_dir} (n={len(records)})")
    trainer.train()
    trainer.save_model(str(out_dir / "adapter"))
    tok.save_pretrained(str(out_dir / "adapter"))
    meta = {
        "base_model": args.base_model,
        "n_samples": len(records),
        "epochs": args.epochs,
        "lr": args.lr,
        "lora_rank": args.lora_rank,
        "data": str(args.data),
        "note": "text-style only; no voice clone; do not push Open-LLM-VTuber upstream",
        "finished_utc": datetime.now(timezone.utc).isoformat(),
    }
    (out_dir / "run_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"RESULT: training finished → {out_dir}")
    return 0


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
    ap.add_argument("--output-dir", type=Path, default=None)
    ap.add_argument("--max-samples", type=int, default=2000)
    ap.add_argument("--epochs", type=float, default=1.0)
    ap.add_argument("--lr", type=float, default=2e-5)
    ap.add_argument("--lora-rank", type=int, default=8)
    ap.add_argument(
        "--lora-targets",
        default="q_proj,v_proj",
        help="Comma-separated LoRA target module names",
    )
    ap.add_argument("--batch-size", type=int, default=1)
    ap.add_argument("--grad-accum", type=int, default=8)
    ap.add_argument("--max-seq-length", type=int, default=512)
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

    return run_lora_sft(rows, args)


if __name__ == "__main__":
    raise SystemExit(main())
