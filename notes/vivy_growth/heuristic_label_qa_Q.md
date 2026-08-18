# Heuristic 標註抽樣複核（批次 Q｜post-O）

更新：`2026-08-17T08:04:51Z`  
抽樣：自 `data/processed/vivy_ja_style.jsonl`（**batch Q 規則重產後**）以 seed=`20260817` 抽 **20** 條（每類 5）。  
方法：規則自洽＋人工語意掃描（非完整金標）。

## 規則變更（相對 batch O）

| 問題 | 舊行為 | 新行為（`ja_style_classify.py`） |
| --- | --- | --- |
| 句末 `？` / `?` | 一律可觸發 filler | **移除**；一般問句改走 plain／其他 |
| 裸省略號 `…` / `...` | 任意長度可觸發 filler | 僅 **長度 ≤28** 的短猶豫句 |
| 極短反應問 | （無） | `え？`／`そう？`／`なに？` 等仍標 filler |

## 摘要

| 指標 | 值 |
| --- | --- |
| 合併檔規則自洽（reclassify == label） | **197 / 200**（3 條為 tone 區塊覆寫，見下） |
| 本抽樣 20 規則自洽 | **20 / 20** |
| 語意上「可接受作風格種子」 | **18 / 20** |
| 建議人工再標／降權 | **2 / 20**（約 **10%**；較 N 的 ~20% 改善） |
| filler 句末問號殘留（全檔） | **8 / 50**（多半因 `でしょうか`／`かな`，非裸 `？`） |

## 抽樣表

| id | label | 規則 | 語意判定 | text（截斷） | source |
| --- | --- | --- | --- | --- | --- |
| rpc-9313-u17 | filler | OK | **降權／邊界** | 止める方法はないのでしょうか。…（`でしょうか` 軟問≠猶豫填充） | rpc |
| tone-003 | filler | OK | OK | なんて言えばいいかな……こう、かな。 | tone |
| mrmp-A06503-u38 | filler | OK | OK | 現代アートかな。 | mrmp |
| mrmp-A08405-u31 | filler | OK | OK | 花粉用ゴーグル買おうかな・・・ | mrmp |
| rpc-4583-u28 | filler | OK | 邊界 | …相談してみようかな。（意圖＋かな，可留作軟語氣） | rpc |
| mrmp-A08405-u4 | backchannel | OK | OK | そうですね、あっという間ですね | mrmp |
| tone-034 | backchannel | OK | OK | うん。……続けていいよ。 | tone |
| rpc-7073-u21 | backchannel | OK | 邊界 | そうなんですね、東北のゆべしは未体験です！ | rpc |
| mrmp-A07503-u100 | backchannel | OK | OK | 確かに恥ずかしい | mrmp |
| rpc-13663-u15 | backchannel | OK | OK | たしかにそうですよね | rpc |
| mrmp-A02304-u13 | repair | OK | OK | いや、キャンプですよそれ | mrmp |
| rpc-10197-u14 | repair | OK | OK | いや、買ったことないです。… | rpc |
| rpc-6944-u20 | repair | OK | OK | いや、打たれます。 | rpc |
| rpc-11702-u21 | repair | OK | OK | いや、膨らんでいるながーいバナナに… | rpc |
| rpc-8972-u13 | repair | OK | OK | いや、ほんとに、自分にそんな日がくるとは… | rpc |
| rpc-4476-u19 | plain | OK | OK | サンマのほかは何を食べたんですか？ | rpc |
| mrmp-A09702-u17 | plain | OK | OK | 参加したのですか？ | mrmp |
| rpc-1002-u6 | plain | OK | OK | 夏ほど暑くないし、冬ほど寒くない。 | rpc |
| rpc-5365-u9 | plain | OK | OK | いいですよね！足が短い種類でしたっけ？ | rpc |
| rpc-9812-u17 | plain | OK | OK | 小さい頃はビビってジョーズをまともに観れなかったですよ。 | rpc |

## 全檔規則不一致（預期）

tone 種子依章節覆寫標籤（合併腳本行為），與純 heuristic 不一致 **3** 條：

| id | 檔內 label | classify() | 說明 |
| --- | --- | --- | --- |
| tone-007 | backchannel | plain | 章節「あいづち」覆寫 |
| tone-011 | repair | plain | 章節「改口」覆寫 |
| tone-012 | repair | filler | 章節「改口」覆寫 |

## 誤差模式（下次可選）

1. **`でしょうか` 假陽性 filler**：禮貌／軟問被掃成猶豫（本抽樣 1 條）。  
2. **長 backchannel**：開頭あいづち後接實質內容仍 borderline。  
3. 裸問號假陽性 **已修**（本抽樣問句已正確落在 plain）。

## 結論

- 草稿品質再升一級；估需降權約 **10%**（主要剩 `でしょうか`／長接話）。  
- **仍不自動訓練**（閘門=否；無 GPU／torch／訓練腳本）。  
- 下一優先：可選微調 `でしょうか`；或進入 ASDC 評估後續／Natalie 再試／SFT 腳本草稿。
