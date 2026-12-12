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
Explain a rejected option only when the trade-off matters.

1. **YAGNI** — cut anything speculative not required by the spec.
2. **Reuse** — existing helper, module, or pattern in this repo.
3. **Stdlib** — language standard library.
4. **Native** — platform or framework built-in.
5. **Existing dep** — dependency already installed in the project.
6. **One-liner** — simple inline expression.
7. **Minimum viable change** — smallest clean custom implementation.

### 2. Fit the repo
Read nearby code and tests. Match existing conventions.
- Extract for two real callers or a clear domain boundary with a stable API.
- Generate code only where repetition makes drift likely. Name the source,
  generator, generated-file marker and exact regeneration command if used.

### 3. Record the decision
Give the approach, why it fits and the files to change. Include meaningful
trade-offs and update the proof plan if the approach changes what needs testing.
For a routine change, a sentence can cover all three.

Ask for approval before `/build` if the decision is still open.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line as the `learn` skill describes before finishing.
