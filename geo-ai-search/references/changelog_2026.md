# 2026 Platform Changelog

The single most-overlooked file in every existing GEO skill. Refresh on a 30-day cadence — this file is the difference between a skill that ages well and one that decays into 2025-era prescriptions.

**Last refresh:** 2026-05-08
**Next scheduled refresh:** 2026-06-08

When you load this file, check the "Last refresh" date. If it's >45 days old, flag to the user that some deltas may be stale and recommend a refresh pass.

---

## Crawler / robots.txt deltas

### 2025-08 — Cloudflare delists Perplexity as a verified bot
- Cloudflare Radar published evidence Perplexity was crawling under undeclared UAs and rotating IPs.
- Stealth UA pattern: `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36`.
- Perplexity's response: an "agent" is not a "bot" and need not honor robots.txt. **Open standards dispute** — not a settled rule.
- **Implication:** robots.txt alone cannot enforce a Perplexity block. Use WAF / fingerprint rules.

### 2026-Q1 — ClaudeBot overtakes CCBot in robots.txt blocking volume
- Cloudflare Radar Q1 2026: ClaudeBot is now the **#2 most-blocked AI UA** (after CCBot).
- Implication: site owners are increasingly comfortable signaling "block training, allow search" — Anthropic's stated separation between ClaudeBot (training) and Claude-Web (web access) helps here.

### 2026-Q2 — Applebot share doubles into top 5
- Applebot's share of AI crawler traffic more than doubled (Cloudflare Radar Q2 2026).
- Driven by Apple Intelligence rollouts on iOS / macOS.
- **Implication:** allow Applebot if you want surfacing in Apple Intelligence; block Applebot-Extended if you don't want training.

### 2026-Q2 — GPTBot share falls to ~9.84%
- GPTBot fell to 9.84% of AI crawler traffic (down from peak).
- OAI-SearchBot, ChatGPT-User, and PerplexityBot are **net positive in robots.txt** (more ALLOW than DISALLOW).
- Bytespider and CCBot remain the most-blocked overall.

---

## Citation behavior deltas

### 2025-09 — Reddit citation collapse on ChatGPT
- ChatGPT cited Reddit in ~60% of responses in early August → ~10% by mid-September 2025.
- Wikipedia ~55% → <20% on ChatGPT in the same window.
- AI Mode / Perplexity Reddit citations stayed roughly flat (~3% AI Mode, ~0.8% Perplexity).
- Semrush attributes it to "an attempt to avoid over-citing certain websites."
- Conductor / Wellows confirm the asymmetry.
- **Implication:** Reddit-first strategies must factor in engine-asymmetry. Still strong on Perplexity / AIO; collapsed on ChatGPT.

### 2026-Q1 — LinkedIn surges to #2 cited domain
- Semrush 325K-prompt study + Profound 1.4M-citation study (Nov 2025–Feb 2026):
  - LinkedIn now cited in **14.3% of ChatGPT responses, 13.5% of AI Mode, 5.3% Perplexity, 11% average**.
  - **#1 most-cited domain for professional queries** across all six major engines.
  - LinkedIn jumped from rank #11 to #5 on ChatGPT in three months.
- **59% of LinkedIn citations on ChatGPT/AI Mode come from individual creators**, not company pages.
- Sweet spot: 500–2,000-word articles, 50–299-word feed posts.
- 95% of LinkedIn citations are original posts; 5% reshares.
- **Implication:** LinkedIn is now a primary distribution channel, and individual creator accounts beat company pages.

### 2026-Q1 — YouTube overtakes Reddit as #1 most-cited domain
- GEORaiser Q1 2026 study; corroborated by Search Engine Land's 30M-source study.
- YouTube ~16% vs Reddit ~10% across major engines.
- **Implication:** YouTube transcripts, chapter markers, on-screen text density are now first-class GEO signals.

### Conflicting data — resolve transparently
- 5W "AI Platform Citation Index 2026" reports Reddit at ~40% of all citations.
- This conflicts with GEORaiser/Search Engine Land's YouTube-#1 finding.
- Most likely reconciliation: methodological — 5W uses different per-citation weighting and may include Wikipedia training-data overlap.
- **In any audit: cite both numbers; do not pick one.**

### 2026-Q1 — Tinuiti AI Citations Trends Report
- Social citations >9% on ChatGPT.
- Reddit only 0.1% on Gemini.
- Confirms the per-engine asymmetry described above.

---

## Commerce / monetization deltas

### 2026-01-16 → 2026-02-09 — ChatGPT ads launch
- Announced Jan 16 2026; live Feb 9 2026.
- **Free + Go ($8/mo) tiers in US only** (initial rollout).
- Plus / Pro / Business / Enterprise / Education stay ad-free.
- ~$60 CPM on impression model; ~$1M minimum spend in early program.
- Ads appear at the **bottom of answers**; OpenAI claims ads do not influence answer body.
- eMarketer projects AI search ads at $2.08B in 2026 → ~$26B by 2029.
- **Implication:** answer-body citations are still organic — but click-share from AI search will face new competition from paid surfaces.

