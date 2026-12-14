**Verifier report, round 2: Ramachandran et al. (2026), DANDI:001363 version 0.260826.1943**

**1. Outcomes and assumptions**

The claims file has 34 claims and the attempt record has 34 outcomes. All 34 are `blocked` (data_missing), and I agree with each one, for the same reasons as in round 1:
- **No rigid-electrode recordings:** this blocks fig1, fig1m and fig1n.
- **No weekly recordings:** this blocks figs1c.
- **Simulation output not deposited:** this blocks the four fig2 claims.
- **No waveforms:** cell 7 shows 213 units tables whose only column is `spike_times`, and no file with both units and raw traces. This blocks fig7a.
- **Through fig7a:** the 22 per-cell-type claims depend on fig7a, and figs2 depends on it through fig4a.
- **No temperature recordings:** this blocks figs5 and figs5d.

No outcome carries `assumed: true`. Cells 2 and 23 call two things assumptions: how `series_of` assigns the 1500 Hz, 30% DC, 100 kPa files, and the voltage-to-pressure mapping. Both feed only the descriptive all-unit tables and decide no outcome, and both are reasonable.

**2. Statements against the printed outputs**

I checked every sentence of the cell 29 Result, the Summary (cell 34), the README and the record's notes. Most match the outputs exactly. These do not:
- **Finding 9 (about the paper):** it says "2 of 5 a 1500 Hz amplitude ratio above 3". Cell 27 gives 1 of 5 under F2 and 3 of 5 under F1. The "2 of 5" is my round-1 figure from the 20 s approximation, which is now stale.
- **Summary, cell 34:** "Two of these files (BH677 and BH696 at 50 V) also hold 16 units". BH677 is not one of the three 30 Hz files ("these"). Cell 22 also prints only paths (`sub-BH677_ses-20250903T144329`, `sub-BH696_ses-20250915T200828`), not identifiers. So the labels `BH677_30_300_50v` and `BH696_30_300_50v` in finding 12 and the Summary are not shown by any output.
- **README:** "a search for duplicate recordings (raw traces compared sample by sample …)". Cell 12 compares one hard-coded pair, on three 1 s stretches plus shape, identifier, start time and trial times. No output shows a search over the 55 raw files.
- **README:** "It takes about 20 minutes". Cell 33 prints 11.9 min.
- **disc-sham-no-response note:** "the 5 others have p of 0.19 to 0.69". In cell 25, the other five sham recordings have delayed p of 0.31 to 0.69. The value 0.19 is BH670's time-locked p, so the range mixes the two windows.
- **Finding 1:** "22 of the paper's 34 claims are blocked by it". Counting fig7a itself and figs2 (through fig4a), 24 are blocked by the missing waveforms.
- **Cell 14 markdown:** "The 15 files with fewer than 500 trials". Cell 15 prints 13. This is not a conclusion cell, but it is wrong.

The verification entries give my round-1 reasons in my own words, almost word for word. Their cell numbers refer to the round-1 notebook: the flexible-half cell 24 is now cell 27, and the fig1n variant cell 27 is now cell 31.

**3. Round-1 points**

All seven points are resolved:
1. **Rigid-labelled units may be artifact:** resolved. Cells 19 to 22 add pulse-phase locking, shared spikes, the shortest inter-spike interval (at least 1.27 ms, a detector dead time) and units per file.
2. **Series assignment:** resolved. Cells 5 and 24 show 1500_200_10V in the pressure series only, 1500_300_10V in the 100 kPa DC and PRF series only, 90% DC left out, and the sham under both readings, S1 and S2.
3. **Raw-trace clock:** resolved. Cell 4 prints starting_time 0 s, conversion 1 and offset 0 for every raw-trace file, `raw_windows` now reads them, and cell 18 limits the alignment check to BH627, BH633 and BH643.
4. **Reading F1:** resolved. It is now computed on the whole recording.
5. **Trial counts:** resolved. Responses use the first 500 trials (T1), and cell 15 prints the change under all trials (T2), at most 0.96 points.
6. **Subject selection in the fig1n variant:** resolved. Cell 31 runs on all five raw-trace subjects.
7. **Identifier parsing:** no change was asked for.

The three "Not checked" items are also addressed. Cell 22 covers inter-spike intervals and coincident spikes, cell 4 the clock attributes, and cell 25 the sham alone.

What remains that bears on a conclusion:
- **Flexible-half measure differs from the criterion.** The fig1 criterion measures the peak-to-peak of the trial-averaged *bandpassed* trace. Cells 27 and 31 use the deposited traces with no filter, and no output shows whether those traces were already bandpassed. In BH627 and BH633 the multi-unit crossings rise from 0.36 to 25.1 and from 0.68 to 45.2 per channel per second in 0 to 67 ms. The deflection may therefore be partly an evoked response, not vibration artifact. This affects "would fail the criterion in 3 of 5 subjects" in the fig1 notes and the paper-directed finding 9. The deviation is not recorded. It does not change any blocked outcome.
- **The stale and incorrect sentences listed in section 2.**

**4. Critical findings**

Only finding 6 (duplicate recording) is rated `critical`.

- **What the outputs show:** cell 12 (`finding-duplicate-file`) shows that `sub-BH643_ecephys.nwb` and `sub-BH643_ses-20241220T195303_ecephys.nwb` have:
  - the same identifier, BH643_4500_67_50V;
  - the same start time;
  - the same shape, (24889344, 32);
  - identical samples in three 1 s stretches;
  - identical trial start times.
- **One overstatement:** "sample-identical traces" claims more than the three stretches checked. The evidence for one recording deposited twice is still strong.
- **Versions:** the finding gives no `versions` or `fixed_in`.
- **Rating:** `critical` is correct. One recording deposited as two is the defining example, and nothing in the file list marks the second file as a copy, so a per-file analysis would count it twice.

Two other findings may deserve `critical`. By the same definitions, finding 12 (`finding-shared-spikes`, rated major) partly fits "a spike train that holds another unit's spikes":
- Cell 22 shows 16 units whose trains are identical to another unit's.
- It also shows 25 units that each share more than 90% of their spikes with up to 12 other units in the same file.
- Nothing in the units tables shows either.

I would rate at least that part critical. Finding 5 (device label) may also be data filed under the wrong label, but the outputs cannot settle which label is right, so `major` is defensible.
