# Comparator registry

B0 majority, B1 majority CP, B2 one-random-annotation CP, B3 soft-label thresholding, B4 CRC omitted mass, B5 MC conformal (Stutz et al.), B6 ECDF-corrected MC, B7 group/simultaneous risk, B8 uniform allocation, B9 Neyman allocation, B10 diversity-aware annotation, oracle full panel. Implemented: B1,B2,B4,oracle. TODO: B5/B6 via external/uncertain_ground_truth (commit 98349d8f), B7-B10.

Parity rule: every comparator gets equivalent inference, token, supervision and calibration budget. Distinguish exact reproduction from adapted implementation. No comparator has been reproduced yet.
