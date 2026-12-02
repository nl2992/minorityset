# Stop Measuring Calibration When Humans Disagree (Baan, Aziz, Plank, Fernandez)

Key `stop_measuring_calibration`. EMNLP 2022, pp. 1892-1915 (page header in extraction). Code: github.com/jsbaan/calibration-on-disagreement-data (footnote 1; cloned in `external/`). Source `papers/extracted/stop_measuring_calibration.txt`.

Read depth: Sec 1-6, Limitations, Appendix B-E READ; Appendix A and the long figure-caption pages (Fig 4-15) skimmed.

## Formulation
- Setup (Sec 2): for instance x, annotators draw labels i.i.d. from Categorical pi(x); MLE estimate pi-bar(x) is relative label frequency. Majority gold y* = argmax pi-bar.
- Claim (Sec 3): an oracle that outputs pi(x) has accuracy 1 against the majority label yet confidence < 1 where humans disagree, so ECE flags it as miscalibrated; calibration to the majority is "a bad estimate of correctness to calibrate against".
- Proposal (Sec 4, Eq. 4-7): instance-level calibration Pr(Y=c|X=x) = f_c(x), measured by EntCE(x) = H(f(x)) - H(pi-bar(x)) (Eq. 5), RankCS (Eq. 6), DistCE(x) = TVD(f(x), pi-bar(x)) (Eq. 7).
- No theorem with a numbered statement; the argument in Sec 3 is a short pathology argument, TVD properties are in Appendix E (Eq. 9-10).

## Experiments (Sec 5, only ChaosNLI-SNLI and OOD ChaosNLI-MNLI in App. B.2)
- RoBERTa fine-tuned on SNLI (Desai and Durrett recipe), 3 seeds (Table 1). ChaosNLI N = 4,645 across the three subsets, T = 100 votes, C = 3 (Sec 5.1; the "C=3" is stated for NLI although alphaNLI is 2-way).
- Table 1 (ChaosNLI-SNLI): RoBERTa acc 0.74, ECE 0.14, RankCS 0.62, E|EntCE| 0.30, E[DistCE] 0.26; RoBERTa-TS acc 0.74, ECE 0.03, RankCS 0.62, E|EntCE| 0.21, E[DistCE] 0.22; Oracle acc 1.00, ECE **0.25**, all human-calibration metrics 0.00.
- Temperature scaling temperature 2.0, tuned on the test set as an "oracle temperature" (App. C).
- "As good as it realistically gets" control (Sec 5.2, Fig 2, Table 2): subsample **20 votes** per item to build two noisier human-MLE classifiers H1/H2, evaluate against the 100 votes. KL between DistCE error distributions: H1 vs H2 0.004 (TVD 0.022); H1 vs RoBERTa 0.688 (TVD 0.500); H1 vs RoBERTa-TS 0.611 (TVD 0.454). Text says RoBERTa is 150-170x further than the control group.
- Classwise-ECE (App. D, Table 5): RoBERTa 10%, TS 5%, Oracle 16%.

## Assumptions and limitations (Limitations section)
- Needs a reliable estimate of the human distribution; "Most datasets do not provide this"; authors call for "a better understanding of how many annotations are required for good estimates of human uncertainty" (Limitations).
- One distribution governing all annotators is "a simplification"; sub-populations may exist and the marginal "is not representative of individual components" (Limitations).
- Distinguishing inherent disagreement from noise is open.
- INFERRED: the H1/H2 control evaluates 20-vote subsamples against the 100 votes that contain them, so it is not an independent test; and it is a label-distribution-estimation statement, not a statement about prediction-set risk.

## Relevance to MinoritySet
Supports (i) the finite-panel framing (target the 100-label distribution), (ii) the idea that 20 votes already approximate the 100-vote distribution (DistCE KL 0.004 between two 20-vote classifiers; this is evidence for a flat budget curve at k~20 for distribution estimation, consistent with the smoke result), (iii) the sub-population caveat that motivates group-aware control. It contains no conformal or risk-control component and no set-valued prediction. It also explicitly leaves "how many annotations are required" open, which is the budget question MinoritySet asks, though for calibration metrics rather than prediction sets.
