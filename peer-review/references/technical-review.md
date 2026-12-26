# Technical review for autonomous systems and AI

Select the questions that could change the manuscript's conclusion. Read [research evidence](../../nature-shared/core/research-evidence.md) for evaluation units, comparisons and attribution. Keep the review grounded in the actual method and reported experiment.

## Fit and novelty

- For T-IV, T-ITS, TR-C or transportation audiences, ask which operational condition changes the driving decision, how closely the evaluation represents it and whether reported safety outcomes use the right exposure.
- For T-RO, RA-L, ICRA, IROS, RSS and CoRL, identify the sensing and control loop, constraints and physical evidence. A simulation study can establish a simulation claim. Require hardware evidence when the central claim depends on physical transfer.
- For AI, ML and vision venues, isolate what changes in the objective, architecture, data or evaluation. Compare under matched resources and check which prior capabilities are inherited. For multimodal policies, test whether shortcuts in instructions, demonstrations or evaluation can account for performance.
- For Chinese and English manuscripts check whether translated task names, metrics, assumptions and scope agree. Only assess template and citation-style compliance against applicable instructions.
- Trace the closest prior mechanism, its limitation and the distinguishing prediction. A similar component alone cannot settle novelty. Do not request a literature catalogue or a universal win across benchmarks.

## Evidence tests

| Example claim | Check | Proportionate resolution |
| --- | --- | --- |
| A generator finds more rare failures | Were equivalent simulation steps, resets, invalid cases and duplicate events counted? Are rare thresholds calibrated independently from evaluation? | Reconcile exposure and distinct failures from existing counts. Restrict the result to discovery under the tested budget if prevalence is unknown. |
| A controller is causal | Which time indices enter features, labels, rollout, handover and decision? Can logged future ego states affect online selection? | Trace one decision through the equations or implementation. Distinguish training targets and offline scoring from actual future leakage. |
| A policy transfers to novel environments | What was held out across demonstrations, validation and evaluation? Were new tasks, layouts, objects, robot hardware and linguistic variants separated? | Specify the held-out axis and per-axis results. Do not infer robot transfer from unseen object instances. |
| A VLA policy completes more tasks | Does one arm receive retries, privileged observations, a stronger controller or human resets? Are failures censored? | Compare first attempts and equal-budget trials using the same reset rules. If unmatched, limit attribution to the complete systems. |
| An objective improves a model | Did the pretraining corpus, parameter count, tuning trials, prompt, decoding budget, evaluator or data split change at the same time? | Use an existing matched control, or qualify the mechanism claim when the factors remain entangled. |
| A system runs in real time | Does the quoted interval cover observation, perception, inference, planning and actuation on the actual platform? | Compare the measured path with the control period, including slow cases if available. Distinguish model latency from closed-loop latency. |

## Evidence before escalation

When a number appears contradictory, recover its unit, rounding, subset, weighting and paired denominator. Show the arithmetic if a contradiction persists. A table that pools tasks and a figure averaging per-task percentages can both be correct. Ask for clarification when aggregation remains unknown.

For a safety claim distinguish test performance, demonstrated failure modes and formal guarantees. Check the stated operating domain, assumptions, intervention strategy, evidence of progress and preservation of nominal performance. Treat claimed accident reduction or deployment readiness according to the evidence required by that claim.

A recommendation should follow the findings. Explain what evidence would reverse a blocking assessment. Keep the technical review distinct from author-side rebuttal writing.
