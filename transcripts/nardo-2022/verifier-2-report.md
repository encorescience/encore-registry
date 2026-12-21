# Round 2 verifier report: Di Nardo et al. 2022 (doi:10.3390/s22134886) on PhysioNet semg 1.0.1

Counts are taken from the files: the claims file has 16 claims and the attempt record has 16 outcomes. All 16 are `assumed: true`, and three are `seed_sensitive`. Cell indices below refer to the re-executed notebook, which has more cells than in round 1 (round 1's cell 22 is now cell 23).

## 1. Outcomes and the assumptions behind them

| Claim | Record | I agree? | Assumption stated and reasonable? |
|---|---|---|---|
| sim-detection-accuracy | not_reproduced | Yes | Stated, but the wording overstates the case. See below. |
| sim-ae-5db-higher | reproduced | Yes | Yes. Holds on the claim's seed only (6, 6, 5, 5, 4 of 6 across seeds, cell 26); the record says so. |
| sim-ae-decreases-with-snr | reproduced | Yes | Yes. Seed sensitivity is stated (cell 29). |
| sim-ae-stable-above-5db | not_reproduced | Yes | Yes. The offset test is significant in all 15 runs and under both readings of sigma (cell 32). |
| sim-td-within-5ms | partially_reproduced | Yes | Yes. Seed sensitivity is stated (cell 35). |
| table1-td-values | not_reproduced | Yes | Yes (cell 38). |
| snr-denoising-improves | reproduced | Yes | Yes. 54 of 54 readings pass (cell 43). |
| table2-snr-summary | not_reproduced | Yes | Yes (cell 46). |
| table2-per-subject-snr | not_reproduced | Yes | Yes (cell 49). |
| stride-count | not_reproduced | Yes | Yes. 13,917, or 14,358 with S28, both below 14,683 (cell 54). |
| same-number-of-intervals | not_reproduced | Yes | Yes. The 30 ms rule and the DT settings are stated (cell 57). |
| fig8-cwt-dt-population | not_reproduced | Yes | Yes. 0 of 32 combinations pass (cell 60). |
| fig8-cwt-dt-each-subject | not_reproduced | Yes | Yes (cell 63). |
| fig7-early-stance-late-swing | reproduced | Yes | Yes, with little weight, which the record states (cell 66). |
| fig9-max-frequency-swing-higher | partially_reproduced | Yes | Departs from the criterion's wording, which is stated. The basis is weaker than claimed. See below. |
| fig10-min-frequency-variable-in-stance | reproduced | **No**, I would record not_reproduced | See below. |

**Simulation reading of sigma (sim-detection-accuracy).** The record calls the Gaussian-envelope reading "the better supported reading". Methods 2.2 begins with "zero-mean Gaussian distribution of amplitude … This Gaussian distribution was truncated" and says "The variation in σ was achieved according to the desired value of the SNR". Both passages support the amplitude reading as much as "time support 2 × α × σ" supports the time reading. I would describe the two readings as about equally supported.

Under the amplitude reading, precision is 92.2–96.9% (cell 23) and this claim is reproduced, while sim-ae-5db-higher, sim-ae-decreases-with-snr and sim-td-within-5ms fail (cells 26, 29, 35). Neither reading reproduces the whole simulation section. Keeping not_reproduced is acceptable only with this split stated plainly.

**fig9.** "Mean swing > mean stance" holds in 28 of 48 combinations (cell 69). 24 of those 28 use fmax_b, which is pinned at 450 Hz in 77–78% of co-contractions. Under fmax reading (a) it holds in 4 of 24, by 0.6–9 Hz, and in none of the phase5 groupings. By the record's own reasoning that the peak is set by the grid, the mean condition is mostly grid-driven too. partially_reproduced still follows the letter of the criterion through those 4 combinations, but it should be shown as resting on them.

**fig10.** The one passing combination is 1.935 against 1.920 Hz, a 0.8% difference. The other 47 go the other way, including the same reading on the right leg (2.653 against 4.735 Hz) (cell 72). For fig9 the record sets aside a literal "one reading" pass as an artefact. For fig10 it applies the letter of the same rule to a near-tie. The two are inconsistent, and I keep my round-1 rating of not_reproduced.

**Leg reading.** The leg reading (c), both legs averaged, is not run for fig7, fig8, fig9 or fig10. No outcome is likely to change.

## 2. Text checked against the printed outputs

Most sentences match the outputs. These do not, or say more than the numbers show:

- **Cell 47 and the record's table2-snr-summary notes:** "Raw means run from 11.8 to 26.5 dB". Cell 46 shows the GL raw means reach 27.1 dB; 11.8–26.5 is the TA range only.
- **Record finding (methods_unavailable, SNR):** "raw SNR means range from about 14 to 27 dB". Cell 46 shows TA raw means as low as 11.8 dB under mln.
- **Cell 70 and the record's fig9 notes:** "The mean condition holds" / "only the mean condition is measured". As set out in section 1, it holds mainly in the saturated fmax_b reading: 24 of 24 there, against 4 of 24 for fmax (cell 69).
- **Cell 61:** "where the DT timing is as expected". **Summary (cell 75):** "Its activations follow the known timing of GL and TA in walking." The check in cell 52 is only relative: GL more active in stance than swing, TA more active in swing than mid stance.
  - Cell 52 still shows DT marking TA active 40–65% across 10–50% of the cycle, where TA should be quiet.
  - TA is active over 67% of all samples, and GL 53% at 90–100% of the cycle.
  - "Consistent with" would be accurate; "as expected" is not.
- **Summary (cell 75):** "which is why the two disagree on counts". The outputs do not show this. CWT covers more of the stride (80% against 29%) but finds fewer intervals per stride (3.13 against 5.66, cell 57), so coverage alone does not explain the counts.
- The entry README matches the record outcome for outcome, and its other statements are supported (cells 3, 5, 6, 8, 10, 54, 76).

**My round-1 reasons in the record.** The `verifications` block restates them accurately, with problem numbers attached to the right claims. One error is mine: my round-1 table cited "problem 4" for fig7 where it should have been problem 5, and the record copied it. Problem 6 (the 30 ms rule) is cited only through the C item under sim-detection-accuracy; that is acceptable, as I rated it as not affecting a conclusion.

## 3. Round-1 points

Resolved:

1. **DT noise level.** The noise is now taken from the band-passed signal, with r0 and the first threshold set from the SNR. The active fraction and timing are printed (cell 52), and the old setting is kept as `dt_densigma`.
2. **Frequency saturation.** The share of co-contractions at the grid edges is printed, and a 10–1000 Hz grid is run (cells 69 and 72).
3. **Simulation run under one reading.** The rectangular variant is now run under all readings and seeds, and one pair under each reading is plotted (cells 21–38).
4. **Seed dependence.** Now stated, with `seed_sensitive` flags.
5. **fig7 carries little weight.** Now stated.
6. **30 ms rule in the simulation.** Run without it (cell 23).
7. **Subject selection.** Stated, with S28 and S31 discussed.
8. **Definition of raw.** Stated.
9. **CWT time shift.** Left as is, which I accept.
10. **Lenient precision.** Strict precision is now printed.
11. **The C items.** All are done except the paper's figures.

Remaining, bearing on a conclusion:

- **fig10.** The outcome rests on a near-tie in 1 of 48 combinations. I would record not_reproduced.
- **fig9.** The mean condition is largely set by the grid. The outcome should be shown as resting on 4 small fmax(a) differences.
- **Simulation reading.** The two readings of sigma are about equally supported and give opposite outcomes for sim-detection-accuracy and for three of the error claims. The record should say this without favouring one reading.
- **DT reference.** It is better, but TA activity in mid stance is still high. No outcome changes, because every DT variant fails fig8 and same-number-of-intervals.
- **Paper figures.** Figures 4 and 7–10 have still not been seen.

## 4. Findings rated critical

Findings 1, 2 and 3 are rated `critical`.

- **Finding 1 (S13 and S28 are one recording).**
  - Cell 6 (tag `finding-duplicate-s13-s28`) shows the same SHA-256 (5f94940d…) for S13.dat and S28.dat, equal headers, and equal Subject_info rows.
  - For 1.0.0, cell 5 shows every .dat is identical between versions and only S21.hea differs, so the duplicate is in 1.0.0 too.
  - Cell 49 prints the paper's different Table 2 rows for subjects 13 and 28.
  - Critical is right: this is one recording deposited as two.
- **Finding 2 (S21 left-leg labels shifted, both versions).**
  - Cell 8 (`finding-s21-labels`) shows that channel 1, labelled "semg LT TIB.A", holds a goniometer, that "baso RT FOOT" holds sEMG, and that "gonio RT HIP" holds the footswitch. It also shows LT LAT.G and LT REC.F taken as TA and GL.
  - For 1.0.0, cell 10 prints the same first three labels and cell 5 shows the .dat is identical. The 1.0.0 labels of channels 6 and 7 are not printed, and neither is the mapping of RF and HAM.
  - Cell 17 supports the remapping: all 60 legs pass the stance and swing check.
  - Critical is right: data are filed under the wrong label, and taking "LT LAT.G" as GL silently gives TA.
- **Finding 3 (S1 header in 1.0.0, fixed in 1.0.1).**
  - Cell 11 (`finding-s1-header-1.0.0`) shows 3 of 14 labels in 1.0.0 disagree with the values. Channel 1 is labelled LT TIB.A and holds a goniometer; channels 6 and 7 hold sEMG and the footswitch.
  - The 1.0.0 initial values do not match the file's first samples, while the 1.0.1 ones do. In 1.0.1, 0 of 14 labels disagree.
  - So the outputs show the problem in 1.0.0 and its absence in 1.0.1. Critical is right for 1.0.0, the version the paper cites.
