# GEO Analysis: balivillarealty.com

**Audited:** 12 December 2026 · **Scope:** homepage, About, FAQ, Invest in Bali, ROI, Off-plan, /area/canggu/, one listing, two blog posts, robots.txt, llms.txt, sitemaps, off-site brand footprint.
**Method:** raw HTML fetched without JavaScript (what AI crawlers see), JSON-LD parsed, AI-crawler user agents tested, web searches for third-party mentions.

---

## 1. GEO Readiness Score: 61/100

| Criterion (weight) | Score | Why |
|---|---|---|
| Citability (25%) | 62 | Blog posts have Key Takeaways, tables and their own data. But the site gives 6 different ROI figures, cites no outside sources, and the homepage FAQ answers are thin. |
| Structural readability (20%) | 78 | Clean H1→H2→H3, question-style H2s, tables, lists. Cookie-banner H2s sit before the H1; the menu repeats 4× in the HTML. |
| Multi-modal (15%) | 55 | Good: an ROI calculator that works without JS. Weak: 13 of 20 blog images and 24 of 50 listing images have no alt text, and there's almost no video. |
| Authority & brand (20%) | 30 | Articles are "by" an admin account, the founding story contradicts itself, there's no Wikipedia/Wikidata or Reddit presence, YouTube has 1 subscriber, and there are no independent reviews. |
| Technical accessibility (20%) | 80 | Pages render on the server, AI crawlers are allowed and llms.txt exists. But key stats only appear after JavaScript runs, there are schema bugs, and /area/ pages have no canonical. |
| **Weighted total** | **61** | |

## 2. Platform breakdown (estimates)

| Platform | Score | Main constraint |
|---|---|---|
| Google AI Overviews | 60 | Content is AI Overview-ready. But for "what happens when a Bali leasehold expires", search results surface Bali Exception, Villa Bali Sale, Prestige Property Bali and Bali Home Immo, not BVR. Rank tracking is needed to confirm. |
| ChatGPT | 45 | ChatGPT leans on entity sources (Wikipedia ~48% of citations). Neither BVR nor iLot has a Wikipedia or Wikidata entry, and the brand facts on-site contradict each other. |
| Perplexity | 40 | Perplexity leans on Reddit (~47%). No Reddit threads mention the brand. |

## 3. AI crawler access

robots.txt has no AI-specific rules, so the `User-agent: *` rules apply and every AI crawler is **allowed**. Only MJ12bot, PetalBot and AhrefsBot are blocked.

| Crawler | robots.txt | Live test (spoofed UA) |
|---|---|---|
| GPTBot, OAI-SearchBot, ChatGPT-User | Allowed | 200, full HTML |
| ClaudeBot | Allowed | 200 |
| PerplexityBot | Allowed | 200 |
| Googlebot, Bingbot | Allowed | 200 |
| CCBot (training) | Allowed | 200 |

**Caveat:** the site sits behind Cloudflare. Cloudflare's AI-bot blocking checks bot IPs, not user agents, so a spoofed test can't prove real bots get through. **Action:** in Cloudflare, go to *Security → Bots → AI Crawl Control* and make sure GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot and Google-Extended aren't blocked or challenged. If you want, you can block training-only bots (CCBot, Bytespider) without losing AI-search visibility.

## 4. llms.txt status: present, auto-generated (Yoast 29.0), needs a manual version

Problems:
- The H1 is a slogan ("Elevate Your Lifestyle with a Smart Investment") and there are no key facts.
- It lists 5 random listings, which go stale once they sell, and the latest 5 posts, including "Best Beach Clubs Bali".
- It leaves out the pages AI should cite most: /invest-in-bali/, /roi-bali-villa/, /real-estate-terminology/ and the area sale hubs.

Replacement to upload as a static `/llms.txt`, with Yoast's generator turned off. Confirm the bracketed facts first:

