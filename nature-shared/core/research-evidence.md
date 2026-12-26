# Evidence for driving, embodied intelligence and AI

Use the rows that can change the claim. For writing, describe what was actually measured. For review, locate the decisive comparison and identify the smallest change needed to support the claim. Treat an omitted protocol as unknown until the source resolves it.

## Common comparisons

- Identify the experimental unit, population, held-out split and budget. Count repeated frames, rollouts, seeds and task instances separately. For paired comparisons, keep the pairing key, common valid set, invalid counts and uncertainty method. Repeated rollouts of one scene cannot by themselves establish generalization across scenes.
- Match observations, access to privileged state, data, training and test-time compute, retry limits and stopping conditions. Where the budgets differ, report both and qualify what the comparison measures. Track baselines, ablations, selection criteria and exclusions before interpreting a score.
- Report the baseline and comparator in the same units. A decrease from 10% to 8% is 2 percentage points or a 20% relative reduction. Keep event counts, denominators, aggregation weights and direction. A confidence interval spanning zero does not establish equivalence. Distinguish variation among seeds from uncertainty across independent tasks.
- Connect a proposed mechanism to a distinguishing control. If only an end-to-end comparison is available, attribute the result to the evaluated system. Report counterexamples that change the interpretation. Keep formal guarantees within their assumptions.

## Autonomous driving and intelligent transportation

| Claim | Decisive details |
| --- | --- |
| Prediction and planning | Prediction horizon, coordinates, map input, multimodal sample count, oracle selection and failure thresholds. ADE/FDE or a best-of-K score measures prediction under that protocol. Planning needs a decision rule and closed-loop outcomes. |
| Traffic interaction and realism | Road topology, operational design domain, participant roles, history at the decision time, predicted versus recorded futures, causal handover, vehicle dynamics and collision geometry. Distinguish log replay, reactive simulation and real driving. Check whether future ego state leaked into online decisions. |
| Long-tail testing | Definition and calibration population of TTC, PET, DRAC, EVT thresholds, CVaR or other risk measures as applicable. Separate observed support from extrapolation. Check scenario feasibility, independent recording or route splits, duplicate events, baseline search budget and charged simulator steps. |
| Safety improvement | Separate scenario-mining yield, simulated violation rates, collision outcomes and population risk. Explain weighting or exposure if projecting to natural traffic. Compare repair against the frozen policy and a matched training control when attributing gains. Check clean-task retention, intervention policy, progress and efficiency. |

Example. “The search exposed 18 distinct collisions in 50,000 simulation steps, compared with 11 under uniform sampling.” This supports discovery yield under that budget. It does not estimate on-road crash probability.

## Embodied intelligence and robotics

- Specify the embodiment, sensors and calibration, action representation, controller, policy and control rates, observation latency, horizon, reset policy, success tolerance and timeout. Identify privileged training signals that are unavailable at inference.
- For imitation, reinforcement learning and vision-language-action policies, separate demonstrations from evaluation episodes. Clarify which objects, scenes, instructions, tasks, robots and combinations were held out. Test paraphrases and new physical tasks separately.
- Count attempts, retries, human corrections, safety stops and failed resets consistently. Separate first-attempt success, eventual success, intervention-free success and completion time. Report per-task and pooled results when trial counts differ materially.
- Identify simulator, randomization and adaptation data. Distinguish simulator tests, hardware-in-the-loop, adaptation on a target robot and zero-shot physical deployment. State platform and end-to-end observation-to-actuation latency when claiming real-time behavior.

## AI and machine learning

- Identify the task, model/checkpoint, pretraining and fine-tuning data, frozen components, evaluation split and selection procedure. Check overlap by entity, chronology, near-duplicate or benchmark exposure where it matters. Mark unverifiable pretraining overlap explicitly.
- Compare the same evaluator, prompting and decoding, context, tools, retrieval snapshot, number of samples, selection rule and inference budget. Separate pass@1, pass@k, oracle selection and executable policies. For model judges, report the rubric, ordering, calibration and human checks used.
- Separate architecture, data, scale and optimization effects. Check comparable tuning effort, variance across independent runs, leakage through model selection and whether a simpler alternative explains the gain. Describe known failure strata and costs.
- For latency or efficiency claims, specify hardware, batch size, precision, warm-up, throughput versus latency and included pipeline stages. Compare actual measurements with the same boundaries. Parameter count alone cannot establish speed.
