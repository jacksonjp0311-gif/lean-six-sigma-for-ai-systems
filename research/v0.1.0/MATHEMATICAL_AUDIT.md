# Mathematical audit | v0.1.0

Scope: review of formulas and inference conditions, with numerical reproduction of synthetic examples. This is an AI-assisted internal audit, not an independent statistical review or formal proof certification. No computation establishes that the linked empirical systems meet a population specification.

| Claim | Classification | Audit and conditions |
|---|---|---|
| Eq. 1 conditional defect probability | Definition | Requires nonzero probability of eligibility and a declared population. Eligibility must not depend opportunistically on output success. |
| Task pass product and union bound | Elementary probability | Product of binary indicators describes simultaneous pass without independence. Multiplication of marginal probabilities generally does not. Union bound remains valid under dependence. |
| Eq. 2 measurement model | Established model family; proposed application | Additive random effects need an adequate crossed design. Variances add under uncorrelated effects. Categorical scores require another model. A shared biased reference prevents identification of truth from agreement alone. |
| Eq. 3 subgroup mean chart | Established | Standard error is sigma/sqrt(n) under independent equal-variance observations. Known-parameter normal model gives conventional three-sigma pointwise limits. This is not an individual-outcome tolerance interval. Estimated baseline and subgroup dependence need additional treatment. |
| Eq. 4 p-chart | Established approximation | Variance p(1-p)/n assumes independent equal-probability Bernoulli trials. Clipping does not make small-count coverage exact. Use exact thresholds or calibrated alternatives when needed. |
| EWMA variance | Established; elementary derivation | For deterministic initial mean and independent innovations, variance equals sigma squared times the sum of squared weights. Sum the geometric series to obtain lambda/(2-lambda) times [1-(1-lambda)^(2t)]. Correlation changes the variance. Numerically cross-checked. |
| CUSUM recurrence | Established family | k has outcome units; h and k are design parameters. No default false-alarm probability or detection guarantee is asserted. |
| Eq. 5 variance of correlated mean | Exact covariance identity under stated model | Expand Var(sum X)/n squared and collect the n-k covariance pairs for lag k. Assumes a stationary scalar sequence with finite variance and autocorrelation rho_k. Matrix-based numerical cross-check included. |
| Eq. 6 Cp and Cpk | Established | Require finite positive sigma and ordered limits to be defined. Normal-tail interpretations need an adequate stable normal model. Cpk negative outside limits is mathematically permitted. No joint reliability guarantee from a minimum across dimensions. |
| Eq. 7 normal nonconformance | Exact under normal model | Add disjoint lower and upper tails. Model misspecification changes the answer. |
| Eq. 8 DPMO | Established ratio; generalized exposure notation | Denominator is the number of eligible frozen opportunities. Distinguish defective units from defect counts. A pooled descriptive ratio does not establish independent observations or common risk. |
| Eq. 9 paired t interval | Established | Exact for independent normal paired differences. Binary example explicitly uses an approximation. Between-task and within-task replication are different units. |
| Eq. 10 cost ratio | Source-defined metric and elementary identity | C_R must be positive. Costs are nonnegative and comparably charged at matched targets/horizon. A <= 1 follows from nonnegative C_L; no finite lower bound if C_L grows without bound. Different prices define different estimands. |
| Little's law | Established | Same population and system boundaries, well-defined appropriate long-run averages. Not a statement about tail latency or arbitrary transient windows. |
| Mission product (1-p)^m | Elementary conditional model | Requires all steps to succeed independently at constant failure probability p, without recovery. At p=.01 and m=100, success is approximately .366032. This is not a general agent reliability model. |
| Squared loss decomposition | Elementary exact identity | Expand Y-T=(Y-EY)+(EY-T), take expectation; cross term is zero. Requires finite second moment. Does not justify quadratic human-value loss. Numerically cross-checked. |
| Zero-failure upper bound | Exact fixed-sample Bernoulli construction | With zero events, invert P(X=0)=(1-p)^n at alpha=.05: p_upper=1-alpha^(1/n). One-sided coverage; independence and identical probability assumed. |
| Evidence-gate conjunction | Proposed decision policy | No automatic global confidence or safety probability. Intersection-union testing is conditional on valid component tests and a fixed conjunction claim. Selection, simultaneous interval coverage, and sequential decisions need their own analysis. |

## Synthetic numerical checks

- Capability: 90/(6*2)=7.5; (90-100)/(3*2)=-5/3. Subgroup standard error 2/sqrt(25)=0.4; limits 100 +/- 1.2.
- Normal nonconformance is approximately 0.9999997133 for the illustrative [0,90] band; no empirical claim follows.
- DPMO: 12/3000 times one million = 4,000; defective-unit frequency 10/1000 = 1%, or 10,000 per million units.
- Zero in 300: exact one-sided 95% upper bound 0.00993608194445772.
- Paired table: baseline correct 160/200; candidate correct 170/200; differences sum to ten. Sum of squared differences is 30. Unbiased difference variance is (30-200*0.05^2)/199. The script recomputes t quantiles and interval endpoints.
- Cost: 1-120/100=-0.2; ratio 1.2. Case-study ratio transformations 1-(-0.677)=1.677 and 1-(-2.213)=3.213 use rounded source estimates, not raw-data re-estimation.

## Canonical-source audit and scholarly refinements

The foundation was read through its raw public page at gist revision b8ca9aeccb160afa8b1d1ad249233af12c2c8d46. Its original source is not modified by this package.

1. Its specification/control distinction is retained. The paper makes the subgroup versus individual distinction explicit and qualifies all monitoring models.
2. Its agent Cpk analogy and minimum-across-dimensions summary are not accepted as calibrated system capability. Section 6 supplies the required limitations and direct conformance alternatives.
3. Its promotion expression involving an intersection over numerical g_i is interpreted as a conjunction of predicates g_i <= 0. The paper uses explicitly defined gates instead of treating that notation as a numerical operator.
4. Its posterior-probability promotion condition requires an actual Bayesian model. Section 7 separates that from frequentist confidence intervals.
5. Its normative 'axioms' and origin-write propositions are governance policies. They do not prove empirical improvement or necessary limits on learning speed.
6. Its scalar operational loss and combined governance-compliance ratio may conceal severity, weighting, different event units, and zero denominators. The paper retains separate CTQs and explicit cost boundaries rather than promoting one aggregate as validated quality.
7. Ordinary least squares written using an inverse requires full column rank; correlated or heteroskedastic residuals change standard-error inference. The paper does not rely on that formula to certify a candidate.
8. Its broad architecture, POMDP, and reinforcement-learning correspondences are conceptual mappings. The present paper narrows its mathematical claims to the requested quality-assurance framework.

## Review still required

An independent statistician should review estimator choice, familywise claims, chart calibration, and application-specific sample plans before this framework is used as a consequential operational standard. No independent reviewer has signed this release. Internal executable checks do not substitute for that review.
