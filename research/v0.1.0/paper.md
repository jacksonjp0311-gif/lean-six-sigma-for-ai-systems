# LEAN SIX SIGMA FOR AI SYSTEMS
## Statistical Process Control, Reliability, and Evidence-Gated Improvement

**James Paul Jackson**  
Independent researcher  
**Version 0.1.0 | November 30, 2026 | Research white paper**  
Status: methodological synthesis and documentary case-study audit; not externally peer reviewed.

### Abstract

Artificial intelligence systems can produce repeatable outputs, improve benchmark scores, and pass software tests while failing the requirements of their intended use. This paper translates established Lean Six Sigma methods into an explicit quality-assurance framework for AI systems. The central distinction is between statistical stability, specification conformance, comparative improvement, and operational utility. These are separate claims requiring separate evidence. The framework combines critical-to-quality requirements, measurement-system analysis, statistical process control, appropriately qualified capability analysis, paired experimentation, lifecycle cost accounting, and evidence-gated release decisions. Mathematical definitions are accompanied by assumptions, counterexamples, and executable synthetic examples. Four author-associated research projects illustrate complementary boundaries: negative learning amortization despite functional reuse; observation and bounded feedback without established causal benefit; successful scoped software qualification without economic validation; and reproducible diagnostic failure without localization of its mechanism. Repository results are identified as source-reported rather than newly replicated here. The contribution is an AI-specific synthesis of established methods, not a new statistical theory or a validated universal development standard. A prospective evaluation protocol specifies how its practical value could be tested and falsified.

**Keywords:** Lean Six Sigma; AI evaluation; statistical process control; measurement validity; process capability; reliability; reproducibility; lifecycle cost.

## 1. Introduction

An AI service is an operational process: requests enter, models and tools transform information, reviewers may intervene, and outcomes reach users. Quality therefore concerns the entire workflow, including its failures, waiting time, rework, maintenance, and consequences. A model's benchmark score is one observation about this process, not a sufficient definition of quality.

This paper develops James Paul Jackson's *Lean Six Sigma Agent Operations* foundation [J0]. That document joins specifications, measurement, process monitoring, controlled interventions, approved baseline state, and evidence-gated promotion. The present paper retains those principles while qualifying statistical interpretations and separating governance rules from mathematical results. The original foundation remains unchanged. The new title and version identify a distinct scholarly development, not a replacement of its historical version.

Four questions organize the argument. **Stability:** is the monitored behavior compatible with a specified baseline process? **Conformance:** does it satisfy declared requirements? **Improvement:** does a candidate outperform an appropriate reference by a practically meaningful amount? **Utility:** is the result beneficial in its intended context after lifecycle costs and adverse outcomes are considered? None of these questions can be answered solely by answering another.

A stable process may consistently miss its target. A statistically detectable gain may be too small to matter. A faster component may increase review burden. A reliable test harness can faithfully reproduce a failed capability claim. These are ordinary possibilities, not paradoxes. They motivate a quality discipline that preserves inconvenient evidence.

## 2. Related work and research method

### 2.1 Established foundations

ASQ distinguishes DMAIC for improving an existing process from DMADV for designing a new or substantially redesigned process [R1]. Toyota's account of its production system emphasizes flow, waste reduction, just-in-time work, and stopping at abnormalities [R2]. NIST/SEMATECH provides established treatments of gauge studies, control charts, capability indices, and proportion intervals [R3-R8]. These methods predate modern AI and are not claimed as inventions here.

AI evaluation already recognizes a gap between benchmark performance and external impact. Wagstaff argues for evaluation linked to consequential applications [R9]. NIST AI RMF 1.0 treats validity and reliability in context and across the system lifecycle [R10]. Demsar examines comparisons across datasets [R11]; Agarwal and colleagues show why finite-run uncertainty matters for benchmark conclusions [R12]. These works support disciplined evaluation but do not themselves validate this paper's combined workflow.

### 2.2 Review and audit procedure

This is a targeted methodological review, not a systematic review or meta-analysis. Sources were selected to cover the requested quality methods, AI evaluation, and the supplied projects. Official institutional guidance and primary research were preferred. Web pages and repository documents were retrieved during preparation; the source register records exact URLs and available revision identities. The review does not claim exhaustive prior-art coverage or priority for applying Six Sigma to AI.

Each mathematical statement below is classified by use: an established statistical method, an elementary derived identity, or a proposed operational rule. Formula validity is assessed separately from empirical applicability. Numerical examples are synthetic and recomputed by the included script. Repository measurements are transcribed with their scope and source; training jobs, platform qualification, and repository archive verifiers were not rerun for this paper. Reading a report of independent verification is not independent verification by this paper.

