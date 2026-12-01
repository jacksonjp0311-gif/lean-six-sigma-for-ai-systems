# Lean Six Sigma for AI Systems

**Statistical Process Control, Reliability, and Evidence-Gated Improvement**  
James Paul Jackson · Research white paper · v0.1.0 · November 30, 2026

[**Read the paper (PDF)**](research/v0.1.0/Lean_Six_Sigma_for_AI_Systems_v0.1.0.pdf) · [Read on GitHub](research/v0.1.0/paper.md) · [Download the research package](releases/Lean_Six_Sigma_for_AI_Systems_v0.1.0.zip)

An AI service can be predictably late. In the paper’s synthetic latency example, the customer requires an answer within **90 ms**. The service averages **100 ms**, with so little variation that every plotted subgroup mean falls inside the control limits. An operator watching only the control chart would see ordinary behavior while nearly every request missed the deadline.

![Synthetic example showing stable subgroup latency near 100 milliseconds and an individual response specification of 90 milliseconds.](research/v0.1.0/figures/figure1_stability.png)

The same distinction matters when a benchmark score rises. Before releasing a change, a team needs to know whether users can depend on the gain, whether it meets their requirements, and what it costs to deliver. This paper adapts established Lean Six Sigma methods to those decisions.

## Four questions for a release decision

| Question | Evidence to examine |
|---|---|
| **Is the system stable?** | Compare time-ordered observations with a versioned baseline. Account for repeated conversations, shared workloads, and changes in task mix. |
| **Does it meet the specification?** | Define an eligible task and a measurable defect. Compare observed failures with the user’s tolerance and report uncertainty. |
| **Did the change help?** | Compare candidate and baseline on matched tasks. Test the estimated gain against the smallest improvement that matters in practice. |
| **Is the gain worth its cost?** | At comparable quality, charge for execution, retries, verification, maintenance, and human correction. Examine who receives the benefit and who bears the cost. |

The paper develops these questions through DMAIC and DMADV, measurement-system analysis, control charts, process capability, and paired experiments. It also gives conditions under which familiar tools such as Cp, Cpk, and defects per million opportunities can mislead. [Mathematical audit](research/v0.1.0/MATHEMATICAL_AUDIT.md)

## What the case studies show

| Project | Finding in the cited record |
|---|---|
| [Learning Amortization](https://github.com/jacksonjp0311-gif/learning-amortization) | PacketLM reused learned capabilities. In the G57b comparison, the persistent learner still cost about **1.68×** the empty-memory reference on compositional tasks and **3.21×** on unrelated tasks. |
| [PulseFlow](https://github.com/jacksonjp0311-gif/PulseFlow) | A short telemetry recording showed pressure moving between resources. Testing whether a control policy improves recovery requires comparisons across workload sessions. |
| [SYMBIOTE](https://github.com/jacksonjp0311-gif/SYMBIOTE/blob/main/docs/V11_ENGINE_STATUS.md) | The project recorded successful public qualification for v1.1.2 and retained earlier failed releases. Reciprocal efficiency remained an open empirical question. |
| [Interior-web-transformer](https://github.com/jacksonjp0311-gif/interior-web-transformer/blob/a3875368e5f9d270585db6e369f390b1d493f2fd/evidence/diagnostic_v1_1/RESULTS.md) | The diagnostic report describes an independent recount that agreed with the original decisions. The reader missed the required discrimination threshold at storage, leaving the cause of later recall failure unresolved. |

These author-associated case studies are documentary reviews of pinned records. The computations performed for this paper cover the synthetic teaching examples. Independent evaluation of the proposed release protocol remains open. [Source register](research/v0.1.0/SOURCE_REGISTER.md) · [Claim-by-claim evidence](research/v0.1.0/CLAIMS.csv)

## Reproduce the worked examples

From the repository root, use a Python environment of your choice. Verify the original package files before regenerating figures or results.

```sh
cd research/v0.1.0
python scripts/verify_package.py
python -m pip install -r requirements.txt
python scripts/reproduce.py
```

The last command calculates the capability indices, defect denominators, zero-failure bound, paired interval, and lifecycle cost ratio. It writes the results and regenerates both figures. [Numerical results](research/v0.1.0/results/synthetic_results.json) · [PDF build instructions](research/v0.1.0/README.md)

## Research directory

| Resource | Use it to |
|---|---|
| [Reproducibility protocol](research/v0.1.0/REPRODUCIBILITY_PROTOCOL.md) | Plan a study with a baseline, sampling unit, decision threshold, cost boundary, and independent review. |
| [Research figures](research/v0.1.0/figures/) | Inspect or reuse the plots with their documented assumptions. |
| [Validation receipt](research/v0.1.0/results/validation_receipt.json) | Inspect the scope of checks performed for this release. |
| [Package manifest](research/v0.1.0/MANIFEST.json) | Verify the distributed research files using SHA-256. |
| [Version history](research/v0.1.0/CHANGELOG.md) | Trace changes to the paper and its evidence. |

**Suggested citation**  
Jackson, James Paul. 2026. *Lean Six Sigma for AI Systems: Statistical Process Control, Reliability, and Evidence-Gated Improvement*. Research white paper, version 0.1.0.

The paper develops Jackson’s June 2026 framework for governing changes to AI agents. [Canonical foundation](https://gist.github.com/jacksonjp0311-gif/757bd35260c8b2811dac5e47482b6dc2)
