# Vivy 成長代理狀態

最後更新：`2026-08-17T00:04:08Z`（UTC）

## 開關

| 項目 | 值 | 備註 |
| --- | --- | --- |
| 允許訓練 | **否** | 本機無 GPU／無 torch／無訓練腳本；僅準備資料與 manifest |
| 允許套用正式 conf／角色設定 | **否** | 僅寫建議筆記，不覆蓋正式設定 |
| 單一回合來源批次上限 | 2～3 | 本回合完成批次 F＋G＋H（3 批） |

## 已完成來源（去重鍵＝URL）

1. `https://www.sma.co.jp/s/sma/artist/590` — SMA 公開履歷
2. `https://ja.wikipedia.org/wiki/八木海莉` — Wikipedia 公開條目
3. `https://natalie.mu/music/artist/122602` — Natalie 公開藝術家頁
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

## 本回合完成項

- [x] 自 `origin/cursor/vivy-e440` 還原並接續 `notes/vivy_growth/`
- [x] 批次 F：RPC 遠端短發話抽樣 → 擴充 `rpc_pattern_sample_draft.jsonl`
- [x] 批次 G：MRMP A/B 距離感對照 → `mrmp_distance_contrast.md`
- [x] 批次 H：官方 BIO／MEDIA 輕量掃過（履歷去重；跳過歌詞／音訊）
- [x] 增補日文語氣短句與表現建議（初對面權重／あいづち稀疏性）
- [x] 更新可訓練 manifest；訓練跳過（待人工）

## 下一待辦批次（下次排程起點）

1. **批次 I**：克隆／鏡像 RealPersonaChat 至 `data/raw/`（人工或下回合腳本），擴大 `filler`/`backchannel`/`repair`/`plain` 抽樣（每類目標 ≥50）
2. **批次 J**：MRMP 再抽少量對話，補「積極性」1–5 人工標註樣例表
3. **批次 K**：從 MEDIA／Natalie／SMA 公開訪談索引挑 1 則觀點摘要（禁歌詞／音訊）

## 上次錯誤

- 無

## 環境備註

- 倉庫：`Koukw/VIVY_VOICE`，本回合分支 `cursor/vivy-b2a7`
- GPU：`nvidia-smi` 不可用；`torch` 未安裝
- 訓練腳本：倉庫內尚無
- 禁止推送 upstream `Open-LLM-VTuber/Open-LLM-VTuber`
