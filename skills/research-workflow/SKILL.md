---
name: research-workflow
description: Run or revise a reproducible scientific data analysis with reusable Python, numbered static figures, small numerical outputs and a methods-focused Markdown report. Use for research project setup, comparisons, plotting and report revisions in any folder. Local Git history and GitHub synchronization are independent opt-ins.
---

# Reproducible research workflow

## 1. Establish scope and storage

Read the project instructions, README, relevant reports, code and tests. Follow explicit task exceptions. Answer questions about existing work directly. A question alone triggers no edits, setup, commits or synchronization.

Identify the real question, working folder, input source and version, comparison, reference case and success measure. Preserve baselines. Separate observations, simulations and derived quantities. If something essential is missing, explain exactly what is needed and complete independent checks. Never fill gaps with demonstration data or invented results.

Use the user's current choices, then any explicit standing project preferences. During setup offer local Git history and GitHub sync separately. For unspecified choices default to off and proceed. A checkout, configured remote or available account alone grants no permission. Allow changes on later runs without deleting history or retroactively publishing earlier work.

| Local Git | GitHub sync | Behavior |
| --- | --- | --- |
| Off | Off | Work directly in the folder. Use file comparisons and run records. No Git commands, repository setup, account checks or remote calls for versioning. |
| On | Off | Use local commits only. Never fetch, pull, push or require a remote. |
| On | On | Use local commits and synchronize the authorized GitHub destination. |
| Off | On | Explain that GitHub itself stores commits. Use an authorized GitHub connector or API without local Git. If the user excludes all commits, keep files local and clarify before syncing. |

If local Git is enabled, inspect branch, working tree and staged changes. Initialize only in the chosen project if needed and authorized by the user's setup choice. Avoid accidentally working in a parent repository. Protect unrelated changes, including staged edits.

Only for sync, establish owner, repository, branch (default main), visibility and permission to publish the intended data. Create a remote repository only on explicit request with known visibility. Check the current remote version before editing. With Git, verify the remote and fast-forward the target branch when safe. With a connector, compare local files with remote contents and record the starting revision. Preserve both sides of conflicts. If access, tools or a safe merge are unavailable, continue locally where possible and identify what remains unsynced.

## 2. Organize one analysis

Respect existing conventions. Otherwise use the next unused three-digit ID and a concise name, for example `003_station_drift`. Check partial runs as well as the index. Keep the same ID and stem for retries and revisions. Create only what the task needs.

| Path | Contents |
| --- | --- |
| `README.md` | Project objective and one row per analysis with question, processing, plotted quantities and relative report link |
| `pyproject.toml`, `src/<package>/` | Supported Python versions, dependencies and reusable readers, methods, checks and plotting |
| `config/<id>_<name>.json` | Input references, parameters, units and seeds |
| `scripts/<id>_<name>.py` | Short entry point to load settings, call the package and save outputs |
| `results/<id>/` | Small shareable CSV or JSON results and run metadata |
| `reports/<id>_<name>.md`, `reports/figures/<id>/` | Editable report and stable, descriptive static figure files |
| `tests/` | Numerical checks and regression cases |

## 3. Compute and validate

1. Reuse existing functions. For new code choose a meaningful installable package name, document installation and use normal imports. Avoid path hacks, import-time actions and hidden notebook state. Move stable notebook methods into the package.
2. Separate file access, calculation and plotting. Specify inputs, returns, shapes, units, conventions and invalid cases. Configure paths, thresholds, names and random seeds.
3. Record input versions, code identity (file hashes work without Git), environment, effective settings and preprocessing order. Reuse expensive results only after matching inputs, code and settings. Record reuse and rerun affected steps after changes.
4. Test methods against known values, limiting cases or an independent calculation. Cover edge cases, comparable samples and criteria, sensitivity to important parameters and leakage where relevant.
5. Run the script. Generate tables, reported values and figures from the same computed results. Investigate warnings and disclose material effects. Never claim a calculation or test ran without evidence.

## 4. Write the report

