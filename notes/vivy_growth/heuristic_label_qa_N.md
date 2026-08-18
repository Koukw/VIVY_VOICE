# Heuristic 標註抽樣複核（批次 N）

更新：`2026-08-17T04:05:00Z`  
抽樣：自 `data/processed/vivy_ja_style.jsonl` 以 seed=17 抽 **20** 條。  
方法：規則自洽檢查＋人工語意掃描（非完整金標）。

## 摘要

| 指標 | 值 |
| --- | --- |
| 規則自洽（reclassify == label） | **20 / 20** |
| 語意上「可接受作風格種子」 | **16 / 20** |
| 建議人工再標／降權 | **4 / 20**（約 **20%**） |

## 抽樣表

| id | label | 規則 | 語意判定 | text（截斷） | source |
| --- | --- | --- | --- | --- | --- |
| mrmp-A01202-u38 | filler | OK | OK | @まりも 私は朝からはやらないです、、 | mrmp |
| seed-009 | filler | OK | OK | スポーツとか……特にない、かな。 | tone |
| rpc-12822-u6 | plain | OK | OK | 競合ぜんぶだしてますよね | rpc |
| rpc-3598-u26 | backchannel | OK | OK | なるほど、こんど見てみます。 | rpc |
| seed-008 | plain | OK | OK | はじめまして。呼び方は、ヴィヴィで大丈夫。 | tone |
| rpc-2915-u12 | backchannel | OK | borderline | なるほどー。私はインドカレー屋多くて…（接話後變長） | rpc |
| mrmp-A09702-u58 | plain | OK | OK | @おにぎり ディズニーならいいですね | mrmp |
| rpc-6617-u21 | plain | OK | OK | それはロングですね。寝すぎると… | rpc |
| mrmp-A08503-u14 | repair | OK | **降權** | …まろやかというか…（「というか」≠真改口） | mrmp |
| tone-023 | filler | OK | OK | もう一回だけ、確認していいかな。 | tone |
| mrmp-A09702-u5 | plain | OK | OK | よろしくおねがいしますー | mrmp |
| tone-017 | filler | OK | **降權** | ……ふふ。今の、ちょっと嬉しかった。（情緒自白被「ちょっと」掃成 filler） | tone |
| mrmp-A06503-u88 | backchannel | OK | OK | 確かに・・・ | mrmp |
| rpc-6473-u4 | backchannel | OK | OK | そうなんですね | rpc |
| mrmp-A07605-u13 | repair | OK | **降權** | 休みじゃなくてものんびり…（否定比較≠撤回改口） | mrmp |
| rpc-5344-u11 | plain | OK | borderline | …あはは（含笑／感嘆，仍可當雜談 plain） | rpc |
| rpc-2462-u20 | repair | OK | OK | いや、同じだったと思います！ | rpc |
| rpc-2160-u22 | filler | OK | borderline | ちょっと前まで…（「ちょっと」時間副詞誤觸） | rpc |
| mrmp-A02501-u23 | repair | OK | **降權** | 風も生ぬるいというか（同「というか」假陽性） | mrmp |
| rpc-3298-u3 | backchannel | OK | OK | はい、凄くよく聞きます！ | rpc |

## 誤差模式（下次規則可修）

1. **`というか` / `じゃなくて` 假陽性 repair**：描述性比較被標成改口。  
2. **`ちょっと` 假陽性 filler**：時間／程度副詞觸發猶豫類。  
3. **長 backchannel**：`なるほど` 開頭後接實質內容 → 可拆成 backchannel＋plain，或標 `backchannel+content`。  
4. 規則自洽≠金標：抽樣誤差率估約 **15–25%**；訓練前建議人工修 4 類關鍵詞規則或加 negative lexicon。

## 結論

- `vivy_ja_style.jsonl` **可作草稿**，但 **repair／filler** 需再清一次再進 SFT。  
- 不因此回合自動訓練（閘門仍為否）。