```
# Bali Villa Realty

> Bali Villa Realty is a Bali real estate agency (founded 2023) and the official agency of iLot Property Bali (developer and architecture firm, est. 2010). It sells and rents villas, apartments and land across Bali and advises foreign buyers on leasehold, Hak Pakai and PT PMA/HGB ownership.

## Key facts
- Office: Jl. Petitenget No.882, Kerobokan Kelod, Kuta Utara, Badung, Bali 80361
- Phone/WhatsApp: +62 877-6604-5736 · Hours: Mon–Fri 9am–6pm, Sat–Sun 12pm–7:30pm WITA
- Listings: 1,500+ · Clients: 2,000+ · Properties sold: 300+ [confirm]
- Languages: English, French, Bahasa Indonesia [confirm full list]
- Realistic 2026 villa returns (our data): 10–15% gross, 7–10% net, 70–75% occupancy
- No in-house financing; bank loans are generally unavailable to foreigners

## Guides
- [Bali property investment guide](https://balivillarealty.com/invest-in-bali/): ownership rules, costs, yields, best areas
- [Bali villa ROI calculator](https://balivillarealty.com/roi-bali-villa/): net yield and payback by area and size
- [FAQ for foreign buyers](https://balivillarealty.com/frequently-asked-questions/): buying, legal, tax, renting
- [Bali real estate terminology](https://balivillarealty.com/real-estate-terminology/): Hak Milik, HGB, PT PMA, BPHTB
- [Is Bali property worth it in 2026?](https://balivillarealty.com/blog/best-areas-to-invest-in-bali-real-estate/): yields by area
- [What happens when a Bali lease expires](https://balivillarealty.com/blog/what-happens-after-99-year-lease-expires/)

## Listings by area
- [Canggu villas for sale](https://balivillarealty.com/villa/sale/canggu-villas-for-sale/)
- [Pererenan](https://balivillarealty.com/villa/sale/pererenan-villas-for-sale/) · [Seminyak](https://balivillarealty.com/villa/sale/seminyak-villas-for-sale/) · [Uluwatu](https://balivillarealty.com/villa/sale/uluwatu-villas-for-sale/) · [Ubud](https://balivillarealty.com/villa/sale/ubud-villas-for-sale/) · [Sanur](https://balivillarealty.com/villa/sale/sanur-villas-for-sale/)
- [Off-plan villas](https://balivillarealty.com/off-plan-villa-bali/) · [Leasehold](https://balivillarealty.com/villa/sale/leasehold/) · [Freehold](https://balivillarealty.com/villa/sale/freehold/) · [Monthly rentals](https://balivillarealty.com/villa/rental/monthly-villa-bali/)

## Company
- [About and team](https://balivillarealty.com/about/) · [Contact](https://balivillarealty.com/contact-us/)
```

## 5. Brand mention analysis

