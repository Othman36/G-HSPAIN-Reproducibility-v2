# R5 public reproducibility snapshot — v3.0.0-rc3

Manuscript BJML-2026-0113.R5, editorial comment 3 (24 December 2026).
The checksum-frozen R5 candidate was derived from the audited R3
v3.0.0-rc2 package and is now available under the public tag v3.0.0-rc3.
The tag supersedes rc2 for review documentation only. No models were trained or
evaluated again and no scientific outputs were modified.

## Included and verified scope

- Executed five-fold AHAWP-Regular18 notebooks and executed analyses 07/08;
  82 writers, 18 observed forms, 14,740 unique images, 410 writer--fold
  assignments, 73,700 image--fold assignments; image hashes and frozen protocol.
- Full-precision printed clean results and numerical audits for 40 fold--seed
  runs, 80 synthetic dtype-specific audit records, pooled seed summaries and
  corruption-family/severity benefit--harm summaries; the recorded primary
  50,000-draw writer-cluster bootstrap is conditional on fitted models.
- Historical AHCD, HIJJA, Dhad, HMBD and gate-analysis source and result tables
  as indexed; HMBD remains supportive but statistically inconclusive (p=0.125).
- Source-level invariant-operator and fallback checks, analysis/recovery
  scripts and prior audit receipts. These are not a new inference or
  independent replay of sample-level predictions.
- Prior rc2 file manifest is preserved as docs/SHA256SUMS_RC2.txt.
  The current manifest docs/SHA256SUMS.txt excludes itself.

## Missing or not independently verified

See 12_r3_writer_disjoint/inputs_expected/MISSING_ARTIFACTS.csv: five original
R3 fold-output archives, original Notebook 07 and 08 output archives, raw
historical Dhad/HMBD outputs, exact historical dataset split exports.
The full original sample-level prediction and bootstrap draw records cannot
be reconstructed from printed summaries. A separate archived historical
raw-evidence supplement includes eight recovered historical raw archives:
G_HSPAIN_R3_Historical_Raw_Archives.zip, prior recorded SHA-256
adb17b751edf1d3fe22c422fbd2d07ddce450e036297dbdf95888d534bfbdad1.
Keep it alongside the repository for confidential editorial review and verify
its digest before sharing it; it is not embedded in this candidate.

## Repository and access

Repository: https://github.com/Othman36/G-HSPAIN-Reproducibility-v2
Public tag: https://github.com/Othman36/G-HSPAIN-Reproducibility-v2/tree/v3.0.0-rc3
Exact immutable commit reference: https://github.com/Othman36/G-HSPAIN-Reproducibility-v2/commit/ba0f5900d589213900dbdd3ab67bdff2f4cc82aa

On 25 December 2026 the tag and repository tree were accessible without
GitHub authentication. The tagged commit and the presence of the R5
documentation and writer-disjoint experiment folder were verified.
The local package passed all 936 file-manifest checks before publication;
the full remote checkout has not yet been independently rehashed. Users
can verify the public checkout with scripts/verify_checksums.py.

The earlier 24 December access failure was superseded by this verification.
The exact historical R4 tag/commit has not been independently identified.
The outstanding original raw artifacts listed above remain outstanding.
This update is documentation-only and must not move or overwrite the
existing v3.0.0-rc3 tag. It does not establish complete original raw-data
availability or full independent replay.
