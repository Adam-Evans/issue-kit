---
name: deslop
description: >-
  Use periodically to audit recent git deltas for AI slop, code smells,
  over-commenting, dead code, and duplicated or near-identical patterns worth
  extracting. Tracks a last-run git marker and runs a deterministic pre-scan
  script first so the LLM only inspects flagged hunks. Pass `--deep` (or ask
  for an in-depth audit) to also verify that features added in the span work
  end-to-end without gaps, stubs, or missing behavior.
user-invocable: true
---

# Deslop — Delta-Scoped, Low-Token Hygiene

Clean up slop, drift, and duplicated patterns introduced since the last run—
without scanning the whole repository.

## Marker Convention
The last-clean commit is stored in the local git ref `refs/deslop/last` (zero
working-tree or commit-history pollution).

## Procedure

### 1. Run the Cheap Deterministic Pre-Scan First
From the repo, run `python3 <skill-dir>/scripts/delta_scan.py`. Resolve
`<skill-dir>` to the absolute directory containing this SKILL.md.
The scanner compares the working tree with `refs/deslop/last` (override with
`--since <ref>`) and includes untracked source files up to 512 KB.
Pass `--uncapped` for a full report including all duplicate locations. File
size limits still apply and skips go to stderr. Gitignored files are never
scanned (unless already tracked). Generated files are skipped when marked
`linguist-generated` in `.gitattributes`, or when the comments above the first
line of code carry a generator mark. `--include-vendor` turns that off and
includes vendor files too.
It flags suspicious comments, duplicate blocks, debug leftovers and large files.

If the repo has a fast local linter or analyzer, run it **only** on the changed
files reported by the scanner.

### 2. Inspect Only Flagged Hunks (Default Mode)
Read only the specific line ranges or diff hunks flagged by the pre-scan (plus
immediate callers if considering an extraction). Ignore clean files.

### 2b. In-Depth Feature Gap Audit (`--deep` Mode Only)
Run this step **only** when the user passes `--deep` or asks for an in-depth
audit (keeps default runs cheap):
1. List the commits in `<marker>..HEAD` (`git log --oneline <marker>..HEAD`) and
   group them by feature/behavior added or changed.
2. For each feature in the span, trace its intended behavior against any linked
   spec/ADR/commit message and verify end-to-end:
   - Entry points & wiring (is every new handler/UI/route actually hooked up?)
   - Core behavior vs. stubs/no-ops/hardcoded placeholders
   - Edge cases, error/failure paths, and state cleanup
   - Test coverage (do tests assert real behavior rather than trivial mocks?)
3. Flag any missing behavior, unwired code, or unverified edge cases under
   **Gaps** in the triage list.

### 3. Present a Tight Triage List
Group findings into up to 4 buckets, each with clickable file/line links:
1. **Strip** — narrating comments, dead code, debug leftovers, redundant checks.
2. **Extract** — duplicated or near-identical patterns (≥2 occurrences) worth
   consolidating into a shared helper/module.
3. **Simplify** — over-engineered wrappers, unnecessary indirection, style drift.
4. **Gaps** *(in `--deep` mode)* — missing behavior, stubs, unwired paths, or
   untested edge cases in features built during this span.

Lead with the count of findings and a `(Recommended)` action (e.g., *"Apply all
safe Strip items now, confirm Extract items"*). End with one concrete next step.

### 4. Apply, Prove & Advance the Marker
After applying approved cleanups:
1. Run the relevant tests/linter to prove behavior is unchanged.
2. Run the same scanner with `--mark` to record HEAD once the tree is clean,
   or immediately if requested.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line as the `learn` skill describes before finishing.
