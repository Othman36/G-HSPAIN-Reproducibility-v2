# Historical experiment status (R2 snapshot), with R3 update

| Experiment | Materials included | Result status in this package |
|---|---|---|
| AHCD / HIJJA pilots | 3-seed notebooks | HIJJA notebook with saved outputs; AHCD notebook saved without outputs |
| AHCD / HIJJA expanded evaluation | Four shard notebooks, merge notebook, merged exports, four shard output folders | Complete; shard outputs reproduce the merged seed-level endpoints exactly |
| Dhad HSPAIN-Static motivation | 8-seed notebook, result tables | Complete; values match Table XVI |
| Dhad G-HSPAIN repair | 8-seed notebook, result tables | Complete; values match Tables VI–VIII, X, XVI |
| HMBD external image-level evaluation | 8-seed notebook, result tables | Complete; values match Tables VI–VIII, X; do not claim significance (exact p = 0.125) |
| AHAWP-Regular18 | Five fold notebooks, final analysis notebook, manifests | Protocol package included; full 40 fold-seed result set is not included or claimed complete |
| Comparative baselines | Executed notebooks, seed-level results (96 rows), baseline corruption rows | Complete data; **Table IX in the manuscript does not match these data** (see `KNOWN_DISCREPANCIES.md`) |
| Gate sensitivity | Executed notebooks, full validation grid (1,512 rows per dataset), frozen test results | Complete; values match Table XIII |
| Computational complexity | Profiler notebook, per-seed results of the executed run | Executed run differs from the values in the manuscript (see `KNOWN_DISCREPANCIES.md`) |
| Corrupted-input gate behaviour | Executed notebooks, raw per-seed exports | Complete; recomputed tables match Tables XI and XII exactly |
| Supplementary HMBD AugMix | Executed notebook, result tables | Complete; not reported in the manuscript |

For AHAWP-Regular18, the fold notebooks are set to `SEEDS = [42]` by default for a smoke test. After the smoke test passes, change to `SEEDS = ALL_SEEDS.copy()` and complete all eight seeds in each of the five folds. The final aggregation notebook is expected to reject incomplete run sets.

## R3 update

| Experiment | Materials included | Current status |
|---|---|---|
| AHAWP-Regular18 (revised) | Folder 12, executed notebooks 01–05 and 07/08, frozen writer/image manifests, per-seed displayed tables, statistical and integrity scripts | 40/40 reported runs, independent manifest/image hash checks; original raw archives and exact replay pending |
| HMBD | Existing display-derived files, original notebook, primary audit in folder 12 | Unchanged predeclared p = 0.125; statistically inconclusive; raw seed endpoint/stress archives pending |
| Historical Dhad | Existing display-derived exports and notebooks, additional tables in folder 12 | Retrospective; original raw archives not yet recovered |

The smoke-test instructions above describe folder 06 only. They are not required to recover the completed R3 evidence. See folder 12. The R2 table/complexity discrepancies are documented historically; see R3 follow-up in `KNOWN_DISCREPANCIES.md`.
