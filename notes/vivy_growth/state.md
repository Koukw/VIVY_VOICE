# Vivy 成長代理狀態

最後更新：`2026-08-18T06:10:00Z`（UTC）

## 開關

| 項目 | 值 | 備註 |
| --- | --- | --- |
| 允許訓練 | **否** | 無 GPU／無 torch；批次 V 已接 peft／trl 本體但仍 gated；X 降權掃描後**維持否** |
| 允許套用正式 conf／角色設定 | **否** | 僅寫建議筆記，不覆蓋正式設定 |
| 單一回合來源批次上限 | 2～3 | 本回合完成批次 V＋X＋Y（3 批） |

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
18. `data/processed/vivy_ja_style.jsonl` — 合併草稿（RPC＋tone＋MRMP First time；**batch U／candidate_final**）
19. `https://realsound.jp/2025/08/post-2114283.html` — Real Sound 電音遊戯公開訪談（觀點摘要）
20. `https://www.sonymusic.co.jp/artist/yagikairi/` — Sony Music 官方藝術家入口
21. `https://www.sonymusic.co.jp/artist/yagikairi/media/` — Sony Music 官方 MEDIA 索引
22. `https://yagikairi.com/disco.html` — 官方 DISCO 入口（僅索引）
23. `https://github.com/megagonlabs/asdc` — ASDC 評估（CC BY 4.0；**deferred_skip_main**）
24. `https://realsound.jp/2025/07/post-2082136.html` — Real Sound 電音遊戯特集（觀點摘要；禁歌詞）
25. `https://www.musicman.co.jp/artist/646016` — Musicman 公開專案始動報導
26. `https://www.sonymusic.co.jp/Music/Info/yagikairi/interview/` — Sony Music 初オフィシャルインタビュー特設（觀點摘要；禁歌詞／長引文）
27. `https://www.sonymusic.co.jp/artist/yagikairi/info/537260` — Sony Music INFO 入口（指向特設頁）
28. `https://realsound.jp/2025/07/post-2087417.html` — Real Sound `ACTION！EP` 收錄公開（事實索引；禁歌詞）
29. `https://spice.eplus.jp/articles/308983` — SPICE キャリア特集（觀點摘要；禁歌詞）
30. `https://spice.eplus.jp/articles/333760` — SPICE 電音遊戯始動報導（事實／觀點；禁歌詞）
31. `https://ja.wikipedia.org/api/rest_v1/page/summary/Vivy_-Fluorite_Eye's_Song-` — Wikipedia REST 作品摘要

## 本回合完成項

- [x] 自 `origin/cursor/vivy-4474` 還原並接續 `notes/vivy_growth/`
- [x] 批次 V：`train_sft_draft.py` 接 peft／trl LoRA SFT 本體（仍 gated／dry-run 預設）
- [x] 批次 X：filler 降權掃描（5 弱候選；不自動改標；允許訓練維持否）
- [x] 批次 Y：SPICE 兩則＋Vivy Wiki REST 觀點／事實摘要
- [x] 更新可訓練 manifest；訓練跳過（待人工）

## 下一待辦批次（下次排程起點）

1. **批次 Z**：可選收緊 `まあ`／`多分` 長句陳述 → filler 假陽性；小幅 rebuild（人工確認 X 表後）
2. **批次 AA**：人工確認降權清單後，再評估是否翻轉「允許訓練」
3. **批次 AB**：其他可讀公開訪談／媒體頁（避開 Natalie WAF）；維持禁歌詞／台詞全文

## 上次錯誤

- Natalie `https://natalie.mu/music/pp/yagikairi02`：GET 仍 HTTP 405／WAF Human Verification（維持 queued）
- `https://yagikairi.com/news.html`：先前判定不可信 → 維持不採納
- Sony Music INFO `https://www.sonymusic.co.jp/artist/yagikairi/info/575427`：本回合 fetch timeout（與 SRC-046 重疊）→ 暫不新登錄
- ASDC：授權 OK，但領域不合 → 已記為 deferred，非錯誤

## 環境備註

- 倉庫：`Koukw/VIVY_VOICE`，本回合分支 `cursor/vivy-d38a`
- GPU：`nvidia-smi` 不可用；`torch` 未安裝
- 訓練腳本：`notes/vivy_growth/scripts/train_sft_draft.py`（peft／trl 本體已接；預設 dry-run；開訓仍需閘門＋deps＋GPU）
- 禁止推送 upstream `Open-LLM-VTuber/Open-LLM-VTuber`
