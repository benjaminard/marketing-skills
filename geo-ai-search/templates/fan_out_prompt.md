# Query Fan-Out Prompt Template

Mike King's 9 synthetic query types, derived from Google's *Search with Stateful Chat* patent (US 12,242,548 B2). AI Mode generates these synthetics from a single user query before retrieval. Optimizing for the *seed* query alone is not enough — coverage across the fan-out is the actual visibility surface.

This is the only public alternative to ipullrank.com/tools/qforia. Run it directly in Claude — no Python needed.

## How to use

Paste the prompt below into Claude. Replace the `[SEED QUERY]` and `[CONTEXT]` placeholders. Claude returns a structured fan-out you can use to:

1. Audit which fan-out queries already have coverage on your site
2. Identify content gaps (synthetics with no matching page)
3. Brief writers on the *exact* sub-questions a piece needs to answer
4. Build comparison/Recent/Personalized/Reformulation variants for your top topics

## The prompt

```
You are simulating Google AI Mode's query fan-out (per US 12,242,548 B2,
"Search with Stateful Chat"). Given a seed query and user context,
generate 9 synthetic queries — one for each fan-out type Google's
patent describes:

  1. Related — adjacent topics the user is likely curious about
  2. Implicit — questions the user did not ask but probably wants
     answered to fully resolve their intent
  3. Comparative — competitor / alternative / vs queries
  4. Recent — time-sensitive variants (this week / 2026 / latest)
  5. Personalized — variants conditioned on the user's segment
     (role, vertical, region, deployment size)
  6. Reformulation — the same intent rephrased in 2-3 ways a different
     persona would phrase it
  7. Entity-Expanded — variants that pull in named entities
     (specific products, people, organizations) related to the seed
  8. Procedural — how-to / step-by-step variants
  9. Verification — fact-check / "is it true that" / safety variants

For each, output:
- query: the synthetic query as a real user would type it
- intent_class: informational | navigational | commercial | transactional
- likely_engines: which AI engines (ChatGPT, Claude, Perplexity, AIO,
  AI Mode, Gemini, Copilot) would receive this and which sources they
  would prefer
- coverage_test: a 1-line check the auditor can run on the site
  ("does any page answer this in the first 80 words?")

Output as a markdown table with columns: # | Type | Query | Intent |
Likely engines | Coverage test.

Then, after the table, list:
- 3 content gaps the fan-out reveals
- 1 "entity establishment" move (Wikidata/Wikipedia/sameAs) that would
  lift coverage across multiple synthetics at once
- 1 measurement plan: which 3 synthetics are highest-ROI to track
  monthly via Profound / Peec / Otterly / Brand Radar

SEED QUERY: [SEED QUERY]

CONTEXT:
- Brand / site: [BRAND or domain]
- Category: [CATEGORY, e.g. "B2B SaaS for revenue ops"]
- Primary audience: [PERSONA, e.g. "VP Marketing at Series B-D SaaS"]
- Top 3 competitors: [LIST]
- Region / market: [REGION]
- Date context: [TODAY'S DATE]

Honesty constraint: you are simulating a fan-out, not generating it
from Google's actual model. Treat synthetics as directional. Mark any
synthetic where you are <50% confident with a "low-confidence" tag.
```

## Example seed → fan-out (reference output shape)

Seed: `best CRM for early-stage startups`

| # | Type | Query | Intent | Likely engines | Coverage test |
|---|---|---|---|---|---|
| 1 | Related | "what should a startup look for in a CRM" | Informational | ChatGPT, Perplexity (UGC-favored) | Does the page open with a 60-80 word direct answer to this? |
| 2 | Implicit | "when is a startup too early to need a CRM" | Informational | Claude, AIO | Is there a section answering "when do you need a CRM" with a clear threshold? |
| 3 | Comparative | "HubSpot vs Pipedrive for 5-person startup" | Commercial | ChatGPT, AI Mode | Comparison table present? |
| 4 | Recent | "best startup CRM 2026" | Commercial | ChatGPT, AIO (freshness-weighted) | Does the page have dateModified within 13 weeks? |
| 5 | Personalized | "CRM for solo founder doing outbound" | Commercial | ChatGPT (LinkedIn creator content), Perplexity (Reddit) | Is there a use-case variant for this persona? |
| 6 | Reformulation | "free CRM that won't slow us down later" | Commercial | ChatGPT | Does the page address scaling/migration pain? |
| 7 | Entity-Expanded | "is HubSpot for Startups program worth it" | Commercial | ChatGPT, Perplexity | Named-entity coverage of the program? |
| 8 | Procedural | "how to set up a CRM in week 1" | Informational | Claude, Gemini | Step-by-step section with HowTo schema? |
| 9 | Verification | "is HubSpot really free" | Informational | All | Direct yes/no answer in first 80 words? |

## Embedding into the audit flow

When the user asks for a GEO audit, run this fan-out *before* the page-content audit. The output of the fan-out becomes the **coverage rubric** the page audit scores against. This is what the doc means by "diagnostic-first": the audit knows what queries to test against, not just what schema to look for.

## Honest caveat

This prompt simulates the fan-out behavior described in Google's patent. It is not a call to Google's actual model. AI Mode's true synthetic-query generation is a black box. Use this as a *coverage-planning tool*, not as a deterministic prediction of which synthetics will fire on a given query.
