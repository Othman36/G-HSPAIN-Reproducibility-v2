# R3 RC2 — evidence recovery audit (no training)

## Verified in this local candidate

| Requirement | Evidence |
|---|---|
| Source implementation | Five executed fold notebooks; all executable cells identical except fold index in the configuration; original 07 and 08 source. |
| Dataset partitions | Frozen protocol and 410 writer–fold assignments; 73,700 deterministic image–fold assignments, 14,740 unique test images, 82 writers, 18 forms, original image SHA-256 manifest. Original image archive verified in the previous available-evidence audit. |
| Per-seed clean and invariance results | 40 exact printed clean result and numerical certification dictionaries, all shared metrics agree with displayed 07 tables. |
| Original run identity | 40 displayed 46-character SHA-256 prefixes from Notebook 07; full original hashes are **not** reconstructed. |
| Invariance source checks | Valid-neighborhood operators, homogeneous scale and zero guard, post-normalization padding, fixed residual, deterministic eval and frozen anchor; rational stencil audit passed; original 40/40 discrete and 80 dtype-specific synthetic records recovered. |
| Statistical evidence | Original 07/08 analysis code and exact printed primary JSON, pooled per-seed summaries, family/severity and harm/benefit tables; recorded 50,000-draw interval remains conditional. |
| Historical raw evidence | Four original canonical AHCD/HIJJA shards, two separate corruption-gate and two sensitivity archives (separate checksum-indexed historical ZIP); other historical result tables and source. |
| Archive recovery | Collector and no-training replay scripts, safety tests (toy fixtures), exact recovery reference set; original result artifacts remain necessary for full replay. |

The original rc1 archive had 908 checksums; all 908 were rechecked before modification. Exact stdout extraction was repeated into a clean directory and compared byte for byte; the available-evidence, rational stencil, HMBD decision and collector safety tests passed. No model training, inference, checkpoint loading or new bootstrap was performed.

The exact printed numerical diagnostic maxima are 0.00045490264892578125 (logits), 0.000055849552154541016 (probabilities), and 0.00008442997932434082 (gate scores), with zero discrete flips. The source-level mathematical audit supports the exact-arithmetic assumptions, not bitwise floating-point equality beyond conditional fallback.

## Still required for full Comment 4

- Recover the five original completed R3 fold output ZIPs/directories and the original 07 and 08 output ZIPs. Use Notebook 09 and the exact saved version IDs in the recovery guide. Run `analysis/replay_and_compare.py` after recovery; do not substitute the old 65-form or Regular18 smoke-test experiments.
- Recover historical Dhad and HMBD original raw archives, and export historical exact partition manifests from identical original dataset snapshots with the already provided split-export notebooks. No training is required to export partitions from those snapshots.
- Publish and independently verify access to a stable repository version. The intended public URL was not accessible to the available verification tool in the RC2 check; do not infer publication or nonexistence.
- Review permissions and data-provider terms before sharing any archives or image metadata.

No missing prediction, checkpoint, raw stress table, original run JSON or bootstrap draw has been fabricated. The package is a frozen, auditable **local review candidate**, not a verified complete public release.
