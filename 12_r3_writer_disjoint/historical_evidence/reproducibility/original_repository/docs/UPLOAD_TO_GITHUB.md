# Publish this folder as a new GitHub repository

The local repository package is ready. To publish it, first create an empty repository on GitHub named `G-HSPAIN-Reproducibility` (do not initialize it with a README, license, or .gitignore), then run these commands from this folder:

```bash
git init
git add .
git commit -m "Initial G-HSPAIN reproducibility package"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/G-HSPAIN-Reproducibility.git
git push -u origin main
```

Before making the repository public:
1. Replace the URL placeholder in `CITATION.cff` with the actual repository URL.
2. Confirm that the dataset manifests may be publicly shared under the original dataset terms.
3. Review the notebook outputs and remove any unintended local paths, credentials, or private metadata.
4. Confirm the AHAWP-Regular18 experiment status. The 40 fold-seed results are not claimed complete in this snapshot.

Do not add raw dataset images unless redistribution is explicitly permitted by the dataset provider.
