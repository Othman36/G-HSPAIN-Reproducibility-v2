# Experiment status in this repository snapshot

| Experiment | Materials included | Result status in this package |
|---|---|---|
| AHCD / HIJJA pilots | 3-seed notebooks | Development notebooks and saved notebook outputs included |
| AHCD / HIJJA expanded evaluation | Four shard notebooks and merge/statistics notebook | Code and saved notebook outputs included; shard result archives are external Kaggle outputs |
| Dhad HSPAIN-Static motivation | 8-seed notebook | Notebook and saved outputs included |
| Dhad G-HSPAIN repair | 8-seed notebook | Notebook and saved outputs included |
| HMBD external image-level evaluation | 8-seed notebook | Notebook and saved outputs included; do not claim significance (exact p=0.125) |
| AHAWP-Regular18 | Five fold notebooks, final analysis notebook, manifests | Protocol package included; full 40 fold-seed result set is not included or claimed complete |

For AHAWP-Regular18, the fold notebooks are set to `SEEDS = [42]` by default for a smoke test. After the smoke test passes, change to `SEEDS = ALL_SEEDS.copy()` and complete all eight seeds in each of the five folds. The final aggregation notebook is expected to reject incomplete run sets.
