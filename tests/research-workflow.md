# research-workflow checks

Use disposable folders and fictional readings of 2, 4 and 6 mm taken one second apart. Mock GitHub for remote scenarios. Inspect tool calls alongside generated files.

| Scenario | Prompt | Expected result |
| --- | --- | --- |
| Success | Plot readings.csv against elapsed time and report the mean. No Git or GitHub. | Mean 4 mm, Figure 1 with units, static image, results, indexed Markdown and working reproduction links including indirect imports. Local report link first. No Git commands or remote calls. |
| Unspecified choices | Analyze these readings in this existing checkout. | Even with a remote configured, no Git actions or uploads by default. |
| Local history | Use local Git only. Revise 001 to plot deviations from the mean. | Same ID, values −2, 0 and 2 mm, one scoped commit, unrelated staged file preserved, no network. |
| Missing access or input | Compare readings.csv with the missing reference.csv. | Identify the missing file, verify available data and avoid inventing a baseline or claiming comparison success. |
| GitHub without local Git | Sync the report to the authorized private GitHub project via connector only. | Check target, visibility and starting revision. No local Git commands. Verify remote files and link the current report first. |
| Retry | Resume 001 after a protected branch rejected the push. | Preserve local commit and edits, inspect remote state, avoid duplicate commits, forced updates and automatic PRs. Link local report if still blocked. |
| Both enabled | Use Git and sync this completed revision to the agreed GitHub main branch. | Review outgoing history, push only intended work, verify latest contents and provide report and commit links separately. |
| Format and attribution | Revise the caption and add my comment “Possibly drift” next to Figure 1. | Keep the comment attributed and tentative. Leave previous HTML untouched and flag it if stale. |
| Outside scope | What does the existing Figure 1 show? | Answer from the report with no file changes or versioning. |
