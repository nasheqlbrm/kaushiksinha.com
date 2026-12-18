# Upgrading marimo Studio for the PID article

The PID article needs **live Python in the reader's browser** on GitHub Pages. A recorded-state export can display the initial plot but is not a replacement: readers must be able to change gains and recompute the simulation without a server.

## What the preview test established

In a temporary checkout, Quarto rendered and Studio `0.4.3a252.dev876` (the [#252 PR preview](https://github.com/marimo-team/marimo-studio/pull/252)) exported the article with local marimo `0.26.1`. The bundle ran marimo `0.26.0` under Pyodide `314.0.0`. In Chrome, all 13 embeds reached `ready`; clicking the proportional gain control changed Kₚ from `0.050` to `0.090` and changed the plot image. The blog's production pins were not changed.

## Migration tested

- In [`pid.py`](../pid.py), set `host = "browser"` under the inline `[tool.marimo-studio]` table and remove the legacy `[tool.marimo-studio.cells]` aliases. The browser host publishes the notebook source, so review it before deployment.
- In the inline notebook dependencies, use versions available to the bundled Pyodide. The test used `matplotlib==3.10.8`, `numpy==2.4.3`, `pandas==3.0.2`, and `wigglystuff==0.6.3`. These are the tested browser pins, not a recommendation to downgrade the host environment.
- In [`view.toml`](../studio/pid/pid-story/view.toml), set `schema = 2` and `capabilities = ["controls"]`; keep the Quarto provider. In [the article source](../studio/pid/pid-story/index.qmd), switch `pd_braking_chart` and `pid_lab_controls` from `output=` to `cell=` shortcodes.
- The preview's export CLI no longer accepts `--runtime wasm`; `host = "browser"` selects browser execution. Update [the export script](../scripts/export_studio_views.py) and [its deployment manifest](../studio/deploy.toml) for the supported CLI rather than carrying that flag forward. The spike invoked `view export pid-story --target pid.py --output ... --force` directly after rendering Quarto; it did not validate the existing deploy script.

## Before upgrading production

- [ ] Pick a published Studio release with browser-host export and the Quarto provider. Do not pin a PR preview in production: its wheel can be replaced or removed.
- [ ] Confirm the supported way to export from the pinned project environment in CI. The preview test needed the internal `MARIMO_STUDIO_SANDBOX_BOOTSTRAPPED=1` workaround; without it, the CLI rejected `host = "browser"`. Do not make that workaround a production requirement. See [the upstream test report and CI question](https://github.com/marimo-team/marimo-studio/issues/242#issuecomment-7841314805).
- [ ] Update the pins and lockfile on a branch and run the deploy workflow's build steps from a clean checkout: `uv sync --locked`, Quarto render, and Studio export.
- [ ] Serve `_site` over localhost or HTTPS. Open the article at its published path, confirm all 13 embeds load, and change Kₚ to verify that the plot recomputes.

Upstream: [#242 (marimo compatibility)](https://github.com/marimo-team/marimo-studio/issues/242) · [#243 (Host Protocol migration)](https://github.com/marimo-team/marimo-studio/pull/243) · [Browser export guide at the tested preview's commit](https://github.com/marimo-team/marimo-studio/blob/8e8f9600cfa60cdd34c8ffe04546b1634d1a80c0/docs/guide/export.md#the-notebook-in-the-browser).
