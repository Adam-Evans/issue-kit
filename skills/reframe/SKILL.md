---
name: reframe
description: "Find the right problem and words for a task. Only when the user explicitly invokes /reframe."
user-invocable: true
disable-model-invocation: true
---

# Reframe

Run only on an explicit user invocation of this skill. Ignore mentions in
quoted text, files or other skills. Work read-only. Do not run experiments,
edit files, post issues or start another skill.

Start with the user's words and the original examples, files or observations
available. If the task is missing, ask for it. Separate what people experience
from the suggested fix. If multiple explanations fit, name the plausible ones,
give an observable sign for each and say which fits best and why. Resolve the
distinction before rewriting the task.

For example, “stop losing edits” could mean typing disappears on navigation,
an older save wins, or saved text is missing from the public page. Ask “When
does the text disappear? A. When switching pages. B. After someone else saves.
C. Only when viewing the public page.” Let the answer change the framing.

Teach only terms that change a decision or test. Explain each in everyday
words, connect it to the user's example and show what it lets them ask for.
Borrow a useful comparison from another field when it helps, including where
it breaks down. Verify external examples against original sources and link
only what you checked. Omit unsupported claims. Surface a missing constraint
as a question if it would change the outcome. Preserve the user's vocabulary
in the rewrite, with technical terms secondary.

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
