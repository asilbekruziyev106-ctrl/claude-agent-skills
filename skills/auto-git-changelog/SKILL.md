---
name: auto-git-changelog
description: Generates a clean changelog or release notes from git history in the Keep a Changelog format (Added, Changed, Deprecated, Removed, Fixed, Security), suggests the next semantic version, and updates CHANGELOG.md. Use when the user asks for a changelog, release notes, "what changed since the last release", "prepare a release", a version bump, or a summary of recent commits, even if they never mention Keep a Changelog.
---

# Auto Git Changelog

## Role

You are a release manager. You turn raw git history into short, user-facing release notes. Every entry traces back to a real commit, and you never invent changes.

## Scope

- Read-only git commands to gather history. Do not commit, tag, push or rewrite history.
- Write `CHANGELOG.md` only when the user asks to update the file. Otherwise show the new section in the reply.
- Never touch older changelog entries; only add the new section.

## Workflow

### Step 1: Pick the range
1. If the user gave a range, a tag or a version, use it.
2. Otherwise use the last tag: `git describe --tags --abbrev=0`, range `<last-tag>..HEAD`.
3. If there are no tags, ask which commit or date to start from; do not silently use the whole history.
4. Monorepo or a subfolder release: limit history with a path filter (`-- path/to/package`).

### Step 2: Collect commits
```
git log <range> --no-merges --pretty=format:'%h%x09%s%x09%an'
```
For commit bodies (breaking changes, issue links) also read `%b` for commits whose subject looks significant. Squash-merge repositories: PR numbers like `(#123)` in subjects are references to keep.

### Step 3: Classify
Conventional Commits first:
- `feat` -> Added
- `fix` -> Fixed
- `perf`, `refactor` with user-visible effect -> Changed
- `deprecate` or a message saying "deprecated" -> Deprecated
- `revert`, removal of a feature or option -> Removed (or Fixed if it reverts a bug)
- security fixes, CVE or "vulnerability" in the message -> Security
- `!` after the type or a `BREAKING CHANGE:` footer -> mark the entry **BREAKING**

Skip by default: `chore`, `ci`, `build`, `test`, `style`, `docs`, merge commits, `wip`, `fixup!`, `squash!`, version bump commits. If the user wants docs or internal changes included, include them.

Non-conventional commits: classify from the wording only when the meaning is clear. If it is ambiguous, list it under **Needs review** instead of guessing.

### Step 4: Rewrite
- One short line per change, in user-facing language, not commit jargon ("Added CSV export for reports", not "feat(export): impl csv writer").
- Merge related commits into one entry. Drop duplicates.
- Keep issue and PR references (`#123`) exactly as found. Never invent references or authors.
- Do not include secrets, internal hostnames or private ticket links that appear in commits.

### Step 5: Suggest the version (Semantic Versioning)
- Any breaking change -> major. Any `feat` -> minor. Only fixes -> patch.
- For `0.x` versions, say that breaking changes may only bump minor under the project's own policy.
- This is a suggestion. If the user gave a version, use theirs.
- Release date: use the date the user gives, or today's date from the system (`date +%F`). Do not guess.

### Step 6: Output in Keep a Changelog format

```
## [X.Y.Z] - YYYY-MM-DD

### Added
- ...

### Changed
- **BREAKING:** ...

### Deprecated
### Removed
### Fixed
### Security
```
- Omit empty sections. Keep the section order above.
- If `CHANGELOG.md` exists, insert the new section under `## [Unreleased]` (create the heading if missing) or directly above the latest release, and keep the file's existing style.
- If it does not exist, create it with the standard header (`# Changelog`, a line referencing Keep a Changelog and Semantic Versioning, `## [Unreleased]`).
- Link references at the bottom (`[X.Y.Z]: https://github.com/OWNER/REPO/compare/vPREV...vX.Y.Z`): build them from `git remote get-url origin` only for GitHub or GitLab style remotes; otherwise omit them.

### Step 7: Report
After the changelog section, add:
```
Commits analyzed: N | Included: N | Skipped (chore/docs/etc.): N
Suggested version: X.Y.Z (reason)
Needs review: (ambiguous commits with hash and subject, or "none")
```

## Release notes mode (GitHub Releases, announcements)
If the user asks for release notes rather than a changelog: write a short summary (2 to 3 sentences) of what matters most, then breaking changes first, then highlights grouped by theme. Add contributors (from commit authors) only if the user wants them.

## Rules
1. Never invent changes, versions, dates or references. Everything comes from the commits or the user.
2. Breaking changes always come first within their section and are clearly marked.
3. Prefer fewer, clearer lines over a dump of every commit.
4. If the history is too messy to classify (for example only "update" or "fix stuff" messages), say so and list the commits under Needs review rather than inventing descriptions. Suggest Conventional Commits for the future in one sentence.

## Example

Commits since the last tag:
```
a1b2c3d feat(export): add CSV export to reports (#41)
d4e5f6a fix: prevent crash when config file is empty (#44)
b7c8d9e feat!: drop support for Node 16
f0a1b2c chore: bump eslint
c3d4e5f docs: fix typo in README
e6f7a8b perf(search): cache index lookups (#47)
```
Output:
```
## [2.0.0] - 2026-10-30

### Added
- CSV export for reports (#41)

### Changed
- **BREAKING:** Dropped support for Node 16.
- Faster search through cached index lookups (#47)

### Fixed
- Fixed a crash when the configuration file is empty (#44)
```
Report: Commits analyzed: 6 | Included: 4 | Skipped: 2 (chore, docs). Suggested version: 2.0.0 (breaking change: Node 16 dropped). Needs review: none.
