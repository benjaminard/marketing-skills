---
name: story-grader
description: >-
  Grade the quality of a B2B business story, narrative, or pitch on a 1–100
  scale using a research-backed, weighted 10-dimension rubric. Use whenever the
  user asks to grade, score, rate, evaluate, critique, or assess a business
  story, brand story, founding story, strategic narrative, pitch, positioning
  narrative, landing-page story, About page, sales narrative, or any
  story-driven marketing copy, or asks "how good is this story," "is this
  story working," or "what would make this story better." Returns a headline
  score + verdict band, a weighted dimension breakdown, gating flags, and the
  ranked highest-leverage fixes. Pair with your own brand and product
  skills for company-specific facts and tone. The full research basis lives in
  references/research-basis.md.
---

# Story Grader

A scoring engine that grades a B2B business story 1–100 against ten evidence-weighted dimensions, then returns a verdict and the highest-leverage fixes. It mirrors how Hollywood "coverage" grades scripts (concept/structure/character → Pass/Consider/Recommend): multi-dimension, weighted, banded, with one headline verdict.

The research behind every weight, band, and lever is in `references/research-basis.md`. Read it when you need the citation behind a fix (Raskin, Dunford, Miller, McKee, Heath, Cialdini, Binet/Field, Zak, Berger, Green & Brock). The summary below is enough to grade.

## Donald Miller's simple definition (the story spine every grade must check)

Donald Miller's one-sentence definition of a story is the baseline every artifact is held to:

> **A character who wants something encounters a problem before they can get it. At the peak of their despair, a guide steps into their life, gives them a plan, and calls them to action. That action helps them avoid failure and ends in success.**

Stripped to its simplest: **a character who wants something and overcomes conflict to get it.**

This is the spine. Before scoring the ten dimensions, locate the spine in the artifact and judge whether a first-time reader could state it back **super clearly**:

- **Character:** who is the hero? (Must be the *customer*, not the brand.)
- **Wants:** what specific thing do they want?
- **Problem:** what conflict blocks them?
- **Guide:** how does the brand show up as the guide (empathy + authority)?
- **Plan:** what's the simple path forward?
- **Call to action:** what's the one clear next step?
- **Stakes:** failure avoided / success reached.

If any of these seven beats is missing or muddy, the story is not clear, and clarity is non-negotiable: "if you confuse, you lose." Name every missing or fuzzy beat explicitly in the grade. The spine clarity check is the lens you carry through all ten dimensions, not a separate score: it maps onto Dim 1 (through-line), Dim 2 (customer-as-hero), Dim 3 (problem/stakes), Dim 5 (clarity), and Dim 9 (CTA).

## The core belief that shapes the weighting

