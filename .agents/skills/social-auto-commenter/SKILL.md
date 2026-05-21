---
name: social-auto-commenter
description: Configure Olly Auto Commenter for automated social engagement — feed and keyword targeting, comment/like limits, brand voice, background mode on Mac, Instagram LinkedIn TikTok Twitter Facebook. Use when user mentions auto comment, auto like, auto engage, automated LinkedIn comments, keyword targeting, or social media automation.
argument-hint: Platform, keyword targets, limits per run, or brand voice setup
allowed-tools: Read, Write, WebSearch, Shell
---

# Social Auto Commenter Skill

Configure and operate [Olly Auto Commenter](https://docs.olly.social/docs/features/auto-commenter) for safe, on-brand automated engagement.

## Quick Reference

**Requirements:**
- [Olly Chrome extension](https://chromewebstore.google.com/detail/olly-20-amplify-your-soci/ofjpapfmglfjdhmadpegoeifocomaeje)
- **Olly API** as LLM provider (Auto Commenter does **not** work with BYO-only setup)
- Valid license key from [Dashboard](https://www.olly.social/dashboard)
- **Background mode:** [Olly Mac app](https://docs.olly.social/docs/installation/mac) required

**Supported platforms:** Instagram, LinkedIn, TikTok, Twitter/X, Facebook.

**Default limits per run:** max **10 comments** + **10 likes** (configurable in dashboard).

## Workflow

### Step 1: Prerequisites Checklist

```
- [ ] Extension installed; account signed in
- [ ] Olly API selected as LLM provider
- [ ] License key in extension (Add License Key)
- [ ] Mac app installed if using background Auto Engage
- [ ] Target platform account in good standing (no restrictions)
```

### Step 2: Dashboard Configuration

1. Extension popup → Enable **ON**, Sync **ON**
2. Settings → **Auto Commenter** → **Setup Auto Commenter**
3. Opens: `https://www.olly.social/dashboard/auto-commenter/config`
4. Select platforms
5. Confirm license key (copy if needed)
6. Configure:
   - **Brand voice** (existing or new)
   - **Product promotion** (optional — product details for natural mentions)
   - **Engagement limits** (comments + likes per run)
   - **Keywords** (up to **3** hashtags/keywords)
   - **Custom prompt** + optional signature (if enabled)
7. **Save Configuration**
8. Extension → **Sync** → verify Auto Commenter tab

### Step 3: Comment Budget Math

Total comments per run = **10** (default). Split between **general feed** and **keyword targets**.

**Example:**
- 4 comments on general feed
- 3 keywords targeted
- Remaining: 10 − 4 = **6** for keywords → **2 comments per keyword**

Adjust feed vs keyword sliders so sum ≤ max comments.

### Step 4: Run Auto Engage

1. Navigate to target platform (logged in)
2. Olly floating icon → **Auto Engage**
3. Small control window opens (top-right)
4. Process runs; **Stop auto comment** to halt
5. Background: minimize window, browse elsewhere (Mac app must be running)

### Step 5: Safety & Quality Guardrails

| Risk | Mitigation |
|------|------------|
| Off-brand or spammy replies | Strong brand voice + custom prompt; lower volume |
| Platform rate limits / flags | Stay within 10/run; vary timing; avoid identical text |
| Wrong thread context | Keyword targeting vs broad feed — prefer niche keywords |
| Over-promotion | Limit product promo details; value-first prompt |
| Legal/compliance | Human review sample weekly; disclose automation if required |

**Always:** spot-check first 5 automated comments each new config.

### Step 6: Keyword Targeting Strategy

Use keywords aligned with ICP:
- Industry hashtags (`#buildinpublic`, `#devtools`)
- Event tags
- Competitor-adjacent topics (careful: constructive tone only)

Avoid: irrelevant viral tags, controversial politics, tragedy-related tags.

### Step 7: Troubleshooting

| Issue | Fix |
|-------|-----|
| Auto Commenter won't start | Olly API provider; refresh platform; re-sync config |
| Config not syncing | Toggle Sync off/on |
| Background mode fails | Install/start Mac Olly app |
| Comments not posting | Daily limits; LinkedIn account health |
| Low quality | Olly Pro model; tighten brand voice; custom prompt |
| Extension missing | Chrome unthrottled launch per [Mac install guide](https://docs.olly.social/docs/installation/mac) |

Support: [docs support](https://docs.olly.social/docs/support) | [Discord](https://discord.gg/Phg8nwJEek).

## Architecture Patterns

**Founder visibility:**
```
3 niche keywords + 4 feed comments/run → 2× daily max → manual spot-check
```

**Agency client:**
```
Separate config per client license → brand voice per client → no shared keywords
```

**Product launch:**
```
Temporary keyword set (#productlaunch) + product promo enabled → sunset after 2 weeks
```

## Integration with Other Skills

```
social-auto-commenter     Automated volume
social-comment-engagement Manual high-value threads (Olly Pro)
social-virality-analysis  Score posts before boost campaigns
olly-social-api-sdk       API keys, credits, enterprise
```

## Report Template

```markdown
## Auto Commenter Configuration

### Platforms
[...]

### Brand voice
[Name / description]

### Limits
[X comments, Y likes per run]

### Feed vs keywords
[Feed: N] [Keywords: k1, k2, k3 with per-keyword counts]

### Product promo
[Yes/No + details]

### Model
[Olly Basic | Olly Pro]

### Review cadence
[Daily sample / weekly audit]
```

---

## References

- [Auto Commenter docs](https://docs.olly.social/docs/features/auto-commenter)
- [Configuration guide](https://docs.olly.social/docs/features/auto-commenter/configuration)
- [Mac installation](https://docs.olly.social/docs/installation/mac)
- [Olly Pro](https://docs.olly.social/docs/features/olly-pro) — quality tier for API
- [Dashboard auto-commenter](https://www.olly.social/dashboard/auto-commenter/config)
