---
name: story-to-page
description: Translate a finished business story into a single-page website experience (B2B landing page or homepage). Use this skill whenever the user has a crafted story, narrative, or positioning and wants to turn it into a web page, landing page, homepage, hero section, or single-page site. Trigger when the user says "turn this story into a landing page," "build a page from this," "lay this out as a website," "write the homepage," "make this a hero section," or hands over a finished narrative and asks for page structure, headers, sections, or web copy. This skill governs message architecture, section sequencing, headers, copy amount, show-don't-tell, proof placement, and conversion logic. It does NOT govern visual styling or CSS: pair it with the frontend-design skill for the actual build. It includes a 1-100 grading rubric for iterate-to-threshold loops. For crafting the story in the first place, that happens before this skill runs.
---

# Story to Page

This skill takes a finished business story and lays it out as a single scrolling web page. The story is the input. A structured, scannable, conversion-ready page is the output: section architecture, headers written as a narrative spine, calibrated copy, shown-not-told proof, and a clear conversion path.

It governs **message architecture and copy**, not visual design. Hand the visual build to the `frontend-design` skill. This skill decides what each section says and why; that skill decides how it looks.

It includes a **1-100 grading rubric** (see the end). The rubric grades how well the page renders the story so the page can be scored, improved, and re-scored in a loop until it clears a threshold.

---

## The one rule everything hangs on

**A web page is a story told through scroll, but read as a skim.**

Two facts from the research, always in tension:

1. **People scan, they don't read.** Users read at most ~20-28% of the words on a page (Nielsen). They move in an F-pattern, a layer-cake pattern (heading to heading), or a spotted pattern (hunting for a number or link). Real reading is rare and has to be earned.

2. **Attention is front-loaded but scroll is earned.** ~57% of viewing time happens above the fold; ~81% in the first three screenfuls (NN/g eye-tracking). People scroll only when the current section promises that more value sits below (information scent).

So a linear story (unfolds in time, assumes you read in order) has to become a spatial page (user-controlled, mostly skimmed). The translation job is to make the page **survivable as a skim and rewarding as a read**: front-load the hook, make every section self-contained, sequence them into a rising arc, and make the headers alone tell the whole story.

---

## Before you build: confirm the inputs

You need a finished story with these beats. If any are missing, flag it before laying out the page, because you cannot translate what isn't there.

- **Protagonist** (the customer as hero, specific: role, company type)
- **Hook** (the tension that grabs attention)
- **Problem and stakes** (external problem, internal problem, cost of inaction)
- **Promised land** (the transformation, the after-state)
- **The guide's answer** (what the product does, the differentiated value)
- **Proof** (specific, named, quantified evidence)
- **The ask** (the next step that moves the hero forward)

---

## Step 1: Pick the mode

| | **Landing page** | **Homepage** |
|---|---|---|
| Goal | One conversion goal | Orient many audiences, route them, build trust |
| Traffic | Paid / campaign (known intent) | Organic / direct (mixed intent) |
| Navigation | Stripped (logo only) | Full nav |
| Attention ratio | Aim for ~1:1 (one page, one action) | Primary + secondary CTA; many links is fine |
| Story scope | One story, end to end, message-matched to the ad | The spine of the story, plus doors to deeper stories |
| Awareness | Usually one stage | All stages at once |

A landing page tells **one** story start to finish. A homepage tells the **spine** and offers doorways. If campaign traffic is being pointed at a homepage, recommend a dedicated landing page instead.

---

## Step 2: Build the architecture (before any copy)

Map the story's beats onto this section spine. This is the default high-converting sequence and it mirrors a narrative arc top to bottom.

1. **Hero** — hook + promised land + primary CTA + the single strongest trust signal. (Story: protagonist + hook + promised land)
2. **Problem / agitation** — name the external and internal problem, show the cost of inaction. (Story: problem + stakes)
3. **Solution / value proposition** — the guide's answer, what it is, why it's different. (Story: the turn)
4. **How it works** — a simple 3-step plan. Simplicity reduces perceived risk. (Story: the path)
5. **Benefits as proof** — laddered feature to advantage to benefit, each one shown with specifics. (Story: transformation, demonstrated)
6. **Social proof** — testimonials and case studies with real metrics. (Story: others who crossed over)
7. **Objection handling / FAQ** — neutralize the friction and the fear. (Story: overcoming the last doubt)
8. **Risk reversal** — guarantee, free trial, "no credit card," placed beside the final CTA. (Story: lowering the cost of the leap)
9. **Final CTA** — the resolution, the single next step. (Story: the ask)

