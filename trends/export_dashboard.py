"""Package data/out/*.json as {rows, meta} files for the dashboard, with the code that made them."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT, DASH = HERE / "data/out", HERE / "data/dash"


def code(name, lang="python"):
    return {"label": name, "value": (HERE / name).read_text(), "type": "code", "lang": lang}


def main():
    DASH.mkdir(parents=True, exist_ok=True)
    meta = json.loads((OUT / "meta.json").read_text())
    common = [{"label": "Fetched", "value": meta["as_of"]},
              {"label": "Input", "value": "data/raw/items.json from fetch.py (HN Algolia API, YouTube Data API v3, "
                                          "Stack Exchange API, Google News RSS US and AU editions, "
                                          "McKinsey and Microsoft Source RSS)"}]
    plan = {
        "topics": [code("analyze.py"), code("config.json", "json")],
        "topic_evidence": [code("analyze.py")],
        "questions": [code("analyze.py")],
        "question_evidence": [code("analyze.py")],
        "research": [code("analyze.py"), code("fetch.py"), code("config.json", "json")],
        "sources": [code("analyze.py"), code("fetch.py")],
        "suggestions": [code("suggestions.json", "json"), code("attach_suggestions.py")],
        "suggestion_evidence": [code("attach_suggestions.py")],
    }
    for name, m in plan.items():
        rows = json.loads((OUT / f"{name}.json").read_text())
        (DASH / f"{name}.json").write_text(json.dumps({"rows": rows, "meta": m + common}, ensure_ascii=False))
        print(name, len(rows), (DASH / f"{name}.json").stat().st_size)


if __name__ == "__main__":
    main()
