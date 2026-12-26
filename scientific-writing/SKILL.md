---
name: scientific-writing
description: >-
  Draft or restructure Chinese and English scientific manuscripts, LaTeX sections, abstracts and first-submission materials from evidence. Use for 论文写作、论证重构、实验叙事、首次投稿, especially autonomous driving, embodied intelligence, robotics and AI. Covers IEEE, transportation, robotics, ML and Nature venues.
---

# Scientific writing

Write in the requested manuscript language and format. Reuse the target document's terminology, notation, citation keys and approved text. A Chinese conversation can accompany an English manuscript. Resolve paths from this skill folder unless a fragment supplies an explicit relative path.

## Decide what the user needs

- New prose, argument reconstruction, a draft based on figures, or restructuring Results belongs here. For a local edit, keep unaffected text and verify dependent numbers and claims.
- For language-only polishing, translation or LaTeX layout, use `nature-polishing`. For systematic evidence synthesis use `literature-review`. For focused source matching or BibTeX verification use `citation-management`.
- Initial submission belongs here. After a decision, use `nature-response` for letters, rebuttals and marked revisions. Use `peer-review` for a referee assessment. Do not silently turn drafting into any of those deliverables.

## Load only the relevant guidance

Read [manifest.yaml](manifest.yaml) and its `always_load` items for a new assignment. Reuse them on follow-ups. Infer the task, paper type, requested sections, output language and target venue from the request and supplied draft. Apply matching fragments from the manifest. Do not load every example or announce internal classifications.

1. For `manuscript`, select research, algorithmic, methods, hypothesis or review and the requested section(s). Skip section selection for a free-standing sentence. For `submission-package`, use the task fragment and [submission guide](references/submission-package.md). Only prepare the requested items. Confirm stage-specific requirements before treating a missing item as blocking.
2. Use `zh` for a Chinese manuscript, `zh-to-en` for English prose from Chinese notes and `en` for English drafting. Follow the target manuscript when the user has not specified a language. For bilingual work, keep notation, numbers, scope and citations aligned in both versions.
3. For transportation, robotics, embodied AI, machine learning or a Chinese venue use [venue guidance](static/fragments/journal/engineering.md). For Nature, Nature Communications, Nature Machine Intelligence or another Nature Portfolio title, select the matching journal fragment. Otherwise use `generic`. Domain evidence applies across venues.
4. For claims about driving, embodied systems or AI, read the relevant sections of [research evidence](../nature-shared/core/research-evidence.md). For Nature-family sections load the matching abstract, introduction or Results/Discussion guidance listed in the manifest. Use its shared Discussion guide across venues. Treat examples as patterns and check current official instructions for exact submission requirements.

## Build the argument

Start from the problem's consequence, the specific unresolved gap, the proposed mechanism and the evidence that distinguishes it. Use one sentence internally to connect the main contribution to a comparison and its scope. For substantial drafts plan paragraph roles and figure or table support. Deliver the requested draft without an extra outline approval step unless requested.

- **Title, abstract and introduction.** Name the task and contribution early. Give the decisive quantitative comparison with its setting where available. Explain what changed for the intended reader. Scope novelty to the literature actually checked.
- **Related work.** Group prior approaches by the technical question, assumptions or missing capability. Cite original methods, datasets, simulators and benchmarks. Tie each material contrast to a verified source. Mark missing support without inventing keys.
- **Methods.** Define observations, states, actions, timing, objective, constraints and inference-time information. For each non-obvious design choice explain its purpose and how the output enters the next step. Include equations or pseudocode when they clarify implementation. Match notation and assumptions to the supplied code or derivation.
- **Experiments and Results.** Allocate evidence using [main-text discipline](../nature-shared/core/main-text-discipline.md). Give the comparison, units, denominators and uncertainty within the task's scope. Keep adverse findings that change the interpretation. Check the independent unit and any matched design. Distinguish measured effects from inferred mechanisms.
- **Discussion and conclusion.** State what the results establish, where the explanation remains uncertain and which condition limits transfer. State a contribution at its demonstrated level. For defensive or repetitive writing, apply [anti-defensive writing](../anti-defensive-writing/SKILL.md) to the relevant passages.

## Finish at the requested scale

Deliver manuscript-ready prose or the edited source. Preserve LaTeX labels, macros, equations and references. When editing a buildable project, check affected cross-references and compile where possible. Resolve material discrepancies against supplied evidence. If unresolved, flag the precise fact or leave a clearly marked placeholder and complete independent text. Keep planning notes outside the manuscript.

Use the manifest for section examples, reporting guidelines and professional report templates. For full drafts, reconcile numbers and scope across title, abstract, text, tables, figures and conclusion. Include an evidence map or revision audit when requested or needed to explain a substantive change.
