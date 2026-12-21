**Verifier report, round 2: jacobsen-2022-02**

**1. Outcomes**

The claims file has 29 claims and the attempt record has 29 outcomes: 22 blocked (data_missing), 6 reproduced and 1 partially reproduced. I agree with all 29.

- **fig5c-functional-cell-types: reproduced, assumed.** I agree. The assumption is stated: the shuffle shift is at least 20 s (reading b). It is reasonable and the outcome depends on it. Under reading (a), T4 C50 scores 0.482 against a threshold of 0.494 to 0.497 (cell 21), so no border cell is found. The deviation now says this.
- **fig5c-responsive-grid-cell: reproduced, not assumed.** I agree. T1 C89 is a grid cell under both shuffle readings, and the criterion accepts either pulse reading (cells 21 and 27), so no assumption is needed.
- **fig5c-example-cells: reproduced, assumed.** I agree. The assumption, that each cell gets its own day-17 laser epoch, is stated and reasonable. With one epoch for both cells, 7 or 8 of the 9 values match (cell 30).
- **figs3-stable-input-cell: reproduced, assumed.** I agree. Both assumptions are stated and reasonable: the open field is the first 1800 s, and the six units are one cell (waveform correlations 0.918 to 0.998). Over the whole tracked period 17 of 18 values match (cell 33).
- **figs4-nonresponsive-cells: partially reproduced.** I agree (cell 36).
- **responsive-cells-at-19-days: reproduced.** I agree (cell 39).
- **mec-inputs-from-two-weeks: reproduced, assumed.** I agree. The assumption is stated and reasonable: pulse time is the TTL onset. The assumption is only needed because cell 42 uses R-a with its unwidened 2 to 4 ms band, as this claim's criterion is worded. With the 1.8 to 4.4 ms band used for fig5c-responsive-grid-cell and figs3, the offset readings on day 14 also count as responsive (1.81 and 1.99 ms; R_a_wide is True in cell 18). Under that band the outcome would not depend on the pulse reading. This is an inconsistency in the claims file, which I report and do not correct.
- **The 22 blocked claims.** I agree. Cells 5 and 16 show nine NWB files holding only electrophysiology from subjects 58313 and 70375.

**2. Sentences the printed outputs do not support**

- **Cell 25**, repeated in the record's deviation for fig5c-functional-cell-types: "Under reading (a) the shuffled scores fall off with the size of the shift … so the upper tail under (a) comes largely from shifts that leave the spike train close to its own."
  - Cell 22 shows this clearly only for T4 C16 (rho −0.94). For T4 C50 it is weak (medians 0.474 against 0.407, rho −0.29).
  - For the grid cells it is reversed: T1 C89 has a median of −0.107 for shifts under 5 s against 0.239 for 5 to 20 s (rho +0.18), and T1 C50 has 0.019 against 0.065 (rho −0.12).
  - Only medians are printed, so nothing shows where the upper tail comes from. The sentence should be limited to T4 C16, and to T4 C50 more weakly.
- **Attempt record, figs4 notes:** "four of the six values and the absence of a response hold under every reading." This is wrong for the mean vector length. Cell 36 prints it within 0.81 to 0.99 in only 30 of 32 choices: 36 bins with sigma 3 gives 0.794 and 0.797.
- **Attempt record, fig5c-functional notes, and cell 25:** "No shuffle of T4 C50 had a NaN score … at most 2 of 200 shuffles of any unit were dropped." The NaN counts in cell 22 are for the claim seed only. The sentence should say so.
- **README:** "It takes about eight minutes, seven of them for the shuffles." Cell 45 prints 5.9 min, and cell 20 prints 310 s for the shuffles.
- **Cell 6:** "in trains of six … trains are separated by about 2.1 s". No printed output shows the train structure; cell 5 prints only the median pulse interval, 100.12 ms. The claim is plausible (275 pulses in about 120 s) but not shown.
- **Cells 28 and 9, small wording points:**
  - Cell 28 says "Nine of the twelve units". These are 12 unit-sessions of 7 cells, and the record says "twelve units" as well.
  - Cell 9 says the response fraction is "many times" the pre-pulse fraction. For T1 C57 epoch 0 the ratio is 29.45 against 12.73, about 2.3 times (cell 8).

Every other sentence I checked matches the outputs: all the Result cells, the Summary (cell 44), the README table and checks list, and the notes of all seven tested outcomes.

**Whether the record states my round-1 reasons in my own words:** it does, for all 29 claims, and the `reviewed` field covers problems 7, 8 and 9 and the SHA-256 point. One correction to my own round-1 text, quoted in the figs4 reason: I gave the MVLs of the 8 choices with the peak within tolerance as "0.857 to 0.915". Cell 36 prints 0.897 to 0.910. My range was wrong, and the conclusion does not change.

**3. Round-1 points**

Resolved:
- Problem 3: the combined check now uses the right tolerances, and the gap in the claims file has been passed to a reader as a question.
- Problem 4: the first-275-pulse variant is printed (cell 33). Day 14 session 2 gives 2.95 ms and 48.00%; day 15 session 1 matches with all 278 pulses.
- Problem 6: NaN counts are printed (cell 22).
- Problem 7: now a finding, with a speed check (cell 13).
- Problem 8: now recorded as a deviation.
- C items: ring correlations and autocorrelograms are printed (cell 23), the shuffle distributions are printed (cell 22), the first 275 pulses are tested (cell 33), and the head direction variants are printed (cell 36).

Still open, and bearing on a conclusion:
- Problem 1, the shuffle reading. The border cell, and so the fig5c-functional-cell-types outcome, rests on reading (b). The supporting argument is overstated, as quoted in section 2.
- Problem 2, the epoch choice per cell. It decides between reproduced and partially reproduced for fig5c-example-cells.
- Problem 5 and the identity of the cell in figs3-stable-input-cell. The 1800 s window and the assumption that the six units are one cell decide between reproduced and partially reproduced.
- The pulse-reading assumption for mec-inputs-from-two-weeks, which matters only under the unwidened R-a band (section 1).

Not resolved, with no bearing on a conclusion: the SHA-256 equality still rests on the cell 5 output.

**4. Critical findings**

No finding in the attempt record is rated `critical`. The ratings are four major, three minor, and four methods_unavailable with no severity.

None should be raised to critical. The LFP timestamp restarts (finding 4) are "signals on different clocks", but the backward jumps show in the timestamps themselves (cell 14) and no claim uses the LFP. That finding could be `minor`, not `major`.

The day-17 position extent (finding 3) may be a scale error. It is visible in the values (cell 13), and the only cell classified in that session is the head direction cell T4 C16, which is not spatial. `major` or `minor` are both defensible.
