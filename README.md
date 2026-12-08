# Claude Agent Skills

Free, tested skills for Claude Code, Claude.ai, Codex, Cursor and other agents that read `SKILL.md` files. Each skill is a plain folder: drop it in your skills directory and your agent uses it when the task fits.

## Free skills in this repo

| Skill | What it does |
|---|---|
| [auto-git-changelog](skills/auto-git-changelog/SKILL.md) | Turns git history into a Keep a Changelog section, suggests the next semantic version and updates `CHANGELOG.md`. |
| [ai-code-sanitizer](skills/ai-code-sanitizer/SKILL.md) | Removes debug prints, unused imports, commented-out code and noisy AI comments from your diff, and catches hardcoded secrets. |
| [b2b-outreach-crafter](skills/b2b-outreach-crafter/SKILL.md) | Writes a 4-touch cold email sequence plus LinkedIn note and DM, with word counts, compliance footer and no invented proof. |
| [seo-article-architect](skills/seo-article-architect/SKILL.md) | Plans, writes or audits an SEO article: intent, keywords, title and meta with counts, heading map, FAQ and internal links. |
| [saas-landing-copywriter](skills/saas-landing-copywriter/SKILL.md) | Turns product notes into a 9-section SaaS landing page with A/B headlines, pricing table and FAQ. |
| [meeting-action-extractor](skills/meeting-action-extractor/SKILL.md) | Pulls decisions, owners, deadlines and open questions out of meeting notes or transcripts. |
| [youtube-launch-kit](skills/youtube-launch-kit/SKILL.md) | Builds a YouTube upload pack (titles, description, chapters, tags, translations) and checks it against YouTube's limits with a script. |

## Install

**Claude Code (one skill):**

```bash
git clone https://github.com/asilbekruziyev106-ctrl/claude-agent-skills.git
cp -r claude-agent-skills/skills/auto-git-changelog ~/.claude/skills/
```

Copy any folder from `skills/` into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project). Restart the session and ask for the task in plain words; the skill loads by itself.

**With the skills CLI:**

```bash
npx skills add asilbekruziyev106-ctrl/claude-agent-skills
```

**Claude.ai:** zip a skill folder and upload it in Settings → Capabilities → Skills.

## Pro versions (real data and finished files)

The free skills work from what you give them. The Pro versions on Agensi call live data tools, so the agent can look things up and produce finished files instead of placeholders.

| Pro skill | What it adds | Price |
|---|---|---|
| [Find B2B Leads with Emails + Personalized Cold Outreach](https://agensi.io/skills/find-b2b-leads-with-emails-personalized-cold-outreach) | Finds real companies, decision-makers and checked work emails, then writes the outreach sequence for each and exports a CSV. | $7.99 |
| [SEO Blog Post Writer: Real Keyword Data + Google Top 10](https://agensi.io/skills/seo-blog-post-writer-real-keyword-data-google-top-10) | Real Google search volumes, today's top 10 results, competitor gap table, a featured image and a checked article. | $7.99 |
| [YouTube Launch Kit Pro: Keyword Data, Thumbnails + Shorts](https://agensi.io/skills/youtube-launch-kit-pro-keyword-data-thumbnails-shorts) | Real keyword volumes, research on the top-ranking videos, 3 generated thumbnail images and vertical Shorts cut from your video file. | $5 |
| [AI Interior Designer: Room Plan + Photoreal Renders](https://agensi.io/skills/ai-interior-designer-room-plan-photoreal-renders) | Buildable room plan (layout, materials with HEX colors, lighting) and photoreal renders. Can redesign a photo of your room. | $7.99 |

### Developer skills

| Skill | Price |
|---|---|
| [Secure Code Review: Find & Fix Vulnerabilities](https://agensi.io/skills/secure-code-review-find-fix-vulnerabilities) | $5 |
| [AI App Launch Audit: Prompt Injection, Keys & Costs](https://agensi.io/skills/ai-app-launch-audit-prompt-injection-keys-costs) | $5 |
| [API Shield: Rate Limits, JWT & CORS for Express/FastAPI/Gin](https://agensi.io/skills/api-shield-rate-limits-jwt-cors-for-express-fastapi-gin) | $5 |
| [GitHub Actions CI/CD: Fast, Secure Workflows](https://agensi.io/skills/github-actions-ci-cd-fast-secure-workflows) | $5 |
| [Production Dockerfile & Compose: Small, Secure Images](https://agensi.io/skills/production-dockerfile-compose-small-secure-images) | $5 |
| [Pytest Pro: Python Tests with Mocks & Edge Cases](https://agensi.io/skills/pytest-pro-python-tests-with-mocks-edge-cases) | $5 |
| [CLI Builder: Pro Command-Line Tools in Python, Node, Go](https://agensi.io/skills/cli-builder-pro-command-line-tools-in-python-node-go) | $5 |
| [Telegram Mini App Builder: Stars, TON & Secure Login](https://agensi.io/skills/telegram-mini-app-builder-stars-ton-secure-login) | $5 |

All skills: [agensi.io/creators/asilbek-ro-ziyev](https://agensi.io/creators/asilbek-ro-ziyev)

## Contributing

Found a case where a skill gives a wrong or weak answer? Open an issue with the prompt you used and what you expected.

## License

MIT. See [LICENSE](LICENSE).
