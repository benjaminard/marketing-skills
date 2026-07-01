---
name: geo-ai-search
description: Audit any website for visibility in AI search engines (ChatGPT, Claude, Perplexity, Google AI Overviews, AI Mode, Gemini, Copilot) and produce a probabilistic, diagnostic-first optimization plan. Grounded in Princeton KDD 2024, AutoGEO, Mike King's Relevance Engineering, Aleyda Solis's checklist v4, Kevin Indig's citation data, and Pedro Dias's honest critique of vendor determinism. Triggers when the user mentions GEO, AEO, AI search optimization, generative engine optimization, ChatGPT visibility, Perplexity citations, AI Overviews, AI Mode, llms.txt, AI crawlers, robots.txt for GPTBot/ClaudeBot/PerplexityBot, brand visibility in LLMs, or asks why their site isn't being cited by AI. Use this skill WHENEVER any of those topics appear, even if the user does not explicitly say "GEO."
---

# GEO / AI Search Optimization

## Honesty preamble (read this first, every time)

AI search is probabilistic. The same prompt produces different answers across sessions, users, temperatures, model versions, and days (Pedro Dias, *The Whole Point Was the Mess*). This skill produces directional lifts and confidence bands, not deterministic ranking promises. Tactics that worked in classic SEO often do not translate — keyword stuffing, the closest analogue, performed *below baseline* in the Princeton KDD 2024 benchmark.

Foundation models are frozen between training cuts. Optimization affects the **retrieval layer** and the **citation choice**, not model weights (Peec AI). Most eye-catching vendor numbers (AirOps's 13% schema lift, 49% short-paragraph lift, 91% Perplexity UGC, Discovered Labs' 23×/47%/87.4%) trace back to those vendors' own studies. Treat them as illustrative, not load-bearing.

This skill will refuse to promise specific citation counts, refuse to recommend keyword stuffing, and refuse to over-prioritize llms.txt as a primary lever (ALLMO 2026: no measurable correlation with citation rankings yet — ship it because it's low-cost, not because it works).

## Skill resources (load on demand)

This skill ships with executable scripts, runnable templates, and reference files. Load only what the task needs.

**Scripts** (`scripts/`, all stdlib-only Python 3, no external deps):
- `geo_audit.py <domain> [--pages URL ...]` — fetches robots.txt + llms.txt + sitemap, parses against the 18-UA matrix, scores sample pages on BLUF / ski-ramp / paragraph length / schema / freshness / stats density. Run this FIRST in any audit.
- `llms_txt_generator.py <sitemap> [--name X --tagline Y]` — reads sitemap (URL or file, handles sitemap-index), categorizes URLs by path heuristic, emits llms.txt skeleton per llmstxt.org.
- `schema_validator.py <url>` — extracts JSON-LD from a page, validates Org/sameAs chain, flags missing Wikidata link, audits Article freshness, FAQPage question count, Product aggregateRating.

**Templates** (`templates/`, runnable directly in Claude or fillable as markdown):
- `fan_out_prompt.md` — Mike King's 9 synthetic query types (per Google's Search-with-Stateful-Chat patent). The only public alternative to Qforia. Run before any content audit so you know what queries to test against.
- `audit_report.md` — fixed markdown skeleton every audit fills in. Includes confidence-band format `score ± band, p=confidence`, 5-pillar scoring table, prioritized 30-day plan, stop conditions.

**References** (`references/`, load when relevant):
- `engines.md` — full per-engine deep-dive for all 7 engines (ChatGPT, Claude, Perplexity, AIO, AI Mode, Gemini, Copilot). Crawler behavior, citation source mix, what works, what doesn't, 30-day plan template per engine. Load this when the user names a specific engine or asks "why aren't we cited on X."
- `changelog_2026.md` — rolling list of 2026 deltas with date stamps. **Check the "Last refresh" date at the top of that file. If it's >45 days old, flag to the user that data may be stale.** Refresh on a 30-day cadence.

## Mandatory diagnostic flow

**Do NOT recommend anything before running the audit.** The order is: fan-out → audit → recommend → implement → measure. This is the obra/superpowers-style brainstorm-plan-execute discipline applied to GEO.

