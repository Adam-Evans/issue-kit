# issue-kit

Agent workflow skills, proof of work first. Flow:

`/vet` → `/spec` (+ `/prove plan`) → `/adr` if a big call → `/decide` → `/build` (+ `/prove run`) → `/review` → merge.
`/deslop` and `/learn` run periodically.

Per-project facts (issues repo, code repos, board, templates, review comms) live in project profiles,
handled by the `profile` skill. Skill changes come through `/learn` and its admission bar.

## Install (Claude Code plugin)

```
/plugin install issue-kit --marketplace Adam-Evans/issue-kit
```

Skills are namespaced, e.g. `/issue-kit:vet`. Other agents (Codex, Gemini) can use `skills/` directly:
symlink each folder into that agent's skills directory.

Private, per-person files live outside the plugin and are never committed:
- `~/.claude/profiles/<owner-repo>.md`: your project profiles (review whitelist, comms recipe).
- `~/.claude/learning/inbox.md`: lessons waiting for `/learn`.
