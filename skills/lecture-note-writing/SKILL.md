---
name: lecture-note-writing
description: Plan, draft, revise or review self-contained undergraduate lecture notes and textbook chapters in geophysics, quantitative science and engineering. Use for turning teaching materials into formal explanatory prose, planning and developing figures, integrating existing demonstrations, and writing embedded and chapter review exercises. Introduce each new topic and explain how it follows from the last. Use numbers where they serve a teaching purpose. Keep governing equations visible and put mathematical derivations in optional toggles by default. Adapt the level to the course. Skip standalone requests for a slide deck, app, graded assignment, publication sync or journal article.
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
2. **Teaching sequence.** State the central problem, what each section contributes and why the next section follows. For each major topic, sketch what students already know, the question that now arises and the idea that will answer it. If a connection is missing, supply the prerequisite or reconsider the order. Identify the governing equations students will use, examples that show their consequences and derivations to place in optional toggles.
3. **Figure plan.** For each proposed figure, identify placement, the observation students should make, and how to obtain or create it. Distinguish field data, published material, conceptual diagrams and simulations.
4. **Exploration and practice.** Identify opportunities for interactive demonstrations and explain their teaching purpose. Sketch how embedded and end-of-chapter exercises will test the objectives.

Raise consequential decisions with a recommendation and the teaching tradeoff. Examples include introducing an approximation before the general case, omitting a topic covered in earlier materials, or assuming calculus. Resolve routine choices independently. Settle open teaching decisions before drafting. Honor an outline-only request. When the instructor has already settled the plan or requested a direct draft, proceed without repeating the discussion.

## 3. Write the chapter

**Voice.** Write as a professor explaining a subject to undergraduates. Keep the prose precise, friendly and professional. Prefer familiar physical descriptions when they carry the same meaning as specialist terms. Use conditional reasoning to explain cause and effect. Reserve commands for activities and use direct address and rhetorical questions sparingly. Avoid lecture scripts, filler, defensive caveats and repetitive summaries. Keep week numbers, lecture numbers, time estimates, instructor commentary and references to slide order out of the chapter. Emphasize key terms selectively. Consult the [before-and-after examples](references/writing-examples.md) when drafting or revising openings, transitions, definitions, figures and derivations.

**Chapter opening.** Start with the physical problem, why it matters and what students can observe or measure. For a new method, briefly identify what it does and how to recognize a representative result. Use only the background needed to understand the question. Introduce an app where students can use it to explore a specific concept. Keep app inventories out of the introduction.

**Section numbering.** Number all section and subsection headings in reading order using the chapter hierarchy. For example, the third subsection under section 1.2 is 1.2.3. After 1.2.3, the first subsection of 1.3 is 1.3.1. Preserve the established chapter prefix and heading levels. For a standalone chapter with no assigned number, start with 1, 1.1 and 1.1.1 as the headings deepen. Include exercises and further reading at their own heading levels. Keep the page title, ordinary derivation toggles, figure and table labels, and exercise items outside the section sequence. Use a single space after the number and no trailing period. If the destination numbers headings automatically, use that feature once.

**Section and subsection openings.** Even when drafting directly from an approved outline, write a short introductory paragraph under every major teaching heading, including a parent heading followed by several subheadings. Give each subsection introducing a new idea its own lead-in. Start from a familiar observation or result, name the new concept in plain language and explain what it helps students understand or measure. One or two sentences can do this for a narrow topic. Keep an existing opening that already does this work. Place the explanation before the first subtype, instrument, formula, figure, table or activity. Keep introductions and transitions qualitative by default. Make the concept understandable to someone entering here, without relying on a particular experiment or a parameter from an earlier section.

**From the general idea to its parts.** Before presenting several examples, methods or principles, explain their common purpose and the distinction that organizes them. For example, before comparing seismic sources, explain what generates the waves and why control over timing matters. For two complementary principles, identify the shared problem and what each predicts. Then develop each in turn. Place comparison tables after the concepts they summarize.

**Teaching sequence.** A useful order is physical motivation, definition, physical explanation, governing equation, interpretation or limiting case, numerical or visual example, then optional derivation. Adapt the order to the topic. Define each new quantity in physical terms before giving its symbol, measurement convention or calculation. State the reference direction, level or origin when it affects interpretation.

