**Verifier report, round 2: xiao-2024-01 (DANDI:000628 0.240501.1912)**

**1. Outcomes**

The claims file has 29 claims. The attempt record has 29 outcomes: 6 reproduced, 3 partially reproduced, 3 not reproduced, 1 code-db-link (reproduced, so 7 reproduced in all) and 16 blocked. Counted precisely: reproduced 7 (code-db-link, dataset-scale, presentation-design, fig1cde, fig3b, fig3c, fig3e, fig3h, ed2a is 9; see table), so I list them by claim instead of summarising:

| Claim | Record | I agree? |
|---|---|---|
| code-db-link | reproduced | Yes (cell 19) |
| dataset-scale | reproduced | Yes (cell 22) |
| areas-per-monkey | not_reproduced | Yes (cell 25). It is 9/8 against 8/7 under the variant; the main reading cannot be run. |
| presentation-design | reproduced | Yes (cell 28) |
| fig1cde-eye-movements | reproduced | Yes (cell 31), and it holds after dropping off-screen saccades |
| fig1g-fr-follows-presentation | not_reproduced | Yes (cell 34). The criterion asks for every area and has no partial case. |
| fig3b-visually-selective | reproduced | Yes (cells 38–39) |
| fig3c-gaze-specific | reproduced | Yes (cell 42). It now uses 10,000 permutations: 65.7% and 64.6%. |
| fig3e-example-neuron | reproduced | Yes (cell 45), on plain pairs |
| fig3h-gaze-specific-dynamics | reproduced | Yes (cells 48–49) |
| ed2a-within-between | reproduced | Yes (cell 52) |
| ed2bc-zeroth-vs-nonzeroth | partially_reproduced | Yes (cell 55). The same-image r is 0.276 against 0.35 ± 0.035. |
| fig4a-spatial-precision | partially_reproduced | Yes (cell 58) |
| fig4c-no-integration | not_reproduced | Yes (cells 61–62). Reading (b) fails in every area, and reading (a) fails in V2 even in the last window (same-image 0.016 < distant 0.041). |
| 7 face-neuron claims, fig5ab, fig5c, fig5hi | blocked (other: time) | Yes. The data allow them, and the record says so. |
| fig6b, fig6d, fig6f, fig7d, ed9b | blocked (not_runnable) | Yes |

**Assumptions:** No outcome is marked `assumed: true`. Three outcomes do rest on interpretive choices, and each is stated as a deviation and is reasonable:
- the 19 sessions matched by time order;
- the reading of the 50% rule (h2/h1 outside 0.5 to 1.5);
- nonzeroth fixations as every fixation with index ≠ 0.

The one an outcome hinges on is the claims file's fig4c reading. It is discussed under 3.

**Claims-file reading to report (not correct):** For fig4c, the claims file reads the paper's "drop throughout a presentation" as the change from the first bin to the last. The first bin is centred at image onset (−100 to +100 ms), which comes before the response. Measured that way, a rise is close to guaranteed, so the reading cannot test the drop the paper reports (Results, line 83). The same reading makes reading (a) at "every bin from 0" include bins before the response. This does not decide the outcome here.

**2. Sentences the outputs do not support**

- **Record, fig4c notes:** "17,951 selective units (Methods' unit rule) with valid values in every window from 0 to 1.45 s". In cell 61, 17,951 is every selective unit in the 418 sessions, before the validity filter. The units judged add up to 12,519 (35 + 61 + 681 + 13 + 6,552 + 5,177). Cell 63's "17,951 selective units enter" is loose in the same way.
- **Summary (cell 64) table:** "in V1 no rise and no return to baseline". The record's "in V1 neither the rise nor the return holds" overstates in the same way. In cell 34 the V1 mean does rise (0.793 to 0.811); what fails is that the rise is not significant (paired CI −0.045 to 0.076). "No significant rise" is what the output supports.
- **Summary (cell 64):** "The counts of sessions, monkeys, hours, units and fixations match the paper." No cell compares unit counts with the paper. The 66,745 units after the code's U (cell 19) and 63,734 after the Methods' U (cell 38) are close to the paper's 66,260 but not equal to it. The README's list of checks has the same problem.
- **README:** "It takes about 35 minutes". Cell 65 prints 41.7 min, and the pass alone took 39.8 min (cell 7).
- **README:** "most have few return pairs". This holds only narrowly. Six of the 11 sessions have at most 37 pairs; the other five have 639 to 20,697, including Re200908 with 20,697 pairs over 142 min (cell 12).

