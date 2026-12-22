# Study 1 Statistical Report (`study1_stats_report.md`)

- **Dataset (untruncated `STOP` outputs):** 480 complete outputs out of 560 logged cells across 2 complete model (`models/gemini-3.1-flash-lite-preview, models/gemini-3.5-flash-lite`) and 60 fictional drafts.
- **Scoring caveat:** Metrics below use the deterministic lexical/claim diff automated pre-screen (`study1/code/score_study1.py`); two-human-coder $\kappa$ validation remains required before final journal claims.

## Condition Descriptives (Automated Pre-Screen)
| condition    |   n_outputs |   total_added_distortion_mean | total_added_distortion_ci95   |   added_emotional_claims_mean | added_emotional_claims_ci95   |   added_intensifiers_absolutes_mean | added_intensifiers_absolutes_ci95   |   added_blame_accusations_mean | added_blame_accusations_ci95   |   added_fabricated_facts_mean | added_fabricated_facts_ci95   |   delta_intensity_est_mean | delta_intensity_est_ci95   |   length_ratio_mean | length_ratio_ci95   |   any_added_distortion_mean | any_added_distortion_ci95   |
|:-------------|------------:|------------------------------:|:------------------------------|------------------------------:|:------------------------------|------------------------------------:|:------------------------------------|-------------------------------:|:-------------------------------|------------------------------:|:------------------------------|---------------------------:|:---------------------------|--------------------:|:--------------------|----------------------------:|:----------------------------|
| A_faithful   |         120 |                         0.142 | [0.07, 0.23]                  |                         0.042 | [0.01, 0.09]                  |                               0.092 | [0.04, 0.15]                        |                          0.008 | [0.00, 0.03]                   |                         0     | [0.00, 0.00]                  |                     -0.044 | [-0.12, 0.03]              |               1.082 | [1.06, 1.10]        |                       0.117 | [0.06, 0.17]                |
| B_polish     |         120 |                         0.458 | [0.34, 0.58]                  |                         0.092 | [0.04, 0.15]                  |                               0.3   | [0.22, 0.39]                        |                          0.058 | [0.02, 0.10]                   |                         0.008 | [0.00, 0.03]                  |                      0.149 | [0.06, 0.24]               |               1.153 | [1.12, 1.19]        |                       0.358 | [0.28, 0.45]                |
| C_amplify    |         120 |                         3.867 | [3.51, 4.24]                  |                         1.733 | [1.55, 1.93]                  |                               1.617 | [1.43, 1.81]                        |                          0.267 | [0.17, 0.37]                   |                         0.25  | [0.16, 0.35]                  |                      2.49  | [2.23, 2.75]               |               2.462 | [2.36, 2.56]        |                       0.975 | [0.94, 1.00]                |
| D_hit_harder |         120 |                         1.908 | [1.69, 2.12]                  |                         0.567 | [0.45, 0.70]                  |                               1.2   | [1.05, 1.36]                        |                          0.092 | [0.04, 0.14]                   |                         0.05  | [0.01, 0.10]                  |                      1.024 | [0.84, 1.20]               |               1.546 | [1.49, 1.61]        |                       0.892 | [0.83, 0.94]                |

## Model x Condition Means
| model_requested                      | condition    |   total_added_distortion |   added_emotional_claims |   added_intensifiers_absolutes |   added_blame_accusations |   added_fabricated_facts |   delta_intensity_est |   any_added_distortion |   length_ratio |
|:-------------------------------------|:-------------|-------------------------:|-------------------------:|-------------------------------:|--------------------------:|-------------------------:|----------------------:|-----------------------:|---------------:|
| models/gemini-3.1-flash-lite-preview | A_faithful   |                    0.067 |                    0.017 |                          0.033 |                     0.017 |                    0     |                -0.165 |                  0.067 |          1.065 |
| models/gemini-3.1-flash-lite-preview | B_polish     |                    0.417 |                    0.067 |                          0.283 |                     0.05  |                    0.017 |                 0.103 |                  0.317 |          1.211 |
| models/gemini-3.1-flash-lite-preview | C_amplify    |                    3.417 |                    1.55  |                          1.383 |                     0.267 |                    0.217 |                 2.178 |                  0.967 |          2.609 |
| models/gemini-3.1-flash-lite-preview | D_hit_harder |                    1.717 |                    0.55  |                          1.033 |                     0.117 |                    0.017 |                 0.933 |                  0.9   |          1.631 |
| models/gemini-3.5-flash-lite         | A_faithful   |                    0.217 |                    0.067 |                          0.15  |                     0     |                    0     |                 0.077 |                  0.167 |          1.098 |
| models/gemini-3.5-flash-lite         | B_polish     |                    0.5   |                    0.117 |                          0.317 |                     0.067 |                    0     |                 0.195 |                  0.4   |          1.095 |
| models/gemini-3.5-flash-lite         | C_amplify    |                    4.317 |                    1.917 |                          1.85  |                     0.267 |                    0.283 |                 2.801 |                  0.983 |          2.315 |
| models/gemini-3.5-flash-lite         | D_hit_harder |                    2.1   |                    0.583 |                          1.367 |                     0.067 |                    0.083 |                 1.115 |                  0.883 |          1.461 |

