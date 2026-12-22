# Known discrepancies between the repository and the R2 manuscript

## 1. Table IX does not match the baseline data

`07_comparative_baselines/results/{AHCD,HIJJA}/clean_test_results.csv` (6 methods × 8 seeds each) give the values below.
None of the twelve Table IX values match.

| Method | AHCD, Table IX | AHCD, data | HIJJA, Table IX | HIJJA, data |
|---|---|---|---|---|
| Standard CNN | 98.1176 ± 0.2574 | 98.2292 ± 0.1942 | 92.7244 ± 0.1394 | 92.5284 ± 0.1958 |
| Corruption-aware CNN | 97.9948 ± 0.2018 | 98.0134 ± 0.2017 | 92.5920 ± 0.2152 | 92.3271 ± 0.1991 |
| AugMix-adapted CNN | 98.0952 ± 0.2110 | 98.0283 ± 0.2220 | 92.3627 ± 0.2541 | 92.2258 ± 0.1615 |
| ResNet-style CNN | 98.0060 ± 0.1876 | 97.9018 ± 0.1922 | 91.5766 ± 0.4253 | 90.3931 ± 0.4565 |
| Inception-style CNN | 97.4442 ± 0.1345 | 97.3251 ± 0.2857 | 89.6072 ± 0.4417 | 89.3801 ± 0.3302 |
| CNN–BiGRU | 94.8326 ± 0.3165 | 94.7061 ± 0.4475 | 82.7765 ± 1.0201 | 81.5493 ± 0.8663 |

No HIJJA 80/10/10 baseline run exists, so the HIJJA column cannot come from that protocol. Action: replace Table IX with the data values.

## 2. Complexity: the executed profiling run differs from the reported values

The profiler notebook (`09_computational_complexity/notebooks/`) and its per-seed exports give latency overheads of
309.08 % / 33.33 % (AHCD, batch 1 / 128) and 306.97 % / 32.75 % (HIJJA), and operator-aware arithmetic estimates of
430.753 / 441.132 MFLOPs. The manuscript reports 322.64 % / 27.07 %, 314.26 % / 24.26 % and 430.459 / 440.736 MFLOPs, which
appear only in `latency_summary_reported_in_manuscript.csv` (no notebook or per-seed data). Parameters and fvcore FLOPs agree.
Action: report the executed run, or add the notebook and per-seed data of the reported run.

## 3. Dhad repair anchors (Section 5.7)

The manuscript states that the earlier Dhad Laplacian checkpoints were not recovered and that all eight anchors were retrained.
The repair notebook runs with `REUSE_PRIOR_DHAD_LAPLACIAN_CHECKPOINTS=True`, and four anchors (seeds 42, 123, 999, 2026)
have clean macro-F1 identical to the static run to six decimals while the other four differ. Check the run manifest
(`anchor_sources`) and adjust the sentence if some checkpoints were reused.

## 4. Supplementary HMBD AugMix baseline

The matched AugMix-LaplacianNorm-CNN baseline on HMBD (`11_supplementary_hmbd_augmix/`) reaches clean macro-F1 0.93964 and
worst-family Retention-AUC 0.94115, above G-HSPAIN (0.93777 and 0.90724). The manuscript does not report this comparator.

## Verified (no discrepancy)

- AHCD/HIJJA, Dhad and HMBD values in Tables VI–VIII, X, XIV–XVI.
- HMBD primary test: Δ = 0.013348, bootstrap 95 % CI [0.002158, 0.027582], 4/1/3, exact p = 0.125; gate 0.914 %, 52 beneficial, 21 harmful.
- Tables XI–XII (recomputed from raw exports) and Table XIII (frozen test per seed).
- The four shard outputs reproduce the merged seed-level endpoints (maximum difference 3 × 10⁻¹⁶).

## R3 follow-up (against the prepared R3 source)

The previously identified baseline table values and profiling values have been updated in the supplied R3 manuscript source to the executed data; its Standard CNN and other baseline rows use the source values above, and measured latency overheads are 309.08% / 33.33% (AHCD) and 306.97% / 32.75% (HIJJA). The historical R2 discrepancies are kept for traceability, not presented as new R3 mismatches. The R3 Dhad text acknowledges possible reuse of four anchors; the original run manifests remain needed to verify exact reuse. HMBD AugMix is retained as a supplementary comparator and is not represented as a protocol-equivalent paired confirmatory comparison.

For the completed revised Regular18 evaluation, see folder 12 and its missing-artifact inventory. The original fold archives and full raw replay, HMBD/Dhad raw archives, exact historical split exports, and verified publication are outstanding.
