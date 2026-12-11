"""Rank topics and recurring questions from data/raw/items.json.

Run after fetch.py. Writes flat JSON row files to data/out/ for the dashboard:
  topics.json            one row per (window, topic) with every score component
  topic_evidence.json    the posts behind each topic, with links and dates
  questions.json         one row per (window, recurring question)
  question_evidence.json the posts behind each question, with links and dates
  research.json          one row per (window, research headline): publisher, date, link
  items.json             every post, metrics null where the source gave none
  sources.json           per source: requests ok/failed, posts, metric coverage
  fetch_log.json         every request with its status or exact error

SCORING (per window of 7, 14 or 30 days, ending at fetch time)
  Topics are 1-3 word phrases from post titles, found in at least MIN_MENTIONS
  posts. Singular and plural forms count as one topic; generic headline words
  (GENERIC below and domain_stopwords in config.json) are not topics.
  A single word is a topic only if it is a name (product, company, person or
  acronym: capitalised mid-sentence in most of its uses, or mixed case/digits
  like n8n, GPT-5) or listed in topic_terms in config.json. Phrases of 2-3
  words are always candidates. A shorter phrase is dropped when a longer one
  covers >= 80% of its posts.

  mentions   M  posts in the window whose title contains the phrase
  engagement E  sum of each post's engagement percentile within its own source
                (HN: points, YouTube and Stack Exchange: views, Instagram: likes). Percentiles make sources
                comparable. Posts without a metric (all Google News) add 0 and
                lower the topic's metric_coverage, which the dashboard shows.
  breadth    B  distinct sources mentioning the phrase
  momentum   R  (posts in newer half of window + 1) / (posts in older half + 1),
                counted on HN, YouTube and Stack Exchange only: Google News US and AU (newest 100
                per query) and Instagram (top/recent hashtag media) are recency-biased samples.

  score = 100 * (0.40 * M/max(M) + 0.30 * E/max(E)
                 + 0.15 * (B-1)/(sources_with_data-1)
                 + 0.15 * clip(log2(R)/2, 0, 1) * min(1, momentum_posts/10))
  The last factor keeps 3-vs-0 post counts from looking like a surge.

QUESTIONS
  Every Stack Exchange post, plus HN titles that contain "?" or open
  with a question word. Titles are
  grouped when they share >= 2 content words and token Jaccard >= 0.34. Groups
  rank by times asked, then summed engagement percentile.

RESEARCH
  Headlines from research publishers (see config.json "research"). They are
  listed with publisher, date, link and how they were fetched, as candidate
  data points for ads. They are NOT used in topics, questions or scores, and
  carry no engagement metric (shown as missing).
"""

from __future__ import annotations

import json
import math
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from fetch import JOB_RE

HERE = Path(__file__).resolve().parent
RAW = HERE / "data" / "raw"
OUT = HERE / "data" / "out"

MIN_MENTIONS = 3
TOP_TOPICS = 40
TOP_QUESTIONS = 30
EVIDENCE_PER_ROW = 8
WEIGHTS = {"mentions": 0.40, "engagement": 0.30, "breadth": 0.15, "momentum": 0.15}
SOURCE_LABEL = {"hn": "Hacker News", "youtube": "YouTube", "gnews": "Google News",
                "gnews_au": "Google News AU", "stackexchange": "Stack Exchange", "instagram": "Instagram",
                "research": "Research publishers"}
PRIMARY_METRIC = {"hn": "upvotes", "youtube": "views", "gnews": None, "gnews_au": None,
                  "stackexchange": "views", "instagram": "likes", "research": None}
METRIC_LABEL = {"hn": "points", "youtube": "views", "gnews": "none", "gnews_au": "none",
                "stackexchange": "views", "instagram": "likes", "research": "none"}
CLUSTER_LABEL = {}  # filled from config.json
QUESTION_SOURCES = {"hn", "stackexchange"}
ALWAYS_QUESTIONS = {"stackexchange"}  # every Stack Exchange post is a question
MOMENTUM_SOURCES = {"hn", "youtube", "stackexchange"}
NOT_SCORED = {"research"}
FIGURE_RE = re.compile(r"\d+(\.\d+)?\s?(%|percent|per cent|x\b|-fold|in \d+|million|billion|trillion)"
                       r"|[$€£]\s?\d|\b\d{1,3}(,\d{3})+\b|\b(?!20[0-3]\d\b)\d{2,}\s+(of|organi[sz]ations|"
                       r"companies|employees|workers|jobs|leaders|executives|CEOs|firms)\b", re.I)  # listed on the dashboard, never ranked
