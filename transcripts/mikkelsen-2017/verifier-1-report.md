**Basis:** I read the executed notebook, `eareeg.py`, the claims file and the paper text. I ran the helpers on synthetic inputs, and queried the archive for its file list and small text files. I did not download any signals or re-run the notebook. `docs/protocol.md` and `docs/archives/` were not in my directory, so I followed the task text for the protocol and used the helper's own API query for the archive.

## A. Outcomes

There are 22 claims: 16 reproduced, 1 partially reproduced, 2 not reproduced and 3 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| recording-amount | reproduced | Cell 14: 7411 epochs, 61.8 h, shortest 2.44 h, longest 9.58 h, mean 6.86 h. All nine per-subject counts equal Table 2. |
| sleep-quality-reports | reproduced | Cell 16: 1 unchanged, 5 worse, 3 much worse, and 9 of 9 subjects have sleep epochs. I read the nine diaries and agree. See B8. |
| rejected-electrodes | not_reproduced | Cell 18: the stated threshold rejects 39 electrodes under (a) and 18 under (b), against 14 ± 1.4. Any threshold from about 7.3 to 19.9e-12 gives 14 under (b), and those 14 match Table 2 for every subject, but that is not the paper's rule. |
| fig7-known-bad-electrodes | blocked (data_missing) | No list of known bad electrodes is in the archive (see "Blocked claims"). |
| fig3a-stage-spectra | reproduced, low confidence | Cell 21: the order holds in all three derivations under (b) when spectra are normalized per subject, and in 8, 9 and 8 of 9 single subjects. Under (a), and under (b) averaged raw, C4-A1 reverses (REM 78.5, NREM2 30.5, NREM3 16.5 under (a)), which alone would be partial. |
| fig3b-sleep-events | blocked (methods_underspecified) | The paper does not identify the two events, and the archive does not annotate them. |
| fig4-leave-one-out | reproduced | Cell 25: all six values are within 10% for all five seeds and all four variants (k5 0.443 to 0.457 in the main runs). |
| fig4-total | reproduced | Cell 27: all six values are within 10% under O5 (a), the best supported reading, for every seed and variant. O5 (b) gives k5 of about 0.69 and fails. |
| fig4-individual | reproduced | Cell 29: all six values are within 10% in every run. |
| abstract-kappa-range | reproduced, marginal | Cell 31: all nine kappas are in range for three of five seeds, including the claim's first seed. Seeds +2000 and +3000 give 0.443 and 0.445, just below the bound, which would be partial. |
| fig4-kappa-ordering | reproduced | Cell 33: both parts hold for all five seeds under O5 (a), and the variant rows in cells 25, 27 and 29 agree. Under O5 (b) the second part fails. |
| table2-leave-one-out | reproduced | Cell 36: mean 0.442 to 0.460 against 0.45. The per-subject values correlate at 0.998 with the paper's. |
| table2-total | reproduced | Cell 38: mean 0.616 to 0.626 against 0.62. O5 (b) gives 0.682, only just inside tolerance. |
| table2-individual | reproduced | Cell 40: mean 0.648 to 0.656 against 0.65. |
| table2-one-eared-subject | reproduced | Cell 42: some subject scores below subject 5 in Total and Individual for every seed, and none does in Leave-one-out, as in the paper. |
| fig5-subject-7 | reproduced | Cell 44: kappa 0.754 to 0.765 against 0.765. The traces are shown and do not decide the outcome. |
| fig6-nrem1-hardest | reproduced | Cell 46: NREM1 is 7.09% of epochs and has the lowest sensitivity in all three schemes for every seed. |
| fig6-nrem2-nrem3-well-identified | reproduced | Cell 48: reading (b) holds for both stages in every run. Reading (a) fails because W ranks above N3. N3 sensitivity under Leave-one-out is only 0.58 to 0.61. |
| fig6-sleep-wake | not_reproduced | Cell 50: (a) gives specificity 0.746 and sensitivity 0.859; (b) gives 0.859 and 0.746. Under (b) specificity is in tolerance but sensitivity is far from 0.52. See B4. |
| neighbour-effect | partially_reproduced | Cell 52: under O5 (a), the reading that reproduces Figure 4, the rises are 7.8 to 7.9, 4.9 to 5.2 and 7.6 to 7.9 points, all outside 5.4 to 6.6 and all positive. See B1 and B2. |
| cohort-of-30 | reproduced | Cell 54: at 29 or 30 training subjects kappa is 0.476 to 0.536, within tolerance and above the n=8 value for all seeds and both readings. The fit is loose (B5). |
| fig8-feature-elimination | blocked (too_large) | Cell 56: 97,900 forests, about 25 h per seed and reading on 4 processes. I checked the forest count. |

