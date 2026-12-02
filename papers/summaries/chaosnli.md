# What Can We Learn from Collective Human Opinions on NLI Data? (ChaosNLI)

Key `chaosnli`. Nie, Zhou, Bansal. EMNLP 2020, pp. 9131-9143 (page header in extraction). Source `papers/extracted/chaosnli.txt`.

Read depth: Sec 1-6 (pp. 9131-9140) READ in full; appendices A (interfaces), B (hyperparameters), D (label statistics) NOT in the extraction.

## Dataset
- 100 new annotations per item, 464,500 in total (abstract; Sec 1). Items: 1,532 alphaNLI dev (all), 1,514 SNLI-dev subset, 1,599 MNLI-m dev subset (Table 2); abstract's "3,113 examples in SNLI and MNLI" = 1,514 + 1,599.
- SELECTION (critical for MinoritySet): the SNLI and MNLI subsets are items "whose majority label agrees with only three out of five individual labels" in the original data (Sec 3.1 and footnote 4), chosen "intentionally ... to highlight the factor of human disagreement". So ChaosNLI-S/M are NOT random samples of SNLI/MNLI. alphaNLI is the full dev set (2-way choice).
- Crowd: Mechanical Turk with ParlAI (Sec 3.2). Turkers retained: 1,903 (alpha), 1,639 (S), 1,744 (M) (Table 1). Quality control: onboarding test, 10-12 training items, hidden 10% unanimous items, block below 75% (Sec 3.3). Single-turker accuracy on unanimous items converges to ~92% (Sec 3.3, Fig 2).
- The paper describes released labels as 100 annotations per item; it says nothing about releasing annotator identifiers. "Counts only, no annotator ids" is the project's reading and should be checked against `external/ChaosNLI`.

## Findings (numbers)
- Majority label changed vs original: 10.64% (alpha), 24.97% (S; 3.78% of the whole SNLI dev), 31.77% (M; 5.08% of the whole MNLI-m dev) (Table 2).
- Entropy histograms (Fig 3): alphaNLI U-shaped; S and M unimodal, M skewed to higher entropy. Pilot (Sec 4, footnote 7): 100 SNLI items where all five original annotators agreed have mean entropy 0.31 (50 labels each) against 0.80 on ChaosNLI-S.
- Model vs human distribution (Table 5): best model JSD > 0.2 (RoBERTa-large 0.2128 / 0.221 / 0.3112 on alpha / S / M) against "Est. Human" JSD 0.0421 / 0.0614 / 0.0695 and KL 0.0373 / 0.0411 / 0.0381; chance JSD 0.3205 / 0.383 / 0.3023. Many models do not beat chance on JSD/KL (Sec 5.3).
- "Est. Human" = a second, disjoint pool of annotators giving another 100 labels on 200 random items per subset (Sec 5.2, footnote 8): an explicit 100-vs-100 panel-noise floor.
- Accuracy and JSD fall with entropy (Sec 5.4, Fig 4-5): near-solved high-agreement bins, roughly 0.5-0.6 accuracy in the lowest-agreement bin.

## Models / baselines
BERT, XLNet, RoBERTa (base and large), BART, ALBERT, DistilBERT, trained on SNLI+MNLI (>900k pairs) or alphaNLI train (169,654) (Sec 5.1). No uncertainty or calibration method beyond softmax.

## Assumptions and limitations
- The 100-label empirical distribution stands in for "the distribution over human opinions" (Eq. 4, Sec 5.2). Support for this is only the 100-vs-100 JSD of Table 5.
- Roughly 1.6-1.9k turkers per subset, each item rated by 100 of them; annotator-level structure (systematic perspectives) is not analysed.
- English only; low-agreement selection for S and M.

## Relevance
Only real-data source in the project. Consequence: contested-item results on ChaosNLI-S/M are conditioned on a slice that is itself defined by low original agreement (Sec 3.1 fn 4). The 100 labels are the finite panel; there is no larger population to calibrate against, and there are no annotator groups in the paper.
