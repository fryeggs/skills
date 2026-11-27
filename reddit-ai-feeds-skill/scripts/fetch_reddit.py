#!/usr/bin/env python3
"""
Reddit AI Feeds - Fetch posts from AI subreddits with Chinese summaries
"""
import argparse
import json
import sys
from datetime import datetime
from typing import List, Optional

try:
    import feedparser
    import requests
except ImportError:
    print("Installing dependencies...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "feedparser", "requests"])
    import feedparser
    import requests

DEFAULT_SUBREDDITS = [
    "LocalLLaMA", "ollama", "Anthropic", "ClaudeAI", "ClaudeCode",
    "OpenAI", "ChatGPT", "DeepSeek", "GeminiAI", "google_antigravity",
    "kimi", "cursor", "kiroIDE", "openclaw", "clawdbot", "moltbot",
    "notebooklm", "LangChain", "nanobanana", "MachineLearning", "singularity"
]

SUBREDDIT_INFO = {
    "LocalLLaMA": "🦙 本地大模型社区",
    "ollama": "🤖 Ollama本地运行",
    "Anthropic": "🏢 Anthropic官方",
    "ClaudeAI": "💬 Claude讨论区",
    "ClaudeCode": "⌨️ Claude代码助手",
    "OpenAI": "🔴 OpenAI官方",
    "ChatGPT": "💭 ChatGPT社区",
    "DeepSeek": "🔍 DeepSeek讨论",
    "GeminiAI": "💎 Google Gemini",
    "google_antigravity": "🌀 Google AI实验",
    "kimi": "📱 Kimi智能助手",
    "cursor": "✏️ Cursor编辑器",
    "kiroIDE": "🛠️ Kiro IDE",
    "openclaw": "�爪 OpenClaw生态",
    "clawdbot": "🤖 ClawdBot项目",
    "moltbot": "🐛 MoltBot开发",
    "notebooklm": "📓 NotebookLM",
    "LangChain": "⛓️ LangChain框架",
    "nanobanana": "🍌 Nanobanana",
    "MachineLearning": "🧠 机器学习",
    "singularity": "🌟 科技奇点"
}

TERM_TRANSLATIONS = {
    "release": "发布", "model": "模型", "update": "更新", "new": "新",
    "feature": "功能", "bug": "bug", "fix": "修复", "beta": "测试版",
    "official": "官方", "research": "研究", "paper": "论文", "benchmark": "基准测试"
}

class RedditFetcher:
    def __init__(self, limit: int = 5, total: int = 20, sort: str = "hot"):
        self.limit = limit
        self.total = total
        self.sort = sort

    def get_feed_url(self, subreddit: str) -> str:
        return f"https://www.reddit.com/r/{subreddit}/{self.sort}.rss"

    def fetch_posts(self, subreddits: List[str]) -> List[dict]:
        posts = []
        for subreddit in subreddits:
            if len(posts) >= self.total:
                break
            try:
                url = self.get_feed_url(subreddit)
                headers = {"User-Agent": "RedditAIFeeds/1.0"}
                resp = requests.get(url, headers=headers, timeout=10)
                if resp.status_code == 200:
                    feed = feedparser.parse(resp.text)
                    for entry in feed.entries[:self.limit]:
                        if len(posts) >= self.total:
                            break
                        post = self.parse_entry(entry, subreddit)
                        posts.append(post)
            except Exception as e:
                print(f"[WARN] Failed to fetch {subreddit}: {e}", file=sys.stderr)
        return posts

    def parse_entry(self, entry, subreddit: str) -> dict:
        title = entry.get("title", "No Title")
        link = entry.get("link", "")
        published = entry.get("published", "")
        summary = entry.get("summary", "")[:200]

        # Extract key terms
        terms = {}
        title_lower = title.lower()
        for eng, chn in TERM_TRANSLATIONS.items():
            if eng in title_lower:
                terms[eng] = chn

        # Determine post type
        post_type = self.categorize_post(title)

        return {
            "title": title,
            "link": link,
            "subreddit": subreddit,
            "subreddit_cn": SUBREDDIT_INFO.get(subreddit, subreddit),
            "published": published,
            "summary": summary,
            "terms": terms,
            "type": post_type
        }

    def categorize_post(self, title: str) -> str:
        title_lower = title.lower()
        if any(k in title_lower for k in ["release", "launch", "announce"]):
            return "新版本/产品发布公告"
        elif any(k in title_lower for k in ["research", "paper", "study"]):
            return "研究/论文分享"
        elif any(k in title_lower for k in ["benchmark", "eval", "comparison"]):
            return "性能对比/评测"
        elif any(k in title_lower for k in ["tutorial", "guide", "how to"]):
            return "教程/指南"
        elif any(k in title_lower for k in ["discussion", "thoughts"]):
            return "讨论/问答"
        elif any(k in title_lower for k in ["bug", "issue", "problem"]):
            return "问题/bug反馈"
        else:
            return "一般讨论"

    def format_output(self, posts: List[dict]) -> str:
        output = [f"\n📊 共 {len(posts)} 条 Reddit AI 相关帖子\n"]
        output.append("=" * 60)
        for i, post in enumerate(posts, 1):
            output.append(f"\n【{i}】{post['title']}")
            if post['terms']:
                terms_str = ", ".join([f"{k}={v}" for k, v in post['terms'].items()])
                output.append(f"   💡 关键词: {terms_str}")
            output.append(f"   📍 {post['subreddit_cn']} · {post.get('published', '')[:16]}")
            output.append(f"   📝 {post['type']}")
            output.append(f"   🔗 {post['link']}")
        return "\n".join(output)

def main():
    parser = argparse.ArgumentParser(description="Fetch Reddit AI posts with Chinese summaries")
    parser.add_argument("--limit", type=int, default=5, help="Posts per subreddit")
    parser.add_argument("--subreddits", type=str, default="", help="Comma-separated list")
    parser.add_argument("--sort", type=str, default="hot", choices=["hot", "new", "top", "rising"])
    parser.add_argument("--total", type=int, default=20, help="Max total posts")
    args = parser.parse_args()

    subreddits = args.subreddits.split(",") if args.subreddits else DEFAULT_SUBREDDITS
    subreddits = [s.strip() for s in subreddits if s.strip()]

    fetcher = RedditFetcher(limit=args.limit, total=args.total, sort=args.sort)
    posts = fetcher.fetch_posts(subreddits)

    print(fetcher.format_output(posts))

if __name__ == "__main__":
    main()
