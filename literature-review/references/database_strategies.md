# Designing an auditable literature search

## Define coverage

For engineering and AI, specify task, environment, method, comparator, outcome and evaluation protocol. Distinguish questions about methods from those about deployment effects. For other fields choose the appropriate framework, such as a population, intervention, comparator and outcome for a clinical question.

Choose complementary sources that address the scope. Record omissions and coverage limits. A web index, a publisher record and an author's manuscript can describe the same work.

| Question | Sources to consider | Common gap |
| --- | --- | --- |
| Traffic and transportation | IEEE Xplore, TRID, TR journals, Web of Science, Scopus, Chinese transportation journals | A query for crashes can miss surrogate risk, traffic conflict and falsification work |
| Embodied intelligence and robotics | ICRA, IROS, RSS, CoRL, T-RO, RA-L, robot learning proceedings and dataset publications | Model names change over time. Search both manipulation or navigation tasks and policy families |
| AI, ML and vision | PMLR, OpenReview, CVF, NeurIPS, ACM Digital Library, arXiv | A preprint and proceedings paper may use different titles or evaluation sets |
| Cross-disciplinary or Chinese research | OpenAlex, Semantic Scholar, Google Scholar, CNKI, Wanfang, institutional repositories | Translated titles and author order can hide duplicate records |
| Human factors and health | PubMed, domain indexes and relevant evidence registries | Study design and population terms can exclude relevant observational work |

## Build the strategy

1. Start with a small set of known relevant studies and contrasting approaches. Build synonym groups in the languages required by the scope. Combine alternatives within groups and intersect concepts across groups. Translate syntax for the database actually searched.
2. Pilot a broad query. Inspect missed anchor papers before narrowing. For example, compare `("scenario generation" OR falsification) AND ("autonomous driving" OR "automated vehicles")` with a separate search for rare-event simulation. An independent query for negative results can expose failure modes missed by performance terms.
3. Follow cited work for original definitions and later papers for refinements or contradictory evidence. Record discovery source, query, search date, filters, result count, export identifier and access limits. Never substitute citation counts or venue prestige for methodological appraisal.
4. Retain identifiers from all exports. Normalize DOI prefixes and distinguish preprint identifiers from publication identifiers. Match title, author, year and dataset as candidate signals only. Preserve publication histories. Record whether overlapping reports describe the same subjects, episodes or benchmark runs.
5. Apply explicit inclusion criteria at title/abstract and full-text stages. Track unavailable reports separately. Record one principal reason for each full-text exclusion and reviewer disagreements when applicable. Report the screening procedure actually performed.

## Extract and reconcile

For each included study record the original source and version, evidence location, experimental unit, population and split, comparator, evaluation budget, endpoints, result and uncertainty, failure modes, risk of bias and reproducibility materials. Retain individual study results even when aggregation is inappropriate.

For a systematic review reconcile counts at each stage. Deduplicated records equal retrieved records less confirmed duplicates and any other recorded pre-screen removals. Reconcile the reports sought with those retrieved and unavailable. Reconcile assessed reports with excluded and included reports. Count unique studies separately when several reports describe one study. Use confirmed counts for flow diagrams. If the search is incomplete, state the missing coverage directly.