### 2026-01-29 → 2026-02-05 — G2 acquires Capterra, Software Advice, GetApp from Gartner
- Announced Jan 29 2026; closed Feb 5 2026.
- Combined: ~6M reviews, 200M+ annual buyers, 10K+ vendors, 2,000+ categories.
- **Implication for B2B SaaS GEO:** four ranking grids collapse into one. Being absent on G2.ai is now ~4× costlier post-merger. Re-audit category badges and review counts.

### 2026 (Spring Spotlight) — HubSpot acquires XFunnel, ships native AEO tools
- HubSpot AEO Grader (free entry-point diagnostic).
- Marketing Hub now ships native AEO module.
- HubSpot Traffic Analytics labels new contacts **"LLM Referred"** — built-in attribution channel.
- **Implication:** for HubSpot users, AI-referred traffic measurement is now a built-in channel — no custom GA4 setup required.

---

## Measurement / tooling deltas

### 2026-01 — Microsoft AEO/GEO three-data-source guide
- Microsoft Jan 2026 AEO/GEO guide formalizes the three Copilot data inputs:
  1. Crawled Data
  2. Product Feeds / APIs (Microsoft Merchant Center for ecom; Azure for SaaS)
  3. Live Website Data
- **Implication:** Copilot optimization is multi-channel; product feeds matter for ecom even if you don't run Bing Shopping ads.

### Ongoing — GSC AI-Mode quirk
- AI Mode impressions and clicks are folded into Google Search Console *Web* totals.
- **No separate filter as of May 2026.**
- **Implication:** treat GSC totals as polluted until Google ships a separator. Audit findings should never assume GSC clicks reflect classic SERP behavior.

---

## Concentration / market structure deltas

### Top-30 domain concentration (Indig + 5W)
- **Top 10 domains take 46% of citations** on a topic.
- **Top 30 take 67%** (Indig).
- **Top 15 domains hold 68% of all AI citations** across major engines (5W index).
- **Implication:** if your topic's "30 seats" are filled by Wikipedia, .gov, and top-3 publishers, you cannot brute-force in. Pivot to entity establishment OR pick a less concentrated topic.

### AIO citation source breadth (mid-2025 → Q1 2026)
- **38% of AIO citations come from outside the top-10** (down from ~76% mid-2025).
- **82% from deep pages**, not the homepage.
- **Implication:** classic SEO ranking is now necessary but not sufficient. Deep pages with original data outrank homepage dominance.

### Freshness > Domain Authority
- ConvertMate: content updated within 30 days gets **3.2× more AI citations**.
- Domain authority shows a **negative correlation** with AI citations.
- **Implication:** the freshness loop is the highest-leverage tactical move for established sites with stale content.

---

## Format / structure deltas

### Word-count sweet spots (vertical-dependent)
- SaaS / editorial: 5,000–10,000 words. Pages >20K characters average 10.18 citations vs 2.39 for <500 chars.
- **Finance INVERTS** the rule — peaks at 5–10K words, sometimes <2K.
- Regulated (legal / health): ≤2K words preferred. YMYL caution.
- Source: Indig 1.2M-ChatGPT-citation analysis.

### Ski-ramp confirmed
- 44% of ChatGPT citations come from the first third of the page (Indig).
- **Implication:** front-loaded BLUF + dense first-third content is now table-stakes.

### Princeton four highest-lift moves (KDD 2024, still load-bearing)
1. Cite Sources (~+40%)
2. Statistics Addition (~+37%)
3. Quotation Addition (~+30%)
4. Authoritative Tone (~+25%)

Keyword stuffing tested **below baseline** — still true.

### AutoGEO (arXiv:2510.11438, Oct 2025)
- Extends Princeton with learned preference rules.
- No existing competitor skill references this.
- **Implication:** this is the one citeable academic update beyond Princeton — useful for honesty/credibility framing.

---

## Refresh checklist for next pass (target: 2026-06-08)

- [ ] Re-pull Cloudflare Radar Q2/Q3 2026 data
- [ ] Re-check Profound longitudinal citation data
- [ ] Verify ChatGPT ads expansion to other tiers / regions
- [ ] Check for new engine launches (Apple Intelligence, Anthropic web search if rolled out)
- [ ] Re-pull Indig Growth Memo for new data points
- [ ] Re-check Pedro Dias / Aleyda / Mike King for new artifacts
- [ ] Verify the LinkedIn / YouTube / Reddit citation share numbers haven't shifted again
- [ ] Check for Wikipedia citation rebound on ChatGPT (was at <20% on ChatGPT as of Q1 2026)

If any of the above shows a meaningful change, update the relevant section AND bump the "Last refresh" date at the top.
