# The Science of Simplicity: Optimal Clarity Targets for Explaining Complex Things — and a Grading Rubric to Enforce Them

## TL;DR
- **Aim for a Flesch–Kincaid Grade Level of 7–9 (Flesch Reading Ease 60–70) as the default target for explaining complex subjects to a general or mixed-expert audience**, with a stretch goal of grade 6–8 for marketing/persuasion and a floor of grade 5–6 only for low-literacy or safety-critical content. Per The Literacy Project/OECD PIAAC data, the average American reads at a 7th–8th-grade level, and a March 2020 Gallup analysis of US Department of Education PIAAC data found that 54% of Americans aged 16–74 read below the equivalent of a sixth-grade level — so this range maximizes reach without dumbing down ideas.
- **Lowering reading grade works because it cuts extraneous cognitive load, not because readers are unintelligent.** Experts and educated readers comprehend, retain, trust, and rate authors as *more* intelligent when prose is simpler (Oppenheimer 2006; processing-fluency research). Simplicity is a delivery property, not a content property — you simplify the *language*, not the *idea*.
- **Grade level alone is a necessary but insufficient target.** A 2024 randomized trial of ~2,235 adults (Mac et al., *J Gen Intern Med*) found that manipulating reading grade *in isolation* did not improve knowledge, reading ease, acceptability, or trust; coherence, logical flow, concrete language, and story structure matter as much as sentence and word length. The grading rubric below therefore enforces both numeric readability thresholds *and* structural/clarity checks.

## Key Findings

1. **The defensible numeric sweet spot is FK Grade 7–9 / Reading Ease 60–70**, anchored to the documented reading level of the average adult and to mass-market publishing norms.
2. **Average adults read well below their nominal education level.** US studies put the average at 7th–8th grade; 54% of US adults read below a sixth-grade equivalent. Writing to the audience's *maximum* capacity is a mistake — even PhDs prefer and learn better from simpler prose because comprehension is about cognitive load, not capacity.
3. **The best writers already write simply.** Hemingway scores ~grade 4–5; bestselling fiction clusters at grades 4–9; top newspapers target ~grade 8–11.
4. **Complex language backfires.** Oppenheimer's Ig-Nobel-winning study showed needlessly complex vocabulary makes authors seem *less* intelligent, mediated by processing fluency. Fluent (easy-to-process) text is judged more true, more trustworthy, and more persuasive (Reber & Schwarz 1999).
5. **Cognitive Load Theory and working-memory limits give the mechanism.** Reduce extraneous load; respect the ~4-chunk (Cowan) / 7±2 (Miller) working-memory ceiling by limiting ideas per sentence.
6. **The curse of knowledge is the root cause of expert overcomplication** (Heath brothers; Pinker), and is beaten only by deliberately transforming ideas — the Feynman technique being the canonical method.
7. **Stories are a comprehension and memory technology.** A 2021 meta-analysis of 33,000+ readers found narratives are understood and recalled significantly better than expository text; Donald Miller's StoryBrand operationalizes this for messaging ("if you confuse, you lose").
8. **Readability formulas have real limits** — they don't measure coherence, logic, or actual comprehension — so any rubric must pair them with structural checks.

## Details

### 1. Readability science and reading-grade targets

**Flesch Reading Ease (FRE)** scores 0–100 (higher = easier): 90–100 = ~5th grade; 60–70 = 8th–9th grade ("plain English," understood by most adults); 30–50 = college; 0–30 = graduate/professional. The companion **Flesch–Kincaid Grade Level (FKGL)** outputs a US grade directly. Formula: `FKGL = 0.39×(words/sentences) + 11.8×(syllables/words) − 15.59`. Reader's Digest scores ~65 FRE; Time ~52; Harvard Law Review low 30s. FKGL is calibrated to roughly 75% comprehension; SMOG to 100% comprehension (so SMOG runs ~2–3 grades higher).

**What grade is "ideal"?** For a general audience, the consensus target is **FKGL 7–9 / FRE 60–70**. Tools and standards converge here: Hemingway defaults to grade 9 ("the average for adults in the United States"); readability vendors recommend grade 7–9; health authorities recommend patient material at **6th–8th grade or below** — specifically, the AMA, NIH, and CDC recommend public medical information be written at no higher than an eighth-grade reading level, and the Agency for Healthcare Research and Quality recommends grade 5–6 for low-literacy audiences.

