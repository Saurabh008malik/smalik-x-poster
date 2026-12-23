#!/usr/bin/env bash
# Safe "pull before push" for all the bots (23 Dec 2026).
# Before: when two runs touched the same file, the rebase stopped half-way, every retry failed, and the record of a
# post that HAD gone out was lost - so the next run could post it again. Now a clash is settled automatically:
# this run's own version of the file wins, everything else from the other run is kept.
set -u
export GIT_EDITOR=true
BRANCH="${1:-main}"
[ -d .git/rebase-merge ] || [ -d .git/rebase-apply ] && git rebase --abort 2>/dev/null
git fetch -q origin "$BRANCH" || exit 1
git rebase -q --autostash -X theirs FETCH_HEAD && exit 0
for _ in 1 2 3 4 5; do
  # what is left are add/delete clashes: keep this run's file, or its deletion
  git diff --name-only --diff-filter=U -z | while IFS= read -r -d '' f; do
    if git cat-file -e "REBASE_HEAD:$f" 2>/dev/null; then git checkout -q REBASE_HEAD -- "$f"; else git rm -q -f --ignore-unmatch -- "$f"; fi
  done
  git rebase --continue >/dev/null 2>&1 && exit 0
  { [ -d .git/rebase-merge ] || [ -d .git/rebase-apply ]; } || exit 0
  [ -z "$(git diff --cached --name-only)" ] && git rebase --skip >/dev/null 2>&1 && exit 0
done
git rebase --abort 2>/dev/null
exit 1