GENERIC = set("""
say says said tell tells told want wants wanted announce announces announced report reports reported
reveal reveals unveil unveils launch launches plan plans warn warns call calls join joins add adds
open opens go goes come comes give gives keep keeps take takes make makes made making look looks
start starts set sets show shows shown according amid ahead across inside behind back next top big
bigger biggest major key latest recent five four three two ten first second last state states
company companies business businesses firm firms industry industries market markets world global
software work working internal scale data tool tools research system systems revenue deal deals
million billion trillion percent study survey team teams user users customer customers leader leaders
life part case end side lot level role move moves push pushes bring brings boost boosts drive drives
need needs help helps getting really actually way ways thing things kind sort better best worse
""".split())

STOPWORDS = set("""
a about above after again against all am an and any are aren't as at be because been before being
below between both but by can can't cannot could couldn't did didn't do does doesn't doing don't down
during each few for from further had hadn't has hasn't have haven't having he her here hers herself him
himself his i i'm i've if in into is isn't it it's its itself let's me more most my myself no nor not of
off on once only or other ought our ours ourselves out over own same she should shouldn't so some such
than that that's the their theirs them themselves then there these they they're this those through to
too under until up very was wasn't we we're were weren't what when where which while who whom why with
won't would wouldn't you you're your yours yourself yourselves also get gets got its our us via
""".split())
QUESTION_WORDS = {"how", "what", "why", "is", "are", "does", "do", "can", "should", "which", "where",
                  "when", "who", "anyone", "has", "have", "any", "will", "would", "could", "did", "am"}
TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9.+#'-]*[a-z0-9+#]|[a-z0-9]")
SPLIT_RE = re.compile(r"[,:;!?()\[\]{}|\"“”‘’/–—…]| - ")