All case studies are associated with the author. They are purposively chosen illustrations and cannot establish the framework's effectiveness. Documentary inspection identifies what a source supports, what remains unresolved, and which additional evidence would be needed.

## 3. Translating Lean Six Sigma into AI quality work

### 3.1 DMAIC and DMADV

| Phase | DMAIC: existing workflow | DMADV: new or redesigned workflow |
|---|---|---|
| Define | Name users, operating conditions, failure costs, and improvement question. | Name the unmet need and intended-use boundary. |
| Measure | Validate judges and telemetry; establish baseline and defect taxonomy. | Operationalize needs as testable specifications. |
| Analyze | Investigate failure clusters; test causal hypotheses and bottlenecks. | Compare design concepts, failure modes, and feasibility. |
| Improve / Design | Run controlled candidate experiments. | Build the selected design and measurement system. |
| Control / Verify | Admit qualified changes; monitor and retain rollback. | Verify requirements and validate intended use before admission. |

The AI-specific translation is proposed engineering practice. It does not require a particular neural architecture or an autonomous agent. Repeated unsuccessful tuning is a reason to consider redesign, not proof that an architecture is incapable. A defensible redesign decision documents the tested alternatives, remaining uncertainty, and resources available.

Lean waste includes avoidable retries, duplicated tool calls, waiting, unnecessary retained state, and downstream correction. Verification and redundancy can be necessary work. Removing them because they appear computationally expensive can increase total failure cost. Value must be defined with users and affected stakeholders before optimizing flow.

### 3.2 Critical-to-quality requirements and defects

Let S denote a complete system version, X an input drawn from a declared operating distribution P, and U execution randomness or initial state. The outcome Y = f(S,X,U) includes response content, actions, latency, and resource use. A requirement j has an eligibility indicator E_j and a binary violation indicator D_j. Eligibility must be determined by a frozen rule rather than by whether the answer looks successful.

The population defect rate for requirement j is:

$$p_j = P(D_j=1\mid E_j=1). \tag{1}$$

A specification record should state the requirement, unit of analysis, eligibility, threshold, severity, measurement method, target population, missing-data policy, and escalation owner. For example, a citation-integrity defect can mean that a cited source does not exist or fails a defined support rubric. The opportunity might be each required citation-bearing answer, rather than each optional citation the system chooses to emit. The latter denominator can reward verbosity.

Report task success and component defects separately. If task success requires every mandatory component, its indicator is the product of their pass indicators. Marginal pass rates alone do not identify joint success. For failure events A_j, the union bound gives P(union A_j) <= sum P(A_j), without requiring independence. Multiplying component success probabilities requires an independence model that is often implausible for shared-model errors.

## 4. Measurement-system analysis

### 4.1 Repeatability, reproducibility, and bias

Repeatability concerns repeated measurement under the same declared conditions. Reproducibility concerns variation across specified conditions, such as raters, hosts, implementations, or laboratories. Terminology differs across metrology and computational research; a report must say precisely what was repeated and what changed. Deterministic replay can establish repeatability on fixed inputs while leaving external validity unresolved.

For a continuous score, an illustrative crossed random-effects measurement model is:

$$Z_{irs}=\theta_i+b+a_r+c_{ir}+\epsilon_{irs}. \tag{2}$$

Here i indexes a fixed output being measured, r a rater or instrument, and s a repeated rating. The latent reference score is theta_i; b is systematic bias; a_r is a rater effect; c_ir is an output-by-rater interaction; epsilon is repeatability noise. Under independent zero-mean random effects, the measurement variance is the sum of the three random-effect variances. This decomposition requires an adequate crossed design and is not a universal model of language quality. Bias cannot be identified merely by agreement among raters who share the same mistaken standard.

Distinguish generation variation from measurement variation. First freeze outputs and repeat scoring to characterize the judge. Then regenerate outputs across seeds and environments to characterize the system. Combining both stages without identifiers obscures the source of instability. Model judges require versioned prompts, decoding settings, calibration items, blinded arm labels, adjudication rules, and checks for self-preference or sensitivity to formatting.

### 4.2 A practical measurement study

Select examples spanning easy cases, boundary cases, severe defects, and intended-use subgroups. Have multiple raters score the same frozen examples in randomized order, with hidden duplicates. Compare repeat ratings, cross-rater agreement, confusion matrices against adjudicated references, and disagreements by severity and subgroup. Report reference uncertainty and abstentions. Agreement coefficients can supplement, but cannot replace, validity analysis; class prevalence can affect their interpretation.

For latency or cost, validate clock boundaries, warm-up, caching, concurrency, background load, and whether failed attempts are charged. An automated verifier is itself a measurement system. Check it against hand-calculated examples, deliberately corrupted inputs, and a separately implemented recount. A hash establishes byte identity, not truth or completeness.

