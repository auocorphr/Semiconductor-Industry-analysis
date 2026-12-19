#!/usr/bin/env python3
"""每日情報只保留最新 N 期（預設 5），加上 Oscar 釘選（永久保存）的期數。

設定在 data/news/index.json：
  "keep": 5                    保留最新幾期
  "pinned": ["2026-12-07"]     永久保存的期數（日期），不會被刪除

用法：
  python3 scripts/prune_news.py            刪除超出的舊期數
  python3 scripts/prune_news.py --dry-run  只列出會刪哪些，不真的刪
  python3 scripts/prune_news.py --pin 2026-12-07     釘選一期
  python3 scripts/prune_news.py --unpin 2026-12-07   取消釘選
刪掉的檔案仍留在 Git 歷史裡，需要時可以找回。
"""
import json, pathlib, sys

news = pathlib.Path(__file__).resolve().parent.parent / "data" / "news"
idx_p = news / "index.json"
idx = json.loads(idx_p.read_text(encoding="utf-8"))
idx.setdefault("keep", 5)
idx.setdefault("pinned", [])
args = sys.argv[1:]

def save():
    idx["issues"] = sorted(set(idx["issues"]), reverse=True)
    idx["pinned"] = sorted(set(idx["pinned"]), reverse=True)
    out = {"keep": idx["keep"], "pinned": idx["pinned"], "issues": idx["issues"]}
    idx_p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

if args[:1] in (["--pin"], ["--unpin"]):
    for d in args[1:]:
        if args[0] == "--pin":
            if d not in idx["issues"]:
                sys.exit(f"{d} 不在目前的期數裡（可能已刪除，需從 Git 歷史找回）")
            idx["pinned"].append(d)
        elif d in idx["pinned"]:
            idx["pinned"].remove(d)
    save(); print("釘選：", ", ".join(sorted(set(idx["pinned"]), reverse=True)) or "（無）"); sys.exit()

dates = sorted(set(idx["issues"]), reverse=True)
keep = set(dates[: idx["keep"]]) | set(idx["pinned"])
drop = [d for d in dates if d not in keep]
if "--dry-run" in args:
    print("會保留：", ", ".join(d for d in dates if d in keep))
    print("會刪除：", ", ".join(drop) or "（無）"); sys.exit()
for d in drop:
    (news / f"{d}.json").unlink(missing_ok=True)
idx["issues"] = [d for d in dates if d in keep]
save()
print(f"保留 {len(idx['issues'])} 期（最新 {idx['keep']} 期 + 釘選 {len(set(idx['pinned']))} 期），刪除 {len(drop)} 期：{', '.join(drop) or '無'}")
