# PID Studio Story Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn the existing PID learning notebook into a concept-first Quarto story with selected interactive Altair results and a bounded marimo tuning laboratory.

**Architecture:** `pid.py` remains the single source of computation, controls, metrics, and rendered notebook outputs. A new marimo Studio Quarto view named `pid-story` binds stable named notebook outputs into a polished narrative under `studio/pid/pid-story/`. This plan verifies the live server-backed experience; static-site export and integration into the main blog deployment are a separate delivery project because the continuous controls require an explicit runtime decision.

**Tech Stack:** Python 3.12, marimo, marimo Studio Quarto provider, pandas, Altair, Matplotlib for retained exploration, Quarto.

**Spec:** `docs/superpowers/specs/2026-12-11-pid-post-design.md`

## Global Constraints

- Modify the running `pid.py` notebook only through marimo code mode; never edit its file directly while the session is open.
- Preserve exploratory Matplotlib cells unless a later, explicit cleanup task removes them.
- Use Quarto for prose and layout, marimo for computation and controls, and Studio for stable projections.
- Publication code is collapsed or linked; the conceptual story remains primary.
- Every section follows question → prediction → experiment → observation → lesson.
- Use Altair for publication-facing plots after one representative prototype is reviewed.
- `wigglystuff` remains optional and is not required for this plan.
- Interactive gain controls are bounded and readers are prompted to change one gain at a time.
- Ask KS before every commit or push during execution.

## File Structure

- Modify `pid.py` — stable publication cell names, Altair chart producers, tuning controls, live metrics, and validation assertions.
- Modify `pyproject.toml` and `uv.lock` — add the chosen Altair dependency through the live notebook package workflow.
- Create `studio/pid/pid-story/` through Studio — Quarto view project owned by the PID notebook.
- Modify `studio/pid/pid-story/index.qmd` — concept-first article and notebook projections.
- Modify `studio/pid/pid-story/AGENTS.md` — durable audience, narrative, interaction, and visual decisions.
- Create `studio/pid/pid-story/styles.css` — article-level typography, callouts, chart framing, and responsive spacing.
- Modify `studio/pid/pid-story/view.toml` only if needed to declare the Quarto entrypoint; preserve the generated provider.
- Modify `.gitignore` — ignore Python cache artifacts if not already covered.

## Review Focus

- A gain at either end of its allowed range must produce a finite 100-step trajectory rather than an exception or non-finite output; Task 4 tests all six endpoints.
- The laboratory defaults must reproduce the previously verified lower-integral-gain experiment; Task 4 compares every temperature value with `df_pid_lower_K_i`.
- Every Quarto projection must refer to a stable, existing notebook cell or value; Task 5 runs Studio static and runtime validation.
- Changing one gain must update the temperature chart and summary metrics together; Task 6 exercises each control independently in the actual Studio view.
- Wide and narrow layouts must keep controls usable and charts legible without horizontal overflow; Task 6 verifies screenshots at both sizes.

---

### Task 1: Preserve and verify the current learning notebook

**Files:**
- Modify: `.gitignore`
- Existing: `pid.py`
- Existing: `pyproject.toml`
- Existing: `uv.lock`
- Existing: `pid-checkpoint.md`
- Existing: `docs/superpowers/specs/2026-12-11-pid-post-design.md`

**Interfaces:**
- Consumes: the current live PID notebook and verified experiment results.
- Produces: a clean, reproducible baseline from which publication changes can be reviewed separately.

- [ ] **Step 1: Add Python cache exclusions**

Add `__pycache__/` and `*.pyc` to `.gitignore`; remove the current untracked cache directory.

- [ ] **Step 2: Run baseline syntax and notebook checks**

Run:

```bash
cd /Users/KS/git/kaushiksinha.com
uv run python -W error::SyntaxWarning -m py_compile pid.py
uv run marimo check pid.py
```

Expected: both commands exit 0 with no syntax warnings.

- [ ] **Step 3: Verify the key baseline values in the live kernel**

Check the existing dataframes and assert:

```python
assert round(df_heat_loss["T_current"].iloc[-1], 2) == 10.02
assert round(df_pd["T_current"].iloc[-1], 2) == 10.00
assert round(df_pid["T_current"].max(), 2) == 21.03
assert round(df_pid_lower_K_i["T_current"].max(), 2) == 19.40
```

Expected: all assertions pass.

- [ ] **Step 4: Review and commit the baseline**

After KS approves the diff:

```bash
git add .gitignore pid.py pyproject.toml uv.lock pid-checkpoint.md docs/superpowers/specs/2026-12-11-pid-post-design.md
git commit -m "feat: preserve PID learning notebook"
```

### Task 2: Create and show the PID Quarto starter view

**Files:**
- Create through Studio: `studio/pid/pid-story/view.toml`
- Create through Studio: `studio/pid/pid-story/index.qmd`
- Create through Studio: `studio/pid/pid-story/AGENTS.md`

**Interfaces:**
- Consumes: running `pid.py` and installed starter `marimo-studio/quarto:default` at Quarto 1.11.9.
- Produces: named Studio view `pid-story`, built and visible before substantial view authoring.