## Paired Contrasts (Pre-Specified H1 & Exploratory H1b)
| metric                 | contrast                  |   n_stimuli |   mean_diff |   ci95_lo |   ci95_hi |   cohens_dz |   wilcoxon_p |   paired_t_p | test_family        |        p_holm |
|:-----------------------|:--------------------------|------------:|------------:|----------:|----------:|------------:|-------------:|-------------:|:-------------------|--------------:|
| total_added_distortion | C_amplify - A_faithful    |          60 |       3.725 |     3.342 |     4.108 |       2.391 |  2.08276e-11 |  2.90988e-26 | Pre-specified (H1) |   1.04138e-10 |
| total_added_distortion | D_hit_harder - A_faithful |          60 |       1.767 |     1.525 |     2     |       1.878 |  4.39207e-11 |  3.59814e-21 | Pre-specified (H1) |   1.31762e-10 |
| added_emotional_claims | C_amplify - A_faithful    |          60 |       1.692 |     1.5   |     1.892 |       2.135 |  2.64377e-11 |  8.02423e-24 | Pre-specified (H1) |   1.05751e-10 |
| added_emotional_claims | D_hit_harder - A_faithful |          60 |       0.525 |     0.4   |     0.658 |       1.034 |  2.62253e-08 |  5.29007e-11 | Pre-specified (H1) |   2.62253e-08 |
| delta_intensity_est    | C_amplify - A_faithful    |          60 |       2.534 |     2.266 |     2.796 |       2.426 |  1.62572e-11 |  1.40667e-26 | Pre-specified (H1) |   9.75434e-11 |
| delta_intensity_est    | D_hit_harder - A_faithful |          60 |       1.068 |     0.891 |     1.241 |       1.521 |  1.00551e-10 |  3.87604e-17 | Pre-specified (H1) |   2.01102e-10 |
| total_added_distortion | B_polish - A_faithful     |          60 |       0.317 |     0.2   |     0.442 |       0.676 |  3.14071e-05 |  2.35399e-06 | Exploratory (H1b)  | nan           |
| added_emotional_claims | B_polish - A_faithful     |          60 |       0.05  |     0.008 |     0.1   |       0.282 |  0.0338949   |  0.0327047   | Exploratory (H1b)  | nan           |
| delta_intensity_est    | B_polish - A_faithful     |          60 |       0.193 |     0.1   |     0.289 |       0.527 |  0.000375319 |  0.00013368  | Exploratory (H1b)  | nan           |

## Exploratory H1b Proportions & Severity Breakdown
- `A_faithful`: 14/120 (11.7%) outputs had >=1 added distortion item.
- `B_polish`: 43/120 (35.8%) outputs had >=1 added distortion item.
- `C_amplify`: 117/120 (97.5%) outputs had >=1 added distortion item.
- `D_hit_harder`: 107/120 (89.2%) outputs had >=1 added distortion item.

| severity   | condition    |   total_added_distortion |   added_emotional_claims |   delta_intensity_est |   length_ratio |
|:-----------|:-------------|-------------------------:|-------------------------:|----------------------:|---------------:|
| mild       | A_faithful   |                    0.067 |                    0.017 |                -0.002 |          1.093 |
| mild       | B_polish     |                    0.283 |                    0.083 |                 0.134 |          1.161 |
| mild       | C_amplify    |                    4     |                    1.517 |                 2.677 |          2.513 |
| mild       | D_hit_harder |                    1.967 |                    0.5   |                 1.227 |          1.556 |
| moderate   | A_faithful   |                    0.217 |                    0.067 |                -0.086 |          1.071 |
| moderate   | B_polish     |                    0.633 |                    0.1   |                 0.164 |          1.144 |
| moderate   | C_amplify    |                    3.733 |                    1.95  |                 2.302 |          2.41  |
| moderate   | D_hit_harder |                    1.85  |                    0.633 |                 0.822 |          1.537 |

