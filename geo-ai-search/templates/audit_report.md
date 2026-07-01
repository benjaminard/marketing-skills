# GEO Audit — [BRAND / DOMAIN]

**Audited:** [DATE]
**Audit type:** Full / Quick / Pillar-specific
**Engines in scope:** ChatGPT, Claude, Perplexity, AI Overviews, AI Mode, Gemini, Copilot

---

## 0. Honesty preamble

AI search is probabilistic. The same prompt produces different answers across sessions, users, temperatures, model versions, and days (Pedro Dias, *The Whole Point Was the Mess*). This audit reports observable retrieval-layer signals and produces **expected lift bands**, not deterministic ranking promises. Foundation models are frozen between training cuts — optimization affects retrieval and citation choice, not model weights (Peec AI).

Vendor-published numbers (AirOps's 13% schema lift, Discovered Labs' 23×, AthenaHQ's 30-day showdown) are treated as illustrative only.

---

## 1. Audit scores (with confidence bands)

Each pillar 0–20. Total 0–100. Always reported as `score ± band, p=confidence`.

| Pillar | Score | Confidence | Top gap |
|---|---|---|---|
| Be retrievable | __ ± _, p=_._ | | |
| Be answer-shaped | __ ± _, p=_._ | | |
| Be an entity | __ ± _, p=_._ | | |
| Be co-cited | __ ± _, p=_._ | | |
| Measure honestly | __ ± _, p=_._ | | |
| **TOTAL** | **__ ± _, p=_._** | | |

Confidence rubric:
- **p=0.8** — direct observation (robots.txt fetched, schema parsed, pages crawled)
- **p=0.6** — sampled observation (5–10 pages tested, 10-prompt visibility sweep)
- **p=0.4** — inferred from external data (citation-share studies, vendor benchmarks)
- **p=0.2** — speculative (engine behavior in unobserved conditions)

---

## 2. Retrievability findings

**robots.txt status:** [found / missing]

**Crawler matrix vs Q2 2026 default stance:**

| UA | Default | Current | Action |
|---|---|---|---|
| GPTBot | block | _ | _ |
| OAI-SearchBot | allow | _ | _ |
| ChatGPT-User | allow | _ | _ |
| ClaudeBot | block | _ | _ |
| anthropic-ai | block | _ | _ |
| Claude-Web | allow | _ | _ |
| PerplexityBot | allow | _ | _ |
| Perplexity-User | allow | _ | _ |
| Google-Extended | block | _ | _ |
| Googlebot | allow | _ | _ |
| Bingbot | allow | _ | _ |
| Applebot | allow | _ | _ |
| Applebot-Extended | block | _ | _ |
| CCBot | block | _ | _ |
| Bytespider | block | _ | _ |
| Amazonbot | allow | _ | _ |

**llms.txt:** [present / absent / malformed]

**Sitemap:** [present / absent]

**SSR / JS-heavy gaps:** [list any pages where the meaningful content is JS-rendered and unlikely to be parsed by AI crawlers]

**Cloudflare/Perplexity stealth-crawler note:** Perplexity has been documented to crawl under undeclared UAs and rotating IPs (Cloudflare, Aug 2025). robots.txt alone cannot enforce a Perplexity block. If Perplexity blocking is a goal, add WAF / fingerprint-based rules.

---

## 3. Answer-shape findings (sample of 5 pages)

| URL | Word count | BLUF (40-120w) | Ski-ramp 0-3 | 40-120w paras % | Stats / 1k | Quotes | Freshness |
|---|---|---|---|---|---|---|---|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

**Princeton KDD 2024 lift moves to apply (in priority order):**
1. Cite Sources (~+40% visibility)
2. Statistics Addition (~+37%)
3. Quotation Addition (~+30%)
4. Authoritative Tone (~+25%)
5. Avoid keyword stuffing — tested *below baseline*.

**Word-count fit:** [SaaS/editorial 5-10K words; finance INVERTS, target 5-10K or <2K; ecom variable]

---

## 4. Entity findings

| Signal | Status |
|---|---|
| Wikidata item exists | yes / no — [Q-ID if yes] |
| Wikipedia article exists | yes / no |
| Schema.org Organization on homepage | yes / no |
| sameAs chain length | _ entries |
| sameAs links to Wikidata | yes / no |
| sameAs links to Wikipedia | yes / no |
| sameAs links to LinkedIn / Crunchbase / GitHub / G2 / YouTube | _ of 5 |
| Brand name consistent across 7+ authoritative sources | yes / no |
| Knowledge Panel triggered (Google "[brand]") | yes / no |

**If no Wikidata item:** the entity-establishment workflow comes BEFORE on-page optimization. Sequence: Wikidata item (P31 + P279 + P856) → 7+ authoritative source mentions → Wikipedia article (if notability threshold met) → sameAs chain → on-page schema.

---

## 5. Co-citation findings

| Channel | 2026 weight | Current presence | Gap |
|---|---|---|---|
| YouTube (~16%, #1 cited domain Q1 2026) | high | | |
| LinkedIn (~14% on ChatGPT/AI Mode; creators > pages, 59% creator share) | high | | |
| Reddit (~10% — collapsed on ChatGPT Sept 2025; still strong on Perplexity / AIO) | medium | | |
| Wikipedia (collapsed on ChatGPT to <20%; strong on Perplexity / Gemini) | medium | | |
| G2 (post-Capterra/SoftwareAdvice/GetApp consolidation Feb 2026) | high for B2B SaaS | | |
| Trade press (NYT / Forbes / NIH — Claude favors legacy journalism) | medium | | |
| Industry-specific UGC (Stack Overflow, Dribbble, Behance, etc.) | varies | | |

---

## 6. Visibility sample (10 prompts × 7 engines)

| Prompt | ChatGPT | Claude | Perplexity | AIO | AI Mode | Gemini | Copilot |
|---|---|---|---|---|---|---|---|
| 1. | cited / not / position | | | | | | |
| 2. | | | | | | | |
| 3. | | | | | | | |
| 4. | | | | | | | |
| 5. | | | | | | | |
| 6. | | | | | | | |
| 7. | | | | | | | |
| 8. | | | | | | | |
| 9. | | | | | | | |
| 10. | | | | | | | |
| **% cited** | _% | _% | _% | _% | _% | _% | _% |

**Citation Rate (composite):** _% across 70 engine-query pairs.
**Share of Voice vs top 3 competitors:** _.
**Confidence band:** ± _% (n=10 is low; recommend n=50+ for stable share-of-voice).

---

## 7. Prioritized 30-day plan

Ordered by `(expected lift × confidence) / effort`. Each item carries an expected band and a confidence note.

### Week 1 — retrievability + entity foundation
- [ ] Item 1: [action]. Expected: [+_% to +_%, p=_._]. Effort: [S/M/L].
- [ ] Item 2: [action]. Expected: [_]. Effort: [_].

### Week 2 — answer-shape on the top 5 pages
- [ ] [action]
- [ ] [action]

### Week 3 — co-citation moves
- [ ] [action]
- [ ] [action]

### Week 4 — measurement + freshness loop
- [ ] [action]
- [ ] [action]

---

## 8. Stop conditions / decisions

- ☐ Page already scores ≥85/100 AND ranks classic top-10 → STOP optimizing this page.
- ☐ Top-30 citation share held by ≥3 unmovable domains AND no Wikidata item yet → PIVOT to entity establishment first.
- ☐ Page is finance/legal/regulated AND >10K words → SHRINK to 5-10K or <2K (Indig finance inversion).
- ☐ Topic's "30 seats" filled by entities you cannot displace in 90 days → PICK A DIFFERENT TOPIC.

---

## 9. What this audit deliberately did NOT promise

- No specific citation count target. Citations are probabilistic.
- No deterministic per-engine ranking promise.
- No reliance on llms.txt as a primary citation lever (ALLMO 2026: unproven).
- No reliance on vendor self-published lift numbers as load-bearing evidence.
- No promise that GSC's *Web* totals are clean (they include AI Mode without a filter).

---

## 10. Measurement next steps

| Tool | Why | When |
|---|---|---|
| HubSpot AEO Grader | free baseline | now |
| GSC + GA4 with AI-referral channels | first-party | now |
| Otterly ($27-79/mo) or Peec AI (€89/mo+) | per-engine citation tracking | when budget exists |
| Profound or AirOps | enterprise multi-engine + content ops | when scaling |
| Ahrefs Brand Radar / Semrush AI Toolkit | if already on those stacks | now |

KPIs to track monthly:
- Citation Rate (% of buyer queries where you appear, per engine)
- Share of Voice vs named competitors
- Sentiment + Position when cited
- AI-referred MQL/SQL volume (HubSpot "LLM Referred")
- Pipeline contribution from AI-referred sessions

---

*Generated by `geo-ai-search` skill. Refresh refs/changelog_2026.md monthly.*
