# Literature review (Phase 0)

Status: Phase 0 literature work done for the seven mandatory papers (summaries in `papers/summaries/`, matrix in `papers/comparison_matrix.csv`) plus a web search for missed work. The search is **not exhaustive**: about ten queries through one search tool, abstract-level verification via arXiv abs pages only, no direct ACL Anthology, OpenReview or PMLR index search, no Google Scholar citation trace. Nothing below should be read as "no prior work exists".

Nothing in this file changes the classification in `NOVELTY_DOSSIER.md` (all items Unverified, nothing Potentially novel yet).

## 1. Landscape

1. **Human label variation as a target.** ChaosNLI (EMNLP 2020) supplies 100 labels per item and shows models miss the human distribution (JSD above 0.2 vs 0.04-0.07 between two human panels, Table 5). Baan et al. (EMNLP 2022) argue for instance-level calibration to the human distribution (DistCE, Eq. 7). Crowd-Calibrator (COLM 2024) and Tao et al. 2026 (arXiv 2603.22879) continue the soft-label calibration line. This is the soft-label calibration the project already treats as established.
2. **Conformal prediction with ambiguous or noisy calibration labels.** Stutz et al. (TMLR 2023) give Monte Carlo CP for aggregated coverage. Follow-ups: Caprio et al. credal regions (TMLR 2025), a conformal e-prediction treatment (Gauthier, Bach, Jordan, arXiv 2503.13050), an astrophysics application (Walls et al., accepted RAS Techniques and Instruments). Label-noise robustness: Einbinder et al. (arXiv 2209.14295), Sesia et al. (arXiv 2309.05092), Penso et al. (COPA 2025). These treat annotator disagreement as noise around a single true label, which is a different estimand.
3. **Risk control beyond coverage.** CRC (expectation, exchangeable) and LTT (high-probability, i.i.d.) both give omitted-mass-type control for bounded monotone losses; both state marginal guarantees only (LTT Sec 5), though CRC Sec 4.2-4.3 already include quantile-risk and multi-risk extensions.
4. **Group-conditional risk control.** Recent preprints: Blot et al. (arXiv 2406.17819), Aldirawi and Guo (arXiv 2611.10472, Nov 2026), Combes et al. (arXiv 2610.35035, Oct 2026). All condition on known item groups.
5. **Evaluating CP against annotator disagreement.** Hagos and Lundstrom (WACV 2026) find weak correlation between CP set size and annotator label diversity; the cervical atypia study (arXiv 2505.08845, preprint) finds CP sets disagree with expert label sets; Urbinati et al. (Findings EMNLP 2025) use CP uncertainty per annotator demographic group as a bias probe.
6. **Annotation allocation for diversity.** Parrish et al. (LREC-COLING workshop 2024) simulate a pilot-then-group-upsample protocol on DICES-350; van der Meer et al. (EMNLP 2024) choose annotators actively to approximate human judgment distributions; crowd-budget allocation (BUOCA, arXiv 1901.06237) is the classical line.

## 2. Closest competitors and precise differences