## 5. Stability, control charts, and distribution shift

### 5.1 Control limits are different from specifications

Specification limits describe acceptable outcomes and come from requirements. Control limits describe expected variation under a baseline monitoring model. They answer different questions. Statistical stability is model- and resolution-dependent; absence of a chart signal does not prove stationarity, safety, or acceptable quality.

For independent normal subgroup observations with stable mean mu_0, individual standard deviation sigma_0, and subgroup size n_t, a known-parameter mean chart uses:

$$LCL_t=\mu_0-3\sigma_0/\sqrt{n_t},\quad UCL_t=\mu_0+3\sigma_0/\sqrt{n_t}. \tag{3}$$

These are limits for subgroup means, not individual outcomes. Estimated limits require Phase I baseline assessment and suitable variance estimators; baseline estimation adds uncertainty [R4]. Do not compare a batch-average chart with an individual response specification as though the quantities were interchangeable.

For independent binary defects with constant baseline probability p_0, the conventional p-chart approximation is:

$$p_0\ \pm\ 3\sqrt{p_0(1-p_0)/n_t}, \tag{4}$$

clipped to [0,1]. Exact binomial thresholds or calibrated alternatives are preferable for small expected counts. A u-chart models defect counts per exposure under a Poisson assumption; a p-chart models defective units. Multiple defects in one unit do not make it multiple defective units.

### 5.2 Persistent shifts and dependence

An EWMA uses z_t = lambda x_t + (1-lambda)z_(t-1), with 0 < lambda <= 1. With independent equal-variance observations and z_0 = mu_0, its variance is sigma_0 squared times lambda/(2-lambda) times [1-(1-lambda)^(2t)]. Limits must reflect this variance and the chosen false-alarm design [R5]. A one-sided CUSUM can accumulate C_t = max(0,C_(t-1)+x_t-mu_0-k), alarming above h; k and h require calibration to the units, target shift, and desired run-length behavior [R6].

For a stationary scalar sequence with autocorrelations rho_k, the exact variance identity for its sample mean is:

$$Var(\bar X)=\frac{\sigma^2}{n}\left[1+2\sum_{k=1}^{n-1}(1-k/n)\rho_k\right]. \tag{5}$$

Positive dependence can make independent-observation limits too narrow. Repeated tokens, turns from the same conversation, and telemetry frames from one workload are not automatically independent replications. Use suitable time-series residual models, session-level summaries, block resampling, or cluster-aware inference. Validate monitoring false alarms on held-out baseline sequences. Neither an effective-sample-size shortcut nor a block bootstrap repairs arbitrary nonstationarity.

Distribution shift may change input composition, labels, tool availability, or the conditional relationship between inputs and outcomes. Stratify by prespecified task class and inspect case-mix-standardized rates where justified. A change in workload composition may be operationally important even if no code changed. Declare new epochs after interventions; do not silently widen limits to absorb a regression. A control signal warrants investigation and proportionate containment, not an automatic causal diagnosis. A hard specification breach can demand action even without a statistical signal.

## 6. Capability, conformance, and reliability

### 6.1 Cp and Cpk

For a stable scalar process with finite positive standard deviation sigma and two-sided limits LSL < USL, the conventional indices are:

$$C_p=\frac{USL-LSL}{6\sigma},\qquad C_{pk}=\min\left(\frac{USL-\mu}{3\sigma},\frac{\mu-LSL}{3\sigma}\right). \tag{6}$$

Cp compares spread with the tolerance width; Cpk also reflects centering [R3]. The formulas can be calculated for many distributions, but familiar normal-tail interpretations require an adequate stable normal model. For a normal outcome the defect probability is:

$$p_{out}=\Phi((LSL-\mu)/\sigma)+1-\Phi((USL-\mu)/\sigma). \tag{7}$$

Cpk can be negative when the mean lies outside a specification. Cp can be large at the same time. Estimated capability must include sample scope, the within-process or overall dispersion convention, and uncertainty. Software labels sometimes distinguish within-process Cp/Cpk from overall Pp/Ppk; report the estimator rather than relying on the label.

### 6.2 When capability indices mislead

Binary task correctness, ordinal human ratings, mixtures of task types, bounded near-ceiling scores, and heavy-tailed latency seldom justify a simple normal-tail reading. A zero observed variance makes equation (6) undefined rather than proving infinite reliability. With only an upper latency requirement, report the violation probability, relevant quantiles, and possibly a qualified one-sided index; inventing an arbitrary lower limit distorts Cp.

