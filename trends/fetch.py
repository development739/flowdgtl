"""Pull public posts for the niche in config.json from official APIs and RSS.

Sources
  hn       Hacker News via the official Algolia search API
  youtube  YouTube Data API v3 (search.list + videos.list)
  gnews    Google News RSS search feed, US edition (no engagement metrics: all marked missing)
  gnews_au Google News RSS search feed, Australian edition (hl=en-AU, gl=AU)
  research Publisher RSS feeds (McKinsey, Microsoft Source) plus Google News RSS
           searches restricted to research publishers' sites (site:gartner.com ...).
           Headline, date and link only; kept out of topic scoring.
  stackexchange  Stack Exchange API 2.3 (no key needed; ~300 requests/day per IP)
  instagram Instagram Graph API hashtag search (top + recent media; likes/comments
           may be hidden, then marked missing). Needs a Meta access token with
           Instagram Public Content Access, linked to an Instagram Business account.

Writes data/raw/items.json (one record per post) and data/raw/fetch_log.json
(one row per request: ok or the exact error). Nothing is invented: a metric the
source does not return is stored as null and shown as "missing" downstream.

Credentials
  In a Claude Code cloud session the network proxy injects saved secrets, so no
  variables are needed. Locally set YOUTUBE_API_KEY. A source without credentials is logged as an error, not skipped silently.
"""

from __future__ import annotations

