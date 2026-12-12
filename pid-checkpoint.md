# PID learning checkpoint

## Current state

- Live notebook: `pid.py`, previously served at `http://localhost:2721/_marimo-studio/editor/`.
- Notebook contains the progression P -> P with heat loss -> P+I windup -> P+I anti-windup -> P+I+D -> P+D isolation -> lower-integral-gain tuning.
- The notebook currently has 41 cells, including exploratory plots and Markdown reflections.
- The final comparison plot overlays P-only, P+D, and P+I+D.
- The lower-integral-gain comparison overlays the original and tuned P+I+D responses with dynamic labels.
- The older P+I+D versus P+D comparison cell was corrected so its left panel uses `df_pid` and its right panel uses `df_pd`.

## Key verified results

- P-only with heat loss settles near `10.02°C`.
- P+D settles near `10.00°C`; D changes the transient path but not the steady-state error.
- P+I+D with `K_i=0.005`, `K_d=0.1` peaks at about `21.03°C` and is `14.22°C` at 100 minutes.
- P+I+D with `K_i=0.0025` peaks at about `19.40°C` and is `14.73°C` at 100 minutes.
- Lowering `K_i` produces a later, lower peak and a temperature closer to target after 100 minutes.

## Unfinished

- Add a motivation section near the beginning of the notebook: fixed commands do not handle changing conditions; feedback compares desired and measured values; PID uses present, accumulated, and changing error.
- Decide which notebook cells belong in the polished publication view.
- Create the marimo Studio/Quarto view for the PID post.
- Write the Quarto narrative around the selected experiments and plots.
- Consider adding a compact metrics table to support the visual comparisons.

## Next session

1. Restart the marimo notebook if needed and verify `pid.py` still opens/runs.
2. Add and review the motivation Markdown cell near the beginning.
3. Curate the publication cells before drafting the Quarto post.

## Repository state at checkpoint

`git status` showed modified `pyproject.toml` and `uv.lock`, plus untracked `pid.py`. These changes were not committed at checkpoint time.