| Competitor | What it does | Precise difference from the MinoritySet estimand |
|---|---|---|
| Stutz et al. B5 | Calibrates a threshold on pooled sampled pseudo-labels; guarantee on P_agg(Y in C(X)) | Their aggregated coverage equals one minus expected omitted lambda-mass (Eq. 9, same quantity as `1 - sum_{y in C} pi(y)`; the code's `aggregated_coverage` literally computes `sum(prediction_sets * distributions)`). The mean-risk estimand is the same. Differences are only the finite-sample correction (1-2alpha for m>=2 vs CRC's alpha with a +B/(n+1) term). |
| Stutz et al. B6 | ECDF-corrected p-values | Paper guarantees (1-alpha)(1-delta) through a DKW upper band (Eq. 15). The released code does a plain ECDF without the band (see Sec 4), so the code gives the approximate version. |
| CRC (Angelopoulos et al. 2024) | Mean of any monotone bounded loss | Soft-label omitted mass is an instance (FNR with soft weights). Quantile-risk (Prop 4) already controls P(item loss > alpha); multi-risk (Prop 5) already controls a family of risks. |
| LTT | High-probability control, multiple risks | Same loss, delta-version. |
| Aldirawi and Guo; Combes et al.; Blot et al. | Group-conditional CRC | Groups are item groups known at calibration. Overlap with M3 whenever groups are items or item attributes. Not combined with soft-label annotator panels in what I read (abstracts only). |
| Parrish et al. | Pilot + group upsampling of raters on DICES-350 | No sets, no loss with a guarantee, objective is flag recall against a gold threshold (>=10% unsafe, which makes 92% of items positive). The MinoritySet budget question is a different objective on the same data. |
| Einbinder, Sesia, Penso | CP with noisy calibration labels | Target is the clean single label; not a label-distribution estimand. |
| Hagos and Lundstrom; cervical atypia | Empirical checks of CP vs annotator label sets | Diagnostic; no new calibration method; I read abstracts only. |
| Baan et al. | Instance-level calibration to human distribution | No sets; their 20-vote control (Table 2) is evidence that k about 20 estimates the 100-vote distribution well. |

## 3. Candidate methods vs the established methods

The documents I read define M1 (population-uncertainty bounds), M2 (adaptive allocation), M3 (worst-group control). **M4 is not defined in any file I read**, so I make no claim about it.

- **Mean omitted mass / budget efficiency.** Not viable. Existing smoke result (`docs/results.md`, SYNTHETIC predictor): CRC on k=1..20 subsample soft labels controls mean omitted mass at 0.099-0.101 with the full-panel oracle's set size. The reason is unbiasedness (`docs/mathematical_spec.md`), and it is consistent with Stutz et al.'s own setting where B_i is just whatever annotations exist. My independent check on the dermatology data (below) shows B5 and B6 hit their target mean aggregated coverage but not the contested items. Nothing at the mean level survives.
- **M3 (worst-group / contested-item control).** The theory is mostly pre-empted: CRC Prop 4-5, group-conditional CRC (three 2024-2026 preprints), LTT Prop 6. What could survive is an empirical or conceptual contribution, not a theorem: (a) groups defined by **raters** (DICES demographics) rather than by items, with per-group label distributions pi_g(x) estimated from a few raters, (b) showing that pooled-panel calibration (B4/B5/B6) misses a rater-group's omitted mass. (a) is not covered by anything I found, but the guarantee itself would be CRC Prop 5 with Gamma = rater groups. Verdict: **at best Incremental**, and only if the rater-group gap is large on real data.
- **Contested-item evidence already in hand.** On the SYNTHETIC ChaosNLI smoke result, contested loss 0.122 vs 0.100 mean (SNLI). On the real dermatology plausibilities (my replication, below), the most ambiguous decile (highest plausibility entropy) has aggregated coverage 0.554 for B5 against 0.731 mean, i.e. omitted mass about 0.45 vs 0.27. That is the exact miscalibration of a marginal guarantee; per-item tail control is CRC Prop 4 territory.
- **M2 (adaptive allocation).** The prior art for allocation exists (Parrish et al., van der Meer et al., BUOCA). A guarantee-preserving allocation (separate acquisition and certification data, per `docs/mathematical_spec.md`) is not something I found, but I did not search the sequential-testing or adaptive-sampling-for-conformal literature. UNVERIFIED. Since mean-risk efficiency has no gap (B4 flat in k), allocation gains can only appear for a group or tail objective, so M2 depends on M3 first.
- **M1 (population-uncertainty bounds).** The finite-panel target is exactly what makes B4 unbiased; M1 moves to a population target that the data cannot identify without annotator-level structure (ChaosNLI has none in the released counts; stated Limitations of Baan et al. note sub-populations). I cannot judge M1 without a definition in the repo; it also resembles Stutz Sec 3.1 footnote 3 (P_agg converges to P only under i.i.d. annotators).

Net: no candidate currently survives as a claimable novelty. The only live possibility is a **rater-group** version of M3 on a dataset with annotator ids, and the honest framing would be an empirical study using CRC with a multi-risk loss, not a new guarantee.

