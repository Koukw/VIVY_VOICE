# vivy_growth 筆記目錄

長期成長代理的本機進度區。兩小時排程從 `state.md` 接續。

## 檔案

| 檔案 | 說明 |
| --- | --- |
| `state.md` | 總狀態、允許訓練開關、已完成來源、下一待辦 |
| `YYYY-MM-DD.md` | 當日回合日誌 |
| `sources_catalog.md` | 來源去重總表 |
| `tone_examples_ja.md` | 日文口語短句範例 |
| `vivy_expression_suggestions.md` | 表現建議（不自動套用 conf） |
| `trainable_manifest.md` | 可訓練資料與參數建議 |
| `rpc_pattern_sample_draft.jsonl` | 發話模式分類樣本（seed＋RPC 短摘；目標每類 ≥50） |
| `mrmp_distance_contrast.md` | MRMP First time／Family 距離對照 |
| `mrmp_proactiveness_samples.md` | MRMP 積極性 1–5 樣例表 |
| `scripts/sample_rpc_patterns.py` | 本機 RPC 短句抽樣腳本 |
| `scripts/merge_vivy_ja_style.py` | 合併 RPC＋tone＋MRMP First time → processed JSONL |
| `scripts/ja_style_classify.py` | 共用日文口語 heuristic 分類器 |
| `scripts/train_sft_draft.py` | SFT 啟動器草稿（預設 dry-run；需允許訓練=是） |
| `interview_viewpoint_contrast.md` | 公開訪談觀點對照（禁歌詞） |
| `heuristic_label_qa_N.md` / `qa_Q.md` / `fix_O.md` / `fix_S.md` | heuristic 複核與修訂紀錄 |
| `asdc_eval_R.md` | ASDC 納入評估（deferred） |

相關：`../../data/raw/README.md`（語料 mirror）；`../../data/processed/README.md`（合併草稿）。

## 硬性邊界

- 只用公開可引用來源與合法開源語料
- 禁止受保護台詞／配音／付費內容用於聲音盜用
- 不推送 upstream Open-LLM-VTuber
