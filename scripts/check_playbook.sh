#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
review_dir=$(mktemp -d)
trap 'rm -rf -- "$review_dir"' EXIT

python3 scripts/check_publication_claims.py
python3 scripts/check_dcg_workflows.py
python3 scripts/replay_dcg_workflow_tabletop.py --check
python3 scripts/build_dcg_policy_impacts.py --check
python3 -m unittest discover -s tests -v
python3 scripts/update_follow_up_views.py --check
python3 scripts/build_public_review.py "$review_dir/public"