## 4. B5/B6 reproduction from the official code (CPU)

Repo `external/uncertain_ground_truth` at commit 98349d8f (unmodified; `git status` clean). Official environment is conda Python 3.9, jax 0.4.19, TensorFlow 2.12 (`environment.yml`), tested on Linux. Neither `jax` nor `absl` is installed here and I did not install anything.

What the code computes:
- `conformal_prediction.py`: split CP with threshold = quantile `floor(alpha (n+1))/n` (method `midpoint`) of the true-label scores, or rank-based p-values.
- `monte_carlo.py` B5: `sample_mc_labels` draws m labels per example from `smooth_labels` (jax categorical on log(p+1e-8)); `mc_conformal_quantile` uses the quantile `(floor(alpha m (n+1)) - m + 1)/(n m)` of the pooled mn scores (paper Eq. 10/13); `compute_mc_p_values` gives m p-value sets.
- B6 `compute_mc_ecdf_p_values`: splits calibration data at `split`; averaged MC p-values on the estimation half evaluated at one sampled label; **`combine_ecdf_p_values` returns the plain empirical CDF rank `count(val_p <= test_p)/n_val`**. The paper's Alg. 2 and Eq. 15-17 use the DKW upper band F-bar+ for the stated (1-alpha)(1-delta) guarantee; the code has no delta or band. The colab applies the band only for the illustrative Figure 7.
- `classification_metrics.aggregated_coverage` = sum over y in C of the given distribution, clipped to [0,1]. Per example this is `1 - omitted mass`.
- Data: `data/dermatology_*` (CC-BY per the repo license section) has 1,947 cases x 419 classes, not 1,949 as in the paper text. README says Models A-D but five prediction files (0-4) are present.

How I ran it: a numpy stand-in package for the few jax calls (shim in the session scratchpad; the repo was not edited, `PYTHONDONTWRITEBYTECODE` set) and the colab's dermatology protocol (`colab_mccp.ipynb`, `plot_conformal_prediction`, alpha=0.27, 50/50 splits, m=10, predictions0, IRN plausibilities from `colab_derm_data.ipynb`). The RNG differs from jax so numbers are not bit-identical. The official unit tests were not run (absl and jax missing).

| Method | Aggregated coverage | Voted coverage | Mean set size | Paper (Fig 9-10 / Sec 4.1) | Trials |
|---|---|---|---|---|---|
| Standard CP on voted IRN labels | 0.619 | 0.732 | 2.69 | 0.62 / 0.73 / 2.66 | 100 |
| B5 Monte Carlo CP | 0.731 | 0.821 | 4.60 | target 0.73 / 4.57 | 100 |
| B6 ECDF MC CP | 0.726 | 0.818 | 4.49 | target 0.73 / 4.54 | 100 |

The model top-3 accuracy against the IRN top-1 label came out at 0.7257, matching the paper's 72.6% (Sec 4.1). Conclusion: B5 and B6 reproduce on CPU with the same arithmetic (Sec 4.1 numbers within about 0.01 coverage and 0.03-0.2 set size), with the caveats above: a shimmed numpy path rather than jax, different RNG, 1,947 vs 1,949 cases, plain ECDF in B6. This is **adapted reproduction, not exact reproduction**. Adapting to ChaosNLI is mechanical: K=3, `smooth_labels` = counts/100, conformity scores = predictor softmax; the evaluation quantity is the same `1 - omitted mass`.

My own addition (not in the paper): average aggregated coverage over the 10% of test items with highest plausibility entropy: standard CP 0.385, B5 0.554, B6 about 0.55. Reported to show that mean control leaves the contested tail uncontrolled.

## 5. Missed prior work found by the web search

All entries verified at the arXiv abstract page (title, authors, date, venue note) unless marked. Search results are the engine's, not exhaustive.

