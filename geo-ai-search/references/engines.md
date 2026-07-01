# Per-engine deep playbooks

Load this when the user names a specific engine, plans engine-specific optimization, or asks "why aren't we cited on X." Each section: crawler behavior → citation source mix → what works → what doesn't → a 30-day plan template.

**Universal honesty caveat (re-state in any per-engine recommendation):** these playbooks describe retrieval-layer signals observed in 2025–early 2026. Foundation models are frozen; engines change their citation policies on a quarterly cadence (the Reddit collapse on ChatGPT in Sept 2025 took practitioners by surprise). Any recommendation is directional with a confidence band, never deterministic.

---

## 1. ChatGPT

### Crawlers
- **OAI-SearchBot** — citation/search crawler. *Allow.* This is what fetches pages for in-answer citations.
- **ChatGPT-User** — user-action fetch (when a user asks ChatGPT to read a specific URL). *Allow.*
- **GPTBot** — training crawler. *Block* if you don't want your content training future models.

### Citation source mix (current)
- **LinkedIn** ~14.3% (surge from rank #11 to #5 on ChatGPT in three months — Profound, Q1 2026). Individual creators outperform company pages: ~59% of LinkedIn citations on ChatGPT come from individuals.
- **Reddit** ~10% (collapsed from ~60% in Aug 2025 to ~10% by mid-Sept 2025; Semrush attributes it to OpenAI throttling over-cited domains).
- **Wikipedia** <20% on ChatGPT (down from ~55%).
- **YouTube** rising, ~16% across engines as of Q1 2026.
- **Trade press / blogs** balance.
- Editorial/B2B/SaaS pages cluster in the 5–10K word range.

### Ad surfaces (new Feb 2026)
ChatGPT ads went live Feb 9 2026 for Free + Go ($8/mo) tiers in the US. Ads appear at the bottom of answers. OpenAI states ads do not influence the answer body. Plus / Pro / Business / Enterprise / Education stay ad-free. eMarketer projects $2.08B in 2026 → ~$26B by 2029.

### What works
- **Ski-ramp**: 44% of ChatGPT citations come from the first third of the page (Indig). Front-load the answer.
- **Statistics density**: cite per-1k-word stats. Princeton's Statistics Addition was a top-2 lift method (~+37%).
- **LinkedIn creator content** — bidirectional linking with site pillar pages. Sweet spot: 500–2K-word LinkedIn articles + 50–299-word feed posts.
- **Original research**: pages with proprietary data are disproportionately cited.
- **Long pages** (>20K characters average 10.18 citations vs 2.39 for <500 chars) — but only in evergreen / SaaS / editorial verticals.
- **Inline expert quotes**: Princeton Quotation Addition (~+30%).

### What doesn't
- Generic listicle pages without primary data.
- Reddit-heavy strategy (post-Sept 2025 collapse — still works *some*, but cannot be the spine).
- Keyword-stuffed pages (Princeton: below baseline).
- Pages older than 13 weeks without a `dateModified` refresh.

### 30-day plan template
- **Week 1**: open robots.txt to OAI-SearchBot + ChatGPT-User; close GPTBot. Verify llms.txt; add JSON-LD Organization with Wikidata sameAs.
- **Week 2**: rewrite top 5 pages with a 60–80-word BLUF lead and ski-ramp structure. Inject 3+ stats and 1 expert quote per page.
- **Week 3**: publish 2 LinkedIn posts (under your top creators' accounts) that link to those pages; reciprocally link from the pages.
- **Week 4**: refresh `dateModified` on 5 evergreen pages with material updates; track via Profound / Peec / Otterly.

---

## 2. Claude

### Crawlers
- **ClaudeBot** — Anthropic crawler. **Q1 2026: now most-blocked AI UA after CCBot.** Block if you don't want training; allow if you want Claude to use you in retrieval-augmented contexts.
- **anthropic-ai** — older UA. Block.
- **Claude-Web** — web access for Claude.ai. Allow.

### Citation source mix
- **Legacy journalism disproportionately favored**: NYT, Atlantic, New Yorker, Economist, Wired, Bloomberg.
- **No native Reddit access** in standard mode (Claude does not browse Reddit by default).
- Only ~36% of journalism citations from past year vs 56% on ChatGPT — Claude leans heavier on **evergreen / canonical** sources.
- Wikipedia + Wikidata: heavy weighting for entity grounding.
- Academic and government domains overrepresented vs ChatGPT.

### What works
- **Legacy-journalism PR** — earned mentions in NYT, Atlantic, Wired, Bloomberg are disproportionately valuable for Claude.
- **Slow-decay evergreen content** — pillar pages, definitive guides, tutorial spines. Claude rewards sources that don't need refresh churn.
- **Expert quotes from named, search-resolvable individuals** (linked LinkedIn / academic profile / Wikidata).
- **Authoritative tone** (Princeton: ~+25%) — measured, primary-source-cited.

### What doesn't
- Reddit-first strategies.
- Trend-chasing news content (Claude underweights it).
- Pages without clear authorship or expertise signals.

### 30-day plan template
- **Week 1**: audit your top 5 pages for clear author attribution. Add `Person` schema with `sameAs` to LinkedIn + Wikidata for any author.
- **Week 2**: identify 3 legacy-press citation targets. Pitch 1 expert column or 1 data-led story.
- **Week 3**: convert 1 evergreen page into a "definitive guide" with primary citations and inline quotes.
- **Week 4**: monitor citations via Otterly / Peec (which support Claude tracking).

---

## 3. Perplexity

### Crawlers
- **PerplexityBot** — primary citation crawler. Allow.
- **Perplexity-User** — user-action fetch. Allow.
- **Disputed stealth UA** (Cloudflare, Aug 2025): `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36`. Cloudflare delisted Perplexity as a verified bot in August 2025 for stealth crawling (rotating IPs, ASN switching, Chrome-on-Mac UA spoofing). Perplexity's response: an "agent" is not a "bot" and need not honor robots.txt. **This is now an open standards dispute, not a settled rule.**
- **robots.txt alone cannot enforce a Perplexity block.** WAF or fingerprint-based rules required.

### Citation source mix
- **UGC-heavy: ~91% UGC citations** (vs Gemini's ~7%).
- Reddit, YouTube, Wikipedia, Stack Overflow, NIH, GitHub, Quora — heavy weight.
- Comparison and "best X for Y" queries pull structured tables.

### What works
- **Reddit** (Perplexity did NOT collapse Reddit citations; still strong source).
- **YouTube** — transcripts ≥250-word descriptions, chapter markers, on-screen text density.
- **NIH / academic / government** sources.
- **Structured comparison tables** — Perplexity surfaces tables disproportionately.
- **Wikipedia** — still strong on Perplexity (vs collapsed on ChatGPT).

### What doesn't
- Marketing-only landing pages (Perplexity strongly prefers UGC over branded content).
- Pages without external authority signals.
- Closed-access content (Perplexity needs to read it).

### 30-day plan template
- **Week 1**: build/refresh Reddit presence in 1 relevant subreddit; publish 1 high-quality post per week (no spam, value-first).
- **Week 2**: optimize 5 YouTube videos — transcripts, chapters, descriptions ≥250 words.
- **Week 3**: publish 1 comparison table page with Schema.org structured data.
- **Week 4**: if Perplexity blocking is a goal, layer WAF rules (NOT robots.txt alone).

---

## 4. Google AI Overviews (AIO)

### Crawlers
- **Googlebot** — citation crawler.
- **Google-Extended** — Gemini training opt-out (controls whether your content trains Gemini, but does NOT block AIO citation).

### Citation source mix
- **38% of AIO citations now come from outside the top-10 organic results** (down from ~76% mid-2025).
- **82% from deep pages**, not the homepage (separate study).
- UGC growth (YouTube, Reddit, Facebook) — Reddit is *still strong* on AIO (unlike ChatGPT).
- Medium/Quora/LinkedIn declining on some windows.

### What works
- **Deep pages with original data** — homepage rarely cited.
- **Query fan-out coverage** (use Qforia or `templates/fan_out_prompt.md`) — AIO synthesizes from synthetic queries; cover the variants.
- **Rapid-update freshness loops** — content updated within 30 days gets 3.2× more AI citations (ConvertMate study). **Domain authority shows a *negative* correlation with AI citations** — freshness beats DA.
- **FAQ schema** for direct-answer queries.
- **HowTo schema** for procedural queries.

### What doesn't
- Homepage-centric strategies.
- Long-form pillar pages without deep child pages.
- Content not refreshed on a 30-day cadence.

### 30-day plan template
- **Week 1**: run fan-out simulation on top 10 buyer queries. Identify deep-page coverage gaps.
- **Week 2**: publish 3 deep pages targeting the highest-gap fan-out variants. Add FAQ + HowTo schema.
- **Week 3**: refresh 10 evergreen pages with material updates and a new `dateModified`.
- **Week 4**: monitor AIO appearance via GSC (caveat: AI Mode is folded into *Web* totals).

---

## 5. Google AI Mode (Gemini 2.5 Pro)

### Engine
Gemini 2.5 Pro under the hood. Distinct from AIO — full conversational mode. **Only ~12% overlap with classic SERP.** ~95% of AI Mode queries end without a click (zero-click reality).

### Query fan-out
9 synthetic query types per Google's *Search with Stateful Chat* patent (US 12,242,548 B2):
1. Related
2. Implicit
3. Comparative
4. Recent
5. Personalized
6. Reformulation
7. Entity-Expanded
8. Procedural
9. Verification

See `templates/fan_out_prompt.md` for the runnable simulation prompt.

### Citation source mix
- **LinkedIn ~13.5%** (surge — top-5 cited domain).
- **Google-owned domains** unusually highly weighted (YouTube, Maps, Knowledge Panel results).
- Wikipedia and Wikidata strongly favored for entity-expanded synthetics.
- Reddit ~3% (much lower than ChatGPT/Perplexity).

### What works
- **Omni-media coverage**: be on YouTube + LinkedIn + Wikipedia + your own pages.
- **Fan-out audit** before content briefs.
- **Entity-expanded reformulations** — content that names specific products, people, organizations gets pulled into entity-expanded synthetics.
- **Knowledge Panel triggering** (Wikidata + 7+ authoritative sources).

### What doesn't
- Single-format strategies (only-text, only-video, only-LinkedIn) — AI Mode pulls multi-modal.
- Pages without entity grounding.

### 30-day plan template
- **Week 1**: run fan-out on 10 seed queries. Map current coverage by synthetic type.
- **Week 2**: publish/expand on the 3 weakest synthetics.
- **Week 3**: ensure Wikidata item exists with P31, P279, P856; add sameAs chain.
- **Week 4**: publish 1 LinkedIn article + 1 YouTube video on your top topic.

---

## 6. Gemini

### Crawlers
- **Google-Extended** controls training; same crawler infrastructure as Googlebot.

### Citation source mix
- **Google ecosystem dominant**: YouTube, Maps, Knowledge Panel results, Google Scholar.
- Low Reddit (~3% on AI Mode social citations; Tinuiti Q1 2026: 0.1% Reddit).
- Low Wikipedia compared to AIO/Perplexity.
- Schema.org structured data has outsized influence.

### What works
- **YouTube channel + transcripts** — Gemini is YouTube-native.
- **Wikidata + Wikipedia** for entity grounding.
- **Schema.org structured data first** — Product, FAQ, HowTo, Article, Organization.
- **Google Business Profile** for local queries.

### What doesn't
- Reddit/UGC-heavy strategies.
- Sites without structured data.

### 30-day plan template
- **Week 1**: audit Schema.org coverage. Add missing types.
- **Week 2**: launch or refresh YouTube channel; transcripts on top 5 videos.
- **Week 3**: Wikidata claim audit; add P31 + P279 + P856 + sameAs.
- **Week 4**: GBP audit if local relevance.

---

## 7. Copilot (Microsoft)

### Crawlers
- **Bingbot** + bingbot-AI.

### Microsoft's three-data-source framework (Jan 2026 AEO/GEO guide)
1. **Crawled Data** — same as classic Bing.
2. **Product Feeds / APIs** — Microsoft Merchant Center for ecom; Azure Marketplace for SaaS.
3. **Live Website Data** — real-time fetch via Bingbot at query time.

### Citation source mix
- Bing-grounded results.
- LinkedIn (Microsoft owns it — disproportionately surfaced).
- GitHub (Microsoft owns it — surfaced for technical queries).
- Standard web mix otherwise.

### What works
- **Bing Webmaster Tools + IndexNow** — instant index updates.
- **Product feeds** to Microsoft Merchant Center for ecom.
- **LinkedIn presence** — cross-pollinates into Copilot.
- **GitHub presence** — for any technical / developer-focused brand.

### What doesn't
- Google-only optimization without Bing equivalents.
- No IndexNow integration (slower indexing).

### 30-day plan template
- **Week 1**: register Bing Webmaster Tools; submit IndexNow.
- **Week 2**: if ecom, set up Microsoft Merchant Center feed.
- **Week 3**: LinkedIn company + creator content on top topics.
- **Week 4**: if dev-tool, publish 1 GitHub README / Awesome list / docs site.

---

## Cross-engine action priority (90-day rollup)

If the user can only do one thing per week for the next 13 weeks, this is the order:

1. robots.txt + llms.txt (allow citation bots, block training)
2. JSON-LD Organization + sameAs chain to Wikidata
3. Wikidata item with P31 + P279 + P856
4. Top 5 pages → BLUF + ski-ramp + Princeton 4 lift moves
5. Run fan-out on top 10 buyer queries → publish coverage on top 3 gaps
6. LinkedIn creator content (3 articles + 5 feed posts)
7. YouTube transcripts + chapters on top 5 videos
8. Refresh `dateModified` on 10 evergreen pages
9. Set up Otterly OR Peec OR HubSpot AEO Grader
10. Pillar page → comparison table page → FAQ schema
11. Earned legacy-press placement (1 column or data story)
12. Reddit value-first presence in 1 relevant subreddit (long-game)
13. Measure: Citation Rate, Share of Voice, AI-referred MQL, pipeline contribution

If after 13 weeks you have not seen movement, the issue is almost certainly **entity establishment** (Wikidata + 7+ authoritative sources), not on-page optimization. Pivot.
