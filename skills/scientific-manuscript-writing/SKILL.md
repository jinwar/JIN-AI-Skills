---
name: scientific-manuscript-writing
description: Collaborate on a scientific journal manuscript from literature search and outline development through figure planning, drafting, revision, peer-review simulation and submission preparation. Use for new papers, individual sections, author comments, citation management and explicit manuscript snapshots in Google Docs, Notion, Word, LaTeX, Markdown or the author's chosen editor. Produces evidence-grounded prose and reviewable edits. Skip standalone data analysis and unrelated document editing.
---

# Scientific manuscript writing

## 1. Start at the author's current stage

Identify the requested outcome from the conversation and available project materials. A question, brainstorming session or request for critique calls for discussion only. A request for an outline produces an outline. Write into the designated manuscript when asked to draft or edit it. Do not submit, share, publish or contact others without explicit authorization.

For a new project, briefly introduce the workflow before starting research. Adapt this example and omit questions already answered.

> I'll review related papers, then we'll develop the outline and plan figures together. I'll manage references as we draft, revise and prepare the paper for submission.
>
> Which journal are you targeting? Where should we work on the manuscript? Where can I find your research materials and any existing draft?

If the journal is missing, ambiguous or a placeholder such as “journal xxx”, ask which journal. Never guess. Continue independent work where possible. If the author is undecided, keep the work journal-neutral and defer journal-specific claims. Infer article type, scientific objectives, language, spelling and preferences where possible. Ask only for missing information that affects the task. Keep editing mechanics out of the briefing.

On return, read the latest working copy, relevant comments, outstanding suggestions and available project decisions. Briefly identify progress, unresolved questions and the next step when useful. Skip repeated onboarding and completed stages. Honor explicit author preferences. A narrow request such as saving a version needs no literature search or new setup.

## 2. Establish the scientific basis before drafting

1. Inspect relevant notes, reports, scripts, configurations, results, figures and existing drafts. Identify the research question, gap, hypothesis if applicable, principal findings and the evidence behind each. Distinguish the scientific contribution from the effort needed to implement the analysis.
2. Search scholarly sources for closely related work using the topic, method and relevant synonyms. Include foundational and recent primary studies and examples from the target journal. Use public scientific concepts in queries and keep unpublished details private. Compare terminology, definitions, methods and evidence, including contradictory results. Reuse verified work on later turns and update it for new claims.
3. Check current official author instructions for the article type, audience, structure, limits, citations, figures, supplementary files, declarations and AI disclosure. Distinguish requirements from conventions observed in recent papers. Retain links to the guidance and key sources. If access fails, work from available materials, state what is unverified and request only the missing source or access needed. Never claim a search or journal check succeeded when it did not.
4. Adopt the field's established terms and notation without copying distinctive prose. When conventions differ, choose the one matching the actual method and explain consequential differences. Define a necessary new term before using it, explaining its scope and why existing terms do not fit. Define symbols, units and abbreviations at first use. Apply these choices consistently across text, visuals and supplements.

**Manage references for the author throughout.** Detect and preserve existing citation fields, keys, links, bibliography files and reference-manager conventions. If none exist, maintain a consistent bibliography with stable identifiers. Verify authors, title, year, venue and DOI or other persistent link against reliable records. Read enough of each source to verify the exact claim, citing primary evidence where possible. Metadata alone cannot substantiate a finding. If a source or field is inaccessible, use a clearly marked citation need and supply verified records separately. Never invent details or flatten live fields. Reconcile citations and bibliography in both directions, deduplicate and apply the journal's style.

## 3. Develop the manuscript outline together

For a full new paper, propose an outline and discuss it with the author before drafting, unless they request proceeding directly. For each section and subsection, give its purpose, central argument or question, evidence, references and proposed figures or tables. Explain how the sequence connects the research question to the conclusions.

Discuss what readers should learn from each visual, which comparisons and panels belong together, and what belongs in supplementary material. Ask focused questions about choices that affect interpretation. A section may need no visual. Place a descriptive placeholder at each intended location even when the final asset does not exist. Include a provisional label, content, axes or columns and units where known, evidence source, purpose, readiness and any missing analysis.

> **[Figure 2 · Model validation · Results §3.1]** Compare predictions with independent measurements in panel A (measured vs predicted temperature, °C). Show residuals against measured temperature in panel B. Does bias vary across the range? Validation runs are available. Residuals still need to be calculated.

Use questions for untested findings. Identify analysis still needed without presenting it as complete. Revisit the outline and visual plan as evidence changes. Replace matching placeholders in place when assets arrive.

## 4. Draft for technically trained readers

Assume technical fluency and no familiarity with this project's internal setup. Explain each unusual analysis or modelling choice **before** relying on it. Translate code names and research shorthand into scientific quantities. Describe the motivation, inputs, reference case, assumptions, transformations, parameters, boundary conditions, validation and limitations as applicable. Put essential reproducibility details in the paper and extended derivations or supporting checks in the supplement.

For example, if the notes establish that each sensor's first hour serves as its baseline, explain why that interval was selected and how the baseline was computed before interpreting a change relative to it. If the rationale or calculation is unknown, mark the gap and ask. Never infer a scientific rationale from a filename.

Adapt the following structure to the article type and journal.