| Platform | Status | Notes |
|---|---|---|
| Wikipedia / Wikidata | Not found | Neither "Bali Villa Realty" nor "iLot Property Bali" turned up in web search (the Wikimedia API refused my requests, so this check isn't exhaustive). |
| Reddit | Not found | No threads in web search (Reddit's API blocked the direct check). Perplexity's #1 citation source is empty for this brand. |
| YouTube | **1 subscriber, 1 video, 35 views** (@BaliVillaRealty) | YouTube mentions are the strongest predictor of AI visibility (~0.74 correlation), and this channel is effectively empty. |
| LinkedIn / Instagram / TikTok / Facebook / Pinterest | Linked in schema `sameAs` | Not measured. |
| Independent reviews | None found | No Trustpilot page. The only "reviews" are testimonials on the site itself. A Google Business Profile exists (Maps link), but its review count wasn't checked. |
| Parent entity (iLot Property Bali) | **Some third-party coverage** | bali.com, indonesiadesign.com, Architizer (iLot Architects), Realting and Glints mention it. This is the easiest entity to build on. |

## 6. Passage-level citability

**Strong passages (keep, and copy the format):**
- *"Is It Realistic to Get a 20% ROI in Bali Property Investment?"* (investment post): takes a contrarian position, backed by the company's own data. It's the most quotable thing on the site.
- *Key Takeaways* blocks on both blog posts: self-contained, number-led, under 60 words each.
- The *"Where to Invest in Bali Property in 2026"* table: yield, land price per m² and risk for each area. LLMs extract tables like this well.

**Passages that hurt citability (AI crawlers see these exact values):**

| Where | What a crawler reads | Real value (only after JS runs) |
|---|---|---|
| Homepage counters | "Years Established **2000** · Properties Listed **1+** · Clients **1+** · Properties Sold **1+** · ROI Up To **1%**" | 2023 · 1,500+ · 2,000+ · 300+ · 11% |
| About → Case study Ocean Breeze | "Occupancy **50%** · Rental yield **50%** · Annual capital appreciation **7-5%**" | 80.8% · 8.2% · 7–15% |

A "50% rental yield" claim is exactly the kind of number an LLM will quote back to a buyer. These are Elementor counter widgets, which put their animation start value in the HTML.

**Contradictions LLMs will run into:**

| Fact | Versions on the site |
|---|---|
| Founded / experience | "Since 2023" (homepage, About, schema) · "14+ years of hands-on experience" (blog author box) · iLot "established in 2010" (About) |
| Typical ROI | 8–11% annual (homepage FAQ) · up to 11% (counter) · 8–12% short-term (Invest page) · 10–15% gross / 7–10% net (blog) · **13.2–17.6% net** for Canggu (same blog, table) · 7.3% (calculator default) |
| Languages | English, French, Bahasa (homepage) · "fluent in five languages… English, French, Turkish, Italian…" (About) |
| Positioning | Title tag says "#1 Bali Real Estate Agency", with no evidence for it anywhere. |

## 7. Server-side rendering check: pass, with 2 exceptions

WordPress + Elementor + Houzez serve full HTML: 2,762 words on the homepage, the full FAQ answers, and the listing descriptions. The ROI calculator's default results are in the HTML too. Exceptions:
1. **Elementor counter widgets** (homepage and About): fix by replacing them with plain text, or by setting each widget's "starting number" equal to its end value.
2. Leftover theme demo text in the login modal: "User registration is disabled for demo purpose". This is minor, but crawlers read it.

## 8. Top 5 highest-impact changes

1. **Fix the JS counters and settle on one company story (≈1 hour, biggest trust gain).** Put real numbers in the HTML. Then use one sentence everywhere (homepage, About, author box, schema, llms.txt, Google Business Profile, LinkedIn): *"Bali Villa Realty (founded 2023) is the official agency of iLot Property Bali, a developer and architecture firm established in 2010."* Drop "#1" from the title tag.
2. **Publish one dated ROI benchmark page and point everything at it.** For example, "Bali Villa Yield Benchmark 2026": methodology, how many villas, the date range, gross vs net, occupancy and area table. Make the homepage FAQ, Invest page, calculator copy and blog all use its numbers, and reconcile the 16% net Canggu table with the "7–10% net is realistic" claim. Original, sourced data is the most-cited content type in AI answers, and the "20% ROI is a marketing number" angle already sets BVR apart.
3. **Credit articles to real people.** Make Jean-Marc L (founder) and the legal team lead the authors or reviewers, with bio pages, LinkedIn links and `Person` schema, and add a "Legally reviewed by…" line on ownership and tax posts. Right now the schema says `author: Person "Bali Villa Realty"`, which reads as anonymous.
4. **Build the off-site entity, starting with YouTube.** Post villa walkthroughs plus a short explainer series (leasehold vs PT PMA, what happens at lease expiry, real ROI) that reuses the blog content. Answer questions on r/bali and r/indonesia with disclosure, ask buyers for Google reviews, and create Wikidata items for iLot Property Bali and Bali Villa Realty (they're notable enough for Wikidata, not yet for Wikipedia).
5. **Give area hubs a definitive answer block, and pick one hub per area.** /area/canggu/ is a bare listing grid with no canonical, and it competes with /villa/sale/canggu-villas-for-sale/. Add a 134–167-word block (see §10c) to the hub you keep, and canonicalise or noindex the other. Then upload the manual llms.txt (§4).

## 9. Schema recommendations

| Issue | Fix |
|---|---|
| `Article.author` and `editor` are `Person` named "Bali Villa Realty" | Use a real `Person` (name, jobTitle, url to a bio page, `sameAs` LinkedIn), and set `publisher: {"@id":"https://balivillarealty.com/#organization"}` |
| Article publisher is a separate `Organization` with a different logo (logobvrfav.png) | Reference the homepage `RealEstateAgent` by `@id` so the site has one entity |
| `WebSite @id` is `https://balivillarealty.com#website` (missing slash), with no publisher | Use `https://balivillarealty.com/#website` and add `"publisher":{"@id":"https://balivillarealty.com/#organization"}` |
| `RealEstateAgent` appears only on the homepage | Add `founder` (Person), `knowsLanguage`, `numberOfEmployees`, `memberOf` (AREBI, if a member), `parentOrganization.foundingDate: "2010"` and parent `sameAs` (Architizer, bali.com); reference it from About and Contact |
| Blog `FAQPage` question names contain escaped `&lt;strong&gt;` | Remove the bold formatting from FAQ question fields in the schema plugin |
| Listing: two conflicting `BreadcrumbList`s | Keep one (Home › Villa › For Sale › Area › Listing) |
| Listing: `SingleFamilyResidence.address` is empty and the `RealEstateListing` streetAddress is `"1"` | Fill in locality/region/country (`"ID"`), add `geo`, and drop the fake street address |
| Listing: `offers` has no `@type` | `{"@type":"Offer","price":"329000","priceCurrency":"USD","availability":"https://schema.org/InStock"}` |
| Listing: tenure isn't in the structured data | `additionalProperty: [{"@type":"PropertyValue","name":"Tenure","value":"Leasehold"},{"@type":"PropertyValue","name":"Lease term (years)","value":"<n>"}]`, plus `numberOfBedrooms` |
| /frequently-asked-questions/ (3,400 words, 9 sections) has no FAQPage | Optional. Google shows FAQ rich results only for gov/health sites, so this helps machine parsing, not search appearance. A clean Q→A HTML structure matters more. |
| About page `og:title` = "Facebook team image" | Set it to the page title |
| /area/* pages have no `<link rel="canonical">` | Add canonicals (see change #5) |

## 10. Content reformatting suggestions

**a) About page: put an entity definition first (159 words, ready to paste; confirm the bracketed facts in llms.txt first).**

> Bali Villa Realty is a real estate agency in Petitenget, Bali, that sells and rents villas, apartments and land to international and local buyers. Founded in 2023, it is the official agency of iLot Property Bali, a property developer and architecture firm established in 2010 by Belgian developer Jean-Marc L. Through the group, clients can handle buying, design, construction, villa management and legal work with one company. The agency lists more than 1,500 properties in areas including Canggu, Pererenan, Seminyak, Umalas, Uluwatu, Ubud and Sanur, and reports more than 2,000 clients served and 300 properties sold. Its in-house legal team advises on leasehold, Hak Pakai and PT PMA/HGB structures, due diligence and notary coordination. The team works in English, French and Bahasa Indonesia. Bali Villa Realty does not offer financing, and bank loans are generally not available to foreign buyers in Indonesia. Its office is at Jl. Petitenget No.882, Kerobokan Kelod, open Monday to Friday, 9am to 6pm WITA.

**b) Homepage FAQ: "Is buying a villa in Bali a good investment right now?" (137 words; link the two statistics to BPS Bali).**

> It can be, if the numbers work for the specific villa. Our 2026 villa performance data puts a realistic return at 10–15% gross and 7–10% net after operating costs, at 70–75% occupancy. Professionally managed villas average 70–85% occupancy, against 40–50% for poorly maintained or self-managed ones, so management matters as much as location. Demand is backed by tourism: Bali received around 17 million domestic and international visitors in 2025, and its economy grew 5.82%, ahead of Indonesia's 5.11%. Top-performing areas include Canggu, Uluwatu and Ubud, with Pererenan and Seseh emerging. Claims of 20% ROI are usually marketing figures, not typical results. Before buying, check the legal structure, the remaining lease term, the full cost of ownership and the exit plan. Our free ROI calculator shows net yield and payback period for any budget, area and bedroom count.

The current homepage answer to *"How to buy a villa in Bali?"* is a sales pitch ("browse our listings, contact our agent"). Replace it with the 5 steps already on /invest-in-bali/ (goal and budget → area → legal structure → due diligence → purchase and management), with one sentence each. Have the legal team check the tax wording.

**c) Area hub answer block: "Is Canggu a good place to buy a villa in 2026?" (143 words, uses the blog's own area table).**

> Canggu, together with neighbouring Berawa and Pererenan, is Bali's core short-term rental market and its busiest digital-nomad hub, with demand all year rather than only in high season. Bali Villa Realty's 2026 area benchmark puts gross rental yields there at 12–18% and land at about USD 530–1,560 per square metre, with medium risk. The area suits investors who want proven rental demand and cash flow from day one. The trade-off is price and competition: entry costs are higher than in emerging areas such as Tabanan or North Bali, and new villas keep adding supply, so design, views, a pool and professional management decide which villas fill. Seminyak next door is the more liquid resale market if exit matters more than yield. Most foreign buyers here use leasehold titles of 25–30 years; check the remaining term and the extension clause before you compare prices.

Repeat this for Pererenan, Seminyak, Uluwatu, Ubud and Sanur, using the same table.

**d) Small edits**
- On /invest-in-bali/, link the three award claims (TripAdvisor Travellers' Choice 2026, UNCTAD, Forbes) to the original sources. Rephrase the Forbes line: comparing Canggu with *countries* reads as a misquote.
- The investment post's URL slug (`best-areas-to-invest-in-bali-real-estate`) no longer matches its title. Leave it, since it has links, but make sure the H1 and the first 60 words answer "Is Bali property worth it in 2026?" directly (they currently do).
- Fill in alt text on blog and listing images, and use descriptive alt text on the area tiles ("Canggu rice-field villa with pool").

---

### Not covered
- No ranking or AI-answer tracking (no Search Console, DataForSEO or live ChatGPT/Perplexity prompts). The platform scores are estimates.
- Reddit and Wikimedia APIs refused automated checks; their status comes from web search only.
- Legal and tax wording in the suggested copy should be checked by the in-house legal team before publishing.
