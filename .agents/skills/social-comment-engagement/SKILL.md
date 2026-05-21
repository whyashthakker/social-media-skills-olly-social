---
name: social-comment-engagement
description: Generate authentic AI comments and replies for social media — brand voice, AI personalities, platform tone, one-click engagement on LinkedIn, X, Instagram, TikTok, and more. Use when user mentions AI comments, comment generator, social engagement, reply to posts, brand voice comments, LinkedIn commenting, or sounding human not robotic.
argument-hint: Platform, tone (professional/casual), post context, or brand voice
allowed-tools: Read, Write, WebSearch, Shell
---

# Social Comment Engagement Skill

Craft high-quality, platform-appropriate comments and replies using [Olly Social](https://www.olly.social) — the AI agent for social media engagement.

## Quick Reference

**Olly surfaces:**
- [Comment Generator](https://docs.olly.social/docs/features/comment-generator) — highlight post → generate → review → post
- [AI Personalities](https://docs.olly.social/docs/introduction) — reusable voice presets
- [Brand voice](https://docs.olly.social/docs/features/auto-commenter) — consistent tone across Auto Commenter and manual flows
- [One Click Comment](https://www.olly.social) — fast replies inside comment sections

**Platforms:** LinkedIn, X/Twitter, Instagram, Facebook, TikTok, YouTube, Reddit, Threads, Quora, Product Hunt, Hacker News, Medium, Skool.

## Workflow

### Step 1: Classify Engagement Goal

```
Building thought leadership?     → Professional, insight-led (LinkedIn-heavy)
Community warmth?                → Casual, supportive, question-ending
Driving conversation?            → Ask a follow-up; avoid generic praise
Promoting product subtly?        → Value-first; mention only if config allows
High-stakes / executive account? → Olly Pro via Olly API (2 credits)
High-volume routine replies?     → Olly Basic (1 credit) or BYO LLM
```

### Step 2: Platform Tone Matrix

| Platform | Tone | Length | Patterns to avoid |
|----------|------|--------|-------------------|
| LinkedIn | Professional, specific, no hype | 2–4 sentences | "Great post!", emoji spam |
| X/Twitter | Punchy, conversational | 1–2 sentences | Thread-length replies on single posts |
| Instagram | Warm, visual-aware | Short–medium | Copy-paste from LinkedIn |
| TikTok | Casual, Gen-Z friendly | Very short | Corporate jargon |
| Facebook | Friendly, community | Medium | Over-formal B2B tone |
| Reddit | Authentic, add value | Medium | Marketing speak, self-promo |

### Step 3: Extension Workflow (Primary)

1. Install [Olly 2.0 extension](https://chromewebstore.google.com/detail/olly-20-amplify-your-soci/ofjpapfmglfjdhmadpegoeifocomaeje)
2. Sign up at [app.olly.social/signup](https://app.olly.social/signup)
3. Connect LLM (Olly API, OpenAI, Claude, Gemini, Ollama, OpenRouter)
4. On target platform: **highlight post caption** → Olly popup → **Comment**
5. **Always review** before posting — edit for facts, names, and tone

**Alternative:** open comment box → use preset or **persona** buttons without highlighting.

### Step 4: Brand Voice & Personalities

**AI Personality** — saved preset (tone, role, industry angle):
- Founder: investor updates, hiring, industry news
- SMM: per-client voice switch
- Influencer: follower-friendly, authentic

**Brand voice (Auto Commenter / dashboard):** reuse existing voice or create new at [auto-commenter config](https://www.olly.social/dashboard/auto-commenter/config).

**Review checklist before post:**
- [ ] References specific detail from the post (not generic)
- [ ] Matches brand voice adjectives (e.g. professional, witty, empathetic)
- [ ] No fabricated claims or false familiarity
- [ ] Appropriate for platform norms
- [ ] No undisclosed automation where platform/policy requires transparency

### Step 5: Model Selection

| Provider | When |
|----------|------|
| Olly Basic | Volume engagement, community replies |
| Olly Pro | Executive LinkedIn, strict brand representation |
| GPT-4o / Claude | BYO key; you pay vendor directly |
| Local (Ollama) | Privacy-sensitive drafts; review quality |

Select **Olly API** in extension settings to use Olly Basic/Pro. Refresh browser after model change ([Olly Pro guide](https://docs.olly.social/docs/features/olly-pro)).

### Step 6: Comment Quality Rubric

Score generated drafts (agent or human review):

| Score | Criteria |
|-------|----------|
| A | Specific reference + additive insight + natural voice |
| B | Relevant but slightly generic; minor edit needed |
| C | Template-like ("Thanks for sharing!"); rewrite |
| F | Wrong context, spammy, or off-brand → discard |

**Improve weak drafts by:** adding post-specific instruction in Custom Action prompt, switching to Olly Pro, or tightening AI Personality description.

### Step 7: Compliance & Authenticity

- Respect platform automation and disclosure rules
- Do not impersonate; align with account owner voice
- Avoid engagement pods patterns (identical comments across accounts)
- LinkedIn: prefer value-add over pitch in comments
- Rate limits: Free plan ~20 comments/day; paid plans higher ([pricing](https://www.olly.social/pricing))

## Architecture Patterns

**Founder daily rhythm:**
```
Morning feed scan → 5–10 targeted Comment Generator uses on industry posts
    → Olly Pro on high-visibility threads
```

**Agency per-client:**
```
Separate AI Personality per client → document tone sheet
    → SMM reviews all drafts before post
```

**Influencer scale:**
```
Preset personas (fan, peer, sponsor-safe) → quick persona buttons in comment box
```

## Report Template

```markdown
## Comment Engagement Plan

### Account / Brand
[Who is speaking]

### Platforms
[LinkedIn, X, ...]

### Voice
[Professional / casual / ...] + personality name

### Model
[Olly Basic | Olly Pro | BYO]

### Daily volume target
[X comments, Y% manual review]

### Do-nots
[Topics, competitors, claims to avoid]
```

---

## References

- [Comment Generator docs](https://docs.olly.social/docs/features/comment-generator)
- [Olly Pro](https://docs.olly.social/docs/features/olly-pro)
- [Introduction](https://docs.olly.social/docs/introduction)
- [Activation guide](https://www.olly.social/activation-guide)
