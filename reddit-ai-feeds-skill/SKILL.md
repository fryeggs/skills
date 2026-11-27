---
name: reddit-ai-feeds-skill
description: "Fetch latest/hot posts from 24 AI subreddits (LocalLLaMA, ClaudeAI, ChatGPT, DeepSeek, ollama, etc.) with Chinese summaries. Use when user asks to check Reddit AI news, browse AI communities, get LocalLLaMA updates, or see what's trending in AI subreddits."
---

# Reddit AI Feeds Skill

Fetch and summarize posts from top AI-related subreddits via RSS feeds with Chinese translations.

## 触发条件（满足任一即可）

- 用户说“Reddit AI 新闻” / “看看 Reddit 上 AI 动态” / “刷刷 Reddit AI 板块”
- 用户提到 `r/LocalLLaMA`、`r/ClaudeAI`、`r/OpenAI`、`r/ChatGPT`、`r/DeepSeek` 等 AI 子版块
- 用户问“AI 圈最近有什么新鲜事 / 热门讨论”

## Quick Start

在当前 Skill 目录（`scripts/fetch_reddit.py`）下运行：

```bash
python3 scripts/fetch_reddit.py --limit 10
python3 scripts/fetch_reddit.py --subreddits LocalLLaMA,ClaudeAI --limit 5
python3 scripts/fetch_reddit.py --sort new --subreddits OpenAI,ChatGPT --limit 5
```

## Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--limit` | `5` | Posts per subreddit |
| `--subreddits` | (all 24) | Comma-separated list |
| `--sort` | `hot` | Sort: `hot`, `new`, `top`, `rising` |
| `--total` | `20` | Max total posts |

## Default Subreddits (24 communities)

- **Core LLM**: `LocalLLaMA`, `ollama`
- **Major AI Providers**: `Anthropic`, `ClaudeAI`, `ClaudeCode`, `OpenAI`, `ChatGPT`, `DeepSeek`, `GeminiAI`, `google_antigravity`, `kimi`
- **AI Coding Tools**: `cursor`, `kiroIDE`
- **OpenClaw Ecosystem**: `openclaw`, `clawdbot`, `moltbot`
- **Other AI Tools**: `notebooklm`, `LangChain`, `nanobanana`
- **Research & General**: `MachineLearning`, `singularity`

详细版块清单见 [SUBREDDITS.md](references/SUBREDDITS.md)。

## Output Format

每条结果包含：英文标题 + 中文翻译、AI 关键词中英对照、Subreddit 中文说明、帖子类型摘要、发布时间、Reddit 直达链接。
