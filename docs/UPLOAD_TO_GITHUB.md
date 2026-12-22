# Publishing the R3 update

The integration uses the author-supplied GitHub main-branch ZIP at commit
`db8124b1b559baf6ab13d2605fc986f157c51a5d`. The archive comment supplied this
SHA; the live remote was not verified. Before copying an update onto a
fresh clone, compare `git rev-parse HEAD` to that SHA. If different, stop and
merge against the newer remote rather than overwriting it.

After extracting the prepared update into a clean matching clone, run:

```bash
python scripts/verify_checksums.py
python 12_r3_writer_disjoint/analysis/verify_package.py
git status --short
git add --all
git diff --cached --stat
git commit -m "R3: integrate audited writer-disjoint evidence and reproducibility"
git push origin HEAD
```

Review staged changes before committing; do not force push. Use a separate
branch/pull request if main is protected. Publish a pre-release tag
`v3.0.0-rc1` only after verifying the pushed commit and reviewer access.
The existing v2 release-asset inventory is retained in
`docs/RELEASE_ASSETS_SHA256.csv`.

The original large checkpoint archives belong in release assets, not
Git. The optional recovered historical supplement is identified by SHA-256
in folder 12's provenance. Attach it only if needed, following source
terms. Do not publish a stable complete release until the outstanding
raw R3 outputs and historical gaps are verified. No model training is
required just to consolidate saved outputs.
