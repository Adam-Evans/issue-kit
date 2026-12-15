---
name: vet
description: >-
  Use before picking up an issue, from anyone (us, Product, others), or when
  asked "is this ready / clear / blocked / too big". Checks it against the real
  code: is it clear, does it make sense, can we find what we need, is it blocked
  or oversized, what questions remain and who should answer them, and what we
  learned that helps the next person. Cheap by default.
user-invocable: true
---

# Vet — Ready to Pick Up?

Read the issue and the code it touches, then answer six questions in plain
English. Be cheap: targeted greps and reads, no subagents unless the issue is
huge. Stop early once a blocker or duplicate is found.

## Procedure
1. **Load:** the issue, its comments, linked issues/PRs, and any earlier
   `## Vet` (re-check only what changed since). Project profile:
   the `profile` skill (the issues repo may differ from the code repo).
2. **Right repo, before any digging.** Issues often live in one repo and the
   work in another, and the issue may not say which. Work it out cheaply, in order:
   the profile's `code-repos` map → where linked or sibling PRs landed → labels,
   paths, components or URLs named in the issue → a quick grep of two or three
   named identifiers in the current checkout (no hits = probably wrong repo).
   - Clear and checked out locally → dig there (say which).
   - Clear but not checked out → vet from the issue plus `gh` reads only; note it.
   - Unclear → attended: ask, with the best guess as *(Recommended)*; unattended:
     skip the code dig, add an **[Eng]** question "which repo?", and say so.
   Once confirmed, offer to add the mapping to the private profile.
3. **Check against the code**, not the issue's word for it:
   - **Clear:** one objective, and "done" can be checked.
   - **Makes sense:** premises true today (the bug exists, the thing is missing,
     not already done, not a duplicate). Check the decision's scope and success
     measure. Trace a real caller before counting behaviour as shipped. Mark
     missing evidence unknown and continue with what you can verify.
   - **Findable:** the code, assets, docs, designs and access it needs exist and are named.
   - **Blocked:** by another issue, a decision, a person, or missing access.
   - **Size:** one reviewable PR, or split (name the slices in one line each).
4. **Questions:** only ones the repo can't answer, each tagged with who should
   answer: **Eng**, **Product**, **Design**, or a named person.
5. **Notes for the next person:** what you had to dig for: file paths, related
   code, gotchas, prior attempts. This is the part that saves the next reader time.

## Epics & Sub-Issues
Find the family with `gh api repos/<r>/issues/<n>/sub_issues` (and the parent via
`…/<n>/parent`; 404 = none). No real sub-issues? Families also show up as
task lists, "Part of #N" lines, or a title series like "(3/6)": treat those the
same way. Spend the code digging on the one issue being picked up;
everything else gets a light read.
- **Vetting the epic:** judge the whole (goal, are the slices right and in a
  sensible order, gaps or overlaps, questions that cut across). Give each child
  one row from its title and body. For an implemented series, spot-check each
  child's criteria against the branch and base before claiming coverage.
  A 🔴/🟡 means
  "vet this one properly before picking it up".
- **Vetting a child:** read the parent first. It has a `## Vet` → reuse its notes
  and answered questions. No vet → read only its goal and the sibling titles, to
  check this child fits and doesn't overlap a sibling. Don't vet the whole epic
  unasked; suggest it if the parent looks shaky.
- **Where notes go:** epic-wide findings go on the parent's vet (or are listed as
  "for the epic" if it has none); child-specific findings stay on the child.

## Splitting
Never split without asking. Creating issues is visible to everyone.
- A vet that says "split" lists the slices in it, one line each.
- Attended: one question for the whole set (multi-select of the slices,
  *Create all (Recommended)*), not a prompt per slice. Create the chosen ones as
  sub-issues of the original using the profile's template, labels and board
  fields, and link them in the vet.
- Unattended: list the slices only; never create them.

## Output
```markdown
## Vet — <date>: 🟢 Ready | 🟡 Ready once questions answered | 🔴 Not ready
| Check | | Why |
|---|---|---|
| Repo | 🟢/🟡/🔴 | where the work lives, and how we know |
| Clear | 🟢/🟡/🔴 | one line |
| Makes sense | … | … |
| Findable | … | … |
| Blocked | … | … |
| Size | … | one PR / split into … |
| Sub-issues | … | epics only: one row per child, 🟢/🟡/🔴 + one line |

**Questions:** [Product] … · [Eng] …
**Notes for the next person:** `path/file` — why it matters · …
**Next:** `/spec` · answer the questions · split · close as done/duplicate
```

Preview it, then on a yes post it as a comment on the issue, editing the earlier
`## Vet` comment if there is one. Unattended: post only if the profile says
`vet-post: auto`, otherwise return it. Never edit the issue's own title, body,
labels or fields.

**Next step:** 🟢 → `/spec` (it starts from this vet). 🟡/🔴 → the one action that unblocks it.

## Learn
If this run hit friction (a miss found later, a user correction, wasted effort), log one
line as the `learn` skill describes before finishing.