| Item | Authors | Venue / year | URL | Overlap |
|---|---|---|---|---|
| Performance of Conformal Prediction in Capturing Aleatoric Uncertainty | Hagos, Lundstrom | WACV 2026 per abs page; arXiv 2509.05826 | https://arxiv.org/abs/2509.05826 | Empirical: CP set size vs annotator label diversity on four multi-annotator datasets. No method, no guarantee. |
| Are you sure? Measuring models bias in content moderation through uncertainty | Urbinati, Lai, Frenda, Stranisci | Findings of EMNLP 2025; arXiv 2509.22699 | https://arxiv.org/abs/2509.22699 | CP uncertainty per annotator demographic group (diagnostic). No guarantee. |
| Adaptive conformal classification with noisy labels | Sesia, Wang, Tong | arXiv 2309.05092 (no venue on page) | https://arxiv.org/abs/2309.05092 | Noisy calibration labels (CIFAR-10H). Noise, not distribution target. |
| Label Noise Robustness of Conformal Prediction | Einbinder, Feldman, Bates, Angelopoulos, Gendler, Romano | arXiv 2209.14295 (no venue on page) | https://arxiv.org/abs/2209.14295 | Noisy labels, incl. FNR-type losses. |
| Conformal Prediction of Classifiers with Many Classes based on Noisy Labels | Penso, Goldberger, Fetaya | COPA 2025 (PMLR) | https://arxiv.org/abs/2501.12749 | Uniform label noise. |
| Automatically Adaptive Conformal Risk Control | Blot, Angelopoulos, Jordan, Brunel | arXiv 2406.17819 (no venue on page) | https://arxiv.org/abs/2406.17819 | Group-conditional CRC as a special case (from search snippet, not verified in text). |
| Group-Conditional Conformal Risk Control: Exact Guarantees, Limits, and Overlapping Extensions | Aldirawi, Guo | arXiv 2611.10472, 7 Nov 2026 | https://arxiv.org/abs/2611.10472 | Exact group-conditional CRC for bounded monotone losses. Closest to M3 theory. |
| Macro Mondrian Conformal Risk Control | Combes, Coeurjolly, Derville | arXiv 2610.35035, 26 Oct 2026 | https://arxiv.org/abs/2610.35035 | Group-averaged CRC with weights for rare groups. |
| Conformalized Credal Regions for Classification with Ambiguous Ground Truth | Caprio, Stutz, Li, Doucet | TMLR 2025; arXiv 2411.04852 | https://arxiv.org/abs/2411.04852 | Same ambiguous-truth line; sets of distributions. |
| E-Values Expand the Scope of Conformal Prediction | Gauthier, Bach, Jordan | arXiv 2503.13050 (no venue on page) | https://arxiv.org/abs/2503.13050 | Lists ambiguous ground truth as an application; guarantee not read. UNVERIFIED. |
| Monte Carlo conformal prediction for radio galaxy classification under ambiguous ground truth | Walls, Barry, Mohan, Scaife | accepted RAS Techniques and Instruments; arXiv 2603.20000 | https://arxiv.org/abs/2603.20000 | B5 application with annotator soft labels. |
| Validation of Conformal Prediction in Cervical Atypia Classification | Hagos et al. | arXiv 2505.08845 (preprint) | https://arxiv.org/abs/2505.08845 | CP sets vs multi-expert label sets. |
| Conformal Set-based Human-AI Complementarity with Multiple Experts | Paat, Shen | AAMAS 2025 per abs page; arXiv 2508.06997 | https://arxiv.org/abs/2508.06997 | CP + multiple experts; selection of experts, not label distribution. |
| Annotator-Centric Active Learning for Subjective NLP Tasks | van der Meer, Falk, Murukannaiah, Liscio | EMNLP 2024; arXiv 2404.15720 | https://arxiv.org/abs/2404.15720 | Annotator selection under budget to approximate judgment distributions. |
| Crowd-Calibrator: Can Annotator Disagreement Inform Calibration in Subjective Tasks? | Khurana, Nalisnick, Fokkens, Swayamdipta | COLM 2024; arXiv 2408.14141 | https://arxiv.org/abs/2408.14141 | Calibration with crowd distribution; verified only via search snippet. |
| Confidence Calibration under Ambiguous Ground Truth | Tao, Luo, Dong, Xu | arXiv 2603.22879, Mar 2026 | https://arxiv.org/abs/2603.22879 | Soft-label calibration (established line). |
| Calibrate, Don't Retrain: Decomposing the Value of Annotator Disagreement in Cyberbullying Severity | Bisharat et al. | arXiv 2611.15010, Nov 2026; submitted to CSCW (not accepted) | https://arxiv.org/abs/2611.15010 | Calibration with disagreement and annotator demographics. |
| The Ghost Annotator: Human Label Variation in Content Moderation through Conformal Prediction | Lai, Urbinati, Frenda, Vernero, Stranisci | arXiv 2606.02911; **withdrawn** | https://arxiv.org/abs/2606.02911 | CP + annotator representations; withdrawn, treat as not citable. |
| BUOCA: Budget-Optimized Crowd Worker Allocation | (authors not checked) | arXiv 1901.06237 | https://arxiv.org/abs/1901.06237 | Per-task worker allocation under budget; seen only in search results. UNVERIFIED details. |

