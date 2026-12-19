#!/usr/bin/env python3
"""建立新一期每日情報的空白檔，並登記到 data/news/index.json。

用法：python3 scripts/new_issue.py 2026-12-07
之後打開 data/news/2026-12-07.json 填內容，並記得更新 data/meta.json 的 updated，
最後執行 python3 scripts/prune_news.py 只保留最新 5 期＋釘選的期數。
"""
import json, pathlib, sys, datetime

date = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
news = pathlib.Path(__file__).resolve().parent.parent / "data" / "news"
idx_p = news / "index.json"
idx = json.loads(idx_p.read_text(encoding="utf-8"))
if date in idx["issues"]:
    sys.exit(f"{date} 已存在")
# 期數接續目前最大的期號（舊期數被刪除後也不會重號）
nums = [json.loads((news / f"{d}.json").read_text(encoding="utf-8")).get("issue", 0) for d in idx["issues"] if (news / f"{d}.json").exists()]
n = max(nums, default=0) + 1
template = {
    "issue": n, "date": date, "headline": "本期重點（一句話）",
    "items": [{"date": date, "category": "台積電", "title": "標題", "url": "https://", "summary": "重點摘要"}],
    "unverified": [],
    "implications": [{"title": "意涵標題", "body": "說明"}],
    "next": ["下期追蹤項目"],
}
(news / f"{date}.json").write_text(json.dumps(template, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
idx["issues"].insert(0, date)
idx_p.write_text(json.dumps(idx, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"已建立 data/news/{date}.json（第 {n} 期）")
