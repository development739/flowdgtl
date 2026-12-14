# GEO Content Quality & E-E-A-T Analysis: Draft v2
**Article:** "AI Paradox: More than 8 in 10 Firms Still See No Productivity Gain From AI…" (monolitlabs.ai/articles, unpublished)
**File:** GEO_Article_Drafts_2026_-_02.md · **Date:** 2026-12-14
**Method:** `/geo-content` with 3 sub-agents (E-E-A-T scoring, AI citability, fact-check of every new claim against its linked source). Scores come from the rubric applied to the draft text and the live monolitlabs.ai pages. Nothing was assumed.

## Content Score: 51/100 (Below Average)

## Result vs baseline (v1)
| Measure | v1 (baseline) | v2 | Change | Passed? |
|---|---|---|---|---|
| **E-E-A-T content score** | 34 | **51** | +17 | ✅ Yes |
| **AI citability** | 68 | **72** | +4 | ✅ Yes |
| Citability, raw script average | ~57 | 57.1 | 0 | n/a (the script undercounts tables and lists) |
| Fact-check, claims verified | ~85% of 23 | 10 of 29 fully verified, **6 wrong**, 7 partly, 6 unverifiable | Worse | ❌ Must fix before publishing |

**v2 passes the baseline on both scores.** It is still in the "Below Average" band (40–54) because the facts are not yet accurate (0/4 on accuracy), and because the article has no first-hand Monolit Labs case and no outside recognition.

## E-E-A-T Breakdown
| Dimension | v1 | v2 | Key Finding |
|---|---|---|---|
| Experience | 7/25 | 10/25 | Still no real Monolit Labs case or data. "Our latest research in mid of October 2026" is claimed but never shown. |
| Expertise | 14/25 | 21/25 | Byline, author page with Person schema and peer-reviewed sources. Missing: Shahab's PhD institution, and how the "five gaps" were derived. |
| Authoritativeness | 1/25 | 1/25 | No press coverage, awards, speaking or inbound citations. There is a Wikidata entry but no Wikipedia page. |
| Trustworthiness | 12/25 | 19/25 | Disclosure, editorial charter and contact details are all present. Accuracy scored **0/4**: certificate claim, wrong links, misreported studies. |

## Topical Authority Modifier: +0 (Emerging)
About 5–8 of the 12 articles on /articles are about AI adoption. There is no cluster or pillar page.

## Pages Analyzed
| Page | Word Count | Readability | Heading Structure | Citability Rating |
|---|---|---|---|---|
| Draft v2 (.md) | ~4,650 including tables | Flesch ~39 (college level; average sentence 21 words) | Warn: 25-word H1; "Key takeaways" is an H3 with no H2 above it (skipped level); all headings wrapped in bold | High (72) |

## What v2 fixed from v1
- ✅ **Byline and author page:** Shahab Hosseini, linked, with Person schema.
- ✅ **Headline and data:** the title now says "8 in 10", which matches 83%, and the Quick Answer separates the two survey waves.
- ✅ **Disclosure:** the commercial disclosure and a "Who it is not for" section are added.
- ✅ **Placeholders:** all `[CONFIRM]` placeholders are replaced with real program details.
- ✅ **Sources:** stronger research base, including Nature Human Behaviour, AEJ: Macro, Science, Management Science and Organization Science.
- ❌ **First-hand experience:** still missing. This is the biggest point gap left.
- ❌ **New errors:** v2 introduced new typos, bad links and misreported studies (listed below).

---

## MUST FIX before publishing (accuracy)

