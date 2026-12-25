# R5 local review candidate — v3.0.0-rc3

Manuscript BJML-2026-0113.R5, editorial comment 3 (24 December 2026).
This version is a local checksum-frozen candidate derived from the audited R3
v3.0.0-rc2 package, not a statement that R4 or R5 is published on GitHub.
It supersedes rc2 for review documentation only. No models were trained or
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

Designated URL: https://github.com/Othman36/G-HSPAIN-Reproducibility-v2
The URL returned HTTP 404 in an unauthenticated browser check on 24 December
2026. This does not establish whether the repository exists or is private.
Neither an R4 tag/commit nor reviewer access to a published R5 tag was verified.
Use docs/R5_PUBLISH_WINDOWS.md to publish a new exact tag and record the actual
remote commit. Verify editorial access independently and supply missing
original exports if available. Do not describe this candidate as a complete
published repository or invent a commit identifier.
