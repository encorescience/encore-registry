**Verifier report, round 2: Gonzalez-Suarez et al. 2022 on DANDI:000296 (0.220805.1724)**

The claims file has 45 claims and the attempt record has 45 outcomes, one per claim: 2 reproduced, 3 partially_reproduced and 40 blocked.

### 1. Outcomes

| Claim | Record | Agree? | Basis |
|---|---|---|---|
| fig1d-pure-delay-peak | reproduced | Yes | Cell 19: the troughs are at 67.5, 50 and 40 deg/s, and all 24 readings are within one step. Under A=6 the 75 ms result depends on breaking the tie at the centre of the run (60 to 75 deg/s); either edge of that run fails. The choice is stated as a deviation but not marked `assumed`. It is reasonable, the run is symmetric about 66.7, and A=2 passes without it. |
| fig1j-excitatory-tau | partially_reproduced | Yes | Cells 23, 24 and 26: under A=6 the center of mass is ordered but PD(500) is 0, 0, 0, and ND equals PD at 153 of 300 points. |
| fig1m-inhibitory-tau | partially_reproduced | Yes | Cells 23 and 24: under A=6 the center of mass is ordered (95.1 > 81.2 > 72.5) but PD(500) is 0, 0, 0. |
| figs1-spatial-and-isolated | partially_reproduced | Yes (I said not_reproduced in round 1) | Cell 33: 4 of 8 orderings hold. The PD(500) failure with the spatial filter is the same A=6 tie that makes fig1j and fig1m partial, so not_reproduced here would be inconsistent with those two. The isolated-point tau_inh failure is real and holds under every reading (cells 23 and 33). |
| figs7-bl-inhibitory-rise | reproduced, `assumed: true` | Yes | Cell 38: under the unit weight the PD peak is at 60, 55, 55 deg/s. The assumption (each passing is a unit impulse in time) is stated, matches the code and is reasonable, and the 1/\|v\| weight reverses the outcome as stated. The effect is one grid step, reading (b) fails, and PD at 20 deg/s falls slightly instead of the legend's "slightly stronger". |
| The 40 blocked claims (data_missing) | blocked | Yes | Cell 12 shows no stimulus, intervals, timestamps or ROIs in any of the 1278 files. Cell 7 shows no behavioural data. |

No other outcome rests on an `assumed: true`.

### 2. Sentences the outputs do not support

- **Cell 30, also in the record's fig1j notes:** "the PD response is 0 … from 250 deg/s for 40 ms and from 200 deg/s for 60 ms". Cell 23 shows `pd_zero` of 57 and 65 out of 100 velocities, and cell 24 says the fastest velocity where all three are above 0 is 175 deg/s. So the zeros start at 220 and 180 deg/s. Those figures were read off cell 26's 50 deg/s grid. The 350 deg/s figure for 20 ms is correct.
- **Cell 31, the record's fig1m notes and the verification response:** "0 for all three (from 250 deg/s for each)". Cell 23 shows `pd_zero` of 51, 57 and 60, and cell 24 gives 200 deg/s as the fastest velocity where all three are above 0. So the zeros start at 250, 220 and 205 deg/s.
- **Cell 10 and finding 6:** "local autocorrelation maxima every 260 frames". Cell 9 lists maxima at 262, 390, 520, 651, 781, 912, 1042, 1175, 1303, 1435 and 1563, which is a spacing of about 130 frames (10 s at 13 Hz). I repeated the 260-frame reading in round 1 problem 10, and that was wrong too. The conclusion is unaffected: there is a maximum near 780 and none at 180.
- **Record fig1d notes and the markdown in cell 18:** the extra zeros are said to lie "above 280 deg/s", but only their count is printed (cell 19). Their location is not shown.
- **Finding 2:** "same … session start time" is not shown, because cell 13 prints the start time of the first file in each pair only. "One file without a session in its name" is not shown either, because no paths are printed. Same subject is shown ("identical centre chunks across different subjects: 0").
- **Record notes for figs4-cac-speeds and finding 5:** "for Tm3 only Tm3_GC6f_CacRNAi_Axons exists". Cell 7 also lists Tm3_ArcLD_CacRNAi, though that is ArcLight and not a GCaMP dendrite label. This is imprecise, not wrong in effect.
- **Cell 0:** "the draft has the same 1278 assets and byte count" is not printed anywhere.

Everything else checks out against the outputs. That covers every other "Result:" sentence (cells 21, 30, 31, 36 and 39), the variant summaries (cells 46 and 49, including the Figure S7K and S7M readings, which match the S7 legend), the Summary in cell 51, the README, and the record's per-claim counts against cell 5.

The record's `verifications` entry gives my round-1 reasons almost word for word, and each is attached to the right claim. Problem 10 is summarised under `reviewed`.

### 3. Round-1 points

**Resolved:**
- Problem 2: the A=2 wording is corrected.
- Problem 3: the code's spatial filter is run as a variant in cell 35 and recorded as finding 13. Finding 13's "four of the five pairs … for one" matches cells 23 and 35.
- Problems 4, 5 and 6: each choice is stated; no change was needed.
- Problem 7: part (2) is ported in cells 47 to 49. The filters match the Methods' synthetic filters.
- Problem 8: cell 45 prints the code's parameters, and they match the gains, thresholds and step in `motion.py`.
- Problem 9: cell 28 reruns with the code's numerics, and no ordering changes.

**Remaining, bearing on a conclusion:**
- Problem 1, A=6 against A=2. It is recorded as a question and as finding 10, and cell 26 shows the PD response at 0 at the fast end under A=6. It still decides whether fig1j, fig1m and figs1 are partial. Settling it needs Figure 1J and Figure S1A-D. I could not render `mmc1.pdf` (no poppler or PDF library is installed), so S1A-D remains unchecked.

**Remaining, not bearing on a conclusion:**
- The new misstatements of where PD reaches 0, and the misread autocorrelation spacing, both listed in section 2.

### 4. Critical findings

**Finding 2, duplicated movies.** Cell 13 shows it: 18 pairs with identical centre and end chunks, all within one subject, 17 with equal file sizes, and 17 under two labels (10 Tm3 sloRNAi with SloRNAi_Axons, 5 CT1_GC6f with Lobula, 1 CacRNAi_Lobula with cacRNAi, and 1 Lobula with cacRNAi), plus 1 pair with the same label. The two unshown details are listed in section 2. `critical` is right, since this is one recording deposited as two and nothing in the files says so. For the 16 pairs labelled by site (axons against dendrites, or medulla against lobula), the double deposit may be intended, but the same-label CT1_GC6f pair would be double-counted within a single group. No `versions` or `fixed_in` is given.

**Finding 3, one movie under two genotypes.** Cell 14 shows it: sub-17211098749219193431, 2021-01-27T11:38:08, labelled both CT1_GC6f_Lobula and CT1_GC6f_cacRNAi, with identical end chunks. `critical` is right: the data are filed under a wrong genotype label, and nothing in the files shows which label is correct. No `versions` or `fixed_in` is given.

No other finding should be rated `critical`. The frame-rate finding (6) is `major` because the 13 Hz imaging rate in the same file exposes the 3 Hz series rate.
