# Marketing Skills for Claude

I'm Ben. I run marketing at a two-person software company, which means I use AI for almost everything. These are the Claude skills I actually use, cleaned up so you can use them too.

A skill is a folder with a `SKILL.md` file inside. Claude reads it and follows the instructions whenever the task matches. No code, no setup, no API keys. Just written-down craft that makes the model better at a specific job.

## What's in here

| Skill | What it does |
|---|---|
| [geo-ai-search](geo-ai-search/) | Audits any website for visibility in AI search (ChatGPT, Claude, Perplexity, Google AI Overviews) and builds a diagnostic-first optimization plan. Grounded in published research, not vendor claims. |
| [teach-story](teach-story/) | A craft engine for writing that tells a story and teaches at the same time. Built from how the best storytellers and the best teachers actually work. |
| [story-grader](story-grader/) | Grades a B2B story or pitch on a 1 to 100 scale across ten weighted dimensions, then hands you the highest-leverage fixes. |
| [story-to-page](story-to-page/) | Turns a finished story into a single-page website: message architecture, section order, headers, copy, proof placement. |
| [be-a-journalist](be-a-journalist/) | Turns raw source material (a transcript, a dataset, a pile of facts) into real journalism, using principles distilled from the greats. |
| [seo-meta-titles](seo-meta-titles/) | Writes title tags and meta descriptions that earn clicks in both classic search and AI search. |

## How to install

Copy any skill folder into your skills directory:

```
# All projects (Claude Code)
cp -R geo-ai-search ~/.claude/skills/

# One project only
cp -R geo-ai-search your-project/.claude/skills/
```

That's it. Next time you ask Claude something the skill covers, it picks it up on its own. You can also invoke one directly, like `/geo-ai-search`.

They work anywhere Claude supports skills: Claude Code, the desktop app, and claude.ai.

## Why I'm sharing these

I spent this year learning to build with AI in public. The lesson that keeps repeating: the model is rarely the bottleneck. The instructions are. A good skill is just expertise written down carefully, and expertise written down carefully is worth sharing.

Use them, fork them, make them better. If one of these saves you an afternoon, that's the point.

## License

MIT. Do whatever you want with them.
