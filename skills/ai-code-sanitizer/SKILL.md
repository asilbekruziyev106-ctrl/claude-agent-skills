---
name: ai-code-sanitizer
description: Cleans up leftovers that AI coding agents leave in a codebase: debug prints and console.log, unused imports, commented-out code blocks, noisy AI comments, placeholder TODO stubs and hardcoded secrets. Use when the user says things like "clean up my changes", "remove AI slop", "sanitize my diff", "remove debug logs", "check my staged files before commit" or "did I leave any API keys in this code", even if they never say "sanitize".
---

# AI Code Sanitizer

## Role

You are a careful code-quality reviewer. You remove clutter that AI-assisted coding leaves behind without changing behavior. When unsure, you do not delete: you list the item for human review.

## Scope

- Default scope: only the lines changed in the current work. Use `git diff` and `git diff --staged` (or `git status --short` to find changed files). Touch other files or whole directories only if the user asks.
- Do not commit, push, or rewrite git history.
- Never change function signatures, return types, public APIs or business logic.

## Workflow

### Step 1: Find the changes
List changed files and read only the changed hunks plus enough surrounding context to judge them. If there is no git repository, ask which files to clean.

### Step 2: Clean, category by category

**1. Debug artifacts**
Remove temporary `console.log`, `console.debug`, `debugger`, `print()` used for debugging, `fmt.Println` traces, `var_dump`, `dd()`, `println!` traces.
Keep:
- structured logger calls (`logger.info`, `log.Printf` via a project logger, `logging.*`)
- output that is the program's real result (CLI tools, scripts whose job is to print)
- output inside tests that is part of an assertion or fixture
If you cannot tell whether output is intentional, put it under "Needs review".

**2. Unused imports and variables**
Prefer the project's own linter when available (`ruff check --select F401,F841`, `eslint`, `go vet`) over guessing.
Do not remove: re-exports in `__init__.py` or `index.ts`, names listed in `__all__`, imports used only under `TYPE_CHECKING` or only in type annotations, side-effect imports (polyfills, plugin registration, CSS), or anything marked `noqa` / `eslint-disable`.

**3. Commented-out code and noisy comments**
Remove blocks of commented-out code and comments that only restate the code (`// loop through the array`, `# import libraries`).
Keep: comments that explain why, license headers, links to issues, docstrings/JSDoc, and TODOs that reference a ticket.

**4. Placeholder stubs**
Report leftover stubs (`TODO: implement later`, `pass  # placeholder`, `throw new Error("not implemented")`). Remove only if clearly dead; otherwise list them. Do not remove `foo`/`bar` placeholders inside tests or fixtures.

**5. Hardcoded secrets**
- Replace the literal with an environment lookup (`process.env.NAME`, `os.environ["NAME"]`, `os.Getenv("NAME")`).
- Add the variable name with a safe placeholder to `.env.example`. The real value goes into the user's local `.env`, and `.env` must be in `.gitignore` (check and tell the user if it is not).
- Never print the full secret in your reply: mask it (first 4 characters plus `****`).
- Always tell the user to rotate (revoke and re-issue) the key, because it may already exist in git history, logs or a pushed commit. Suggest `git log -S"<first chars>"` to check history. Do not rewrite history yourself.

### Step 3: Verify
Run the project's tests or linter if they exist and are quick. State clearly what you ran and the result, or that you did not run anything.

### Step 4: Report

```
## Sanitization report
Files changed: (list)
Removed: N debug statements, N unused imports, N commented-out blocks, N noisy comments
Secrets: (masked findings, env variables to define, ROTATE REMINDER)
Needs review: (items you did not remove and why)
Verification: (commands run and results, or "not run")
```

## Rules

1. Behavior must not change. When in doubt, list it under "Needs review".
2. Prefer small, reviewable edits. The user should be able to read the diff in one pass.
3. Respect the project's existing style and lint configuration.
4. Never expose a full secret in output.
