# 來源總表（去重目錄）

狀態：`included`＝已收錄摘要；`queued`＝下一輪；`rejected`＝不可用。

| ID | 狀態 | 類型 | 標題 | URL | 授權判斷 | 抓取時間 UTC |
| --- | --- | --- | --- | --- | --- | --- |
| SRC-001 | included | 履歷 | SMA 八木海莉 | https://www.sma.co.jp/s/sma/artist/590 | 公開履歷摘要 | 2026-08-16T14:05:14Z |
| SRC-002 | included | 履歷 | Wikipedia 八木海莉 | https://ja.wikipedia.org/wiki/八木海莉 | 公開百科事實 | 2026-08-16T14:05:14Z |
| SRC-003 | included | 履歷 | Natalie 藝術家頁 | https://natalie.mu/music/artist/122602 | 公開媒體頁摘要 | 2026-08-16T14:05:14Z |
| SRC-004 | included | 訪談 | Billboard 神前×八木 | https://www.billboard-japan.com/special/detail/3210 | 公開訪談觀點摘要 | 2026-08-16T14:05:14Z |
| SRC-005 | included | 訪談 | レコログ 八木訪談 | https://recochoku.jp/ch/recolog/yagikairi/ | 公開訪談觀點摘要 | 2026-08-16T14:05:14Z |
| SRC-006 | included | 官方 | Vivy Portal | https://vivy-portal.com/ | 官方公開站 | 2026-08-16T14:05:14Z |
| SRC-007 | included | 語料 | RealPersonaChat | https://github.com/nu-dialogue/real-persona-chat | CC BY-SA 4.0 | 2026-08-16T14:05:14Z |
| SRC-008 | included | 語料 | MRMP Chat Corpus | https://github.com/nu-dialogue/multi-relational-multi-party-chat-corpus | CC BY-SA 4.0 | 2026-08-16T16:02:40Z |
| SRC-009 | rejected | 語料 | Japanese Daily Dialogue | https://github.com/jqk09a/japanese-daily-dialogue | CC BY-NC-ND（禁服務用） | 2026-08-16T14:05:14Z |
| SRC-010 | rejected | 語料 | BTSJ1000 | https://mmsrv.ninjal.ac.jp/btsj/ | 教育研究限定 | 2026-08-16T14:05:14Z |
| SRC-011 | included | 訪談 | 公式 種﨑敦美インタビュー | https://vivy-portal.com/special/interview/ | 官方公開訪談；觀點摘要可記，禁整篇台詞庫化 | 2026-08-16T16:02:40Z |
| SRC-012 | included | 訪談 | MANTANWEB 種﨑 Vivy | https://mantan-web.jp/article/20210611dog00m200110000c.html | 公開媒體訪談；觀點摘要 | 2026-08-16T16:02:40Z |
| SRC-013 | included | 官方 | アニプレックス PR（角色介紹） | https://prtimes.jp/main/html/rd/p/000002855.000016356.html | 公開プレス；角色設定短述可摘要 | 2026-08-16T16:02:40Z |
| SRC-014 | included | 履歷 | 八木海莉 Official BIO | https://yagikairi.com/bio.html | 官方公開履歷；事實摘要 | 2026-08-17T00:04:08Z |
| SRC-015 | included | 語料鏡像 | RealPersonaChat 本機 mirror | `data/raw/real-persona-chat/`（同源 SRC-007） | CC BY-SA 4.0；不進 git | 2026-08-17T02:05:22Z |
| SRC-016 | included | 索引 | 八木海莉 Official MEDIA | https://yagikairi.com/media.html | 官方公開索引；未抓訪談全文 | 2026-08-17T00:04:08Z |
| SRC-017 | rejected | 語料 | J-CHAT | https://huggingface.co/datasets/sarulab-speech/J-CHAT | CC BY-NC（資訊分析／非商業）→ 不進可訓練清單 | 2026-08-17T00:04:08Z |
| SRC-018 | included | 標註 | MRMP 積極性樣例表 | `notes/vivy_growth/mrmp_proactiveness_samples.md`（續 SRC-008） | CC BY-SA 4.0 | 2026-08-17T02:05:22Z |
| SRC-019 | included | 語料鏡像 | MRMP 本機 mirror | `data/raw/mrmp/`（同源 SRC-008） | CC BY-SA 4.0；不進 git | 2026-08-17T02:05:22Z |
| SRC-020 | included | 官方入口 | STUDIO KAIRI / SMA ARTIST | https://smam.jp/studiokairi/ | 公開入口摘要；會員／付費內文不抓 | 2026-08-17T02:05:22Z |
| SRC-021 | included | 履歷 API | Wikipedia REST summary 八木海莉 | https://ja.wikipedia.org/api/rest_v1/page/summary/八木海莉 | 公開百科 API 事實刷新 | 2026-08-17T02:05:22Z |
| SRC-022 | rejected | 官方 NEWS | yagikairi.com/news.html | https://yagikairi.com/news.html | 頁面含大量無關外連，可信度不足 | 2026-08-17T02:05:22Z |
| SRC-023 | queued | 訪談 | Natalie 八木專訪 know me... | https://natalie.mu/music/pp/yagikairi02 | 公開媒體；仍 WAF／405 未讀正文 | 2026-08-17T04:05:48Z |
| SRC-024 | included | 處理 | vivy_ja_style.jsonl 合併草稿 | `data/processed/vivy_ja_style.jsonl` | CC BY-SA＋原創 seed；每類 50 | 2026-08-17T04:05:48Z |
| SRC-025 | included | 訪談對照 | Billboard／レコログ觀點對照表 | `notes/vivy_growth/interview_viewpoint_contrast.md`（SRC-004/005） | 公開訪談觀點摘要；禁歌詞 | 2026-08-17T04:05:48Z |
| SRC-026 | included | 訪談 | Real Sound 電音遊戯初インタビュー | https://realsound.jp/2025/08/post-2114283.html | 公開媒體觀點摘要；禁歌詞／音訊 | 2026-08-17T04:05:48Z |
| SRC-027 | included | QA | heuristic 標註抽樣複核 N | `notes/vivy_growth/heuristic_label_qa_N.md` | 本倉庫複核筆記 | 2026-08-17T04:05:48Z |
| SRC-028 | included | 規則修訂 | ja_style_classify + JSONL 重產 | `notes/vivy_growth/scripts/ja_style_classify.py`；`data/processed/vivy_ja_style.jsonl` | 本倉庫；RPC/MRMP CC BY-SA | 2026-08-17T06:06:15Z |
| SRC-029 | included | QA | heuristic 規則修正紀錄 O | `notes/vivy_growth/heuristic_label_fix_O.md` | 本倉庫 | 2026-08-17T06:06:15Z |
| SRC-030 | included | 官方索引 | Sony Music 八木海莉 | https://www.sonymusic.co.jp/artist/yagikairi/ | 官方公開入口；禁歌詞 | 2026-08-17T06:06:15Z |
| SRC-031 | included | 官方索引 | Sony Music MEDIA 列表 | https://www.sonymusic.co.jp/artist/yagikairi/media/ | 官方公開媒體索引 | 2026-08-17T06:06:15Z |
| SRC-032 | included | 官方索引 | 八木海莉 Official DISCO | https://yagikairi.com/disco.html | 官方入口；不抄曲目歌詞 | 2026-08-17T06:06:15Z |
| SRC-033 | deferred_skip_main | 語料 | ASDC（宿泊探索對話） | https://github.com/megagonlabs/asdc | CC BY 4.0；授權合格但領域不合雜談 → 本階段不納入主 SFT（見 asdc_eval_R.md） | 2026-08-17T08:04:51Z |
| SRC-034 | included | QA | heuristic 標註抽樣複核 Q | `notes/vivy_growth/heuristic_label_qa_Q.md` | 本倉庫；post-O 規則微調後 | 2026-08-17T08:04:51Z |
| SRC-035 | included | 處理 | vivy_ja_style.jsonl batch Q 重產 | `data/processed/vivy_ja_style.jsonl` | CC BY-SA＋原創；裸？假陽性已降 | 2026-08-17T08:04:51Z |
| SRC-036 | included | 評估 | ASDC 納入評估筆記 | `notes/vivy_growth/asdc_eval_R.md` | 本倉庫評估；不進訓練集 | 2026-08-17T08:04:51Z |
| SRC-037 | included | 規則修訂 | ja_style_classify S′（でしょうか） | `notes/vivy_growth/scripts/ja_style_classify.py`；`heuristic_label_fix_S.md` | 本倉庫；RPC/MRMP CC BY-SA 重產 | 2026-08-17T10:03:22Z |
| SRC-038 | included | 處理 | vivy_ja_style.jsonl batch S′ 重產 | `data/processed/vivy_ja_style.jsonl` | CC BY-SA＋原創；裸でしょうか假陽性已降 | 2026-08-17T10:03:22Z |
| SRC-039 | included | 腳本草稿 | SFT dry-run 啟動器 | `notes/vivy_growth/scripts/train_sft_draft.py` | 本倉庫；不自動訓練 | 2026-08-17T10:03:22Z |
| SRC-040 | included | 特集 | Real Sound 電音遊戯特集 | https://realsound.jp/2025/07/post-2082136.html | 公開媒體觀點摘要；禁歌詞 | 2026-08-17T10:03:22Z |
| SRC-041 | included | 報導 | Musicman 電音遊戯始動 | https://www.musicman.co.jp/artist/646016 | 公開新聞摘要；禁歌詞／音訊 | 2026-08-17T10:03:22Z |
| SRC-042 | included | 規則修訂 | ja_style_classify U（かな 邊界） | `notes/vivy_growth/scripts/ja_style_classify.py`；`heuristic_label_fix_U.md` | 本倉庫；RPC/MRMP CC BY-SA 重產 | 2026-08-17T12:05:00Z |
| SRC-043 | included | 處理 | vivy_ja_style.jsonl batch U 重產 | `data/processed/vivy_ja_style.jsonl` | CC BY-SA＋原創；candidate_final | 2026-08-17T12:05:00Z |
| SRC-044 | included | 訪談 | Sony Music 初オフィシャルインタビュー特設 | https://www.sonymusic.co.jp/Music/Info/yagikairi/interview/ | 官方公開；觀點摘要；禁歌詞／長引文 | 2026-08-17T12:05:00Z |
| SRC-045 | included | 官方索引 | Sony Music INFO（指向特設） | https://www.sonymusic.co.jp/artist/yagikairi/info/537260 | 官方公開入口 | 2026-08-17T12:05:00Z |
| SRC-046 | included | 報導 | Real Sound ACTION！EP 收錄公開 | https://realsound.jp/2025/07/post-2087417.html | 公開新聞事實索引；禁歌詞 | 2026-08-17T12:05:00Z |
| SRC-047 | included | 特集 | SPICE 八木海莉キャリア特集 | https://spice.eplus.jp/articles/308983 | 公開媒體觀點摘要；禁歌詞／長引文庫化 | 2026-08-18T06:10:00Z |
| SRC-048 | included | 報導 | SPICE 電音遊戯始動 | https://spice.eplus.jp/articles/333760 | 公開新聞事實／觀點；禁歌詞 | 2026-08-18T06:10:00Z |
| SRC-049 | included | 履歷 API | Wikipedia REST summary Vivy 作品 | https://ja.wikipedia.org/api/rest_v1/page/summary/Vivy_-Fluorite_Eye's_Song- | 公開百科 API 作品事實 | 2026-08-18T06:10:00Z |
| SRC-050 | included | QA | filler 降權掃描 X | `notes/vivy_growth/heuristic_demotion_scan_X.md` | 本倉庫；弱候選 5／50 | 2026-08-18T06:10:00Z |
| SRC-051 | included | 腳本 | SFT peft／trl 本體（gated） | `notes/vivy_growth/scripts/train_sft_draft.py` | 本倉庫；預設 dry-run | 2026-08-18T06:10:00Z |
