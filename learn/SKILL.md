---
name: learn
description: >-
  Use periodically (e.g. fortnightly) or when asked "what have we learned / how
  do the skills improve". Turns logged lessons and escaped bugs into
  project-agnostic skill improvements and project-specific profile updates, each
  approved by a person. Also defines how every workflow skill logs a lesson.
user-invocable: true
---

# Learn — Close the Loop

The skills already leave a trail: vets, proof plans, receipts, review verdicts.
Learning is checking that trail against what actually happened, then changing
the right thing: a project's profile, or a skill for everyone.

## Logging a Lesson (every workflow skill, at the end of a run)
Log only on friction, never routinely. Signals worth a line:
- **Downstream miss:** a later stage found what an earlier one should have
  (vet 🟢 but spec hit a blocker; review found a bug outside the planned splash zone).
- **Correction:** the user overrode a recommendation or fixed the output.
- **Escaped bug:** a bug traced to a PR that passed review.
- **Waste:** a step cost a lot and found nothing, or the wrong repo or harness was used.

Append one line to `~/.claude/learning/inbox.md` (private):
`- <date> · <skill> · <signal> · <what happened, in general terms> · <suggested change> · <project key>`

Then decide the scope:
- **Project fact** (where things live, which harness, a recurring gotcha) →
  offer to update that project's profile or `AGENTS.md` now. It doesn't go in a skill.
- **Skill behaviour** → leave it in the inbox for `/learn`.

## The `/learn` Run
1. **Gather:** the inbox, plus a cheap sweep for escaped bugs: recently closed
   bug issues that link a PR with a `## Review — ✅`. Ask what the vet, proof plan
   or review missed.
2. **Cluster:** group lessons by skill and cause. Promote a cluster only if it
   repeats (≥2 lessons, ideally from ≥2 projects) or one miss was severe. A
   one-off stays in the inbox, and lines older than ~3 months with no repeat are dropped.
3. **Make it project-agnostic:** write the change as a general rule. No project,
   repo, person or team names, no internal URLs, no secrets. If the rule only makes
   sense for one project, it's a profile change instead.
4. **Admission bar.** Skills are shared, so a change gets in only if it passes all of:
   - **Evidence:** ≥2 independent lessons (different projects or people), or one
     severe escaped bug. Cite them, anonymised.
   - **General:** it would help a team that has never seen this project. Any
     project noun left in it → it's a profile change, not a skill change.
   - **Principle, not procedure:** a rule or heuristic the agent applies with
     judgement, not a step-by-step script for one case.
   - **Not already covered:** if an existing line should have caught it, sharpen
     that line; don't add a second one.
   - **Net size:** prefer zero or negative line growth. A skill over ~120 lines
     must cut something to add something.
   - **Proven:** replay the case that triggered it (or a sanitised copy) and show
     the changed skill would have caught it, and that a recent clean run doesn't
     get noisier.
   Fails any → stays in the inbox, with the reason.
5. **Propose and land:** one change per PR to the skills repo, small and
   self-contained. Its body has the diff, the anonymised lessons, the replay
   proof, and a re-evaluation trigger (e.g. "revert if the miss rate hasn't moved
   after ~10 runs"). A person merges; delete the inbox lines it used.
6. **Report:** changes made, clusters still watching, one line on the trend
   (are escaped bugs and misses going down?).

Never edit a skill from inside a normal run. Changes go through `/learn` and a person.

**Next step:** approve or reject each proposed change.