Not every page needs all nine. Most-aware, low-risk pages collapse several. Unaware, high-commitment B2B pages need all of them and more depth. Adjust by Step 4.

**Place the heaviest emotional beats where attention is highest.** Problem/stakes and promised land belong in the top 40% of the page. Proof and risk reversal carry the lower-attention zone.

---

## Step 3: Write the header spine first

This is the most important move in the whole skill.

Because users scan heading to heading (the layer-cake pattern is the most effective way they scan), **a stranger should understand the entire story by reading only the H1 and H2s.** Write the headers before any body copy and test them in isolation.

Rules for headers:

- **Front-load the information.** Put the meaningful words first. People read the first few words of a heading and move on. "Onboard a client in a day" beats "A faster way to handle the onboarding process."
- **Advance the story, don't label the feature.** "Built for scale" labels a feature and says nothing. "Stop losing deals to slow onboarding" carries a story beat. Each header should move the narrative one step.
- **Be specific and falsifiable.** Vague headers get skipped. Concrete headers get read.
- **Carry the through-line.** Read top to bottom, the headers should form a coherent arc: who it's for, the problem, the turn, the transformation, the proof, the ask.

**The skim test (gate):** strip the page to its headers. If someone reads only those and cannot retell the story (who, problem, transformation, proof, ask), rewrite the headers before writing a word of body copy. Do not proceed until the headers pass.

---

## Step 4: Calibrate copy length to awareness

There is no fixed word count. Length is a function of how aware the visitor is and how big the decision is.

Use **Schwartz's five stages of awareness**: Unaware → Problem-aware → Solution-aware → Product-aware → Most-aware. The less aware, the more copy needed to walk them up the ladder. The more aware, the shorter the path to the CTA.

And the risk principle: **short copy wins for low-risk, emotional, impulse decisions; long copy wins for rational, high-cost, high-commitment, complex decisions.** That describes most B2B, so most B2B pages run long. But long means "as much as it takes to handle the objections," never padding.

Default rule: **as long as needed to remove doubt, as short as clarity allows.** When in doubt about a B2B page, give it room to answer questions; just make every section earn its place.

---

## Step 5: Fill the sections, shown not told

Within each section:

- **One idea per section.** Each section answers exactly one question and ends with enough open curiosity to pull the next scroll.
- **Inverted pyramid.** Conclusion first, support after. Many people read only the first line of a section.
- **Cut by half.** Write ~50% less than feels natural, then cut again. Short paragraphs (2-3 sentences), bullets, bold keywords, real numerals ("23" not "twenty-three").

**Show, don't tell.** Run every line through three questions (Harry Dry):

- **Can I visualize it?** If not, get concrete.
- **Can I falsify it?** If it can't be wrong, it can't be believed. "Cuts onboarding 40%" beats "saves time."
- **Can nobody else say it?** If a competitor could paste it on their page, it's not yours.

Three no's means rewrite. Replace adjectives with demonstration: product screenshots, before/after, data, customer quotes, specific outcome numbers. Lead with the benefit (what they feel), support with the advantage (the mechanism), put the feature last (for the detail buyers).

Source the language from the customer's own words wherever possible. The page should sound like the problem in the buyer's head, not the spec sheet in yours.

Two tests for any claim:
- **"So what?"** Ladder it until you hit a real outcome.
- **"Prove it."** Every claim gets adjacent evidence.

---

## Step 6: Place proof and CTAs

**Proof goes next to the claim it supports and next to the decision, never quarantined in one block.**

- Strongest single trust signal in the hero (a score, a marquee logo, a customer count).
- Benefit-supporting testimonials beside the benefits they prove.
- Case-study metrics near how-it-works.
- Guarantee / risk reversal beside the final CTA.

Specificity is the multiplier. A named person, title, company, and a concrete result beats generic praise every time.

**CTA rules:**

- **One goal.** On a landing page, drive everything to a single action (aim for a ~1:1 attention ratio: remove competing links and nav). A homepage can run primary + secondary.
- **First-person, value-led button copy.** "Start my free trial" beats "Submit." "Get instant access" beats "Learn more." Two to five words. Name the value, not the obligation.
- **Repeat it.** One primary CTA above the fold, then repeat roughly every screen-height down a long page, all pointing to the same action.
- **Reassure underneath.** A short trigger line ("No credit card required") lowers friction at the moment of click.

The story's resolution becomes the CTA. It is the single next step that moves the hero toward the promised land.

---

## Step 7: Clarity and friction pass

