# 可訓練清單／Manifest

更新：`2026-08-16T14:05:14Z`  
訓練閘門：`允許訓練=否`（見 `state.md`）→ **本回合不啟動訓練；待人工啟動。**

## 資料項目

| ID | 路徑／來源 | 授權 | 標註建議 | 用途 | 狀態 |
| --- | --- | --- | --- | --- | --- |
| DATA-001 | https://github.com/nu-dialogue/real-persona-chat （遠端；尚未本機鏡像） | CC BY-SA 4.0 | 標 `filler`/`backchannel`/`repair`/`plain`；遮罩欄位保持 | 日文雜談節奏 SFT／風格參考 | ready_remote |
| DATA-002 | `notes/vivy_growth/tone_examples_ja.md` | 本倉庫原創 | 已人工分類 | 少樣本風格種子 | ready_local |
| DATA-003 | queued: MRMP corpus | CC BY-SA 4.0 | 關係類型標籤 | 初對面節奏 | pending_next_batch |

## 建議訓練參數（僅筆記，未執行）

```text
task: Japanese casual dialogue style / response rhythm (text)
base_model: <人工指定>
data: RealPersonaChat 抽樣 + tone_examples_ja 種子
max_samples_first_run: 2k–5k utterances（先小）
epochs: 1–2
lr: 1e-5 ~ 2e-5
lora_rank: 8–16
context: 對話多輪 4–8 turns
eval: 人工抽 30 輪（猶豫／改口／あいづち覆蓋）
禁止: 音訊克隆、歌詞、劇中台詞全文、NC/ND 語料
```

## 本機準備待辦（人工）

1. 克隆 RealPersonaChat 至例如 `data/raw/real-persona-chat/`（遵守 CC BY-SA）
2. 寫抽取腳本產出 `data/processed/vivy_ja_style.jsonl`
3. 將 `state.md` 的「允許訓練」改為「是」且確認 GPU／訓練腳本後再跑
4. 訓練產物只留在本 Vivy 倉庫路徑，**不推** `Open-LLM-VTuber/Open-LLM-VTuber`

## 執行紀錄

| 時間 UTC | 動作 | 結果 |
| --- | --- | --- |
| 2026-08-16T14:05:14Z | 檢查 GPU／訓練腳本 | 無 GPU；倉庫無訓練腳本 → 跳過 |
