# Help improve the school goal guide

This independent community project uses Dallas Center–Grimes Community School District as a practice example. It has no affiliation with the district. GitHub Issues and pull requests here are for feedback on this guide, its examples, and its draft proposals.

## Report a problem

Open a [GitHub Issue](https://github.com/rubelw/dcg_goal_alignment/issues/new). Link to the page or step, say what you expected, and explain what was confusing, wrong, or missing. For example, “Step 7 could say who sets the next check date when a goal falls behind.”

Issues, pull requests, and commits are public. Use public sources and group results. Keep private student, family, and personnel details out of the repository and its public conversations.

## Propose an edit

1. **Fork** the repository to make a copy under your GitHub account.
2. Create a **branch** in your fork and edit the Markdown. For a small edit, you can use GitHub’s web editor.
3. **Commit** the edit with a short note about what changed.
4. Open a **pull request** from your branch to this repo’s `main`. Say what changed and why. Link any related issue and cite the source for changes to facts, figures, or policies.
5. A maintainer reviews the edit. They may ask questions or request changes before merging it.

[GitHub guide to pull requests from forks](https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request-from-a-fork)

## What a merge means

A merge publishes a change to this guide. For a change to official district policy or procedure, link the proposal to the district’s process and cite the official decision if one is made. Board deliberation and official votes follow the applicable meeting process. [Iowa Code Chapter 21](sources/iowa-law/21.pdf).

For a policy idea, use the [DCG policy workspace](policies/README.md) to find the source and draft wording. Cite a published district decision if one becomes available.

If you are setting up a district-owned repository, see [Use GitHub to publish Board work](analysis/guides/board-github-publishing.md). This project’s public Issues are for playbook feedback and examples. Districts designate their own records custodian and publish their own channels for formal Board business.

## Share the guide with educators

Use the [public playbook](https://rubelw.github.io/dcg_goal_alignment/) as the link when sharing the guide. Here is a short note you can adapt for an education group or resource list.

> I’m sharing an independent K–12 school board goal-setting playbook. It has blank forms, copyable AI prompts, and a fictional example that follows a goal from the Board to the classroom and back. If you try it, I’d like to know which step was easy to follow and where you got stuck. https://rubelw.github.io/dcg_goal_alignment/

## Check changes before committing

GitHub Pages serves the files in `docs/`. On those pages, use a GitHub file link for a guide outside `docs/`. Use a Pages link for a page or download in `docs/`. The playbook checks cover these link destinations.

If you edit the [starter kit](examples/new-district-starter/README.md), run `python3 scripts/build_starter_zip.py` and include the refreshed ZIP in the same change. The playbook checks compare the download with the editable files.

The [DCG case map](https://rubelw.github.io/dcg_goal_alignment/dcg-map/) reads the goal records, tracker, and fictional case packets. Edit the source records first. To preview changes, install Graphviz, run `python3 scripts/build_dcg_map.py`, then run `python3 -m http.server 8000 --directory docs` and open `http://localhost:8000/dcg-map/`. Commit the regenerated files in `docs/dcg-map/` when you need to update the saved repository copy.

To publish the live map on each merge, set **Settings → Pages → Source** to **GitHub Actions**. The Pages workflow rebuilds the graph from the merged records. It publishes the site from `docs/`. [GitHub Pages publishing setup](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

From the repository root, run `bash scripts/check_playbook.sh` before committing. It runs the tests, checks the generated owner view, and builds a temporary public copy to check links. Run it from the same clean branch you plan to submit so unrelated local edits cannot hide missing files.

To run the checks automatically before each local commit, install the hook once per checkout:

```bash
bash scripts/install_playbook_hook.sh
```

The hook runs the same command as GitHub against a temporary copy of the staged files. Stage a fix before retrying a blocked commit. Your working files stay in place.

If you already have a pre-commit hook or use a custom hooks directory, the installer leaves that setup in place. Add `bash scripts/check_staged_playbook.sh` to the existing pre-commit flow from the repository root and make sure it stops the commit if the command fails.

GitHub runs the same command on every pull request. Workflow tests cover the December evidence handoff, the Board-to-classroom reading example, and the November 2036 closeout. Add a focused check when a new workflow introduces a handoff or decision that existing tests do not cover.