Prefer direct conformance intervals, quantile confidence bounds, or a validated distributional model when assumptions fail. A minimum Cpk across dimensions is a descriptive screening summary, not a calibrated system failure probability. Reliability also needs a mission, time horizon, and operating conditions. A per-request defect estimate does not by itself establish probability of uninterrupted correct operation across a long agent trajectory. If a mission requires m independent successful steps with constant step-failure probability p, mission success is (1-p)^m. For 100 steps at p=0.01 this is approximately 0.366. Shared failures, recovery, state changes, and adaptive actions invalidate that simple product model; mission-level evaluation must then represent the actual dependency and recovery structure.

### 6.3 DPMO and the denominator problem

Let O_i be the set of applicable, prespecified opportunities for unit i and D_ij its binary defect indicator. Then:

$$DPMO=10^6\frac{\sum_i\sum_{j\in O_i}D_{ij}}{\sum_i|O_i|}. \tag{8}$$

When every unit has O opportunities, the denominator reduces to N times O. State whether defects are per answer, required fact, citation, tool call, or mission. State handling of non-applicable checks, timeouts, missing labels, retries, and abstentions. Correlated opportunities permit a descriptive ratio but invalidate an independent-binomial interval on the pooled opportunity count. Pooling heterogeneous opportunities also changes the estimand. Report severity-specific rates and task-level defective-unit rates alongside DPMO.

The familiar Six Sigma convention linking a sigma level to roughly 3.4 DPMO uses an additional mean-shift convention. It is not a universal probability identity. A centered normal process with limits six standard deviations from its mean has a different tail probability. This paper does not translate AI benchmark accuracy into a sigma certification.

## 7. Comparative improvement and lifecycle utility

### 7.1 Paired experiments

Freeze the primary estimand, minimum useful effect delta_star, operating distribution, analysis unit, censoring rule, and stopping rule before evaluation. Randomize execution order or block by host and time where timing matters. Pair baseline and candidate on the same task or task sequence; preserve clusters when resampling. For independent paired unit differences d_i in a higher-is-better outcome:

$$\hat\Delta=\bar d,\quad SE(\bar d)=s_d/\sqrt{n},\quad CI=\bar d\pm t_{n-1,1-\alpha/2}s_d/\sqrt{n}. \tag{9}$$

The t interval is exact for independent normally distributed differences and otherwise needs an adequate approximation. Paired binary outcomes can use discordant-pair methods; seed and dataset hierarchies require appropriately structured inference. Report effects in original units, such as percentage points or seconds, before standardized effects. Dataset-level comparisons and repeated runs within a dataset answer different questions [R11,R12].

A confidence interval describes a procedure's repeated-sampling coverage, not a posterior probability that a fixed effect exceeds a threshold. Bayesian gates are possible, but require a likelihood, prior, posterior calculation, sensitivity analysis, and decision costs. Choosing the best candidate on the same data used to certify it introduces selection bias. Reserve final holdouts and account for multiple candidates and repeated looks. Prespecified alpha spending or confidence sequences can support sequential decisions under their assumptions; ordinary fixed-sample intervals do not automatically do so.

Designed experiments can vary prompt policy, retrieval depth, and reviewer depth factorially, with task class and host as blocks. This can reveal interactions that isolated tuning misses: extra retrieval may help only when a reviewer checks source relevance. Prespecify factor levels, randomization, model terms, and planned contrasts. Regression or ANOVA does not create causal identification without an adequate design; carryover through memory and shared-service interference must be controlled or modeled. Reserve a separate confirmation phase after exploratory factor selection.

### 7.2 Cost accounting

Let q_(i,k,r) be measured resource use for task i, component k, and resource r; let w_r be a declared price. A scalar lifecycle cost is C = sum w_r q_(i,k,r), including setup at i=0. Components include acquisition, verification, storage holding time, retrieval, maintenance, execution, retries, and human correction. Report resource vectors as well as any priced scalar: CPU seconds, wall seconds, energy, bytes held over time, and human minutes are not interchangeable physical units.

At a common predeclared quality target and horizon, learning amortization [J1] is:

$$A=1-C_L/C_R,\qquad C_R>0. \tag{10}$$

Positive A denotes cost savings relative to reference R under that protocol. It is not a measure of intelligence. The identity C_L/C_R = 1-A prevents an exponential misreading of negative values. Ratio-of-mean costs and mean per-seed ratios are different estimands. For a paired bootstrap of a cost ratio, resample whole paired independent units and recompute the full estimator, rather than taking a ratio of separately bootstrapped endpoints.

Failure to reach a quality target within budget is censoring, not cheap completion. Report completion profiles and observed lower bounds on cost-to-target; do not drop failed tasks or treat budget exhaustion as the true completion cost. Sensitivity bounds need justified upper bounds. Without them, the unobserved completion cost may be unbounded.

### 7.3 Lean flow and loss

