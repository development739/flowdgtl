# GEO Audit Report: Monolit Labs, "What is Sovereign AI for Your Business in the Future?"

**Audit Date:** 2026-12-12
**URL:** https://monolitlabs.ai/articles/what-is-sovereign-ai-for-your-business-in-the-future
**Business Type:** Agency/Services (the audited page is a Publisher-style article)
**Pages Analyzed:** 1 article in depth, plus the site files robots.txt, sitemap.xml, llms.txt, llms-full.txt and the homepage

---

## Executive Summary

**Overall GEO Score: 71/100 (Fair, close to Good)**

The technical and structured-data side of this page is very strong: AI crawlers can read it, it has llms.txt files, complete schema markup and a named author with credentials. The weak points are the brand itself (the company is young and few outside sources mention it), a few statistics that are stated without a source, and passages that are hard for an AI to quote on their own because they are long or run into the text around them.

### Score Breakdown

| Category | Score | Weight | Weighted Score |
|---|---|---|---|
| AI Citability | 70/100 | 25% | 17.5 |
| Brand Authority | 40/100 | 20% | 8.0 |
| Content E-E-A-T | 75/100 | 20% | 15.0 |
| Technical GEO | 92/100 | 15% | 13.8 |
| Schema & Structured Data | 92/100 | 10% | 9.2 |
| Platform Optimization | 70/100 | 10% | 7.0 |
| **Overall GEO Score** | | | **71/100** |

---

## Critical Issues
None found.

## High Priority Issues
None found. AI crawlers are allowed, llms.txt is present, schema is present, the author is named, and the page is fully rendered on the server.

## Medium Priority Issues
1. **Statistics without a source link.** "Gartner forecasts $110.6 billion on sovereign cloud infrastructure in 2027" has no link to a Gartner source anywhere on the page. "Industry forecasts warn… $40 billion in government technology procurement" does not say who made the forecast. AI systems prefer to cite figures they can trace back to a source. **Fix:** link the Gartner press release and name the source of the $40B figure (it appears to be the Forrester 2027 predictions, which the page links elsewhere).
2. **Passages are hard to lift out and quote.** The bundled scorer gave the page an average of **47.8/100** across 14 content blocks, and only 1 block was in the ideal length range of 134 to 167 words. Many sections are short fragments or run into the next point. **Fix:** under each H2, start with a self-contained answer of about 40 to 60 words, then the detail.
3. **Weak brand presence outside the site.** The company was founded in 2026. It has a Wikidata entry, LinkedIn, Instagram, Facebook and Google Maps, but no Wikipedia page, and I found no evidence of Reddit or YouTube presence (not checked in depth).

## Low Priority Issues
1. The `og:image:alt` text is generic ("Monolit Labs article"). Use the article title instead.
2. The H1 uses odd capitalisation ("For Your Business in The Future"), and the title tag differs from the H1 ("…Business Future"). Make them match.
3. Some H2s are written in all caps ("STILL ASKED AFTER READING.", "FROM READING TO A SYSTEM."). As headings they say nothing about the topic. Use descriptive text, for example "Sovereign AI FAQ".
4. The Content-Security-Policy header is only in report-only mode. It is not enforced yet.
5. There is no `speakable` property in the schema. Optional, but useful for voice and AI assistants.

---

## Category Deep Dives

### AI Citability (70/100)
- **Good:** a clear definition sits right under "What is Sovereign AI?" ("Sovereign AI is the ability to build, deploy, and govern…"). There is a Key Takeaways box, a numbered framework ("four pillars"), a 5-question FAQ, and specific dates and figures.
- **Weak:** the bakery metaphor and the opinion paragraphs are hard to quote. The heuristic scorer marks most blocks below 50.
- **Example rewrite**, in the style of the existing data-residency section: *"Data residency only fixes where servers sit. Sovereign AI also controls three other things: what the vendor learns from your usage, which country's law can reach your data, and who can switch the service off."*

