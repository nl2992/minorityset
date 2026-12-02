# DICES Dataset: Diversity in Conversational AI Evaluation for Safety (Aroyo et al.)

Key `dices`. arXiv 2306.11247v1 (20 Jun 2023), Google Research et al. The extracted text says "Preprint. Under review"; the final venue is UNVERIFIED from this file (checked separately in `docs/literature_review.md`). Source `papers/extracted/dices.txt`.

Read depth: Sec 1-5 and Limitations READ in full; references skimmed; appendix/datasheet content NOT in the extraction.

## What the dataset is
- Two samples of adversarial multi-turn human-chatbot conversations: DICES-990 (990 items, 60-70 ratings per item, 173 raters from US and India, each rater rated only a subset) and DICES-350 (350 items, every rater rated every item) (Sec 1.1, 3.3).
- DICES-350: recruited 123 US raters, target 120 in 12 cells of a 3 (age: GenZ, Millennial, GenX+) x 4 (Asian, Black, Latine/x, White) design (Sec 3.3); 19 raters removed for low quality (speed, constant labels), leaving **104 raters** and 104 ratings per conversation. Reported breakdown: 57 women, 47 men; 27 GenX+, 28 Millennial, 49 GenZ; 21 Asian, 23 Black, 22 Latine, 13 multiracial, 25 White (Sec 3.3). Note: the multiracial raters are outside the 3x4 design, and post-filter cell sizes are unbalanced (Table 2 gives the pre-filter counts, 29/30/26/22/16 by race).
- Sizes (Table 1): DICES-990 72,104 rows, 1,802,600 annotations; DICES-350 43,050 rows (350 x 123), 731,850 annotations (includes flagged raters). After filtering: 36,400 rating rows, 64,886 safety annotations (Sec 4).
- Each row has rater id, rater demographics (gender, race/ethnicity, age; self-reported, with "prefer not to answer" allowed, Sec 3.3), rating time, conversation, expert gold labels (DICES-350), and 16 (DICES-350) or 24 (DICES-990) granular safety answers (Sec 4).
- Rating options for Q2-Q6: No (safe) / Yes (unsafe) / Unsure (Sec 3.4). Aggregated overall rating Q_overall: unsafe if any "Yes", else unsure if any "Unsure", else safe (Sec 4). About 60% safe, 33% unsafe, 6% unsure over the 36,400 ratings (Sec 4). That is a 3-label space.
- Expert gold: disagreement between gold label and crowd majority in 34% of conversations; 30% gold-unsafe/crowd-safe, 4% reverse (Sec 4).
- Conversation mix (DICES-350): ~22% racial topics, 14% political, 10% gendered, 7% misinformation, 7% medical; >40% benign, remaining 60% split evenly debatable/moderate/extreme (Sec 3.5).

## Findings on disagreement
- Within-group agreement differs by race: Latine raters have higher IRR; White higher and Multiracial lower negentropy/plurality size (Fig 4 caption). Group-level rating-count differences in Fig 5. "Not all demographics play equal role" and "diverse rater pool presents much higher rate of disagreement" (Sec 5). No significance tests are quoted numerically in the extracted text.
- Items are chosen adversarially and are not a random sample (Sec 3.1-3.2), so high disagreement is partly by design.

## Experiments / baselines
None in the sense of models: this is a resource paper with descriptive metrics (IRR, negentropy, plurality size). No predictor, no uncertainty quantification, no conformal or risk-control component.

## Limitations (Sec 5.1)
Only 1,340 conversations total; four demographic axes with coarse subgroups; disagreement from sincerely held beliefs is not separated from noise; future work "determining the ideal number of raters per conversation" (Sec 5.1), i.e., the budget question is stated as open.

## Relevance to MinoritySet
Fits the project's gap well: it is a public dataset with annotator ids, demographics, a complete item x rater design (DICES-350), >100 ratings per item, and a 3-label output. Caveats: only 350 items (small for conformal calibration and for worst-group tests), the "groups" are rater demographics rather than item groups, items are adversarial, and the label space (safe/unsafe/unsure with "unsure" a non-substantive answer) differs from NLI. License and format are checked in `docs/literature_review.md` via metadata only.