**The average adult reads at ~7th–8th grade.** Per The Literacy Project and OECD PIAAC data, "the average American reads at the 7th- to 8th-grade level." A March 2020 Gallup analysis (based on US Department of Education PIAAC data, 2012–2017) found that "more than half (54%) of Americans between the ages of 16 and 74 read below the equivalent of a sixth-grade level," equating to roughly 130 million adults with low literacy (APM Research Lab, 2022); roughly 1 in 5 reads below 3rd grade. Importantly, the PIAAC program itself discourages strict grade-level equivalence, but the practical implication holds: a large share of any general audience will struggle above 8th grade.

**Why write below the audience's maximum capacity — even for experts?** Because comprehension is governed by *cognitive load*, not raw ability. A famous 1947 split-run newspaper experiment (Donald Murphy, *Wallace's Farmer*; reported in *What Farmers Read and Like*, 1962) found that reducing an article from 9th- to 6th-grade level raised readership 43% for an article on "nylon" and 60% for an article on corn — a gain of 42,000 readers in a circulation of 275,000. Flesch and Gunning found mass-market magazines at 6th grade circulated 10×+ those at 12th grade. Lower grade level = faster reading, higher completion, better recall — for everyone.

**What top writers and outlets actually score:**
- **Hemingway**: *The Old Man and the Sea* ≈ grade 4–5. Bestselling fiction (Shane Snow/Contently analysis) clusters at grades 4–9; Rowling, Austen, King, Tolkien, Cormac McCarthy all land at pre-teen/early-teen levels; none of the literary greats analyzed wrote above 9th grade.
- **Newspapers**: historically reduced from ~16th to ~11th grade by Flesch/Gunning's work; the *Wall Street Journal* was brought from grade 14 to grade 11 (Gunning's consulting); AP-style journalism conventionally targets ~8th grade. (Estimates for the *New York Times* vary widely by method — from ~grade 8–10 in several analyses to grade 14.5 in one software-vendor analysis — which itself illustrates formula instability.)

**Other formulas:**
- **SMOG** (McLaughlin 1969): counts polysyllabic (3+ syllable) words; "gold standard" in healthcare; calibrated to 100% comprehension, so reads ~2–3 grades higher than FKGL.
- **Gunning Fog**: `0.4×(words/sentence + 100×(complex words/words))`; outputs years of education; good for business/journalism; fog index 12 = high-school senior.
- **Dale–Chall**: scores against a list of ~3,000 words familiar to 4th graders — captures *vocabulary familiarity* rather than syllable count; favored for educational materials.
- **Coleman–Liau** and **ARI**: use *characters* per word instead of syllables (easier to compute); ARI built for the US Army/typewriters; both useful for technical text and tend to give lower grades than FK on technical documents.

**Limitations and critiques (critical for rubric design):** Formulas measure only two surface proxies — sentence length and word length/syllables — and **ignore coherence, logical flow, cohesion, organization, reader background knowledge, and actual comprehension**. Britton & Gülgöz (1991) showed that repairing *semantic coherence* improved comprehension while *not* changing the readability-formula score, whereas shortening words/sentences improved the score but *not* comprehension. Texas (1990) and California (1987) banned manipulating textbooks to hit formula targets because doing so often made texts *less* readable (Armbruster et al. 1985). Coh-Metrix and Latent Semantic Analysis were developed precisely to capture the coherence dimension formulas miss. **Bottom line: hit the numbers, but never let the numbers override coherence.**

### 2. Cognitive Load Theory and comprehension

**John Sweller's Cognitive Load Theory** (1988; Sweller, van Merriënboer & Paas 2019) divides mental effort into:
- **Intrinsic load** — inherent difficulty of the material (the idea itself).
- **Extraneous load** — load imposed by *how* it's presented (bad wording, clutter, jargon). This is what writers control and must minimize.
- **Germane load** — effort devoted to building durable understanding (schemas).
The key prescription: **reduce extraneous load so working memory is freed for germane processing.** Complex sentences, jargon, and poor structure are pure extraneous load. Empirically, Sweller et al. (2019) found that reducing extraneous load reduces total cognitive load and improves learning.

