# ASDC 語料納入評估（批次 R）

更新：`2026-08-17T08:04:51Z`  
來源：https://github.com/megagonlabs/asdc  
授權：Corpus／annotations／docs → **CC BY 4.0**；程式 → Apache-2.0（本評估只看語料授權）。

## 公開事實摘要（可引用）

| 項目 | 內容 |
| --- | --- |
| 正式名 | Accommodation Search Dialog Corpus（宿泊施設探索対話コーパス） |
| 規模 | 主體 **210** 段 customer×operator 對話（Slack 模擬宿諮詢）；另有 supplemental SCUD／vanilla |
| 場景 | 顧客陳述狀況與需求 → オペレーター追問條件 → 收斂到可搜尋的住宿條件 |
| 標註 | SCUD、Dialog act、Request spans（任務導向） |
| 參考 | Hayashibe, LREC 2022（SCUD）；Megagon Labs 公開釋出 |

## 領域適配（相對 Vivy 雜談節奏）

| 維度 | ASDC | Vivy 目標（日文雜談） | 判定 |
| --- | --- | --- | --- |
| 對話目的 | 宿條件澄清／搜尋 | 陪伴、接話、猶豫、改口 | **不合** |
| 語氣 | オペレーター敬語・定型問診多 | 淡々＋人間味的短句口語 | **不合** |
| 關係距離 | 客服—顧客 | 初對面～熟悉的角色對話 | **弱相關** |
| 授權再利用 | CC BY 4.0（可商業／衍生，需署名） | 需可重用 | **合格** |
| 風險 | 易把「客服腔」灌進風格模型 | 要避免 | **高** |

抽樣觀察（`data/main/dialog/json/001.json` 結構確認；**不把對話全文寫入訓練庫**）：開頭即「ご宿泊のご相談を承ります」「お宿のタイプはホテルと旅館…」等任務問診句——與 RPC／MRMP 雜談節奏明顯不同。

## 決定

| 項目 | 值 |
| --- | --- |
| 狀態 | **`deferred_skip_main`**（本階段 **不納入** `vivy_ja_style.jsonl`／主風格 SFT） |
| 理由 | 授權可用，但領域為任務導向宿諮詢，會污染雜談口語節奏 |
| 可選未來用途 | 若另開「丁寧さ／條件澄清」子任務，可再抽極少量 operator 軟問句做對照；需人工閘門 |
| 本回合動作 | 僅評估筆記；**不 clone**、不進 processed JSONL |

## 與拒絕清單的差異

- 不同於 J-CHAT（NC）／japanese-daily-dialogue（NC-ND）：ASDC **授權合格**。  
- 拒絕原因是 **領域適配**，不是授權。
