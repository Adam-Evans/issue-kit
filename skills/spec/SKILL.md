---
name: spec
description: >-
  Use when planning a feature, system, refactor, or idea — or when the user asks
  to plan, spec, scope, design, or grill them on an idea. Investigates the
  codebase first, asks about unresolved decisions and defines how to prove
  the result.
user-invocable: true
---

# Spec — Agree on the outcome

Read the relevant code, docs, config, recent history and any `## Vet` first.
Resolve questions from the repo first. Reuse settled answers. Summarize only constraints that affect the design.

## Resolve material questions
If the brief is clear, draft it directly. Otherwise ask 1–3 related questions
at a time. Lead with the decision, recommend a default and explain its trade-off.
Recap earlier choices only when they affect the answer. Stop when the user
accepts the defaults or the remaining details can safely wait for implementation.

If a critical assumption is still uncertain, propose the smallest disposable
experiment that would settle it. Support consequential claims with a source,
a measurement or a labelled estimate.

## Write the spec
State the outcome, boundaries and how to prove success. Include ownership,
interfaces, state changes, failure cases and trust boundaries where relevant.
Use a Mermaid diagram when it makes a flow easier to follow.

Read the project profile for issue location and templates. Use `/prove plan`
for testable claims, evidence, pass criteria and affected areas.

Confirm unresolved choices before `/decide`. Trivial changes can go straight
to `/build` once approved.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line as the `learn` skill describes before finishing.
