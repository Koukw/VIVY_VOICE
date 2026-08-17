# 可訓練清單／Manifest

更新：`2026-08-17T02:05:22Z`  
訓練閘門：`允許訓練=否`（見 `state.md`）→ **本回合不啟動訓練；待人工啟動。**

## 資料項目

| ID | 路徑／來源 | 授權 | 標註建議 | 用途 | 狀態 |
| --- | --- | --- | --- | --- | --- |
| DATA-001 | `data/raw/real-persona-chat/`（本機 mirror；gitignore） | CC BY-SA 4.0 | 標 `filler`/`backchannel`/`repair`/`plain`；遮罩欄位保持 | 日文雜談節奏 SFT／風格參考 | mirrored_local |
| DATA-002 | `notes/vivy_growth/tone_examples_ja.md` | 本倉庫原創 | 已人工分類 | 少樣本風格種子 | ready_local |
| DATA-003 | `data/raw/mrmp/`（本機 mirror；gitignore） | CC BY-SA 4.0 | `dialogue_type`＋`proactiveness` 1–5 | 初對面節奏／主動度對照 | mirrored_local |
| DATA-004 | `notes/vivy_growth/rpc_pattern_sample_draft.jsonl` | 原創 seed＋RPC CC BY-SA 短摘 | 每類 **50**（heuristic；待人工複核） | 批次 I 分類樣本 | ready_local |
| DATA-005 | `notes/vivy_growth/mrmp_distance_contrast.md` | 對照筆記 | A/B 權重建議 | 關係閘門設計參考 | ready_local |
| DATA-006 | `notes/vivy_growth/mrmp_proactiveness_samples.md` | MRMP 自帶 evaluations | proactiveness 樣例 | 主動搭話密度參考 | ready_local |
| DATA-007 | `notes/vivy_growth/scripts/sample_rpc_patterns.py` | 本倉庫原創 | — | 本機抽樣可重跑 | ready_local |

## 建議訓練參數（僅筆記，未執行）

```text
task: Japanese casual dialogue style / response rhythm (text)
base_model: <人工指定>
data:
  - RealPersonaChat 本機抽樣（先用 DATA-004；可擴至 2k–5k）
  - MRMP A_first_time 抽樣（0.5k–1k；權重高於 Family）
  - tone_examples_ja + rpc_pattern_sample_draft
max_samples_first_run: 2k–5k utterances（先小）
epochs: 1–2
lr: 1e-5 ~ 2e-5
lora_rank: 8–16
context: 對話多輪 4–8 turns
eval: 人工抽 30 輪（猶豫／改口／あいづち／初對面距離／主動度覆蓋）
禁止: 音訊克隆、歌詞、劇中台詞全文、NC/ND 語料、特定話者冒充
```

## JSONL 欄位

```json
{"id":"rpc-…","text":"なるほど。","label":"backchannel","source":"real-persona-chat","dialogue_id":"…","license":"CC-BY-SA-4.0","lang":"ja","notes":"…"}
```

MRMP 擴充建議欄位：`dialogue_type`, `proactiveness` (1–5)。

## 本機準備待辦（人工）

1. ~~克隆 RealPersonaChat → `data/raw/real-persona-chat/`~~（本回合已完成；見 `data/raw/README.md`）
2. ~~克隆 MRMP → `data/raw/mrmp/`~~（本回合已完成）
3. 寫抽取腳本產出 `data/processed/vivy_ja_style.jsonl`（合併 DATA-001/003＋種子；每類 ≥50 已達 JSONL 草稿）
4. 人工複核 DATA-004 heuristic 標註（抽 20 條）
5. 將 `state.md` 的「允許訓練」改為「是」且確認 GPU／訓練腳本後再跑
6. 訓練產物只留在本 Vivy 倉庫路徑，**不推** `Open-LLM-VTuber/Open-LLM-VTuber`

## 執行紀錄

| 時間 UTC | 動作 | 結果 |
| --- | --- | --- |
| 2026-08-16T14:05:14Z | 檢查 GPU／訓練腳本 | 無 GPU；倉庫無訓練腳本 → 跳過 |
| 2026-08-16T16:02:40Z | 再檢查 GPU／torch／腳本；登錄 MRMP；建 JSONL 骨架 | 無 nvidia-smi／無 torch → **待人工啟動訓練** |
| 2026-08-17T00:04:08Z | RPC 遠端抽樣擴充 JSONL；MRMP 距離對照；再檢查 GPU／torch | 仍無 GPU／torch／訓練腳本 → **待人工啟動訓練** |
| 2026-08-17T02:05:22Z | 本機 mirror RPC＋MRMP；每類 50 JSONL；積極性樣例；再檢查環境 | 仍無 GPU／torch／訓練腳本 → **待人工啟動訓練** |
