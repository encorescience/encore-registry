**Verifier report, round 2: Browe et al. 2023 (doi:10.7554/elife.81978), Dryad 44j0zpchc v219238**

The claims file has 40 claims and the attempt record has 40 outcomes: 31 reproduced, 7 partially reproduced and 2 blocked (data_missing).

### 1. Outcomes and assumptions

I agree with all 40 outcomes. Each one matches the claim's criterion applied to the printed outputs.

No outcome in the attempt record carries `assumed: true`. The assumptions the outcomes do rest on are stated as deviations or in the notes, and each is reasonable:
- The bin label is read as the upper edge of its bin. The lower-edge variant is now run as well.
- Per-slice I/O means are taken over the deposited cycles, which the claims allow.
- The Figure 3C ChrMP459 I/O file is read as premotor to XIIn. The record says this is not established, and the file only feeds a check of one mean.
- All 11 HO-2 null slices are used as the comparison group, as the criterion prescribes, with Slice 1–7 run as a variant.

I found no new place where the claims file misreads the paper. The Table 1 HO-2 null criterion ("p = 0.050 read as not below 0.05", partial when one part holds) matches the paper's Results and Table 1.

### 2. Sentences the outputs do not support

These are all minor, and none changes an outcome.

- **Missing I/O cells.** The record's `verifications.reviewed` says the gap counts "show missing cells only at the ends of columns, 2 in all", and the fig2d-io-ratio-ho2-null response says "missing cells are at the ends of the columns". Cell 8 prints "Missing cells between the first and last value of a column, over all I/O files: 2". So those 2 cells are inside columns, not at the ends.
- **"Column for column".** The record's fig1d-io-ratio-chrmp note says Table 2's ChrMP.3 sheet "holds the ChrMP459 values column for column in the same order", and cell 36 says the same. Cell 35 finds no ChrMP.3 column for Figure 1D 'Slice 5' (row 4), and cell 10 shows ChrMP.3 has 33 slices. The sheet holds 33 of the 34 in order.
- **Finding 1, Figure 1D.** It says "'Slice 3' and '20d15000' hold the same … I/O ratios in both baseline (22 cycles) and ChrMP459 (19 cycles)". Cell 12 shows that the ChrMP459 column is '20d15000A' and that 19 non-zero values are shared. Cell 8 shows the ChrMP459 'Slice 3' column holds 23 numeric cycles, 4 of them zero.
- **README, "the empty, 'N/A' and zero cells of every I/O file".** Cell 8 leaves out the NaHS and tolbutamide I/O files. These hold one value per slice, so the omission is harmless, but the wording is too broad.
- **Finding 10 and the Summary, the README's "row 30".** Cell 20 cuts the matching README lines at 200 characters, before the phrase appears. The output shows only that the files have 26 rows, not the README sentence itself. The other README errors (47, 200 µM, 1 mM, L-PAG, "preprint") are printed.
- **README, "It runs in under a minute".** No output shows a run time.

Every other number in the "**Result:" cells (24 to 136), the Summary (cell 137), the README and the record's notes matches the printed outputs. I checked each claim's notes against its cell.

The record restates each of my round-1 reasons in my own words, with problems 1 to 7 attached to the right claims and problems 8 and 9 recorded in `reviewed`. One small omission: problem 3 is attached to fig7e-double-null-io-ratio but not repeated for fig8b-lpag-io-ratio, although the response there covers it.

### 3. Round-1 points

Resolved:
- **Problem 1.** U54 holds the typed number 0.0502, not a formula. Other tests and a leave-one-out run are printed (cell 44), and no test gives 0.0502. The files cannot settle this further.
- **Problem 2.** The pairing table is printed (cell 35). Without the four slices whose headers differ, p = 8.1e-06.
- **Problem 3.** All 11 slices now lead as the criterion's fallback (cells 102 and 108).
- **Problem 4.** The README descriptions are printed (cell 8), and the deviation says the reading is not established.
- **Problem 5.** The lower-edge reading is run (cells 23, 41 and 59).
- **Problem 6.** The counts table is printed (cell 23), and the record asks the authors.
- **Problem 7.** The SEM gap is discussed in cells 103 and 109.
- **Problem 8.** The 46/47 file count is corrected (cell 4).
- **Section C.** Every output I asked for is now printed (cells 8 and 35).

What remains that bears on a conclusion:
- **table1-ho2-null-frequency-amplitude.** The amplitude part fails at Student p = 0.04984 against the paper's 0.050 (cell 44). The verdict still depends on the fourth decimal place. The record says so, and this cannot be fixed from the deposit.
- **fig1b-subnetwork-chrmp.** Under the lower-edge reading, reading (a) gives 14.23%, outside tolerance (cell 23). The outcome then rests on the deposited '<50%' percentages alone. What those percentages measure cannot be identified: in 15 of 34 slices the counts do not add up to the histogram totals. The criterion accepts them, so the outcome stands, but its support is weaker than "reproduced" suggests.

### 4. Critical findings

Two findings are rated `critical`, numbers 1 and 2 in the list. Neither gives `versions` or `fixed_in`. There is one version, so no version check applies.

**Finding 1 (finding-duplicate-recordings, cell 12).** The output shows every pair the finding lists:
- Figure 4C rows 8/13, 9/14 and 7/15;
- Figure 4A rows 15/19;
- Figure 1E rows 8/33;
- Figure 1D 'Slice 3' with '20d15000' (baseline) and '20d15000A' (ChrMP459);
- Figure 3B 'Slice 1' with 'Slice 3', with 23 and 10 cycles shared at shifts of −2 and 15.

Cell 6 shows the deposited n equal to the paper's n, so the repeats are counted. The wording errors are listed in section 2.

There is one nuance. For Figure 1E row 33, cell 35 shows that the matching Figure 1D I/O columns (Slice 8 and 220613C/B) are different recordings: their cycle shares are 100/100 and 96/75. So row 33 looks like one slice's values copied into another slice's row, not one recording deposited twice. That is still wrong data that nothing in the files marks.

Critical is the right rating: recordings are deposited as separate neurons or slices, nothing marks them, and every test on these panels counts them.

**Finding 2 (finding-ho2-transmission-holds-wt-slices, cell 13).** The output shows what the finding states:
- Figure 2E HO-2 null values 76.0, 89.2, 60.87 and 41.3 equal Figure 1E ChrMP459 wild-type rows 13, 12, 14 and 15;
- the same values are Figure 7C dysregulated rows 1, 2, 6 and 8;
- the transmitted-cycle shares are 75.0, 87.5, 60.9 and 44.0 for WT1–WT4, against 100, 88.0, 58.3 and 79.2 for HO2-1–HO2-4.

Critical is the right rating: data are filed under the wrong genotype label, nothing in the files shows it, and the HO-2 null mean taken as given is wrong (64.11% against 62.55% without those four).
