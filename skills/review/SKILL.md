---
name: review
description: >-
  Use before merging a branch or PR — or when the user asks to review, check,
  sign off, or "is this ready". A due-diligence gate: checks the diff against its
  spec/ADR/issue, hunts for accidental breakage in the splash zone, confirms repo
  rules and trust boundaries, and requires a current Proof Receipt from `/prove run`.
  Ends with a verdict, a written trail on the PR, and the team's own way of
  announcing review work (e.g. a Slack thread), remembered per project. Can
  sweep or watch every ready (open, non-draft) PR, filtered by an opt-in author whitelist.
user-invocable: true
---

# Review — Is This Trustworthy Enough to Merge?

Answer one question with evidence: does this change do what we said, only what
we said, without breaking anything else? Judgement over checklist; every
verdict line points at proof.

## Modes
- `/review [pr]` — one PR (default: this branch's). The user asked, so the
  author whitelist doesn't apply.
- `/review --all [--author a,b] [--channel]` — one sweep of every ready PR.
- `/review --watch [interval]` — the sweep on a schedule. See Batch & Watch.

Load the project profile first (the `profile` skill): it says where
issues live, the templates, the comms recipe and the watch settings.

## Procedure (one PR)

### 0. Pick Up
Load this project's comms recipe (see [comms.md](comms.md)) and run its
**on pickup** steps, if any, before starting.

### 1. Load Intent
Find what was promised: linked issue, spec, ADR, `/decide` record, the
`## Proof plan`. No stated intent → say so; review against the PR description
and flag the gap.

### 2. Intent vs. Diff
Read the full diff (`git diff <base>...HEAD`). Note:
- **Missing** — trace claimed behaviour from a real entry point. Compare the
  receipt with the agreed measure or original reference. Flag gaps as unproven.
- **Extra** — unrequested features, refactors, or abstractions (scope creep).
- **Drift** — the build chose a different approach than the decision record,
  without a stated reason.

### 3. Correctness & Splash Zone
- Line-level bug hunt: use `/code-review` if available, else review it yourself.
- Splash zone: trace callers, shared state, data formats, config, determinism,
  perf, and visuals the diff reaches. Compare with the plan's splash zone; any
  new area needs a check in the receipt. When actions can interact, check the
  riskiest order against the intended final state, including delayed work.
- Trust boundaries: anything touching input parsing, auth, secrets, file/network
  I/O, or permissions gets an explicit "why this is safe" with evidence.

### 4. Repo Rules
Check the change against `AGENTS.md`/`CLAUDE.md`, the PR template, and repo standards (style, test placement,
asset/meta pairing, forbidden APIs, comment discipline). Cite the rule broken.

### 5. Proof
Require a Proof Receipt for the current HEAD SHA. Missing, stale, or with gaps →
run `/prove run`. Spot-check one claim yourself rather than trusting the receipt.

### 6. Verdict & Trail
Record the verdict on the PR. On the linked issue, combine the verdict,
must-fixes and PR link with the proof summary when possible. Avoid duplicate
notifications when the recipe already covers these steps.

```markdown
## Review — <short SHA>: ✅ Ready | 🟡 Ready with risks | 🔴 Not ready
- **Intent:** matches / missing … / extra …
- **Splash zone:** areas checked → result
- **Rules & boundaries:** ok / cited breach
- **Proof:** receipt link; spot-check: <what I re-ran> → <result>
- **Must fix before merge:** … (or none)
- **Accepted risks:** … (or none)
```

Never merge from this skill. A 🔴 lists the smallest set of fixes that flips it.

### 7. Communicate
Run the recipe's **on verdict** steps for this verdict, then report what was sent
and where (links). A step whose tool isn't available is skipped and reported,
never swapped for another channel.

## Batch & Watch
1. **Queue:** open, non-draft PRs matching the profile's `ready` rule, plus
   review requests found in the comms channel (`--channel`, per
   `channel-requests`). `--author` narrows the queue further.
2. **Whitelist:** read `authors-allow` from the private profile only (never a
   repo file). Drop any PR whose author isn't in it (empty =
   only the user's own PRs). Some people don't want automatic reviews. Never
   widen the list without the user.
3. **Skip done work:** drop PRs that already have a `## Review — <SHA>` for their
   current head SHA, or that someone else has picked up per the recipe. The PR
   itself is the state, so there's no local tracking file.
4. **Run:** review the PRs one at a time, oldest first, at most `max-per-tick`
   (default 3) per sweep. Heavy proof harnesses never run in parallel.
5. **Summary:** one line per PR with its verdict and link, plus what was skipped and why.

**Watch** schedules the sweep with the built-in `/loop <interval> /review --all …`
(interval from the profile, default 15m). Each tick runs unattended: existing
profile only, no comms setup, no guessing. Stop with `/loop` stop or when the
queue has been empty for the profile's `idle-stop`, if set.

**Next step:** 🔴/🟡 → fix the must-fix list and re-run `/review`. ✅ → merge.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line as the `learn` skill describes before finishing.
