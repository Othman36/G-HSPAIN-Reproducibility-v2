# Shard outputs of the main eight-seed evaluation

Raw outputs of the four AHCD/HIJJA shards (2 shards × 4 seeds per dataset) that the merge notebook combines.
Each folder holds `manifest.json`, clean results, `stress_long.csv`, severity curves, Retention-AUC by family,
exact-planar audit, gate diagnostics, per-run JSON records (`runs/`), training histories and figures.

Verified: concatenating the four `seed_level_endpoints.csv` files reproduces
`../seed_level_endpoints.csv` for all 48 dataset × variant × seed records (maximum difference 3 × 10⁻¹⁶).

The 64 checkpoints (LaplacianNorm-CNN, HSPAIN-Static, G-HSPAIN proposal and gate) are a separate release asset;
see `../../docs/CHECKPOINTS_SHA256.csv`. The shard notebooks themselves are not included.