**Transitions between ideas.** At each change of topic, including within a section, carry a specific observation, quantity or question forward. Explain why the next idea helps. Put the connection at the end of the previous paragraph or in the new opening. One passage can serve both purposes. Choose the relationship that fits.

- When a prediction falls short, describe the observation it leaves unexplained and introduce a mechanism that could account for it.
- When two ideas complement each other, show what the second perspective adds. Avoid inventing a failure of the first idea.
- When moving from a physical process to a measurement, identify what reaches the instrument and what it records. When changing representations, trace the same feature in both and explain what becomes easier to see.

Omit announcements such as “Now that we have covered X, let us turn to Y.” After a figure, activity or optional derivation, resume from the finding students need. The connection must remain visible even if they skip that material.

**Measurement and inference.** For observational topics, distinguish the physical quantity, what the instrument records, subsequent processing and the interpretation. Explain which assumptions connect those steps. Use concrete examples of sensitivity, resolution and ambiguity. For computational topics, distinguish the physical model, numerical approximation and computed result. Explain how to check the result and recognize consequential error.

**Mathematics in the main text.** Introduce the physical relationship before writing its equation. Keep the governing equation, symbols, units, essential assumptions, physical interpretation and simple worked calculations visible. Show how a change in one quantity affects another or explain a limiting case. A numerical substitution applies a result and belongs in the main text.

**Mathematical derivations go in optional, collapsed toggles by default, even when short.** Place the toggle after the result and its physical meaning. Give it a descriptive question as a title. Inside, state the starting principle, show the steps including any calculus or intermediate algebra, and connect the result back to the main text. Group proofs, advanced extensions and secondary qualifications there when useful. Use a native Notion toggle, or a supported collapsible section such as HTML `<details>` with `<summary>` in Markdown. If the destination cannot collapse content, use a clearly marked optional subsection after the explanation. Follow an explicit request for an inline derivation. Never hide a condition needed to apply the equation correctly.

**Examples.** Reuse a case only when the connection helps explain the new idea. Carry the observation forward and leave behind incidental settings. A different example or a simple physical description may work better. Distinguish synthetic inputs from field observations. Verify specialized claims and real data using reliable sources, preferably original publications, textbooks and authoritative datasets. Cite sources near the material they support.

**Choosing numerical detail.** First explain the physical relationship in words. Include a value only when it builds intuition about scale, supports a comparison or calculation, helps interpret a figure or reproduce an activity, or supplies data for an exercise. Introduce it where students use it.

- In an opening, keep a number only if the question itself depends on it. Describing what the instrument detects rarely requires its model, location or settings.
- In a conceptual explanation, describe the direction of change and its cause. For a sense of scale, prefer a rounded value, order of magnitude or supported range with units and relevant conditions. Never infer a typical range from a single case.
- In a worked example, state the assumptions, show the calculation and explain what the result means. Keep enough precision to distinguish the effects being compared. Round at the end.
- In figures and activities, retain the settings required to locate a trace or reproduce the observation. In exercises, give the inputs needed to solve the problem. Avoid repeating those values throughout the prose.

## 4. Develop figures and learning activities

- Anticipate where students would have to imagine geometry, motion or deformation. Provide a diagram at first use when it clarifies the explanation. Include the reference frame, direction arrows or undeformed state needed to read it. During drafting, obtain or create the planned figures and add others where the explanation needs them. Use accurate plotted data, equations or geometry for quantitative visuals. Use field images and published figures with appropriate permissions and attribution. If an asset cannot be obtained or verified, identify the missing item and offer a reproducible alternative. Do not present a placeholder as a finished figure.
- Number figures in reading order, using lettered panels when helpful. Refer to each figure in the prose and explain how to read it. Put the caption and source link below the figure. Identify original work and its inputs or model, linking to available sources without inventing links. Keep private editing links out of public material.
- When plots, diagrams or app views represent the same quantity, point or event, use consistent colors, markers, symbols and labels. Align shared axes where practical. Explain the correspondence in words so it survives grayscale printing. Flag any mismatch with an existing app outside the requested editing scope.
- **Demonstrations.** For a new demo, describe only the teaching opportunity and purpose. Leave specifications and implementation outside this workflow. For an existing app, check its actual controls and defaults, link to the relevant view and include a short **Try it** activity. Ask for a prediction, a controlled change, an observation and a physical explanation. Provide enough context for readers without app access.
- **Exercises.** Include brief embedded checks near the relevant concepts and an end-of-chapter set integrating calculation, interpretation and reasoning. Include the necessary data, figures and units. Encourage students to identify assumptions and alternative explanations. Keep formal homework, laboratory instructions and grading separate.

