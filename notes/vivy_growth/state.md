# Vivy 成長代理狀態

最後更新：`2026-08-16T14:05:14Z`（UTC）

## 開關

| 項目 | 值 | 備註 |
| --- | --- | --- |
| 允許訓練 | **否** | 本機無 GPU／無訓練腳本；僅準備資料與 manifest |
| 允許套用正式 conf／角色設定 | **否** | 僅寫建議筆記，不覆蓋正式設定 |
| 單一回合來源批次上限 | 2～3 | 本回合已用滿 3 批 |

## 已完成來源（去重鍵＝URL）

1. `https://www.sma.co.jp/s/sma/artist/590` — SMA 公開履歷
2. `https://ja.wikipedia.org/wiki/八木海莉` — Wikipedia 公開條目
3. `https://natalie.mu/music/artist/122602` — Natalie 公開藝術家頁
4. `https://www.billboard-japan.com/special/detail/3210` — Billboard JAPAN 公開對談摘要用途
5. `https://recochoku.jp/ch/recolog/yagikairi/` — レコログ公開訪談摘要用途
6. `https://vivy-portal.com/` / story / world / special — 官方公開世界觀／故事摘要
7. `https://github.com/nu-dialogue/real-persona-chat` — RealPersonaChat（CC BY-SA 4.0）

## 本回合完成項

- [x] 建立 `notes/vivy_growth/` 筆記骨架
- [x] 批次 A：八木海莉公開履歷／簡介（3 URL）
- [x] 批次 B：公開訪談摘要（歌唱表現觀點；不含歌詞全文）
- [x] 批次 C：開源日文雜談語料 RealPersonaChat 登錄
- [x] 寫日文語氣短句範例（原創、非劇中台詞）
- [x] 寫 Vivy 表現建議（不套用 conf）
- [x] 更新可訓練 manifest；訓練跳過（待人工）

## 下一待辦批次（下次排程起點）

1. **批次 D**：`nu-dialogue/multi-relational-multi-party-chat-corpus`（CC BY-SA 4.0）— 初對面／家族雜談節奏
2. **批次 E**：公開角色設定對照 — 種﨑敦美相關公開訪談／官方角色介紹頁（僅性格與語音節奏描述；禁止台詞全文）
3. **批次 F**：從 RealPersonaChat 抽樣短發話模式分類（猶豫／接話／改口／あいづち），產出可訓練 JSONL 草稿（仍不啟動訓練，除非本檔改為允許訓練=是）

## 上次錯誤

- 無

## 環境備註

- 倉庫：`Koukw/VIVY_VOICE`，分支 `cursor/vivy-cf78`
- GPU：未偵測到
- 訓練腳本：倉庫內尚無
- 禁止推送 upstream `Open-LLM-VTuber/Open-LLM-VTuber`
