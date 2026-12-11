"""Resolve the evidence titles in suggestions.json to real fetched posts.

Each evidence entry is a title (or a unique start of one) from data/raw/items.json.
The script fails if an entry matches no post, so a cited source can't be made up.
Writes data/out/suggestions.json and data/out/suggestion_evidence.json.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE_LABEL = {"reddit": "Reddit", "hn": "Hacker News", "youtube": "YouTube", "gnews": "Google News",
                "stackexchange": "Stack Exchange", "instagram": "Instagram"}


def norm(s):
    return " ".join(s.replace("’", "'").lower().split())


def main():
    s = json.loads((HERE / "suggestions.json").read_text())
    items = json.loads((HERE / "data/raw/items.json").read_text())["items"]
    rows, ev, missing = [], [], []
    for kind, key in (("Hook", "hooks"), ("Carousel", "carousels")):
        for sug in s[key]:
            rows.append({
                "id": sug["id"], "kind": kind, "cluster": sug["cluster"], "topic": sug["topic"],
                "text": sug.get("text") or sug["title"], "why": sug.get("why"),
                "slides": " | ".join(sug.get("slides", [])) or None,
                "evidence_count": len(sug["evidence"]),
                "written_by": s["written_by"],
            })
            for n, title in enumerate(sug["evidence"], 1):
                hits = [i for i in items if norm(i["title"]).startswith(norm(title))]
                if not hits:
                    missing.append(f"{sug['id']}: {title}")
                    continue
                it = min(hits, key=lambda i: i["published_at"])
                metric = {"reddit": "upvotes", "hn": "upvotes", "youtube": "views", "stackexchange": "views",
                          "instagram": "likes"}.get(it["source"])
                label = {"reddit": "upvotes", "hn": "points", "youtube": "views", "stackexchange": "views",
                         "instagram": "likes"}.get(it["source"], "none")
                ev.append({
                    "id": sug["id"], "n": n, "source": SOURCE_LABEL[it["source"]],
                    "community": it.get("community"), "title": it["title"], "url": it["url"],
                    "published_at": it["published_at"], "metric": label,
                    "metric_value": it["metrics"].get(metric) if metric else None,
                })
    if missing:
        print("Evidence not found in fetched posts:\n  " + "\n  ".join(missing))
        return 1
    out = HERE / "data/out"
    (out / "suggestions.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    (out / "suggestion_evidence.json").write_text(json.dumps(ev, indent=1, ensure_ascii=False))
    print(f"{len(rows)} suggestions, {len(ev)} evidence links resolved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