### Brand Authority (40/100)
- **Present:** Wikidata (Q141037477), LinkedIn company page, Instagram, Facebook, Google Maps, and an llms.txt section that tells AIs how to tell the brand apart from similarly named companies (a good tactic).
- **Missing:** a Wikipedia page, Reddit discussion, YouTube channel, and coverage by outside press. This is the biggest thing holding the score back, and it takes time to build.

### Content E-E-A-T (75/100)
- Author Shahab Hosseini, PhD, Director of Products & Ops, with a team page, a LinkedIn link and Person schema.
- About 2,555 words, 9-minute read, published 2026-11-30 and modified 2026-12-10 (fresh).
- 25 or more outbound links to strong sources: Forrester, IBM, Cornell LII (18 U.S.C. 2713), WilmerHale, NVIDIA, Mistral, OpenAI, the Australian government.
- Points lost for the unsourced figures (see the medium-priority issues) and because there is little first-hand experience (no client example or case data).

### Technical GEO (92/100)
- robots.txt is `Allow: /` for all crawlers (only `/api/` is blocked), so GPTBot, ClaudeBot and PerplexityBot all have access.
- llms.txt (9.6 KB) and llms-full.txt (33 KB) are both present and detailed.
- The page is fully rendered on the server (about 178 KB of HTML), so AI crawlers can read it without running scripts.
- Time to first byte is 0.32 s, served through CloudFront.
- Security headers in place: HSTS, X-Frame-Options DENY, nosniff.
- Canonical tag is correct, robots meta is `index, follow, max-snippet:-1`.

### Schema & Structured Data (92/100)
- A linked graph with WebSite, Organization (legal name, NIB company ID, address, sameAs, logo), BlogPosting (author Person, dates, wordCount, abstract, image), WebPage, FAQPage (5 questions) and BreadcrumbList.
- Missing opportunities: `speakable`, and a `citation` property on BlogPosting pointing to the key sources.

### Platform Optimization (70/100)
- **Google AI Overviews:** well set up with FAQ schema, a definition and takeaways.
- **ChatGPT and Perplexity:** they reward the outbound citations and fresh dates, but are held back by the weak brand presence outside the site.
- **Bing Copilot:** the LinkedIn presence helps.
- **Gemini:** a Google Business Profile exists (Maps CID), which helps.

---

## Quick Wins (Implement This Week)
1. Link the Gartner $110.6B source and name the source of the $40B forecast.
2. Add a 40 to 60 word answer paragraph at the top of each H2 section.
3. Make the H1 and title tag match, and fix the capitalisation.
4. Rename the all-caps H2s to descriptive, keyword-bearing headings.
5. Use the article title as the `og:image:alt` text.

## 30-Day Action Plan

### Week 1: Content fixes
- [ ] Add the missing source links and the answer-first paragraphs
- [ ] Fix the headings and image alt text

### Week 2: Schema extras
- [ ] Add `speakable` and `citation` to the BlogPosting schema
- [ ] Switch the CSP header from report-only to enforced

### Week 3: Brand signals
- [ ] Join relevant Reddit threads (r/LocalLLaMA, r/sysadmin, r/indonesia) as genuine participation
- [ ] Turn the "four pillars" framework into a short YouTube or LinkedIn video

### Week 4: Authority
- [ ] Pitch the article's angle to Southeast Asian tech press (e.g. Tech in Asia, DailySocial)
- [ ] Add one first-hand client example (anonymised) to the article

---

## Appendix: Pages Analyzed

| URL | Title | GEO Issues |
|---|---|---|
| /articles/what-is-sovereign-ai-for-your-business-in-the-future | What is Sovereign AI for Your Business Future \| Monolit Labs | 8 (3 medium, 5 low) |
| /robots.txt | n/a | 0 |
| /llms.txt, /llms-full.txt | n/a | 0 |
| /sitemap.xml | 60+ URLs, English and Indonesian versions | 0 |
