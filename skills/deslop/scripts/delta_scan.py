#!/usr/bin/env python3
"""Delta-scoped, zero-dependency pre-scanner for the `deslop` skill.

Inspects only git changes since `refs/deslop/last` (or --since <ref>) and emits
a compact triage report so an LLM only reads flagged hunks.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

MARKER_REF = "refs/deslop/last"
DEFAULT_FALLBACK_COMMITS = 10

CODE_EXTS = {
    ".cs", ".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs",
    ".go", ".rs", ".java", ".kt", ".cpp", ".cc", ".c", ".h", ".hpp",
    ".rb", ".php", ".swift", ".sh", ".bash", ".zsh", ".lua",
}

DEFAULT_IGNORE_DIRS = {
    "packages", "vendor", "third_party", "thirdparty", "node_modules",
    "dist", "build", "library", "temp", "obj", "bin", "generated",
    "__pycache__", ".venv", "venv", "target", "pods", ".next", ".nuxt",
    "coverage", "bower_components",
}

DEFAULT_IGNORE_SUFFIXES = (
    ".g.cs", ".g.ts", ".g.dart", ".designer.cs", ".pb.go", ".pb.cs",
    ".min.js", ".min.css", ".d.ts",
)

COMMENT_LINE_RE = re.compile(r"^\s*(//|#(?!\!)|/\*|\*|<!--|--\s)")
BANNER_COMMENT_RE = re.compile(r"^\s*(//|#|/\*|--)\s*[-=*#~]{4,}")
NARRATING_COMMENT_RE = re.compile(
    r"^\s*(//|#)\s*(set|get|update|handle|check|return|initialize|init|create|"
    r"define|loop|iterate|add|remove|call|log|print|ensure|make sure|helper|"
    r"step\s+\d+|import|export)\b",
    re.IGNORECASE,
)
LEFTOVER_RE = re.compile(
    r"\b(TODO|FIXME|HACK|XXX|console\.log|Debug\.Log|debugger\b|pdb\.set_trace)\b"
)
IDENT_RE = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]*\b")
NUM_RE = re.compile(r"\b\d+(?:\.\d+)?\b")
STR_RE = re.compile(r'(["\'])(?:\\.|(?!\1).)*\1')


def run_git(args: list[str], check: bool = True) -> str:
    res = subprocess.run(
        ["git", *args],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if check and res.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {res.stderr.strip()}")
    return res.stdout


def resolve_base(since: str | None) -> tuple[str, str]:
    if since:
        sha = run_git(["rev-parse", "--verify", since]).strip()
        return sha, since

    res = subprocess.run(
        ["git", "rev-parse", "--verify", MARKER_REF],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if res.returncode == 0:
        return res.stdout.strip(), MARKER_REF

    commits = run_git(["rev-list", f"-n{DEFAULT_FALLBACK_COMMITS + 1}", "HEAD"]).splitlines()
    if not commits:
        raise RuntimeError("No commits in repository.")
    base = commits[-1]
    return base, f"fallback (no {MARKER_REF}; last {len(commits) - 1} commits)"


def parse_added_lines(diff_text: str) -> dict[str, list[tuple[int, str]]]:
    added: dict[str, list[tuple[int, str]]] = defaultdict(list)
    current_file: str | None = None
    line_no = 0
    for raw in diff_text.splitlines():
        if raw.startswith("+++ b/"):
            current_file = raw[6:].removesuffix("\t")
            continue
        if raw.startswith("@@ "):
            m = re.search(r"\+(\d+)", raw)
            if m:
                line_no = int(m.group(1))
            continue
        if current_file is None:
            continue
        if raw.startswith("+") and not raw.startswith("+++"):
            added[current_file].append((line_no, raw[1:]))
            line_no += 1
        elif not raw.startswith("-"):
            line_no += 1
    return added


def normalize_line(line: str) -> str:
    s = line.strip()
    if not s or COMMENT_LINE_RE.match(s):
        return ""
    s = STR_RE.sub("STR", s)
    s = NUM_RE.sub("NUM", s)
    s = IDENT_RE.sub("ID", s)
    s = re.sub(r"\s+", " ", s)
    return s


def find_duplicate_blocks(
    files: list[str], repo_root: Path, window: int = 5, *, uncapped: bool = False
) -> list[dict]:
    shingles: dict[str, list[tuple[str, int, str]]] = defaultdict(list)
    for rel in files:
        if Path(rel).suffix.lower() not in CODE_EXTS:
            continue
        full = repo_root / rel
        if not full.is_file():
            continue
        if full.stat().st_size > 512_000:
            print(f"Skipping duplicate scan for large file: {rel}", file=sys.stderr)
            continue
        try:
            lines = full.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue
        norm_entries: list[tuple[int, str, str]] = []
        for idx, line in enumerate(lines, 1):
            n = normalize_line(line)
            if n and len(n) >= 12:
                norm_entries.append((idx, n, line.strip()))
        for i in range(0, len(norm_entries) - window + 1):
            chunk = norm_entries[i : i + window]
            joined = "\n".join(c[1] for c in chunk)
            if len(set(c[1] for c in chunk)) < 3:
                continue
            h = hashlib.sha1(joined.encode("utf-8")).hexdigest()[:12]
            shingles[h].append((rel, chunk[0][0], chunk[0][2][:80]))

    dups = []
    seen_locs: set[tuple[str, int]] = set()
    for h, occs in shingles.items():
        if len(occs) < 2:
            continue
        # Deduplicate overlapping windows by keeping distinct file/start regions
        filtered = []
        for rel, ln, preview in occs:
            if any(rel == r and abs(ln - l) < window for r, l in seen_locs):
                continue
            filtered.append({"file": rel, "line": ln, "preview": preview})
            seen_locs.add((rel, ln))
        if len(filtered) >= 2:
            dups.append({"fingerprint": h, "occurrences": filtered if uncapped else filtered[:6]})
    return dups if uncapped else dups[:15]


def has_generated_header(path: Path) -> bool:
    if not path.is_file():
        return False
    with path.open("rb") as source:
        first = source.readline(1024).removeprefix(b"\xef\xbb\xbf").strip()
    return bool(re.fullmatch(rb"(?://|#) (?:Code generated .*DO NOT EDIT\.?|<auto-generated\s*/?>)", first))


def is_default_ignored(rel: str) -> bool:
    p = Path(rel)
    if any(part.lower() in DEFAULT_IGNORE_DIRS for part in p.parts[:-1]):
        return True
    lower = p.name.lower()
    return any(lower.endswith(suf) for suf in DEFAULT_IGNORE_SUFFIXES)


def scan(since: str | None, json_out: bool, include_vendor: bool = False, uncapped: bool = False) -> int:
    repo_root = Path(run_git(["rev-parse", "--show-toplevel"]).strip())
    head_sha = run_git(["rev-parse", "--short", "HEAD"]).strip()
    base_sha, base_label = resolve_base(since)
    base_short = run_git(["rev-parse", "--short", base_sha]).strip()

    commit_count = int(run_git(["rev-list", "--count", f"{base_sha}..HEAD"]).strip())
    # Diff the working tree against the base so staged and unstaged edits agree.
    tracked = run_git(["diff", "--name-only", "-z", "--diff-filter=AMR", base_sha, "--"])
    others = run_git(["ls-files", "--others", "--exclude-standard", "--full-name", "-z", ":/"])
    untracked = set(others.split("\0")) - {""}
    all_files = (set(tracked.split("\0")) - {""}) | untracked
    raw_code_files = [f for f in all_files if Path(f).suffix.lower() in CODE_EXTS]
    code_files = []
    for rel in sorted(raw_code_files):
        full = repo_root / rel
        if full.is_symlink() or (not include_vendor and is_default_ignored(rel)):
            continue
        if rel in untracked and (not full.is_file() or full.stat().st_size > 512_000):
            print(f"Skipping large or non-regular file: {rel}", file=sys.stderr)
            continue
        if not include_vendor and has_generated_header(full):
            continue
        code_files.append(rel)
    skipped_ignored = len(raw_code_files) - len(code_files)

    added_by_file = parse_added_lines(run_git(["diff", "-U0", base_sha, "--"]))
    comment_flags = []
    leftover_flags = []
    size_flags = []

    for rel in code_files:
        full = repo_root / rel
        if rel in untracked:
            added_lines = list(enumerate(full.read_text(errors="replace").splitlines(), 1))
        else:
            added_lines = added_by_file.get(rel, [])
        non_empty = [(ln, txt) for ln, txt in added_lines if txt.strip()]
        if non_empty:
            comments = [(ln, txt) for ln, txt in non_empty if COMMENT_LINE_RE.match(txt)]
            narrating = [
                {"line": ln, "text": txt.strip()[:90]}
                for ln, txt in comments
                if NARRATING_COMMENT_RE.match(txt) or BANNER_COMMENT_RE.match(txt)
            ]
            ratio = len(comments) / len(non_empty)
            if (len(non_empty) >= 12 and ratio >= 0.25) or len(narrating) >= 2:
                comment_flags.append({
                    "file": rel,
                    "added_lines": len(non_empty),
                    "comment_lines": len(comments),
                    "ratio": round(ratio, 2),
                    "narrating_samples": narrating if uncapped else narrating[:5],
                })

            for ln, txt in non_empty:
                m = LEFTOVER_RE.search(txt)
                if m:
                    leftover_flags.append({
                        "file": rel,
                        "line": ln,
                        "match": m.group(0),
                        "text": txt.strip()[:90],
                    })

        if full.is_file():
            try:
                line_count = sum(1 for _ in full.open("r", encoding="utf-8", errors="ignore"))
            except OSError:
                line_count = 0
            if line_count >= 500:
                size_flags.append({"file": rel, "lines": line_count})

    duplicate_flags = find_duplicate_blocks(code_files, repo_root, uncapped=uncapped)

    report = {
        "range": f"{base_short}..{head_sha}",
        "base_source": base_label,
        "commits": commit_count,
        "changed_files": len(all_files),
        "code_files_scanned": len(code_files),
        "skipped_ignored": skipped_ignored,
        "comment_suspects": comment_flags,
        "duplicate_blocks": duplicate_flags,
        "leftovers": leftover_flags if uncapped else leftover_flags[:25],
        "large_files": size_flags,
    }

    if json_out:
        print(json.dumps(report, indent=2))
        return 0

    skipped_note = f" ({skipped_ignored} source files skipped)" if skipped_ignored else ""
    print(f"Deslop delta: {report['range']} ({base_label}) | {commit_count} commits | {len(code_files)} code files{skipped_note}")
    if not any([comment_flags, duplicate_flags, leftover_flags, size_flags]):
        print("Clean: no deterministic slop signals in delta.")
        return 0

    if comment_flags:
        print(f"\n[Comments] {len(comment_flags)} file(s) flagged:")
        for c in comment_flags:
            print(f"  - {c['file']}: {c['comment_lines']}/{c['added_lines']} added lines are comments ({int(c['ratio']*100)}%)")
            for s in c["narrating_samples"]:
                print(f"      L{s['line']}: {s['text']}")

    if duplicate_flags:
        print(f"\n[Duplicates] {len(duplicate_flags)} near-identical block(s):")
        for d in duplicate_flags:
            locs = ", ".join(f"{o['file']}:L{o['line']}" for o in d["occurrences"])
            print(f"  - {locs}  ({d['occurrences'][0]['preview']})")

    if leftover_flags:
        print(f"\n[Leftovers] {len(leftover_flags)} hit(s):")
        for l in leftover_flags if uncapped else leftover_flags[:25]:
            print(f"  - {l['file']}:L{l['line']} [{l['match']}] {l['text']}")

    if size_flags:
        print(f"\n[Large files] {len(size_flags)} touched file(s) >= 500 lines:")
        for s in size_flags:
            print(f"  - {s['file']}: {s['lines']} lines")

    return 0


def mark_head() -> int:
    sha = run_git(["rev-parse", "HEAD"]).strip()
    short = run_git(["rev-parse", "--short", "HEAD"]).strip()
    run_git(["update-ref", MARKER_REF, sha])
    print(f"Updated {MARKER_REF} -> {short}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Delta-scoped pre-scanner for deslop.")
    parser.add_argument("--since", help="Override base commit/ref instead of refs/deslop/last")
    parser.add_argument("--mark", action="store_true", help="Advance refs/deslop/last to HEAD")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    parser.add_argument("--uncapped", action="store_true", help="Show all findings and locations within file size limits")
    parser.add_argument("--include-vendor", action="store_true", help="Include default-ignored vendor/package/generated paths")
    args = parser.parse_args()

    try:
        if args.mark:
            return mark_head()
        return scan(args.since, args.json, args.include_vendor, args.uncapped)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
