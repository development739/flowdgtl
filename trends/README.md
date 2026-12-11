# Niche trends pipeline

Tracks public posts on **AI news, SaaS, AI at work and business automation** over the last 7, 14 and 30 days.
It ranks topics and recurring questions, then feeds a dashboard. Every row links to its source post, with its date.
A metric a source doesn't return is stored as null and shown as missing, never as zero.

```bash
python3 fetch.py            # all sources; or e.g. `python3 fetch.py hn gnews`
python3 analyze.py
python3 attach_suggestions.py   # after updating suggestions.json for the new run
python3 export_dashboard.py     # packages data/dash/*.json for the dashboard
python3 -m unittest discover tests
```

Dashboard page: `dashboard/index.html`. Its data files are uploaded from `data/dash/`.

Outputs go to `data/raw/` (posts + request log) and `data/out/` (dashboard rows). Both are git-ignored.
Sources, subreddits and search queries live in `config.json`.

## Sources

| Source | Access | Ranking metric | Notes |
|---|---|---|---|
| Reddit (removed from default run) | Official API, app-only OAuth | upvotes (+ comments) | Needs a Reddit app's client ID/secret. Hosts: `www.reddit.com`, `oauth.reddit.com` |
| Hacker News | Official Algolia API | points (+ comments) | No key. Host: `hn.algolia.com` |
| YouTube | Data API v3 | views (+ likes, comments) | Needs an API key. Likes or comments hidden by the creator are marked missing |
| Google News | RSS search feed | none | Headlines and dates only: engagement is missing for every item |
| Stack Exchange | Official API 2.3 | views (+ votes) | No key needed (~300 requests/day). Every post counts as a question. Low volume on some sites |
| Instagram (opt-in) | Instagram Graph API hashtag search | likes (+ comments) | Not in the default run. Needs a Meta access token with Instagram Public Content Access (app review). Run with `python3 fetch.py instagram`. Hashtags in `config.json` are hand-picked, not measured |

Credentials: in a Claude Code cloud session, the network proxy injects the saved secrets. To run locally, set
`REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET` and `YOUTUBE_API_KEY`.

## Scoring

The full method is in the docstring at the top of `analyze.py`. In short, for each window:

```
score = 100 × (0.40 × mentions/max + 0.30 × engagement/max + 0.15 × source breadth + 0.15 × momentum)
```

- **Engagement** is each post's percentile within its own source, so 500 Reddit upvotes and 50k YouTube views are comparable.
- **Momentum** compares the newer half of the window with the older half.
- Each topic shows its score parts and the share of its posts that had a metric (`metric_coverage`).

## Questions, hooks and carousel angles

**Questions** are Reddit and HN titles phrased as questions, grouped when they ask the same thing.

**Hooks and carousel angles** are written by Claude after reading each run's output, and labelled as suggestions.
Each one cites the topic or question and the posts behind it.