Little's law relates long-run mean work in system L, throughput lambda, and mean time in system W by L=lambda W under matching boundaries and appropriate long-run conditions [R13]. It is a conservation relationship, not a prediction of tail latency or a guarantee that increasing concurrency helps. Count retries and abandoned jobs consistently. Queueing delays, human review, and maintenance are part of the quality process.

For finite second moments, the identity E[(Y-T)^2] = (E[Y]-T)^2 + Var(Y) separates mean target miss from dispersion. A quadratic loss can be useful for a continuous CTQ, but it cannot represent every severe or asymmetric failure. Hard constraints should not disappear into an arbitrary weighted average. Benefits, burdens, and safety outcomes should remain visible separately.

## 8. Worked examples and figures

All examples in this section are synthetic. Their parameters are chosen for teaching; none is a measurement of the case-study systems. The accompanying script emits exact calculations, numerical checks, input data, and figures.

### 8.1 Stable but out of specification

Assume independent latency Y ~ Normal(100, 2 squared) milliseconds and an illustrative admissible band [0,90] ms. The process distribution is constant over time. Cp = 7.5, while Cpk = -5/3, approximately -1.667. Almost every response exceeds the upper specification. For subgroup size 25, the known-parameter mean-chart limits are 98.8 and 101.2 ms. Stable subgroup means near 100 ms do not imply compliance with a 90 ms response ceiling. The lower limit is pedagogical; a real latency requirement would normally be one-sided.

![Figure 1. Synthetic stable latency process and specification.](figures/figure1_stability.png)

**Figure 1.** Left: deterministic synthetic subgroup means shown against known-parameter monitoring limits and the upper specification. Right: the assumed individual latency density. The plotted sequence illustrates the distinction; it is not an empirical stationarity test. Cp ignores the mean's displacement from the admissible band.

### 8.2 Opportunity rates and zero observed failures

Suppose 1,000 answers each require three applicable checks. Twelve failed checks across ten defective answers yield DPMO = 4,000 and a defective-answer rate of 1%, or 10,000 defective answers per million answers. Neither denominator may be substituted for the other. If checks share a cause, confidence limits need answer-level clustering.

In a separate sample, zero defective answers among 300 independent answers does not imply zero population risk. Solving (1-p)^300 = 0.05 gives a one-sided exact 95% upper bound of approximately 0.009936, or 0.994%. This assumes fixed sample size and independent identically distributed Bernoulli trials. It does not certify a rarer failure rate or cover an unseen operating distribution.

### 8.3 Improvement that does not clear a utility threshold

For 200 paired binary outcomes, suppose 20 are correct only under the candidate, ten only under the baseline, 150 under both, and 20 under neither. Accuracy increases from 80% to 85%, a five-percentage-point gain. A paired t approximation on differences gives a two-sided 95% interval of approximately [-0.37,10.37] percentage points. It does not clear an illustrative minimum useful gain of two percentage points. This approximation is educational; a final binary-outcome analysis should use a prespecified suitable paired method.

Now suppose matched-quality lifecycle costs are 120 units for the candidate and 100 for the reference. A = -0.20 and the cost ratio is 1.20. Higher accuracy alone and lower matched-quality cost are different claims; these cost figures are a separate hypothetical comparison, not an inference from the accuracy table.

![Figure 2. Synthetic effect gate and lifecycle accounting.](figures/figure2_gates.png)

**Figure 2.** Left: the paired accuracy effect and approximate interval against the declared useful-effect threshold. Right: illustrative lifecycle costs decomposed into execution, verification, and maintenance. Both panels are synthetic; their juxtaposition demonstrates why release decisions require more than a positive point estimate.

## 9. Documentary case studies

### 9.1 Learning amortization: verified reuse without demonstrated savings

The Learning Amortization repository [J1] reports PacketLM experiments using a persistent-library learner and an empty-memory reference. Its G57b compositional estimate is A = -0.677 with a reported paired-bootstrap 95% interval [-0.887,-0.489]; the unrelated estimate is -2.213 [-2.377,-2.037]. The corresponding point cost ratios are 1.677 and 3.213. Seven fresh seeds per curriculum are reported. The negative estimates illustrate that functional reuse can coexist with greater lifecycle cost.

The paper and source register identify the PacketLM checkpoint and pinned instrument. The repository reports separate independent verification; this paper has not rerun those cost-log analyses. Earlier experiment rows use different seeds and engineering versions. Their progression is descriptive and cannot be read as a paired causal estimate of each optimization. Source documentation also distinguishes equal charging, censoring, and observational exactness. Those distinctions matter more than a favorable narrative about accumulated capabilities.

**Quality lesson:** cost-to-target, complete accounting, and functional correctness are distinct CTQs. The reported result is a reproducibly documented negative finding according to its source, not evidence of general learning-to-learn or positive amortization.

