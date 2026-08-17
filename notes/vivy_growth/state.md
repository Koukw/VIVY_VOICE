# Vivy 成長代理狀態

最後更新：`2026-08-17T02:05:22Z`（UTC）

## 開關

| 項目 | 值 | 備註 |
| --- | --- | --- |
| 允許訓練 | **否** | 本機無 GPU／無 torch／無訓練腳本；僅準備資料與 manifest |
| 允許套用正式 conf／角色設定 | **否** | 僅寫建議筆記，不覆蓋正式設定 |
| 單一回合來源批次上限 | 2～3 | 本回合完成批次 I＋J＋K（3 批） |

## 已完成來源（去重鍵＝URL）

1. `https://www.sma.co.jp/s/sma/artist/590` — SMA 公開履歷
2. `https://ja.wikipedia.org/wiki/八木海莉` — Wikipedia 公開條目
3. `https://natalie.mu/music/artist/122602` — Natalie 藝術家頁
4. `https://www.billboard-japan.com/special/detail/3210` — Billboard JAPAN 公開對談摘要用途
5. `https://recochoku.jp/ch/recolog/yagikairi/` — レコログ公開訪談摘要用途
6. `https://vivy-portal.com/` / story / world / special — 官方公開世界觀／故事摘要
7. `https://github.com/nu-dialogue/real-persona-chat` — RealPersonaChat（CC BY-SA 4.0）
8. `https://github.com/nu-dialogue/multi-relational-multi-party-chat-corpus` — MRMP（CC BY-SA 4.0）
9. `https://vivy-portal.com/special/interview/` — 官方種﨑敦美訪談（性格／演技觀點）
10. `https://mantan-web.jp/article/20210611dog00m200110000c.html` — MANTANWEB 種﨑公開訪談摘要
11. `https://prtimes.jp/main/html/rd/p/000002855.000016356.html` — アニプレックス公開プレス（角色介紹摘要）
12. `https://yagikairi.com/bio.html` — 官方 BIO（生年月日／出身地）
13. `https://yagikairi.com/media.html` — 官方 MEDIA 索引（分類入口）
14. `data/raw/real-persona-chat/` — RealPersonaChat 本機 shallow mirror（同源 SRC-007；不進 git）
15. `data/raw/mrmp/` — MRMP 本機 shallow mirror（同源 SRC-008；不進 git）
16. `https://smam.jp/studiokairi/` — STUDIO KAIRI／SMA ARTIST 公開入口（會員區不抓）
17. `https://ja.wikipedia.org/api/rest_v1/page/summary/八木海莉` — Wikipedia REST 摘要（事實刷新）

## 本回合完成項

- [x] 自 `origin/cursor/vivy-b2a7` 還原並接續 `notes/vivy_growth/`
- [x] 批次 I：本機鏡像 RPC＋抽樣腳本 → 每類 50 條 `rpc_pattern_sample_draft.jsonl`
- [x] 批次 J：MRMP 本機鏡像＋`proactiveness` 樣例表
- [x] 批次 K：STUDIO KAIRI 公開入口＋Wiki REST 摘要；Natalie 專訪頁遇 WAF／CAPTCHA → 跳過全文
- [x] 更新可訓練 manifest；訓練跳過（待人工）

## 下一待辦批次（下次排程起點）

1. **批次 L**：撰寫／跑 `data/processed/vivy_ja_style.jsonl` 合併腳本草稿（RPC＋MRMP First time＋tone seeds；每類保留 ≥50）
2. **批次 M**：自 Billboard／レコログ既收來源做「觀點對照表」濃縮（禁歌詞）；若 Natalie WAF 解除再補 1 則專訪觀點
3. **批次 N**：人工複核 `rpc_pattern_sample_draft.jsonl` 的 heuristic `backchannel`／`repair` 標註誤差率（抽 20 條）

## 上次錯誤

- Natalie `https://natalie.mu/music/pp/yagikairi02`：HTTP 405／AWS WAF CAPTCHA，本回合無法抓取專訪正文（已改走 Wiki REST＋STUDIO KAIRI 公開入口）
- `https://yagikairi.com/news.html`：回傳頁含大量無關外連，疑似被污染／非可信新聞內容 → **不採納為來源**

## 環境備註

- 倉庫：`Koukw/VIVY_VOICE`，本回合分支見 git
- GPU：`nvidia-smi` 不可用；`torch` 未安裝
- 訓練腳本：倉庫內尚無（僅有 `notes/vivy_growth/scripts/sample_rpc_patterns.py` 抽樣腳本）
- 禁止推送 upstream `Open-LLM-VTuber/Open-LLM-VTuber`
