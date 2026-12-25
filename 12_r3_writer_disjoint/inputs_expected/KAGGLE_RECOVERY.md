# Retrieve saved Kaggle outputs — no training

Go to each completed notebook's **Output** tab (the successful saved version used by Notebook 07). Download the file `AHAWP_R3_FOLD_N.zip` or download the entire output tree, retaining all names. Do not use Save Version/Run All to regenerate an already-saved experiment. The five exact source version IDs embedded in Notebook 07 metadata are 385939086, 386009745, 386009767, 386092219, 386110259. Confirm the fold by the run JSON and protocol_manifest.json, not by the order in the ID list.

In Notebook 07's saved output (version 386153131, as recorded in Notebook 08), download `AHAWP_R3_FINAL_aruer70f.zip`. In Notebook 08 download `AHAWP_R3_PRIMARY_6doush6w.zip`. Their original executed notebooks are already included. If a ZIP is missing but the original folder remains, download that folder unchanged and ZIP it locally. If only the five original fold result archives remain, the original Notebook 07/08 analysis can be replayed from them without training (see README). Do not silently substitute a different training run or older 65-form experiment.

Supply all five fold archives and the two analysis ZIPs for completion of the final review bundle. If an output is no longer accessible, report which saved files actually survive. Obtain the three historical output archives from their respective original completed notebooks if still accessible.

## Optional one-notebook recovery
Import `09_AHAWP_R3_RECOVER_EXISTING_OUTPUTS_NO_TRAINING.ipynb` from `analysis/`, set CPU (no GPU), attach the seven successful output sources above, and run only the collector. If the historical ZIPs are accessible, add them as inputs too. Download its recovery ZIP. After extracting it once, run the full no-training replay as documented in the README. The collector distinguishes exact original ZIP bytes from direct-folder packaging and rejects conflicting results.
