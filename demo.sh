#!/usr/bin/env bash
# The demo, in one take: ask across papers with --show, a question the library cannot answer,
# ask --save followed by okf-validate and okf-ground on the saved row, and history.
# Each command is printed before it runs. A question can take a minute or two: let it run.
cd "$(dirname "$0")"
: "${OPENROUTER_API_KEY:?set OPENROUTER_API_KEY before recording}"
export PYDANTIC_AI_NO_BANNER=1
run() { printf '\n\033[1m$ %s\033[0m\n' "$*"; "$@"; sleep 3; }

run uv run kdb ask "Which papers in the library report a LIBERO-Long success rate for OpenVLA-OFT, and what are the numbers?" --show
run uv run kdb ask "What GPU did the CALVIN authors use for training?"

printf '\n\033[1m$ uv run kdb ask "Which datasets was Octo trained on?" --save\033[0m\n'
uv run kdb ask "Which datasets was Octo trained on?" --save | tee /tmp/kdb-saved.txt
saved=$(grep -o 'saved as https://[^ ]*' /tmp/kdb-saved.txt | cut -d' ' -f3)
sleep 3
if [ -n "$saved" ]; then
  printf '\n\033[1mboth tools on the saved row:\033[0m\n'
  run uv run okf-validate kdb --pages "analyses/$saved"
  run uv run okf-ground kdb --pages "analyses/$saved"
fi
run uv run kdb history
printf '\n\033[1mdemo finished\033[0m\n'
