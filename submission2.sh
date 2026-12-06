#!/usr/bin/env bash
# Submission 2: ingest the "ingest last" paper (LIBERO-Plus, 2510.13626) as ONE incremental update,
# then everything the report needs: the checks, okf-diff on the lake and on the pages, the facts
# for the findings report, and a new export. Run once, after Submission 1 is exported.
set -uo pipefail
cd "$(dirname "$0")"
: "${OPENROUTER_API_KEY:?run: export OPENROUTER_API_KEY=... first}"
export PYDANTIC_AI_NO_BANNER=1
mkdir -p ingest-logs
snap() { uv run python -c "from pathlib import Path; from kdbagent import lake as KL; c=KL.open_context(Path('kdb.toml'), Path('kdb')); print(c.lake.snapshot()); c.lake.close()"; }

git -C kdb add -A; git -C kdb commit -qm "kdb: before the ingest-last paper" || true
git -C kdb tag -f before-libero-plus
BEFORE=$(snap)
echo "lake snapshot before: $BEFORE" | tee ingest-logs/submission2.txt

uv run kdb ingest kdb/papers/2510.13626.pdf 2>&1 | tee -a ingest-logs/submission2.txt

AFTER=$(snap)
echo "lake snapshot after: $AFTER" | tee -a ingest-logs/submission2.txt
git -C kdb add -A; git -C kdb commit -qm "kdb: ingest 2510.13626 (LIBERO-Plus, the ingest-last paper)" || true
git -C kdb tag -f submission-2

uv run okf-validate kdb | tail -3 | tee -a ingest-logs/submission2.txt
uv run okf-ground kdb | tail -3 | tee -a ingest-logs/submission2.txt
uv run okf-diff kdb --lake-config kdb.toml --snapshots "$BEFORE" "$AFTER" --json > ingest-logs/diff-lake.json
uv run okf-diff kdb --git before-libero-plus submission-2 > ingest-logs/diff-pages.txt
uv run python findings_data.py "$BEFORE" "$AFTER" > findings-data.md
uv run kdb export ~/Desktop/kdb-export-submission-2

echo
echo "done: findings-data.md has what the report needs; the export is in ~/Desktop/kdb-export-submission-2"
