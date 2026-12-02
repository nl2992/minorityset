import numpy as np
from minorityset.methods.crc import omitted_mass, crc_threshold
from minorityset.data.chaosnli import subsample_counts

def test_omitted_mass_basic():
    p = np.array([[0.7, 0.2, 0.1]]); pi = np.array([[0.5, 0.4, 0.1]])
    assert np.isclose(omitted_mass(p, pi, 0.5)[0], 0.5)       # only label 0 kept
    assert omitted_mass(p, pi, 0.0)[0] == 0.0                 # full set

def test_subsample_without_replacement():
    rng = np.random.default_rng(0); c = np.array([[30, 70, 0]])
    s = subsample_counts(c, 10, rng); assert s.sum() == 10 and s[0, 2] == 0 and (s <= c).all()

def test_crc_risk_controlled_on_exchangeable_data():
    rng = np.random.default_rng(1); alpha, hits, R = 0.2, [], 300
    for _ in range(R):
        n = 200; pi = rng.dirichlet([0.5]*3, size=2*n); p = rng.dirichlet([1]*3, size=2*n)
        t = crc_threshold(p[:n], pi[:n], alpha); hits.append(omitted_mass(p[n:], pi[n:], t).mean())
    assert np.mean(hits) <= alpha + 0.02
