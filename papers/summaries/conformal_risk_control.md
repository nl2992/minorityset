# Conformal Risk Control (Angelopoulos, Bates, Fisch, Lei, Schuster)

Key `conformal_risk_control`. arXiv 2208.02814v4 (13 Jun 2025 version in the extraction). Published version: ICLR 2024 (from the author record; the extracted text carries no venue line, so treat as UNVERIFIED from this file). Source `papers/extracted/conformal_risk_control.txt`.

Read depth: Sec 1-5 READ in full including all examples and extensions; Appendix A (asymptotic non-monotone procedure, Theorem A.1) and B (proofs) skimmed via headings; the worked proofs of Prop 2-7 NOT checked line by line.

## Setting and algorithm
- Exchangeable, non-increasing, right-continuous random losses L_i(lambda) in (-inf, B] (Sec 1.1). With R-hat_n(lambda) = mean of L_1..L_n, choose lambda-hat = inf{ lambda : n/(n+1) R-hat_n(lambda) + B/(n+1) <= alpha } (Eq. 4), with lambda-hat = lambda_max if the set is empty.
- Theorem 1 (Sec 2.1): if L_i(lambda_max) <= alpha, sup L_i <= B a.s., monotone and right-continuous, then **E[L_{n+1}(lambda-hat)] <= alpha**. Proof: compare to the oracle threshold on n+1 exchangeable losses (Sec 2.1 proof, Eq. 6).
- Theorem 2 (Sec 2.2): if additionally L_i are i.i.d., nonnegative, and P(J(L_i, lambda) > 0) = 0 for each lambda, then E[L_{n+1}(lambda-hat)] >= alpha - 2B/(n+1). Factor 2 not known to be tight (Sec 2.3, Acknowledgements).
- Recovers split conformal for the 0/1 miscoverage loss (Sec 2.3).
- Prop 1 (Sec 2.4): without monotonicity the risk can be as large as B - epsilon. Corollary 1: monotonise via sup over lambda' >= lambda.

## Extensions relevant to MinoritySet (Sec 4)
- 4.1 Weighted/shifted risk: bounded known weights w(x,y), or covariate-shift weights with the test point's w(x) in the threshold (Prop 2); TV bound for arbitrary shift (Prop 3: <= alpha + B sum_i TV(Z_i, Z_{n+1})).
- 4.2 **Quantile risk control** (Prop 4): control Quantile_beta of the *per-item loss*, i.e. P(L_{n+1}(lambda-hat) > alpha) <= 1-beta, by running CRC on the indicator loss 1{L_i(lambda) > alpha}. This already provides a guarantee on the fraction of items whose loss exceeds a tolerance. Conditional-on-data high-probability versions are attributed to Learn then Test / [39].
- 4.3 **Multiple risks** (Eq. 12-13, Prop 5): for a family L_i(lambda; gamma) indexed by gamma in Gamma with levels alpha(gamma), take lambda-hat = sup_gamma lambda-hat_gamma; gives sup_gamma E[L_i(lambda-hat; gamma)/alpha(gamma)] <= 1. This is a worst-over-a-family risk control, so group-indexed risks are in scope when each group-risk is an expectation of a bounded monotone loss. INFERRED: with group indicator in the loss, the natural construction is per-group thresholds or a Mondrian-style max; the paper does not spell out groups.
- 4.4 Adversarial risks (Prop 6); 4.5 U-risks (Prop 7).

## Experiments (Sec 3), all with 1000 random splits, monotone [0,1] losses
- 3.1 Polyp segmentation FNR, PraNet, n=1000 calibration, 781 evaluation, alpha=0.1: mean risk 0.0987, sd 0.0114.
- 3.2 MS COCO multilabel FNR, TResNet, n=4000, 1000 evaluation, alpha=0.1: 0.0996, sd 0.0052.
- 3.3 ImageNet hierarchical graph distance, ResNet152, n=30000, 20000 evaluation, alpha=0.05: 0.0499, sd 0.0011.
- 3.4 Natural Questions F1 risk, DPR retriever-reader, n=2500, 1110 evaluation, alpha=0.3: 0.2996, sd 0.0150.
- Baselines: essentially none (the claim is validity vs. nominal alpha and size histograms).

## Why it matters here
- The multilabel FNR loss L = 1 - |Y intersect C|/|Y| (Sec 1 and Eq. 7) is the omitted-label-mass loss with a *uniform* label distribution over the label set Y. Replacing the uniform weights with soft-label probabilities pi gives L = 1 - sum_{y in C} pi(y), which satisfies the Theorem 1 conditions (monotone in lambda, bounded by 1, L(lambda_max) = 0). So "CRC of omitted mass" is covered by this paper once soft labels are the targets (the project's own assessment, consistent with the dossier).
- Exchangeability is the only distributional assumption; the loss may be random given x, which is what allows a k-annotation soft label as the loss input as long as the pair (x_i, annotation draw) is exchangeable across items. INFERRED: if pi-hat_k is a without-replacement subsample of a fixed finite panel, then E[1 - sum_{y in C(x)} pi-hat_k(y)] equals the full-panel loss for any C fixed by x, which is the project's "B4 unbiasedness" statement.

## Limitations
Marginal expectation, not conditional on x; no group/annotation structure; coverage-style guarantee at the level of the exchangeable draw of data points; tightness only up to O(1/n) and the factor 2B/(n+1) in Theorem 2.
