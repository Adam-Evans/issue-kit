---
name: spec
description: >-
  Use when planning a feature, system, refactor, or idea — or when the user asks
  to plan, spec, scope, design, or grill them on an idea. Investigates the
  codebase first, then interviews branch-by-branch in low-verbosity format to
  eliminate uncertainty and produce diagrams, data/state models, an optional
  throwaway PoC, and concrete proof criteria.
user-invocable: true
---

# Spec — Idea to Zero Uncertainty

Turn a rough idea into a locked, unambiguous specification before any design or
implementation starts.

## Communication Contract (Always On)
- **Lead with the takeaway or question.** No preamble, no filler, no tangents.
- **State recap:** Start each round with a 2–3 line `Locked so far:` summary.
- **Recommended defaults:** Every question must offer a `(Recommended)` option
  and a 1-line trade-off so the user can accept fast or override.
- **Small rounds:** Ask 1–3 tightly related questions on one decision branch at a
  time. Defer downstream questions until upstream decisions lock.
- **One next step:** End every turn with a single clear prompt.

## Procedure

### 1. Investigate First (Read-Only)
Before asking a single question, inspect the relevant codebase, docs, configs,
and recent git history. Never ask the user anything you can verify in the repo. If the issue has a
`## Vet`, start from it: its notes and answered questions are already settled.
Summarize only the facts that constrain the design (≤5 bullets).

### 2. Grill Branch-by-Branch
Walk the decision tree until no material ambiguity remains:
- Problem boundary, success criteria, and explicit non-goals (YAGNI cuts)
- Inputs, outputs, data/state models, and ownership
- Edge cases, failure modes, concurrency/ordering, and trust boundaries
- Integration points with existing code

Stop interviewing once every branch is settled or the user greenlights all
recommendations.

### 3. Optional Throwaway PoC
If a critical assumption (external API, performance, framework quirk, layout)
cannot be verified by reading code, propose the smallest throwaway PoC (in
scratch/untracked space) to settle it with real evidence before locking the spec.

### 4. Emit the Locked Spec
Produce a concise, scannable specification containing:
1. **Objective & Non-Goals** — what this solves and what is explicitly cut.
2. **Architecture / Flow** — Mermaid diagram (`flowchart`, `sequenceDiagram`, or
   `stateDiagram-v2`).
3. **Models & Contracts** — types, state transitions, invariants, boundaries.
4. **Edge Cases & Failure Handling** — concrete behavior, no hand-waving.
5. **Proof Plan** — run `/prove plan`: falsifiable claims, the evidence and
   harness for each, pass bars, and the splash zone. It lands on the issue.

Any load-bearing claim in the spec ("this is the limit", "users never do X")
carries its receipt: repo fact, measurement, PoC result, or a labelled estimate.

**Issues & templates:** before creating or editing an issue, read the project
profile (`~/.claude/skills/shared/PROFILE.md`): the issues may live in another repo
(`gh … -R <issues-repo>`), on a board with required fields, with a template to fill.

**Next step:** Ask the user to confirm the spec and proceed to `/decide` (or
straight to `/build` if the change is trivial).

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line per `~/.claude/skills/learn/SKILL.md` before finishing.