- **Cut half the words, then half again** (Krug). If a sentence isn't doing a job, it's adding load.
- **Message match.** The hero must continue the conversation the ad or link started. Mismatch bounces.
- **Don't make me think.** The page should be self-evident. No clever headers that need decoding, no jargon that needs translating.
- **Limit choices** (Hick's Law). Fewer competing actions, less decision paralysis. Chunk and group what remains.
- **Hit plain-English readability.** Target reading grade 6 to 8 (you are writing for a skimming buyer, often on a phone). Average sentence 14 to 20 words, almost never past 25, one idea each. Swap three-syllable words for short ones. Active voice. Easy-to-read copy is judged more trustworthy and more persuasive; hard-to-read copy bounces, even with a smart reader. The number is a floor, not the goal: also keep the through-line and a concrete example for every claim (a 2024 RCT found grade level alone moved nothing without coherence and concreteness). Simplify the wording, never the idea.

Clarity is persuasion. When the value is real, making it clear is most of the job.

---

## Pairing with frontend-design

Hand off a clean message architecture: the section list, the header spine, the copy per section, and the proof and CTA placements. Let `frontend-design` handle visual hierarchy, white space, type, and color. Your job is to make those choices possible by enforcing one idea per section and a clean header spine. Flag visual needs (a hero image of the product in use, a before/after slider, a metrics band) without specifying the styling.

---

# The Grading Rubric (1-100)

Score a drafted page against this rubric, output the breakdown and the single highest-leverage fix, then loop: improve, re-score, repeat until the page clears the threshold.

**This rubric grades the translation, not the story.** It assumes the input story is already good. It measures how well the page renders that story into a scannable, persuasive, conversion-ready single page. If the underlying story is weak, say so and send it back upstream rather than grading the page.

## The ten dimensions

| # | Dimension | Weight | What it measures |
|---|-----------|--------|------------------|
| 1 | Hero / above the fold | 15 | Does the first screenful land the hook, promised land, clarity, one primary CTA, and a trust signal |
| 2 | Header spine / skim test | 14 | Can a stranger retell the whole story from the headers alone |
| 3 | Show, don't tell | 13 | Specifics, falsifiable claims, demonstration over adjectives |
| 4 | Section architecture & arc | 12 | Right sections, right order, narrative arc maps onto the scroll |
| 5 | Proof placement & adjacency | 10 | Specific, named, quantified proof sitting next to claims and CTAs |
| 6 | CTA & conversion path | 10 | One goal, first-person value-led copy, repeated, low friction |
| 7 | Copy economy & scannability | 8 | One idea per section, cut tight, chunked, inverted pyramid |
| 8 | Clarity & friction | 7 | No jargon, message match, self-evident, choices limited, plain-English readability (grade 6 to 8, short sentences, plain words) |
| 9 | Awareness / length calibration | 6 | Depth matches the visitor's awareness stage and decision risk |
| 10 | Emotional arc preservation | 5 | Heaviest beats up high, scent keeps the scroll, tension survives a non-linear read |

Score each dimension 1-10, multiply by weight, sum to 100.

## The bands (apply to every dimension)

- **1-2 Absent/Broken** — missing or actively working against the page.
- **3-4 Weak** — present but generic, vague, or misexecuted.
- **5-6 Competent** — functional and unremarkable. Where most drafts land.
- **7-8 Strong** — clearly above average, the lever is doing real work.
- **9-10 Exceptional** — best in class.

Calibrate to the middle. Most real drafts score 5-6 per dimension. Reserve 9-10 for genuinely exceptional execution.

## 1 vs 10 anchors per dimension

**1. Hero / above the fold**
- *1:* Vague headline, no clear value, no obvious primary action, or a clever line that needs decoding. Fails the 5-second test.
- *10:* A stranger instantly knows who it's for, what they get (the promised land), and what to do next. One primary CTA. A trust signal anchors it. The story's hook is right there.

**2. Header spine / skim test**
- *1:* Headers label features ("Powerful platform," "Built for teams") or are decorative. Reading them alone tells you nothing.
- *10:* Read top to bottom, the headers alone retell the full story: who, problem, turn, transformation, proof, ask. Front-loaded and specific.

**3. Show, don't tell**
- *1:* Adjective soup. "Powerful, intuitive, seamless." Nothing visualizable, nothing falsifiable, nothing a competitor couldn't also claim.
- *10:* Concrete specifics, real numbers, screenshots, before/afters, customer quotes. Every claim could be proven wrong and isn't. None of it is paste-able onto a rival's site.

**4. Section architecture & arc**
- *1:* Sections in a random or feature-dump order. No problem before solution, no proof before ask. The scroll has no arc.
- *10:* Sections follow the narrative spine. Problem and promised land sit high where attention is. Each section does one job and hands off to the next. The scroll feels like a story rising.

**5. Proof placement & adjacency**
- *1:* No proof, or all of it dumped in one testimonials block far from any claim or CTA. Generic praise.
- *10:* Specific, named, quantified proof sits beside each claim it supports and beside the decision points. The strongest signal is in the hero. Risk reversal sits at the final CTA.

**6. CTA & conversion path**
- *1:* "Submit" or "Learn more," buried, competing with a dozen other links, or no CTA at all.
- *10:* One goal, near-1:1 attention ratio on a landing page. First-person, value-led button copy, repeated down the page, with a friction-reducing line underneath. The ask is the story's resolution.

**7. Copy economy & scannability**
- *1:* Dense paragraphs, multiple ideas per section, no bullets, no bold, walls of text.
- *10:* One idea per section, cut to the bone, short paragraphs, bullets and numerals where they help, inverted pyramid so the first line carries the point.

**8. Clarity & friction**
- *1:* Jargon, insider language, clever-but-confusing headers, no message match to the source ad, too many competing choices.
- *10:* A non-expert gets it on one read. Continues the conversation the ad started. Self-evident. Choices limited to what moves the visitor forward.

**9. Awareness / length calibration**
- *1:* A wall of copy aimed at most-aware buyers, or a thin page aimed at unaware ones. Length ignores the audience.
- *10:* Depth matches the awareness stage and decision risk. Unaware and high-commitment gets the full walk-up; most-aware and low-risk gets a short path to the CTA.

**10. Emotional arc preservation**
- *1:* The page is a flat feature list. Whatever emotion the story had is gone. No reason to keep scrolling.
- *10:* The story's emotional beats survive the translation. Stakes and transformation hit high on the page. Open loops and scent pull the scroll. Tension lands even if the reader jumps around.

## Gating thresholds (cap the verdict regardless of total)

- **Hero (Dim 1) scores ≤4** → cap the overall verdict at "Competent." If the first screen fails, the rest barely gets seen.
- **Header spine (Dim 2) scores ≤4** → cap at "Competent." An unscannable page fails the majority who only skim.
- **CTA (Dim 6) scores ≤2** → flag "will not convert" even if the narrative is strong.
- **Clarity (Dim 8) scores ≤3** → flag "clarity gate failed." Nothing else lands if the visitor is confused.

## Verdict bands

- **90-100 — Ship.** Best in class on the load-bearing levers. Hand to frontend-design.
- **80-89 — Ship with polish.** Strong. Fix one or two dimensions first.
- **65-79 — Revise.** Workable but underperforming on hero, header spine, show-don't-tell, or proof. Another loop before build.
- **45-64 — Rework.** Structural problems across multiple core dimensions.
- **Below 45 — Rebuild.** Feature dump, no arc, no proof, no ask. Start the translation over.

## Output format (every grade)

1. **Headline score (1-100) and verdict band.** Lead with it.
2. **The single highest-leverage fix, stated first.** The one change that recovers the most points.
3. **Weighted breakdown table:** each dimension's raw 1-10, weight, weighted contribution, and a one-line why.
4. **Top 3 fixes ranked by weight × gap-to-10**, each with a concrete, specific instruction (not "improve the hero" but "rewrite the H1 to state the promised-land outcome for [customer]; it currently labels a feature").
5. **Any gate triggered**, called out explicitly.

## Loop instructions

This is built to run in a loop until the page clears a threshold.

1. Draft the page from the story using Steps 1-7.
2. Grade it with this rubric.
3. If the score is **below your threshold (default 85 for ship-ready), or any gate is triggered**, apply the highest-leverage fix and the top-3 fixes, then re-grade.
4. Repeat until the page clears the threshold with no gates triggered.
5. Hand the cleared page to `frontend-design` for the visual build.

Rank every round of fixes by **weight × gap-to-10** so each loop spends effort where it recovers the most points. Stop looping when the marginal fix stops moving the score, not when the page is "perfect."

---

## Caveats

- Specific conversion percentages behind these rules (attention ratio, first-person CTA lift, testimonial placement) come mostly from practitioner A/B tests. They are directional, not laws. The structural principles (scan don't read, attention front-loads, headers carry the skim, clarity converts) rest on stronger usability research.
- The long-vs-short copy question is genuinely unsettled and resolves only at the level of awareness and risk. Never hardcode a word count.
- This skill governs message architecture and copy only. Visual hierarchy, white space, and color belong to `frontend-design`. Flag visual needs; don't specify styling.
- B2B pages must stand alone outside campaign context (they get forwarded internally), support self-qualification by multiple stakeholders, and often offer a lower-commitment next step for buyers who aren't ready to buy.
