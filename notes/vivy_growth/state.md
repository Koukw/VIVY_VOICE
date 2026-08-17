# Vivy 成長代理狀態

最後更新：`2026-08-17T04:05:48Z`（UTC）

## 開關

| 項目 | 值 | 備註 |
| --- | --- | --- |
| 允許訓練 | **否** | 本機無 GPU／無 torch／無訓練腳本；僅準備資料與 manifest |
| 允許套用正式 conf／角色設定 | **否** | 僅寫建議筆記，不覆蓋正式設定 |
| 單一回合來源批次上限 | 2～3 | 本回合完成批次 L＋M＋N（3 批） |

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
18. `data/processed/vivy_ja_style.jsonl` — 合併草稿（RPC＋tone＋MRMP First time）
19. `https://realsound.jp/2025/08/post-2114283.html` — Real Sound 電音遊戯公開訪談（觀點摘要）

## 本回合完成項

- [x] 自 `origin/cursor/bc-6a1c9428-…` 還原並接續 `notes/vivy_growth/`
- [x] 批次 L：`merge_vivy_ja_style.py` → `data/processed/vivy_ja_style.jsonl`（每類 50；RPC 116＋MRMP-A 60＋tone 24）
- [x] 批次 M：Billboard／レコログ觀點對照＋Real Sound 新來源；Natalie 專訪仍 WAF／405
- [x] 批次 N：heuristic 標註抽 20 複核（語意可接受約 16/20；repair/filler 假陽性記筆記）
- [x] 更新可訓練 manifest；訓練跳過（待人工）

## 下一待辦批次（下次排程起點）

1. **批次 O**：依 QA 筆記修 `sample_rpc_patterns.py`／`merge_vivy_ja_style.py` 的 `というか`／`ちょっと` 規則，重產出 JSONL（降權假陽性 repair／filler）
2. **批次 P**：若 Natalie WAF 解除，補 `yagikairi02` 觀點一則；否則改抓其他公開履歷／媒體索引（禁歌詞）
3. **批次 Q**：人工定稿 `vivy_ja_style.jsonl` 後，評估小規模 SFT 腳本草稿（仍不自動訓練，除非允許訓練=是）

## 上次錯誤

- Natalie `https://natalie.mu/music/pp/yagikairi02`：仍 HTTP 405／WAF，無法讀專訪正文（已用 Billboard／レコログ／Real Sound 觀點對照替代）
- `https://yagikairi.com/news.html`：先前判定不可信 → 維持不採納

## 環境備註

- 倉庫：`Koukw/VIVY_VOICE`，本回合分支見 git
- GPU：`nvidia-smi` 不可用；`torch` 未安裝
- 訓練腳本：倉庫內尚無（僅有抽樣／合併腳本）
- 禁止推送 upstream `Open-LLM-VTuber/Open-LLM-VTuber`
