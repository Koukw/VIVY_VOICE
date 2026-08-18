# Processed style datasets

本目錄放「可訓練草稿」JSONL（短發話＋標註），**不含音訊／歌詞／劇中台詞全文**。

| 檔案 | 內容 | 授權混成 | 產生腳本 |
| --- | --- | --- | --- |
| `vivy_ja_style.jsonl` | 每類 `filler`/`backchannel`/`repair`/`plain` ≥50；RPC＋tone seeds＋MRMP First time | CC BY-SA 4.0（RPC/MRMP）＋原創 seed | `notes/vivy_growth/scripts/merge_vivy_ja_style.py` |

## 重跑

```bash
# 需先有 data/raw 鏡像（見 data/raw/README.md）
python3 notes/vivy_growth/scripts/sample_rpc_patterns.py --rebuild
python3 notes/vivy_growth/scripts/merge_vivy_ja_style.py
```

分類規則見 `notes/vivy_growth/scripts/ja_style_classify.py`（batch U：`かな` 句尾軟化邊界）。  
訓練閘門見 `notes/vivy_growth/state.md`（預設不自動訓練）。  
SFT 啟動器：`python3 notes/vivy_growth/scripts/train_sft_draft.py`（預設 dry-run；peft／trl 本體已接但需閘門＋deps＋GPU）。
