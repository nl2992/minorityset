"""Omitted-mass loss and conformal risk control (CRC) over a probability threshold.
Set C_t(x) = {y : p_y >= t}. L(C, pi) = 1 - sum_{y in C} pi(y). B = 1."""
import numpy as np

def sets(p, t):
    return p >= t[..., None] if np.ndim(t) else p >= t

def omitted_mass(p, pi, t):
    return 1.0 - (pi * (p >= t)).sum(-1)

def crc_threshold(p_cal, pi_hat_cal, alpha, grid=None):
    """Largest t (smallest sets) with (n/(n+1)) * mean loss + 1/(n+1) <= alpha. Loss is nonincreasing as t decreases."""
    n = len(p_cal)
    grid = np.unique(np.r_[0.0, p_cal.ravel(), 1.0 + 1e-9]) if grid is None else grid
    for t in grid[::-1]:
        r = omitted_mass(p_cal, pi_hat_cal, t).mean()
        if n / (n + 1) * r + 1 / (n + 1) <= alpha:
            return t
    return 0.0  # full label set always has loss 0

def split_conformal_majority(p_cal, maj_cal, alpha):
    """B1: standard split CP against the majority label; score s = 1 - p_maj. Returns threshold t = 1 - qhat."""
    s = 1 - p_cal[np.arange(len(p_cal)), maj_cal]
    n = len(s); k = int(np.ceil((n + 1) * (1 - alpha)))
    q = np.inf if k > n else np.sort(s)[k - 1]
    return 1 - q

def one_annotation_conformal(p_cal, counts_cal, alpha, rng):
    """B2: split CP against one random human annotation per item."""
    probs = counts_cal / counts_cal.sum(1, keepdims=True)
    y = np.array([rng.choice(len(r), p=r) for r in probs])
    return split_conformal_majority(p_cal, y, alpha)