import email.utils
import gzip
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAW = HERE / "data" / "raw"
MAX_DAYS = 30
JOB_RE = re.compile(r"\b(job|jobs at|hiring|vacanc\w*|intern(ship)?|senior|junior|manager|consultant|engineer|"
                    r"developer|associate|scientist|analyst|architect|specialist|director|graduate program)\b"
                    r"|\b(in|at) [A-Z][a-z]+, [A-Z]", re.I)


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Fetcher:
    def __init__(self, config: dict):
        self.cfg = config
        self.ua = config.get("user_agent", "trends-fetcher/0.1")
        self.started = now_utc()
        self.since = self.started - timedelta(days=MAX_DAYS)
        self.items: dict[str, dict] = {}
        self.log: list[dict] = []

    # ---------- http ----------
    def _request(self, url: str, data: bytes | None = None, headers: dict | None = None,
                  timeout: int = 30) -> bytes:
        h = {"User-Agent": self.ua}
        h.update(headers or {})
        req = urllib.request.Request(url, data=data, headers=h)
        last = None
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    body = r.read()
                    if r.headers.get("Content-Encoding") == "gzip" or body[:2] == b"\x1f\x8b":
                        body = gzip.decompress(body)
                    return body
            except urllib.error.HTTPError as e:
                raw = e.read()
                if raw[:2] == b"\x1f\x8b":
                    raw = gzip.decompress(raw)
                body = raw[:300].decode("utf-8", "replace")
                last = f"HTTP {e.code}: {body.strip()}"
                if e.code in (429, 500, 502, 503, 504) and attempt < 2:
                    time.sleep(2 * (attempt + 1))
                    continue
                raise RuntimeError(last) from None
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                last = f"network error: {getattr(e, 'reason', e)}"
                if attempt < 2:
                    time.sleep(2 * (attempt + 1))
                    continue
                raise RuntimeError(last) from None
        raise RuntimeError(last or "unknown error")

    def _json(self, url: str, **kw) -> dict:
        return json.loads(self._request(url, **kw))

    def _record(self, source, cluster, query, endpoint, status, count=0, error=None):
        self.log.append({
            "source": source, "cluster": cluster, "query": query,
            "endpoint": endpoint, "status": status, "items": count,
            "error": error, "fetched_at": iso(now_utc()),
        })

    def _add(self, item: dict, cluster: str, query: str):
        uid = item["uid"]
        if uid in self.items:
            existing = self.items[uid]
            if cluster not in existing["clusters"]:
                existing["clusters"].append(cluster)
            if query not in existing["queries"]:
                existing["queries"].append(query)
            return
        item["clusters"] = [cluster]
        item["queries"] = [query]
        item["fetched_at"] = iso(self.started)
        self.items[uid] = item

    def _in_window(self, dt: datetime) -> bool:
        return self.since <= dt <= self.started + timedelta(hours=1)

    # ---------- hacker news ----------
    def hn(self, cluster: str, spec: dict):
        since = int(self.since.timestamp())
        for q in spec.get("hn_queries", []):
            params = {"query": q, "tags": "story", "hitsPerPage": 100,
                      "numericFilters": f"created_at_i>{since}"}
            endpoint = f"https://hn.algolia.com/api/v1/search?{urllib.parse.urlencode(params)}"
            try:
                d = self._json(endpoint)
            except RuntimeError as e:
                self._record("hn", cluster, q, endpoint, "error", error=str(e))
                continue
            n = 0
            for h in d.get("hits", []):
                created = datetime.fromtimestamp(h.get("created_at_i", 0), timezone.utc)
                if not self._in_window(created) or not h.get("title"):
                    continue
                oid = h.get("objectID")
                self._add({
                    "uid": f"hn:{oid}",
                    "source": "hn",
                    "title": h["title"].strip(),
                    "text": (h.get("story_text") or "")[:500],
                    "url": f"https://news.ycombinator.com/item?id={oid}",
                    "external_url": h.get("url"),
                    "published_at": iso(created),
                    "author": h.get("author"),
                    "community": "Hacker News",
                    "metrics": {"upvotes": h.get("points"), "comments": h.get("num_comments"),
                                "views": None, "likes": None},
                }, cluster, q)
                n += 1
            self._record("hn", cluster, q, endpoint, "ok", n)

    # ---------- youtube ----------
    def youtube(self, cluster: str, spec: dict):
        key = os.environ.get("YOUTUBE_API_KEY")
        base = "https://www.googleapis.com/youtube/v3"
        for q in spec.get("youtube_queries", []):
            params = {"part": "snippet", "q": q, "type": "video", "order": "viewCount",
                      "publishedAfter": iso(self.since), "maxResults": 50,
                      "relevanceLanguage": "en"}
            endpoint = f"{base}/search?{urllib.parse.urlencode(params)}"
            try:
                d = self._json(endpoint + (f"&key={key}" if key else ""))
                ids = [it["id"]["videoId"] for it in d.get("items", []) if it.get("id", {}).get("videoId")]
                stats = {}
                if ids:
                    v = self._json(f"{base}/videos?part=snippet,statistics&id={','.join(ids)}"
                                   + (f"&key={key}" if key else ""))
                    stats = {it["id"]: it for it in v.get("items", [])}
            except RuntimeError as e:
                self._record("youtube", cluster, q, endpoint, "error", error=str(e))
                continue
            n = 0
            for vid in ids:
                it = stats.get(vid)
                if not it:
                    continue
                sn, st = it.get("snippet", {}), it.get("statistics", {})
                if str(sn.get("categoryId")) in self.cfg.get("youtube_exclude_categories", {}):
                    continue  # off-niche category per YouTube's own label (see config.json)
                created = datetime.strptime(sn["publishedAt"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
                if not self._in_window(created):
                    continue

                def num(k):
                    return int(st[k]) if k in st else None  # hidden or disabled -> missing

                self._add({
                    "uid": f"youtube:{vid}",
                    "source": "youtube",
                    "title": (sn.get("title") or "").strip(),
                    "text": (sn.get("description") or "")[:500],
                    "url": f"https://www.youtube.com/watch?v={vid}",
                    "external_url": None,
                    "published_at": iso(created),
                    "author": sn.get("channelTitle"),
                    "community": sn.get("channelTitle"),
                    "metrics": {"upvotes": None, "comments": num("commentCount"),
                                "views": num("viewCount"), "likes": num("likeCount")},
                }, cluster, q)
                n += 1
            self._record("youtube", cluster, q, endpoint, "ok", n)

    # ---------- google news rss ----------
    EDITIONS = {"gnews": {"hl": "en-US", "gl": "US", "ceid": "US:en"},
                "gnews_au": {"hl": "en-AU", "gl": "AU", "ceid": "AU:en"}}

    def _gnews_feed(self, q: str, edition: str):
        """One Google News RSS search. Returns (endpoint, [(title, link, publisher, publisher_url, dt)])."""
        params = {"q": f"{q} when:{MAX_DAYS}d", **self.EDITIONS[edition]}
        endpoint = f"https://news.google.com/rss/search?{urllib.parse.urlencode(params)}"
        root = ET.fromstring(self._request(endpoint))
        out = []
        for it in root.iter("item"):
            title = (it.findtext("title") or "").strip()
            link = (it.findtext("link") or "").strip()
            pub = it.findtext("pubDate")
            src = it.find("source")
            publisher = src.text.strip() if src is not None and src.text else None
            if not (title and link and pub):
                continue
            try:
                created = email.utils.parsedate_to_datetime(pub).astimezone(timezone.utc)
            except (TypeError, ValueError):
                continue
            if not self._in_window(created):
                continue
            if publisher and title.endswith(" - " + publisher):
                title = title[: -len(" - " + publisher)]
            out.append((title, link, publisher, src.get("url") if src is not None else None, created))
        return endpoint, out

    def _gnews(self, source: str, cluster: str, queries: list[str]):
        for q in queries:
            params = {"q": f"{q} when:{MAX_DAYS}d", **self.EDITIONS[source]}
            endpoint = f"https://news.google.com/rss/search?{urllib.parse.urlencode(params)}"
            try:
                endpoint, rows = self._gnews_feed(q, source)
            except (RuntimeError, ET.ParseError) as e:
                self._record(source, cluster, q, endpoint, "error", error=str(e))
                continue
            for title, link, publisher, purl, created in rows:
                self._add({
                    "uid": f"{source}:{link}",
                    "source": source,
                    "title": title,
                    "text": "",
                    "url": link,
                    "external_url": purl,
                    "published_at": iso(created),
                    "author": None,
                    "community": publisher,
                    "metrics": {"upvotes": None, "comments": None, "views": None, "likes": None},
                }, cluster, q)
            self._record(source, cluster, q, endpoint, "ok", len(rows))

    def gnews(self, cluster: str, spec: dict):
        self._gnews("gnews", cluster, spec.get("gnews_queries", []))

    def gnews_au(self, cluster: str, spec: dict):
        self._gnews("gnews_au", cluster, spec.get("gnews_au_queries", []))

    # ---------- research publishers ----------
    def _research_keep(self, title: str, rc: dict, need_keyword: bool) -> bool:
        t = title.lower()
        if any(x in t for x in rc.get("exclude", [])):
            return False
        if JOB_RE.search(title):
            return False  # careers pages surface through site: searches
        if not need_keyword:
            return True
        return any(re.search(rf"(?<![a-z]){re.escape(k)}(?![a-z])", t) for k in rc.get("keywords", []))

    def _research_add(self, title, url, publisher, created, via, query):
        self._add({
            "uid": f"research:{url}",
            "source": "research",
            "title": title,
            "text": "",
            "url": url,
            "external_url": None,
            "published_at": iso(created),
            "author": None,
            "community": publisher,
            "via": via,
            "metrics": {"upvotes": None, "comments": None, "views": None, "likes": None},
        }, "research", query)

    def research(self):
        rc = self.cfg.get("research", {})
        for f in rc.get("feeds", []):
            url, publisher = f["url"], f["publisher"]
            try:
                root = ET.fromstring(self._request(url))
            except (RuntimeError, ET.ParseError) as e:
                self._record("research", "research", publisher, url, "error", error=str(e))
                continue
            n = 0
            for it in root.iter("item"):
                title = html.unescape((it.findtext("title") or "").strip())
                link = (it.findtext("link") or "").strip()
                pub = it.findtext("pubDate")
                if not (title and link and pub):
                    continue
                try:
                    created = email.utils.parsedate_to_datetime(pub)
                except (TypeError, ValueError):
                    try:  # McKinsey gives the day only ("Fri, 11 Dec 2026"): midnight UTC
                        created = datetime.strptime(pub.strip(), "%a, %d %b %Y")
                    except ValueError:
                        continue
                if created.tzinfo is None:
                    created = created.replace(tzinfo=timezone.utc)
                created = created.astimezone(timezone.utc)
                if not self._in_window(created) or not self._research_keep(title, rc, True):
                    continue
                self._research_add(title, link, publisher, created, "Publisher RSS feed", publisher)
                n += 1
            self._record("research", "research", publisher, url, "ok", n)
        topic = rc.get("google_news_query", "AI")
        for s in rc.get("google_news_sites", []):
            q = f"site:{s['site']} {topic}"
            try:
                endpoint, rows = self._gnews_feed(q, "gnews_au")
            except (RuntimeError, ET.ParseError) as e:
                self._record("research", "research", q, "https://news.google.com/rss/search", "error", error=str(e))
                continue
            n = 0
            for title, link, publisher, purl, created in rows:
                if not self._research_keep(title, rc, True):
                    continue
                self._research_add(title, link, s["publisher"], created, f"Google News search: site:{s['site']}", q)
                n += 1
            self._record("research", "research", q, endpoint, "ok", n)

    # ---------- stack exchange ----------
    def stackexchange(self, cluster: str, spec: dict):
        since = int(self.since.timestamp())
        for q in spec.get("stackexchange", []):
            site = q["site"]
            params = {"site": site, "fromdate": since, "pagesize": 100, "order": "desc", "sort": "creation"}
            if q.get("tagged"):
                params["tagged"] = q["tagged"]
            path = "/search/advanced" if q.get("q") else "/questions"
            if q.get("q"):
                params["q"] = q["q"]
            if os.environ.get("STACKEXCHANGE_KEY"):
                params["key"] = os.environ["STACKEXCHANGE_KEY"]
            label = f"{site}: " + (f"[{q['tagged']}]" if q.get("tagged") else "") + (q.get("q") or "")
            n, page, err = 0, 1, None
            endpoint = f"https://api.stackexchange.com/2.3{path}?{urllib.parse.urlencode(params)}"
            while page <= 3:
                params["page"] = page
                try:
                    d = self._json(f"https://api.stackexchange.com/2.3{path}?{urllib.parse.urlencode(params)}")
                except RuntimeError as e:
                    err = str(e)
                    break
                for it in d.get("items", []):
                    created = datetime.fromtimestamp(it.get("creation_date", 0), timezone.utc)
                    if not self._in_window(created) or not it.get("link"):
                        continue
                    self._add({
                        "uid": f"se:{site}:{it['question_id']}",
                        "source": "stackexchange",
                        "title": html.unescape(it.get("title", "")).strip(),
                        "text": "",
                        "url": it["link"],
                        "external_url": None,
                        "published_at": iso(created),
                        "author": (it.get("owner") or {}).get("display_name"),
                        "community": f"{site}.stackexchange" if site not in ("stackoverflow",) else "Stack Overflow",
                        "metrics": {"upvotes": it.get("score"), "comments": None,
                                    "views": it.get("view_count"), "likes": None,
                                    "answers": it.get("answer_count")},
                    }, cluster, label)
                    n += 1
                if d.get("backoff"):
                    time.sleep(int(d["backoff"]) + 1)
                if not d.get("has_more"):
                    break
                page += 1
            if err:
                self._record("stackexchange", cluster, label, endpoint, "error", n, error=err)
            else:
                self._record("stackexchange", cluster, label, endpoint, "ok", n)

    # ---------- instagram ----------
    GRAPH = "https://graph.facebook.com/v21.0"

    def _ig_get(self, path: str, params: dict) -> dict:
        token = os.environ.get("INSTAGRAM_ACCESS_TOKEN", "proxy-injected")
        q = urllib.parse.urlencode(params)
        return self._json(f"{self.GRAPH}{path}?{q}", headers={"Authorization": f"Bearer {token}"})

    def _ig_user(self) -> str | None:
        if hasattr(self, "_ig_user_id"):
            return self._ig_user_id
        self._ig_user_id, self._ig_error = os.environ.get("INSTAGRAM_USER_ID"), None
        if not self._ig_user_id:
            try:
                d = self._ig_get("/me/accounts", {"fields": "name,instagram_business_account"})
                ids = [a["instagram_business_account"]["id"] for a in d.get("data", [])
                       if a.get("instagram_business_account")]
                self._ig_user_id = ids[0] if ids else None
                if not ids:
                    self._ig_error = "no Instagram Business account linked to the token's Facebook Pages"
            except RuntimeError as e:
                self._ig_error = str(e)
        return self._ig_user_id

    def instagram(self, cluster: str, spec: dict):
        for tag in spec.get("instagram_hashtags", []):
            endpoint = f"{self.GRAPH}/ig_hashtag_search?q={tag}"
            uid = self._ig_user()
            if not uid:
                self._record("instagram", cluster, f"#{tag}", endpoint, "error", error=self._ig_error)
                continue
            try:
                hid = self._ig_get("/ig_hashtag_search", {"user_id": uid, "q": tag})["data"][0]["id"]
            except (RuntimeError, KeyError, IndexError) as e:
                self._record("instagram", cluster, f"#{tag}", endpoint, "error", error=str(e))
                continue
            fields = "id,caption,media_type,permalink,timestamp,like_count,comments_count"
            for edge in ("top_media", "recent_media"):
                ep = f"{self.GRAPH}/{hid}/{edge} (#{tag})"
                try:
                    d = self._ig_get(f"/{hid}/{edge}", {"user_id": uid, "fields": fields, "limit": 50})
                except RuntimeError as e:
                    self._record("instagram", cluster, f"#{tag} {edge}", ep, "error", error=str(e))
                    continue
                n = 0
                for m in d.get("data", []):
                    if not m.get("timestamp") or not m.get("permalink"):
                        continue
                    created = datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z").astimezone(timezone.utc)
                    if not self._in_window(created):
                        continue
                    caption = (m.get("caption") or "").strip()
                    first = caption.splitlines()[0] if caption else ""
                    self._add({
                        "uid": f"instagram:{m['id']}",
                        "source": "instagram",
                        "title": (first[:140] + ("…" if len(first) > 140 else "")) or "(no caption)",
                        "text": caption[:500],
                        "url": m["permalink"],
                        "external_url": None,
                        "published_at": iso(created),
                        "author": None,
                        "community": f"#{tag}",
                        "metrics": {"upvotes": None, "comments": m.get("comments_count"),
                                    "views": None, "likes": m.get("like_count")},
                    }, cluster, f"#{tag} {edge}")
                    n += 1
                self._record("instagram", cluster, f"#{tag} {edge}", ep, "ok", n)

    def run(self, sources: list[str]):
        for cluster, spec in self.cfg["clusters"].items():
            for s in sources:
                if s != "research":
                    getattr(self, s)(cluster, spec)
        if "research" in sources:
            self.research()  # one pass: research feeds are not split by cluster


def main(argv: list[str]) -> int:
    # instagram: opt-in (`python3 fetch.py instagram`)
    sources = argv[1:] or ["hn", "youtube", "gnews", "gnews_au", "stackexchange", "research"]
    cfg = json.loads((HERE / "config.json").read_text())
    f = Fetcher(cfg)
    f.run(sources)
    RAW.mkdir(parents=True, exist_ok=True)
    items = sorted(f.items.values(), key=lambda x: x["published_at"], reverse=True)
    (RAW / "items.json").write_text(json.dumps(
        {"fetched_at": iso(f.started), "window_start": iso(f.since), "items": items}, indent=1))
    (RAW / "fetch_log.json").write_text(json.dumps(f.log, indent=1))
    by = {}
    for row in f.log:
        s = by.setdefault(row["source"], [0, 0, 0])
        s[0 if row["status"] == "ok" else 1] += 1
        s[2] += row["items"]
    for s, (ok, err, n) in by.items():
        print(f"{s:8s} requests ok={ok} error={err} items={n}")
    print(f"unique items: {len(items)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
