# Olly Social Skills

> Canonical product: [olly.social](https://www.olly.social)  
> Publisher: Olly Social

First-party agent skills for the Olly Social ecosystem. For visual design tokens see [DESIGN.md](DESIGN.md).

## Purpose

This repository (`social-media-skills-olly-social`) hosts **Olly-specific agent skills** — modular `SKILL.md` packages that teach AI agents how to work with AI-powered social media growth: comment generation, content creation, virality analysis, automated engagement, and API integration.

Skills here cover the full social engagement pipeline — from brand voice and comment quality through auto-commenter automation and programmatic API use — all aligned with [Olly](https://www.olly.social)'s Chrome extension and Olly API.

## What Olly Is

Olly is an AI agent for social media — generate comments, posts, summaries, and virality scores across 12+ platforms with one click. Chrome extension + optional Mac app for background automation.

| Surface | URL | What it provides |
|---------|-----|------------------|
| Home | [olly.social](https://www.olly.social) | Product overview, features, pricing |
| Sign up | [app.olly.social/signup](https://app.olly.social/signup) | Account creation |
| Dashboard | [/dashboard](https://www.olly.social/dashboard) | API keys, tools, auto-commenter config |
| Docs | [docs.olly.social](https://docs.olly.social) | Installation, features, errors |
| Pricing | [/pricing](https://www.olly.social/pricing) | Free, Monthly ($9.99), Enterprise |
| Products | [/products](https://www.olly.social/products) | AI tools directory (100+ landing pages) |
| Chrome extension | [Web Store](https://chromewebstore.google.com/detail/olly-20-amplify-your-soci/ofjpapfmglfjdhmadpegoeifocomaeje) | Olly 2.0 — core product surface |
| Activation | [/activation-guide](https://www.olly.social/activation-guide) | Getting started |
| Comment Generator | [docs](https://docs.olly.social/docs/features/comment-generator) | AI comments on posts |
| Auto Commenter | [docs](https://docs.olly.social/docs/features/auto-commenter) | Feed/keyword automation |
| Custom Actions | [docs](https://docs.olly.social/docs/features/custom-actions) | User-defined prompts |
| Olly Pro | [docs](https://docs.olly.social/docs/features/olly-pro) | Premium API model (2 credits/comment) |

**Quick start:** Install extension → sign up → connect LLM (Olly API or BYO) → highlight post → Comment.

**Free tier:** 20 free comments/day (marketing site); see [pricing](https://www.olly.social/pricing) for current limits.

## Repository Layout

```
social-media-skills-olly-social/
├── README.md                          # Overview, catalog, conventions
├── DESIGN.md                          # Visual design system (YAML tokens + rationale)
├── skills-lock.json                   # Installed skill manifest (optional registry deps)
└── .agents/skills/
    ├── social-comment-engagement/     # AI comments, brand voice, platform tone
    ├── social-content-generator/      # Posts, summaries, custom actions
    ├── social-virality-analysis/      # Virality predictor, pre-publish scoring
    ├── social-auto-commenter/         # Auto comment/like, keywords, Mac background
    └── olly-social-api-sdk/           # Olly API, credits, BYO LLM, integration patterns
```

Each skill directory follows the standard layout:

```
skill-name/
├── SKILL.md              # Required — frontmatter + instructions
├── reference.md          # Optional — deep reference (progressive disclosure)
└── scripts/              # Optional — utility scripts
```

## Skill Catalog

### 1. `social-comment-engagement`

**Triggers:** User mentions AI comments, comment generator, social engagement, reply to posts, brand voice, LinkedIn commenting, or human-like replies.

**Responsibilities:**
- Platform tone matrix (LinkedIn, X, Instagram, TikTok, etc.)
- Extension workflow: highlight → Comment → review
- AI Personalities and brand voice alignment
- Olly Basic vs Olly Pro vs BYO LLM selection
- Comment quality rubric and compliance guardrails

### 2. `social-content-generator`

**Triggers:** User mentions AI post generator, social media posts, content summarizer, custom actions, draft posts, or repurposing content.

**Responsibilities:**
- Post Generator and Content Summarizer flows
- Custom Actions (comment / summary / virality checker types)
- Platform format guides and multi-language notes
- Repurpose chains (long source → summary → posts)
- Pre-publish content checklist

### 3. `social-virality-analysis`

**Triggers:** User mentions virality score, viral content checker, engagement prediction, or analyze post before publishing.

**Responsibilities:**
- When to run virality analysis vs skip
- Interpret Olly virality signals (directional, not guaranteed)
- Custom virality checker prompts
- Pre-publish improvement loop
- Post-publish analytics alignment

### 4. `social-auto-commenter`

**Triggers:** User mentions auto comment, auto like, auto engage, automated LinkedIn comments, keyword targeting, or social automation.

**Responsibilities:**
- Olly API requirement and Mac app for background mode
- Dashboard config at `auto-commenter/config`
- Comment budget math (feed vs keywords, max 10/run)
- Brand voice, product promo, custom prompt
- Safety guardrails and troubleshooting

### 5. `olly-social-api-sdk`

**Triggers:** User mentions Olly API, Olly Social integration, programmatic comments, Olly Pro, enterprise API, or embedding Olly in apps.

**Responsibilities:**
- API key from Dashboard → Keys and Access
- Olly Basic (1 credit) vs Olly Pro (2 credits)
- Extension vs REST integration surfaces
- Auto Commenter + Custom Actions architecture
- BYO LLM providers and error codes (401, 429, 404, 500)
- `scripts/api_health_check.py` connectivity check

## Project Docs

| File | Format | Who reads it |
|------|--------|--------------|
| [README.md](README.md) | Overview | Humans |
| [DESIGN.md](DESIGN.md) | DESIGN.md spec (YAML tokens + rationale) | Design agents |

## Conventions

### Skill authoring

1. **Concise SKILL.md** — Under 500 lines; add only Olly-specific context.
2. **Third-person descriptions** — Descriptions drive auto-discovery; include WHAT + WHEN + trigger terms.
3. **Progressive disclosure** — Deep content in `reference.md`; one level of indirection max.
4. **Human-in-the-loop** — Recommend review before posting; note platform automation policies.
5. **Canonical URLs** — Link to olly.social and docs.olly.social, not third-party mirrors.

### Naming conventions

- Prefix pipeline skills with `social-` (engagement workflow stages)
- Prefix integration skills with product name (`olly-social-api-sdk`)
- Lowercase, hyphens, max 64 chars

### Trigger coverage map

```
User intent                                    → Skill
──────────────────────────────────────────────────────────────────
"Write a LinkedIn comment on this post"        → social-comment-engagement
"Match our brand voice in replies"             → social-comment-engagement
"Draft posts from this article"                → social-content-generator
"Create a custom quiz action in Olly"          → social-content-generator
"Will this post go viral?"                     → social-virality-analysis
"Set up auto comments on LinkedIn keywords"    → social-auto-commenter
"Integrate Olly API in our app"                → olly-social-api-sdk
"Olly Pro vs Basic credits"                    → olly-social-api-sdk
"Match Olly brand colors / UI"                 → DESIGN.md
```

## Olly Product Summary

| Feature | Best for |
|---------|----------|
| AI Comment Generator | Daily engagement, replies, networking |
| Post Generator | Feed posts, announcements |
| Content Summarizer | Long-form → short social snippets |
| Virality Predictor | Pre-publish content decisions |
| Auto Commenter | Volume engagement with guardrails |
| Custom Actions | Agency/enterprise bespoke workflows |
| AI Personalities | Multi-voice, multi-client |
| Gamification | Team leaderboards (extension) |

**LLM options:** Olly API (credits), OpenAI, Claude, Gemini, Straico, OpenRouter, Ollama (local).

**Pricing (summary):**

| Plan | Price | Highlights |
|------|-------|------------|
| Free Forever | $0 | ~20 comments/day, core features |
| Monthly | $9.99/user | 100 LLM credits, all features |
| Enterprise | Custom | 20+ seats, API, fine-tuning, dedicated support |

## Extension vs API

| Dimension | Olly Chrome Extension | Olly API |
|-----------|----------------------|----------|
| Format | In-browser on live platforms | Programmatic (confirm REST with Olly) |
| Audience | Creators, founders, SMMs | Developers, agencies, enterprise |
| Auto Commenter | Yes (requires Olly API provider) | Powers automation backend |
| BYO LLM | Yes | N/A for Auto Commenter |
| Entry | [Chrome Web Store](https://chromewebstore.google.com/detail/olly-20-amplify-your-soci/ofjpapfmglfjdhmadpegoeifocomaeje) | [Dashboard keys](https://www.olly.social/dashboard) |

## Social Pipeline (Skills Flow)

```
Strategy & voice defined
    │
    ▼
social-content-generator     Draft posts, summaries, custom actions
    │
    ▼
social-virality-analysis     Score before publish
    │
    ▼
Publish (native platform)
    │
    ├── social-comment-engagement   High-value manual comments (Olly Pro)
    └── social-auto-commenter       Volume feed/keyword automation
    │
    ▼
olly-social-api-sdk            Enterprise embed, credit monitoring, API health
```

## Integration with Agent Runtimes

| Agent | Install path |
|-------|-------------|
| Cursor | `.cursor/skills/` or `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Cline | `.cline/` |
| Global | `~/.cursor/skills/`, `~/.claude/skills/` |

Manifest tracking: `skills-lock.json` (version + hash lock for installed packages).

## Install

Copy skills into your agent skills directory:

```bash
cp -r .agents/skills/* .cursor/skills/
```

Or symlink for local development:

```bash
ln -s "$(pwd)/.agents/skills" .cursor/skills/olly-social
```

When published to a skills registry:

```bash
npx skills add <source>/social-media-skills-olly-social@social-comment-engagement -y
```

## Roadmap

| Skill | Priority | Notes |
|-------|----------|-------|
| `social-platform-playbooks` | P1 | Per-platform growth tactics (LinkedIn, X, IG) |
| `social-analytics-review` | P1 | Dashboard + native metrics interpretation |
| `social-team-governance` | P2 | Multi-seat, approval queues, compliance |
| `seo-geo` | P2 | Marketing SEO/GEO for olly.social pages |

## References

- Product: https://www.olly.social
- Docs: https://docs.olly.social
- Dashboard: https://www.olly.social/dashboard
- Pricing: https://www.olly.social/pricing
- Extension: https://chromewebstore.google.com/detail/olly-20-amplify-your-soci/ofjpapfmglfjdhmadpegoeifocomaeje
- Community: https://discord.gg/Phg8nwJEek
