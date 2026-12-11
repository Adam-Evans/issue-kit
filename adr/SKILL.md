---
name: adr
description: >-
  Use when creating, reviewing, or superseding an Architecture Decision Record
  (ADR) — or when evaluating major technical choices, system boundaries, or
  platform/vendor trade-offs. Explores existing repo standards and prior ADRs
  first, grills branch-by-branch with best-practice research, and produces an
  implementation-free ADR with diagrams, traffic-light analysis, proofs,
  trade-offs, reversibility, and re-evaluation triggers.
user-invocable: true
---

# ADR — Architecture Decision Record

Produce high-signal, implementation-free Architecture Decision Records grounded
in repo standards, researched best practices, and explicit trade-offs.

## Communication Contract (Always On)
- **Lead with the recommendation or question.** No filler or tangents.
- **State recap:** Start each interview round with a 2–3 line `Locked so far:` summary.
- **Recommended defaults:** Every question includes a `(Recommended)` option and
  a 1-line trade-off.
- **Fact vs. Estimate:** Always label estimates explicitly (`[Estimate — Med confidence, assumes X]`)
  so assumptions are never mistaken for verified proofs.
- **One next step:** End every turn with one concrete action.

## Hard Guardrails
1. **No implementation specifics:** Define the decision, boundaries, contracts,
   invariants, and trade-offs—never code snippets, class/file edit lists, or
   line-by-line wiring.
2. **Diagrams & supporting docs encouraged:** Use Mermaid diagrams (component,
   sequence, state, data flow) and link companion docs (spikes, cost models,
   benchmarks, threat models) when ideas need deeper backing.
3. **Immutability:** Never rewrite an `Accepted` ADR's decision. To change
   course, create a new ADR and cross-link `supersedes` / `superseded-by`.

## Procedure

### 1. Explore Existing Standards First (Read-Only)
Before asking a single question, inspect the repo for:
- Existing ADR folders (`docs/adr/`, `docs/decisions/`, `adr/`, etc.), naming,
  numbering, and template conventions (adopt the repo's format if one exists,
  adding any missing required sections below).
- Prior accepted ADRs, architectural guidelines, and tech-stack constraints that
  this decision must respect or supersede.
- Summarize relevant constraints in ≤5 bullets.

### 2. Research & Grill Branch-by-Branch
Combine active best-practice research (official docs, industry norms, failure
modes, operational cost) with structured questioning until drivers and options
are sharp:
- **Problem & Decision Drivers:** Business/technical forces, SLOs, compliance,
  team skills, cost, timeline.
- **Reversibility (Door Type):** One-Way Door (costly/irreversible → demand
  stronger proofs & stakeholder sign-off) vs. Two-Way Door (cheap to reverse →
  keep lightweight).
- **Candidate Options:** At least 3 options total—our proposed option plus ≥2
  credible alternatives (include **Status Quo / Do Nothing** when viable).
- **Proofs & Unknowns:** What can be proven now (benchmarks, docs, repo data,
  small spike) vs. estimated with explicit assumptions. Prove the claims the
  decision leans on: why a number is the limit, why the chosen option beats the
  runner-up on the top driver, why it is secure. A cheap spike beats an argument.

### 3. Draft the ADR
Save to the repo's ADR directory using its numbering convention (default:
`docs/adr/NNNN-short-kebab-title.md`). Include:

```markdown
---
status: Proposed # Proposed | Accepted | Rejected | Deprecated | Superseded by ADR-XXXX
date: YYYY-MM-DD
door-type: One-Way | Two-Way
decision-makers: []
consulted: []
informed: []
supersedes: null
---

# ADR-NNNN: <Short Decision Title>

## Context & Problem Statement
Factual problem, existing standards/constraints, and why a decision is needed now.

## Decision Drivers
- Quantified or concrete drivers (ranked by priority).

## Architecture Overview
Mermaid diagram showing boundaries, interactions, or state/data flow (no code).

## Options Considered
Brief 1–2 line description of each option (including Status Quo where relevant).

## Traffic Light Analysis
| Driver | Option A (Chosen) | Option B | Option C / Status Quo |
| :--- | :---: | :---: | :---: |
| Driver 1 | 🟢 Short reason | 🟡 Short reason | 🔴 Short reason |

*Legend: 🟢 Strong fit / low risk · 🟡 Acceptable with mitigation · 🔴 Poor fit / blocker*

## Proofs, Estimates & Trade-offs
For each option:
- **Evidence / Proof:** Citations, repo measurements, spike results, or labelled
  `[Estimate — High/Med/Low confidence, assumes ...]`.
- **Gains (Pros):** What becomes easier or stronger.
- **Costs & Risks (Cons):** What we sacrifice, operational burden, lock-in, debt.
- **Mitigations** (for any 🟡/🔴 on the chosen option).

## Decision Outcome
**Chosen Option:** <Option> — concise synthesis of why it wins on the top drivers.

## Consequences & Confirmation
- **Positive / Negative consequences** across teams, operations, and future work.
- **Confirmation / Fitness Function:** How we'll verify this decision holds in
  practice (metric, review date, architectural check — no implementation code).
  Phrase it so `/prove` can turn it into falsifiable claims for the issues it spawns.

## What Would Change Our Mind (Re-evaluation Triggers)
- Concrete, measurable tripwires that justify superseding this ADR.

## Supporting Docs & References
- Links to companion idea docs, spikes, benchmarks, cost models, or prior ADRs.
```

**Issues & templates:** before creating or editing an issue, read the project
profile (`~/.claude/skills/shared/PROFILE.md`): the issues may live in another repo
(`gh … -R <issues-repo>`), on a board with required fields, with a template to fill.

**Next step:** Present the draft (or ask the first grilling round), confirm any
supporting docs to generate, and flag stakeholders to consult before marking
`Accepted`.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line per `~/.claude/skills/learn/SKILL.md` before finishing.
