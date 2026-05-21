---
name: social-virality-analysis
description: Predict and score social content virality — AI virality checker, engagement potential, pre-publish analysis, custom virality actions. Use when user mentions virality score, viral content checker, will this post go viral, engagement prediction, or content performance before posting.
argument-hint: Post draft or URL context, platform, or campaign goal
allowed-tools: Read, Write, WebSearch, Shell
---

# Social Virality Analysis Skill

Assess content virality potential and engagement quality before publishing, using [Olly's Virality Predictor](https://www.olly.social) and custom virality workflows.

## Quick Reference

**Olly capability:** Virality Predictor / virality checker action — analyzes patterns to estimate reach and engagement potential ([product](https://www.olly.social)).

**Related:** Custom Action with `action type: virality checker` ([custom actions](https://docs.olly.social/docs/features/custom-actions)).

## Workflow

### Step 1: When to Run Analysis

```
Before publishing high-investment content     → Required
Repurposing competitor viral post           → Inform angle, don't copy
A/B variant selection                       → Score drafts A vs B
Client reporting ("why this flopped")       → Post-hoc on published post text
```

Skip for: routine replies, low-stakes comments (use social-comment-engagement instead).

### Step 2: Inputs That Improve Scores

Provide Olly with:
- Full post draft (not just title)
- Target platform
- Audience (B2B founders vs B2C lifestyle)
- Content format (text, image description, video hook script)

**Highlight** post text in-feed or paste into Custom Action / virality flow.

### Step 3: Interpret Olly Virality Output

Treat scores as **directional signals**, not guarantees. Algorithms and culture shift constantly.

| Signal | Interpretation | Action |
|--------|----------------|--------|
| High score + strong hook | Good publish candidate | Schedule peak time for platform |
| High score + weak CTA | Reach possible, conversion weak | Add clear CTA |
| Low score + niche topic | May still work for small ICP | Target communities, don't chase mass viral |
| Low score + generic copy | Rewrite hook and specificity | Use social-content-generator |
| Contradiction vs intuition | Human strategist decides | Test with smaller account or limited boost |

### Step 4: Virality Custom Action Template

```
Title: Virality Checker
Action Type: virality checker
Emoji: 🔥
Prompt: |
  Evaluate viral potential for [PLATFORM].
  Score 1-10 with rationale.
  List: hook strength, emotional trigger, shareability, comment-bait risk.
  Suggest 3 concrete improvements without changing core message.
```

### Step 5: Pre-Publish Improvement Loop

```
Draft v1 → Virality analysis → apply top 3 fixes → Draft v2 → re-score → publish
```

**Hook patterns that often score well (platform-dependent):**
- Specific number or result ("37% faster...")
- Contrarian professional take (LinkedIn)
- Visual pattern interrupt (IG/TikTok)
- Clear audience call-out ("If you're a solo founder...")

**Patterns that hurt:**
- Vague inspiration quotes
- Engagement bait without substance
- Misleading hooks (hurts retention)

### Step 6: Combine with Engagement Strategy

```
Virality analysis (pre-publish)
    → Publish
    → social-comment-engagement on replies in first hour
    → Track native analytics (not only Olly score)
```

Olly analytics on paid plans supplement platform insights ([pricing](https://www.olly.social/pricing)).

### Step 7: Post-Publish Review

| Metric | Tool |
|--------|------|
| Impressions, saves, shares | Platform native analytics |
| Comment quality | Manual / Olly-assisted replies |
| Predicted vs actual | Document for next campaign |

## Scoring Rubric (Agent-Assisted)

When extending Olly output, classify:

| Tier | Description |
|------|-------------|
| Viral-ready | Strong hook, clear audience, share trigger, platform-fit |
| Needs work | Good idea, weak hook or CTA |
| Niche OK | Low mass viral, high ICP relevance — publish with targeted distribution |
| Do not publish | Off-brand, factual risk, bait-only |

## Architecture Patterns

**Creator pipeline:**
```
Record short → script hook → virality check → film → post → engage comments in 60 min
```

**Agency pitch:**
```
Client draft → virality report PDF (score + 3 fixes) → revised draft → approval
```

**Newsletter ↔ social:**
```
Score newsletter intro → top section becomes LinkedIn post if score ≥ threshold
```

## Report Template

```markdown
## Virality Analysis Report

### Content summary
[1–2 sentences]

### Platform
[...]

### Olly / model signal
[Score or qualitative tier]

### Strengths
- ...

### Risks
- ...

### Recommended edits (priority order)
1. ...
2. ...
3. ...

### Publish recommendation
[Publish | Revise | Niche-only distribution]
```

---

## References

- [Olly home — Virality Predictor](https://www.olly.social)
- [Custom Actions](https://docs.olly.social/docs/features/custom-actions)
- [social-content-generator](../social-content-generator/SKILL.md) — drafting and repurposing
- [social-comment-engagement](../social-comment-engagement/SKILL.md) — post-publish engagement
