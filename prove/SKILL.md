---
name: prove
description: >-
  Use to decide how a change will be proven, or to produce that proof. `plan`
  mode (at spec/issue time) writes a short Proof Plan — claims, evidence, pass
  bar, splash zone — onto the issue. `run` mode (after build, during review)
  executes it with the strongest harness available (end-to-end run, simulation,
  Playwright/headless capture, tests) and leaves a Proof Receipt trail on both the PR and its issue.
  Also use when the user asks "how do we know this works / is safe / is the limit".
user-invocable: true
---

# Prove — Plan the Proof, Then Leave Receipts

Proof of work comes first: we know what "done" means before building, and we can
show it after. Pick the method that fits the change; these are the rules, not a
script.

## Mode
- `/prove plan [issue]` — no diff yet. Default when called from `/spec` or with an issue.
- `/prove run [pr|issue]` — a diff exists. Default when called from `/build` or `/review`.
- No argument: infer from the branch (diff vs. main → `run`, else `plan`) and say which.

## Rules of Evidence
1. **Every claim is falsifiable.** State the result that would have failed it.
   "Works" is not a claim; "a run with 200 enemies holds ≥60 fps for 60 s" is.
2. **Strongest practical evidence wins:** real end-to-end run > simulation /
   replay > driven harness (Playwright, headless capture, scripted input) >
   targeted tests > static reasoning. Say why a weaker rung was enough.
3. **Load-bearing reasons need receipts too:** "X is our limit", "Y is the best
   method", "Z is secure" each cite a measurement, a source, a test, or carry a
   labelled `[Estimate — confidence, assumes …]` plus what would settle it.
4. **Negative control where cheap:** show the check fails without the change
   (test red on main, bug reproduced before the fix). It proves the check bites.
5. **Reproducible:** commands, commit SHA, seed/scenario, and environment.
6. **Faithful:** failed or unproven stays in the receipt as ❌ / ⚠️. Never round up.

Read the project profile first (`~/.claude/skills/shared/PROFILE.md`) for where
issues live and which templates apply.

## Harness Discovery (both modes)
Before inventing anything, look for what the repo already has: `CLAUDE.md`,
`README`, `tools/` or `scripts/` (qa, screenshot, sim, e2e, bench), test configs,
CI workflows, and any PR-media publisher. Use those first. Only propose a new
harness when none can produce the evidence, and keep it throwaway unless it
will be reused.

## `plan` Mode
1. Read the issue/spec and the code it touches.
2. Map the **splash zone**: what else could break by accident — callers of the
   touched code, shared state/config, saved data or formats, determinism, perf
   budgets, visuals/audio, security/trust boundaries. Use impact tooling if available.
3. Write the Proof Plan (≤ ~15 lines, scannable):

```markdown
## Proof plan
| # | Claim (falsifiable) | Evidence & how | Pass bar |
|---|---|---|---|
| 1 | … | `command` / harness + what's captured | … |

**Splash zone (also check):** area → check, one line each
**Negative control:** what should fail before the change
**Open risks:** what we can't prove cheaply, and why that's acceptable
```

4. Put it on the issue (in the profile's issues repo, `-R <repo>`): replace the issue's existing `## Proof plan` section, or
   add one (`gh issue view` → `gh issue edit --body-file`). No tracker → return
   it in the spec. Never append duplicate plans.

## `run` Mode
1. Load the Proof Plan (issue/spec). Missing → draft one first, flag that it was
   written after the fact.
2. Check the diff for splash-zone areas the plan missed; add them.
3. Execute each claim with the planned harness. Capture artifacts (screenshots,
   recordings, logs, metrics, test output) under the repo's evidence convention,
   else `.proof/<branch>/` listed in `.git/info/exclude` (never committed).
4. Write the Proof Receipt:

```markdown
## Proof receipt — <short SHA>
| # | Claim | Result | Evidence |
|---|---|---|---|
| 1 | … | ✅ / ❌ / ⚠️ not proven | command + key output line, or image link |

**Splash zone:** area → ✅/❌ + how checked
**Negative control:** what failed before, passes now
**Repro:** commands, seed/scenario, environment
```

5. Publish it in both places, so non-engineers (Product, QA) find it on the
   issue without digging through the PR:
   - **PR:** the full receipt as the body's `## Proof receipt` section, replaced on re-run.
   - **Issue** (profile's issues repo): a `## Proof receipt` section under the
     `## Proof plan` (headline per claim, splash-zone result, PR link), replaced
     on re-run, plus a one-line comment so watchers get notified.
   - Images via the repo's media publisher if one exists. No PR → issue only; no tracker → return it.
   A receipt is only valid for the SHA it names — re-run after new commits.

**Next step:** In `plan` mode, confirm the plan and continue `/decide` or
`/build`. In `run` mode, fix any ❌ or hand the receipt to `/review`.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line per `~/.claude/skills/learn/SKILL.md` before finishing.
