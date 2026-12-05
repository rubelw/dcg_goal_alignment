#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"

if git config --get core.hooksPath >/dev/null; then
    echo "Git uses a custom hooks directory. Add bash scripts/check_staged_playbook.sh to your existing pre-commit setup." >&2
    exit 1
fi

hook_file=$(git rev-parse --git-path hooks/pre-commit)
check_script=scripts/check_staged_playbook.sh

if [[ -e "$hook_file" || -L "$hook_file" ]]; then
    if [[ ! -L "$hook_file" && -f "$hook_file" && -x "$hook_file" ]] && cmp -s "$check_script" "$hook_file"; then
        echo "The staged playbook hook is already installed."
        exit 0
    fi
    echo "Kept your existing pre-commit hook. Add bash scripts/check_staged_playbook.sh to it to run the playbook checks." >&2
    exit 1
fi

mkdir -p "$(dirname "$hook_file")"
( set -o noclobber; cat "$check_script" > "$hook_file" )
chmod +x "$hook_file"
echo "Installed the staged playbook pre-commit hook for this checkout."