- [ ] **Step 1: Reconfirm the workspace and starter**

In the live kernel, assert that the workspace points to `/Users/KS/git/kaushiksinha.com/pid.py`, has no existing views, and reports `marimo-studio/quarto:default` as available.

- [ ] **Step 2: Create the view**

Call:

```python
view = await workspace.create_view(
    "pid-story",
    starter="marimo-studio/quarto:default",
)
```

Expected: Studio creates the project under `studio/pid/pid-story/`.

- [ ] **Step 3: Build the untouched starter**

Call `await view.build()` and inspect the result.

Expected: build succeeds and inspection freshness is current.

- [ ] **Step 4: Show the starter in a fresh code-mode execution**

Call `await marimo_studio.agent.current_workspace().view("pid-story").show()`.

Expected: the Studio tab switches to the starter view.

- [ ] **Step 5: Record durable view intent in `AGENTS.md`**

Add the approved audience, question/prediction/experiment/observation/lesson structure, collapsed-code choice, Altair direction, and one-gain-at-a-time interaction rule.

- [ ] **Step 6: Commit the starter view**

After KS approves the diff:

```bash
git add studio/pid/pid-story
git commit -m "feat: create PID Studio story view"
```

### Task 3: Name publication evidence and prototype one Altair chart

**Files:**
- Modify through code mode: `pid.py`
- Modify through notebook package workflow: `pyproject.toml`
- Modify through notebook package workflow: `uv.lock`

**Interfaces:**
- Consumes: existing experiment dataframes and exploratory Matplotlib plots.
- Produces: stable publication selectors and `pd_braking_chart`, the representative Altair prototype used to approve the visual direction.

- [ ] **Step 1: Give stable names to existing publication candidates**

Rename cells without changing their computation:

- `motivation`
- `model_assumptions`
- `p_no_loss_figure`
- `p_heat_loss_figure`
- `pi_windup_figure`
- `windup_diagnostics_figure`
- `anti_windup_figure`
- `anti_windup_diagnostics_figure`
- `pid_vs_piaw_figure`
- `pid_contributions_figure`
- `pd_role_figure`
- `integral_tuning_figure`
- `integral_tuning_summary`

Expected: marimo accepts every name with no duplicate-name or DAG errors.

- [ ] **Step 2: Add Altair to the project from code mode**

Use `ctx.packages.add("altair")`, then verify `pyproject.toml` and `uv.lock` record the dependency.

- [ ] **Step 3: Create the representative chart cell**

Create a visible named cell `pd_braking_chart` that layers P-only and P+D temperature trajectories with the target line. It must provide interactive hover details, explicit controller labels, consistent colors, and axes labeled in minutes and degrees Celsius.

- [ ] **Step 4: Verify the prototype data and rendering**

Assert the chart source contains 200 trajectory rows, both controller labels, and 100 time points per controller. Run the cell and confirm it has no cell errors and renders an Altair output.

- [ ] **Step 5: Review the prototype with KS**

Show the chart in the notebook. Continue with Altair only after KS confirms that it is a meaningful improvement over the retained Matplotlib version.

- [ ] **Step 6: Commit stable names and the approved prototype**

After KS approves the diff:

```bash
git add pid.py pyproject.toml uv.lock
git commit -m "feat: add publication-ready PID chart"
```

### Task 4: Build the bounded interactive tuning laboratory

**Files:**
- Modify through code mode: `pid.py`

**Interfaces:**
- Consumes: `simulate_proportional_integral_derivative_anti_windup(...)`, plant parameters, and the approved Altair visual pattern.
- Produces: `pid_lab_controls`, `df_pid_lab`, `pid_lab_chart`, `pid_lab_metrics`, and `pid_lab_summary` for Studio projection.

- [ ] **Step 1: Add independent bounded gain controls**

Create named sliders with these exact bounds and defaults:

- `K_p_lab`: `0.01` to `0.10`, step `0.005`, default `0.05`.
- `K_i_lab`: `0.0` to `0.005`, step `0.0005`, default `0.0025`.
- `K_d_lab`: `0.0` to `0.20`, step `0.01`, default `0.10`.

Display them together from named cell `pid_lab_controls` with a prompt to predict the effect and change one gain at a time.

- [ ] **Step 2: Compute the laboratory trajectory**

Create `df_pid_lab` by calling the existing anti-windup PID simulation with the three control values and the existing plant parameters for 100 iterations.

- [ ] **Step 3: Compute synchronized metrics**

Create JSON-compatible `pid_lab_metrics` with:

- `peak_temperature`
- `peak_time`
- `final_temperature`
- `final_error`

Create `pid_lab_summary` as a compact rendered table or Markdown summary derived only from that mapping.

- [ ] **Step 4: Create the interactive Altair response chart**

Create `pid_lab_chart` with the temperature trajectory, desired-temperature rule, hover details, and visual emphasis on the peak.

- [ ] **Step 5: Test the default state**

Assert `df_pid_lab["T_current"]` matches `df_pid_lower_K_i["T_current"]` element-for-element within floating-point tolerance and that all four metrics match values recomputed from the dataframe.

