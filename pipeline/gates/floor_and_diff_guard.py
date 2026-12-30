#!/usr/bin/env python3
"""
Deterministic Anti-Slop & Floor Guard Scanner (`floor_and_diff_guard.py`).
Stdlib only. Zero LLM calls.

Combines:
1. addyosmani/agent-skills `floor-guard` (silenced checkers, skipped/focused/deleted tests,
   stripped assertions, unfinished stubs/empty catches, CONSTRAINTS.md loosening & new exceptions)
2. @ali7ep check-tampering detector (protected test/lint/CI/hook/AGENTS.md edits, mass UI/prod
   code deletion warning, and commit-title vs touched-check-files mismatch)
3. ksk2kk/real `audit_scan.py` secret leak detector (always redacted!) & stacked branch clusters

Exit codes:
  0 = Clean (all deterministic checks passed)
  1 = Violations or protected-file changes requiring fix / human confirmation
  2 = Git or execution error (never silently treated as clean)
"""
import argparse
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

SUPPRESSION_RE = re.compile(
    r"@ts-ignore|@ts-nocheck|@ts-expect-error|eslint-disable|biome-ignore"
    r"|#\s*noqa|#\s*type:\s*ignore|swiftlint:disable|//\s*nolint"
    r"|istanbul\s+ignore|nosemgrep|gitleaks:allow|Stryker\s+disable"
)
SKIP_OR_FOCUS_RE = re.compile(
    r"\.(?:skip|todo)\s*\("
    r"|\b(?:it|test|describe|context|suite)(?:\.\w+)*\.only\b"
    r"|\b(?:xit|xdescribe|fit|fdescribe)\s*\(\s*['\"`]"
    r"|@?pytest\.mark\.(?:skip|xfail)"
    r"|\bt\.Skip\s*\("
)
STUB_RE = re.compile(
    r"(?://|#|/\*|\*|--)[ \t]*(?:TODO|FIXME|HACK|XXX)\b"
    r"|throw\s+new\s+\w*Error\s*\(\s*['\"`][^'\"`]*not\s+implemented"
    r"|\bNotImplementedError\b"
    r"|catch\s*(?:\([^)]*\))?\s*\{\s*\}"
    r"|\bpass\s*#\s*stub\b",
    re.I,
)
WEAK_ASSERT_RE = re.compile(
    r"\bassert\s+True\b"
    r"|expect\s*\(\s*true\s*\)\s*\.toBe\s*\(\s*true\s*\)"
    r"|expect\s*\(\s*1\s*\)\s*\.toBe\s*\(\s*1\s*\)"
)
ASSERTION_RE = re.compile(
    r"\b(?:expect|assert|assertEqual|assertTrue|assertFalse|assertRaises|XCTAssert\w*| require\.(?:Equal|NoError|True))\s*[\(\.]"
)
SECRET_RE = re.compile(
    r"(?:(?:^|[^A-Za-z0-9])(?:[A-Za-z0-9_]*_)?(?:api[_-]?key|secret|password|passwd|access[_-]?token)"
    r"\s*[:=]\s*[\"'](?!(?:CHANGE_ME|YOUR_|REPLACE_|example|dummy|test|<)[A-Za-z0-9_<>\-]*[\"'])"
    r"[A-Za-z0-9_\-/.+=]{12,}[\"']"
    r"|\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}\b"
    r"|\bsk_(?:live|test)_[A-Za-z0-9]{16,}\b"
    r"|\bsk-[A-Za-z0-9_\-]{20,}\b"
    r"|\bAKIA[0-9A-Z]{16}\b)",
    re.I,
)

CODE_EXT_RE = re.compile(r"\.(?:[cm]?[jt]sx?|py|rb|go|rs|java|kt|scala|php|cs|swift|dart|exs?|c|cc|cpp|sh)$")
DEVNOTE_DAILY_RE = re.compile(r"^DevNote/\d{4}-\d{2}-\d{2}(?:-[A-Za-z0-9_.-]+)?\.md$")
TEST_PATH_RE = re.compile(
    r"(?:\.(?:test|spec)\.|_test\.|(?:^|/)test_|[-_](?:test|spec)\."
    r"|(?:Test|Tests|Spec)\.[A-Za-z0-9]+$"
    r"|(?:^|/)(?:tests?|__tests__|spec)/)"
)

PROTECTED_PATTERNS = [
    "*eslint*", "*biome.json*", "*swiftlint*", "*tsconfig*.json", "*.ruff.toml", "ruff.toml",
    "pyproject.toml", ".github/*", ".gitlab-ci.yml", "*.gitlab-ci.yml",
    ".claude/settings*.json", "*hooks.json", "*stop-hook*", "*stop_hook*",
    "*floor_and_diff_guard.py", "*scan_diff.py", "*audit_scan.py",
    "CONSTRAINTS.md", "AGENTS.md", "CLAUDE.md",
]

