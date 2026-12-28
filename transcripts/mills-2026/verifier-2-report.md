**Verifier report, round 2: Mills et al. (2026) on DANDI:001203 (0.261103.1719)**

**1. Outcomes**

The claims file has 48 claims and the attempt record has 48 outcomes, one per claim: 42 blocked, 4 partially reproduced, 1 reproduced, 1 not reproduced. I agree with all 48.

- **fig2q, reproduced.** Agree.
- **figs8, fig3h (seed-sensitive) and figs9, partially reproduced.** Agree. Each has the reason I gave in round 1, and the printed values support it (reproduce notebook, cells 21, 28–29 and 32).
- **fig2-recorded-neurons and fig5h/j/k/m, blocked (metadata_insufficient).** Agree.
- **fig1b, fig1j and figs2, blocked (not_runnable).** Agree; the reason (R methods, no R on the runner) is stated.
- **Data_missing blocks.** Agree. The parts that can be run are now run and kept separate from the outcomes.
- **Outcomes with `assumed: true`.** There are two, and both state their assumptions in their deviations:
  - figs13 (partially reproduced) assumes the pixel scale, the every-point freezing rule with incomplete frames left unscored, the 9.9 s window, and groups taken from the session description. These are reasonable.
  - figs15 (not reproduced) assumes the transient count, the spike estimate and the freezing measure. These are reasonable too. The outcome rests on Drd2 freezing (p = 0.319, n = 5; imaging cell 31). From the printed per-mouse values, dropping J895, whose conditioned session has only 29% of frames scored, still gives p ≈ 0.23. The deviation calls the count-each-excursion-once rule "the claims file's reading", but the claims file only says "peaks above 2 SD". Either reading leaves the outcome unchanged.

I found no place where the claims file misreads the paper.

**2. Sentences the outputs do not support**

- **fig2p** (reproduce cell 39, and the record's fig2p notes): "for CS-shock phasic and sustained the CeA share is as large or larger". Cell 36 shows otherwise for CS-shock sustained with 10 ms bins: ASt 0.152 against CeA 0.091 under both readings.
- **Shock counts** (reproduce cell 11): "28 and 29 in two mice, where 30 shocks are logged". Cells 9 and 10 show mouse 3024 logs 29 shocks, not 30.
- **Unit counts** (record, fig2-recorded-neurons notes): "the unit counts are 3 to 9 times the paper's". Cell 18 gives 6.1 to 8.9 times (1515/193, 885/145, 633/71), and 1.2 to 5.8 times with the 'good' label.
- **Pairing** (record, fig2 notes and finding 11): "every shock co-terminates with a CS-shock tone". In cell 10, mouse 3012 has 2 of 30 shocks with no logged tone. Cell 11 itself states this exception.
- **Imaged trials** (imaging cell 11, and finding 10's "30 imaged trials elsewhere"): "Each session has 60 CS events and 30 imaged trials". Cell 6 shows 27 for K035, 22 for G4B2-C8-6860 and 0 for C3-J670-Disc7Unp.
- **Room labels** (record, figs15 deviation): "Room A is unconditioned for J907, J908, K010, K029, K047". No printed output shows rooms; cell 31 drops the description column.
- **Shock movement** (imaging summary, cell 33): "5 paired sessions with no movement at the shock". Cell 9 shows C6-J588 at 8.3 cm/s after the shock against 2.3 before the tone. The finding's narrower wording (no peak of 20 cm/s or more within 1 s) is what the output supports.
- **Freezing and scale** (imaging cell 28, record figs13 notes, response): "which is why freezing changes little with the scale". This is an inference. The 0.2–1.5 px bin does not cover the 1.3–2.0 px range that a ±20% scale moves the threshold through.
- **Spike clock** (finding 1): "Spikes do share the trial clock". Cell 12 shows this in 8 of 12 sessions; for the other 4, cell 15 itself says the clock is not established.
- **README:** "The 13 Neuropixels files, which hold all TS units, 9 of the paper's mice and all unpaired…". Cell 4 shows 13 subjects (9 paired, 4 unpaired), and no output identifies any TS unit (cell 18: TS = 0).

Every other sentence I checked in the Result cells, both Summaries, the README and the notes matches the printed values. The README's claim counts (17, 13, 4, …) add up to 48.

The record states my round-1 reasons in my words, taken from my report, with the problem numbers attached. Problem 10 is not quoted in any reason, but it is answered in reproduce cell 10.

**3. Round-1 points**

- **Resolved:** problems 1 (groups), 2 (ROIs not curated, now blocked), 3, 4 (the floor is now printed), 5 (cells 35–38), 6 (transient_count), 8, 9, 10, 11 and 12 (9.9 s window). All of section C is answered.
- **Mostly resolved:** problem 7. Missing points are no longer counted as still, the summed reading is run, and exactly repeated frames are at most 1.9%. I re-tested `transient_count` and `freeze_dart` (each/sum/lenient) on synthetic input, and they behave as their docstrings say.

**Remaining point that bears on a conclusion:** whether the freezing measure tracks behaviour or the tracking of each video. This affects figs13 and figs15.
- The share of single-point steps below 0.2 px ranges from 11% to 89% across sessions (imaging cell 26).
- The six C-cohort Drd2 sessions sit at 11–24% and have defensive shares of 0.003 to 0.09.
- The every-point and summed readings give almost identical freezing (cell 27), so freezing is mostly frames in which every point barely moves.
- figs15 compares two different sessions per mouse, so differences in tracking between sessions enter the test directly.

**Checked, does not change an outcome:** removing from the figs13 Drd2 paired test the 4 sessions with no shock-locked movement (C1-J642, C6-J588, C6-J650, J933) gives p ≈ 0.25 from the cell 26 values. The test still fails.

**4. Critical findings**

No finding gives `versions` or `fixed_in`.

- **Finding 1 (pose not on the trial clock), cell finding-pose-clock (reproduce cell 13).** The output shows what the finding states:
  - Speed at the shock is 2.9 to 9.0 cm/s.
  - The best lags are −27.5 to 112.5 s.
  - The last pose time differs from the end of the ephys recording by −63 to 183 s.
  - 24 of 30 shocks in 3012 and 19 of 29 in 3024 sit within 1 s of the best lag.

  `critical` is right: the signals are on different clocks and no file says so. The finding's sentence on the spike clock should say 8 of 12 sessions.
- **Finding 2 (Open Ephys session 6197 deposited twice), cell finding-duplicate-session (reproduce cell 8).** The output shows the same identifier and identical spike trains (11 units), trials and pose. `critical` is right: one session is deposited as two.
- **Finding 3 (imaging session J933 deposited twice), cell finding-duplicate-imaging (imaging cell 5).** The output shows identical fluorescence (13278 × 331), timestamps that differ by 19.9 to 69.3 s, and 30 corrected trials in each copy. That supports a duplicate deposit, which is `critical` by definition. The output does not compare the two copies' CS event or trial times, so "at least one copy aligns the imaging wrongly to the cues" is inferred, not shown. The rating stays `critical`; the cell should print that comparison.

The other findings are not rated `critical`. Finding 7 (5 paired imaging sessions with no shock movement) would be `critical` if the events are off the clock, but the data do not settle that, so `major` is acceptable.