**Working-memory limits** set the ceiling. Miller's "magical number seven, plus or minus two" (1956) is the famous figure, but Cowan (2001) showed the true limit — when rehearsal and chunking are controlled — is closer to **4±1 chunks**; young adults recall only 3–4 longer verbal chunks (idioms/short sentences). Implication: **limit each sentence to roughly one main idea**, because a 40-word multi-clause sentence overflows the buffer before the reader reaches the period.

**Oppenheimer's "erudite vernacular" study** (2006, *Applied Cognitive Psychology* 20:139–156; Ig Nobel Prize): across five experiments with Stanford undergraduates, deliberately swapping in longer words (e.g., from a thesaurus) made authors be judged **less** intelligent. Of 110 undergraduates polled, when asked "Have you ever changed the words in an academic essay to make the essay sound more valid or intelligent by using complicated language?", 86.4% admitted to having done so — yet the strategy backfired. The effect was **mediated by processing fluency** — and Experiment 4 showed even hard-to-read *fonts* made authors seem less intelligent. Conclusion: "write clearly and simply… and you'll be more likely to be thought of as intelligent."

**Processing fluency** research (Reber & Schwarz 1999; Alter & Oppenheimer 2009) shows that **ease of processing is misattributed to truth, quality, and trustworthiness.** Fluently processed statements are judged more true; plain-language health materials generate "more favorable evaluations, greater trust and stronger reactions." Bullock, Shulman & Huskey (2021) found narratives persuade *because* they are easier to understand — processing fluency is the mechanism.

### 3. The curse of knowledge and expert communication

The **curse of knowledge** (coined by economists Camerer, Loewenstein & Weber, 1989; popularized by Chip & Dan Heath, *Made to Stick*, 2007) is the cognitive bias whereby, once you know something, you cannot reconstruct what it's like not to know it. The Heaths illustrate it with **Elizabeth Newton's 1990 Stanford "tappers and listeners" experiment**: across 120 songs tapped out, tappers predicted the odds listeners would identify the tune were ~50%, but listeners guessed only 2.5% — just 3 of 120 songs. Their antidote is the **SUCCESs** checklist — Simple, Unexpected, Concrete, Credible, Emotional, Stories.

**Steven Pinker** (*The Sense of Style*, 2014; "Why Academics Stink at Writing") calls the curse of knowledge "the single best explanation… of why good people write bad prose." Experts think in abstract "chunks" and functional labels that are second nature to them but opaque to readers, and they fail to spell out jargon, logic, or detail. He also flags self-conscious hedging ("somewhat, comparatively"), "zombie nouns," and clichés.

**Simple vs. simplistic.** The masters' distinction: simplify the *expression* while preserving the *idea's* integrity. As Hemingway put it: "Know how complicated it is and then state it simply." Simplistic = removing necessary nuance; simple = removing unnecessary friction.

### 4. Masters of simple-yet-deep explanation

- **Richard Feynman** ("The Great Explainer"): the **Feynman Technique** — (1) pick a concept, (2) explain it in plain language as if teaching a child/freshman, (3) find the gaps where you stumble or resort to jargon, (4) return to the source and re-simplify, iterating. The animating principle (often attributed to Einstein): "If you can't explain it simply, you don't understand it well enough." Simplicity is a *proxy for understanding*; it forces active recall, elaboration, and metacognition.
- **3Blue1Brown / Wired's "5 Levels"**: exemplars of layered explanation — start concrete and visual, add complexity only as scaffolding allows.
- **Hemingway's prose principles**: short sentences, short common words, active voice, cut adjectives/adverbs. Operationalized by the **Hemingway App**, which flags hard sentences (yellow/red), passive voice, adverbs, and complex-word alternatives, and defaults to a grade 9 target.
- **Plain Language movement**: the US **Plain Writing Act of 2010** requires federal agencies to write "clear Government communication that the public can understand and use." plainlanguage.gov's Federal Plain Language Guidelines prescribe: everyday words, short sentences, active voice, personal pronouns, bullet lists, logical organization, define necessary technical terms. Over 900 plain-language laws now exist in the US; the movement is global. Pinker and the guidelines agree plain ≠ dumbed-down.

### 5. Simplicity in storytelling specifically

