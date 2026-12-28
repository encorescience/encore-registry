**Verifier report, round 2: Karlsson & Frank (2009) on CRCNS hc-6 (karlsson-2009-01)**

**1. Outcomes**

The claims file has 44 claims and the record gives 44 outcomes: 19 reproduced, 9 partially reproduced, 15 not reproduced and 1 blocked (isolation-distance-control, data_missing). I agree with all 44.

Round-1 disagreements that I now accept:
- **e1-local-replay-first-run, partially:** counting ties against the event is justified by the Supplementary Fig. 14 legend ("greater than 95% of the R² values"). The chance-level cell (cell 21) backs it: with the strict rule, 0.156–0.185 of null events with ≤4 bins pass; with ties against the event, 0.006–0.023.
- **rest-awake-e1-replay, e2-remote-replay-of-e1 and fig3c, reproduced:** their criteria do not include the candidate count, and fig3c needs only one reading.
- **rest-awake-e1-replay-per-animal, reproduced:** the criterion needs only every animal above 5%.
- **e2-immobility-cutoffs, partially:** both E1 fractions are within tolerance (cell 74).
- **rest4-pairwise-no-decline, not reproduced:** the claims file calls O7 a the natural reading.
- **different-tetrode-control, partially:** two of the three comparisons hold (cell 83).
- **instability-control, partially:** the −log10 p correlation is now p = 0.59 (cell 136).

Assumptions:
- Every outcome marked `assumed: true` states its assumptions in `deviations`. These cover:
  - the SWR tetrodes
  - the 7 Hz cut
  - inclusion of the CA2 and DG units, with a CA1+CA3 variant shown
  - artefact exclusion
  - the tie rule
  - the O1–O7 readings
- All are reasonable. One of them departs from the claims file: its header defines p as the fraction of shuffles "above" the event's R², which is the strict rule. The record states this departure, and it decides e1-local-replay-first-run, which is within tolerance under the strict rule (127/260 = 0.488, cell 29).
- Several "reproduced" outcomes hold under few of the many readings:
  - rest4-replay-both-environments: 1 of 36 readings (cell 100).
  - e2-local-replay-of-e2: 4 of 18 (cell 71).
  - rest-awake-e1-replay-per-animal: O3 b readings only. Con's fractions (0.31–0.38) are far from 0.227 ± 0.023, so the claims file's check of which animal is animal 1 fails (cell 41).
  - rest-awake-e1-replay: the main reading is 0.3971 against a lower bound of 0.397 and depends on the seed. Rows 16 and 18 (0.417 and 0.412) are within with a clear margin (cell 38).

  The criteria allow all four, and the record says so for each.

**2. Text against outputs**

Most sentences match the outputs. These do not:
- **Cell 60, and the fig3d notes:**
  - "awake R2 exceeds both quiescent values at p < 1e-10 in all 16 rows" leaves out the CA1+CA3 variant in the same table (cell 59). In row 19 of that table, awake against q60 gives p = 1.4e-9.
  - "The 60 s value exceeds the 5 s value at p < 1e-7 in one row" misses variant row 17, where p = 4.3e-10.
- **fig3c notes:** "the passing rows are those with all SWRs under the main reading, the rate cut-offs and statistics over the day". In cell 55 the passing rows also include O1 b and mean-speed rows (rows 3, 5, 7). Statistics over the day pass only with O1 b (rows 19 and 23; rows 17 and 21 give 1.5e-10 and 1.2e-10).
- **Cell 84, the different-tetrode notes, and the round-1 response:** "not higher than with all pairs" and "the E2 comparison fails". Cell 83 has one reading where it is higher: statistics over the day, all E1 cells, any SWR spikes, 0.0727 against 0.0675, p = 0.035. The outcome does not change.
- **README, "the candidate events are about half the paper's in every condition":** in cells 20 and 100, Rest 4 has 36/147 and 32/128 (about 25%) and E2 in E2 has 123/330 (37%). The record's own finding gives 24% to 63%.
- **README, "about 15 minutes in all" for streaming:** cell 3 prints "loading took 20.6 min".
- **README table:** several claims appear in no row, including behavior-alternation, choice-point, supp-table1-rest2-rest3 (not reproduced), e2-immobility-cutoffs, decay-control and different-tetrode-control. The "Pairwise … Partially reproduced" row hides supp-table1's not_reproduced.

The Summary (cell 138) matches the outputs, as do the other Result cells and the record notes I checked: cells 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 63, 66, 69, 72, 75, 78, 80, 82, 87, 89, 91, 94, 96, 98, 101, 103, 105, 107, 110, 114, 116, 118, 120, 122, 125, 128, 131, 134 and 137.

The record's verification `reason` fields give my round-1 reasons faithfully, near-verbatim. Problems 1, 7 and 10 and one item from my section C are attached to the right claims, and the others are answered in `reviewed`.

**3. Round-1 points**

Resolved:
- **(1) Ties in the shuffle test:** ties now count against the event; decoded bins per event and the chance level are printed (cell 21).
- **(2) Fra days:** experiment day 9 is added without its Rest 1, and day 18 is shown to be absent from the data set (cells 5 and 7).
- **(4) Artefacts:** artefact epochs are excluded, and no epoch analysed has fewer than 5 SWRs per minute (cell 13).
- **(5) CA2/DG units:** stated as an assumption, with a CA1+CA3 variant shown throughout.
- **(6) Readings:** every reading is now run.
- **(7) supp11:** recorded as a finding about the paper and put as a question for a reader.
- **(8) Speed docstring:** corrected (`replay.py:30`).
- **(9) Overlap at 5 s:** no SWR has an immobility time of exactly 5 s (cell 18).
- **(10) Choosing the reading that fits:** for second-run, the main reading is now within tolerance. For rest4-pairwise-no-decline the decision is recorded.
- **Section C:** the spike-file fields are now printed (cell 136).

Remaining points that bear on a conclusion:
- **Candidate deficit (problem 3), set out but not explained.** Candidates are 24–63% of the paper's counts (cells 20 and 100). Cell 20 gives a lead: at any speed, the E1-run candidates are 561 and 587 against 612 and 717. This suggests the paper did not apply the 2 cm/s cutoff in the runs, or applied it differently, but the rest-box and E2 deficits remain. The low-n claims still rest on few events: Rest 4 (n = 36 and 32), Con (5–14), joint counts and fig5 Rest 4 (n = 11).
- **Chance level of the shuffle test.** On identity-shuffled maps it is 15–18%, and 21–23% for events of 8 or more bins (cell 21), against the paper's 5%. The replay fractions (about 0.39–0.47) are still about 2.5 times this level, so the "above chance" conclusions hold. The comparisons with the paper's tolerances assume the paper's events had the same inflation. This is recorded as a finding about the paper.
- **Tie rule against the claims file.** The rule departs from the claims file's wording and decides e1-local-replay-first-run (see section 1).

**4. Critical findings**

No finding in the attempt record is rated `critical`, and none should be:
- **Finding 1, mirrored track coordinates (cell 9):** minor is right. The problem is plain in the values, about 29–100 cm off before mirroring and 4–5 cm after.
- **Finding 2, undocumented epochs:** minor, cell 11.
- **Finding 3, artefact epochs:** minor, cell 13. The SD ratios of 3.2–15.3 and the Bon epoch with 11 of 18 tetrodes flagged check out.
- **Finding 4, CA2 and DG labels:** minor, cell 5.
- **Finding 5, single amplitude per spike:** minor; the columns are printed in cell 136.
- **Finding 7, missing day:** minor, cell 7.

Findings 6, 8 and 9 are about the paper and carry no severity.
