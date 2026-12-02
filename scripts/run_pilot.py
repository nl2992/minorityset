"""CPU pilot on real ChaosNLI counts with a SYNTHETIC predictor (no model predictions exist yet).
Compares B1 (majority CP), B2 (one-annotation CP), B4 (CRC on k-annotation soft labels) by omitted mass."""
import csv, pathlib, sys
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"src"))
from minorityset.data.chaosnli import load_counts, subsample_counts
from minorityset.methods.crc import omitted_mass, crc_threshold, split_conformal_majority, one_annotation_conformal

def synth_predictor(counts, rng, sharp=1.5, noise=1.0):
    pi = counts / counts.sum(1, keepdims=True)
    z = sharp * np.log(pi + 0.02) + noise * rng.normal(size=pi.shape)
    z -= z.max(1, keepdims=True); p = np.exp(z); return p / p.sum(1, keepdims=True)

def run(name, counts, alpha=0.10, budgets=(1, 2, 5, 10, 20), reps=100, seed=0):
    rng = np.random.default_rng(seed); rows = []
    p_all = synth_predictor(counts, rng); pi_all = counts / counts.sum(1, keepdims=True)
    maj = counts.argmax(1); hard = pi_all.max(1) < 0.6   # "contested" items = minority-interpretation proxy group
    for rep in range(reps):
        perm = rng.permutation(len(counts)); cal, te = perm[: len(perm)//2], perm[len(perm)//2:]
        def ev(t, method, k):
            L = omitted_mass(p_all[te], pi_all[te], t); size = (p_all[te] >= t).sum(1)
            rows.append([name, alpha, method, k, rep, L.mean(), L[hard[te]].mean(), size.mean(), (L > 0).mean()])
        ev(split_conformal_majority(p_all[cal], maj[cal], alpha), "B1_majority_CP", 0)
        ev(one_annotation_conformal(p_all[cal], counts[cal], alpha, rng), "B2_one_annotation_CP", 1)
        for k in budgets:
            ph = subsample_counts(counts[cal], k, rng); ph = ph / k
            ev(crc_threshold(p_all[cal], ph, alpha), "B4_CRC_softlabel", k)
        ev(crc_threshold(p_all[cal], pi_all[cal], alpha), "ORACLE_full_panel_CRC", 100)
    return rows

if __name__ == "__main__":
    out = []
    for ds in ["snli", "mnli_m"]:
        _, counts, _ = load_counts(ROOT/"data/raw/chaosnli"/f"chaosNLI_{ds}.jsonl"); out += run(ds, counts)
    hdr = ["dataset","alpha","method","k","rep","omitted_mass","omitted_mass_contested","set_size","frac_any_omission"]
    p = ROOT/"artifacts/tables/pilot_smoke.csv"; p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", newline="") as f: w = csv.writer(f); w.writerow(hdr); w.writerows(out)
    import pandas as pd
    d = pd.DataFrame(out, columns=hdr)
    print(d.groupby(["dataset","method","k"])[["omitted_mass","omitted_mass_contested","set_size"]].mean().round(3).to_string())
