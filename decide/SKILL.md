---
name: decide
description: >-
  Use after planning/specifying and before writing code — or when choosing an
  implementation architecture, evaluating reuse/generalisation, or checking for
  code generation opportunities. Applies a 7-rung anti-bloat ladder, module
  extraction thresholds, codegen checks, and repo-style alignment.
user-invocable: true
---

# Decide — Architecture, Reuse & Codegen Gate

Lock the leanest, most maintainable implementation shape before editing code.

## Communication Contract
Lead with the recommendation. Short bullets, concrete file paths, zero filler.
End with one concrete next step.

## Procedure

### 1. Walk the Anti-Bloat Ladder
Evaluate the spec from top to bottom and stop at the **first** rung that fully
satisfies it (never compromising safety, error handling, or trust boundaries).
Show the work: for each rung above the winner, one line of evidence for why it
fails (the helper that doesn't fit and why, the API that lacks the feature):
1. **YAGNI** — cut anything speculative not required by the spec.
2. **Reuse** — existing helper, module, or pattern in this repo.
3. **Stdlib** — language standard library.
4. **Native** — platform or framework built-in.
5. **Existing dep** — dependency already installed in the project.
6. **One-liner** — simple inline expression.
7. **Minimum viable change** — smallest clean custom implementation.

### 2. Generalisation & Module Check
Ask: *Should any part of this be a reusable module or primitive?*
- **Extract / generalise ONLY if** there are ≥2 concrete callers now, OR it
  isolates a clean domain boundary with a small, stable API.
- **Keep local** if it has a single caller and speculative future reuse.

### 3. Codegen & Automation Check
Ask: *Is there repetitive, high-drift boilerplate (schemas, lookup tables,
registries, bindings, test fixtures) where a small generator script saves
tokens, time, and drift?*
- If yes: define the source of truth, generator script, generated file marker
  (e.g. `*.g.*` or generated header), and exact regen command.
- If no: state "No codegen justified" in one line.

### 4. Repo Style & Maintainability Alignment
Read 2–3 neighboring files in the target area. Match naming, folder layout,
error-handling style, and test structure. Note any small, local improvement
worth adopting without causing unrelated diff churn.

### 5. Emit the Decision Record
Output a tight 5-part summary:
1. **Approach** — winning ladder rung + 1-line rationale + why-not evidence for
   higher rungs.
2. **Generalisation** — extract vs. keep local + boundary.
3. **Codegen** — none, or exact generator contract.
4. **File Plan** — exact files to create/edit/delete (1 line each).
5. **Skipped** — complexity or abstractions intentionally rejected.
6. **Proof hooks** — any change to the issue's `## Proof plan` this shape
   implies (new splash-zone area, different harness). Update the issue if so.

**Next step:** Ask the user to approve the decision record and run `/build`.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line per `~/.claude/skills/learn/SKILL.md` before finishing.
