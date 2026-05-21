---
name: olly-social-api-sdk
description: Integrate Olly Social AI into apps and engagement pipelines — AI comments, posts, summaries, virality scores, auto-commenter, and Olly Pro. Covers Olly API keys, credit tiers, Chrome extension workflows, custom actions, and programmatic patterns. Use when user mentions Olly API, Olly Social, AI comment generator, social media automation API, Olly Pro, auto commenter, or programmatic social engagement.
argument-hint: Platform, action type (comment/post/summary/virality), model tier, or integration surface
allowed-tools: Read, Write, WebSearch, Shell
---

# Olly Social API & SDK Skill

Integrate [Olly Social](https://www.olly.social) — AI-powered social media engagement — into applications, agency workflows, and automation pipelines.

## Quick Reference

**Core capabilities:**

| Capability | Surface | Use Case |
|------------|---------|----------|
| AI Comment Generator | Chrome extension + Olly API | One-click replies on LinkedIn, X, Instagram, etc. |
| Post Generator | Extension | Draft platform-native posts |
| Content Summarizer | Extension | Distill long posts for engagement |
| Virality Predictor | Extension | Score content before publishing |
| Auto Commenter | Extension + Mac app + Olly API | Background feed/keyword engagement |
| Custom Actions | Extension | Brand-specific prompts (comment, summary, virality) |
| Olly Pro model | Olly API only | Premium, human-like comment quality |

**Olly API models (managed LLM):**

| Model | Credits | Best for |
|-------|---------|----------|
| Olly Basic | 1 / comment | High-volume engagement, routine replies |
| Olly Pro | 2 / comment | Executive accounts, brand voice, LinkedIn thought leadership |

**Supported platforms (extension):** LinkedIn, X/Twitter, Instagram, Facebook, TikTok, YouTube, Reddit, Threads, Quora, Product Hunt, Hacker News, Medium, Skool — [full list in docs](https://docs.olly.social/docs/introduction).

**Auto Commenter platforms:** Instagram, LinkedIn, TikTok, Twitter, Facebook — requires **Olly API** as LLM provider ([docs](https://docs.olly.social/docs/features/auto-commenter)).

## Workflow

### Step 1: Choose Integration Surface

```
Need browser-native engagement on live feeds?
├── One-off comments on posts → Comment Generator (extension)
├── Scheduled/automated feed engagement → Auto Commenter (extension + Mac app)
└── Custom brand workflows → Custom Actions (extension)

Need programmatic generation from your backend?
├── Use Olly API key (Dashboard → Profile → Keys and Access)
├── Pick Olly Basic vs Olly Pro by quality/credit budget
└── Enterprise: contact sales for custom integrations ([pricing](https://www.olly.social/pricing))

Bring your own LLM (OpenAI, Claude, Gemini, Ollama, OpenRouter)?
└── Configure provider in extension — billed by vendor, not Olly credits
```

### Step 2: Authentication

**Olly API key** — generate at [Dashboard → Profile → Keys and Access](https://www.olly.social/dashboard):

```bash
export OLLY_API_KEY="your_olly_api_key_here"
```

Never commit keys. For extension use, paste the key in **Add License Key** settings and select **Olly API** as LLM provider ([Olly Pro setup](https://docs.olly.social/docs/features/olly-pro)).

Verify connectivity:

```bash
python3 scripts/api_health_check.py
```

### Step 3: Extension-First Comment Generation

Primary UX: highlight post text → Olly popup → **Comment** → review → post.

**Setup checklist:**
1. Install [Olly 2.0 Chrome extension](https://chromewebstore.google.com/detail/olly-20-amplify-your-soci/ofjpapfmglfjdhmadpegoeifocomaeje)
2. Sign up at [app.olly.social/signup](https://app.olly.social/signup)
3. Connect LLM: **Olly API** (credits) or BYO provider ([activation guide](https://www.olly.social/activation-guide))
4. Optional: AI Personalities, brand voice, custom actions

**Comment in comment box:** use preset buttons or persona buttons without highlighting caption ([comment generator guide](https://docs.olly.social/docs/features/comment-generator/guide)).

### Step 4: Olly API Programmatic Pattern

Public REST schemas are not fully published in open docs — confirm current endpoints with Olly support or enterprise onboarding before production. Typical integration shape:

```python
import os
import requests

API_KEY = os.environ["OLLY_API_KEY"]
BASE = os.environ.get("OLLY_API_BASE", "https://api.olly.social/v1")  # confirm with Olly

def generate_comment(post_text: str, platform: str = "linkedin", model: str = "olly-basic"):
    """
    model: "olly-basic" (1 credit) | "olly-pro" (2 credits)
    """
    resp = requests.post(
        f"{BASE}/comments/generate",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "content": post_text,
            "platform": platform,
            "model": model,
            "action": "comment",
        },
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()

# Example
comment = generate_comment(
    "Excited to share our Q1 product roadmap...",
    platform="linkedin",
    model="olly-pro",
)
print(comment.get("text", comment))
```

**Other action types** (align with Custom Actions): `comment`, `summary`, `virality` — map `action` field accordingly.

**Olly Pro selection:** set `model` to `olly-pro` or equivalent enum from current API docs; costs 2× credits.

### Step 5: Auto Commenter Pipeline

Requires **Olly API** only (not BYO LLM). Background mode needs **Mac desktop app** ([Mac install](https://docs.olly.social/docs/installation/mac)).

```
Configure at dashboard/auto-commenter/config
    → select platforms, brand voice, product promo (optional)
    → set limits (default max 10 comments + 10 likes per run)
    → distribute comments between feed vs keyword targets (max 3 keywords)
    → Save → Sync in extension
    → On platform: Auto Engage → runs in background window
```

**Limit math:** 10 total comments split between general feed and keyword buckets (e.g. 4 feed + 3 keywords → 2 comments per keyword max).

### Step 6: Custom Actions

Create in extension **Settings → Custom Actions**:

| Field | Example |
|-------|---------|
| Title | Post Analyst |
| Action Type | summary / comment / virality checker |
| Emoji | 📊 |
| Prompt | "Analyze engagement potential and key themes" |

Usage: highlight post text → click action emoji in popup → review output.

### Step 7: BYO LLM Providers

Olly supports direct keys for OpenAI, Anthropic (Claude), Google Gemini, Straico, OpenRouter, and local Ollama. Provider bills you; Olly orchestrates prompts in-extension.

| Error | Meaning | Fix |
|-------|---------|-----|
| [401](https://docs.olly.social/docs/common-errors/error-401) | API key doesn't match selected vendor | Align model dropdown with key source |
| [429](https://docs.olly.social/docs/common-errors/error-429) | Provider quota exceeded | Upgrade vendor plan or switch model |
| [404](https://docs.olly.social/docs/common-errors/error-404) | Model unavailable | Pick supported model in settings |
| [500](https://docs.olly.social/docs/common-errors/error-500) | Server error | Retry; contact support |

### Step 8: Error Handling (Olly API)

```python
import time

def with_retry(fn, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            return fn()
        except requests.HTTPError as e:
            if e.response.status_code in (429, 500) and attempt < max_attempts - 1:
                time.sleep(2 ** attempt)
            elif e.response.status_code == 401:
                raise RuntimeError("Invalid OLLY_API_KEY or wrong LLM provider") from e
            else:
                raise
```

## Integration Checklist

```
Olly Integration:
- [ ] Account at app.olly.social; extension installed
- [ ] API key in env var (backend) or extension license field (browser)
- [ ] Olly API selected if using Pro or Auto Commenter
- [ ] Model tier chosen (Basic 1 credit vs Pro 2 credits)
- [ ] Brand voice / AI personality configured for client accounts
- [ ] Platform limits and keyword split validated for Auto Commenter
- [ ] Human review step before posting (compliance + authenticity)
- [ ] Credit usage monitored (100 LLM credits/mo on $9.99 plan)
```

## Architecture Patterns

**Agency multi-client:**
```
Per client: AI Personality + brand voice + custom actions
    → Olly Pro for executive LinkedIn
    → Olly Basic for volume community replies
```

**Founder thought leadership:**
```
Manual Comment Generator on target posts
    → Virality score before resharing
    → Custom action "Professional Tone" for summaries
```

**Growth automation:**
```
Auto Commenter (keyword-targeted)
    → Product promo prompt in config
    → Cap 10 comments/run; monitor analytics in dashboard
```

## Report Template

```markdown
## Olly Social Integration Plan

### Use Case
[Agency engagement / founder brand / auto commenter / API embed]

### Surface
[Extension / Olly API / BYO LLM / Enterprise]

### Model
[Olly Basic | Olly Pro | GPT-4o | Claude-3.5 | ...]

### Platforms
[LinkedIn, X, Instagram, ...]

### Volume Estimate
- [X comments/day] | [credit budget]

### Open Questions
- [REST endpoint confirmation from Olly support?]
- [Enterprise custom integration scope?]
```

---

## Olly Reference

- [Product home](https://www.olly.social) — features, pricing, social proof
- [Dashboard](https://www.olly.social/dashboard) — API keys, tools, auto-commenter config
- [Documentation](https://docs.olly.social) — setup, features, error codes
- [Olly Pro](https://docs.olly.social/docs/features/olly-pro) — dual model API guide
- [Comment Generator](https://docs.olly.social/docs/features/comment-generator) — core engagement flow
- [Auto Commenter](https://docs.olly.social/docs/features/auto-commenter) — automation setup
- [Custom Actions](https://docs.olly.social/docs/features/custom-actions) — personalized prompts
- [Chrome extension](https://chromewebstore.google.com/detail/olly-20-amplify-your-soci/ofjpapfmglfjdhmadpegoeifocomaeje)
- [Pricing](https://www.olly.social/pricing) — Free, Monthly ($9.99), Enterprise

**Note:** Confirm `OLLY_API_BASE`, request schemas, and auth headers against official Olly API documentation or enterprise onboarding before production deployment. REST examples above reflect common patterns; paths may differ.
