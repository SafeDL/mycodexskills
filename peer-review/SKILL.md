---
name: peer-review
description: >-
  Review papers, excerpts, figures or experimental designs for novelty, validity, reproducibility and evidence. Use for 技术审查、投稿前自审、模拟审稿 in autonomous driving, embodied intelligence, robotics, AI and general science. Supports targeted checks, single reports and independent panels.
---

# Peer review

Review the claims the supplied evidence can establish. Follow the requested language, scope and venue. Drafting author replies or revision letters belongs to `nature-response`. Give a review judgment, never an invented editorial decision.

## Choose the scope

| User intent | Action and output |
| --- | --- |
| Check a specific formula, table, paragraph or concern | **Focused**. Answer that question directly. Show the evidence or calculation, its impact and the smallest adequate correction. No full review template. |
| Review a paper, submission or substantial section | **Technical**. Default to one report. State what was assessable, the contribution, supported strengths, prioritized concerns and a bounded recommendation. Use the requested journal or conference criteria. |
| Explicitly asks for independent reviewers, multiple reports, or a panel | **Panel**. Use the requested number, otherwise three. Follow the isolation procedure below. An individual reviewer assigned to this panel writes only their own report. |

A Nature target selects criteria, not the number of reviewers. A request for several perspectives can be met in one report unless separate reports were requested. Use [manifest.yaml](manifest.yaml) for conditional references. Load only relevant files.

## Review the claim

1. Locate the central claim, setting, experimental unit, comparator, outcomes and scope of generalization. Mark unavailable information as unassessable. Do not invent experiments, controls, prior art, author motives, numerical results or locations. For a partial manuscript, distinguish material outside the excerpt from a demonstrated omission.
2. For driving, robotics, embodied intelligence or AI, apply the relevant [evidence checks](../nature-shared/core/research-evidence.md). Read [technical review](references/technical-review.md) for domain-specific questions, comparisons and venue fit. For other domains select relevant [domain checks](references/domain-specific-review-gates.md). Use the supplied rubric when provided. Only for flagship Nature or an explicit Nature-style assessment, use [source basis](references/source-basis.md), [criteria](<references/editorial criteria and processes.md>) and [review axes](references/review-axes.md).
3. Compare the proposed advance to the closest method or control actually documented. Assess data separation, plausible alternatives, reproducibility, budget fairness and whether the evidence distinguishes the proposed mechanism. Check study-specific [reporting standards](references/reporting_standards.md) when applicable. Use [common issues](references/common_issues.md) for deeper diagnosis. Search or check citations through `citation-management` when a literature comparison requires verification. Keep supplied facts separate from external evidence.
4. Recompute feasible arithmetic and check ordering, intervals, metrics, paired denominators and caption claims. Use [consistency checks](../nature-shared/core/consistency-sweep.md) for cross-document drift or `nature-statistics` for a dedicated statistical audit. In a panel, reserve the separate editorial audit for after the independent reports. Never turn a manuscript review into a new experiment without a request.
5. For substantial reviews use [technical coverage](references/technical-concern-taxonomy.md) to catch omissions. Apply the target venue's criteria. A checklist item alone does not establish a defect.

## Make each finding actionable

Give each substantive finding a stable ID, the disputed claim (`claim_pointer`), its source (`evidence_pointer`), the consequence and a resolution test. Quote an equation or table row when no page is available. Use supplied labels or say the location is unknown.

- **Major Concerns** affect validity, attribution, novelty, generalization or reproducibility. Mark `Blocking Yes` only if the central case cannot stand as written and explain why. Otherwise mark `Blocking No`. A narrower claim or reanalysis of existing evidence may resolve the concern.
- **Minor Comments** cover localized improvements in presentation or reporting. Minor Comments are never blocking. Do not impose a concern quota.
- Prioritize confirmed issues over questions. Distinguish inconsistency, ambiguity and missing evidence. Request an experiment only when a specific comparison is essential and the provided evidence cannot settle it.
- Avoid em dashes, en dashes, and colons as habitual sentence connectors. Do not use dash punctuation or colons to dramatize criticism. Preserve exact identifiers, source quotations and formulas.

## Independent panel only

Use [reviewer workflow](references/reviewer-workflow.md), [role boundaries](references/role-boundaries.md) and [panel format](references/report-structure.md). Agree on a common immutable packet of sources, rubric and scope. Choose emphasis briefs in advance. Never supply an interpretation, a suspected issue or a shared concern ledger.

Run each reviewer in a genuinely separate context when supported and authorized. Do not let one reviewer read or anticipate another report. If isolation is unavailable, disclose that limit and offer a single assessment or clearly labelled non-independent perspectives. Do not claim mutual blindness within a shared context.

Freeze each individual report before comparing findings. Run the [forensic consistency audit](references/forensic-consistency-audit.md) separately after freezing. Distinguish a confirmed internal error from an aggregation ambiguity, provenance gap or suspected duplication. Never feed audit findings back into reviewer contexts or rewrite individual reports to vary their conclusions.

Write the synthesis last, not shown to reviewers. Identify consensus only for issues independently raised by at least two reviewers. Preserve consequential dissent and separate editorial audit findings. Apply the [panel QA checklist](references/qa-checklist.md) before delivery.
