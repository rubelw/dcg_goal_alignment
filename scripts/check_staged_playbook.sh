#!/usr/bin/env bash
set -euo pipefail

git_root=$(git rev-parse --show-toplevel)
cd "$git_root"

staged_dir=$(mktemp -d)
trap 'rm -rf -- "$staged_dir"' EXIT

git_index=$(git rev-parse --path-format=absolute --git-path index)
git checkout-index --all --prefix="$staged_dir/"
# Test repositories must not inherit the worktree index and git directory.
git_local_variables=$(git rev-parse --local-env-vars)
while IFS= read -r variable; do
    unset "$variable"
done <<< "$git_local_variables"

cd "$staged_dir"
GIT_INDEX_FILE="$git_index" python3 scripts/check_dcg_policy_scenarios.py --staged --git-root "$git_root"
GIT_INDEX_FILE="$git_index" python3 scripts/check_dcg_document_suite.py --staged --git-root "$git_root"
bash scripts/check_playbook.sh