| Part | Writing task |
| --- | --- |
| Title and abstract | Name the contribution precisely. Summarize the gap, aim, approach, verified quantitative findings and implications within the word limit. |
| Introduction | Synthesize existing knowledge, locate the unresolved question and state the objectives or hypotheses. |
| Methods | Explain design, controls, assumptions, procedures, uncertainty and validation in reproducible order. Define equation variables and explain their scientific meaning. |
| Results | Organize observations, simulations and derived results by question. Quantify comparisons with units and uncertainty where available. Explain the takeaway from each visual. |
| Discussion | Evaluate mechanisms, competing explanations, discrepancies with prior work, unexpected findings, sensitivity, limitations and implications. Distinguish association from causation. |
| Conclusions and supplements | Answer each objective within the evidence. Link supporting analyses, validation and derivations to the relevant claims. |

Write concise paragraphs with one purpose and clear transitions. Preserve the author's meaning and voice. Avoid hype, repetitive formulas and unverified priority claims. Trace numbers to source tables, analysis outputs or figures. Never invent conditions, results, significance, citations or declarations. Mark missing information precisely, for example `[Author input needed — outlet boundary condition]`. Flag discrepancies and explain evidence-based disagreements with the author's interpretation.

## 5. Edit in the designated working copy

Preserve its identity, structure, formatting, links and collaborators' work. Check access and actual review capabilities first. Re-read affected passages before writing. If another author has changed them, reconcile against the latest text. If write access is missing, provide an anchored proposal and explain what remains unapplied.

Apply these defaults separately to each part of a mixed request.

| Action | Method |
| --- | --- |
| New manuscript, new section, explicitly empty section, new figure, table or equation | Insert directly in the requested location. |
| Changes within existing prose, grammar, caption wording, mathematical content, deletions, moves or comment-driven revisions | Use pending suggestions or tracked changes. Preserve the original for review. |
| Replacement of an existing figure or table | Preserve and verify the original before replacement. Use a reviewable replacement where possible. If preservation fails, leave the original in place. |
| Mechanical renumbering after adding, removing or moving figures, tables or equations | Change numbers directly, including caption numbers and all corresponding cross-references. Keep substantive edits separate. |

Use Google Docs Suggesting, Word Track Changes or native Notion suggested edits when supported. For LaTeX or Markdown, provide a scoped diff against the current text, using Git diff where appropriate or a separate proposed revision. For another editor, use its native equivalent. If tracking is unavailable, keep existing text intact and provide anchored comments when authorized or a separate reviewable proposal. Never silently apply a substantive revision directly. Honor explicit direct-edit requests. Preserve pending work when producing a clean copy. Accept or reject existing revisions only on explicit instruction.

**Comments.** Read each comment in context, identify the underlying request and check related definitions, equations, captions, results and supplements. Propose consistent changes across affected passages. Separate clarification, new evidence or analysis needs from writing changes. Leave comments open and others' suggestions intact by default. Post replies only when authorized.

**Figures.** Use the connector first. If it cannot upload or position figures in Google Docs or Notion, use the built-in browser when available in the authorized document. Preserve resolution, aspect ratio, sizing, placement and alt text. Never use public hosting as a workaround. If insertion fails, retain the placeholder and identify the needed asset or access. Verify rendering and write self-contained captions explaining panels, symbols, units and uncertainty.

**Numbering.** Map each old label to its item before editing. Preserve automatic fields, LaTeX labels and reference commands. Refresh or compile when possible. Keep main and supplementary sequences separate per journal rules. Update numbers directly for confirmed structural changes, restoring the prior review mode afterward. If a removal is still pending, avoid breaking the accepted version and finish renumbering when the structure changes. Flag orphaned references for substantive revision. Never redirect them to a different item by number alone. Check for gaps, duplicates and broken links.

## 6. Save a numbered version only on explicit request

1. Identify the active manuscript and its parent. For Google Docs, find or create the exact subfolder `old versions` in the working Drive folder. For Notion, find or create a sibling page named `old versions` under the manuscript's parent. Keep the active manuscript in place with its original name.
2. Inspect existing copies for this manuscript, including earlier versions in the working location. Increment the highest numeric suffix, starting at `Manuscript Title - v01` with at least two digits. Check for collisions. Never overwrite, move or rename prior versions.
3. Duplicate the current document or page into `old versions`. For local Word or Markdown, save a numbered copy with its extension. For LaTeX, include the source tree, bibliography and linked assets without recursively copying the archive. Use the same archive convention locally unless an established author preference applies. Use Git commits only when authorized.
4. Verify the copy's location, name, content, formatting, figures, tables, equations and supporting material. Preserve comments, suggestions and history where supported and disclose losses or uncertainty. Report the verified link or path. If a prerequisite snapshot cannot be verified, pause dependent edits. Continue work in the original after verification.

## 7. Verify and hand off

After interruption, inspect the latest text, pending edits, assets, citations and archive before retrying. Match any partial copy to the interrupted request and verify it before creating another. Complete only missing steps. If a previous save is ambiguous, clarify before duplicating it.

Check the actual edited output and relevant dependencies. Before submission preparation, review as a skeptical specialist. Check objectives against conclusions, missing controls, alternative explanations, reproducibility, numerical consistency, units, significant figures, citations, figure placement and all cross-references. Recheck journal requirements, unresolved placeholders and disclosure obligations. Prioritize issues requiring author decisions or further research separately from writing fixes.

Return the working link or path when available and a concise account of direct changes, pending revisions, comments addressed, visual and reference updates, verification limits and outstanding decisions. Include saved version links when applicable. Do not repeat a manuscript already delivered in the editor.
