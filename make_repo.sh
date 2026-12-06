#!/usr/bin/env bash
# Make this project folder the one repository the course asks for: the code at the top and the kDB
# in kdb/, keeping every per-paper commit of kdb/. Run once, after ingest_all.sh has finished.
set -euo pipefail
cd "$(dirname "$0")"
[ -d kdb/.git ] || { echo "kdb/ has no history of its own: nothing to merge"; exit 1; }
[ -d .git ] && { echo "this folder is already a repository"; exit 1; }

hist="$(cd .. && pwd)/kdb-history-$$"
mv kdb "$hist"                                   # the kDB repository, with its history
grep -vx 'kdb/' .gitignore > .gitignore.new && mv .gitignore.new .gitignore
# from now on kdb/ is part of this repository: the scripts must not make it a repository again
sed -i '' 's|^if \[ ! -d kdb/.git \]; then|if false; then|' ingest_all.sh

git init -q -b main
git add -A
git commit -qm "kdb agent: ingest and ask, scripts, tests"

# a subtree merge: kdb/'s commits become part of this history, its files land under kdb/
git remote add kdbhist "$hist"
git fetch -q --no-tags kdbhist
git merge -q -s ours --no-commit --allow-unrelated-histories kdbhist/main
git read-tree --prefix=kdb/ -u kdbhist/main
git commit -qm "kdb: the kDB, with its history of one commit per ingested paper"
git remote remove kdbhist

echo "one repository now: $(git rev-list --count HEAD) commits"
ls kdb | head
echo "the old kdb history is kept at $hist (delete it once you have pushed)"
