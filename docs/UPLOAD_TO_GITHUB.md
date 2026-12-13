# Updating the GitHub repository

From a clone of `https://github.com/Othman36/G-HSPAIN-Reproducibility-v2`:

```bash
# replace the working tree with this package (keep .git), then
python scripts/verify_checksums.py
git add -A
git commit -m "v2.0: result exports, R2 analyses (folders 07-11), checkpoint checksums"
git push
```

Attach the checkpoint archives listed in `docs/RELEASE_ASSETS_SHA256.csv` to a GitHub release tagged `v2.0`.
Do not add dataset images or checkpoints to Git.
