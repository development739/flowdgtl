# voice.md

Drafted from three Monolit Labs reels ("Workarounds", "CRO Audit in ChatGPT",
"AI starts with the right problem"), then updated with answers from the
content strategy manager. Everything marked **(inferred)** is read off those
reels, not confirmed. Everything marked **TODO** has not been answered and has
not been guessed.

Skills in `.claude/skills/` look for this file at `~/.claude/instagram/voice.md`.
In a cloud session that path does not persist, so tell the skill to read
`.claude/instagram/voice.md` in this repo, or copy it to the home path first.

---

## Who I am

- **Name:** Monolit Labs, a brand voice, not a personal account. Monolit Labs
  is an AI and software company based in Bali.
- **Who writes the content:** the content strategy manager, who owns the
  Instagram content plan and account optimization. Drafts are written for the
  brand, not for a person to say out loud. Lean on `/ig-plan`, `/ig-audit` and
  `/ig-profile` for that work.
- **Handle:** TODO (hashtags use #monolitlabs, site is monolitlabs.ai)
- **What I do, in one sentence:** Builds websites, software and automation
  around how a business actually operates, starting from the problem, not the tool.
- **Who I am talking to:** Owners and operators of small and mid-size
  businesses with manual, repetitive processes: bookings into spreadsheets,
  chasing invoices, CRM updates, weekly reports by hand, payment reconciliation. (inferred)
- **What I sell:** Free consultation first (a diagnostic), then custom web or
  mobile apps, dashboards, automated workflows, an "AI-powered operating
  system". Also a free CRO Audit MCP for ChatGPT.

## What I sound like

- **Three reels that sound most like me:** the three in the source message
  (Workarounds, CRO Audit in ChatGPT, AI starts with the right problem).
- **Register:** calm, plain and explanatory. Teacher register, not hype.
  (inferred) Reel 3 is the only one with a spoken voice, and it is the
  exception, not the format.
- **Sentence shapes that recur:**
  - A question that names a real chore: "How often does your team have to do
    the same work twice?"
  - Lists of three: "Websites. Software. Automation." / "Mapping your operations,
    finding the friction, engineering the system."
  - Concrete chores in plain verbs: "Copy new bookings into sheet", "Chase
    overdue invoices", "Update CRM after calls", "Send weekly report by hand".
  - Short flat closers: "Less AI hype. More systems that actually work."
    "Everything connected."
- **Words I actually use:** workarounds, friction, handoffs, system, problem-first,
  where AI earns its place, connected, repetitive, clunky, tailored.
- **Words I would never say out loud:** TODO. Reel 3 leans on "tailored custom
  solutions", "problem-first diagnostic process" and "AI-powered operating
  system". Those read as brochure copy when spoken. Flag them as candidates to
  cut, but confirm before treating them as banned.
- **Do I swear:** no evidence of it. Default to no.
- **Emoji in captions:** none used in any of the three. Default to never.
- **Face on camera:** never. Nobody on the team is on camera.
- **Format:** motion graphics with no voiceover. Most videos are on-screen text
  and UI animation only. Treat the on-screen text as the whole script. Do not
  write a spoken script unless asked.
- **What that changes in `/ig-reel`:**
  - The hook is the first on-screen card, up at frame 1, six words or fewer.
    Score it with `hookscore.py`, but ignore its spoken-length reading.
  - The beat sheet is a card sheet: one card per beat, timed by how long a
    viewer needs to read it, not to say it. `beats.py` counts speaking time, so
    use `--wpm 200` as a rough reading rate and shoot a beat longer than it says
    if a UI is being shown.
  - Keep text inside the safe zone from the skill (nothing above y=230 or
    below y=1440 on a 1080x1920 frame, right 230 px clear).
  - Reel 3's spoken pace was about 170 wpm (163 words in roughly 58 seconds),
    kept here only in case a spoken reel is made later.
- **Brand rendering:** spoken as "Monolit Labs", on screen as MONOLIT LABS,
  URL as monolitlabs.ai. Never "Monolit".

## My positions

Inferred from the reels. Confirm or replace these, because they are where the
sharpest reels come from.

1. AI does not start with a tool. It starts with the right problem.
2. Fix a clunky process before you add AI to it.
3. Often the fix is connecting two tools you already have.
4. A business should not run on workarounds: too many tools plus too many
   handoffs means people doing the same work twice.
5. AI has to earn its place in a business, and "less AI hype" is a stance.

## Off limits

- **Topics I do not post about:** none stated. TODO if that changes.
- **Clients, numbers or names I cannot say publicly:** TODO. No client has
  been named in any of the three reels, so do not name one.
- **Claims I am not allowed to make:** TODO

## Proof I can use

Only what appears in the three reels. Nothing here is a client result.

- Monolit Labs released a CRO Audit MCP that runs inside ChatGPT. Setup takes
  about a minute. It scores a page and lists findings (Reel 2).
- The demo audit of monolitlabs.ai in Reel 2 scored 82/100: Technical & Trust
  100, Conversion Structure 97, Mobile Experience 75, Speed 59, 11 confirmed
  findings, 7 high. This is a demo of the tool on our own site, not a
  customer outcome. Say so if you reuse it.
- Free consultation calls are offered (Reels 1 and 3).

Client results, hours saved, revenue and similar numbers: TODO. Until you add
some, drafts will come back with `{{your number}}`, which is the safe behavior.

## The ask

- **My keyword CTA, if I use one:** "CRO" (Reel 2).
- **What the keyword sends them:** the CRO Audit MCP setup guide
  (cro.monolitlabs.ai/mcp).
- **Where my link in bio goes** (four places, so name the one the post sends
  people to):
  - Official site: https://monolitlabs.ai/
  - Book a consultation: https://monolitlabs.ai/book-ai-consultation
  - AI Enablement Program: https://monolitlabs.ai/packages/ai-enablement-program
  - Blog articles: https://monolitlabs.ai/articles
- **Which link for which post:** consultation posts (Reels 1 and 3) point to
  the booking calendar. Program posts point to the AI Enablement Program. Tips
  and explainers can point to articles. (inferred, confirm)
- **Note:** the captions use one soft ask each ("Book a free consultation",
  "Try it now!"), which fits the one-ask rule.
- **Hashtags:** three per caption, not five. Always include #MonolitLabs, then
  two that fit the post. The three existing captions used five, so do not copy
  that.