## 5. Review, revise and deliver

Conduct a separate review pass before handing over a full draft. For targeted edits, check the affected material and its dependencies.

- **Check the heading outline.** After inserting, moving or removing a section, verify parent prefixes, consecutive siblings, restarts at 1 and references to renamed sections. Replace stale prefixes without duplicating them. A second pass should leave correct numbering unchanged.
- **Review unnecessary detail.** Read every number and case-specific detail in context. What can students now understand, compare, calculate or find? If removing it changes nothing, cut it. If it matters later, move it there. Could students mistake an example for a general property? Label the conditions. Would a rough scale do the job better? Round or use a supported range. Reread openings for the general concept and confirm that examples still work after trimming.
- Independently recompute numerical examples and solve exercises to check feasibility. Verify dimensions, signs, coordinate conventions, approximations and plausible magnitudes.
- Trace each objective to its explanation and practice. Check prerequisites and consistency with neighboring chapters.
- **Check openings separately.** Read just the teaching headings and the first paragraph under each. Look for consecutive headings without prose, an unexplained list, a first example presented as the definition, or a jump straight into a technique. Can a student say what the topic is and why it matters before meeting its details? Supply the missing explanation wherever the answer is unclear.
- **Check transitions separately.** Hide the headings. Read the last sentence of one topic and the opening of the next. Name the specific connection. Repeat at shifts inside long sections and after figures, activities and toggles. If only the heading explains the change, or the linking sentence could fit any two topics, rewrite it. Check both sides of focused edits, preserving good instructor prose and flagging any gaps outside scope. In review-only work, show the gap and propose the connecting words.
- Read each section as a first-time student, with all toggles closed and no external media. Check that the answer to each question below is yes. Revise any gaps before delivery.
  1. Has each concept been introduced before use, including its broader category?
  2. Is it clear why each paragraph follows the last?
  3. Do students know what problem an equation solves before seeing it?
  4. Can they picture the geometry or motion, with a figure wherever needed?
  5. Where scale matters, can they judge a realistic magnitude and identify its units?
  6. Can they follow the argument and solve core exercises with all derivations closed?
  7. Does the explanation sound like a professor teaching students in accessible language?
- After a revision, trace each changed object, term, number or assumption through the opening question, later prose, captions, figures, app settings and exercises. Remove references left over from the old example. Preserve unrelated instructor edits.
- Inspect every figure at reading size for labels, units, scales, legends, legibility and scientific accuracy. Match figure numbers, captions, cross-references and source links to their actual targets. Check for mismatches among app settings, figures, worked values and exercises whenever one changes.
- Correct issues within scope. Distinguish verified results from any checks that remain blocked. Keep the review report separate from student prose.

Follow the project's editing conventions and preserve instructor edits. In an authorized Notion edit, add or correct section numbers directly by default, including matching numeric section references. Keep these changes separate from wording edits. Preserve heading text, levels, comments and pending suggestions. Respect review-only requests and explicit instructions to track numbering. When tracked Notion changes are requested for other edits, use the available `notion-suggestion` skill for native suggestions, discussion replies and figure preservation. Otherwise use the requested medium or return portable Markdown. If the required editing mode is unavailable, provide reviewable proposed changes and identify what remains unapplied. Approval of notes alone does not authorize publication, slide creation or repository changes.

Return the requested outline, chapter or focused revision with a short instructor-facing status. State where it was delivered, what is pending and any material assumptions. Verify saved changes before reporting success.

## Style example

A short worked example can establish a measurable relationship and its limitation.

> A reflection arrives 40 ms after the source pulse. In a uniform layer with wave speed 600 m/s, the wave travels 24 m during that interval. At zero offset the path to a horizontal reflector and back consists of two equal vertical segments. The reflector is therefore 12 m deep. The same travel time would imply a depth of 16 m at 800 m/s. Travel time alone cannot determine both depth and speed.

An embedded check could ask how a 10% overestimate of speed affects the inferred depth. A later exercise could supply a second observation and ask whether it resolves the ambiguity. Adapt the structure to the subject.
