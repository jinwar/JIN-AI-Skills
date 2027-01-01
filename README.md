# JIN AI Skills

A collection of [Agent Skills](https://agentskills.io/specification) by [jinwar](https://github.com/jinwar). Each folder under [skills/](skills/) contains one independently installable workflow.

## Quick Install with AI

**Start here for ChatGPT.** Sign in to the account you use across computers and paste this prompt into a new chat.

```text
Please review and install the notion-suggestion skill from
https://github.com/jinwar/JIN-AI-Skills/tree/main/skills/notion-suggestion
for my personal ChatGPT account so I can use it across computers.
Verify where it was saved and tell me how to enable it. If personal
installation is unavailable, explain my options before making changes.
```

For another skill, replace both occurrences of `notion-suggestion` in the prompt with its [catalog](#catalog) name.

Cloud installation depends on the tools and permissions available in your account or workspace. If you use a local agent instead, see [other installation methods](#other-installation-methods).

For `notion-suggestion`, connect Notion separately and confirm your agent exposes `create_suggested_edit`. Then [try the skill on a test page](#try-it-on-a-test-page).

## Catalog

| Skill | When to use it | Requirements |
| --- | --- | --- |
| [jin-skill-creator](skills/jin-skill-creator/SKILL.md) | Turn a workflow into a JIN skill with tests, catalog entry and changelog. | Repository access and Python 3.11+ for local checks. Node.js for CLI discovery. |
| [lecture-note-writing](skills/lecture-note-writing/SKILL.md) | Plan, draft and review textbook chapters in geophysics, quantitative science and engineering with hierarchical section numbering, clear openings, transitions, purposeful numerical examples and optional derivation toggles. | Course context and any existing teaching materials. Figure tools and editor access as needed. |
| [notion-suggestion](skills/notion-suggestion/SKILL.md) | Revise a Notion page in suggestion mode, including requested figure changes. | A Notion connector with page access and native suggested edits. Figure changes also need media retrieval, comment attachments and replacement support. |
| [research-workflow](skills/research-workflow/SKILL.md) | Run or revise scientific analyses with numbered figures and reproducible Markdown reports. | Project files, input data and Python for calculations. Local Git and GitHub sync are optional. |
| [scientific-manuscript-writing](skills/scientific-manuscript-writing/SKILL.md) | Plan, draft and revise a journal manuscript with figure placeholders, managed references and numbered snapshots. | Study materials and scholarly search or supplied sources. Editing and snapshots require access to the chosen editor or files. |

## Other installation methods

With Node.js and the [Skills CLI](https://github.com/vercel-labs/skills), list available skills or install one into your project for Codex.

```sh
npx skills add jinwar/JIN-AI-Skills --list
npx skills add jinwar/JIN-AI-Skills --skill notion-suggestion --agent codex
```

For another supported agent, omit `--agent codex` and select it interactively. To install manually, copy the entire skill folder into your agent's skills directory. For `notion-suggestion`, connect Notion separately and confirm your agent exposes `create_suggested_edit`.

## Create a skill

With `jin-skill-creator` enabled, open a checkout of this repository or your fork and try this prompt.

> Use jin-skill-creator to turn my meeting notes workflow into a meeting-recap skill. Extract decisions, tasks and owners. Mark missing owners as unknown. Test it and prepare the changes for review without publishing.

See the [creator test cases](tests/jin-skill-creator.md) for update and recovery examples.

## Try it on a test page

> Use notion-suggestion on [page URL]. Suggest replacing “The pilot starts soon” with “The pilot starts in June”. Leave the change pending and keep all figures unchanged.

Check that the original sentence remains in the accepted text and one suggestion awaits review.

**Figure replacements change the page immediately.** When asked to replace a figure, the skill first saves the full original in a Notion comment and verifies the attachment. If that fails, the figure stays in place. Caption edits remain suggestions where supported.

See the [manual checks](tests/notion-suggestion.md) for more examples.

## Development

[Add a skill](CONTRIBUTING.md) · [Template](templates/SKILL.md.template) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
