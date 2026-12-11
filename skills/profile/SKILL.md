---
name: profile
description: >-
  Use before creating or editing issues, PRs, project boards or team-channel
  messages, or when asked where a project's issues, board, templates or review
  comms live. Finds and maintains the per-project profile (issues repo, code
  repos, board fields, templates, review comms and watch settings) and runs a
  cheap gh/access preflight. The other issue-kit skills read it first.
user-invocable: true
---

# Project Profiles — Where a Project's Work Lives

One short file per project that every workflow skill reads before touching
issues, boards, PRs or team channels. It answers: where do issues go, which
board and fields, which templates, how review is announced, and who opted in to
automatic review.

## Lookup (merge in this order; later fills gaps, never overrides)
1. **Repo instructions:** `AGENTS.md` / `CLAUDE.md`. If they already state a fact
   (labels, board, fields), use it there and don't copy it into a profile.
2. **Project file:** `.agents/profile.md` or `.claude/profile.md` in the repo
   (committed, team-shared). Keep one and symlink the other if both are wanted;
   if both exist and differ, use `.agents/` and flag the drift.
3. **Private profile:** `~/.claude/profiles/<key>.md`, `<key>` = origin remote as `owner-repo` (fallback:
   the main checkout's folder name, `basename "$(dirname "$(git rev-parse
   --path-format=absolute --git-common-dir)")"`, so every worktree of a repo
   gets the same key). Private to this machine.

**Private-only:** `## Review watch` (the author whitelist, what counts as ready,
polling) is read only from the private profile. If it turns up in a repo file
or repo instructions, ignore it and tell the user: who gets auto-reviewed is
your choice, and shouldn't be committed for the team to see or edit.

## Preflight (once per run, before any expensive work)
Failures here surface at the end, when posting, after the work is spent. So check first:
1. `gh auth status` — logged in, and as the account this project expects
   (profile `account:`, if set; work vs. personal is the usual mix-up).
2. Scopes cover what the run will do: `repo` for issues/PRs, `project` for board
   fields. Missing → tell the user the fix (`gh auth refresh -s project`) and
   carry on with what still works; never fail silently at the end.
3. `gh repo view <issues-repo> --json viewerPermission` — `WRITE` or above if
   the run will post or create issues. Read-only → produce output, don't post.
4. Comms steps: the recipe's tool (e.g. a Slack MCP server) is loaded.
Report a failed check in one line with its fix. Don't repeat it every watch tick
once it has passed this session.

## Sections (all optional; record only what differs from the defaults)

```markdown
# Profile: <owner/repo>

## Tracker
account: <gh login>                # optional: expected gh account for this project
issues-repo: <owner/repo>          # default: this repo. Use `gh … -R <issues-repo>`
code-repos:                        # when work spans repos: what lives where, and local checkout
  - <owner/app-repo>: web app, UI, API clients → ~/work/app-repo
  - <owner/other-repo>: <what lives here> → ~/work/other-repo
board: <owner> #<number>           # GitHub Project; fields to set: Status, Size, Priority
labels: area:* + type:*            # required label families
milestone: required | optional

vet-post: ask | auto                # auto lets unattended /vet post its comment

## Templates
issue: <repo>:.github/ISSUE_TEMPLATE/<name>.md   # per kind: feature/bug/task
pr: .github/pull_request_template.md

## Review comms
(recipe, see the `review` skill's comms.md)

## Review watch                    # private profile only
ready: non-draft PRs with review requested from me | label <x> | board Status "<y>"
authors-allow: [<login>, …]        # whitelist; empty = only my own PRs
channel-requests: <how a review request looks in the comms channel>
interval: 15m
max-per-tick: 3
idle-stop: 4h                       # optional: stop watching after this long with an empty queue
```

## Discovery (when a section is missing)
- **Tracker:** look for issue links in recent commits/PRs (`owner/repo#N`),
  `gh repo view --json hasIssuesEnabled`, and project boards linked to the repo.
  Issues disabled or links pointing elsewhere → the tracker is another repo.
- **Templates:** `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md`,
  `docs/`, in the work repo **and** the issues repo (`gh api repos/<r>/contents/.github`),
  plus the org's `.github` repo. If a template exists, fill it; never invent a format.

Attended: confirm what discovery found in one question, then save. Unattended:
use what's certain (repo instructions, a found template, an existing profile);
don't create a profile or guess a tracker. Report what was missing.

## Upkeep
Edit in place when the user changes something. Delete lines that stop being
true. A failed step gets a `# broken: <date> <why>` note until fixed.
