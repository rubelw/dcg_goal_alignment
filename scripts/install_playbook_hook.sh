#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"

if git config --get core.hooksPath >/dev/null; then
    echo "Git uses a custom hooks directory. Add bash scripts/check_staged_playbook.sh to your existing pre-commit setup." >&2
    exit 1
fi

hook_file=$(git rev-parse --git-path hooks/pre-commit)
check_script=scripts/check_staged_playbook.sh

is_legacy_playbook_hook() {
    # Match the original installer output from 2267b91 byte for byte, even in a shallow clone.
    cmp -s "$1" <(cat <<'LEGACY_HOOK'
#!/usr/bin/env bash
set -euo pipefail

staged_dir=$(mktemp -d)
trap 'rm -rf -- "$staged_dir"' EXIT

git checkout-index --all --prefix="$staged_dir/"
cd "$staged_dir"
bash scripts/check_playbook.sh
LEGACY_HOOK
    )
}

if [[ -e "$hook_file" || -L "$hook_file" ]]; then
    if [[ ! -L "$hook_file" && -f "$hook_file" && -x "$hook_file" ]] && cmp -s "$check_script" "$hook_file"; then
        echo "The staged playbook hook is already installed."
        exit 0
    fi
    if [[ ! -L "$hook_file" && -f "$hook_file" && -x "$hook_file" ]] &&
       is_legacy_playbook_hook "$hook_file"; then
        replacement=$(mktemp "${hook_file}.XXXXXX")
        trap 'rm -f -- "$replacement"' EXIT
        cat "$check_script" > "$replacement"
        chmod +x "$replacement"
        mv -f -- "$replacement" "$hook_file"
        echo "Updated the installed playbook hook for this checkout."
        exit 0
    fi
    echo "Kept your existing pre-commit hook. Add bash scripts/check_staged_playbook.sh to it to run the playbook checks." >&2
    exit 1
fi

mkdir -p "$(dirname "$hook_file")"
( set -o noclobber; cat "$check_script" > "$hook_file" )
chmod +x "$hook_file"
echo "Installed the staged playbook pre-commit hook for this checkout."