B2B is **not** an exception to emotion. The strongest evidence (Binet & Field's IPA Databank work for the LinkedIn B2B Institute: emotional strategies drive ~7x more very-large long-term business effects than rational ones; System1: ~75% of B2B ads score ≤1 star emotionally) says most B2B storytelling is emotionally inert, and emotion is a real differentiator. So emotion is weighted heavily even for "serious" B2B copy, while a rational proof + CTA layer is still required for conversion. Also: ~95% of buyers aren't in-market at any time (the 95-5 rule), so a foundational story must build durable memory and emotion, not just rational activation.

## How to grade

1. **Get the artifact and its type.** Ask for the story text if not provided. Note the asset type (website/About page, founding story, strategic narrative, pitch deck, sales email, social post, proposal), it tunes the weights (see "Asset-type weighting").
2. **Locate the story spine first.** Before any dimension scoring, walk Miller's seven beats (character / wants / problem / guide / plan / CTA / stakes) and confirm a first-time reader could restate the spine super clearly. Note every beat that is missing, vague, or where the brand has hijacked the hero role. This check feeds Dims 1, 2, 3, 5, and 9 below.
3. **Score each of the 10 dimensions 1–10** against the anchored bands. Calibrate to the middle: most real stories land at 5–6 per dimension. Reserve 9–10 for genuinely exceptional, differentiated execution. Be a tough, specific grader, not a flatterer.
4. **Multiply each raw score by its weight, sum to a 1–100 total.** (Weights sum to 100, so weighted total = Σ(raw/10 × weight).)
5. **Apply gating caps** (below), these can cap the verdict regardless of total.
6. **Map total to a verdict band.**
7. **Rank fixes by `weight × (10 − raw)`**, biggest available score recovery first.
8. **Output in the required format** (below), leading with the single highest-leverage fix (BLUF).

## The 10 dimensions and weights

| # | Dimension | Weight | What it tests |
|---|-----------|--------|---------------|
| 1 | **Strategic through-line & positioning** | 15 | One repeatable idea; names a real change in the world + an old-mindset enemy (not a competitor); answers "why us vs. the alternatives, including doing nothing"; differentiated value is explicit. |
| 2 | **Customer-as-hero clarity** | 13 | Customer is unmistakably the hero with a specific desire; brand is the guide showing empathy + authority; "what's in it for me" lands in the first beats. |
| 3 | **Problem, stakes & conflict/tension** | 12 | External + internal + philosophical problem; a genuine gap between expectation and reality; real stakes for inaction. |
| 4 | **Emotional resonance** | 13 | A specific *high-arousal* emotion tied to the buyer's internal stakes (ambition, fear of failure, relief, status, belonging); a "me too" recognition moment; character-driven enough to build trust. |
| 5 | **Clarity & cognitive fluency** | 11 | A non-expert could restate the core idea after one read; concrete, specific, single through-line, no jargon (beats the curse of knowledge); plain-English readability (grade 6 to 9, sentences averaging under 20 words, short words). See "Readability check" below. |
| 6 | **Hook & opening** | 8 | The opening creates a specific curiosity gap / inciting tension in the first beats (first three seconds for video). |
| 7 | **Transformation & promised land** | 8 | Vivid before→after; a clear, desirable success state the reader can picture. |
| 8 | **Credibility & proof** | 8 | Authority + social proof + concrete specifics, *woven into* the narrative, not bolted on; no over-claiming. |
| 9 | **Call to action & conversion path** | 7 | One explicit, low-friction next step (direct + transitional); not buried, not absent. |
| 10 | **Memorability & transmissibility** | 5 | A portable through-line, a surprising element, social currency (sharing it makes the sharer look smart). |

Dimensions 1–5 (emotion + through-line + customer-as-hero + clarity + stakes ≈ 64 of 100) are the load-bearing core. Most score recovery lives there.

## Readability check (feeds Dimension 5)

Clarity (Dim 5) is partly measurable, so measure it, don't just eyeball it. Before scoring Dim 5, estimate the readability and note where the copy breaks the targets:

- **Flesch-Kincaid grade level.** Target 6 to 8 for marketing and persuasion (most B2B story artifacts), up to 9 for a general audience. Above grade 10 to 12, drop the Dim 5 score: the curse of knowledge has won.
- **Average sentence length 14 to 20 words, 15 ideal.** Flag any sentence over 25 words. One main idea per sentence.
- **Short words.** A three-plus-syllable word where a plain one exists is a Dim 5 deduction.
- **Active voice.** Heavy passive voice (over about 10% of sentences) reads as corporate fog and lowers Dim 5.

Why this is a score and not just a style note: easy-to-process prose is judged more true, more trustworthy, and more persuasive (processing fluency); needlessly complex vocabulary makes the writer seem less intelligent (Oppenheimer 2006). A reader who has to work to decode the sentence never reaches the story. The full evidence basis is in `references/simplicity-research.md` (targets, mechanism, the 2024 RCT, and the staged rubric).

Necessary but not sufficient. A 2024 RCT of about 2,235 adults found that lowering grade level alone did not improve comprehension or trust. So a story can hit the readability targets and still fail Dim 5 if the through-line is muddy or the logic skips a step. Readability is a floor for Dim 5, not the whole score. Reward it when present, but keep grading coherence, concreteness, and the spine.

## Anchored bands (apply to every dimension)

- **1–2 (Absent/Broken):** element is missing or actively counterproductive.
- **3–4 (Weak):** present but generic, vague, or misexecuted.
- **5–6 (Competent/Average):** functional, on-brief, unremarkable, where most stories land.
- **7–8 (Strong):** clearly above average; the lever is doing real work.
- **9–10 (Exceptional):** best-in-class; memorable, differentiated, evidence-aligned.

Each dimension's 1-vs-10 contrast is spelled out in `references/research-basis.md` ("The Recommended Rubric"). Pull it when a score needs a precise anchor.

## Gating caps (can override the total)

- If **Dim 4 (emotion)** OR **Dim 1 (through-line)** ≤ 4 → cap the verdict at "Competent" (these are load-bearing).
- If **Dim 9 (CTA)** ≤ 2 → flag **"will not convert"** even if the narrative is strong.
- If **Dim 5 (clarity)** ≤ 3 → flag **"clarity gate failed"**, nothing else lands if the reader is confused.
- If **the story spine is not super clear** (any of Miller's seven beats, character / wants / problem / guide / plan / CTA / stakes, is missing or muddy, or the brand is cast as the hero instead of the customer) → flag **"spine unclear"** and cap the verdict at "Competent". A reader who cannot restate the spine after one read does not have a working story, no matter how polished the prose.

## Verdict bands

- **90–100, Exceptional / "Recommend":** publish; best-in-class on the load-bearing levers.
- **75–89, Strong / "Consider":** ship with targeted polish on 1–2 dimensions.
- **60–74, Competent:** workable foundation, underperforming on emotion, through-line, or clarity; revise before heavy distribution.
- **40–59, Weak:** structural problems on multiple core dimensions; rewrite.
- **Below 40, Broken:** brand-as-hero, feature-dump, no stakes, no ask; start over.

## Asset-type weighting (optional tuning)

Default weights fit website/foundational stories. Adjust before scoring when the asset clearly differs, and say so:
- **Social posts:** raise Hook (6) and Memorability (10); lower Proof and CTA.
- **Proposals / sales decks:** raise Proof (8) and CTA (9); the JOLT "no decision" data makes acknowledging the status quo/alternatives and naming differentiated value critical here.
- **Website / About pages:** default weights.

## Grade functions, not formulas

Reward the underlying *jobs* (problem salience, tension, vision, proof, ask), not rigid adherence to PAS / AIDA / SB7. Good storytelling in any structure should score well. A story can be gamed by formulaic adherence with no real resonance; keep a qualitative authenticity check and call it out when copy is technically complete but emotionally hollow.

## Required output format

1. **BLUF: the single highest-leverage fix**, stated first in one line.
2. **Headline 1–100 score + verdict band** (plus any gating flag triggered).
3. **Story spine check (Miller):** one line per beat (character, wants, problem, guide, plan, CTA, stakes), each marked clear / vague / missing, so it's obvious at a glance whether the spine is super clear. Call out anything fuzzy or any brand-as-hero hijack.
4. **Weighted breakdown table:** each dimension's raw 1–10, weight, weighted contribution, and a one-line "why."
5. **Top 3 improvement levers**, ranked by `weight × gap-to-10`, each with a concrete, evidence-named fix (e.g., "Name the enemy as an old mindset, not a competitor" per Raskin).

## Honest limits to keep in mind

Some pillars are practitioner heuristics, not peer-reviewed science (StoryBrand, Raskin, Pixar/Vonnegut, PAS/AIDA), lean the *weighting* on the empirically grounded ones (Cialdini, transportation theory, Binet/Field, Heath, Berger). The identifiable-victim effect failed a 2023 preregistered replication, so treat "one vivid protagonist beats statistics" as a craft heuristic, not a law. The 7x emotion figure, the ~75% one-star result, and the 95-5 rule are industry research (directionally strong, widely cited, not journal-grade). Weights are a defensible starting point, tune against real engagement/conversion data over time. Full caveats in `references/research-basis.md`.
