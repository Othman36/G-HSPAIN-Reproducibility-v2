# R3 integration and integrity report

**Local release candidate: v3.0.0-rc1.** No push/publication or new model training was performed here.

- Base: author-provided GitHub main snapshot, archive SHA-256 recorded in `R3_INTEGRATION.json`; ZIP comment identifies commit `db8124b1b559baf6ab13d2605fc986f157c51a5d`. Live HEAD was not independently fetched.
- All 522 base files are retained. The R3 candidate is added intact under `12_r3_writer_disjoint/` (382 files); folders 01–11 remain present.
- The original base manifest initially matched 469 of 521 listed files. It disagreed on 50 valid PNGs and two CSV files. The 50 exact expected PNG byte streams were recovered from the original September AHCD/HIJJA output archives. Every decoded RGBA pixel and image dimension matched its uploaded GitHub counterpart. The two CSVs were restored to their original CRLF line endings, without changing values. Afterwards, all 521 original manifest checks passed, before intentional documentation edits. See `R3_BASE_CHECKSUM_REPAIRS.csv` for old/new hashes and source archives, and `SHA256SUMS_PRE_R3.txt` for the original manifest.
- The current root SHA-256 manifest covers the merged files, excluding itself. Folder 12 retains its own unmodified SHA-256 manifest. The new Git attributes prevent line-ending normalization from invalidating exact checksums. The two small R3 protocol ZIPs are explicitly allowed by Git ignore rules.
- Existing Dhad/HMBD display-derived tables and supplementary comparator remain in the repository. They do not substitute for original raw archives or exact historical split exports; HMBD remains statistically inconclusive (p=0.125).
- The R3 package contains 40 recorded fold-seed results and the independent source-image/partition audit; the original fold/07/08 result archives and full independent replay are outstanding. It is not a final stable public release. See folder 12's documentation and missing-artifact inventory.

Run `python scripts/verify_checksums.py` and `python 12_r3_writer_disjoint/analysis/verify_package.py` from the repository root. Retrieve existing Kaggle outputs; do not rerun experiments merely to complete the repository.

## RC2 follow-up
See [R3 RC2 audit](R3_RC2_AUDIT.md) for exact stdout recovery, original hash prefixes, image-level memberships and no-training collection safeguards. The historical rc1 integration record above is retained.
