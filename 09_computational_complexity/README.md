# Computational complexity (Section 6.9, Table XVII)

`G_HSPAIN_COMPLEXITY_PROFILING.ipynb` loads the trained checkpoints of folder 02 (release asset) and measures parameters, fvcore FLOPs, operator-aware arithmetic FLOPs and latency on a Tesla T4 (batch 1 and 128, 50 warm-up and 300 timed iterations).

`results/profiling_run_per_seed/` contains the per-seed outputs of this notebook. `results/latency_summary_reported_in_manuscript.csv` contains the summary quoted in the manuscript, which comes from a different run; see `../docs/KNOWN_DISCREPANCIES.md`.