### 9.2 PulseFlow: observation and feedback are not causal validation

PulseFlow [J2] documents telemetry, experiment epochs, replay, shadow policies, and bounded process control. Its README describes a short normal-activity recording and explicitly calls that session an empirical anchor rather than validation. The proposed homeostatic-slack estimator is an exploratory construct whose predictive and policy utility remains to be established.

The project illustrates why temporal dependence, whole-machine context, and authority boundaries matter. A selected process can be the object of permitted intervention without being the complete causal source of pressure. A flat aggregate can conceal resource-specific accumulation. Neither observation establishes that a governor improves latency, recovery, energy, or task success.

**Quality lesson:** separate an observable signal, a validated measurement construct, an accurate predictor, and a causally beneficial controller. Replay on recorded trajectories cannot fully identify feedback outcomes when the policy changes future trajectories. Prospective randomized or blocked crossover sessions, with load controls, carryover handling, and matched task success, are needed. Raw-log compaction must preserve the records required for the promised analysis; checksums cannot reconstruct deleted detail.

### 9.3 SYMBIOTE: scoped release success and retained failures

The inspected engine-status document [J3] records v1.1.2 public qualification as successful within its stated release scope, while preserving v1.1.0 and v1.1.1 as historical failed prereleases. It distinguishes preparation, source qualification, platform checks, and public finalization. A historical metadata-access failure occurred before native execution; it is not evidence of a native algorithmic failure.

The same document states that reciprocal efficiency is NOT_DEMONSTRATED, two-host validation is OPEN_UNAVAILABLE, and power-loss durability is unqualified. Functional acquisition and exchange facts therefore do not imply economic benefit or general intelligence. This paper inspected the status record; it did not independently download and qualify release artifacts or rerun platform studies.

**Quality lesson:** verification success is valuable precisely when its claim remains scoped. A release can satisfy an implementation gate while broader utility and reliability claims remain open. Preserve immutable failed candidates and their failure stage rather than rewriting them as successful later.

### 9.4 Interior-web-transformer: diagnostic reproducibility without mechanism localization

The immutable diagnostic report [J4] records a matched twin design with two replication blocks and independent contexts. Immediately after storage, primary-reader familiar two-choice accuracies were 62.50% and 53.12%; unseen accuracies were 65.62% and 56.25%. None of the four reported accuracy lower endpoints exceeded 50%. The prespecified strong criterion required accuracy at least 65%, an accuracy lower endpoint strictly above 50%, and a margin lower endpoint above zero in each replication.

The experiment therefore failed to establish a strong starting measurement from which a later material loss could be localized. A positive score margin, shrinking bank distance, or native two-choice performance at 50% does not independently identify a defective read projection. The intact-context and privileged answer-exposed comparators have different information access and must remain separately labeled. Here 'unseen' means absent from earlier packet studies, not absent from model pretraining.

The report states that a separate implementation reproduced 2,220 point estimates and their paired intervals and matched replication decisions. The verifier inspected for this paper resamples whole contexts and checks input/outcome hashes and decision rules. It was not executed here because the full raw archive was not materialized. Its availability supports an explicit reproduction path, not a fresh replication claim. The reported 32 independent contexts, rather than all scores across stages, define the principal resampling units.

**Quality lesson:** an inconclusive localization is a valid diagnostic outcome. Failed prerequisites block a downstream mechanism claim. A source-reported successful recount of a failed capability criterion exemplifies verification quality, not capability success.

## 10. Evidence-gated release and independent review

This section proposes an operational synthesis. It is not an established theorem about AI safety. Define a candidate gate as the conjunction of measurement validity, specification conformance, a declared comparative decision, acceptable resource burden, robustness within scope, traceable evidence, and operational readiness. Every predicate must have an owner and an explicit pass, fail, or unresolved state.

A frequentist superiority gate can require the lower confidence bound for a primary higher-is-better effect to exceed delta_star. A defect-conformance gate can require an upper confidence bound below p_max. Noninferiority gates require declared margins and the appropriate direction. An improvement gate alone is inadequate when the baseline is unacceptable; absolute specifications must also be met. An equivalence claim needs its own margin and interval procedure. Failure to reject a difference is not equivalence.

The conjunction does not automatically confer a global '95% safe' statement. If a single prespecified claim is that *all* components satisfy their thresholds, intersection-union testing may control false acceptance under valid component tests. Simultaneous confidence-region coverage, selecting among many candidates, and optional stopping are different problems and may require additional error control. A reviewer must identify the exact inferential claim rather than attach a confidence label to an entire release.

Independent review should reproduce primary calculations from frozen raw data, test denominator logic and corrupted-input rejection, inspect exclusions, and check that public wording matches the evidence. A second script reduces some implementation risk but is weaker than independent ownership of data collection and analysis. Reviewers should disclose shared code, author relationships, and conflicts. Where independence is unavailable, mark the gate unresolved rather than simulate it with another name.

