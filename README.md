# issue-kit

Agent workflow skills, proof of work first. Flow:

`/vet` → `/spec` (+ `/prove plan`) → `/adr` if a big call → `/decide` → `/build` (+ `/prove run`) → `/review` → merge.
`/deslop` and `/learn` run periodically.

Per-project facts (issues repo, code repos, board, templates, review comms) live in project profiles,
handled by the `profile` skill. Skill changes come through `/learn` and its admission bar.

## Optional help before /spec

These skills run only when you select or invoke them. Neither starts implementation.

- **Reframe** helps identify which problem you mean and gives
  you words to describe the difference.
- **Sharpen** turns the same request into a
  concrete task with an example, boundaries and a way to verify the result.

In Codex, use `$issue-kit:reframe Stop losing edits` or
`$issue-kit:sharpen Keep edits when switching languages`. In Codex Desktop,
you can also select **Reframe** or **Sharpen** from the `@` menu.
In Claude Code, use `/issue-kit:reframe` or `/issue-kit:sharpen`.

Answer one plain-language question at a time with a letter or your own words.
Say “finish” for the current draft. Confirm the brief and pass it to `/spec`
when ready. Use either command alone or pass the first brief to the second.

Inspired by Cursor pstack’s [reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md)
and [sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md).

## Install

**Claude Code** (plugin; skills are namespaced, e.g. `/issue-kit:vet`):
```
/plugin install issue-kit --marketplace Adam-Evans/issue-kit
```

**Codex** (plugin):
```
codex plugin marketplace add https://github.com/Adam-Evans/issue-kit.git
codex plugin add issue-kit@issue-kit
```

**Gemini / Antigravity, or any agent that reads skill folders** (clone, then link):
```
git clone https://github.com/Adam-Evans/issue-kit ~/.agents/issue-kit
~/.agents/issue-kit/install.sh --target gemini     # ~/.gemini/skills
~/.agents/issue-kit/install.sh --target agents     # ~/.agents/skills (Codex without the plugin)
~/.agents/issue-kit/install.sh --project <repo>    # one project's .agents/skills
```
Links keep a clone's `git pull` live; `--copy` copies instead; `--uninstall` removes only issue-kit's
folders. Pick one route per agent, or each skill loads twice.

Private, per-person files live outside the plugin and are never committed:
- `~/.claude/profiles/<owner-repo>.md`: your project profiles (review whitelist, comms recipe).
- `~/.claude/learning/inbox.md`: lessons waiting for `/learn`.
