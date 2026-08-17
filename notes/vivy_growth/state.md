# Vivy 成長代理狀態

最後更新：`2026-08-17T08:04:51Z`（UTC）

## 開關

| 項目 | 值 | 備註 |
| --- | --- | --- |
| 允許訓練 | **否** | 本機無 GPU／無 torch／無訓練腳本；僅準備資料與 manifest |
| 允許套用正式 conf／角色設定 | **否** | 僅寫建議筆記，不覆蓋正式設定 |
| 單一回合來源批次上限 | 2～3 | 本回合完成批次 Q＋R（2 批）；S 僅輕試 |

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
18. `data/processed/vivy_ja_style.jsonl` — 合併草稿（RPC＋tone＋MRMP First time；**batch Q 規則重產**）
19. `https://realsound.jp/2025/08/post-2114283.html` — Real Sound 電音遊戯公開訪談（觀點摘要）
20. `https://www.sonymusic.co.jp/artist/yagikairi/` — Sony Music 官方藝術家入口
21. `https://www.sonymusic.co.jp/artist/yagikairi/media/` — Sony Music 官方 MEDIA 索引
22. `https://yagikairi.com/disco.html` — 官方 DISCO 入口（僅索引）
23. `https://github.com/megagonlabs/asdc` — ASDC 評估（CC BY 4.0；**deferred_skip_main**）

## 本回合完成項

- [x] 自 `origin/cursor/bc-bd9ef3f8-…` 還原並接續 `notes/vivy_growth/`
- [x] 批次 Q：post-O 抽 20 QA；修裸 `？`／短省略號規則；`--rebuild`＋重合併 JSONL
- [x] 批次 R：ASDC 授權／領域評估 → 不納入主風格清單
- [x] 輕試 Natalie 專訪 GET（仍 405）
- [x] 更新可訓練 manifest；訓練跳過（待人工）

## 下一待辦批次（下次排程起點）

1. **批次 S′**：可選收緊 `でしょうか`→filler；或撰 **SFT 訓練腳本草稿**（仍不自動跑，除非允許訓練=是）
2. **批次 T**：其他可讀公開訪談／媒體頁觀點補遺（避開 Natalie WAF）；維持禁歌詞／台詞全文
3. **批次 U**：人工複核降權清單後，評估是否翻轉「允許訓練」

## 上次錯誤

- Natalie `https://natalie.mu/music/pp/yagikairi02`：GET 仍 HTTP 405／WAF（HEAD 偶發 200 不可靠）
- `https://yagikairi.com/news.html`：先前判定不可信 → 維持不採納
- ASDC：授權 OK，但領域不合 → 已記為 deferred，非錯誤

## 環境備註

- 倉庫：`Koukw/VIVY_VOICE`，本回合分支 `cursor/vivy-78ab`
- GPU：`nvidia-smi` 不可用；`torch` 未安裝
- 訓練腳本：倉庫內尚無（僅有抽樣／合併／分類腳本）
- 禁止推送 upstream `Open-LLM-VTuber/Open-LLM-VTuber`