Everything else is supported by the outputs:
- all other "**Result:**" cells: 20, 23, 26, 29, 32, 36, 40, 43, 46, 50, 53, 56, 59 and 63;
- the rest of the Summary, the README table and the record's notes. I checked each number against cells 10–62.

**My round-1 reasons in the record:** They are stated faithfully and in my terms, and the problem numbers and requests match my report. One omission: my Problem 6 (presentation positions carry no unit) appears in no reason. It is handled as finding 4 and in cell 10.

**3. Round-1 points**

Resolved:
- **Problem 1:** fig3c now uses 10,000 permutations. The r > 0 test keeps 1,000, but the largest P the selection rejects is 0.012, well above the 0.001 floor (cell 38).
- **Problem 2:** the code's reading of ed2bc is cited, and pair counts, minimum-count variants and the first-nonzeroth-only variant are all shown. No reading puts both r values within tolerance (cell 55).
- **Problem 4:** the code's reading of T is run for fig3h and ed2a.
- **Problem 5:** starting_time is 0 in all 679 sessions, and fig3b without the 11 unestablished sessions gives 41.6%.
- **Problem 6:** positions range from −11 to 11 dva, and a median 92.8% of fixations land inside the image.
- **Problem 7:** the 50-dva and 30-dva exclusions stay within tolerance.
- **Problem 8:** the 50% rule is now stated.
- **Problem 9:** per-monkey values, the paired CI, the offset-to-onset intervals and exclude_rare in the plot are all added.
- **Problem 10:** lags and regions are the same within each day, so a wrong order would change only the latencies of those 19 sessions.
- **Problem 11:** no change needed.

All items in my section C are now printed.

Not resolved, but no effect on a conclusion: latency reading (a) is not run (Problem 3), and the fixation-dot period in fig1g's pre-onset window cannot be located in the files.

Remaining points that bear on a conclusion:
- **fig4c:** The windows that fail reading (a) are not printed. AIT fails only 1 of 30 windows, and its first window has same-image −0.001 against distant −0.000, which is noise before the response. So AIT's failure of (a) most likely comes from the onset-centred bin (see 1). The outcome still stands, because V2 fails at late windows and (b) fails everywhere. The record should say which windows fail.
- **Clock checks:** Re200908, a large session (142 min, 20,697 current-return pairs), fails both the image-onset and the fixation-onset checks, and it was not investigated. Its exclusion was tested only for fig3b. fig1g, fig3h, fig4a and fig4c still include it. Its effect is probably small, but a clock problem in a session this size is the kind of thing a data finding would need to rule out.
- **ed2bc:** The r values depend heavily on the minimum number of zeroth pairs (0.29 to 0.68). The unit set behind the paper's r is unknown, so "partially reproduced" is fair but fragile in both directions.

**4. Critical findings**

No finding in the attempt record is rated `critical`.

For completeness:
- Finding 1 (major) is shown in cell 14, and major fits it: every per-area analysis is blocked without the code's tables.
- Finding 2 (minor) is shown in cell 16. The tables do not reveal a swap, but cell 19 shows only the latencies of the 19 sessions could be affected, so minor fits.
- Finding 3 (minor) is shown in cell 17: 877 saccades over 100 dva, up to 15,497, and in Pa210217 x reaches 12,093 dva. The values are evidently not gaze positions, so minor fits.
- Finding 4 (minor) points to `finding-no-regions` (cell 14). That cell shows the missing unit and the empty template; the position ranges and the 92.8% are in cell 10. Minor fits.
- Finding 5 (code_mismatch) has no severity and no cell, which is appropriate for a paper/code discrepancy.
- Finding 6 (minor) is shown in cell 15 (rate 0.001; 107 years if read as Hz), and cell 10 shows the same in all 679 sessions. The value is evidently wrong and easy to work around, so minor fits.

None of the findings gives `versions` or `fixed_in`.
