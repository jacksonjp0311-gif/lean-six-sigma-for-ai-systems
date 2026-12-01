# Reproducibility and prospective research protocol | v0.1.0

## Current release scope

This release is a methodological paper, with computationally reproduced synthetic examples and a documentary audit of supplied sources. It is not a completed confirmatory experiment of Lean Six Sigma for AI. No confirmatory registration is retroactively claimed.

## Local reproduction

1. Verify MANIFEST.json with scripts/verify_package.py before altering files.
2. Record interpreter, dependencies, host, locale and fonts. The preparation versions are in results/validation_receipt.json and results/synthetic_results.json.
3. Run scripts/reproduce.py. Assertions check the capability example, chart limits, denominator arithmetic, zero-failure bound inversion, paired interval, cost identity, squared-loss decomposition, correlated-mean variance and EWMA variance.
4. Compare numerical outputs using the tolerances in code. Rendering byte equality is not claimed.
5. Run scripts/build_pdf.py; adapt Windows font paths on another platform. Inspect rendered pages. Equations are image-rendered in the PDF and remain editable LaTeX in Markdown; PDF text extraction alone does not recover them fully.
6. The raw scripts and figures are included so another reviewer can implement a separate numerical recount. Reusing the same code is reproduction, not independent implementation.

## Proposed application protocol

The following is a template; an application must freeze concrete values before data collection.

| Field | Required declaration |
|---|---|
| Intended use | Users, eligible tasks, deployment conditions, excluded uses, consequences |
| CTQ | Requirement ID, measurement, eligibility, defect rule, severity, target |
| Unit | Request, session, mission or workstream; hierarchy and independent clusters |
| Baseline | Code/model/prompt/tool/memory/judge versions and immutable hashes |
| Measurement | Frozen output panel, raters, duplicate ratings, reference labels, bias tolerances |
| Monitoring | Baseline epoch, statistic, variance model, limits, false alarms, reaction owner |
| Intervention | Factors, levels, blocking, randomization, carryover and interference assumptions |
| Estimand | Population, effect direction, minimum useful gain, noninferiority margins |
| Sampling | Sample plan and power/precision based on independent pilot variance |
| Inference | Paired or cluster method, interval construction, multiplicity and sequential policy |
| Costs | Setup, acquisition, verification, storage, retrieval, maintenance, execution, failures |
| Missingness | Timeouts, aborted runs, unavailable platforms, abstentions, censoring bounds |
| Decision | Explicit conjunction of gates; fail and unresolved prevent that release claim |
| Review | Independent owner, shared-code disclosure, raw recount, signed scoped findings |
| Release | Canary, rollback, incident routing, limits, evidence link and responsible human |

Use factorial or blocked designs when interactions matter; for example retrieval depth and review depth can jointly change accuracy and cost. Randomize execution order and block hardware/load regimes. Observational failure clusters generate causal hypotheses but do not alone identify intervention effects. Change one factor when diagnosis calls for isolation; do not assume that one-factor tuning identifies interactions.

## Next research stages

**v0.2 measurement pilot:** choose one intended use; freeze CTQs; measure judge repeatability, cross-rater variation, reference bias and telemetry boundaries. Report invalid measures as failures rather than silently replacing them after seeing candidate effects.

**v0.3 monitoring qualification:** fit baseline charts on training epochs and evaluate false alarms and detection on held-out sessions and controlled injected shifts. Declare task-mix adjustment and dependence modeling. Block claims if calibration fails.

**v0.4 controlled intervention:** preregister a candidate experiment with paired task sequences, complete costs, frozen acceptance rules and a sealed final holdout. Have an independent reviewer recount results and inspect exclusions.

**v1.0 framework evaluation:** compare the protocol with a competent evaluation baseline on randomized workstreams, at matched total budgets, using escaped defects and lifecycle utility. The workstream is the randomization and analysis cluster; thousands of requests within a few workstreams do not create thousands of independent treatment assignments.

These are proposed stages, not results. Versions advance only when their stated evidence is recorded, including failed or inconclusive outcomes. The framework can remain useful as documentation even if its claimed practical benefit fails a prospective study; those are different claims.

## Release review status

Internal drafting and arithmetic/identity review: completed as described in the receipt. External independent statistical review: NOT PERFORMED. Repository training and release replication: NOT PERFORMED. New real-world utility validation: NOT PERFORMED.
