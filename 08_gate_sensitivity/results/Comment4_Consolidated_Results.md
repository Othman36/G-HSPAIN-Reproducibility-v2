# Comment 4 — Consolidated gate sensitivity analysis

## Protocol extracted from executed notebooks

- AHCD: 28 classes; train/model-validation/gate-holdout/test = 10,752 / 1,344 / 1,344 / 3,360.
- HIJJA: 29 classes; train/model-validation/gate-holdout/test = 30,346 / 3,793 / 3,794 / 9,501.
- Eight seeds per dataset: 42, 123, 2026, 7, 999, 314, 777, 2024.
- Weight grid: benefit {2, 4, 8}; harm {4, 8, 16}; neutral {0.125, 0.25, 0.50}; 27 combinations.
- Threshold grid: {0.30, 0.40, 0.45, 0.50, 0.55, 0.60, 0.70}.
- Gate-fit subset is 70% of gate holdout; validation selection uses the remaining 30%. The split is made before mild transformations.
- Each weight configuration is trained for 250 epochs. Selection maximizes validation net correction rate subject to validation intervention rate <= 0.50; ties use benefit precision, lower intervention rate, and proximity to reference.
- The notebook manifest states held_out_test_used_for_selection = false and evaluates the test only after freezing the selected configuration.

## Frozen test summary (mean ± SD, n=8)

| dataset   |   n |   classes |   accuracy_mean |   accuracy_sd |   macro_f1_mean |   macro_f1_sd |   balanced_acc_mean |   balanced_acc_sd |   auc_mean |   auc_sd |   nll_mean |   nll_sd |   ece_mean |   ece_sd |   intervention_mean |   intervention_sd |   benefit_total |   harm_total |   net_total |
|:----------|----:|----------:|----------------:|--------------:|----------------:|--------------:|--------------------:|------------------:|-----------:|---------:|-----------:|---------:|-----------:|---------:|--------------------:|------------------:|----------------:|-------------:|------------:|
| AHCD      |   8 |        28 |         0.98132 |       0.00364 |         0.98130 |       0.00365 |             0.98132 |           0.00364 |    0.99958 |  0.00011 |    0.13289 |  0.05179 |    0.06758 |  0.03839 |             0.02232 |           0.03482 |             116 |           27 |          89 |
| HIJJA     |   8 |        29 |         0.92453 |       0.00545 |         0.91972 |       0.00533 |             0.91958 |           0.00530 |    0.99781 |  0.00018 |    0.27953 |  0.02892 |    0.03517 |  0.02260 |             0.07189 |           0.08690 |             849 |          379 |         470 |

## Configuration stability

| dataset   |   tau_0.30 |   tau_0.40 |   tau_0.45 |   tau_0.50 |   tau_0.55 |   tau_0.60 |   tau_0.70 |   benefit_2 |   benefit_4 |   benefit_8 |   harm_4 |   harm_8 |   harm_16 |   neutral_0.125 |   neutral_0.25 |   neutral_0.50 |   reference_full_config |   validation_intervention_mean |   validation_intervention_min |   validation_intervention_max |   validation_benefit_precision_mean |   validation_net_correction_rate_mean |   validation_harm_acceptance_mean |
|:----------|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|-----------:|------------:|------------:|------------:|---------:|---------:|----------:|----------------:|---------------:|---------------:|------------------------:|-------------------------------:|------------------------------:|------------------------------:|------------------------------------:|--------------------------------------:|----------------------------------:|
| AHCD      |          5 |          0 |          1 |          2 |          0 |          0 |          0 |           0 |           3 |           5 |        3 |        3 |         2 |               1 |              6 |              1 |                       2 |                        0.02839 |                       0.00000 |                       0.11077 |                             0.27851 |                               0.00433 |                           0.37500 |
| HIJJA     |          4 |          2 |          0 |          1 |          1 |          0 |          0 |           0 |           0 |           8 |        7 |        1 |         0 |               6 |              1 |              1 |                       0 |                        0.07797 |                       0.00307 |                       0.22981 |                             0.14665 |                               0.00812 |                           0.77079 |

## Selected configurations by seed