### A. Claims that contradict their source (6 wrong)
| Line | Draft says | Source actually says | Rewrite |
|---|---|---|---|
| 18, 68 | Human–AI gains appeared "only when tasks were split", in "workflows built around clearly separated roles" (Vaccaro 2024) | Division of labour was **not significant** (only 3 experiments, g = 0.22, P = 0.494). Gains appeared when humans outperformed the AI alone, and on content-creation tasks. | "Gains appeared mainly on content-creation tasks and where people already outperformed the AI alone." |
| 34, 107 | Gartner: "survey of 1,865 employees found 77% of board members… only 3% beat cost targets" | The employee survey had "more than 1,800" respondents. The board figure ("three-quarters") comes from a **separate** Gartner report. "97% incapable of cutting expenses solely through productivity measures" is not the same as "3% beat targets". | "Gartner found three-quarters of board members expect AI to cut costs, yet 97% of organisations cannot cut expenses through productivity gains alone. A separate Gartner survey of more than 1,800 employees found only 21% of time saved went into more innovative work." |
| 103 | KPMG / UT Austin: "field study of 523 early-career professionals"; habits "planning, monitoring, integrating" | 1.4M interactions from **2,597 users** over 8 months in back-office operations. The habits named are **problem framing, supervising AI, and iterating**. | "…analysed 1.4 million AI interactions from 2,597 back-office employees over eight months. The strongest results came from three teachable habits: framing the problem, supervising AI output, and iterating." |
| 135 | Klarna "disputes calling it a 'reversal' and still runs AI as its main channel" | The linked source says Klarna "reversed course", moved to a hybrid model and resumed hiring. No dispute, no "main channel". | "Klarna moved to a hybrid model, with AI handling routine chats and humans handling complex cases." |
| 28 | Link `http://v` on "averaging" | Broken link | Link to https://ideas.repec.org/p/nbr/nberwo/34836.html |
| 158 | "capability frontier" links to the Nature Human Behaviour paper | That idea comes from Dell'Acqua et al. | Link to https://doi.org/10.1287/orsc.2025.21838 |

### B. Contradicts your own website
- **Line 183:** "participants receive a Monolit Labs certificate of completion". The live program page says: *"The program awards no certificate, from us or from Anthropic, OpenAI or Google."* Pick one and make both match. Suggested: "Participants leave with a working workflow and a measured baseline, not a certificate."

### C. Probably misattributed quote
- **Line 76:** Shahab Hosseini is quoted as saying "Organisations generate more value when they redesign work, strengthen skills and systems, and invest in the circumstance of the technology." This is almost word for word PwC Australia chief economist **Amy Lomas**'s quote from v1 ("…invest around the technology"), and "circumstance" looks like a garbled word. Either attribute it to Amy Lomas (PwC) or replace it with something Shahab actually said. Misattributing a quote is a serious trust risk.

### D. Partly accurate, so tighten the wording
| Line | Issue | Fix |
|---|---|---|
| 9 | Wave 1 "led by researchers at the Bank of England, Atlanta Fed, and Stanford" | The survey was run by four teams: Atlanta Fed, Bank of England, Deutsche Bundesbank and Macquarie University. Say "central bank and academic researchers" or list all four. |
| 26, 48 | "October 2026 revision" | No revision date found. Say "the revised NBER paper (Summer 2026 survey)". |
| 33, 72 | Baslandze: "CFO survey of 734 senior financial executives", 1.67% / 2.10% | The paper says 734 **executives**. The 1.67% / 2.10% figures were not found. The paper credits gains to "innovation- and demand-oriented channels". Say "executives" and check the 1.67% / 2.10% figures in the paper. |
| 32 | Humlum & Vestergaard: 25,000 workers / 7,000 workplaces / 3% / 80% / training | The current abstract confirms only the null effect on earnings and hours. Check the figures against the exact paper version, and source the training claim to PNAS instead. |
| 50 | Acemoglu "~1.1% GDP boost" | The abstract gives TFP of "no more than 0.66%" and no GDP figure. Cite the TFP figure, or check the GDP number in the paper. |
| 74 | Microsoft Frontier: "Directions on Microsoft note it is unclear…" | Neither linked article mentions Directions on Microsoft. Remove the claim or cite its real source. |
| 118 | Jagged frontier: "19 percentage points" | The Organization Science abstract says "19% less likely". Use the paper's wording, or cite the 2023 working paper, which also covers the 43% / 17% and Centaurs/Cyborgs details. |
| 124 | Otis et al.: β = −0.08 SD, p = 0.01 | Versions differ, and it is now published in *Management Science* (2026). Cite one version consistently. |
| 92 | Cui et al.: "30–40% never tried" | Not in the abstract. Confirm it in the paper. |

