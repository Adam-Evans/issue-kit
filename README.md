# issue-kit

Agent workflow skills, proof of work first. Flow:

`/vet` → `/spec` (+ `/prove plan`) → `/adr` if a big call → `/decide` → `/build` (+ `/prove run`) → `/review` → merge.
`/deslop` and `/learn` run periodically.

Per-project facts (issues repo, code repos, board, templates, review comms) live in project profiles,
handled by the `profile` skill. Skill changes come through `/learn` and its admission bar.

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