Release readiness includes canary scope, responsible owner, rollback tests, immutable baseline, monitor calibration, incident routing, and change control for prompts, tools, memory, judges, and models. Production monitoring detects subsequent problems; it does not retroactively validate a weak pre-release study. Urgent incident containment may precede complete statistical diagnosis and should be recorded as such.

## 11. Limitations, counterexamples, and falsification

The synthesis cannot make a poor specification socially or operationally adequate. An accurately measured proxy can be the wrong target; stakeholders may disagree about acceptable loss. Rare catastrophic failures may require evidence unavailable from ordinary samples. Adversarial behavior, strategic users, privacy restrictions, and evolving tools can invalidate a fixed operating distribution.

Normal capability analysis can fail on multimodal latency or ordinal judgments. A repeatable biased judge can reward systematically false answers. A pooled improvement can hide deterioration in an important subgroup. A large sample can make a negligible effect statistically significant. A zero-failure run can coexist with substantial unresolved risk. A cheaper system can transfer costs to users. A tightly controlled development process can also delay useful releases without reducing failures. These are counterexamples to overbroad interpretations, not exceptions that the framework may ignore.

The case studies are small in number, author-associated, and heterogeneous. Their selection is illustrative; there is no random sample of projects, causal comparison of management practices, or estimate of population-level benefit. Repository assertions of verification and preregistration were not independently established end to end. No certification, university affiliation, or external peer-review status is implied by the academic presentation.

The framework's practical benefit is falsifiable. A prospective study could randomize comparable development workstreams to this full protocol or a prespecified competent evaluation baseline, with equal total engineering and verification budgets. Primary outcomes could be escaped severity-weighted defects per eligible production exposure and full cost per accepted task over a fixed horizon. Blind outcome adjudicators, cluster by workstream, preserve all attempted changes, and power the study using independent pilot variance. Define severity weights, noninferiority margins, and useful improvement before the confirmatory study; do not fill them in after results.

The practical-benefit claim fails for that setting if the protocol does not meet its prespecified benefit criterion or increases unacceptable burden or critical defects. A monitor fails qualification if its held-out false-alarm rate exceeds tolerance or its detection power misses the target shifts. A measurement system fails if reference disagreement or subgroup bias exceeds its declared limits. A release claim is unsupported if denominator changes, leakage, omitted failures, or an unqualified judge can explain its apparent gain. These are scoped tests; one failure does not disprove statistical process control as a field.

## 12. Reproducibility protocol and versioning

Before evaluation, freeze the question, CTQs, severity taxonomy, sampling frame, unit and cluster IDs, references, candidate versions, measurement design, hypotheses, effect margins, cost boundary, multiplicity policy, stopping rule, and handling of missing or censored observations. Commit or timestamp the protocol and keep a sealed final test set separate from tuning.

For every run, retain input IDs, eligibility decisions, output traces, judge version and raw ratings, task and seed identifiers, host/runtime configuration, order, resource measurements, missingness, exclusions with reasons, and status. Protect private information through a declared retention and access plan. If exact reproduction is promised, retain the required raw evidence or a justified sufficient representation; aggregate receipts alone may be inadequate.

Publish a machine-readable run register including failures and aborted runs, analysis code, dependencies, source manifest, and claim-to-evidence map. Separate computational reproduction of archived measurements from replication with new inputs, hosts, or data collection. Recompute derived outputs in a clean environment and compare numerical tolerances explicitly. The independent reviewer signs the precise scope, not an unrestricted verdict on the system.

For this release, run `python scripts/reproduce.py` from the package root to regenerate the synthetic numerical results and figures. Run `python scripts/build_pdf.py` to render the Markdown manuscript as PDF. Run `python scripts/verify_package.py` to check content hashes after packaging. Dependency versions used during preparation appear in the validation receipt. These commands do not execute the linked repositories' experiments.

Version 0.1.0 is the first paper release. Patch versions correct presentation or arithmetic without changing the substantive protocol; minor versions add substantive analysis or new scoped evidence; major versions change the framework or primary estimands. Preserve old packages and append corrections. Every changed result must identify the prior claim, reason, data revision, and impact on decisions. A version number is a continuity device, not an evidence grade.

## 13. Conclusion

Lean Six Sigma supplies established tools for specifying quality, understanding variation, improving processes, and controlling change. Their value for AI depends on matching assumptions to outcomes and making intended use explicit. Stability, conformance, improvement, and utility remain separate claims. The proposed synthesis links them through auditable evidence while retaining the possibility of a correct and useful negative result. Its empirical effectiveness remains a question for prospective evaluation.