| dataset   |       seed |   benefit_weight |   harm_weight |   neutral_weight |   threshold |   validation_intervention_rate |   validation_benefit_precision |   validation_net_correction_rate |   validation_harm_acceptance_rate |
|:----------|-----------:|-----------------:|--------------:|-----------------:|------------:|-------------------------------:|-------------------------------:|---------------------------------:|----------------------------------:|
| AHCD      |   42.00000 |          8.00000 |       8.00000 |          0.25000 |     0.45000 |                        0.00124 |                        0.50000 |                          0.00062 |                           0.00000 |
| AHCD      |  123.00000 |          8.00000 |      16.00000 |          0.50000 |     0.30000 |                        0.06374 |                        0.18447 |                          0.01052 |                           1.00000 |
| AHCD      | 2026.00000 |          4.00000 |       8.00000 |          0.25000 |     0.50000 |                        0.00000 |                        0.00000 |                          0.00000 |                           0.00000 |
| AHCD      |    7.00000 |          4.00000 |       4.00000 |          0.25000 |     0.30000 |                        0.04641 |                        0.26667 |                          0.00990 |                           1.00000 |
| AHCD      |  999.00000 |          4.00000 |       8.00000 |          0.25000 |     0.50000 |                        0.00000 |                        0.00000 |                          0.00000 |                           0.00000 |
| AHCD      |  314.00000 |          8.00000 |      16.00000 |          0.25000 |     0.30000 |                        0.00433 |                        0.14286 |                          0.00062 |                           0.00000 |
| AHCD      |  777.00000 |          8.00000 |       4.00000 |          0.25000 |     0.30000 |                        0.11077 |                        0.13408 |                          0.01238 |                           1.00000 |
| AHCD      | 2024.00000 |          8.00000 |       4.00000 |          0.12500 |     0.30000 |                        0.00062 |                        1.00000 |                          0.00062 |                           0.00000 |
| HIJJA     |   42.00000 |          8.00000 |       8.00000 |          0.12500 |     0.30000 |                        0.02985 |                        0.05147 |                          0.00088 |                           1.00000 |
| HIJJA     |  123.00000 |          8.00000 |       4.00000 |          0.12500 |     0.30000 |                        0.00746 |                        0.17647 |                          0.00022 |                           0.41667 |
| HIJJA     | 2026.00000 |          8.00000 |       4.00000 |          0.25000 |     0.40000 |                        0.08736 |                        0.18091 |                          0.01054 |                           0.96000 |
| HIJJA     |    7.00000 |          8.00000 |       4.00000 |          0.12500 |     0.40000 |                        0.22981 |                        0.15568 |                          0.02217 |                           1.00000 |
| HIJJA     |  999.00000 |          8.00000 |       4.00000 |          0.12500 |     0.55000 |                        0.00307 |                        0.21429 |                          0.00022 |                           0.18182 |
| HIJJA     |  314.00000 |          8.00000 |       4.00000 |          0.12500 |     0.30000 |                        0.01163 |                        0.11321 |                          0.00088 |                           0.66667 |
| HIJJA     |  777.00000 |          8.00000 |       4.00000 |          0.50000 |     0.30000 |                        0.21049 |                        0.18665 |                          0.02941 |                           1.00000 |
| HIJJA     | 2024.00000 |          8.00000 |       4.00000 |          0.12500 |     0.50000 |                        0.04412 |                        0.09453 |                          0.00066 |                           0.94118 |

## Interpretation and limitations

- The clean test metrics in this sensitivity experiment characterize the seed-specific, validation-selected gate configurations. They should not replace or be directly conflated with the manuscript primary benchmark table until the split and checkpoint provenance are verified as identical.

- The reference setting (4, 8, 0.25, tau=0.50) was selected in 2/8 AHCD seeds and 0/8 HIJJA seeds.
- AHCD selected tau=0.30 in 5/8 seeds; HIJJA selected tau=0.30 in 4/8 seeds.
- HIJJA selected benefit weight 8 in all 8 seeds and harm weight 4 in 7/8 seeds.
- Test intervention rates were variable: AHCD mean 2.23% (SD 3.48%); HIJJA mean 7.19% (SD 8.69%).
- Test intervention outcomes: AHCD 116 beneficial, 27 harmful, net +89; HIJJA 849 beneficial, 379 harmful, net +470. These are descriptive totals, not inferential evidence. Some seed-level HIJJA net counts are negative.
- Therefore, the results do not justify claiming uniformly robust gate behavior. They show validation-only operating-point selection but also appreciable seed/dataset sensitivity.

## Missing files needed to finalize the manuscript figures

The executed notebooks write the complete per-seed/per-configuration validation grid, aggregate validation summary, weight-sensitivity CSV, and PNG plots into each Kaggle output folder. Those output folders were not attached here. The notebook uploads expose selected-configuration and frozen-test tables, but not the complete 27×7 grid data or saved figure files. Upload the `sensitivity/` and `figures/` subfolders from both Kaggle runs to finalize the full sensitivity curves and weight-grid table.
