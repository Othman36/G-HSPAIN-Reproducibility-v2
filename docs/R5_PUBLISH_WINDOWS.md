# Publish and verify the version (Windows CMD)

The following is a proposed publication workflow, not a record of publication.
Use the repository URL confirmed in your authenticated GitHub account. If the
repository is private, grant editorial access in accordance with journal policy
(or provide the frozen archive as confidential supplementary material).
Do not expose credentials or dataset images. A 404 is not proof of deletion.

1. Extract the candidate ZIP. In CMD, set SOURCE to the extracted directory
   that contains VERSION.txt, README.md, scripts and docs. Clone into a
   separate empty path; do not run git pull in the extracted ZIP.

```cmd
set "SOURCE=C:\Users\Galaxy\Desktop\G-HSPAIN-Reproducibility-v3.0.0-rc3"
set "REMOTE=https://github.com/Othman36/G-HSPAIN-Reproducibility-v2.git"
cd /d "%USERPROFILE%\Desktop"
git clone -c core.autocrlf=false "%REMOTE%" GHSPAIN_R5
cd GHSPAIN_R5
git remote -v
git pull --ff-only
git status --short
git rev-parse HEAD
```

Stop if cloning/authentication fails or there are unexpected local changes.
Record the actual base commit. Confirm this repository is the correct project,
not an earlier or unrelated repository. Review the existing remote files and
any changes not represented in this candidate before continuing; do not
overwrite newer evidence. Do not use force-push or delete previous releases.

2. Copy on a new branch. Check the source path first. Robocopy exit codes
   0--7 are nonfatal; 8 or higher means stop. No /MIR or /PURGE.

```cmd
type "%SOURCE%\VERSION.txt"
git switch -c review-r5-rc3
robocopy "%SOURCE%" "%CD%" /E /XD .git
python scripts\verify_checksums.py
git add --all
git status --short
git diff --cached --stat
git diff --cached --check
python scripts\verify_git_manifest.py
```

Review the staged files and any unexpectedly excluded/untracked files. If the
working tree contains newly recovered results, do not publish under the
unchanged manifest: audit and freeze a new version first. Preserve the prior
repository history. Ensure data-provider terms and reviewer confidentiality.

3. Commit and publish the branch. If the default branch is protected, open a
   pull request and merge normally. Tag the exact reviewed commit, not a
   different default-branch state. Ensure the tag does not already exist.

```cmd
git commit -m "R5: freeze reproducibility candidate v3.0.0-rc3"
git push -u origin review-r5-rc3
git rev-parse HEAD
git ls-remote --tags origin refs/tags/v3.0.0-rc3
git tag -a v3.0.0-rc3 -m "BJML revision review candidate"
git push origin v3.0.0-rc3
git rev-parse "v3.0.0-rc3^{commit}"
git ls-remote --tags origin refs/tags/v3.0.0-rc3 "refs/tags/v3.0.0-rc3^{}"
```

If a tag already exists, do not move or overwrite it; select a new version and
regenerate its metadata/checksums. The actual tag-peeling commit on the remote
must equal the local commit. A GitHub Release may be created in the web
interface using that exact tag; do not claim the release exists before it does.

4. Verify by cloning the exact tag into a separate directory, using the
   reviewer access route. Run both checksum verifiers and inspect the
   documentation and required evidence. Also verify availability of the
   separate historical archive and any recovered original outputs. For a
   private repository, a successful author-authenticated clone does not
   establish editor access.

```cmd
cd /d "%USERPROFILE%\Desktop"
git clone -c core.autocrlf=false --branch v3.0.0-rc3 "%REMOTE%" GHSPAIN_R5_VERIFY
cd GHSPAIN_R5_VERIFY
git rev-parse HEAD
python scripts\verify_checksums.py
python scripts\verify_git_manifest.py
python 12_r3_writer_disjoint\analysis\verify_package.py
```

Only after the actual published version and appropriate reviewer access are
verified should the manuscript cite the tag and exact commit as published.
The remaining missing archive inventory must be disclosed until the original
files are recovered and checked. Add a stable repository link and exact
commit to the response to the editor; do not claim comprehensive raw-record
availability if it has not been verified.
