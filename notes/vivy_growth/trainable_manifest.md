# 可訓練清單／Manifest

更新：`2026-08-17T06:06:15Z`  
訓練閘門：`允許訓練=否`（見 `state.md`）→ **本回合不啟動訓練；待人工啟動。**

## 資料項目

| ID | 路徑／來源 | 授權 | 標註建議 | 用途 | 狀態 |
| --- | --- | --- | --- | --- | --- |
| DATA-001 | `data/raw/real-persona-chat/`（本機 mirror；gitignore） | CC BY-SA 4.0 | 標 `filler`/`backchannel`/`repair`/`plain`；遮罩欄位保持 | 日文雜談節奏 SFT／風格參考 | mirrored_local |
| DATA-002 | `notes/vivy_growth/tone_examples_ja.md` | 本倉庫原創 | 已人工分類 | 少樣本風格種子 | ready_local |
| DATA-003 | `data/raw/mrmp/`（本機 mirror；gitignore） | CC BY-SA 4.0 | `dialogue_type`＋`proactiveness` 1–5 | 初對面節奏／主動度對照 | mirrored_local |
| DATA-004 | `notes/vivy_growth/rpc_pattern_sample_draft.jsonl` | 原創 seed＋RPC CC BY-SA 短摘 | 每類約 50（batch O 規則） | 批次 O 重抽 | ready_local |
| DATA-005 | `notes/vivy_growth/mrmp_distance_contrast.md` | 對照筆記 | A/B 權重建議 | 關係閘門設計參考 | ready_local |
| DATA-006 | `notes/vivy_growth/mrmp_proactiveness_samples.md` | MRMP 自帶 evaluations | proactiveness 樣例 | 主動搭話密度參考 | ready_local |
| DATA-007 | `notes/vivy_growth/scripts/sample_rpc_patterns.py` | 本倉庫原創 | `--rebuild` 支援 | 本機抽樣可重跑 | ready_local |
| DATA-008 | `data/processed/vivy_ja_style.jsonl` | 混成（見列 license） | 每類 50；含 `relation_bias` | **合併草稿（batch O 重產）** | ready_local_draft |
| DATA-009 | `notes/vivy_growth/heuristic_label_qa_N.md` | 本倉庫 | 抽 20；估 15–25% 需降權 | 規則修正依據 | ready_local |
| DATA-010 | `notes/vivy_growth/scripts/merge_vivy_ja_style.py` | 本倉庫原創 | — | 合併腳本可重跑 | ready_local |
| DATA-011 | `notes/vivy_growth/interview_viewpoint_contrast.md` | 觀點摘要筆記 | 非訓練語料 | 表現建議對照 | ready_local |
| DATA-012 | `notes/vivy_growth/scripts/ja_style_classify.py` | 本倉庫原創 | 共用 heuristic | 抽樣／合併一致分類 | ready_local |
| DATA-013 | `notes/vivy_growth/heuristic_label_fix_O.md` | 本倉庫 | 回歸抽查 | 假陽性降權紀錄 | ready_local |
| DATA-014 | ASDC（queued） | CC BY 4.0 | 待領域評估 | 可能擴充；非本回合納入 | queued |

## 建議訓練參數（僅筆記，未執行）

```text
task: Japanese casual dialogue style / response rhythm (text)
base_model: <人工指定>
data:
  - data/processed/vivy_ja_style.jsonl（batch O 規則；仍建議再抽 20 人工）
  - 可擴：RPC 本機 2k–5k；MRMP A_first_time 0.5k–1k
max_samples_first_run: 2k–5k utterances（先小）
epochs: 1–2
lr: 1e-5 ~ 2e-5
lora_rank: 8–16
filter:
  - classifier: ja_style_classify.py（無裸 というか／ちょっと）
  - optional: drop filler triggered only by ellipsis/question-mark if too noisy
relation_default: first_time / vivy_default
```

## 本機準備待辦（人工）

1. ~~克隆 RealPersonaChat → `data/raw/real-persona-chat/`~~
2. ~~克隆 MRMP → `data/raw/mrmp/`~~
3. ~~寫合併腳本產出 `data/processed/vivy_ja_style.jsonl`（每類 ≥50）~~
4. ~~人工複核抽 20 條~~ → ~~修規則重產（batch O）~~ → **再抽 20（batch Q）**
5. 將 `state.md` 的「允許訓練」改為「是」且確認 GPU／訓練腳本後再跑
6. 訓練產物只留在本 Vivy 倉庫路徑，**不推** `Open-LLM-VTuber/Open-LLM-VTuber`

## 執行紀錄

| 時間 UTC | 動作 | 結果 |
| --- | --- | --- |
| 2026-08-16T14:05:14Z | 檢查 GPU／訓練腳本 | 無 GPU；倉庫無訓練腳本 → 跳過 |
| 2026-08-16T16:02:40Z | 再檢查 GPU／torch／腳本；登錄 MRMP；建 JSONL 骨架 | 無 nvidia-smi／無 torch → **待人工啟動訓練** |
| 2026-08-17T00:04:08Z | RPC 遠端抽樣擴充 JSONL；MRMP 距離對照；再檢查 GPU／torch | 仍無 GPU／torch／訓練腳本 → **待人工啟動訓練** |
| 2026-08-17T02:05:22Z | 本機 mirror RPC＋MRMP；每類 50 JSONL；積極性樣例；再檢查環境 | 仍無 GPU／torch／訓練腳本 → **待人工啟動訓練** |
| 2026-08-17T04:05:48Z | 合併 vivy_ja_style.jsonl；觀點對照；QA 抽 20；再檢查環境 | 仍無 GPU／torch／訓練腳本 → **待人工啟動訓練** |
| 2026-08-17T06:06:15Z | 修分類器重產 JSONL；Sony Music 索引；再檢查環境 | 仍無 GPU／torch／訓練腳本 → **待人工啟動訓練** |