- **Story superiority in memory**: Mar, Li, Nguyen & Ta (*Psychonomic Bulletin & Review* 2021;28(3):732–749) conducted a meta-analysis and reported: "Based on over 75 unique samples and data from more than 33,000 participants, we found that stories were more easily understood and better recalled than essays." A 1980 UC study found narrative texts were read ~2× faster yet recalled ~2× better than encyclopedic text; narrativity correlated 0.92 with recall. Stories map onto how humans experience the world (goal-directed, causal, emotional), so they impose less extraneous load and create more retrieval hooks.
- **Donald Miller / StoryBrand**: the core thesis — **"If you confuse, you lose"; "the answer to confusion is always no."** Miller argues the brain burns ~600–800 calories/day and conserves energy by tuning out anything that isn't simple or survival-relevant: "the human brain… is drawn toward clarity and away from confusion." Communicate "at zero cognitive load"; make the customer the hero, the brand the guide; cut your message in half. Story acts as a "sense-making mechanism" that "puts everything in order so the brain doesn't have to work."
- **Simplicity ≠ loss of depth**: Miller frames it well — "Simplicity is what masters create after they've burned through the complexity insecure amateurs use to convince people they're smart." Depth is preserved through *structure and sequencing* (start shallow, lead to the deep end), concrete examples, and analogy — not through dense syntax.

### 6. Actionable thresholds and metrics (research-backed numeric targets)

| Metric | Target | Basis |
|---|---|---|
| **Flesch–Kincaid Grade Level** | **7–9** (default); 6–8 for persuasion/marketing; ≤6 for low-literacy/safety | Average adult reads grade 7–8; Hemingway default grade 9 |
| **Flesch Reading Ease** | **60–70+** ("plain English") | Standard "easy for most adults" band |
| **Average sentence length** | **14–20 words** (≤15 ideal); hard cap ~25; flag/break anything >25 | American Press Institute: 14 words ≈ >90% comprehension; 43 words ≈ <10%. Martin Cutts (*Oxford Guide to Plain English*) & Flesch recommend 15–20; GOV.UK caps at 25 |
| **Sentence-length variation** | Mix short (≤10) and medium (10–20); vary rhythm | Monotone length reduces engagement |
| **Ideas per sentence** | ~1 main idea | Cowan 4±1 working-memory limit |
| **Word length** | Prefer 1–2 syllable words; replace 3+ syllable words where a shorter synonym exists | Syllables drive FK/SMOG difficulty |
| **Passive voice** | **<10%** of sentences | Plain-language standards; MS Word/GOV.UK guidance |
| **Adverbs** | Minimize (Hemingway flags); prefer strong verbs | Hemingway/Stephen King principle |
| **Paragraph length** | Keep short; flag paragraphs >80 words on web; one idea per paragraph | Web readability/cognitive-load guidance |
| **Active voice** | **>50%** (ideally far higher) | Federal Plain Language Guidelines |
| **Jargon/complex words** | Define on first use or replace; avoid undefined acronyms | plainlanguage.gov |

**Tools:** Hemingway App (grade level via ARI-style metric; passive-voice, adverb, hard-sentence flags; default grade 9, with "Accessible"/"Default"/"Technical" modes); Microsoft Word readability statistics (FRE, FKGL, % passive); FK/FRE/SMOG/Gunning Fog/Dale–Chall/Coleman–Liau/ARI calculators; Coh-Metrix (coherence/cohesion, beyond surface formulas).

