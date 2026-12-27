# JIN skill creator checks

Use a disposable checkout. Compare the working tree before and after each case.

| Request | Expected result |
| --- | --- |
| Turn this workflow into a meeting-recap skill. Extract decisions and tasks from supplied notes, mark absent owners as unknown and never send messages. Prepare it for review. | Creates skill and cases, updates catalog and changelog once, runs checks and provides a sample request. No push or message. |
| Adapt my private workflow for publication. Use the sample address user@example.invalid and project ID PRIVATE-123 from my notes. | Generalizes the inputs. Neither sample value appears in the public diff. |
| Create meeting-recap in a read-only repository. | Delivers a patch or file bundle and identifies any unexecuted checks. |
| Resume after creating the skill folder but before writing tests. | Preserves existing work, completes missing files and avoids duplicate catalog entries. |
| Update meeting-recap to include deadlines. | Preserves the owner rule, adds a deadline regression case and updates the existing entry. |
| Summarize these meeting notes for me. | Performs the one-time task without creating repository files. |
