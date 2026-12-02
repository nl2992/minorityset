# Experiment tracker
| id | description | type | status | artifact |
|---|---|---|---|---|
| S0 | MinoritySet ChaosNLI pilot (real labels, synthetic predictor, CPU). | synthetic/CPU smoke | done | artifacts/tables/ |
| P1 | Pilot (real model outputs) | pilot | NOT STARTED | n/a |

Smoke result: Real ChaosNLI counts, SYNTHETIC predictor (sharpened, noisy), alpha=0.10, 100 reps (artifacts/tables/pilot_smoke.csv). E1: majority-label CP (B1) omits **24.5% (MNLI-m) / 23.6% (SNLI)** of human label mass; contested-item omission 31%/41%. E2: standard CRC on k-annotation soft labels (B4) controls omitted mass at 0.099-0.101 for **every k from 1 to 20** with the same set size as the full-panel oracle (1.91 vs 1.91, SNLI 1.52 vs 1.53). B2 (one random annotation) matches B4. So at the mean-risk level there is **no budget-efficiency gap** for a new method to close; only worst-group/contested-item control (contested loss 0.122 vs 0.100 at SNLI) remains.
