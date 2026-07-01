---
name: seo-meta-titles
description: Write high-performing SEO title tags and meta descriptions for web pages. Use this skill whenever the user asks to write, review, optimize, or improve a page title, title tag, meta description, SERP snippet, or SEO metadata. Also trigger when the user is creating web pages, blog posts, landing pages, product pages, or any content that will appear in search results and needs title/description optimization. Covers traditional SEO and AI search (GEO) optimization.
---

# SEO Title Tags & Meta Descriptions

This skill produces title tags and meta descriptions that rank well in traditional search, get clicked by humans, and get cited by AI search tools (ChatGPT, Perplexity, etc.).

## Title Tags

### What a title tag is

A title tag is the HTML `<title>` element. It appears as the blue clickable headline in search results, the text on browser tabs, and in social media link previews. It does NOT appear on the page itself (that's the H1).

```html
<title>Your Page Title Here</title>
```

### The 3C Framework

Every title tag must pass three tests:

**Clear** - Tell people exactly what the page is about. No vague marketing-speak.
- Bad: "Solutions That Work for the Modern Business"
- Good: "CRM Software for Small Businesses | Free Trial Available"

**Clickable** - Stand out and make people want to learn more. Use power words and specific benefits.
- Bad: "Marketing Strategy Guide"
- Good: "Marketing Strategy Guide: Get Explosive Growth in 7 Days"

**Contextual** - Include the target keyword naturally. Front-load it when possible. Never stuff.
- Bad: "Email, Email Marketing, Email Campaigns, Email Tips"
- Good: "Email Marketing Guide for Beginners (2026 Edition)"

### Title Tag Rules

1. **Length**: Keep between 40-60 characters. This range gets ~8.9% more clicks on average. Google truncates at roughly 580-600 pixels wide. When in doubt, err shorter.

2. **Front-load keywords**: Google gives more weight to words at the beginning of the title. Readers scan left to right. Put the primary keyword as close to the front as possible.
   - Exception: For listicles, lead with the number. "5 Powerful AI Tools for Content Creation" beats "Content Creation Tools: 5 Powerful Options."

3. **Every page gets a unique title**: Duplicate or boilerplate titles trigger Google rewrites. Craft a distinct title for every URL.

4. **Title tag ≠ H1**: They should convey the same topic but don't need to be identical. Use the title tag for search engines and clicks. Use the H1 for readers already on the page. Vary the wording to hit additional keyword variations.
   - Title: "How to Create a Website in 10 Easy Steps (2026)"
   - H1: "10 Steps to Create a Professional Website From Scratch"

5. **Match the content**: If the title promises "17 SEO Tips," deliver exactly 17 tips. Mismatches cause bounces and Google rewrites.

6. **Brand name handling**: Skip it in most titles. Google often appends it anyway. If you include it, put it at the end separated by a dash, colon, or pipe.

7. **Match search intent**: Before writing, Google the target keyword and study the top 5-10 results. Look for patterns:
   - Mostly lists? Use "Top X..." or "Best..."
   - Include the current year? Add the year
   - Explaining concepts? Use "What Is X? [+ Examples]"
   - Tutorials? Use "How to X Step-by-Step"

### Power Word Substitutions

When a title feels flat, swap generic words for power words:

| Generic | Power Word | Why |
|---------|-----------|-----|
| Improve | Boost / Transform | Suggests dramatic results |
| Learn | Master / Discover | Suggests success, not just progress |
| Guide | Blueprint / Playbook | Feels actionable |
| Increase | Explode / Multiply | Implies faster, bigger gains |
| Tips | Hacks / Secrets | Feels exclusive |
| Info | Insider Info / Must-Know | Draws on FOMO |
| Get | Grab | More action-oriented |

### Proven Title Tag Formulas

Use these as starting points, not rigid templates:

**List/Number Formula**
`X [Unique Adjective] [Topic]`
Example: "17 Powerful Tactics To Get More YouTube Views in 2026"

**Keyword-Colon Formula**
`[Content Topic]: [Actionable Promise]`
Example: "Link Building: How to Get High-Quality Backlinks in 2026"

**Keyword-Question Formula**
`[Keyword Question]? [Promise]`
Example: "What Is Content Marketing? Complete Beginner's Guide"

**How-To Formula**
`How to [Achieve Result] ([Timeframe/Qualifier])`
Example: "How to Start a Blog That Makes Money (Step-by-Step)"

**Comparison Formula**
`[Option A] vs [Option B]: [Deciding Factor]`
Example: "Ahrefs vs Semrush: Which SEO Tool Is Worth Your Money?"

**Year/Freshness Formula**
`[Topic]: [Benefit] ([Year] Edition)`
Example: "SEO Checklist: Rank Higher on Google (2026 Edition)"

---

## Meta Descriptions

### What a meta description is

A meta description is an HTML attribute that summarizes a page in ~155 characters. It appears as the gray text under your title in search results.

```html
<meta name="description" content="Your description here" />
```

Meta descriptions are NOT a direct ranking signal. But they directly impact click-through rate, which IS a ranking signal. Pages with meta descriptions get ~5.8% more clicks than pages without them.

Google sometimes replaces your meta description with content from the page. Write benefit-driven copy in BOTH your meta description and your page body so either version works.

### Meta Description Rules

1. **Length**: Stay under 155 characters for desktop, but front-load the most important info in the first 120 characters (mobile cutoff). Google actually measures by pixel width (~960px), but the character count is a reliable proxy.

2. **Include the target keyword at least once**: Not for ranking, but because Google bolds matching terms in the SERP snippet, making your result stand out visually.

3. **Lead with the benefit**: Clearly state what the reader gets from clicking. The type of benefit depends on the page type:
   - Blog post: "Learn how to..."
   - Product page: State the product's tangible benefits
   - Tool/service page: State the outcome or result
   - Comparison page: "We tested X options. See which ones..."

4. **Every page gets a unique description**: No duplicates. Yes, even on large sites.

5. **Match search intent**: Different searches need different descriptions even if they land on the same page.
   - Commercial intent ("best protein powder"): "We tested 20 popular brands. See which ones deliver results."
   - Informational intent ("when to take protein powder"): "Learn exactly when to take protein powder for maximum results. Based on 50+ studies."

6. **Use power words**: Words like "proven," "exclusive," "step-by-step," and "free" tap into motivations around exclusivity, value, efficiency, and validation.

7. **Use dates when content is time-sensitive**: Add the year or month for content that needs to feel fresh (tutorials, tool roundups, stats). Update these regularly.

8. **Borrow from Google Ads copy**: Search your target keyword and look at the ad copy. Ads with high placement have proven high CTR. Incorporate patterns and phrases that multiple ads use.

### Proven Meta Description Formula

```
This is a [content overview]. Learn how to get [specific benefit] from this [content description].
```

Example: "This is a complete guide to SEO. Learn how to get higher rankings with this in-depth post."

Have a few formula variations to keep descriptions from feeling templated.

### Question-Answer Format for AI Search

Structure descriptions as natural Q&A to increase chances of being pulled into featured snippets and AI Overviews:

"What is keyword analysis? Learn how to research and analyze keywords with our step-by-step guide..."

This format helps both traditional featured snippets and AI search tools cite your content.

---

## Output Format

When the user asks for title tags and/or meta descriptions, provide:

1. **Target keyword** (confirm or ask)
2. **Search intent** (informational, commercial, navigational, transactional)
3. **2-3 title tag options** with character counts
4. **2-3 meta description options** with character counts
5. **Reasoning** for why each option works (which formula, what intent it matches, what power words it uses)

If reviewing existing titles/descriptions, evaluate against the rules above and provide specific rewrites with explanations of what changed and why.

---

## Common Mistakes to Flag

- Title over 60 characters or under 30 characters
- Meta description over 155 characters
- Keyword not in the first half of the title
- Vague or generic language ("Solutions for your business")
- Keyword stuffing (keyword repeated multiple times)
- Title and H1 are identical (missed optimization opportunity)
- No benefit or value proposition in the meta description
- Missing date on time-sensitive content
- Duplicate titles/descriptions across pages
- Leading with an unknown brand name instead of the keyword