When the user asks for a GEO audit:
1. Read `templates/fan_out_prompt.md` and run the fan-out on their top 10 buyer queries (or ask for them). The fan-out becomes the coverage rubric.
2. Run `scripts/geo_audit.py <domain> --pages <5 URLs>` for the retrievability + answer-shape pillars.
3. Run `scripts/schema_validator.py <homepage>` and `scripts/schema_validator.py <key product page>` for the entity pillar.
4. Output the result using `templates/audit_report.md` as the skeleton.
5. If the user names a specific engine, also load `references/engines.md` and quote the relevant per-engine playbook.

### Step 1 — Retrievability audit
- Fetch `robots.txt`. List ALLOW/DISALLOW per UA across the 16-UA matrix below.
- Detect `llms.txt` presence; validate against [llmstxt.org](https://llmstxt.org).
- Verify SSR (server-side rendering) for any JS-heavy pages — AI crawlers largely don't execute JS.
- Check sitemap.xml exists and is referenced from robots.txt.

### Step 2 — Content shape audit (sample 5 pages)
Score each page 0–1 unless noted:
- BLUF present (front-loaded direct answer in first 60–80 words)
- Ski-ramp front-load (0–3): how much value is in the first third
- Paragraph length 40–120 words (% of paragraphs in compliance)
- FAQ schema present
- Org + sameAs schema present
- Wikipedia/Wikidata entity exists and is linked
- Publication date AND last-updated within 13 weeks
- Inline citations to primary sources (count)
- Statistics density (count per 1k words)
- Expert quotes (count)

### Step 3 — Entity audit
- Wikidata item exists? (P31 type + P279 subclass + P856 official site at minimum)
- Wikipedia article exists?
- sameAs chain across LinkedIn, Crunchbase, GitHub, G2, YouTube
- Brand name consistent across 7+ authoritative sources
- Knowledge Panel triggered (search "[brand]" on Google)

### Step 4 — Co-citation audit
- Reddit presence (note: ChatGPT Reddit citations collapsed mid-Sept 2025 from ~60% → ~10%; still strong on AI Overviews/Perplexity)
- YouTube channel + transcript-rich videos (YouTube is now #1 cited domain at ~16%)
- LinkedIn (now #2 cited domain at ~14.3% on ChatGPT, ~13.5% AI Mode; **individual creators outperform company pages** — 59% of citations come from creators)
- G2 listing (Capterra/Software Advice/GetApp consolidated into G2 on Feb 5 2026)
- Wikipedia presence
- Trade-press mentions (NYT, Forbes, NIH for credibility-weighted engines)

### Step 5 — Visibility sample (10 prompts × 7 engines)
Pull or have the user provide 10 representative buyer-intent prompts. Run across ChatGPT, Claude, Perplexity, AI Overviews, AI Mode, Gemini, Copilot. Record cited / not-cited per engine, plus position when cited.

### Step 6 — Score with confidence band
Each pillar 0–20, total 0–100. Always express as `score ± band, p=confidence` (e.g. `82 ± 7, p=0.6`). Never report a single deterministic number.

Only after Step 6 produce the prioritized 30-day plan.

## The 5 operational pillars

### 1. Be retrievable
Crawlers must reach you, parse you, and not be blocked by accident. Default Q2 2026 stance: **allow citation/search bots, block training bots**. (See robots.txt template below.)

### 2. Be answer-shaped
- **Ski-ramp**: 44% of ChatGPT citations come from the first third of the page (Indig). Front-load the answer.
- **40–120 word paragraphs** (Aleyda) — chunk-retrievable.
- **200–400 word RAG blocks** (Discovered Labs CITABLE).
- **60–80 word direct answer leads** (BLUF — Bottom Line Up Front).
- **Definitional opening**: "NAME is a CATEGORY that PURPOSE for AUDIENCE."
- **Word-count sweet spot**: 5–10K words for SaaS/editorial; pages >20K chars average 10.18 citations vs 2.39 for <500 chars. **Finance inverts**: peaks at 5–10K words, sometimes <2K.
- **Princeton's nine tested methods (KDD 2024, 10K-query benchmark):**
  1. **Cite Sources** ~+40% visibility (top lift)
  2. **Statistics Addition** ~+37%
  3. **Quotation Addition** ~+30%
  4. **Authoritative Tone** ~+25%
  5. **Fluency Optimization** moderate positive lift
  6. **Easy-to-Understand** moderate positive lift
  7. **Unique Words** small positive lift
  8. **Technical Terms** small positive lift, vertical-dependent
  9. **Keyword Stuffing** **tested BELOW baseline** — do not recommend
- **AutoGEO (arXiv:2510.11438, Oct 2025)** extends Princeton with learned preference rules — cite when the user wants academic credibility.

### 3. Be an entity
- **Wikidata first**, then Wikipedia. P31 (instance of), P279 (subclass), P856 (official site) are the minimum claims.
- **Schema.org sameAs chain** to Wikidata + Wikipedia + LinkedIn + Crunchbase + GitHub + G2 + YouTube + ProductHunt where applicable.
- **13-week freshness rule** for entity attributes (refresh founder bios, funding rounds, product changes quarterly).
- **Knowledge Panel trigger checklist** (Jason Barnard's "Brand SERP" canon): consistent name across 7+ authoritative sources, clear category definition, Wikidata item with the three minimum claims.

### 4. Be co-cited
The current 2026 cited-domain hierarchy:
- **YouTube** (~16% — #1 as of Q1 2026)
- **Reddit** (~10% on AI Overviews/Perplexity; ~10% on ChatGPT after the Sept 2025 collapse, down from ~60%)
- **LinkedIn** (#2 on ChatGPT/AI Mode at 14.3%/13.5%; #1 for professional queries; **individual creators dominate**: 500–2K word articles, 50–299 word feed posts)
- **Wikipedia** (still strong on Perplexity/AI Mode; collapsed on ChatGPT to <20%)
- **G2** (newly consolidated with Capterra/Software Advice/GetApp; absent-on-G2 is now 4× costlier)
- **Trade press** (NYT, Forbes, NIH, GitHub) — Claude cites legacy journalism disproportionately

### 5. Measure honestly
- **Citation Rate**: % of buyer queries where you appear (per engine).
- **Share of Voice**: vs named competitors.
- **Sentiment + Position**: when cited.
- **AI-referred MQL/SQL volume** (HubSpot now labels these "LLM Referred").
- **Pipeline contribution** (AI-referred conversions are 2.4–23× organic per Discovered Labs — vendor data, treat as directional).
- **Zero-click reality**: ~95% of AI Mode queries end without a click; only ~15% of pages ChatGPT *retrieves* are actually cited.
- **GSC AI-Mode landmine**: AI Mode impressions/clicks are folded into GSC *Web* totals with no filter. Treat GSC totals as polluted.

## Per-engine playbooks (compressed)

**ChatGPT** — Crawlers: OAI-SearchBot (citation), ChatGPT-User (on-demand fetch), GPTBot (training). Reddit collapsed Sept 2025; LinkedIn surged to ~14.3%; ads launched at the bottom of answers Feb 9 2026 (do not influence answer body per OpenAI). Strategy: ski-ramp, 5–10K words, BLUF, statistics-rich, LinkedIn creator content, original data.

**Claude** — Crawlers: ClaudeBot (now most-blocked AI UA after CCBot), anthropic-ai, Claude-Web. Cites NYT, Atlantic, New Yorker, Economist disproportionately. Only 36% of journalism citations from past year vs 56% for ChatGPT. No native Reddit access in standard mode. Strategy: legacy-journalism PR, expert quotes, slow-decay evergreen content.

**Perplexity** — Crawlers: PerplexityBot, Perplexity-User, **plus disputed stealth UA** (`Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36`). Cloudflare delisted Perplexity as a verified bot in Aug 2025 for stealth crawling. UGC-heavy (~91% UGC citations vs Gemini's ~7%). Strategy: Reddit, YouTube, NIH-tier sources, structured comparison tables. **robots.txt alone cannot enforce a Perplexity block** — need WAF / fingerprint rules.

**Google AI Overviews** — Crawlers: Googlebot + Google-Extended (controls Gemini training opt-out). 38% of AIO citations come from outside the top-10 (down from 76% mid-2025); 82% from deep pages, not homepage. Strategy: deep pages with original data, query fan-out coverage (Qforia), rapid-update freshness loops.

**Google AI Mode** — Gemini 2.5 Pro under the hood. Query fan-out across 9 synthetic types (Related, Implicit, Comparative, Recent, Personalized, Reformulation, Entity-Expanded + 2 more) drawn from Google's Search-with-Stateful-Chat patent. Only ~12% overlap with classic SERP. LinkedIn ~13.5%. Strategy: omni-media coverage, Qforia fan-out audit, entity-expanded reformulations.

**Gemini** — Google-Extended controls training. Cites Google properties heavily (YouTube, Maps, Knowledge Panel). Low Reddit (~3% AI Mode social, 0.1% Reddit on Tinuiti Q1 2026). Strategy: Google ecosystem first, Wikidata + Wikipedia, structured data first.

**Copilot** — Bingbot + bingbot-AI. Microsoft's three-data-source framework (Crawled Data + Product Feeds/APIs + Live Website Data). Strategy: Bing Webmaster Tools + IndexNow; product feeds (Microsoft Merchant Center) for ecom.

## AI crawler UA matrix (Q2 2026)

| UA | Purpose | Cloudflare Radar Q1/Q2 2026 |
|---|---|---|
| GPTBot | OpenAI training | 9.84% of AI crawler traffic (down) |
| OAI-SearchBot | OpenAI citation/search | Net positive in robots.txt |
| ChatGPT-User | OpenAI on-demand fetch | Net positive |
| ClaudeBot | Anthropic crawler | **2nd most-blocked, overtook CCBot** |
| anthropic-ai | Anthropic | Net negative |
| Claude-Web | Anthropic web | — |
| PerplexityBot | Perplexity citation | Net positive |
| Perplexity-User | Perplexity user-action | Net positive |
| Google-Extended | Gemini training opt-out | Net negative |
| Googlebot | Google search + AIO | Allow always |
| Bingbot | Microsoft Copilot + Bing | Allow always |
| Applebot | Apple Intelligence | **Share doubled into top 5** |
| Applebot-Extended | Apple training opt-out | Net negative |
| CCBot | Common Crawl | Most-blocked overall |
| Bytespider | ByteDance | Heavy block share |
| Meta-ExternalAgent | Meta | Mixed |
| Amazonbot | Amazon Rufus | Net positive |
| Diffbot | 3rd-party crawler | Mixed |

## robots.txt — pro-AI-search default (Q2 2026)

```
# Allow citation/search bots; block training where possible.

User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Disallow: /

User-agent: anthropic-ai
Disallow: /

User-agent: Claude-Web
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

User-agent: Google-Extended
Disallow: /

User-agent: Applebot-Extended
Disallow: /

User-agent: Bytespider
Disallow: /

User-agent: CCBot
Disallow: /

# Note: Perplexity has been documented (Cloudflare, Aug 2025) to crawl
# under undeclared UAs and rotating IPs. WAF rules are required.

Sitemap: https://example.com/sitemap.xml
```

## JSON-LD Organization template

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Example Co",
  "url": "https://example.com",
  "logo": "https://example.com/logo.png",
  "description": "Example Co is a [category] for [audience] that [purpose].",
  "foundingDate": "2018-04-12",
  "sameAs": [
    "https://www.wikidata.org/wiki/Qxxxxxxx",
    "https://en.wikipedia.org/wiki/Example_Co",
    "https://www.linkedin.com/company/example-co/",
    "https://www.crunchbase.com/organization/example-co",
    "https://github.com/example-co",
    "https://www.g2.com/products/example-co",
    "https://www.youtube.com/@example-co"
  ],
  "knowsAbout": ["Topic A", "Topic B"]
}
```

Other JSON-LD types to layer in as relevant: `Person`, `Product`, `SoftwareApplication`, `Article`, `FAQPage`, `HowTo`, `BreadcrumbList`, `WebSite`, `VideoObject`, `Review`, `AggregateRating`.

## llms.txt skeleton (per llmstxt.org)

```markdown
# Example Co

> Example Co is a [category] for [audience] that [purpose]. Founded 2018.

## Core
- [What we do](https://example.com/product.md): [60–80 word definition]
- [Pricing](https://example.com/pricing.md): [60–80 word summary, current Q]

## Documentation
- [API reference](https://example.com/docs/api.md)
- [Getting started](https://example.com/docs/start.md)

## Comparisons (citation-worthy)
- [Example Co vs Competitor A](https://example.com/vs/a.md)

## Original research
- [Q1 2026 industry report](https://example.com/research/2026-q1.md)

## Optional
- [Blog](https://example.com/blog.md)
```

**Honest caveat to relay to the user**: ALLMO 2026 found no measurable correlation between llms.txt and AI citation rankings. Ship it because it's low-cost / low-risk, not because it lifts citations.

## Decision thresholds & stop conditions

Stop optimizing a page when:
- It already scores ≥85/100 against the 5-pillar rubric AND ranks in classic top-10. Move on.
- The topic's top-30 citation share is held by ≥3 unmovable domains (Wikipedia, .gov, top-3 publisher) AND the brand has no Wikidata item yet — **pivot to entity establishment first**.
- The page is finance/legal/regulated and exceeds 10K words (Indig data shows inversion in finance — peak is 5–10K, sometimes <2K).
- A topic's "30 seats" (Indig: top 30 domains take ~67% of citations) are filled by entities you cannot displace in 90 days. Pick a different topic.

## 2026 platform deltas (always reference these in any audit)

- **2025-08** — Cloudflare delists Perplexity as a verified bot for stealth crawling.
- **2025-09** — Reddit citation collapse on ChatGPT (~60% → ~10%); Wikipedia (~55% → <20%).
- **2026-01-16 → 2026-02-09** — ChatGPT ads go live for Free + Go ($8/mo) tiers in US. ~$60 CPM. Plus/Pro/Business/Enterprise/Education stay ad-free.
- **2026-01-29 → 2026-02-05** — G2 acquires Capterra, Software Advice, GetApp from Gartner. ~6M reviews, 200M+ buyers, 10K+ vendors collapse into one taxonomy.
- **2026-Q1** — LinkedIn surges to #2 most-cited domain across engines (Semrush 325K-prompt + Profound 1.4M-citation studies).
- **2026-Q1** — ClaudeBot overtakes CCBot in robots.txt blocking volume.
- **2026-Q1** — YouTube overtakes Reddit as #1 cited domain (~16% vs ~10%).
- **2026-Q2** — Applebot share doubles into top 5; Bytespider passes Google-Extended in DISALLOW share.
- **2026** — HubSpot acquires XFunnel; ships native AEO Grader + "LLM Referred" channel labelling in Marketing Hub.
- **Ongoing** — Microsoft Jan 2026 AEO/GEO three-data-source guide (Crawled / Feeds / Live).
- **GSC quirk** — AI Mode impressions/clicks folded into Web totals with no filter.

## Industry variants (load the right one)

- **B2B SaaS**: CITABLE structure + LinkedIn creator content + G2.ai listing/reviews + comparison pages + original research.
- **B2C ecom + agentic commerce**: E-GEO findings (longer, more persuasive product copy wins ~90% in shopping context) + Schema.org Product + Microsoft Merchant Center feeds.
- **Local services**: Google Business Profile + local KG triples + city/category pages + review schema.
- **Publisher/media**: Direct YouTube presence + Reddit-native engagement + AirOps Carta/Webflow/Ramp omni-media pattern.
- **Regulated (finance/health/legal)**: ≤2K words; authoritative-source citations; YMYL caution; conservative claims; cite primary sources.
- **Education**: Topic-cluster + Coursera-style structured curriculum + Wikidata for institutions.
- **Government**: Wikidata-first; .gov domain authority; structured data over copywriting.

## Measurement tools matrix

| Tier | Tools | When |
|---|---|---|
| Free / baseline | HubSpot AEO Grader, Ahrefs Webmaster Tools, GSC (with AI-Mode caveat), GA4 with custom AI-referral channels | First audit, no budget |
| Mid-market | Otterly ($27–79/mo, also via Semrush App Center), Peec AI (€89/mo+, MCP, Looker Studio connector), Frase ($15+/mo, Watchdog) | Single-brand monitoring |
| Enterprise | Profound (10+ engines, 400M-prompt corpus), AirOps (content + visibility, MCP into Claude), Conductor, Scrunch | Multi-brand or agency |
| In-existing-stack | Ahrefs Brand Radar (260M prompts, 6 platforms), Semrush AI Toolkit + Sensor + Otterly App | Already on Ahrefs/Semrush |
| Specialty | Athena HQ, GetMint, Quattr, Wellows, GEORaiser, Bluefish AI, Evertune, AI Peekaboo | Niche / experimental |

## What this skill will NOT do

- Promise specific citation counts.
- Promise deterministic outcomes per engine.
- Recommend keyword stuffing (Princeton: tested *below baseline*).
- Recommend pure llms.txt as a primary citation lever (ALLMO 2026: unproven).
- Cite vendor self-published numbers (AirOps 13%/49%/91%; Discovered Labs 23×/47%/87.4%; AthenaHQ 30-day showdown) as load-bearing evidence — they are illustrative only.
- Pretend GSC's Web totals are clean (they include AI Mode without a filter).

## Hand-off rules

- If the user has Profound / Peec AI / Otterly / Ahrefs Brand Radar / Semrush AI Toolkit / AirOps MCP / HubSpot AEO Grader, integrate via documented endpoints and use them as the measurement spine.
- If they have none, run with first-party data only (GSC + GA4 + manual prompt sampling) and **flag observability gaps explicitly** in the audit output.
- For Next.js/React App Router sites, layer in SSR/streaming/static-export checks before content recommendations.
- For sites where Wikidata/Wikipedia entity does not yet exist, the entity-establishment workflow comes BEFORE on-page optimization. Sequence: Wikidata item → 7+ authoritative source mentions → Wikipedia article (if notability threshold met) → sameAs chain → on-page schema.

## Honest framing snippets (quote verbatim where applicable)

These are pre-approved language blocks. Use them in audit reports / recommendations / disclaimers. They are the "honesty layer" the doc identifies as the unique positioning slot.

> "AI search is probabilistic. Identical prompts produce different answers across sessions, users, temperatures, model versions, and days. This skill produces *expected lift bands*, not deterministic ranking promises." — paraphrasing Pedro Dias

> "Most eye-catching numbers in vendor playbooks (AirOps's 13% schema lift, 49% short-paragraph lift, 91% Perplexity UGC; Discovered Labs' 23×, 47%, 87.4%) trace back to those vendors' own studies. We treat them as illustrative, not load-bearing."

> "Foundation models are frozen between training cuts. Your optimization affects the *retrieval layer* and the *citation choice*, not the model's weights." — Peec AI

> "Citation concentration is winner-take-most: ~30 domains take ~67% of citations on any given topic. If your topic's seats are filled by Wikipedia, .gov, and top-3 publishers, pivot to entity establishment in Wikidata before fighting for citation share." — Indig

> "llms.txt is currently low-cost / low-risk / unproven-lift. The ALLMO 2026 study found no measurable correlation with AI citation rankings. Ship it because it can't hurt; do not over-prioritize it."

> "Many tactics that worked in classic SEO do not translate. Keyword stuffing, the closest analogue, performed *below baseline* in the Princeton KDD 2024 benchmark."

> "AI Mode impressions are now folded into Search Console *Web* totals with no filter. Treat GSC totals as polluted until Google ships a separator."

> "Perplexity has been documented (Cloudflare, Aug 2025) to crawl under undeclared user agents and rotating IPs. robots.txt alone cannot enforce a Perplexity block. WAF or fingerprint-based rules are required."

## Final ship-readiness checklist (before declaring an audit done)

1. ☐ Did you open with the honesty preamble?
2. ☐ Did you run the audit BEFORE recommending?
3. ☐ Did you score with a probabilistic confidence band, not a single number?
4. ☐ Did you produce per-engine guidance, not a single generic voice?
5. ☐ Did you check the current 16+ AI-crawler UA matrix?
6. ☐ Did you flag the Cloudflare/Perplexity stealth-crawler dispute if Perplexity is a target?
7. ☐ Did you check Wikidata/Wikipedia entity status?
8. ☐ Did you check LinkedIn (creator vs page), YouTube (transcripts/chapters), G2.ai, Reddit?
9. ☐ Did you note relevant 2026 deltas (LinkedIn surge, Reddit collapse, YouTube #1, G2 consolidation, ChatGPT ads)?
10. ☐ Did you provide stop conditions / decision thresholds, not just a list?
11. ☐ Did you tell the user this skill refuses to lie about determinism?
