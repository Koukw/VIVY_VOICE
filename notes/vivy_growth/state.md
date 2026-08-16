# Vivy 成長代理狀態

最後更新：`2026-08-16T16:02:40Z`（UTC）

## 開關

| 項目 | 值 | 備註 |
| --- | --- | --- |
| 允許訓練 | **否** | 本機無 GPU／無 torch／無訓練腳本；僅準備資料與 manifest |
| 允許套用正式 conf／角色設定 | **否** | 僅寫建議筆記，不覆蓋正式設定 |
| 單一回合來源批次上限 | 2～3 | 本回合完成批次 D＋E（2 批）；F 僅建抽樣骨架 |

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

## 本回合完成項

- [x] 接續既有 `notes/vivy_growth/`（自 `origin/cursor/vivy-cf78`）
- [x] 批次 D：MRMP 語料登錄（初對面／家族雜談節奏）
- [x] 批次 E：種﨑敦美／官方角色公開介紹與訪談觀點（禁台詞全文）
- [x] 增補日文語氣短句（初對面距離感／關係升溫）
- [x] 更新表現建議（淡々＋頑固／人間味／反應加減）
- [x] 建立批次 F 抽樣骨架 `rpc_pattern_sample_draft.jsonl`（原創種子；遠端語料尚未鏡像）
- [x] 更新可訓練 manifest；訓練跳過（待人工）

## 下一待辦批次（下次排程起點）

1. **批次 F**：從 RealPersonaChat 遠端／本機鏡像抽樣短發話，完成 `filler`/`backchannel`/`repair`/`plain` 分類 JSONL（擴充 `rpc_pattern_sample_draft.jsonl`）
2. **批次 G**：MRMP `A_first_time` 與 `B_family` 各抽少量公開範例結構，標註「距離感／積極性」對照表（遵守 CC BY-SA；不做人聲克隆）
3. **批次 H**：八木海莉官方站 BIO／MEDIA 公開頁再掃一輪（僅履歷與訪談索引；跳過歌詞／音訊）

## 上次錯誤

- 無

## 環境備註

- 倉庫：`Koukw/VIVY_VOICE`，本回合分支 `cursor/vivy-e440`（筆記延續自 `cursor/vivy-cf78`）
- GPU：`nvidia-smi` 不可用；`torch` 未安裝
- 訓練腳本：倉庫內尚無
- 禁止推送 upstream `Open-LLM-VTuber/Open-LLM-VTuber`
