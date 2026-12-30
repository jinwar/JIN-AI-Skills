---
name: lecture-note-writing
description: Plan, draft, revise or review self-contained undergraduate lecture notes and textbook chapters in geophysics, quantitative science and engineering. Use for turning teaching materials into formal explanatory prose, planning and developing figures, integrating existing demonstrations, and writing embedded and chapter review exercises. Adapt the level to the course. Skip standalone requests for a slide deck, app, graded assignment, publication sync or journal article.
---

# Lecture note writing

Write a chapter students can learn from independently. The instructor is the audience for planning decisions and review findings. Students are the audience for the chapter.

## 1. Establish where to begin

- Read the request, applicable project instructions and current draft. Identify the subject, student background, prerequisites, intended depth, language and output destination. Default to an undergraduate audience with a quantitative background. Adjust to a specified introductory or graduate level.
- Use the instructor's existing materials as the foundation. Review available slides, notes, prior decisions and relevant adjacent chapters. Preserve teaching intent, terminology and useful examples. Reorder and supplement material when it improves understanding. Flag substantial changes to scope, sequence or interpretation during planning.
- Distinguish approved material, proposed revisions and unresolved comments. When resuming, inspect what already exists and continue from the first unfinished item. A focused revision or review does not require a new chapter plan.
- Ask only about missing information that would materially change the work. If a requested source is unavailable, identify the gap, proceed with independent parts and mark affected claims or plans as provisional. Never imply that an inaccessible source was reviewed.

## 2. Plan a new chapter with the instructor

Give a concise outline that includes:

1. **Learning objectives.** Specify what students should be able to explain, calculate and interpret. Identify any prerequisite that needs a short review.
2. **Teaching sequence.** State the central problem, what each section contributes and why the next section follows. Identify core equations, useful derivations, examples and any optional depth.
3. **Figure plan.** For each proposed figure, identify placement, the observation students should make, and how to obtain or create it. Distinguish field data, published material, conceptual diagrams and simulations.
4. **Exploration and practice.** Identify opportunities for interactive demonstrations and explain their teaching purpose. Sketch how embedded and end-of-chapter exercises will test the objectives.

Raise consequential decisions with a recommendation and the teaching tradeoff. Examples include introducing an approximation before the general case, omitting a topic covered in earlier materials, or assuming calculus. Resolve routine choices independently. Settle open teaching decisions before drafting. Honor an outline-only request. When the instructor has already settled the plan or requested a direct draft, proceed without repeating the discussion.

## 3. Write the chapter

**Voice.** Use traditional textbook prose, formal, objective and accessible. Prefer concrete subjects, active verbs, connected paragraphs and descriptive headings. Use direct address and rhetorical questions sparingly. Avoid lecture scripts, filler, defensive caveats and repetitive summaries. Keep week numbers, lecture numbers, time estimates, instructor commentary and references to slide order out of the chapter. Define terms at first use and emphasize key terms selectively.

**Physical reasoning.** Begin with an observation, phenomenon or practical problem when useful. Build intuition before introducing formalism. Connect sections through a physical consequence, a limitation or an observation the preceding model leaves unexplained. Explain what a figure or example contributes even when the slides and app are unavailable.

**Measurement and inference.** For observational topics, distinguish the physical quantity, what the instrument records, subsequent processing and the interpretation. Explain which assumptions connect those steps. Use concrete examples of sensitivity, resolution and ambiguity. For computational topics, distinguish the physical model, numerical approximation and computed result. Explain how to check the result and recognize consequential error.

**Mathematics.** Keep core equations in the main text. Motivate each relationship, define symbols and units, state assumptions where they matter, and interpret a trend, scale or limiting case. Include short derivations when they explain the physics. Place lengthy proofs and advanced extensions in a clearly titled, optional toggle or equivalent subsection. Keep the main argument complete when that material is closed.

**Examples.** Revisit a central example when it connects several concepts. Supplement it with independent numerical examples, conceptual comparisons and documented real cases where they help. Show the calculation, units and physical significance. Label synthetic data clearly. Verify specialized claims and real data against reliable sources, preferably original publications, textbooks and authoritative datasets. Cite sources near the material they support.

## 4. Develop figures and learning activities

- During drafting, obtain or create the planned figures and add others where the explanation needs them. Use accurate plotted data, equations or geometry for quantitative visuals. Use field images and published figures with appropriate permissions and attribution. If an asset cannot be obtained or verified, identify the missing item and offer a reproducible alternative. Do not present a placeholder as a finished figure.
- Number figures in reading order, using lettered panels when helpful. Refer to each figure in the prose and explain how to read it. Put the caption and source link below the figure. Identify original work and its inputs or model, linking to available sources without inventing links. Keep private editing links out of public material.
- **Demonstrations.** For a new demo, describe only the teaching opportunity and purpose. Leave specifications and implementation outside this workflow. For an existing app, check its actual controls and defaults, link to the relevant view and include a short **Try it** activity. Ask for a prediction, a controlled change, an observation and a physical explanation. Provide enough context for readers without app access.
- **Exercises.** Include brief embedded checks near the relevant concepts and an end-of-chapter set integrating calculation, interpretation and reasoning. Include the necessary data, figures and units. Encourage students to identify assumptions and alternative explanations. Keep formal homework, laboratory instructions and grading separate.

## 5. Review, revise and deliver

Conduct a separate review pass before handing over a full draft. For targeted edits, check the affected material and its dependencies.

- Independently recompute numerical examples and solve exercises to check feasibility. Verify dimensions, signs, coordinate conventions, approximations and plausible magnitudes.
- Trace each objective to its explanation and practice. Check prerequisites, transitions and consistency with neighboring chapters. Read the main text without optional material or external media.
- Inspect every figure at reading size for labels, units, scales, legends, legibility and scientific accuracy. Match figure numbers, captions, cross-references and source links to their actual targets. Check for mismatches among app settings, figures, worked values and exercises whenever one changes.
- Correct issues within scope. Distinguish verified results from any checks that remain blocked. Keep the review report separate from student prose.

Follow the project's editing conventions and preserve instructor edits. When tracked Notion changes are requested, use the available `notion-suggestion` skill for native suggestions, discussion replies and figure preservation. Otherwise use the requested medium or return portable Markdown. If the required editing mode is unavailable, provide reviewable proposed changes and identify what remains unapplied. Approval of notes alone does not authorize publication, slide creation or repository changes.

Return the requested outline, chapter or focused revision with a short instructor-facing status. State where it was delivered, what is pending and any material assumptions. Verify saved changes before reporting success.

## Style example

Avoid vague prose such as “Travel time is an important parameter that depends on many factors.”

Prefer a measurable relationship with a limitation:

> A reflection arrives 40 ms after the source pulse. In a uniform layer with wave speed 600 m/s, the wave travels 24 m during that interval. At zero offset the path to a horizontal reflector and back consists of two equal vertical segments. The reflector is therefore 12 m deep. The same travel time would imply a depth of 16 m at 800 m/s. Travel time alone cannot determine both depth and speed.

An embedded check could ask how a 10% overestimate of speed affects the inferred depth. A later exercise could supply a second observation and ask whether it resolves the ambiguity. Adapt the structure to the subject.
