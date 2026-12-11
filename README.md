# issue-kit

Agent workflow skills, proof of work first. Flow:

`/vet` → `/spec` (+ `/prove plan`) → `/adr` if a big call → `/decide` → `/build` (+ `/prove run`) → `/review` → merge.
`/deslop` and `/learn` run periodically.

Per-project facts (issues repo, board, templates, review comms) live in project profiles, not here:
see `~/.claude/skills/shared/PROFILE.md`. Skill changes come through `/learn` and its admission bar.

## Install
Clone into your Claude skills folder (or symlink it there):

```bash
git clone https://github.com/Adam-Evans/issue-kit ~/.claude/skills
```

Private, per-person files live outside the repo and are never committed:
- `~/.claude/profiles/<owner-repo>.md`: your project profiles (review whitelist, comms recipe).
- `~/.claude/learning/inbox.md`: lessons waiting for `/learn`.
