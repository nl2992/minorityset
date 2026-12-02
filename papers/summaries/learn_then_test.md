# Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control (Angelopoulos, Bates, Candes, Jordan, Lei)

Key `learn_then_test`. arXiv 2110.01052v5 (29 Sep 2022 in the extraction; the text header says October 3, 2022). Published version: Annals of Applied Statistics 2025 per the author record; UNVERIFIED from the extracted text (no venue line). Source `papers/extracted/learn_then_test.txt` (2,249 lines, includes appendices).

Read depth: Sec 1-5 READ (Sec 2 in full; Sec 3.1-3.2 and 3.4/4 read for setting and numbers, Sec 3.3 and 4 skimmed); Appendix headings and Appendix F (uniform concentration) skimmed only; proofs NOT read.

## Framework
- Goal (Sec 1.1, Definition 1): an (alpha, delta)-risk-controlling prediction (RCP) requires **P(R(T_lambda-hat) <= alpha) >= 1 - delta**, a high-probability statement over the calibration draw, for a possibly non-monotone risk R and multi-dimensional lambda. Contrast with CRC's expectation guarantee.
- Procedure (Sec 2.1): grid Lambda, null H_j: R(lambda_j) > alpha, a finite-sample p-value per lambda, then an FWER-controlling algorithm; any lambda in the returned set is valid.
- Theorem 1 (Sec 2.1): if p_j stochastically dominates uniform under H_j and A controls FWER at delta, then P(sup_{lambda in Lambda-hat} R(lambda) <= alpha) >= 1 - delta.
- p-values (Sec 2.2, Prop 1): Hoeffding-Bentkus p-value for losses in [0,1] using empirical risk; CLT p-values for unbounded losses (Appendix B, asymptotic only). Requires i.i.d. calibration data (Sec 1.1), not just exchangeable.
- FWER algorithms: Bonferroni (Prop 2), fixed-sequence testing and multi-start (Alg. 1, Prop 3-4; exact FWER delta if null p-values uniform), sequential graphical testing (Alg. 2, Prop 5, from Bretz et al.). Learned ordering via split fixed sequence testing (Appendix D).
- **Multiple risks** (Sec 2.4, Prop 6): to control R_1..R_m at levels alpha_1..alpha_m simultaneously, take p_j = max_l p_{j,l}. This covers a finite family of group-wise risks, each needing its own tested expectation with i.i.d. data.
- Uniform concentration alternative (Sec 2.5, Prop 7; Appendix F): valid but "practical performance ... quite poor".

## Experiments (Sec 3-4)
- 3.1 MS COCO multilabel FDR: n=4000 calibration, 1000 validation, alpha=0.2, delta=0.1, 100 splits (Fig 3); Fixed Sequence gives larger sets than Uniform/Bonferroni in set-size quantiles (Fig 3 table: 99% quantile 12 vs 11).
- 3.2 ImageNet selective classification: 5K calibration, 45K validation, alpha=0.15, delta=0.1 (Fig 4).
- 3.3 MEPS selective regression (MSE): 15,784 points, 3,946 calibration and 3,946 validation, alpha=delta=0.1 (Sec 3.3).
- 3.4 CIFAR-10 OOD plus coverage: alpha_1=0.05, alpha_2=0.01, delta=0.1, 1000 splits (Fig 6).
- 4 Instance segmentation mIOU/coverage/recall with alpha=(0.5,0.5,0.25) or (0.5,0.5,0.75), delta=0.1.
- Baselines: uniform concentration, Bonferroni, "empirical risk < alpha" (naive; Appendix A, which shows it violates risk control).

## Limitations (Sec 5, stated)
"all the guarantees in this paper are marginal ... we cannot guarantee that the errors are balanced over different strata ... such as object class, race, sex"; extending to errors balanced across strata is called "an open direction of great importance" (Sec 5). Orderings must be chosen without looking at calibration data; SGT graphs are hand-designed.

## Relevance to MinoritySet
- Gives the high-probability (alpha, delta) version of omitted-mass control; the project's mean-risk claims need only CRC, and any "with probability 1 - delta over calibration" claim is already LTT.
- Needs i.i.d. data and a bounded loss; soft-label losses in [0,1] qualify.
- Prop 6 gives a simultaneous multi-risk template; the Sec 5 statement is the authors' own acknowledgment that stratum-level (group) control is not delivered by the paper. This leaves room for group-aware methods, but it is not unexplored by later work (see `docs/literature_review.md`).
