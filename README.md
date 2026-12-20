# kaushiksinha.com

Primary blog repository for [kaushiksinha.com](https://kaushiksinha.com/).

## Project structure

- `posts/` contains full articles for ordinary Quarto posts and short listing
  registrations for Studio-powered posts. Keep ordinary post assets beside the
  article; don't copy Studio prose or styles into a registration directory.
- `studio/` contains marimo Studio views. Keep each Studio article's full prose,
  view configuration, and article-specific styles together in its view directory.
- Keep shared blog styles in the root `styles.css` and publishing scripts in
  `scripts/`. Keep new planning and historical notes in `docs/`, outside the
  publishing path. Don't commit rendered `_site/` output.
- `pid.py` is the PID-control marimo notebook and its current interactive example.
- `studio/deploy.toml` declares Studio views that should be exported into the
  published site.
- `scripts/export_studio_views.py` performs those exports during deployment.

For a Studio-powered post, the sources have distinct roles:

```text
studio/<project>/<view>/index.qmd  full article and Studio projections
posts/<date>-<slug>/index.qmd      title/date/categories for the blog listing
studio/deploy.toml                 notebook, runtime, and output-path mapping
```

The deployment first renders the ordinary Quarto site, then exports each declared
Studio view over its corresponding post output. The deployed page is therefore
the Studio export, while the `posts/` file keeps the article in the blog listing.

## RSS summaries

The blog listing uses `feed.type: partial` in `index.qmd`. Quarto uses a
post's `description`, or its first paragraph if no description is set. Give
math-heavy posts a short, plain-text `description` in their front matter:
full-content feeds turn inline equations into unsized images that can appear
oversized in readers such as NetNewsWire. The full article stays on the site.
After adding a math-heavy post, run `quarto render` and check its item in
`_site/index.xml` for the summary and a working article link.

## Local development

Prerequisites:

- Python 3.12 or newer within the supported range.
- [`uv`](https://docs.astral.sh/uv/).
- [Quarto](https://quarto.org/docs/get-started/).

From a fresh clone:

```bash
cd /absolute/path/to/kaushiksinha.com
uv sync
uv run marimo check pid.py
uv run marimo-studio doctor --dependencies --target pid.py
```

The PID Studio view can be opened through the paired Studio editor or validated
with:

```bash
uv run marimo-studio view preflight pid-story \
  --target pid.py \
  --runtime wasm \
  --json
```

## Review a published Studio view locally

Do not use `quarto preview` for the final Studio export: its file watcher can
re-render the ordinary Quarto post after the Studio export and overwrite it.
Instead, render and export explicitly, then serve `_site` as static files:

```bash
cd /absolute/path/to/kaushiksinha.com
quarto render
uv run python scripts/export_studio_views.py
python3 -m http.server 3216 --bind 127.0.0.1 --directory _site
```

Then open:

```text
http://localhost:3216/posts/2026-12-12-pid-control/
```

The exported PID page uses the WASM runtime so readers can change unprepared
PID gains in the browser. The first load initializes browser-based Python and
may take several seconds.

## Add a future Studio-powered article

1. Create the notebook and Studio view.
2. Put the full narrative in the Studio view's `index.qmd`.
3. Add a small metadata-only registration file under `posts/`.
4. Add one entry to `studio/deploy.toml` with the view name, notebook target,
   runtime, and post output path.
5. Run the local render/export checks above.
6. Push to `main`; `.github/workflows/deploy.yml` installs the project, renders
   Quarto, exports the declared Studio views, and deploys `_site` to GitHub Pages.

This project pins marimo Studio `0.4.3.dev2` and marimo `0.25.2`. Studio
`0.4.2` also includes the Quarto provider, but we haven't tested the PID
article's WASM export on that version. Before changing either pin, verify that
the article exports and that changing PID gains updates the plot in the browser.
See the [Studio upgrade checklist](docs/marimo-studio-upgrade.md) for the tested
browser-host migration and remaining CI checks.

## Existing article

The first Studio-powered article is:

- `studio/pid/pid-story/index.qmd` — PID-control learning story and interactive
  tuning laboratory.
- `posts/2026-12-12-pid-control/index.qmd` — blog listing registration.
