# Diversity-Aware Annotation for Conversational AI Safety (Parrish, Prabhakaran et al.)

Key `diversity_aware_annotation`. Third Workshop on Safety for Conversational AI @ LREC-COLING 2024, pp. 8-15 (page header in extraction); workshop paper. Source `papers/extracted/diversity_aware_annotation.txt`.

Read depth: whole main text (Sec 1-5, Ethics, Limitations) READ; references skimmed; Appendices A-C (harm types, effect of unseen harm types, threshold sensitivity) NOT in the extraction.

## Problem and method (Sec 2)
- Goal: capture diverse rater perspectives under a rater budget. Protocol components: target policy (metric to optimise), diversity requirements (which rater pool best serves the policy given item content labels), assignment policy (share of raters per item from key groups), refinement (iterate) (Sec 2).
- Up-sampling a group, rather than assigning content wholly to one group, keeps debatable items visible and allows iterative re-assessment (Sec 2).
- Contrast with jury learning (Gordon et al. 2022): that one models raters rather than assigning them, is single-step, and takes a user-supplied diversity target (Sec 2, related work).
- This is a heuristic with no statistical guarantee and no risk-control statement.

## Experiment (Sec 3)
- Data: DICES-350, "each annotated for safety by 120 human raters" (Sec 3.1; the DICES paper reports 104 after filtering, a 123 vs 120 vs 104 inconsistency across papers that should be reconciled from the data itself).
- Pilot/test: 50 pilot items, 300 test items. In the pilot, group items by expert harm-type label and find the demographic group with the highest "unsafe" rate per harm type. For each test item, sample only **5 raters**, at least 3/5 from that group, others random; without replacement; if the harm type was unseen in the pilot, random sampling (Sec 3.1).
- Baseline: stratified random pooling of 5 raters (pool already stratified by race, gender, age, so "this random sampling setting already prioritizes diversity", Sec 3.1).
- Gold: from all 120 raters; an item is gold "unsafe" if >=10% of raters flagged it, which makes 92% of the items gold-unsafe ("rather unbalanced", footnote on Sec 3.1). Prediction: an item is flagged if at least one of the 5 raters flags it.
- 1,000 iterations of random pilot/test splits (Fig 1).
- Results (Table 1, means over 1,000 runs, % of the 300-item test sets): baseline TP 73.4, TN 5.0, FP 2.7, FN 18.9, recall 79.5 +- 2.3, precision 96.5 +- 1.0; diversity-aware TP 76.6, TN 4.8, FP 3.0, FN 15.7, recall 83.0 +- 2.2, precision 96.3 +- 1.0; gain recall +3.5 (text: 3.54), precision -0.2. Recall improves in 84.6% of iterations; precision is worse in only 55.3% (Sec 3.2, Fig 2). The "+- " values are labelled standard error in the caption but are the spread across iterations.
- Cost claim (Sec 4): full DICES-350 is ~42k annotations; the protocol needs ~7.5k (50 x 120 pilot + 300 x 5), about 18% of the cost, and "captures over 83%" of unsafe items.

## Assumptions and limitations (Sec 4, Limitations)
- Demographic groups carry the relevant perspective; item content labels (harm types) exist (Sec 4 "Content categories": "such manual qualitative labels are not always available").
- Single dataset, single target policy (recall), static pilot, simulation only (Limitations).
- INFERRED weaknesses: with 92% positives the recall target is easy; the 1,000 resamples reuse the same 350 items so the iterations are not independent evidence; pilot items are drawn from the same 350 items (test items are disjoint within an iteration, but the group-sensitivity estimates are only 50 items); no uncertainty set, no calibration.

## Relevance to MinoritySet
It is the closest *annotation-allocation* prior art on the exact DICES-350 data: a group-targeted allocation of a limited annotation budget, with pilot/test separation, evaluated against a full-panel gold. It differs: the target is a flag-recall heuristic for items rather than omitted label mass in a prediction set, there is no guarantee, no predictor, no conformal/CRC calibration. It supplies a B10 comparator design (5 raters/item, 3 from the key group) and strong evidence that DICES-350 has been used for budget-allocation questions already.
