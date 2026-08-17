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
| SRC-023 | queued | 訪談 | Natalie 八木專訪 know me... | https://natalie.mu/music/pp/yagikairi02 | 公開媒體；本回合 WAF／CAPTCHA 未讀正文 | 2026-08-17T02:05:22Z |
| SRC-024 | queued | 處理 | vivy_ja_style.jsonl 合併腳本 | `data/processed/`（待建） | 合併 CC BY-SA＋原創 seed | — |
