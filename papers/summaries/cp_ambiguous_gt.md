# Conformal prediction under ambiguous ground truth (Stutz et al.)

Key `cp_ambiguous_gt`. arXiv 2307.09302v2 (24 Oct 2023), Google DeepMind. Venue status: TMLR 2023 (stated in the README of the official repo `external/uncertain_ground_truth`; the extracted text itself carries no venue line). Source: `papers/extracted/cp_ambiguous_gt.txt`. The extraction ends at the references: appendices A-C (including the alpha=0.1 dermatology results and extra qualitative figures) are NOT available and unread.

Read depth: main text Sec 1-5 READ in full; references skimmed; appendices NOT read.

## Problem and estimand
- Calibration labels are usually voted (one-hot P_vote), so CP only guarantees coverage w.r.t. P_vote (Sec 1, Eq. 1).
- They build an aggregated label distribution P_agg(Y|X) from annotator opinions B_i (Sec 3.1) and guarantee **aggregated coverage** P_agg(Y in C(X)) = E_X E_{Y~P_agg(.|X)} 1[Y in C(X)] (Eq. 9). It is marginal over examples and classes: "in ambiguous cases, the prediction set C(X) might cover only part of the classes with non-zero plausibility" (Sec 3.1, after Eq. 9).
- Guaranteeing coverage against the true P(Y|X) is called impossible because it is never observed (Sec 1, Contributions); the guarantee is w.r.t. P_agg only.
- Single-label aggregation: P_agg = vote fractions p_k/p (Sec 3.1, bullet 1). Partial rankings: inverse rank normalisation, Eq. 6.

## Method
- Monte Carlo CP (Alg. 1): sample m labels Y_i^j ~ lambda_i per calibration example, pool the n*m conformity scores, take the quantile floor(alpha m (n+1)) - m + 1 over mn (Eq. 10/13). Score E(x,k)=pi_k(x) (Sec 2.1).
- ECDF Monte Carlo CP (Alg. 2): split calibration at l; m samples on the first part, one sample on the second; averaged p-values (Eq. 16); ECDF F-bar on the second part with DKW upper band F-bar+ (Eq. 14-15); C = {k : F-bar+(rho-bar_k) > alpha} (Eq. 17).

## Theorems and assumptions (stated in prose, no numbered theorem)
- Assumption: (X_i,B_i) and the test point (X,B) are exchangeable (Sec 3.1). P_agg must be sampleable. Nothing is claimed about how P_agg relates to truth. Footnote 3 (Sec 3.1): P_agg -> P as p -> infinity only if expert labels are i.i.d. from P.
- m=1: standard split CP on (X_i,Y_i^1) ~ P_agg, coverage >= 1-alpha (Sec 3.2).
- m>=2: the pooled calibration set repeats each X_i, exchangeability breaks, and the guarantee is **1-2alpha** via averaging dependent p-values (Ruschendorf 1982; Meng 1994) (Sec 3.3 after Eq. 12). Empirical coverage is ~1-alpha (Fig 5, Fig 10).
- Alg. 2: coverage >= (1-alpha)(1-delta) via DKW; requires **i.i.d.** examples on the second split (Sec 3.4, Eq. 14-15). Table 1 summarises the three variants.
- Marginal only: "only provide unconditional coverage guarantees ... and not ... P_agg(Y in C(X)|X=x) >= 1-alpha" (Sec 5, last paragraph). Footnote 1 (Sec 1): only exchangeable, not i.i.d., samples from P_agg(.|X) are available, so no concentration bounds on per-x coverage.
- Distribution shift is left as an extension (Sec 5, cites Tibshirani 2019).

## Experiments
- Toy 3-class Gaussian mixture (Sec 2.2, Fig 3-5, 8): voted-label CP under-covers true labels (Fig 3 bottom); MC CP with m=10 reaches the 95% target (Fig 4).
- Main: skin-condition classification (Liu et al. 2020 data), 1949 test examples, 419 classes, up to 6 images, dermatologist partial rankings; classifier top-3 accuracy 72.6% against the voted label (Sec 4.1). Target 1-alpha = 73% (alpha=0.1 in the appendix, unread).
  - Voted-label CP: aggregated coverage 62% against voted coverage 73% at a 73% target (Fig 9, Sec 4.1). Abstract: "calibrated for 72% coverage, it falls short by on average 10%".
  - 100 random calibration/test splits, m=10 (Fig 10): average set size ("inefficiency") 2.66 (voted CP), **4.57** (MC CP), **4.54** (ECDF MC CP) (Fig 10 bottom row; text Sec 4.1).
  - Fig 11: aggregated coverage 0.41 -> 0.79 and 0.40 -> 0.60 on two example items.
- Multi-label MNIST variant (Sec 4.2, Fig 12): target 90%, base model 58.8% aggregated coverage, average inefficiency 6.13.
- Augmentation/robustness (Sec 4.3, Fig 13): MobileNetV2, 71.3% top-1 on first 5k ImageNet test examples, 60.2% on 25 AutoAugment copies; average inefficiency clean/augmented 3.41/4.32 (standard CP), 6.37/9.91 (m=2), 9.51/17.35 (m=10), assigned from the panel order in the Fig 13 extraction (panel-to-m mapping is read from layout, treat as approximate).
- Baselines: only CP on voted labels. No soft-label thresholding, no CRC, no annotation-budget sweep, no group analysis. Dermatology data is not public (Data availability).

## Limitations (stated, and flagged inferences)
- Guarantee is w.r.t. the chosen aggregator only; 1-2alpha for m>=2; ECDF variant costs a split and needs i.i.d.; marginal only; no group conditioning (Sec 5; the Broader Impact paragraph notes demographic effects are not examined).
- INFERRED (not in the paper): the paper treats B_i as given. With few annotations per item lambda_i is a noisy estimate and nothing is said about the gap to the full-panel distribution.
- INFERRED: with m -> infinity the Monte Carlo coverage equals 1 minus the expected omitted lambda-mass, so aggregated coverage at level 1-alpha is the same quantity as the MinoritySet mean omitted-mass risk. This is the project's reading of Eq. 9, not a statement in the paper.

## Relevance to MinoritySet
Overlap with the mean-risk estimand is very high (it is the B5/B6 comparator). Not covered: annotation budget k, contested-item or group-conditional control. See `docs/literature_review.md`.
