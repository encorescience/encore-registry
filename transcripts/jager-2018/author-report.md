I've done steps 1 to 6 of the Author section and built the handover. Both notebooks pass `entry.py all` (15.8 and 9.9 min) and `check` reports 0 errors. Nothing is committed.

**1. Outcomes** (26 claims, none blocked)

| Claim | Outcome |
|---|---|
| tpehgt-composition | partially reproduced (non-pregnant interval mean 102.2 s, paper says 92 s) |
| labor-split-counts | reproduced (the "at most 3 weeks" reading) |
| fig5-6-example-spectrograms | reproduced |
| fig7-b1-peak-frequency | not reproduced |
| harmonics-b2-b3 | reproduced (44 of 84 intervals, just over half) |
| table1-contraction-pa-b1 | not reproduced |
| table1-dummy-pa-b1 | not reproduced |
| table1-ratio-toco-s2 | not reproduced |
| fig13-dummy-above-contraction | partially reproduced |
| fig13-s1-strongest-dummy | reproduced |
| term-above-preterm-pa-b1 | partially reproduced (seed sensitive) |
| fig13-term-labor-drop | reproduced |
| fig15-nonpregnant-like-preterm | partially reproduced |
| fig15-dummy-more-separable | partially reproduced |
| fig16-se-b1-toco | not reproduced (assumed) |
| table2-pa-top-ranked | reproduced |
| table3-pa-b1-classification | not reproduced |
| table4-s2-se-b2-most-selected | not reproduced (assumed, seed sensitive) |
| table5ab-preterm-term-classification | not reproduced |
| table5cd-labor-nonlabor-classification | not reproduced |
| table6-nonpregnant-one-toco-feature | not reproduced |
| table7-nonpregnant-classification | reproduced (assumed) |
| tpehgdb-pa-top-ranked | not reproduced (assumed) |
| tpehgdb-se-most-selected | not reproduced (assumed, seed sensitive) |
| tpehgdb-table10-classification | reproduced (assumed) |
| tpehgdb-outperforms | not reproduced (assumed) |

**2. Dataset, assumptions and questions**
- **Version and checks:** tpehgt 1.0.0 is the only version and the one the claims file names. All 95 files match SHA256SUMS. Counts, weeks and the 20 Hz sampling agree with the paper. The stored filtered channels match an order-4 zero-phase Butterworth band-pass. The annotations share the TOCO clock, and no record is deposited twice.
- **Finding 1 (minor):** the interval positions of the five non-pregnant records are copied from five term records (n001 from t002, and so on). Neither the files nor the paper say so.
- **Finding 2 (minor):** the mean length of the non-pregnant dummy intervals is 102.2 s in the files and 92 s in the paper.
- **Main assumption, the sample-entropy tolerance (O1):**
  - I took r = 0.15 in the stored digital units. That is the paper's literal wording, and with it the paper's own Table 6 feature subsets give its Table 7 accuracies (99.06% where 99.06% is printed).
  - With r = 0.15 times the SD, the same subsets give 43.5 to 92.9%. With r = 0.15 mV, every value is 0.
  - Under the digital reading, the separation of non-pregnant from pregnant records comes from the stored gain: 13107 per mV against 819 per mV. The band-limited amplitudes are of the same order in both groups.
  - Both readings are shown for every claim that uses sample entropy.
- **Questions for the paper's authors** (filed as findings in the record):
  - Which units does r refer to?
  - Was balancing done before cross-validation? With ADASYN inside the training folds only, no early TPEHG DB preterm record is recognised (Se 0%; preterm covariance rank 18 of 22).
  - What FFT length, smoothing and Bhattacharyya formula did you use? Table 1 matches in 3 to 8 of 16 cells, and Table 2's criterion values are 2.5 to 8.2 times smaller than ours.
- **Questions to a reader:** none.
- **Outside data:** the TPEHG DB claims are tested on PhysioNet tpehgdb 1.0.1, listed under `inputs`. There, r = 0.15 SD would take an estimated 5.3 h, so it was not run.

**3. Where the protocol was unclear**
1. It doesn't say whether agreement with the paper's own printed results counts as support for a reading. I counted it, together with the literal wording, and stated it in the record.
2. For `data: elsewhere` claims tested on another PhysioNet project, it doesn't say whether that project belongs in the entry's `related`. I listed tpehgdb as `uses_data` and under `inputs`, not under `datasets`.
3. It asks for the SHA-256 of every file read in the notebook header, which is impractical for the 600 outside files. I give their SHA256SUMS hash and check each file in code.
4. Some claims reuse another claim's random feature selection (Tables 5 and 7 use the selections of Tables 4 and 6). I paired the seed offsets.
5. It's unclear whether `assumed` applies when every reading gives the same outcome. I set it only where the outcome differs between readings, or where the other reading could not run.
6. There is no rule for undefined sample entropies. I used the largest finite value as a standard choice.
7. There is no finding kind for a paper-side evaluation leak (balancing before cross-validation). I used `other`, about the paper.
8. Problems in an outside dataset have no place in the record, for example one tpehgdb record that is 12.6 min long. I left them out.

**4. Runtime and failures**
The run took about 2 h 20 min (02:04 to 04:22 UTC). The notebooks take 15.8 and 9.9 min. The repository tests pass (277 passed, 1 skipped). Nothing failed at the end. The earlier errors during development (missing values in SMOTE, a key error) were fixed.

Files are in `entries/jager-2018/`:
- reproduce_jager_2018.ipynb
- reproduce_jager_2018_tpehgdb.ipynb
- tpehgt.py
- README.md
- entry.yaml

The attempt record is `attempts/jager-2018-01.yaml`, and the handover is in `executed/jager-2018/handover/`.
