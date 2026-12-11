# Comms Recipes — How Each Project Announces Review Work

A recipe is a short per-project list of steps: where review work is announced,
how to find the right thread, what to react and say on pickup and on each
verdict. Once the user confirms a recipe, it counts as standing approval for
exactly those steps in that project. Anything outside it still needs asking.

## Lookup
The recipe is the `## Review comms` section of the project profile. Find it with
the lookup in `~/.claude/skills/shared/PROFILE.md`. No section → First Run below.

## First Run
**Attended (a user is answering):** one short guided round, using
AskUserQuestion with a `(Recommended)` option:
1. Channel: PR comment only *(Recommended: no setup)* / Slack / Teams / email / other.
2. If a chat channel: which one; how to find the thread (search for the PR link,
   issue key or branch; or post a new top-level message); who to tag.
3. Pickup signal (e.g. react 👀, reply "Picked up") and verdict signals
   (e.g. ✅ → react ✅ + reply with the verdict summary; 🔴 → reply with the must-fix list, tag the author).
4. Where to save: private profile *(Recommended)* or the repo's `.agents/profile.md` / `.claude/profile.md` (team-shared).

Check the needed tool exists (e.g. a Slack MCP server) before saving. If it
doesn't, save the recipe anyway, mark the steps `needs: <tool>`, and tell the user.

**Unattended (agentic run, nobody to ask):** use a recipe if one exists. If not,
use a user/project memory only when it names the channel and steps without
ambiguity, and say that's where it came from. Otherwise don't guess: post the PR
trail only and report "comms not set up for this project".

## Recipe Format

```markdown
# Review comms: <owner/repo>
channel: slack #<channel>            # or: pr-comment, teams <channel>, email <list>
find-thread: search "<PR url>" in channel; none → new top-level message
tag: @<author or reviewer group>

## on pickup
- react 👀 on the thread root
- reply: "Picked up review of <PR title> (<short SHA>)."

## on verdict
- ✅: react ✅; reply with the review block's headline + receipt link
- 🟡: react 🟡; reply with accepted risks
- 🔴: react 🔴; reply with the must-fix list; tag the author
```

## Upkeep
- Change a step only when the user says so; edit the recipe in place.
- A step that fails (channel gone, thread not found) is reported, and the
  recipe gets a one-line `# broken: <date> <why>` note until the user fixes it.
