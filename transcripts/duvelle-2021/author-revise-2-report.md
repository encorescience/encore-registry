No outcome changed. All 35 still stand as round 2 verified them (30 reproduced, 3 partially reproduced, 2 not reproduced), and nothing is under `proposed`. I re-ran the entry with `python tools/entry.py all entries/duvelle-2021`: the checks pass and the notebook runs in 464 s. Nothing is committed.

**What changed in reply to the report**

- **fig1de, the ANOVA coding (point a).** The verifier was right. The helper `fourroom.anovan_rm` computed type III sums of squares without the sum-to-zero contrasts the paper's MATLAB code uses, and it now uses them.
  - On the claim's variable, the locked-side push rate, the F values are now 0.26, 29.6 and 3.11, against the paper's 7.9, 32.5 and 7.5. The C1 post hoc stays at p = 0.44, so the claim is still not reproduced.
  - On the closed minus open difference, the same test gives 7.94, 32.53 and 7.54, which are exactly Table 1's values. So the paper most likely tested the difference. I updated the existing reader question in `questions/duvelle-2021.yaml` and left the claim unchanged.
- **fig3dh, dummy doors (point c).** I read the paper's code for this figure. Its box and door centres are the same points as the notebook's. Its dummy doors sit 9 cm outside the wall midpoints the notebook had assumed.
  - The main test now uses the code's positions with the claim's 25 cm radius. No area has more fields than expected (every corrected p ≥ 0.050).
  - Two variants also find no over-represented area: the old wall-midpoint positions, and the code's own procedure. That procedure uses a 20 cm radius where the paper's Methods say 25 cm, and its chi-square values do not match the paper's.
  - The paper's N of 951 and 560 turns out to be a leftover variable in the code: the number of fields in the last session (O3), which the data give exactly.
  - Since the outcome no longer rests on an assumption, I removed `assumed`. The outcome itself is unchanged. I rewrote finding 8 as a mismatch between the paper and its code, covering the radius and the N.
- **fig2n (point b).** I added a finding at the end of the list. The Methods say sequences with "more than 10" place cells, but give 9 One-Way sequences, which only "at least 10" produces. The code uses at least 10, and counts a cell as remapped at or below the shuffle's 95th percentile where the Methods say "lower than". The notebook now prints those lines of the code.
- **Points the verifier could not check.** The notebook now prints the cited lines of the paper's code. For Figure 1D, the code reads one post hoc p from row 10 of the pairwise comparisons, which compares two different sessions; the bell panels use row 18, the correct pair. For Figure 4D, it prints the line showing the code uses session O1.
- **Wrong sentences, now corrected:**
  - fig1m: five of the six conditions hold, not seven of eight.
  - The summary and README now list the Table 1 rows that actually reproduce: D, E, F, G and J; row I only under the code's Closed-Door-only design; D versus E only on the difference.
  - On O1, Figure 4D gives a median of 0.101 but still differs from the 2-field shuffle (p = 0.0075), so O1 would not meet the claim either.
  - The "about 1.75 times" ratio for waveform height is replaced with the actual heights.
- **Finding 2 (waveform height).** No finding is rated critical. I accepted the verifier's view and lowered this one from major to minor: Table S2 is descriptive, and the outputs do not show that the data themselves are wrong.
- **Record.** Round 2 is recorded under `verifications` for all 35 claims, with the verifier's agreement, outcome, reasons and my responses, plus its view of finding 2. The README and the runtime in `entry.yaml` (now 8 minutes) are updated.

**Not done**

- fig2n stays marked seed sensitive. Under the four extra seeds it gives 10 connectivity cells, outside the claim's 13 ± 1.3. The analysis itself needed no change.
- Unchanged, as the verifier noted they don't affect any conclusion:
  - the weak test in figs4mn;
  - the authors' derived columns, which are used as deposited and not recomputed;
  - the field-tracking column in figs5, which is not checked against the paper's clustering method.
