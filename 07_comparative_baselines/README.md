# Comparative baselines (Section 5.2, Table IX)

Six baselines (Standard CNN, ResNet-style, Inception-style, CNN–BiGRU, corruption-aware CNN, AugMix-adapted CNN) on AHCD (28 classes) and HIJJA (29 classes), 8 seeds, TensorFlow/Keras.

| Notebook | Status |
|---|---|
| `AHCD_BASELINES_8SEED_90_10.ipynb`, `HIJJA_BASELINES_8SEED_90_10.ipynb` | Executed; produced `results/` |
| `AHCD_BASELINES_8SEED_CANONICAL_80_10_10.ipynb` | Executed (canonical 80/10/10 split, split fingerprints printed); results CSV not included |
| `HIJJA_BASELINES_8SEED_CANONICAL_80_10_10_NOT_EXECUTED.ipynb` | Prepared, not executed |
| `BASELINE_INTEGRATED_COMPARISON.ipynb`, `BASELINE_CONSOLIDATION_AUDIT.ipynb` | Executed audits |
| `CONTROLLED_COMPARISON_RECENT_ARABIC_METHODS.ipynb` | Comparison framework |

The baseline corruption suite is G-HSPAIN-*inspired* and not verified as identical to the canonical suite; no matched robustness comparison is claimed. See `results/README.md` and `../docs/KNOWN_DISCREPANCIES.md`.