Searches that returned nothing relevant (not evidence of absence): DICES or POPQUORN with conformal/prediction sets (no result), perspectivist conformal prediction (closest hit is Stutz), multivalid conformal under label noise (no direct hit), Neyman allocation for label-distribution estimation (nearest hit: Neyman allocation for human evaluation with automatic scores, arXiv 2610.38282, not read).

## 6. DICES metadata (no data downloaded)

- Dataset repo `google-research-datasets/dices-dataset` (GitHub API: default branch main, last push 2024-07-16, `license: null` in the API). The repo README states "Google LLC licenses this data under a Creative Commons Attribution 4.0 International License."
- Format: `350/diverse_safety_adversarial_dialog_350.csv`; 350 conversations, 123 raters, each rater rated all items, 43,050 rows (README and paper Table 1). Column schema was not read (it is in the sub-directory README, not fetched).
- The paper reports 104 raters after filtering 19 for quality, and Parrish et al. use "120 raters"; three different rater counts across sources. The data must decide.
- Venue of DICES: Parrish et al. cite it as NeurIPS Datasets and Benchmarks 2023; the extracted arXiv text says "Under review".

## 7. Minimal real-data experiment

Question: does pooled-panel calibration (B4/B5/B6) leave a **rater-group** omitted mass above alpha, and does group-aware multi-risk CRC with a limited rater budget fix it, at what set-size cost?

Design (DICES-350, three labels safe/unsafe/unsure from `Q_overall`, groups = the 12 age-by-race cells or the 5 race cells, with the small-cell caveat that post-filter cell sizes are roughly 8-10 raters):
1. Item-level splits only (calibration vs test items; 350 items so use many repeated random splits and report spread; the statistical unit is the item).
2. For every item and every group g, the group panel distribution pi_g(x) from all that group's raters (the finite panel). Loss per group L_g(C,x) = 1 - sum_{y in C} pi_g(x,y).
3. Predictor: a cheap, frozen model producing 3-way probabilities (e.g. a small classifier on text; the rater data itself is the label). Hard cap on any LLM stage per the budget rules; none is required for the first run.
4. Methods: B1/B4/B5 pooled; group-aware multi-risk CRC (CRC Prop 5, sup over groups of per-group lambda); optionally Mondrian CRC per group. Budget k raters per item and group: random, group-stratified (Parrish-style), uniform; k in {1,3,5,10}.
5. Metrics on held-out items: mean and **worst-group** omitted mass against alpha, set size, calibration-set requirement, with the full-panel group distribution as the target. A result that settles the question: the pooled worst-group gap is within noise (kill M3), or it is above alpha by a margin larger than the split-to-split spread while group-aware CRC closes it at modest set size (M3 becomes an empirical contribution).

Risks of the experiment: n=350 items makes worst-group estimates noisy; "unsure" is not a perspective; adversarial item selection; rater groups are demographic proxies, not perspectives (DICES Sec 2).
