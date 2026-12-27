---
name: notion-suggestion
description: Edit Notion pages when the user requests suggestion mode. Propose text revisions for review and directly replace requested figures after preserving the originals as comment attachments.
---

# Notion suggestion mode

Fetch the target page through the Notion connector. Identify each requested text passage and figure in its current context.

## Text

Use create_suggested_edit for each localized insertion, deletion, or replacement. Anchor it to unique, exact accepted text from the fetched page. Leave each suggestion pending. Treat requested caption revisions as text edits too. If a caption or other text field cannot receive a native suggestion, report the limitation and preserve its wording.

## Figure replacement

1. Identify the existing figure and prepare its replacement. Retrieve the original media at full quality, including all animation frames for a GIF.
2. Attach the original file to a Notion comment. Identify the figure by its label or nearby heading and filename. Place the comment on a stable nearby block or the page so it survives replacement. Use a durable attachment rather than a temporary download URL or a screenshot.
3. Confirm the comment contains the original attachment before changing the figure. If preservation fails, leave that figure in place and continue independent edits.
4. Replace only the requested media directly at the same position. Preserve existing caption text, alt text, layout and surrounding content. Re-fetch to verify the replacement and the original attachment. After an interrupted request, inspect the page, comments and pending suggestions before retrying to avoid duplicates.

Report which text changes await review, which figures were replaced, and where their originals can be found.