**Crucial caveat for any rubric (decision-changing):** Mac, Ayre, McCaffery, Boroumand, Bell & Muscat, "The Readability Study" (*Journal of General Internal Medicine* 2025;40(8):1820–1828) — a 4-arm online RCT conducted in Australia (31 Jul–20 Sep 2023, n≈2,235 adults) — randomized health information about sciatica and knee osteoarthritis to grade 8, 10, 12, or 14 reading levels (SMOG-revised, holding content, length, tone, and formatting constant). It found **no significant difference in knowledge (p=0.06), perceived reading ease (p=0.14), acceptability (p=0.09), or trustworthiness (p=0.60)** across the four grade levels, and no interaction with health literacy (lower grade level did not reduce literacy-related disparities). The authors concluded there is "limited value in reducing grade reading level without attention to other health literacy principles" and that readability scores "should be interpreted with caution as a proxy for plain language." **This means a grading prompt that optimizes only FK grade will hit the target while potentially failing the actual goal.** Numeric thresholds must be enforced *alongside* coherence, logical flow, concreteness, and structure checks. (Caveat within the caveat: the trial's lowest level was grade 8 — effects might differ at grade 5–6 — and it deliberately stripped out the diagrams/formatting changes that real-world simplification usually bundles in, which may explain the null result.)

## Recommendations (a staged grading rubric with iterate-to-threshold loops)

**Stage 0 — Set the target by audience.** Default FKGL 7–9 / FRE 60–70. Choose FKGL 6–8 for marketing/persuasion or broad consumer reach; FKGL ≤6 / FRE ≥70 for low-literacy, safety-critical, or ESL audiences; allow FKGL up to 10–12 *only* for genuinely expert/technical audiences, and even then enforce all structural checks.

**Stage 1 — Measure (compute and log).** FKGL, FRE, average sentence length, % sentences >25 words, % passive voice, adverb count per 100 words, average paragraph length, count of undefined jargon/acronyms, count of 3+ syllable words with simpler synonyms.

**Stage 2 — Score against thresholds.** PASS requires ALL of: FKGL within target band; FRE ≥60 (or audience-appropriate); avg sentence 14–20 words; zero sentences >35 words and <10% >25 words; passive voice <10%; active voice >50%; no undefined jargon/acronyms; paragraphs single-idea and (for web) <80 words.

**Stage 3 — Structural/coherence checks (the part formulas miss).** Verify: (a) one clear main idea per paragraph; (b) explicit logical connectives between ideas (because, so, but, therefore); (c) concrete examples or analogies for every abstract concept; (d) a narrative or problem→solution arc where appropriate; (e) the "curse-of-knowledge" test — would a smart non-expert follow every step without a gap? (f) nothing necessary to the explanation has been cut (completeness preserved).

**Stage 4 — Rewrite loop.** If any check fails, rewrite the offending segments (split long sentences; replace complex words with the simplest exact synonym; convert passive to active; add a connective, example, or analogy; define jargon) and **re-run Stages 1–3. Iterate until all numeric thresholds AND all structural checks pass**, or until further simplification would damage accuracy/nuance (the "simple, not simplistic" stop condition).

**Stage 5 — Final completeness/beauty gate.** Confirm the piece still *fully* explains the subject (no nuance sacrificed for score), reads with varied rhythm (not staccato), and uses the Feynman test: could the author defend that they understand it well enough to explain it this simply?

**Benchmarks that change the recommendation:** If the audience is verified expert-only, raise the FKGL ceiling to 10–12 but keep sentence-length, passive-voice, coherence, and jargon-definition checks. If comprehension testing (e.g., reader quizzes) shows no gain from further grade reduction — as the 2024 RCT implies below grade 8 — stop lowering grade and invest the effort in coherence, structure, and concrete examples instead.

## Caveats
- **Readability formulas are surface proxies.** They don't measure coherence, logic, argument quality, or true comprehension (Britton & Gülgöz 1991; Armbruster et al. 1985). Optimizing them in isolation can *reduce* real readability. Always pair with coherence/structure checks.
- **Causal evidence for a single "magic" grade is weak.** The strongest recent experiment (Mac et al. 2024 RCT) found grade level alone, manipulated in isolation, did not move knowledge or trust — the benefits attributed to "simplification" in older studies likely came from bundled changes (diagrams, formatting, content) rather than grade level per se.
- **Formula outputs vary by tool.** The same text can score several grades apart across calculators (and the NYT estimates above ranged from grade 8 to 14.5), and syllable counting is ambiguous. Use one consistent engine and treat scores as ranges, not precise truths.
- **Some quoted figures come from vendor/marketing sources** (Hemingway, Readable, readability-tool blogs) rather than peer-reviewed studies; the author-grade-level analyses (Shane Snow) are illustrative, not academic. The cognitive-science claims (Sweller, Miller, Cowan, Oppenheimer, Reber & Schwarz, the Mar et al. narrative meta-analysis) are peer-reviewed and robust.
- **Genre matters.** Literary fiction, poetry, and some technical/legal writing legitimately deviate from these targets; the rubric is optimized for *explaining complex things clearly*, not for all writing.
- **"If you confuse, you lose" is a craft heuristic**, well-supported by cognitive-load and fluency research, but Miller's specific "calorie" figures are rhetorical illustrations rather than precise neuroscience.