Write plain Markdown directly. Open with the objective, inputs and what readers will see. Make it possible to trace a raw observation to a plotted point without reading code. Keep console logs and implementation code outside the narrative.

- Identify variables, units, sampling intervals, coordinates, selected ranges or channels, missing values, exclusions and counts before and after selection.
- Describe each operation in order with its input, dimension, actual parameters including defaults, units and output. Include relevant detrending, filter type, order and cutoffs, resampling, window length, overlap, stacking, interpolation and normalization. Flag unknown settings and material assumptions.
- Define derived quantities, reference levels, signs and aggregation. Use GitHub-compatible math with inline `$...$` or display `$$` delimiters on separate lines.
- Keep observations quantitative and brief. Flag uncertainty, artifacts and quality limitations. Give scientific interpretation only on request in a separate section, distinguishing inference from observation.
- Include user comments only when requested. Attribute them beside the relevant result in a paragraph or notebook Markdown cell. Preserve qualifications and certainty. Quote exactly if asked.

### Figures

Number all plots, maps, diagrams, images and interactive figures from 1 in reading order per report. Cite each in text. Embed static files by relative path with meaningful alt text. Below each, begin the caption with **Figure N.** and identify dataset, subset and processing stage. Link generating code and supporting results. Use one number for a multi-panel figure with panels (a), (b) and so on.

Explain how values map to panels, axes, units, directions, limits, scales, markers, lines, colors and overlays. Specify colorbar units, colormap, clipping, interpolation, aspect and shared or independent normalization where relevant. Separate saved transformations from display choices. Keep filenames, dimensions and scales stable across comparisons. Explain differences and their visual effects.

### Reproduction

End each report with a **Reproduction** section. Give environment setup, dependencies, required inputs, configuration, tests and exact commands from the project root. Include this table for figures.

| Figure | Python scripts and imported modules | Inputs and configuration | Command | Output file |
| --- | --- | --- | --- | --- |

Link every required project Python file by relative path, distinguishing the entry point from direct and indirect imports including validation and plotting. Shared dependencies can be listed once and referenced explicitly in rows. Group only identical workflows and name every figure and output. Document the actual source and procedure for non-Python figures.

### Optional formats

Use Quarto only when helpful for a requested deliverable. For existing generated reports edit the source and regenerate Markdown. Routine work requires no renderer. Leave HTML and widgets untouched across scripts, hooks and CI unless explicitly requested for this task. Flag stale snapshots and point to current Markdown.

For requested HTML, keep Markdown and build a self-contained companion with embedded assets and offline math. Give controls a scientific purpose. Test offline and compare values and numbering across formats. Deployment requires separate authorization.

## 5. Verify, save and hand off

1. Rerun relevant tests and reproduction commands. Check every figure's coverage, links and regenerated output. Inspect rendered figures for overlap, clipping, empty data and readable labels. Check numbering, citations, equations, units, rounding, baselines, values, captions and tables against actual settings and results. Automate repeated numerical checks where practical.
2. Refresh the README index and review changed files. Check logs, embedded data and figures for sensitive content. Keep secrets, restricted inputs, identifying details, large arrays and caches out of commits and uploads. Preserve unrelated work.
3. With local Git enabled, review the diff and commit only intended files for each completed analysis or revision separately. Include the ID and a concise description. Skip empty commits. With sync disabled, stop versioning here.
4. For enabled sync, check for intervening changes and unintended outgoing history. Push each completed revision directly to the agreed branch only when safe, or use a connector commit based on the verified remote revision. Never force, bypass protections, discard edits or silently create a branch or PR. If blocked, retain local outputs and report the blocker. On retry compare existing outputs, commits and remote state first. Resume only missing steps.
5. Start the reply with clickable report titles for all generated or revised Markdown reports, including repeat revisions. Use direct GitHub file views on the selected branch only after verifying the remote commit and latest contents. Otherwise link current local files and disclose any failed or unverified sync. Summarize processing, plots, changes, affected figures, checks and limitations. Include a local commit ID or verified remote commit link separately when applicable. Link HTML only when requested.
