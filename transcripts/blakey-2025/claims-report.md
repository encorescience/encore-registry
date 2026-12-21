I've written `claims/blakey-2025.yaml` with 22 claims, and the quote checker passes it (`claims/blakey-2025.yaml: 22 claims, 22 quotes, 37 statistical values, 0 problems`). Nothing is committed.

**What I read**
- **Paper:** the version of record (open access, Europe PMC PMC12598444) and its supplement, Data S1 (supplementary methods, Tables S1 to S7, legends of Figures S1 to S6). Both are complete in `paper/10.1111-cdev.70020.txt`. I didn't need the PDF.
- **Code:** the paper links one analysis script, `Analysis/ARED_analysis_kids_dogs_pigs_MODELS_OSF.R` on OSF:qr6ne. OSF has no commits, so I recorded its sha256 (9ddc9a76…) in the opening comment. I didn't open the data CSV, the data dictionary or the RData workspace. I used the archive's title and file list only.

**Counts**
- All 22 claims have quotes, none are inferred.
- 15 claims have statistics (37 values), 18 have expected values, and all 22 have a criterion.
- **Coverage:**
  - sample size and demographics
  - evidence following over all trials: full against null, no informant effect, species × action, per-species slopes and contrasts, the dog and pig levels, chance level at sound
  - evidence following in first trials: full against null, no informant effect, decline over actions, species
  - choice latency: full against null, peeking
  - peeking counts
  - first-trial latency: full against null, no informant effect, species
  - Transfer phase: no preference, the 49.78% rate
  - inter-rater agreement
- **Claims of absence**, judged on the paper's own tests: no informant effect (all trials, first trials and first-trial latency), latency full against null, and no Transfer preference.

**Details the paper leaves open, and the readings named**
- **Which model the post hoc tests use.** The Results text places them after the final model. The code runs them on the full model, and its printed output matches the paper. The full model is the main reading and the final model a variant. This affects the slopes, the slope contrasts, the 90.9%/57.6% values and the first-trial species contrasts.
- **Trials in the all-trial latency model.** The code uses an object, `ared.c1`, that the script never builds. Readings: (a) no-choice trials excluded, as the code does for first trials; (b) all trials.
- **Which "first trial" counts.** The object `first_exposures` is also not built in the script. The reading is the first Reliable and first Unreliable trial of each action, in the order of Table 1.
- **Peeking counts.** Readings: (a) Reliable and Unreliable trials only; (b) Demonstrator trials added, which also changes the denominator of the 44%.
- **The 49.78%.** Readings: (a) pooled trials, where the code's per-species counts sum to 343/689 = 49.78%; (b) the mean of per-subject proportions.
- **Dogs "over 75% of sound trials".** Readings: (a) the model's prediction; (b) the raw proportion. "Chance" is read as the 95% interval containing 0.5.
- **ICC form.** Readings: two-way agreement or two-way consistency, single rater.
- **Model terms the code settles.** The random-effects structure, ML against REML fits, Kenward-Roger degrees of freedom and Tukey adjustment all come from the code, and the criteria cite it for each.

**Inconsistency and gaps**
- The text prints the first-trial latency species test as "χ2(2) = 35.90". Table S6C and the code show it is a Satterthwaite F test, so the claim checks the F.
- Table S3C in the supplement text has shifted columns. The values I needed came from the main text and the code.
- The script calls helper functions by R. Mundry (`fe.re.tab`, `drop1p`, model stability and bootstrap functions) that are not in the deposit.
- Second-rater codings for the agreement claim may not be in the dataset. I left that for the author to establish.
- Nothing missing from the paper blocked a claim.
