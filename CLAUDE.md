# CLAUDE.md

This repo is a copywriting workspace for Flow Digital. It holds finished copy,
reusable review templates and an Instagram skill pack. There is no app to build
or test here: the work is writing, reviewing and polishing copy.

## Layout

- `blog/` holds long-form blog drafts as Markdown, one file per post, named by
  URL slug (for example `blog/human-skills-ai-cant-replace.md`). Each post
  opens with an HTML comment carrying the SEO / GEO metadata (title tag, meta
  description, slug, queries, byline, schema) and ends with editor's notes:
  rubric scores, what's most needed, fact-check notes, image and alt text
  suggestions. Keep that shape for new posts.
- `templates/copy-review-template.md` is the standard structure for reviewing
  any piece of copy (carousels, reels, ads, landing pages, emails, decks).
  Verdict first, cite exact locations, quote the source exactly, label your own
  suggestions as recommendations, never invent data. Use it whenever someone
  asks for a copy review or revision notes.
- `.claude/instagram/voice.md` is the voice profile for **Monolit Labs**, the
  brand the Instagram work is written for. `voice.template.md` beside it is the
  blank version for setting up a new voice.
- `.claude/skills/ig-*` is the Instagram skill pack: `ig-audit`, `ig-caption`,
  `ig-carousel`, `ig-comment`, `ig-dm`, `ig-human`, `ig-plan`, `ig-profile`,
  `ig-reel`, `ig-reply`, `ig-repurpose`, `ig-story`, `ig-viral`. Some ship
  Python helpers (`ig-human/humanize.py` and `detect.py`, `ig-reel/hookscore.py`
  and `beats.py`, `ig-caption/caption.py`, `ig-viral/swipe.py`). Run them
  rather than eyeballing the result.

The ig-* skills look for the voice file at `~/.claude/instagram/voice.md`. In a
cloud session that path does not exist, so read `.claude/instagram/voice.md`
from this repo instead, or copy it to the home path first.

## Clients and brands

Only two brands appear in this repo: Flow Digital (the blog) and Monolit Labs
(the Instagram voice). Do not invent clients, results, numbers or quotes. Where
a fact is missing, leave a visible placeholder such as `[CONFIRM: ...]` or
`{{your number}}` and say so. Respect the TODO and (inferred) markers in
`voice.md`: an inferred line is a guess to confirm, and a TODO is unanswered.

## Voice

- Direct and human. Write like a person who knows the subject explaining it to
  someone busy. Plain verbs, concrete examples, short sentences.
- No AI-sounding phrasing. No "delve", "leverage", "seamless", "robust",
  "in today's fast-paced world", "stop scrolling" and the rest of the list in
  `.claude/skills/ig-human/slop.json`.
- **No em dashes.** Use a comma, a full stop, a colon or brackets instead.
- Never present a guess as a fact. Attribute claims and stats to their source,
  and flag anything you could not confirm.
- Blog copy for Flow Digital uses British English.
- Monolit Labs copy follows `voice.md`: calm, teacher register, no emoji, one
  ask per caption, three hashtags including #MonolitLabs, brand written as
  "Monolit Labs" (MONOLIT LABS on screen), never "Monolit".

Before any draft is shown or committed, run it through `ig-human`:

```bash
python3 .claude/skills/ig-human/humanize.py draft.txt --report
python3 .claude/skills/ig-human/detect.py draft.txt
```

## Finishing work

When a piece of copy is finished, commit it and push it. Do not leave finished
work only in the chat or in an uncommitted file. Put it in the folder it
belongs to (`blog/`, `templates/`, or alongside the skill it changes), use a
short commit message that says what the copy is (for example "Add blog draft:
4 human skills AI can't replace"), and push the branch.
