---
name: literature-review
description: >-
  Plan and conduct systematic, scoping or narrative literature reviews and synthesize research across studies. Use for 系统综述、研究现状、综述论文、领域调研 and evidence comparisons in autonomous driving, embodied intelligence, robotics, AI and other disciplines. For a single citation or a BibTeX audit use citation-management.
---

# Literature review

Match the scope to the requested deliverable. A focused related-work section needs a documented comparison with the closest studies. A systematic review also needs reproducible screening, study-level extraction, eligibility decisions and reconciled counts. For an author-supplied corpus, honor any restriction on adding sources and describe its coverage accurately.

## Plan and search

- Define the question, outcome, setting, comparator, dates and evidence types. For systematic work establish eligibility, duplicate/version handling, extraction fields and quality criteria before screening. Record subsequent deviations.
- Use [database strategies](references/database_strategies.md) for an auditable search and [domain queries](../citation-management/references/research-search.md) for driving, robotics or AI. Choose complementary sources that are actually available. When external search is in scope use scholar indexes, proceedings, publisher and database searches supported by the environment. Do not claim a database search that was not performed.
- Check recall against known anchor papers and follow citations backwards and forwards. Seek conflicting findings and comparable negative results. Distinguish archival publications, preprints, technical reports and benchmark pages. Respect access conditions. Identify search dates, database-specific syntax, filters and access gaps when they affect completeness.

## Select and assess

1. Retain source identifiers and query provenance. Reconcile DOI, title, authors, versions and underlying study. Avoid counting a conference paper and a journal extension twice for the same experiment.
2. Record title/abstract screening, full-text eligibility, exclusion reasons and unavailable full texts for a systematic review. Reconcile retrieved records, screened reports and included studies. If applicable use the requested PRISMA guidance. Never infer screening counts from the final bibliography.
3. Extract the task, method, assumptions, dataset, split, evaluation protocol, comparator, effect, uncertainty, cost, scope and evidence location. Mark facts unavailable from abstracts. Use a quality or risk-of-bias assessment appropriate to the design. Assess comparator fairness, leakage, independent replication and outcome selection for engineering studies.
4. For autonomous systems and AI use the relevant [evidence checks](../nature-shared/core/research-evidence.md). Compare like units and budgets. Separate replay from closed-loop simulation, simulation from physical trials, and one-shot from best-of-many evaluation.

## Synthesize and deliver

Organize findings by research question or design trade-off. Explain where evidence converges, where protocol differences could explain disagreement and which gaps remain unresolved. Cite primary work next to each comparison. Report incompatible measures separately. For a requested meta-analysis identify the estimand, dependence, compatible effect sizes, uncertainty, heterogeneity and sensitivity assumptions before pooling. Do not average incomparable leaderboard values.

Use `citation-management` for field checks and claim support. Match the target style using [citation styles](references/citation_styles.md) where useful. A source list, matrix, paragraph or full review may be the deliverable. Adapt the [review template](assets/review_template.md) only when useful. For a requested manuscript use `scientific-writing` for argument structure. Use diagrams when requested or needed to convey verified screening or synthesis results. Use `nature-figure` for appropriate figure work. No external image service is required.

## Optional local tools

Resolve paths from this skill. Work on copies of exports and keep original results for audit.

- `python scripts/search_databases.py results.json --deduplicate --output candidates.json` processes an existing JSON array. It does not search remotely. Review its DOI and title matches before excluding records.
- `python scripts/verify_citations.py review.md --report doi-review.json` sends extracted DOI identifiers to Crossref via the sibling `citation-management` scripts. This retrieves candidate metadata. Verify source identity, version and claim support separately. Use the BibTeX validator for field-level comparison. Skip online lookups for local-only work.
- For a requested PDF use `python scripts/generate_pdf.py --check-deps` to inspect Pandoc and XeLaTeX availability. `python scripts/generate_pdf.py review.md review.pdf --citation-style path/to/style.csl` can use a same-stem bibliography. Verify rendering and citations before delivery.