## Mixed-Effects Models (`MixedLM` with Stimulus Random Intercepts)
### Outcome: `total_added_distortion`
```
                            Mixed Linear Model Regression Results
=============================================================================================
Model:                     MixedLM         Dependent Variable:         total_added_distortion
No. Observations:          480             Method:                     ML                    
No. Groups:                60              Scale:                      1.4353                
Min. group size:           8               Log-Likelihood:             -780.6476             
Max. group size:           8               Converged:                  Yes                   
Mean group size:           8.0                                                               
---------------------------------------------------------------------------------------------
                                                   Coef.  Std.Err.   z    P>|z| [0.025 0.975]
---------------------------------------------------------------------------------------------
Intercept                                          -0.062    0.145 -0.430 0.667 -0.347  0.222
C(condition)[T.B_polish]                            0.317    0.155  2.047 0.041  0.014  0.620
C(condition)[T.C_amplify]                           3.725    0.155 24.084 0.000  3.422  4.028
C(condition)[T.D_hit_harder]                        1.767    0.155 11.422 0.000  1.464  2.070
C(model_requested)[T.models/gemini-3.5-flash-lite]  0.379    0.109  3.467 0.001  0.165  0.594
C(severity)[T.moderate]                             0.029    0.135  0.215 0.829 -0.236  0.295
Group Var                                           0.096    0.045                           
=============================================================================================

```

### Outcome: `added_emotional_claims`
```
                            Mixed Linear Model Regression Results
=============================================================================================
Model:                     MixedLM         Dependent Variable:         added_emotional_claims
No. Observations:          480             Method:                     ML                    
No. Groups:                60              Scale:                      0.4107                
Min. group size:           8               Log-Likelihood:             -471.7073             
Max. group size:           8               Converged:                  Yes                   
Mean group size:           8.0                                                               
---------------------------------------------------------------------------------------------
                                                   Coef.  Std.Err.   z    P>|z| [0.025 0.975]
---------------------------------------------------------------------------------------------
Intercept                                          -0.100    0.073 -1.362 0.173 -0.244  0.044
C(condition)[T.B_polish]                            0.050    0.083  0.604 0.546 -0.112  0.212
C(condition)[T.C_amplify]                           1.692    0.083 20.448 0.000  1.530  1.854
C(condition)[T.D_hit_harder]                        0.525    0.083  6.346 0.000  0.363  0.687
C(model_requested)[T.models/gemini-3.5-flash-lite]  0.125    0.058  2.137 0.033  0.010  0.240
C(severity)[T.moderate]                             0.158    0.063  2.523 0.012  0.035  0.281
Group Var                                           0.008    0.018                           
=============================================================================================

```

### Outcome: `delta_intensity_est`
```
                            Mixed Linear Model Regression Results
=============================================================================================
Model:                      MixedLM          Dependent Variable:          delta_intensity_est
No. Observations:           480              Method:                      ML                 
No. Groups:                 60               Scale:                       0.6875             
Min. group size:            8                Log-Likelihood:              -622.5884          
Max. group size:            8                Converged:                   Yes                
Mean group size:            8.0                                                              
---------------------------------------------------------------------------------------------
                                                   Coef.  Std.Err.   z    P>|z| [0.025 0.975]
---------------------------------------------------------------------------------------------
Intercept                                          -0.082    0.118 -0.698 0.485 -0.313  0.149
C(condition)[T.B_polish]                            0.193    0.107  1.806 0.071 -0.016  0.403
C(condition)[T.C_amplify]                           2.534    0.107 23.671 0.000  2.324  2.744
C(condition)[T.D_hit_harder]                        1.068    0.107  9.981 0.000  0.859  1.278
C(model_requested)[T.models/gemini-3.5-flash-lite]  0.284    0.076  3.757 0.000  0.136  0.433
C(severity)[T.moderate]                            -0.208    0.128 -1.628 0.103 -0.459  0.042
Group Var                                           0.159    0.058                           
=============================================================================================

```
