# Data readiness (probed 2026-12-02)

ChaosNLI downloaded with the repo's SHA-256-pinned script (HF earino/chaosnli @ eb7cc18d): snli 1,514, mnli_m 1,599, alphanli 1,532 items (4,645 total) under data/raw/chaosnli (gitignored). Official code cloned at external/: ChaosNLI 2a999dc4, calibration-on-disagreement-data 990e81ca, uncertain_ground_truth 98349d8f. DICES repo reachable, not downloaded (has rater ids and demographics: needed for real minority groups). **No existing model predictions are used yet; the pilot predictor is synthetic.**

Access probes were HTTP status checks of metadata endpoints only; licences and contents are not yet verified beyond what is stated.
