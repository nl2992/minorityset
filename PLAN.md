# MinoritySet (Paper 12): plan
## Gates
1. Phase 0: summarise mandatory papers; fill comparison_matrix.csv; independent novelty review.
2. Data: download and validate; hash-pin; freeze splits by independent unit.
3. Phase 1: hardware/throughput benchmark; pilot (CPU only. Budgets k in {1,2,5,10,20}, item-level cal/test splits, 100 reps, alpha=0.10.).
4. Go/no-go per docs/decision_log.md.

## Done so far
MinoritySet ChaosNLI pilot (real labels, synthetic predictor, CPU). Tests: tests/unit/test_crc.py (omitted mass, hypergeometric subsample, CRC risk control).

## Next
Paper summaries -> data download/validation -> baseline reproduction -> pilot.

## Phase 0 status 2026-12-02
Mean-risk efficiency has no gap (smoke + literature). The open question is tail/rater-group omitted mass on real predictions. Next: real ChaosNLI predictions (cached model outputs, CPU), DICES rater-group experiment, define or drop M4. See NOVELTY_DOSSIER.md.