## Bibliography

[J0] Jackson, James Paul. *Lean Six Sigma Agent Operations (LSS-AO v1.0)*. June 2026. Canonical foundation, gist revision `b8ca9aeccb160afa8b1d1ad249233af12c2c8d46`. https://gist.github.com/jacksonjp0311-gif/757bd35260c8b2811dac5e47482b6dc2

[J1] Jackson, James. *Learning Amortization: Measuring Whether Learning Makes Future Learning Cheaper*. Working paper v0.2 and repository. Revision `98d44555e4596a40d8a9dc32d964ab6976f9af8c`. https://github.com/jacksonjp0311-gif/learning-amortization . Inspected README, paper/whitepaper.md, and case_study/packetlm/SOURCES.md. Original source author naming retained; this paper's attribution is James Paul Jackson.

[J2] Jackson, James Paul. *PulseFlow Governor*. Repository README at revision `adb8a3153ba9ab698d9a7924a93b00949e5b2449`, content blob `56cd9ac28e40e287a25fc839687eea1391dec034`. https://github.com/jacksonjp0311-gif/PulseFlow . Case use concerns documentation and declared evidence boundaries.

[J3] Jackson, James Paul. *SYMBIOTE: V11_ENGINE_STATUS.md*. Revision `482bf104c89721965ec006cc9f5b9f37237278bd`; content blob `6e142d54b644615dff4483ce0a8a814dd3234306`. https://github.com/jacksonjp0311-gif/SYMBIOTE/blob/main/docs/V11_ENGINE_STATUS.md

[J4] Jackson, James Paul. *Where cue identity was measurable in the packet bank*. Interior-web-transformer diagnostic v1.1 report, protocol, and archive verifier. Revision `a3875368e5f9d270585db6e369f390b1d493f2fd`. https://github.com/jacksonjp0311-gif/interior-web-transformer/blob/a3875368e5f9d270585db6e369f390b1d493f2fd/evidence/diagnostic_v1_1/RESULTS.md

[R1] American Society for Quality. *DMAIC Process: Define, Measure, Analyze, Improve, Control*. Includes DMAIC versus DMADV. https://asq.org/quality-resources/dmaic

[R2] Toyota Motor Corporation. *Toyota Production System*. https://global.toyota/en/company/vision-and-philosophy/production-system/

[R3] NIST/SEMATECH. *e-Handbook of Statistical Methods*, section 6.1.6, What is Process Capability? https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm

[R4] NIST/SEMATECH. *e-Handbook of Statistical Methods*, section 6.3.2.1, Shewhart X-bar and R and S Control Charts. https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc321.htm

[R5] NIST/SEMATECH. *e-Handbook of Statistical Methods*, section 6.3.2.4, EWMA Control Charts. https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm

[R6] NIST/SEMATECH. *e-Handbook of Statistical Methods*, section 6.3.2.3, Cusum Control Charts. https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc323.htm

[R7] NIST/SEMATECH. *e-Handbook of Statistical Methods*, section 2.4, Gauge R & R Studies. https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

[R8] NIST/SEMATECH. *e-Handbook of Statistical Methods*, section 7.2.4.1, Confidence Intervals for Proportions. https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm

[R9] Wagstaff, Kiri. 2012. Machine Learning that Matters. *Proceedings of ICML*, 529-536. https://arxiv.org/abs/1206.4656

[R10] Tabassi, Elham. 2023. *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. NIST AI 100-1. https://doi.org/10.6028/NIST.AI.100-1 . This paper cites the identified 2023 edition, not a claim about subsequent revisions.

[R11] Demsar, Janez. 2006. Statistical Comparisons of Classifiers over Multiple Data Sets. *Journal of Machine Learning Research* 7:1-30. https://jmlr.org/papers/v7/demsar06a.html

[R12] Agarwal, Rishabh, Max Schwarzer, Pablo Samuel Castro, Aaron Courville, and Marc G. Bellemare. 2021. Deep Reinforcement Learning at the Edge of the Statistical Precipice. *Advances in Neural Information Processing Systems* 34. https://proceedings.neurips.cc/paper/2021/hash/f514cec81cb148559cf475e7426eed5e-Abstract.html

[R13] Little, John D. C. 1961. A Proof for the Queuing Formula: L = lambda W. *Operations Research* 9(3):383-387. https://doi.org/10.1287/opre.9.3.383

### Authorship and preparation disclosure

Author attribution: James Paul Jackson. Prepared with AI assistance for literature retrieval, drafting, mathematical checks, code, and document production. No external peer review was completed for this release. No institutional affiliation or endorsement is claimed. Sources retain their original attribution. No new license for the author's work is asserted by this package; third-party source snapshots retain their original terms.
