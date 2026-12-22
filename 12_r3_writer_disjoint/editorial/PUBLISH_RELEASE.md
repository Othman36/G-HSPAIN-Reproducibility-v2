# Publish only after complete verification

1. Preserve the existing GitHub repository/history. Create a branch for R3; add the compact package contents and review the diff.
2. Attach the eight original AHCD/HIJJA archives, the five original AHAWP R3 fold outputs, both original analysis archives (or clearly identified exact replays), and the historical Dhad/HMBD result archives to a stable release or trusted archival deposit. Do not commit large checkpoint ZIPs directly to Git. Verify publisher and source dataset terms; if access is restricted, provide confidential reviewer access and state that explicitly.
3. Run the raw replay and record the receipt. Regenerate exact historical partitions from matching original dataset snapshots and check counts/hashes. Preserve failed numerical conditions and the unchanged HMBD decision.
4. Recompute SHA-256 checksums after adding the final artifacts. Inspect the final files and verify links/access using an account with reviewer-equivalent permissions.
5. Create a commit and tag `v3.0.0` once all checks succeed; publish the immutable release. Record the actual commit SHA and actual release URL in the manuscript and response.
6. Do not use a made-up tag or commit and do not claim unrestricted access until tested. Local candidate version: `v3.0.0-rc1`; no remote commit, publication or access check was performed here.
