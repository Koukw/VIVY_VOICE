# 本機語料鏡像（不進 git）

下列目錄由成長代理／人工以 shallow clone 取得，**預設不提交**（見根目錄 `.gitignore`）。

| 路徑 | 來源 | 授權 |
| --- | --- | --- |
| `real-persona-chat/` | https://github.com/nu-dialogue/real-persona-chat | CC BY-SA 4.0 |
| `mrmp/` | https://github.com/nu-dialogue/multi-relational-multi-party-chat-corpus | CC BY-SA 4.0 |

## 取得方式

```bash
git clone --depth 1 https://github.com/nu-dialogue/real-persona-chat.git data/raw/real-persona-chat
git clone --depth 1 https://github.com/nu-dialogue/multi-relational-multi-party-chat-corpus.git data/raw/mrmp
```

抽樣腳本：`notes/vivy_growth/scripts/sample_rpc_patterns.py`
