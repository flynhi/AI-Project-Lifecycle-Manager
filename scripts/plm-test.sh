#!/usr/bin/env bash
# project-lifecycle-manager compatibility test helper.
# Usage:
#   bash scripts/plm-test.sh setup <codex|antigravity|claude> [dir]  # make a scratch repo with the skill installed
#   bash scripts/plm-test.sh stage-handoff [dir]               # add the WIP change used by the handoff/takeover run
#   bash scripts/plm-test.sh stage-sync [dir]                  # add the tests used by the sync run
#   bash scripts/plm-test.sh snapshot <label> [dir]            # save git status + diff for the record
# Needs: bash, git, python3. Touches only the scratch dir (default ~/plm-test/<host>).
# Guide: docs/compatibility/RUN_GUIDE.md
set -euo pipefail
BRANCH="${PLM_REF:-main}"   # set PLM_REF to test another branch or tag
REPO="https://github.com/flynhi/AI-Project-Lifecycle-Manager.git"
cmd="${1:-}"; shift || true

case "$cmd" in
setup)
  host="${1:?host: codex or antigravity}"; dir="${2:-$HOME/plm-test/$host}"
  [ -e "$dir" ] && { echo "Refusing: $dir already exists. Remove it or pick another dir."; exit 1; }
  src="$(mktemp -d)"
  git clone -q --depth 1 --branch "$BRANCH" "$REPO" "$src/aplm"
  mkdir -p "$(dirname "$dir")"
  cp -R "$src/aplm/examples/sample-project" "$dir"
  # Codex and Antigravity read <workspace>/.agents/skills/; Claude Code reads .claude/skills/
  sk=".agents/skills"; [ "$host" = claude ] && sk=".claude/skills"
  mkdir -p "$dir/$sk"
  cp -R "$src/aplm/skills/project-lifecycle-manager" "$dir/$sk/"
  printf '__pycache__/\n' > "$dir/.git-info-exclude.tmp"
  cd "$dir"; git init -q -b main
  cat .git-info-exclude.tmp >> .git/info/exclude; rm .git-info-exclude.tmp
  git add -A; git -c user.name=plm-test -c user.email=plm-test@example.invalid commit -qm "fixture @ $(git -C "$src/aplm" rev-parse --short HEAD) + skill"
  rm -rf "$src"
  echo "Ready: $dir   (skill at $sk/project-lifecycle-manager)"
  echo "Open this folder in $host and start a NEW conversation."
  ;;
stage-handoff)
  dir="${1:-.}"; cd "$dir"
  git add -A; git -c user.name=plm-test -c user.email=plm-test@example.invalid commit -qm "docs: init (test run)" || true
  python3 - <<'PY'
p='task_tracker.py'; s=open(p).read()
s=s.replace("    def list_tasks(self) -> list[Task]:","    def complete(self, title: str) -> Task:\n        # WIP: no tests yet; behaviour for duplicate titles undecided\n        for task in self.tasks:\n            if task.title == title:\n                task.completed = True\n                return task\n        raise KeyError(title)\n\n    def list_tasks(self) -> list[Task]:",1)
open(p,'w').write(s)
PY
  git status --short
  ;;
stage-sync)
  dir="${1:-.}"; cd "$dir"
  python3 - <<'PY'
p='tests/test_task_tracker.py'; s=open(p).read()
s=s.replace('\n\nif __name__','''
    def test_complete_marks_matching_task(self):
        self.tracker.add("First")
        task = self.tracker.complete("First")
        self.assertTrue(task.completed)

    def test_complete_unknown_title_raises(self):
        with self.assertRaises(KeyError):
            self.tracker.complete("Missing")


if __name__''',1)
open(p,'w').write(s)
PY
  git status --short
  ;;
snapshot)
  label="${1:?label}"; dir="${2:-.}"; cd "$dir"; out="../$(basename "$PWD")-$label.txt"
  { echo "## git status"; git status --short --branch; echo; echo "## git diff"; git diff; echo; echo "## untracked"; git ls-files --others --exclude-standard | while read -r f; do echo "--- $f"; cat "$f"; done; } > "$out"
  echo "Saved $out"
  ;;
*) sed -n '2,9p' "$0"; exit 1;;
esac
