#!/usr/bin/env bash
# Regenerate feed.json and push to GitHub (Pages serves public/ via the workflow).
# Needs GITHUB_BOTMAP_TOKEN in the env (fine-grained PAT on r7cardo26/bot-map).
# Never prints, logs, or stores the token; never writes it into git config or the remote URL.
set -euo pipefail
cd "$(dirname "$0")"
python3 generate_feed.py
git add -A
if git diff --cached --quiet; then
  echo "nothing to commit"
else
  git commit -qm "feed $(date -Iseconds)"
fi
: "${GITHUB_BOTMAP_TOKEN:?missing GITHUB_BOTMAP_TOKEN}"
GIT_TERMINAL_PROMPT=0 \
git -c credential.helper= \
    -c credential.helper='!f() { echo "username=x-access-token"; echo "password=${GITHUB_BOTMAP_TOKEN}"; }; f' \
    push origin main
