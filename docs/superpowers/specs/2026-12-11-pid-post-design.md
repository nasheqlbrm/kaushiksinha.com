# PID post and interactive laboratory design

## Intent

Create a durable learning record that helps KS reconstruct an intuitive understanding of PID control after time away from the topic. Other readers may benefit, but the primary audience is future KS.

The post should preserve the reasoning that produced the understanding, not merely summarize the final formulas.

## Goals

- Motivate feedback control with the room-heating problem.
- Develop P, I, and D one experiment at a time.
- Preserve predictions, surprising outcomes, and failed or partial solutions.
- Make the role of each controller term visually memorable.
- Show that tuning involves tradeoffs rather than three magic values.
- End with an interactive laboratory for refreshing and testing intuition.
- Use marimo for computation and interaction, Studio for stable notebook bindings, and Quarto for the polished narrative.

## Non-goals

- A comprehensive control-theory treatment.
- A production-quality thermal model.
- A survey of formal PID tuning methods.
- Publishing every exploratory notebook cell.
- Teaching primarily through long code listings.

## Anti-goals

- A polished but overly compressed article that hides the learning journey.
- An article whose conclusions cannot be traced to its experiments.
- A notebook dump with insufficient narrative structure.
- Interactive controls that obscure which variable is changing or encourage changing everything at once.

## Approved approach

Use a guided Quarto article with selected named marimo outputs, followed by an interactive laboratory.

Quarto owns the story and presentation. The marimo notebook owns simulation, plots, metrics, and reactive controls. Studio binds selected named cells, outputs, and values into the Quarto document.

Full implementation code stays in the notebook and is collapsed or linked from the article. The article may show only short equations or controller fragments needed for understanding.

## Considered approaches

### Notebook-led publication

Embed complete notebook cells in sequence. This is quick and transparent, but too code-heavy and insufficiently shaped for rapid relearning.

### Article-led static publication

Use Quarto prose with selected static results. This is highly readable, but underuses marimo and removes the ability to test intuition interactively.

### Guided article plus interactive laboratory — selected

Tell the story through Quarto, bind carefully selected notebook outputs with Studio, and finish with reactive controls and a live response plot. This best supports both quick review and active relearning.

## Narrative structure

Use the repeated pattern:

> Question → prediction → experiment → observation → lesson

Proposed sequence:

1. **Why feedback?** A fixed heater command cannot adapt to measured conditions.
2. **The simplified room.** State the temperature, heater, heat-loss, sampling, and actuator assumptions.
3. **P without heat loss.** Establish proportional action in the simplest setting.
4. **P with heat loss.** Reveal steady-state error.
5. **Add I.** Remove the persistent gap, then expose overshoot and windup.
6. **Anti-windup.** Show the improvement and explain its limitations.
7. **Isolate D with P+D.** Make the braking effect visible while showing that D cannot remove steady-state error.
8. **Combine the terms.** Compare P, P+D, and P+I+D and summarize present, accumulated, and changing error.
9. **Tune deliberately.** Lower integral gain and quantify the slower but smoother response.
10. **Interactive laboratory.** Let future KS adjust one gain at a time, predict the outcome, and inspect the trajectory and metrics.
11. **What to remember.** Summarize the roles, tradeoffs, and limits of the simplified model.

## Publication-cell strategy

- Give every published notebook result a stable, descriptive cell name.
- Bind plot outputs rather than complete code cells unless seeing the code is essential.
- Bind exact metrics into prose where this strengthens a claim.
- Keep exploratory cells in the notebook but exclude them from the Quarto view.
- Prefer comparison plots with shared scales and explicit legends.
- Preserve key evidence such as peak temperature, peak time, final temperature, and final error.

## Interactive laboratory

The final section should provide bounded controls for `K_p`, `K_i`, and `K_d`, using the same simplified plant and anti-windup controller developed in the post.

It should display:

- the temperature trajectory and target;
- controller contribution or output information where useful;
- a compact metrics summary;
- a reminder to change one gain at a time and predict the effect before observing it.

The initial control values should reproduce a known experiment from the article. Control ranges and steps must be deliberately bounded rather than open-ended.

## Visualization direction

Use Altair as the primary plotting layer for publication-facing visualizations and the final interactive laboratory. Favor interactions that support understanding: hover details, clearly marked targets and peaks, and coordinated views where they reveal relationships between temperature and controller behavior.

Keep the existing Matplotlib plots as exploratory notebook artifacts unless a particular plot is already the clearest version of the idea.

Investigate `wigglystuff` for one or two focused enhancements that genuinely bring the exposition to life. It is optional rather than a requirement, and the post must not depend on custom visual experimentation to be publishable.

Before converting every plot, build one representative Altair prototype and judge whether it provides the desired polish and explanatory value.

## Presentation direction

- Personal, reflective writing rather than textbook voice.
- Equations only where they aid recall.
- Interactive plots carry much of the explanation without becoming ornamental.
- Important surprises and mistakes remain visible.
- Code is collapsed or linked, keeping the conceptual story primary.
- Quarto callouts may distinguish predictions, observations, and lessons.

## Current source material

The live `pid.py` notebook already contains all core experiments, comparison plots, reflections, and the lower-integral-gain metrics table. Most publication candidates still need stable names, and the interactive laboratory has not yet been built.

## Next planning stage

Map the existing notebook cells to the narrative sections, identify cells to rename or consolidate, prototype one representative Altair visualization, design the bounded interactive controls, and define the Studio/Quarto view files and verification steps.
