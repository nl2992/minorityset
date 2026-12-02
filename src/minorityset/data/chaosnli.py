"""ChaosNLI loader. Only aggregate label counts exist (100 annotations/item, no annotator ids),
so the estimand is the finite 100-annotation panel, not a population distribution."""
import json, pathlib
import numpy as np

def load_counts(path):
    ids, counts, old = [], [], []
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        ids.append(r["uid"]); counts.append(r["label_count"]); old.append(r.get("old_label"))
    return ids, np.asarray(counts, dtype=int), old

def subsample_counts(counts, k, rng):
    """k annotations per item drawn WITHOUT replacement from the item's panel (multivariate hypergeometric)."""
    return np.stack([rng.multivariate_hypergeometric(c, k) for c in counts])
