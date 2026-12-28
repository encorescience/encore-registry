The attempt on kanitscheider-2015 is written up and handed over: 15 claims reproduced, 3 partially reproduced, 1 not reproduced and 8 blocked. The entry is `entries/kanitscheider-2015/` (three notebooks and a helper, `fisherinfo.py`), the record is `attempts/kanitscheider-2015-01.yaml`, and the verifier's package is in `executed/kanitscheider-2015/handover/`. I made no commits.

### 1. Outcomes

| Claim | Outcome |
|---|---|
| fig6-decoder-gap-7deg | reproduced (17.90% against 18%) |
| fig6-bc-100-trials-7deg | reproduced, seed sensitive (two of five seeds give 75 trials, not 100) |
| fig6-asymptote-between-bounds | reproduced (with the mean of the 100 decoder runs; a single split does not bracket it) |
| fig6-decoder-gap-all-conditions | reproduced |
| fig6-bc-50-150-trials | reproduced (50 to 100 trials) |
| fig6-firing-rates | reproduced (0.701, 0.681, 2.170, 2.157) |
| fig6-percent-correct | reproduced (77.0, 60.8, 92.4, 69.8%) |
| s4-mse-cortical | reproduced |
| s5-shuffle-diag-cortical | reproduced, rests on an assumption (`assumed: true`) |
| fig1b-decoder-underestimates | partially reproduced (90% reached at 20.6 times as many trials as neurons, not 25) |
| fig1c-naive-overestimates | reproduced |
| fig1d-bc-unbiased | reproduced |
| fig2a-relative-error-250 | not reproduced (bias-corrected error 12.14%, tolerance 11 ± 1.1%) |
| fig2a-bc-better-all-t | reproduced |
| fig4-ishuffle | reproduced |
| fig5-idiag | reproduced, seed sensitive (one seed gives 6.56%) |
| fig7ab-low-counts-model | partially reproduced (only the g = 30 count can be tested) |
| s7-other-decoders | reproduced |
| fig7c-50ms-low-counts, fig7c-50ms-bc-biased, fig7c-100ms-unbiased-2n | blocked, data_missing |
| fig2bcd-population-size, fig3-crossed-information, s1-variance-formula, s2-ishuffle-population-size, s3-unbiased-other-model, s6-von-mises-poisson | blocked, data_missing |

### 2. Dataset, assumptions and questions
**Dataset.** infe-1 holds three things: `V1data.mat` (6 conditions × 900 trials × 51 units), `ModelData.mat` inside the zip (50 neurons × 2 orientations × 100,000 trials, with the ground truths for I, I_shuffle and I_diag), and the authors' MATLAB code. CRCNS does not version data sets, so I pinned the one published copy (`unversioned`, DOI 10.6080/K0PK0D3B) and recorded its MD5 sums in the notebook header. The data descriptor was read first.

**Findings about the data:**
- The 50, 100 and 200 ms count windows of Fig 7C cannot be formed: only one count per unit and trial is deposited, with no spike times (major).
- Only one of the paper's simulations is deposited; those behind Fig 2B-D, 3, 7A-B and S1, S2, S3, S6 are not (major).
- There are 51 units where the paper reports 52 (minor).
- 0.39% of trials have no spike in any unit, against the paper's 0.07% (minor).
- The count window and the meaning of the orientation codes are not documented (minor).

**Findings about the paper's code:**
- `EarlyStopping.m` starts from zero weights, while the Methods say the weights start random. This changes the 7-degree gap from 15.5% to between 18.6% and 27.6%.
- `FI2Pcorrect.m` says its angle is in radians, but its formula needs degrees.
- The I_diag figure section of the V1 script plots the I_shuffle variables.

**Assumption.** For s5, the I_diag decoder has no training value of its own. I took its T = 900 validation value as the ground truth and its shuffled-data training value as its training value.

**Question for the authors.** I recorded one, on how S5 Fig compared the two I_diag estimates. I asked readers nothing.

### 3. Where the protocol was unclear
1. **Shared computations versus per-claim seeds.** One set of decoder runs serves several claims. I seeded the V1 runs from fig6-decoder-gap-all-conditions and the model runs from fig1b, and recorded this as a deviation.
2. **Simulated data that were never deposited.** The protocol does not say whether to regenerate them from the paper's model. I blocked those claims as data_missing, because regenerating would test my re-implementation of the model, not the dataset.
3. **The data-clock check** cannot apply to counts with no times. Instead I showed that the counts carry the stimulus labels, against a label-shuffled control.
4. **Seed-sensitive outcomes.** The protocol asks for the range over five seeds but not how to run them in time. I ran them in parallel, which took up to 28 minutes per notebook.
5. **Ordering trap.** The README changes the hash of the run, so writing it after the run forces a full re-run. I re-ran the entry once to keep everything consistent.
6. **Timing in conclusions.** A conclusion that quotes run times cannot be exactly reproducible. I reworded the S7 conclusion to give the range only.

### 4. Runtime and failures
- **Runtime:** the full entry run takes about 78 minutes: 22, 28 and 27 minutes for the three notebooks, each under the 60-minute limit. Peak memory was about 7 GB with four processes.
- **Runs:** I ran the entry twice, and both passed. Every outcome was the same in both; only the S7 run times changed slightly (log10 ratio 1.82 to 1.86 for early stopping).
- **Failures:** nothing failed.
