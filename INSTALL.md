# Install the profile kit

Your profile repository already exists: https://github.com/Sumit-tech01/Sumit-tech01

1. Download and extract the ZIP. Back up your existing profile README and assets or use a new branch.
2. Copy `README.md`, `assets/`, `scripts/` and `.github/workflows/profile-refresh.yml` into the root of the existing public profile repository. Merge directories; do not delete unrelated files. On macOS, use Command+Shift+. to show hidden files such as `.github`.
3. Commit the changes to a branch, preview the README on GitHub, then merge to the default branch when satisfied. Do not overwrite existing workflows without reviewing them.
4. Open Actions → Refresh public profile dashboard → Run workflow. Enable Actions and permit this workflow's `contents: write` token if repository policy permits. If the branch is protected, review permissions or run the script manually and submit its changes in a PR. The scheduled job requests 01:17 UTC (06:47 IST) daily; GitHub scheduling can be delayed. No personal access token is required for the provided workflow.
5. The GIF and snapshot SVG are local assets; the optional language/stats/activity graphs depend on public third-party services. To regenerate the GIF offline, install Pillow and DejaVu fonts then run `python3 scripts/render_motion.py`.

The initial public inventory is a search snapshot, not a full source-code audit. Project claims are sourced from available READMEs and the existing public profile. No private repo information is included. The automatic refresh was tested with mock data, not run on your account; check the first workflow run. GitHub profile READMEs cannot execute arbitrary JS/CSS or render custom web apps; this kit uses Markdown, permitted HTML, GIF and SVG images.
