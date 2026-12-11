#!/usr/bin/env bash
# Installs issue-kit's skills for agents that read plain skill folders (Codex, Gemini/Antigravity,
# any .agents-aware tool). Claude Code and Codex can also install it as a plugin; see README.
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: install.sh [--target agents|codex|gemini|all] [--dest <dir>] [--project <repo>] [--copy] [--uninstall]

  --target agents   ~/.agents/skills (default; Codex and other .agents tools read it)
  --target codex    ~/.codex/skills
  --target gemini   ~/.gemini/skills (Gemini CLI, Antigravity)
  --target all      agents + gemini (codex reads ~/.agents/skills, so it is not repeated)
  --dest <dir>      any other skills folder
  --project <repo>  <repo>/.agents/skills, for one project only
  --copy            copy instead of symlink (symlinks keep a clone's updates live)
  --uninstall       remove only what this kit installed there

Never overwrites a skill folder it didn't install; those are reported and skipped.
EOF
}

kit="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
marker=".issue-kit"
targets=() mode=link action=install

while (( $# )); do
  case "$1" in
    --target) shift
      case "${1:-}" in
        agents) targets+=("$HOME/.agents/skills") ;;
        codex)  targets+=("$HOME/.codex/skills") ;;
        gemini) targets+=("$HOME/.gemini/skills") ;;
        all)    targets+=("$HOME/.agents/skills" "$HOME/.gemini/skills") ;;
        *) echo "unknown target: ${1:-}" >&2; usage >&2; exit 2 ;;
      esac ;;
    --dest) shift; targets+=("${1:?--dest needs a folder}") ;;
    --project) shift; targets+=("${1:?--project needs a repo}/.agents/skills") ;;
    --copy) mode=copy ;;
    --uninstall) action=uninstall ;;
    -h|--help) usage; exit 0 ;;
    *) echo "unknown option: $1" >&2; usage >&2; exit 2 ;;
  esac
  shift
done
(( ${#targets[@]} )) || targets=("$HOME/.agents/skills")

ours() {
  local path="$1" name="$2"
  if [[ -L "$path" ]]; then
    [[ "$(readlink -f "$path")" == "$kit/skills/$name" ]]
  else
    [[ -f "$path/$marker" ]]
  fi
}

for dir in "${targets[@]}"; do
  echo "$dir"
  [[ "$action" == install ]] && mkdir -p "$dir"
  for src in "$kit"/skills/*/; do
    name="$(basename "$src")"
    dest="$dir/$name"
    if [[ "$action" == uninstall ]]; then
      if [[ -e "$dest" || -L "$dest" ]] && ours "$dest" "$name"; then
        rm -rf "$dest"; echo "  removed  $name"
      fi
      continue
    fi
    if [[ -e "$dest" || -L "$dest" ]]; then
      if ! ours "$dest" "$name"; then echo "  skipped  $name (exists, not issue-kit's)"; continue; fi
      rm -rf "$dest"
    fi
    if [[ "$mode" == link ]]; then
      ln -s "$kit/skills/$name" "$dest"
    else
      cp -R "$kit/skills/$name" "$dest" && touch "$dest/$marker"
    fi
    echo "  $mode     $name"
  done
done
