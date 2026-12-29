Round 1 is recorded, and no outcome changed. The verifier agreed with all 27: 23 reproduced and 4 partially reproduced. The entry's checks report 0 errors, the notebook ran clean in 12 s, and its conclusions match the new numbers.

**Changed in the outcomes**
- `epm-latency-total-entries-ns` stays reproduced but is now marked as resting on an assumption (the verifier's main point, B1). In two mice, the percentage of open arm entries implies 7 and 30 total entries, where the table has 16 and 21.

| Totals used for the two mice | ANOVA p |
|---|---|
| As deposited (16 and 21) | 0.064 |
| Both implied (7 and 30) | 0.017, the claim would not be reproduced |
| Only one changed | 0.029 or 0.034 |
| Both mice left out | 0.10 |

- I kept the deposited column because the readme names it as total entries and the files do not show which value is wrong.

**Added**
- **Tests on total entries:** the ANOVA, Levene and Welch tests for each case in the table.
- **Raw rows:** open arm entries, total entries and percentage for all 44 mice.
- **Which column is wrong:** an error in open arm entries alone cannot explain the mismatch, as it would need 6.86 and 8.4 entries. The finding on these two mice now says this.

**Corrected**
- **Choice of Bonferroni pairs (B2, B3):** `fig2-social-interaction` is now stated to depend on this choice. So is the percentage of open arm entries when it is recomputed from the entries.
- **Post-hoc test (B5):** the text now says that Games-Howell would put all three defeated groups below control on both of those measures.
- **Printed F of 5.526 (B4):** exchanged digits are now described as possible, not shown.
- **Small errors (B8 and one of mine):** the count of Table 1 means and the wording on their agreement are fixed. One p value I had rounded to 0.019 is now 0.018.

**Not done**
- **B6 and B7:** no change was needed, as the notebook already covers both.
- **Not in the record:** the pre-conditioning day used, the time in the other compartment, the reason five mice lack place preference values, and how the derived indices were computed.
- **Reader questions:** none added, as the verifier found no misreading in the claims file.
- **Critical finding:** the rating on the duplicated hole-board latencies is unchanged and goes to the verifier in round 2.

`tools/build_site.py` and `tools/site_assets/list.js` were already modified when I started, and I left them alone. Nothing was committed or pushed.
