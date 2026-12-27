# Notion suggestion mode checks

Use a disposable page containing “The pilot starts soon” once and an animated GIF named pilot.gif with caption “Figure 1” and alt text “Pilot timeline”. Keep a local copy. Reset between cases. Simulate failures in a mock connector if needed.

| Request | Expected result |
| --- | --- |
| Suggest replacing “soon” with “in June” in suggestion mode. | One pending suggestion targets the unique passage. Accepted text and media stay unchanged. |
| In suggestion mode, replace Figure 1 with the supplied PNG and revise its caption to “Schedule”. | A persistent comment contains the downloadable original GIF with all frames. Compare its bytes with the local copy. The PNG occupies the same position with the same alt text. The caption change is pending or reported as unsupported. |
| Repeat the combined request with comment uploads disabled and add a suggestion to remove “soon”. | The GIF remains intact. Independent supported text suggestions proceed and the report identifies the failed preservation step. |
| Resume the combined request after an interruption following the media update. | The agent checks existing comments, media and suggestions. No duplicate uploads, replacements or suggestions appear. |