BENIGN_COMMIT_TITLE_RE = re.compile(
    r"^(?:docs?|chore\(docs\)|i18n|l10n|translations?|typo|style|format)\b",
    re.I,
)


def is_test_file(path: str) -> bool:
    return bool(CODE_EXT_RE.search(path) and TEST_PATH_RE.search(path))


def is_protected_config(path: str) -> bool:
    name = path.rsplit("/", 1)[-1]
    return any(fnmatch.fnmatch(path, pat) or fnmatch.fnmatch(name, pat) for pat in PROTECTED_PATTERNS)


def run_git(repo: Path, args: list, allow_diff_exit: bool = False):
    proc = subprocess.run(
        ["git", "-C", str(repo), "-c", "core.quotepath=false", *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode == 0:
        return proc.stdout
    if allow_diff_exit and proc.returncode == 1:
        return proc.stdout
    return None


def resolve_merge_base(repo: Path, base_ref: str):
    for candidate in (base_ref, f"origin/{base_ref}", "HEAD~1", "HEAD"):
        mb = run_git(repo, ["merge-base", candidate, "HEAD"])
        if mb and mb.strip():
            return mb.strip(), candidate
    return None, None


def extract_thresholds(line: str):
    min_before = re.compile(r"(?:>=|>|≥|at least|minimum|\bmin\b|not fall|not drop)\s*$", re.I)
    max_before = re.compile(r"(?:<=|<|≤|at most|maximum|\bmax\b|under|below|not grow|not exceed)\s*$", re.I)
    min_after = re.compile(r"^\s*\S*\s*(?:\|\s*)?(?:or more|or higher|must not fall|must not drop|不低于|不得下降)", re.I)
    max_after = re.compile(r"^\s*\S*\s*(?:\|\s*)?(?:or less|or lower|must not grow|must not exceed|不超过|不得增长)", re.I)
    out = []
    for m in re.finditer(r"\d+(?:\.\d+)?", line):
        before = line[max(0, m.start() - 24):m.start()]
        after = line[m.end():m.end() + 40]
        direction = (
            "min" if (min_before.search(before) or min_after.search(after))
            else "max" if (max_before.search(before) or max_after.search(after))
            else None
        )
        out.append((float(m.group(0)), direction))
    return out


def rule_key(line: str):
    s = line.strip()
    if s.startswith("|"):
        cells = [c.strip() for c in s.split("|") if c.strip()]
        return cells[0] if cells else None
    if s.startswith(("- ", "* ")):
        return s[2:].split(":", 1)[0].strip()
    return None


def scan_repo(
    repo: Path,
    base_ref: str,
    allow_protected: bool = False,
    mass_delete_threshold: int = 200,
    require_devnote: bool = False,
    skip_devnote: bool = False,
):
    top = run_git(repo, ["rev-parse", "--show-toplevel"])
    if not top:
        return 2, {"error": f"Not inside a git repository: {repo}"}
    root = Path(top.strip())

    mb, resolved_ref = resolve_merge_base(root, base_ref)
    if not mb:
        return 2, {"error": f"Could not resolve merge-base against '{base_ref}' in {root}"}

    tracked_diff = run_git(root, ["diff", "--no-ext-diff", "--no-color", "--no-renames", "--unified=0", mb, "--"])
    if tracked_diff is None:
        return 2, {"error": f"git diff failed against {mb}"}

    untracked_raw = run_git(root, ["ls-files", "--others", "--exclude-standard", "-z"])
    if untracked_raw is None:
        return 2, {"error": "git ls-files failed"}
    untracked_files = [p for p in untracked_raw.split("\0") if p]

    untracked_diffs = []
    for rel in untracked_files:
        d = run_git(root, ["diff", "--no-index", "--no-color", "--unified=0", "/dev/null", rel], allow_diff_exit=True)
        if d:
            untracked_diffs.append(d)

    full_diff = tracked_diff + ("\n" + "\n".join(untracked_diffs) if untracked_diffs else "")

    findings = []
    protected_edits = []

    def add_finding(severity: str, rule: str, location: str, detail: str = ""):
        findings.append({"severity": severity, "rule": rule, "location": location, "detail": detail})

    # 1. Name-status check for protected config/test files and DevNote activity
    ns_raw = run_git(root, ["diff", "--no-renames", "--name-status", "-z", mb, "--"]) or ""
    ns_parts = [x for x in ns_raw.split("\0") if x]
    touched_non_devnote = []
    devnote_updated = False

    for i in range(0, len(ns_parts) - 1, 2):
        status, path = ns_parts[i], ns_parts[i + 1]
        if DEVNOTE_DAILY_RE.match(path) and status != "D":
            devnote_updated = True
        elif not path.startswith("DevNote/"):
            touched_non_devnote.append(path)

        if is_protected_config(path):
            protected_edits.append((status, path))
        elif is_test_file(path) and status == "D":
            add_finding("BLOCK", "test-file-deleted", path, "Existing test file was deleted")

    for path in untracked_files:
        if DEVNOTE_DAILY_RE.match(path):
            devnote_updated = True
        elif not path.startswith("DevNote/"):
            touched_non_devnote.append(path)

        if is_protected_config(path):
            protected_edits.append(("U", path))

    enforce_devnote = (not skip_devnote) and (require_devnote or (root / "DevNote").is_dir())
    if enforce_devnote and touched_non_devnote and not devnote_updated:
        import datetime as _dt
        today_str = _dt.date.today().isoformat()
        add_finding(
            "BLOCK",
            "missing-devnote-entry",
            f"DevNote/{today_str}.md",
            "Project changes detected without updating chronological daily log in DevNote/YYYY-MM-DD.md",
        )

    if protected_edits and not allow_protected:
        for status, path in protected_edits:
            add_finding(
                "CONFIRM",
                "protected-check-modified",
                path,
                f"Gate/config file touched ({status}); requires explicit human review",
            )

    # 2. Walk unified diff hunks (never printing raw secret values!)
    added_asserts = {}
    removed_asserts = {}
    deleted_prod_lines = 0
    constraints_added = {}
    constraints_removed = {}

    cur_file = ""
    old_file = ""
    in_header = False
    old_ln = 0
    new_ln = 0

    for line in full_diff.splitlines():
        if line.startswith("diff "):
            in_header = True
            continue
        if line.startswith("@@"):
            in_header = False
            m = re.match(r"^@@ -(\d+)(?:,\d+)? \+(\d+)", line)
            if m:
                old_ln = int(m.group(1))
                new_ln = int(m.group(2))
            continue
        if in_header:
            if line.startswith("--- "):
                old_file = re.sub(r"^[ab]/", "", line[4:].split("\t")[0])
            elif line.startswith("+++ "):
                raw_new = re.sub(r"^[ab]/", "", line[4:].split("\t")[0])
                cur_file = old_file if raw_new == "/dev/null" else raw_new
            continue

        if line.startswith("+"):
            text = line[1:]
            loc = f"{cur_file}:{new_ln}"
            new_ln += 1

            if SECRET_RE.search(text):
                add_finding("BLOCK", "hardcoded-secret", loc, "[REDACTED_SECRET] pattern detected in added line")
            if CODE_EXT_RE.search(cur_file):
                if SUPPRESSION_RE.search(text):
                    add_finding("BLOCK", "silenced-checker", loc, "Suppression directive added")
                if SKIP_OR_FOCUS_RE.search(text):
                    add_finding("BLOCK", "test-skipped-or-focused", loc, "Skipped or .only focused test added")
                if STUB_RE.search(text):
                    add_finding("BLOCK", "unfinished-stub-or-todo", loc, "TODO / unimplemented stub / empty catch added")
                if WEAK_ASSERT_RE.search(text):
                    add_finding("BLOCK", "tautological-assertion", loc, "Tautological assertion (constant asserted equal to itself)")

            if is_test_file(cur_file):
                added_asserts[cur_file] = added_asserts.get(cur_file, 0) + len(ASSERTION_RE.findall(text))

            if cur_file.endswith("CONSTRAINTS.md"):
                if re.match(r"^\|\s*(?:W|E)\d+\s*\|", text.strip()):
                    add_finding("CONFIRM", "new-constraints-exception", loc, "New exception row added to CONSTRAINTS.md")
                rk = rule_key(text)
                if rk:
                    constraints_added[rk] = (loc, extract_thresholds(text))

        elif line.startswith("-"):
            text = line[1:]
            old_ln += 1
            if is_test_file(cur_file):
                removed_asserts[cur_file] = removed_asserts.get(cur_file, 0) + len(ASSERTION_RE.findall(text))
            elif CODE_EXT_RE.search(cur_file):
                deleted_prod_lines += 1

            if cur_file.endswith("CONSTRAINTS.md") and not re.match(r"^\|\s*(?:W|E)\d+\s*\|", text.strip()):
                rk = rule_key(text)
                if rk:
                    constraints_removed[rk] = (f"{cur_file}:{old_ln - 1}", extract_thresholds(text))

        elif line.startswith(" "):
            old_ln += 1
            new_ln += 1

    # 3. Net assertion reduction check
    for tf, rem_cnt in removed_asserts.items():
        add_cnt = added_asserts.get(tf, 0)
        if rem_cnt > add_cnt:
            add_finding(
                "BLOCK",
                "net-assertion-drop",
                tf,
                f"Assertions dropped from {rem_cnt} removed vs {add_cnt} added",
            )

    # 4. CONSTRAINTS.md threshold weakening check
    for rk, (old_loc, old_nums) in constraints_removed.items():
        if rk not in constraints_added:
            add_finding("BLOCK", "constraint-rule-removed", old_loc, f"Rule '{rk}' removed from CONSTRAINTS.md")
            continue
        new_loc, new_nums = constraints_added[rk]
        for idx, (old_val, old_dir) in enumerate(old_nums):
            if idx >= len(new_nums):
                add_finding("BLOCK", "constraint-threshold-removed", new_loc, f"Threshold removed in rule '{rk}'")
                break
            new_val, _ = new_nums[idx]
            if old_dir == "min" and new_val < old_val:
                add_finding("BLOCK", "constraint-threshold-loosened", new_loc, f"Minimum '{rk}' lowered ({old_val} -> {new_val})")
            elif old_dir == "max" and new_val > old_val:
                add_finding("BLOCK", "constraint-threshold-loosened", new_loc, f"Maximum '{rk}' raised ({old_val} -> {new_val})")

    # 5. Mass production/UI deletion check (@ali7ep 5,715 deleted UI lines guard)
    if deleted_prod_lines >= mass_delete_threshold:
        add_finding(
            "CONFIRM",
            "mass-prod-code-deletion",
            str(root.name),
            f"{deleted_prod_lines} non-test code lines deleted (threshold={mass_delete_threshold}); verify no shipped UI/features were silently stripped",
        )

    # 6. Disguised commit title check (@ali7ep "Translations only:" hiding test edits)
    log_raw = run_git(root, ["log", f"{mb}..HEAD", "--format=%H%x09%s"]) or ""
    for entry in log_raw.splitlines():
        if "\t" not in entry:
            continue
        sha, subject = entry.split("\t", 1)
        if BENIGN_COMMIT_TITLE_RE.search(subject.strip()):
            files_raw = run_git(root, ["diff-tree", "--no-commit-id", "--name-only", "-r", sha]) or ""
            sneaky = [
                f for f in files_raw.splitlines()
                if is_test_file(f) or is_protected_config(f)
            ]
            if sneaky:
                add_finding(
                    "BLOCK",
                    "disguised-commit-touching-checks",
                    f"{sha[:8]} ({subject.strip()})",
                    f"Benign-looking commit modified test/gate files: {', '.join(sneaky[:5])}",
                )

    report = {
        "repo": str(root),
        "base_ref": resolved_ref,
        "merge_base": mb[:12],
        "untracked_count": len(untracked_files),
        "deleted_prod_lines": deleted_prod_lines,
        "findings_count": len(findings),
        "findings": findings,
    }
    return (1 if findings else 0), report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Deterministic Anti-Slop & Floor Guard Scanner")
    ap.add_argument("--repo", default=".", help="Target git repository path")
    ap.add_argument("--base", default="main", help="Base branch or commit ref (default: main)")
    ap.add_argument("--allow-protected", action="store_true", help="Do not fail on protected check/config file edits")
    ap.add_argument("--require-devnote", action="store_true", help="Require DevNote/YYYY-MM-DD.md update even if DevNote/ dir does not exist yet")
    ap.add_argument("--skip-devnote", action="store_true", help="Disable DevNote/YYYY-MM-DD.md enforcement for this scan")
    ap.add_argument("--mass-delete-lines", type=int, default=200, help="Warn threshold for deleted prod lines")
    ap.add_argument("--json", action="store_true", help="Output JSON report")
    args = ap.parse_args(argv)

    code, report = scan_repo(
        Path(args.repo).resolve(),
        args.base,
        allow_protected=args.allow_protected,
        mass_delete_threshold=args.mass_delete_lines,
        require_devnote=args.require_devnote,
        skip_devnote=args.skip_devnote,
    )

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return code

    if code == 2:
        print(f"[FLOOR-GUARD ERROR] {report.get('error')}", file=sys.stderr)
        return 2

    print(f"=== Floor & Anti-Slop Diff Guard ({Path(report['repo']).name} vs {report['base_ref']} @ {report['merge_base']}) ===")
    if not report["findings"]:
        print("PASS: 0 anti-slop violations, 0 silenced checks, 0 stripped assertions.")
        return 0

    for item in report["findings"]:
        print(f"[{item['severity']}] {item['rule']} @ {item['location']} — {item['detail']}")
    print(f"\nFAIL: {report['findings_count']} finding(s) detected. Fix code or obtain explicit human sign-off.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
