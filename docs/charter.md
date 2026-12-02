# Charter
Under a limited human annotation budget, can prediction sets preserve diverse human interpretations while controlling the risk of systematically excluding minority perspectives?

## Estimands
L(C,pi)=1-sum_{y in C} pi(y). With ChaosNLI (counts only, 100 annotations/item, **no annotator ids**) the target is the *finite 100-annotation panel*, not a population distribution. Coverage of one random annotation, expected omitted mass, per-item mass, worst-group mass, finite-panel coverage and population uncertainty are distinct.

## Theory / formal statements
Standard CRC (B4): with k-annotation subsample soft labels drawn without replacement, the calibration loss 1-sum_{y in C(x)} pihat_k(y) is an *unbiased* estimate of the full-panel loss for any set fixed by x alone. Hence the CRC threshold controls expected full-panel omitted mass at alpha under item exchangeability. This is implied by existing CRC theory and is **not** claimed as new. Worst-group (M3), adaptive allocation (M2: breaks plain exchangeability; needs separate dev/acquisition/certification data) and population-uncertainty bounds (M1) carry no guarantee yet.
