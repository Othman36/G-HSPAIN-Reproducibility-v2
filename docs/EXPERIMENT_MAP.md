# Experiment map

1. `01_development/`: 3-seed AHCD and HIJJA pilot notebooks.
2. `02_final_ahcd_hijja/`: final 8-seed shards for AHCD/HIJJA and merge/statistics notebook; `results/merged/` and `results/shards/`.
3. `03_dhad_motivation/`: retrospective HSPAIN-Static vs. Laplacian diagnostic replication.
4. `04_dhad_repair/`: retrospective G-HSPAIN repair evaluation on Dhad.
5. `05_hmbd_external/`: predeclared 28-class isolated-letter HMBD image-level external evaluation.
6. `06_ahawp_regular18/`: historical 18-form protocol and original aggregation notebook, preserved; use folder 12 for R3.
7. `07_comparative_baselines/`: six additional baselines on AHCD and HIJJA (TensorFlow/Keras), 8 seeds; integration and audit notebooks.
8. `08_gate_sensitivity/`: gate weight and threshold sensitivity on AHCD and HIJJA, with validation-only selection.
9. `09_computational_complexity/`: parameters, FLOPs and latency of the anchor and G-HSPAIN (needs the checkpoints of folder 02).
10. `10_corrupted_input_gate/`: beneficial and harmful interventions under the 8 × 4 corruption suite, AHCD and HIJJA.
11. `11_supplementary_hmbd_augmix/`: matched AugMix-LaplacianNorm-CNN comparator on HMBD (supplementary; not in the manuscript).

12. `12_r3_writer_disjoint/`: revised grouped-source Regular18 protocol; five executed outer folds, executed 07/08, frozen manifests and offline audit/replay. The completed notebook outputs cover 40 runs; original fold archives still need to be recovered.

Do not merge the AHAWP-Regular18 task with the 28-class tasks.
