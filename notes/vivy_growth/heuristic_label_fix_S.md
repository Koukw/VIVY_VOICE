# Heuristic 標註：`でしょうか` 收緊（批次 S′）

更新：`2026-08-17T10:05:00Z`  
目標：消除 QA-Q 殘留的「禮貌軟問 → filler」假陽性。

## 規則變更

| 問題 | 舊行為（Q） | 新行為（S′） |
| --- | --- | --- |
| 裸 `でしょうか` | 直接觸發 filler | **不再**單獨觸發 |
| `でしょうか`＋猶豫線索 | （同上） | 僅當附近有 `…`／`...`／`、、`／`えっと`／`うーん`／`あの` 且長度 ≤40 才標 filler |
| 其他（`かな`／`えっと` 等） | 不變 | 不變 |

## 驗證

| 句子 | 期望 | classify() |
| --- | --- | --- |
| `止める方法はないのでしょうか。` | plain | plain |
| `えっと、これでしょうか……` | filler | filler |
| `え？` | filler | filler |
| `ほかには何を食べたの？` | plain | plain |

## 重產結果

- `sample_rpc_patterns.py --rebuild --seed 20260817` → 每類約 50（backchannel 49／plain 51 近似）
- `merge_vivy_ja_style.py` → `data/processed/vivy_ja_style.jsonl`：**每類 50**；來源 RPC 121／MRMP-A 52／tone 27
- 非 tone 列規則自洽：**0 mismatch**
- 合併檔內含 `でしょうか` 的列：1（tone-046 為章節覆寫教學句，可接受）

## 結論

- `でしょうか` 假陽性已收緊；草稿可進入人工定稿／SFT 腳本草稿階段。
- **仍不自動訓練**（閘門=否；無 GPU／torch；`train_sft_draft.py` 僅 dry-run）。
