---
name: build
description: >-
  Use when implementing a feature, bug fix, or refactor — or when the user asks
  to build, implement, or ship a locked spec/decision. Enforces minimal clean
  architecture, strict no-fluff comment discipline, and a mandatory verification
  gate proving the objective is solved without regressions.
user-invocable: true
---

# Build — Minimal Implementation + Hard Proof

Implement the locked design cleanly, then prove it works and broke nothing.

## Pre-Flight
- Read the target files and neighboring conventions before editing.
- If requirements or architecture still have material uncertainty, stop and
  recommend `/spec` or `/decide` instead of guessing.

## Implementation Rules
1. **Smallest clean diff:** Follow the locked file plan. Do not refactor
   unrelated code or invent unrequested abstractions.
2. **Good architecture, repo style:** Match existing conventions; improve
   locally only where it directly makes the change cleaner and more maintainable.
3. **Strict comment discipline (`no-comments`):**
   - **Never** write comments that narrate *what* the code does, restate
     identifiers, or label obvious blocks (`// update state`, `// loop items`).
   - **Only** comment *why* (non-obvious invariants, protocol/hardware quirks,
     workarounds, safety boundaries) or doc-comments required by repo standards.
4. **No safety shortcuts:** Keep trust-boundary validation, error handling,
   determinism, and resource limits intact.

## Mandatory Proof Gate
A clean build or compile is **not** proof. Before reporting done:
1. **Prove the objective:** Run `/prove run` against the issue's Proof Plan
   (none → draft one first and say so). Real behaviour, not just green tests.
2. **Prove no regressions:** Run the relevant existing suites, plus a check for
   each splash-zone area in the plan.
3. **Self-audit the diff:** Run `git diff --stat` and inspect your diff for
   stray narrating comments, debug prints, dead code, or unintended edits.

## Report Format
- **Done:** 1–2 lines summarizing the change + clickable file links.
- **Proof:** Receipt link or table — each claim, command, observed result.
- **Skipped / Risks:** What was intentionally left out and any residual risk.
- **Next step:** One concrete action (usually: open PR, then `/review`).

Opening the PR: fill the PR template and link the issue in the profile's issues
repo (`~/.claude/skills/shared/PROFILE.md`); put the Proof Receipt in the body.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line per `~/.claude/skills/learn/SKILL.md` before finishing.
