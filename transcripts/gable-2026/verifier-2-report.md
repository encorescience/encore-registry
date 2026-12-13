**Verifier report, round 2: Gable et al. 2026 on DANDI:000010 (0.220126.1905)**

The claims file has 34 claims (34 `- id:` entries) and the attempt record has 34 outcomes. Four claims are tested (figs4-*); the other 30 are `blocked`, `data_missing`. As in round 1, the claims file's rule is that a claim's outcome "is the one they all give" across the readings. For the three pair claims the 64 readings do not all give one outcome. The record therefore rests each of them on an adopted reading, Da O1b O2b O3a Ga Pa, citing protocol author step 1.6, which is still not among my materials.

### 1. Outcomes

| Claim | Agree? | Assumption (`assumed: true`) |
|---|---|---|
| figs4-session-selection: not_reproduced | **Yes.** All 64 readings fail. `MATCH = []` and `PART = []`; the best is 7 + 3 mice under D b and 6 + 2 under D a (cell 19). `measured: [8, 14, 417, 4414]` matches the adopted reading (cell 23), where 8 is the total of 6 + 2 mice, against the claims file's 11. | Stated. The outcome holds under every reading, so only the measured values depend on the assumption. |
| figs4-lowest-couplers-correlated: reproduced | **Yes, conditional on the adopted reading.** It gives 0.0566 with Holm p 0.0007 under all five seeds (cells 31 and 32). The result is not robust: 8 of 64 readings give reproduced, 46 partially and 10 not reproduced (cell 31). The two neighbouring defensible choices give partially reproduced: D b gives 0.0507 and O2 a gives 0.0496 (cells 31 and 29). | Stated, and reasonable. D a is the right test of the claim about neurons. O2 b is defensible but not clearly better than O2 a, the more literal reading. The record says so. |
| figs4-high-couplers-correlated: not_reproduced | **Yes.** Bin 5 gives 0.0051 (p 0.28), bin 6 0.0187 and bin 7 0.0483 (cell 35). Bin 6 is 0.0097 to 0.0479 in every reading, so it never reaches its tolerance. | Stated, and reasonable. Under D b, 21 of 32 readings give partially reproduced. |
| figs4-middle-couplers-not-correlated: reproduced | **Yes, conditional.** Holm p is 0.29, 0.88 and 0.55 (cell 38). It fails with the duplicates kept (bin 2 p 0.0057). It also fails when the recorded photostimulation trials are kept, with bins 2 and 4 at p 0.0156 (cell 29). | Stated. P a is reasonable for using the sessions without a record (cell 25: at least 3 of the paper's 8 Sim1 mice must be such mice). Treating those sessions as having no photostimulation trials cannot be checked. Cell 29 shows that such trials can make middle bins significant, and 4 of the 14 adopted sessions come from mice 210862 and 210863. |
| 30 imaging claims: blocked, data_missing | **Yes.** | None. |

### 2. Statements against the printed outputs

Nearly every number checks against the outputs. These do not:

- **Cell 33, and the lowest-coupler notes in the record:** "In every P a reading bin 1 is positive with Holm p = 0.0007 (0.034 to 0.066)." Cell 40 shows Da O1a O2b O3b Ga Pa with bin 1 at 0.0342 and **p 0.0020**. It is still significant, but the stated p is wrong for that reading.
- **Cell 41 (Summary):** "the paper may have kept both, which comes closer to its mice and gives partially reproduced for the lowest and highest bins and not reproduced for the middle bins." This is true only for Db O1b O2b O3a Ga Pa. Over all D b readings (cell 40), the lowest claim gives 4 reproduced and 28 partially; the high claim 21 partially and 11 not reproduced; the middle claim 22 reproduced and 10 not reproduced. The sentence needs "in the adopted reading".
- **Finding 1 and the README:** the duplicates "more than double the same-range excess (0.130 against 0.048 without them)", and "Counting each duplicated unit once more than halves the top bin's difference". The two numbers come from different session sets: 17 sessions with 340 units against 14 sessions with 277 units, with different bin edges (cell 24). The notebook does not separate the effect of the duplicates from the change of sessions. The 11 self-pairs in the top bin (cell 27) make the direction credible, not the size.
- **README:** "It takes about 10 minutes." Cell 40 prints a total of 225 s. This is cosmetic.
- **Clock check, record notes:** these say the clock "is not established" in 210862_20130626 (cell 8). That session is in the adopted reading (cell 24), and neither the notes nor the notebook test the results without it. See section 3.

Everything else agrees with the outputs:
- the mice, session and pair counts (cells 19, 23 and 24);
- the candidate pool and the never-selected mice (cells 5 and 25);
- 0.0547, 0.0549 and 0.0496 (cell 29);
- the outcome counts 8/46/10, 40/24 and 41/23, and 15/17 for P a (cells 31, 35, 38 and 40);
- the 906 trials, 559 non-performing and 347 hit (cell 5);
- the decoding values 0.501, 0.774 and 0.51 to 0.55 (cell 8);
- the 13 unrecorded candidate files (cells 5 and 13).

**My round-1 reasons in the record:** these are stated faithfully, close to my wording, with nothing lost or added, for all four tested claims and the blocked ones.

### 3. Round-1 points

**Resolved:**
- **Problem 2, the near-duplicate pairs.** They are now dropped under D a; cell 29 prints r 0.947 and 0.848 and bins 7/7 and 7/6, and 219030_20130829 leaves the adopted set.
- **Problem 4, O3a against O3b.** This is now noted.
- **Problem 5, the trials without events.** These are now characterised (cell 5).
- **My section C requests:**
  - The trials-table columns are now printed, and there is no photostimulation column (cell 3).
  - The adopted reading's contents are now printed (cell 24).
  - Under D b, units per session are 18 to 24, which fits the code's 18 to 25 (cell 25).
  - The 906 trials are now broken down by session.
- **Problem 3, partly.** P a is now backed by the candidate-pool argument (cell 25), and G a by the pool holding only two Cre-only Tlx mice.

**Remaining, and bearing on a conclusion:**
1. **Readings disagree.** The pair-claim outcomes are not the same under all readings, so the claims file's rule is not met. The adopted reading depends on author step 1.6, which I cannot check. For the lowest-coupler claim, "reproduced" holds under D a with O2 b; D b or O2 a each turn it into partially reproduced.
2. **The P a assumption.** Treating the sessions of 210861 to 210863 as having no photostimulation trials cannot be checked. Cell 29 shows that photostimulation trials make middle bins significant, so the middle-coupler "reproduced" depends on it.
3. **The clock check.** It fails in 210862_20130626, which is one of the 14 adopted sessions, and there is no sensitivity run without that session. With bin 1 only 0.0026 above the tolerance's lower edge, this could matter.
4. **The protocol.** It is still unavailable, so the D, G, P and step 1.6 citations are still unchecked.

The ±10% tolerance on Table 5's 0.06 values (round-1 point 7) does not change any outcome.

### 4. Critical findings

Two findings are rated critical: numbers 1 and 9 in `findings`. Neither gives `versions` or `fixed_in`.

- **Finding 1: each phototagged unit is deposited twice, as a Pyr copy.** Its cell, 11 (`finding-duplicate-units`), shows identical spike arrays for three PT/Pyr pairs. It also shows 72 exact pairs in 50 of 99 files, 72 tagged units, and no tagged unit without a twin. The 45 PT / 27 IT split is in cell 3. The effects in the analysis are in cells 27 and 32, not in the named cell: 11 self-pairs in the top bin, 1 in bin 5. The claim that one Tlx session reaches 18 units only through the duplicates (218453_20131014) is inferred from cells 5 and 24, not printed directly. The 0.130 against 0.048 comparison is confounded by the change of sessions (section 2). **Critical is right:** this is one unit deposited as two, and nothing in the files marks the pair.
- **Finding 9: near-duplicate units in sub-219030 ses-20130829.** Its cell, 16 (`finding-near-duplicate-units`), shows shares of 0.976 and 0.981 within 0.5 ms, almost no exactly equal spike times, and the stated spike counts. "No other pair above 21%" is shown in cell 9 (next highest 0.214). The correlations 0.95 and 0.85 and the top bins are in cell 29. The drop below 18 units follows from cell 5 (19 units above 0.5 Hz) and cell 29 (the session leaves the set). None of these are in the named cell. **Critical is right:** each of these spike trains holds another unit's spikes, unmarked in the files.
