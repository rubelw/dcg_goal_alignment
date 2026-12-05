#!/usr/bin/env bash
set -euo pipefail

staged_dir=$(mktemp -d)
trap 'rm -rf -- "$staged_dir"' EXIT

git checkout-index --all --prefix="$staged_dir/"
cd "$staged_dir"
bash scripts/check_playbook.sh
