#!/usr/bin/env bash
# The demo, in one take: ask (several papers, with --show), a question the library cannot answer,
# ask --save, and history. Each command is printed before it runs.
cd "$(dirname "$0")"
: "${OPENROUTER_API_KEY:?set OPENROUTER_API_KEY before recording}"
export PYDANTIC_AI_NO_BANNER=1
run() { printf '\n\033[1m$ %s\033[0m\n' "$*"; "$@"; sleep 3; }

run uv run kdb ask "What success rate does OpenVLA-OFT reach on LIBERO-Long, and how does it hold up under perturbations?" --show
run uv run kdb ask "What GPU did the CALVIN authors use for training?"
run uv run kdb ask "What was OpenVLA trained on?" --save
run uv run kdb history
printf '\n\033[1mdemo finished\033[0m\n'