def parse_ts(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def chunks(title: str):
    """Split a title into phrase chunks at punctuation and stopwords."""
    for part in SPLIT_RE.split(title):
        cur: list[tuple[str, str]] = []
        for m in TOKEN_RE.finditer(part.lower()):
            tok = m.group(0).strip(".'")
            orig = part[m.start():m.end()]
            if not tok or tok in STOPWORDS:
                if cur:
                    yield cur
                cur = []
            else:
                cur.append((tok, orig))
        if cur:
            yield cur


NO_FOLD = {"saas", "paas", "iaas", "aws", "news", "ios", "macos", "windows", "series", "analytics",
           "sales", "ops", "devops", "mlops", "llmops", "physics", "ethics", "always", "perhaps", "has"}


def singular(tok: str) -> str:
    """Crude plural folding for topic keys: agents -> agent, LLMs -> llm, companies -> company."""
    if tok in NO_FOLD:
        return tok
    if len(tok) > 4 and tok.endswith("ies"):
        return tok[:-3] + "y"
    if len(tok) > 3 and tok.endswith("s") and not tok.endswith(("ss", "us", "is")):
        return tok[:-1]
    return tok


class Analyzer:
    def __init__(self, raw: dict, config: dict):
        self.as_of = parse_ts(raw["fetched_at"])
        self.items = [it for it in raw["items"] if it["source"] not in NOT_SCORED]
        rc = config.get("research", {})
        self.research_items = [it for it in raw["items"] if it["source"] == "research"
                               and not any(x in it["title"].lower() for x in rc.get("exclude", []))
                               and not JOB_RE.search(it["title"])]  # same filter as fetch.py, re-applied
        self.domain_stop = set(config.get("domain_stopwords", []))
        self.windows = config.get("window_days", [7, 14, 30])
        self.topic_terms = {singular(t.lower()) for t in config.get("topic_terms", [])}
        self._caps = defaultdict(lambda: [0, 0, False])  # capitalised, lowercase, mixed/digit
        for it in self.items:
            it["_ts"] = parse_ts(it["published_at"])
            it["_phrases"], it["_forms"] = self._phrases(it["title"])
            self._observe_case(it["title"])

    def _observe_case(self, title):
        words = re.findall(r"[A-Za-z0-9][A-Za-z0-9.+#'-]*", title)
        long_words = [w for w in words if len(w) > 3]
        titlecase = long_words and sum(w[0].isupper() for w in long_words) / len(long_words) > 0.6
        for i, w in enumerate(words):
            key = singular(w.lower().strip(".'"))
            rec = self._caps[key]
            if any(c.isdigit() for c in w) or any(c.isupper() for c in w[1:]):
                rec[2] = True
            if titlecase or i == 0:
                continue
            rec[0 if w[0].isupper() else 1] += 1

    def unigram_ok(self, key):
        if key in self.topic_terms:
            return True
        cap, low, mixed = self._caps.get(key, (0, 0, False))
        return mixed or (cap + low > 0 and cap / (cap + low) >= 0.6)

    def _phrases(self, title: str):
        phrases, forms = set(), {}
        for ch in chunks(title):
            for n in (1, 2, 3):
                for i in range(len(ch) - n + 1):
                    gram = ch[i:i + n]
                    toks = [t for t, _ in gram]
                    stop = self.domain_stop | GENERIC
                    if toks[0] in stop or toks[-1] in stop:
                        continue
                    if all(t in stop or t.isdigit() for t in toks):
                        continue
                    if n == 1 and (len(toks[0]) < 3 or toks[0].isdigit()):
                        continue
                    key = " ".join(singular(t) for t in toks)
                    phrases.add(key)
                    forms[key] = " ".join(o for _, o in gram)
        return phrases, forms

    # ---- metrics ----
    @staticmethod
    def metric_value(it):
        m = PRIMARY_METRIC[it["source"]]
        return None if m is None else it["metrics"].get(m)

    def percentiles(self, items):
        """Engagement percentile of each item within its source (ties averaged). None if no metric."""
        pct = {}
        by_src = defaultdict(list)
        for it in items:
            v = self.metric_value(it)
            if v is None:
                pct[it["uid"]] = None
            else:
                by_src[it["source"]].append((v, it["uid"]))
        for rows in by_src.values():
            rows.sort()
            n = len(rows)
            i = 0
            while i < n:
                j = i
                while j + 1 < n and rows[j + 1][0] == rows[i][0]:
                    j += 1
                p = ((i + j) / 2 + 1) / n
                for k in range(i, j + 1):
                    pct[rows[k][1]] = round(p, 4)
                i = j + 1
        return pct

    def window_items(self, days):
        start = self.as_of - timedelta(days=days)
        return [it for it in self.items if it["_ts"] >= start], start

    # ---- topics ----
    def topics(self, days):
        items, start = self.window_items(days)
        pct = self.percentiles(items)
        mid = start + (self.as_of - start) / 2
        docs = defaultdict(list)
        form_counts = defaultdict(Counter)
        for it in items:
            for p in it["_phrases"]:
                docs[p].append(it)
                form_counts[p][it["_forms"][p]] += 1
        cands = {p: d for p, d in docs.items() if len(d) >= MIN_MENTIONS
                 and (" " in p or self.unigram_ok(p))}
        # drop a phrase when a longer phrase containing it covers >= 80% of its posts
        keep = dict(cands)
        for p in sorted(cands, key=lambda x: -len(x.split())):
            if p not in keep:
                continue
            for q in cands:
                if q != p and len(q.split()) > len(p.split()) and f" {p} " in f" {q} " \
                        and len(cands[q]) >= 0.8 * len(cands[p]):
                    keep.pop(p, None)
                    break
        sources_with_data = len({it["source"] for it in items})
        rows = []
        for p, d in keep.items():
            uids = {it["uid"] for it in d}
            d = [it for it in d if it["uid"] in uids]
            m = len(d)
            e = sum(pct[it["uid"]] or 0 for it in d)
            with_metric = sum(1 for it in d if pct[it["uid"]] is not None)
            srcs = sorted({it["source"] for it in d})
            mom = [it for it in d if it["source"] in MOMENTUM_SOURCES]
            recent = sum(1 for it in mom if it["_ts"] >= mid)
            earlier = len(mom) - recent
            ratio = (recent + 1) / (earlier + 1)
            rows.append({
                "topic": form_counts[p].most_common(1)[0][0], "key": p,
                "mentions": m, "engagement": round(e, 3),
                "metric_coverage": round(with_metric / m, 3),
                "breadth": len(srcs), "sources": ", ".join(SOURCE_LABEL[s] for s in srcs),
                "recent": recent, "earlier": earlier, "momentum": round(ratio, 3),
                "clusters": labels({c for it in d for c in it["clusters"]}),
                "_docs": d,
            })
        if not rows:
            return [], []
        max_m = max(r["mentions"] for r in rows)
        max_e = max(r["engagement"] for r in rows) or 1
        for r in rows:
            parts = {
                "mentions": r["mentions"] / max_m,
                "engagement": r["engagement"] / max_e,
                "breadth": (r["breadth"] - 1) / (sources_with_data - 1) if sources_with_data > 1 else 0,
                "momentum": min(max(math.log2(r["momentum"]) / 2, 0), 1)
                * min(1, (r["recent"] + r["earlier"]) / 10),
            }
            for k, v in parts.items():
                r[f"{k}_part"] = round(100 * WEIGHTS[k] * v, 2)
            r["score"] = round(sum(r[f"{k}_part"] for k in WEIGHTS), 1)
        rows.sort(key=lambda r: (-r["score"], -r["mentions"], r["key"]))
        rows = rows[:TOP_TOPICS]
        evidence = []
        for rank, r in enumerate(rows, 1):
            r["window"] = days
            r["rank"] = rank
            d = sorted(r.pop("_docs"), key=lambda it: (-(pct[it["uid"]] or -1), it["published_at"]))
            for i, it in enumerate(d[:EVIDENCE_PER_ROW], 1):
                evidence.append(self.evidence_row(days, r["key"], i, it, pct))
        return rows, evidence

    def evidence_row(self, days, key, i, it, pct):
        metric = PRIMARY_METRIC[it["source"]]
        return {
            "window": days, "key": key, "n": i, "source": SOURCE_LABEL[it["source"]],
            "community": it.get("community"), "title": it["title"], "url": it["url"],
            "published_at": it["published_at"],
            "metric": METRIC_LABEL[it["source"]],
            "metric_value": None if metric is None else it["metrics"].get(metric),
            "comments": it["metrics"].get("comments"),
            "engagement_pct": pct.get(it["uid"]),
        }

    # ---- questions ----
    @staticmethod
    def is_question(title):
        t = re.sub(r"^(ask hn|tell hn)\s*:\s*", "", title.strip(), flags=re.I)
        first = (t.split() or [""])[0].lower().strip("'\"")
        return "?" in t or first in QUESTION_WORDS

    def qtokens(self, title):
        toks = set()
        for ch in chunks(re.sub(r"^(ask hn|tell hn)\s*:\s*", "", title, flags=re.I)):
            for t, _ in ch:
                if t in self.domain_stop or t in QUESTION_WORDS or len(t) < 3:
                    continue
                toks.add(t[:-1] if t.endswith("s") and len(t) > 4 else t)
        return toks

    def questions(self, days):
        items, _ = self.window_items(days)
        pct = self.percentiles(items)
        qs = [it for it in items if it["source"] in QUESTION_SOURCES
              and (it["source"] in ALWAYS_QUESTIONS or self.is_question(it["title"]))]
        qs.sort(key=lambda it: -(pct[it["uid"]] or 0))
        groups = []
        for it in qs:
            toks = self.qtokens(it["title"])
            if not toks:
                continue
            best, best_j = None, 0
            for g in groups:
                inter = len(toks & g["tokens"])
                j = inter / len(toks | g["tokens"])
                if inter >= 2 and j >= 0.34 and j > best_j:
                    best, best_j = g, j
            if best:
                best["items"].append(it)
            else:
                groups.append({"tokens": toks, "items": [it]})
        rows, evidence = [], []
        for g in groups:
            its = g["items"]
            rows.append({
                "question": its[0]["title"],
                "times_asked": len(its),
                "engagement": round(sum(pct[i["uid"]] or 0 for i in its), 3),
                "comments": sum(i["metrics"].get("comments") or 0 for i in its),
                "sources": ", ".join(sorted({SOURCE_LABEL[i["source"]] for i in its})),
                "communities": ", ".join(sorted({i.get("community") or "" for i in its}))[:200],
                "latest_at": max(i["published_at"] for i in its),
                "first_at": min(i["published_at"] for i in its),
                "clusters": labels({c for i in its for c in i["clusters"]}),
                "_items": its,
            })
        rows.sort(key=lambda r: (-r["times_asked"], -r["engagement"]))
        rows = rows[:TOP_QUESTIONS]
        for rank, r in enumerate(rows, 1):
            r["window"], r["rank"], r["key"] = days, rank, f"q{days}-{rank}"
            for i, it in enumerate(r.pop("_items")[:EVIDENCE_PER_ROW], 1):
                evidence.append(self.evidence_row(days, r["key"], i, it, pct))
        return rows, evidence

    # ---- research ----
    def research(self, days):
        start = self.as_of - timedelta(days=days)
        rows, seen = [], set()
        for it in sorted(self.research_items, key=lambda x: x["published_at"], reverse=True):
            if parse_ts(it["published_at"]) < start:
                continue
            norm = re.sub(r"\W+", " ", it["title"].lower()).strip()
            if norm in seen:
                continue
            seen.add(norm)
            rows.append({
                "window": days, "key": f"r{len(rows) + 1}", "publisher": it.get("community"),
                "title": it["title"], "url": it["url"], "published_at": it["published_at"],
                "via": it.get("via"), "metric": "none (missing)",
                # headline states a figure (%, $, x-fold or a count), a candidate ad data point
                "has_figure": bool(FIGURE_RE.search(it["title"])),
            })
        return rows


def labels(ids):
    return ", ".join(sorted(CLUSTER_LABEL.get(c, c) for c in ids))


def compact_error(err):
    """'HTTP 403: {...json...}' -> 'HTTP 403: Permission denied on the service.' (bodies may be cut off)."""
    if not err:
        return None
    m = re.search(r'"message"\s*:\s*"([^"]+)"', err)
    head = err.split(": {", 1)[0]
    return f"{head}: {m.group(1)}" if m else " ".join(err.split())[:240]


def flat_items(items):
    out = []
    for it in items:
        m = it["metrics"]
        out.append({
            "source": SOURCE_LABEL[it["source"]], "community": it.get("community"),
            "title": it["title"], "url": it["url"], "external_url": it.get("external_url"),
            "published_at": it["published_at"], "clusters": labels(it["clusters"]),
            "upvotes": m.get("upvotes"), "comments": m.get("comments"),
            "views": m.get("views"), "likes": m.get("likes"),
        })
    return out


def source_summary(raw, log):
    rows = []
    for s, label in SOURCE_LABEL.items():
        reqs = [r for r in log if r["source"] == s]
        if not reqs:
            continue  # source not part of this run (e.g. opt-in Instagram)
        its = [it for it in raw["items"] if it["source"] == s]
        errors = [r["error"] for r in reqs if r["status"] != "ok"]
        metric = PRIMARY_METRIC[s]
        with_metric = sum(1 for it in its if metric and it["metrics"].get(metric) is not None)
        rows.append({
            "source": label, "requests_ok": sum(1 for r in reqs if r["status"] == "ok"),
            "requests_failed": len(errors), "posts": len(its),
            "status": "failed" if reqs and not its and errors else ("partial" if errors else "ok"),
            "ranking_metric": METRIC_LABEL[s] if metric else "none (missing for every post)",
            "metric_coverage": round(with_metric / len(its), 3) if its else None,
            "first_error": compact_error(errors[0]) if errors else None,
            "fetched_at": raw["fetched_at"],
        })
    return rows


def main():
    raw = json.loads((RAW / "items.json").read_text())
    log = json.loads((RAW / "fetch_log.json").read_text())
    cfg = json.loads((HERE / "config.json").read_text())
    CLUSTER_LABEL.update({k: v["label"] for k, v in cfg["clusters"].items()})
    a = Analyzer(raw, cfg)
    topics, t_ev, questions, q_ev, research = [], [], [], [], []
    for w in a.windows:
        research += a.research(w)
        t, te = a.topics(w)
        q, qe = a.questions(w)
        topics += t
        t_ev += te
        questions += q
        q_ev += qe
    OUT.mkdir(parents=True, exist_ok=True)
    meta = {"as_of": raw["fetched_at"], "window_start": raw["window_start"]}
    files = {
        "topics.json": topics, "topic_evidence.json": t_ev,
        "questions.json": questions, "question_evidence.json": q_ev,
        "research.json": research,
        "items.json": flat_items(raw["items"]), "sources.json": source_summary(raw, log),
        "fetch_log.json": log,
    }
    for name, rows in files.items():
        (OUT / name).write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    (OUT / "meta.json").write_text(json.dumps(meta, indent=1))
    for w in a.windows:
        print(f"{w:>2}d: topics={sum(1 for r in topics if r['window'] == w)} "
              f"questions={sum(1 for r in questions if r['window'] == w)} "
              f"research={sum(1 for r in research if r['window'] == w)}")


if __name__ == "__main__":
    main()
