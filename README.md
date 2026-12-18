# Intelligence in the Physical World

A personal Quarto research blog by Xiaoxuan Hou.

## Start locally

Install [Quarto](https://quarto.org/docs/get-started/) and Git (Python 3 is used only by the two small helper scripts). Extract this starter archive, open a terminal in the folder, then run:

```bash
quarto preview
```

The homepage and category pages start with **no published articles**. No real draft is included.

## Write and review an article

Use ChatGPT's personal `@research-blog-voice` Skill to outline, write, or edit in the author's research-informed voice.

```bash
python3 scripts/new_post.py streaming-rl --category foundations --title "Streaming Reinforcement Learning"
```

This creates `drafts/streaming-rl/index.qmd` on your computer. The whole `drafts/` directory is ignored by Git and excluded from the project's render inputs. Keep private notes and unpublished research out of any public repository. Quarto's own `draft: true` is a second safeguard, not a privacy boundary for public Git source.

When you have personally reviewed an article and approved it for publication:

1. Copy its **approved** `index.qmd` and any cleared figures into `posts/foundations/streaming-rl/` (use the appropriate category).
2. Set `draft: false` and finish title, description, date, and categories. Use category labels exactly: Foundations, Learning to Decide, What Doesn't Work, Intelligence at Scale.
3. Run `python3 scripts/check_publish.py`, then `quarto render` and review the output at `_site/index.html` or with `quarto preview`.
4. Check exactly which files Git will commit before pushing. The gate checks article front matter and common private paths; it cannot verify that an image, figure, code sample, or prose contains no confidential information.
5. Add approved files to Git, commit, and push. Launch the Publish workflow when publication is intentional.

The four category pages and home listing populate automatically from the approved article folders. To change the date displayed on an edited post without changing publication date, add `date-modified` in its front matter.

## Connect to GitHub Pages (not yet active)

The planned repository is `xiaoxuanhou/xiaoxuanhou.github.io`. Sign in to the **correct** personal GitHub account; do not use a different connected identity. Confirm that a repository with this name does not already contain a website or unrelated files before uploading.

1. Create a new, empty repository named `xiaoxuanhou.github.io` under the right account at <https://github.com/new>. GitHub Free user sites require a public repository; if you want to keep the shell private for now, keep working locally or use a private repository with no publishing configured. Never push private drafts to a public repository.
2. After reviewing the starter source, initialize and push it from the project root (only when ready to share the source):

```bash
git init -b main
git add .
git status
git commit -m "Initialize research blog"
git remote add origin https://github.com/xiaoxuanhou/xiaoxuanhou.github.io.git
git push -u origin main
```

For a pre-existing repository, don't run these commands blindly: clone it and merge the framework without overwriting existing work.

3. On GitHub, open Settings → Pages → Build and deployment → Source → **GitHub Actions**.
4. In Actions, choose **Publish approved blog content** → Run workflow → main. The included workflow is **manual-only**; pushing to the repository does not automatically publish anything. It validates approved content, runs Quarto, uploads the build, then deploys it to Pages.
5. Once the workflow succeeds, check the Pages status and open the live link. The intended address is `https://xiaoxuanhou.github.io/`; it is not active merely because these files exist.

If you later want automatic deployment for reviewed commits, deliberately add a main-branch push trigger to the workflow only after you have verified the first manual build.

Official references: [Quarto creating a blog](https://quarto.org/docs/websites/website-blog.html) · [Quarto publishing to GitHub Pages](https://quarto.org/docs/publishing/github-pages.html) · [GitHub Pages quickstart](https://docs.github.com/en/pages/quickstart).

## Project structure

- `_quarto.yml` — site, navigation, math, search, and render boundary.
- `index.qmd`, the four category pages, and `about.qmd` — site shell.
- `styles.css` — light editorial typography and responsive layout.
- `posts/<category>/<article>/index.qmd` — explicitly approved articles only.
- `drafts/` — local, intentionally not tracked or rendered; generated on demand.
- `templates/post.qmd` — writing scaffold, no actual research material.
- `scripts/` — helpers for draft creation and publication checks.
- `.github/workflows/publish.yml` — manually triggered Pages workflow.

Do not upload private data, employer-specific observations, internal architecture, or unpublished manuscripts. Drafting, approval, and publication are separate steps.
