I've written, locked, run and handed over the attempt: the entry is `entries/nardo-2022/`, the record is `attempts/nardo-2022-01.yaml`, and the handover is in `executed/nardo-2022/handover/`. `entry.py all` passes with 0 errors and the notebook ran clean in 125 s. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| sim-detection-accuracy | not reproduced: recall 97.8%, precision 79.1% |
| sim-ae-5db-higher | reproduced (6 of 6 comparisons), seed-sensitive (4 to 6 across seeds) |
| sim-ae-decreases-with-snr | reproduced, seed-sensitive |
| sim-ae-stable-above-5db | not reproduced (Kruskal-Wallis p = 3e-05 onset, 2e-04 offset) |
| sim-td-within-5ms | partially reproduced (12 of 16), seed-sensitive |
| table1-td-values | not reproduced (5 of 8 means in range, no SD within 10%) |
| snr-denoising-improves | reproduced under all 36 readings |
| table2-snr-summary | not reproduced (best reading: 5 of 14 values) |
| table2-per-subject-snr | not reproduced (at most 1 of 30 subjects) |
| stride-count | not reproduced (13,917 against 16,315) |
| same-number-of-intervals | not reproduced (CWT finds 61% fewer than DT) |
| fig8-cwt-dt-population | not reproduced |
| fig8-cwt-dt-each-subject | not reproduced (50 of 60 tests significant) |
| fig7-early-stance-late-swing | reproduced, but occurrence rates are near 1 in every phase |
| fig9-max-frequency-swing-higher | reproduced in 9 of 48 readings; values sit at the 450 Hz top of the band |
| fig10-min-frequency-variable-in-stance | reproduced in 1 of 48 readings, by 0.015 Hz; weak |

Every outcome is marked as resting on an assumption, because the paper links no code and leaves the detector, SNR and simulation settings open. The simulation claims were tested on signals generated in the notebook as Methods 2.2 describes.

**2. Dataset, assumptions, questions**

What the data show:
- **Duplicate recording (critical):** S13 and S28 have byte-identical signal files and identical subject rows, so the dataset holds 30 distinct recordings, not 31. The paper's Table 2 gives different SNRs for subjects 13 and 28.
- **S21 labels (critical, both versions):** the left-leg labels are shifted by one channel. The channel labelled "LT TIB.A" holds a goniometer.
- **S1 header in 1.0.0 (critical, fixed in 1.0.1):** the channel order was wrong.
- **RECORDS (minor):** it lists S1, but 1.0.1 renamed the record S01.
- **Units (minor):** 1.0.1 labels every channel of S01 and S21 as mV; the sEMG values are microvolts.
- **Fewer strides (major):** recordings last 2.0 to 5.3 min, where the description says about 5. They hold 13,917 strides, against the paper's 16,315.

Checks that passed:
- The 1.0.0 and 1.0.1 signal files are identical.
- Every record is sampled at 2000 Hz.
- The footswitch signal is an eight-level code that reduces to the four gait phases.
- Each footswitch shares a clock with its leg's TA and GL in all 60 legs.

Main assumptions:
- Runs and gaps of the 1% coscalogram rule under 30 ms are merged and dropped. Applied as written, the rule splits each burst into about 42 runs per stride.
- I chose the double-threshold (DT) detector settings myself; the paper gives none.
- I set the simulation values the paper doesn't give, using 100 pairs per SNR.
- S28 is left out of every count and test.

Four questions for the paper's authors are recorded as findings: the detector settings, how SNR was estimated, the simulation settings, and which subjects, legs, strides and groupings were used. I asked a reader no questions.

**3. Where the protocol was unclear**
1. The protocol says to pin the version the paper cites (1.0.0); the prompt pinned 1.0.1. I followed the prompt and showed the signal files are the same in both.
2. `data: elsewhere` and `inputs` don't fit a simulation the author generates. I listed it as an input with the paper's DOI as its source.
3. One simulation serves five claims, while the protocol gives each claim its own seed. I used the seed of the claim the others depend on and reported the five-seed ranges for each.
4. The "reproduced under one reading" rule, spread across 48 reading combinations, lets fig9 and fig10 pass on edge cases. I applied it as written and said so in the notes.
5. No finding kind fits "counts differ from the paper's". I used `other` with `about: data`.
6. The per-subject claim needs the paper's 120-number Table 2 as reference values. That sits uneasily with the rule against embedded numbers; I typed it into the notebook and labelled it.
7. For the duplicate, it was unclear whether "nothing in the files shows it" applies when the checksum list reveals it. I rated it critical for the verifier to review.

**4. Runtime and failures**
The run took about 40 minutes, 05:22 to about 06:00 UTC, and the notebook runs in about 2 minutes. Nothing failed. One documented reading of the denoising (thresholding CWT coefficients and inverting) was not run, because PyWavelets has no inverse for a db4 CWT.