### E. Still unverifiable, so check against the original PDFs
- **83% "no impact" and 8%→15% positive (NBER wave 2):** this is the headline number. It is not in the abstract and the full text was blocked. Confirm it against the NBER PDF, otherwise soften the title.
- **McKinsey figures:** "nearly three-quarters vs one-quarter" redesigned workflows, and 1,719 respondents / 97 countries / 89% use AI.

---

## Content Quality Issues (typos, grammar, formatting)
| Line | Text | Fix |
|---|---|---|
| 11 | "freex time" | "freed time" |
| 19 | "[Paul](…) A. David" | Put the whole name inside the link: "[Paul A. David](…)" |
| 56 | "Did you know in 1990 a Economic historian … he described what's going on today AI hype." | "Economic historian Paul A. David showed in *The American Economic Review* (1990) that electrification barely raised factory productivity until the 1920s, because owners swapped steam engines for dynamos but kept the old layout." |
| 62 | "DR. Pouya Ataei" | "Dr Pouya Ataei" (and use the same quote-mark style as line 76) |
| 70 | "McKinsey 2026 survey survey data points showed the same way" | "In the McKinsey 2026 survey, roughly 6% of firms…" |
| 72 | "founds" | "found" |
| 76 | "Director of Products & Operations Monolit Labs" | "Director of Products & Ops, Monolit Labs" (match the byline) |
| 80 | "We compile into these five key issues based on our latest research in mid of October 2026:" | Either show the research ("We reviewed N discovery calls from Aug–Oct 2026; X had no baseline") or cut it: "Five gaps stall enterprise AI adoption:" |
| 154 | "in order, we starting with … Here you can list below:" | "These eight steps close the five gaps in order, from problem selection to cost control." |
| 38, 237 | Empty `>` blockquotes | Delete them |
| 15 | "Key takeaways" is an H3 directly under the H1 | Make it an H2 |
| 1 | H1 is about 25 words long and ends in a tab | Keep the H1 under about 12 words, e.g. "8 in 10 Firms See No AI Productivity Gain: What to Do in 2027". Put the longer version in the dek. |
| All | Headings wrapped in `**…**`; Google Docs escapes (`\+`, `1\.`, `\#`, `\$`) | Remove before publishing |
| 183 | "AI Consultation" link points to /packages/ai-enablement-program | Point it to /packages/ai-operations-consultation |
| 169, 231 | UTM tags (`utm_medium=social`) on internal links | Remove them. They overwrite the visitor's real traffic source in analytics. |
| 5 | Lede says "A central bank survey" | Match the Quick Answer: "A survey by central bank and academic researchers…" |

## AI Content Concerns
- **Leftover AI-assisted drafting:** "Did you know…", "Here you can list below", "We compile into…".
- **Unsupported claim:** "our latest research" is asserted but not shown.
- **Uncited quotes:** both quotes have no source. Pouya's electricity line echoes a widely used analogy (fine as opinion, but it's not original insight).

## Freshness Assessment
| Page | Published | Last Updated | Status |
|---|---|---|---|
| Draft v2 | 14 Dec 2026 | 14 Dec 2026 | Current. Add `datePublished` and `dateModified` to the schema, and plan a refresh in Q2 2027 when NBER/McKinsey publish new data. |

## Citability Assessment (72/100)
**Raw scores by section:**
- Quick Answer block 69
- Why no AI ROI? 79
- What is the paradox? 72
- Electricity 51
- Fix the workflow 51
- Five gaps 39
- Training 62
- Baseline 60
- Which option 52
- 2027 plan 46
- Programme 57
- Self-check 40
- FAQ 64

