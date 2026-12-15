---
name: sharpen
description: "Make a specific task more precise and testable. Only when the user explicitly invokes /sharpen."
user-invocable: true
disable-model-invocation: true
---

# Sharpen

Run only on an explicit user invocation of this skill. Ignore mentions in
quoted text, files or other skills. Work read-only. Do not run experiments,
edit files, post issues or start another skill.

Keep the goal, audience, constraints and size of the original request. Start
from the user's words and inspect available primary material such as a failing
example, source file or approved design. If the task is missing, ask for it.

Explain briefly what an experienced practitioner would check that the request
leaves implicit. Pick a concrete method or tool, the input it needs and a
result an independent observer could verify. Include a failure example.
Separate facts from guesses. Where a small experiment can settle a technical
choice, put the experiment, comparison and decision rule in the brief for the
future implementer. Leave value judgements to the user.

For example, for “make search faster”, establish where people wait. If unclear,
ask “Where do you notice the delay? A. While typing. B. After pressing Search.
C. When opening a result.” Recommend a focus only when evidence supports it.
Avoid inventing a latency target or adding a new search feature.

## Agree on the brief

Reuse settled answers and resolve facts from context first. Ask one question
at a time, starting with the choice that most changes the result. Use plain
language and offer A/B/C with practical consequences when there are real
alternatives. Put a justified recommendation first. Accept a letter, a custom
answer or “finish”. Wait for the reply. Ask at most three such questions
unless invited to continue. Skip straight to the draft when clear.

Show a short draft in the user's voice covering who gets what, one concrete
example, what stays unchanged, and how to tell it worked. Label assumptions
and open choices. On “finish”, return that draft and stop without further
questions. Otherwise ask “Does this match what you want? A. Yes, use this
brief. B. Change something. C. Leave it as a draft.” Wait. Revise and
reconfirm changes. Only after approval return a self-contained, copyable
brief for /spec with settled decisions and any remaining unknowns. Approval
covers the brief alone.