**Blocked claims, checked in the archive**
- **fig7:** I searched the README, CHANGES, channel tables, diaries, event files, conversion scripts and participants spreadsheet and found no bad-electrode list or ASSR result. Only the lost right ear plug of dataset subject 6 is documented. All six of its electrodes exceed the threshold, but this does not test the claim.
- **fig3b:** The event files contain "Arousal", "Artifact" and "Obs" entries but nothing for spindles or K-complexes. Nothing is testable.
- **fig8:** The data are available, so the obstacle is compute only. A coarser elimination would be a different procedure from the criterion's.

## B. Problems

1. **[affects a conclusion]** Cell 52, neighbour-effect: open details O1, O3 and O4 were not run with scattered subsets, although the criterion lists O1 to O7.
   - Reading (b) under O5 (a) is 4.88 to 5.16, close to the 5.4 bound.
   - With all 99 features per split, the contiguous agreement that reading (b) uses is about 0.36 points lower (cells 27 and 29, first seed).
   - If the scattered result stayed the same, the rise would be about 5.2 to 5.5, so the outcome could change.
2. **[affects a conclusion]** Cell 52 and the claims file: the outcome depends on O5.
   - Under O5 (b), reading (a) gives 5.49 to 5.95 and would count as reproduced if any combination of readings is allowed.
   - I did not accept that, because O5 (b) fails fig4-total for every seed. The criterion does not say whether readings must be consistent across claims.
3. **[affects a conclusion]** Cell 21, fig3a: the reversal of C4-A1 under pooled and raw averaging is neither explained nor followed up. A few high-amplitude epochs are a likely cause, since the pooled median restores the order and A1 in dataset subject 8 has an SD of 1099 µV (cell 4). No output confirms this.
4. **[does not affect a conclusion]** Cell 50, fig6-sleep-wake: the shares of automatic labels that are right are 0.942 for sleep and 0.523 for wake, almost exactly the paper's 0.94 and 0.52. The paper may have reported predictive values. The notebook correctly says this is not a reading of the claim.
5. **[does not affect a conclusion]** `cohort_curve` and `fit_power_law`: five resamples per size is the author's assumption, and it is stated. The fits are poorly determined: `a` runs from 0 to 0.506 and `c` from -0.10 to -0.71 across seeds. Only the main pipeline was extrapolated.
6. **[does not affect a conclusion]** Cell 18: the main electrode set is the 14 highest values, a count taken from the paper. This is stated, and it is reasonable because the snapshot has no NaN marks and the set matches Table 2. The `thr` variant gives the same Figure 4 and Table 2 outcomes.
7. **[does not affect a conclusion]** `pair_power` also returns a median over segments, but `reduce_subject` discards it without comment. How power is summarised over the night is open, though the claims file names only the two mean readings.
8. **[does not affect a conclusion]** Cell 12: the diaries of dataset subjects 2 and 9 have identical Danish answers on sleep quality, so one may be a copying error. The notebook prints them. The count of three "much worse" rests on both.
9. **[does not affect a conclusion]** `features`: band limits, spectral edge, B-spline parameters and the STFT window are assumptions, because reference 15 could not be read. They are stated, and `alt` and `no-F32-F33` leave the Figure 4 and Table 2 outcomes unchanged. `no-F32-F33` would, however, lower the abstract range to 0.422 (cell 25).
10. **[does not affect a conclusion]** `features` with `ALT`: the 9-epoch smoothing of F26 crosses fold boundaries, a small leak between training and test data in that variant only.
11. **[does not affect a conclusion]** Claims file against data: P1 expects NaN marks for bad channels, as the paper says, but this snapshot has none (cell 9). The file's estimate that reading (b) of fig6-sleep-wake needs about 24% wake does not match the 17.1% found (cell 50).

**Checks that passed**
- Scored values derive from the loaded data. The paper's numbers are used only for comparison, subject matching and the count of 14.
- Folds are disjoint and cover every epoch. Contiguous folds are contiguous, and leave-one-out holds out whole subjects.
- `kappa` matches scikit-learn, `pair_power` recovers a known white-noise density in V²/Hz, and `fit_power_law` recovers known parameters.
- A 20 µV sine at 13.5 Hz gives the expected spectral features and spindle length.
- The scoring clock is supported by the README and by cell 4.

I found no place where the claims file clearly misreads the paper text.

## C. What I could not check

- **Neighbour effect under other pipelines:** the cell 52 table for `alt`, `thr`, `no-F32-F33` and all 99 features per split would settle B1.
- **Cause of the C4-A1 reversal:** per-subject spectra before normalizing, or the pooled result without extreme epochs, would settle B3.
- **Stability of the cohort extrapolation:** more resamples per size, or an interval on the value at 30, would show how firm it is.
- **Rejection rule with another summary:** the electrode count at 5e-12 using the median over segments, which is already computed, would show whether the paper's 14 follows from it.
- **Figure 6 and reference 15:** neither was available to me. The definitions behind 0.94 and 0.52, and the exact feature definitions, remain unverified.
- **Methods cited from outside `paper/`:** I did not check the notebook's use of references 29 and 32 or the Matlab default against their sources.
- **Signal reading for subjects 2 and 3:** I checked the parsing code by reading only. The plausible delta-by-stage values and Table 2 matches support it.