### Most Citable Passages
1. **Quick Answer.** "Most organisations still see no company-wide productivity gain from AI…" It gives two dated survey waves with named sources.
2. **Definition.** "The AI productivity paradox is the gap between heavy AI adoption and…"
3. **Danish payroll study.** "Linking two large surveys to Danish payroll records…" Verify the figures first (see D).
4. **Baslandze et al.** The perceived vs implied gain contrast. Verify 1.67% / 2.10% first.
5. **Jagged frontier.** "Inside the frontier: … 12.2% more tasks, 25.1% faster…"

### Weakest Passages, with rewrites
- **Five gaps opener (39):** see line 80 above.
- **2027 plan opener (46):** "A 2027 AI action plan has eight steps: name three problems, set a baseline, redesign one workflow, train on live work, approve a tool, assign freed time, budget for the J-curve, cap running costs."
- **Takeaway 4** mixes two studies ("12% to 26%"). State each separately: "12.2% more tasks for consultants (Organization Science); 26% more for developers (Management Science)."
- **FAQ 5** is a sentence fragment. Start it with "A 2027 AI strategy should include…". FAQs 1 and 2 open with a pronoun; open with the subject instead.
- **Quick Answer paragraph 1** is about 75 words. Trim it to 40–60 for Google AI Overviews.

### Headings to rename (for AI search queries)
- "Fix the workflow before judging the tool" → **"Why does adding AI to existing workflows fail?"**
- "Test AI against a baseline before scaling it" → **"How do you measure AI ROI against a baseline?"**
- "Which option closes the AI payoff gap fastest?" → **"What is the fastest way to get ROI from AI?"**
- "Why electricity took decades to pay off" → **"What can electricity teach us about AI productivity?"**
- "Check your AI payoff gap" → **"AI readiness self-assessment for 2027"**

## Improvement Recommendations
### Quick Wins (expected score gain)
1. **Fix sections A–C** (wrong claims, certificate line, misattributed quote, links). Accuracy goes from 0/4 to 2/4, then 4/4 once section E is confirmed. **+2 to +4**
2. **Fix the typos and formatting** in the table above. This raises citability and reader trust.
3. **Rename the five headings** to question form. **+3 to +5 citability**

### Author/E-E-A-T Improvements (biggest gains)
1. **Add one real, anonymised Monolit Labs cohort case** with baseline numbers, the result, what failed, and a screenshot. **Up to +13 Experience.** This also brings the piece in line with your own editorial charter ("Each piece comes out of a real project"). Example: "In an October 2026 cohort of 24 finance and operations staff at a Jakarta distributor, month-end close took 6.5 days before week one and 5 days by week six. Two drafted workflows failed our control test and were dropped." *(Use your real numbers. This is only a template.)*
2. **Publish the method behind "our October 2026 research",** or cut the claim. **+4**
3. **Make Dr Pouya Ataei a named reviewer** citing his peer-reviewed work, and add Shahab's PhD institution. **+4**
4. **Link verified reviews** (Google Business Profile or Clutch). **+2**

Fixes 1–4 plus the quick wins should take the E-E-A-T score to roughly **74 (Good)**. This is an estimate: re-run the check after the edits to measure the actual score.

### Content Gaps (topical authority)
- Publish 3–5 linked articles: AI baselines and control tests, shadow AI governance, AI training design, and measuring AI ROI.
- Interlink them as a cluster. That moves the modifier from +0 to +5.

---
*Limitations:*
- *Seven publisher sites blocked automated access* (NBER, PwC, Wiley, AOM, INFORMS, OUP, McKinsey). *Those claims were checked against abstracts, Crossref records and web search, so findings marked "Unverifiable" or "Partly" need checking against the full papers.*
- *Scores are rubric judgments and can vary by about 5 points between runs.*