- [ ] **Step 6: Test all control endpoints**

Call the simulation directly for the minimum and maximum of each gain while holding the other gains at defaults. Assert each result has 100 rows and finite values in `T_current`, `u_raw`, and `u_limited`.

- [ ] **Step 7: Exercise each control in the live notebook**

Use `ctx.set_ui_value` to change one slider at a time. After each change, verify both `pid_lab_metrics` and the chart-producing cell rerun without errors; restore defaults afterward.

- [ ] **Step 8: Commit the interactive laboratory**

After KS approves the diff:

```bash
git add pid.py
git commit -m "feat: add interactive PID tuning laboratory"
```

### Task 5: Author the concept-first Quarto story

**Files:**
- Modify: `studio/pid/pid-story/index.qmd`
- Modify: `studio/pid/pid-story/AGENTS.md`
- Create: `studio/pid/pid-story/styles.css`
- Modify if required: `studio/pid/pid-story/view.toml`

**Interfaces:**
- Consumes: stable named notebook cells and values from Tasks 3 and 4.
- Produces: a polished Studio article whose claims remain connected to live notebook evidence.

- [ ] **Step 1: Configure the article shell**

Set the title, subtitle, author, table of contents, and `styles.css` in Quarto front matter. Keep the view a Quarto document and preserve `schema = 1` and `provider = "marimo-studio/quarto"` in `view.toml`.

- [ ] **Step 2: Write the narrative sections**

Implement the approved sequence from motivation through “What to remember.” Use Quarto callouts labeled Prediction, Observation, and Lesson where they improve scanning.

- [ ] **Step 3: Bind selected evidence**

Use `{{< marimo output="..." >}}`, `{{< marimo cell="..." >}}`, or `{{< marimo value="..." >}}` only for selectors verified in the notebook inventory. Prefer outputs for charts, complete cells for controls, and values for exact metrics.

- [ ] **Step 4: Add the laboratory section**

Project `pid_lab_controls`, `pid_lab_chart`, and `pid_lab_summary` together. Include the explicit one-gain-at-a-time instruction and keep implementation code out of the main reading flow.

- [ ] **Step 5: Add collapsed implementation access**

Add a short collapsed “Implementation notes” section and link the complete notebook source to `https://github.com/nasheqlbrm/kaushiksinha.com/blob/main/pid.py`. Do not duplicate the full simulation implementation in Quarto.

- [ ] **Step 6: Add restrained responsive styling**

Style chart frames, callouts, prose width, and laboratory spacing. Use Studio projection variables for native marimo output rather than reaching into its opaque subtree.

- [ ] **Step 7: Build and validate**

Run `await view.build()`, then `await view.validate(level="static")` and `await view.validate(level="runtime")`.

Expected: build succeeds, freshness is current, and both validation reports have `ok=True` with no unresolved projection targets.

- [ ] **Step 8: Commit the authored story**

After KS approves the diff:

```bash
git add studio/pid/pid-story
git commit -m "feat: author interactive PID learning story"
```

### Task 6: Verify the actual Studio experience

**Files:**
- Modify as findings require: `pid.py`
- Modify as findings require: `studio/pid/pid-story/index.qmd`
- Modify as findings require: `studio/pid/pid-story/styles.css`

**Interfaces:**
- Consumes: complete server-runtime Studio view.
- Produces: evidence that the actual rendered application, not merely notebook tests, behaves and reads correctly.

- [ ] **Step 1: Build and obtain an exact server preview**

Build the view, inspect the committed revision, and request `preview_url(runtime="server", exact=True)`.

- [ ] **Step 2: Verify initial rendering**

In the actual preview, wait for `html[data-marimo-studio-state="ready"]`. Confirm the motivation, each narrative section, selected charts, laboratory controls, and default summary metrics are visible.

- [ ] **Step 3: Verify reactive behavior**

Change `K_p`, `K_i`, and `K_d` one at a time. For each change, verify that the chart trajectory and all summary metrics update before moving to the next control; restore defaults at the end.

- [ ] **Step 4: Verify visual layout**

Capture and inspect wide and narrow screenshots. Confirm readable text, usable controls, legible charts and legends, and no horizontal overflow.

- [ ] **Step 5: Run final repository checks**

Run:

```bash
cd /Users/KS/git/kaushiksinha.com
uv run python -W error::SyntaxWarning -m py_compile pid.py
uv run marimo check pid.py
uv run marimo-studio doctor --dependencies --target pid.py
```

Expected: all commands exit 0 and report no missing notebook dependencies.

- [ ] **Step 6: Commit verification fixes**

If verification required changes, ask KS and commit only those fixes:

```bash
git add pid.py studio/pid/pid-story
git commit -m "fix: refine PID story presentation"
```

- [ ] **Step 7: Stop before public delivery**

Document the verified view revision and preview evidence. Do not export or wire the view into the public site yet. Create a separate delivery design choosing Browser, Prepared, or Python runtime after confirming how continuous sliders should behave on GitHub Pages.
