---
name: social-content-generator
description: Create AI social media posts, summaries, and custom content actions — post generator, content summarizer, custom prompts, multi-platform copy. Use when user mentions AI post generator, social media posts, content summarizer, custom actions Olly, draft LinkedIn post, or repurposing content for social.
argument-hint: Content type (post/summary/custom), source material, or target platform
allowed-tools: Read, Write, WebSearch, Shell
---

# Social Content Generator Skill

Generate posts, summaries, and custom AI outputs for social platforms using [Olly Social](https://www.olly.social) and [Custom Actions](https://docs.olly.social/docs/features/custom-actions).

## Quick Reference

| Feature | Action type | Output |
|---------|-------------|--------|
| Post Generator | post | Platform-tailored draft posts |
| Content Summarizer | summary | Short snippets from long content |
| Custom Actions | comment / summary / virality checker | User-defined prompts |

**Setup:** [Olly extension](https://chromewebstore.google.com/detail/olly-20-amplify-your-soci/ofjpapfmglfjdhmadpegoeifocomaeje) + LLM provider ([docs](https://docs.olly.social/docs/introduction)).

## Workflow

### Step 1: Choose Content Type

```
Short announcement for feed?        → Post Generator
Long article / video to promote?  → Summarizer → optional Post Generator
Bespoke workflow (quiz, rewrite)?   → Custom Action
Analyze before publishing?          → social-virality-analysis skill
```

### Step 2: Platform Format Guide

| Platform | Post shape | Hashtags | Links |
|----------|------------|----------|-------|
| LinkedIn | Hook line → 2–3 short paras → CTA | 3–5 relevant | Native link preview preferred |
| X | Single idea; thread only if needed | 1–2 max | Short URL or direct |
| Instagram | Caption + visual-first | 5–15 in comment or caption | Link in bio pattern |
| Facebook | Conversational, community | Light | OK in post |
| TikTok | Script/caption for video | Trending + niche | Bio link |

Always adapt Olly output to **native format** — do not cross-post identical copy without edits.

### Step 3: Post Generator Flow

1. Open Olly extension on target platform or compose surface
2. Select **Post** action (or equivalent in popup)
3. Provide context: topic, audience, CTA, constraints
4. Review draft — check facts, dates, product names
5. Schedule or publish via native platform tools

**Quality bar:** one clear idea per post; strong first line; specific not vague.

### Step 4: Summarizer Flow

Use when source material is long (blog, newsletter, podcast notes, competitor post):

1. Highlight or paste source text into Olly workflow
2. Run **summary** action
3. Use output as: comment reply context, quote post, carousel bullet source, newsletter teaser

**Repurpose chain:**
```
Long source → Summarizer → 3 bullet takeaways → Post Generator per platform
```

### Step 5: Custom Actions

Create in **Settings → Custom Actions**:

| Field | Guidance |
|-------|----------|
| Title | Clear name (Post Analyst, Quiz Generator) |
| Action Type | `comment` \| `summary` \| `virality checker` |
| Emoji | Distinct per action for popup identification |
| Prompt | Specific instructions + examples |

**Example prompts:**
- "Turn this post into a 5-question quiz"
- "Rewrite in professional business tone, keep key message"
- "Extract 3 LinkedIn carousel slide titles"

**Usage:** highlight post text → popup → click action emoji → review output.

Edit actions over time; refresh page after creating new actions.

### Step 6: Multi-Language

Olly supports English, Spanish, French, German, Hindi, Arabic, Japanese, Chinese, Korean, and more ([product home](https://www.olly.social)). Set language in extension/settings before generating; verify nuance with native speaker for high-stakes copy.

### Step 7: BYO LLM for Content

| Model | Strength |
|-------|----------|
| GPT-4o | Versatile marketing copy |
| Claude 3.5 | Long-context summarization |
| Gemini | Fast drafts |
| Ollama (local) | Draft-only; human edit required |

Mismatch between vendor and key causes [Error 401](https://docs.olly.social/docs/common-errors/error-401).

## Content Checklist

```
Before publish:
- [ ] Fact-checked names, numbers, dates
- [ ] Platform length and format OK
- [ ] CTA clear and on-brand
- [ ] No duplicate post across accounts same minute (spam signal)
- [ ] Accessibility: alt text for images (platform native)
- [ ] Compliance: disclosures, regulated industry rules
```

## Architecture Patterns

**Content repurposing:**
```
Webinar transcript → Summarizer → LinkedIn post + X thread bullets + IG caption
```

**Agency deliverable:**
```
Custom Action "Client Voice Post" per account → SMM reviews → client approval queue
```

**Newsletter promotion:**
```
Newsletter HTML → summary bullets → Post Generator with UTM link
```

## Report Template

```markdown
## Content Generation Plan

### Source
[Original URL / transcript / brief]

### Outputs needed
[Post | Summary | Custom: ___]

### Platforms
[...]

### Voice & constraints
[Tone, length, banned phrases]

### Review owner
[Name / role]
```

---

## References

- [Custom Actions](https://docs.olly.social/docs/features/custom-actions)
- [Comment Generator](https://docs.olly.social/docs/features/comment-generator) (overlap for comment-type actions)
- [Dashboard tools](https://www.olly.social/dashboard/tools)
- [Docs introduction](https://docs.olly.social/docs/introduction)
