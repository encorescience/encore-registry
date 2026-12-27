**Verification report, round 2: Tang et al. 2025 (doi:10.1177/0271678x251353141) on DANDI:001537 0.260921.1805**

The claims file lists 27 claims, and the attempt record gives 27 outcomes: 18 reproduced, 1 partially reproduced, 3 not reproduced, 5 blocked. These match my round-1 counts.

### 1. Outcomes and assumptions

I agree with all 27 outcomes.

The only outcome with `assumed: true` is **figs1-one-hour-shifts-to-slow**. The assumption is stated in the deviations and in cell 39, and it is now reasonable:
- The tie is broken with the Results' own boundary ("tau slow (>20 minutes)").
- Cell 38 shows the outcome does not depend on the tie. With tau fast held at or below 20 min, the fit gives a slow share of 0.973 and tau slow of 412 min. With tau fast fixed anywhere from 0.1 to 200 min, the share is 0.973 to 1.000 and tau slow is 410 to 417 min. Every one of these meets both conditions (above 0.91, and above 60 min).

Outcomes that changed or that rest on a new reading:
- **figs3-duration-not-related-to-rate**, now not reproduced, matches my round-1 outcome. The earlier assumption that adopted reading (b) is withdrawn. The record's `agrees: false` on this claim must refer to the round-1 outcome, since the two outcomes now agree. That should be clear to a reader of the record.
- **fig4-most-stalls-short** (now reproduced) and **fig7e-stroke-short-stalls-fraction** pass under reading (ii), which leaves out each capillary's first stall. The claims file added this reading after the attempt's counts were known; the fig4 criterion says "as the attempt reports".
  - The reading is grounded in the paper. The Figure 4(a) legend gives n = 662 and 809 stalls (paper text, line 81). Leaving out first stalls gives exactly 982 − 320 and 1056 − 247 (cell 54). Figure7.m also leaves out first stalls.
  - The claims file's `checks` block records only the 2026-12-09 check, so this amendment is not logged there.
  - I do not count it as a misreading of the paper.

### 2. Sentences the printed numbers do not support

All "Result:" cells match their outputs except these:
- **Cell 73, and the tables4 notes:** "No other start point found a lower weighted error, so the difference is not a local minimum of this fit" and "this is the fit's minimum, not a local one". Cell 72 shows only that four other starts reach the same error (for example 0.0571 at day 2). That supports "the same minimum from five starts", not a proven global minimum. The day-2 fit is also degenerate: its second component has A = 0 and tau = 0.012.
- **Record, figs1 `response`:** "every fit that separates the components gives a share above 0.91". The cell 38 grid has tau fast 400 min with a share of 0.680. Both components there are above 20 min, so it does not affect the outcome, and the outcome notes say this correctly. Only the response sentence overstates.
- **README:** "the analysis, about four minutes". Cell 90 prints a runtime of 2.5 min.
- **README table:** "Stroke short-stall fraction ... Reproduced (without each capillary's first stall)" leaves out that only the paired test passes. The notebook Summary (cell 91) says "reading ii, paired t-test".
- **Record fig2ab deviation and cell 6:** "at most 0.10 percentage points". Cell 5 prints 0.105.
- **Record fig7d notes:** "one mouse (Mouse008) holds 362 of the 918 stalls". Cell 78 prints 362 as the first per-mouse count, but no cell prints the order of `MICE`, so the mouse name cannot be checked from the outputs.

Everything else checks out, including:
- the Summary table;
- the README's other rows and its list of findings;
- the record's notes, for example the clock check (cells 17 and 19), the 811 entries that differ (cell 7), the figs3 permutation ranges (cell 51), the fig5a readings (cell 60), the hAll counts (cell 63), and the log-rank p values (cell 69).

The statement in cell 52 that high-rate capillaries do not have shorter stalls holds for the readings that find a difference: rho is positive, and U is above the null mean in (a) and (c).

**My round-1 reasons in the record.** They are faithful to my report and in my own words. Problems 1 to 10 and the items of section C are each attached to the right claim. Two small points:
- The figs1 reason leaves out my note that the default-start fit stands because the other starts reach a higher error (229.8 against 224.9).
- The fig3b reason carries my bin-edge point from section C, which I had raised mainly for fig7bc. Attaching it to fig3b is acceptable.

### 3. Round-1 points

Resolved:
- **Problem 1 (figs1):** the constrained fit and the grid now show the outcome does not depend on the tie.
- **Problem 2 (figs3):** the outcome follows the criterion. A tie-corrected test, a first-stall test and a permutation test were added, and the question of which readings count was sent to a reader.
- **Problem 3 (tables4):** cell 72 prints Figure7.m's axis, `t = (0:nframes-1) * 7.5 / 60`. The alternative axis gives 1 of 5 within tolerance.
- **Problem 4 (fig5a):** cell 60 now checks the consecutive values per reading.
- **Problem 5 (`T_DOWN`):** cell 32 adds an offset variant; the curve moves by at most 0.114 points.
- **Problems 6, 8 and 10:** each is now stated in the notes.
- **Problem 7 (fig6c):** cell 63 locates the difference in hAll. The cause is still unknown, and it does not affect the outcome.
- **Problem 9 (fig3a):** sent to a reader.
- **Section C:**
  - The bin-edge question is settled: cell 48 emulates MATLAB's hist, and all 567 healthy rates lie on an edge.
  - The repository's files, fields and READMEs are printed (cell 90). None of them gives a capillary position.

Still open and bearing on a conclusion:
- **figs3:** the outcome depends on the claims file. Its criterion gives no verdict when readings disagree, and readings (a) and (d) are confounded by averaging. The permutation test removes the difference in (a) (p 0.26 and 0.71). Reading (c) stays significant (p 0.012 to 0.020 for OCT, 0.0005 for Bessel-2PM). A reader's answer could change the outcome.
- **fig7e:** passes in 1 of 4 combinations of reading and test, with no correction for multiple comparisons. Fragile.
- **fig4-most-stalls-short and fig7e:** both depend on reading (ii), which was added after the counts were known (see section 1).
- **fig7bc:** day 2 under reading (b) has paired p = 0.049, at the threshold.

### 4. Critical findings

No finding in the attempt record is rated `critical`. The ratings that are given are right:
- **Finding 1, no stall annotations (major), cell 10:** shown.
- **Finding 2, no capillary identity (major), cell 60:** shown.
- **Finding 3, ages (minor), cell 11:** shown.
- **Finding 4, time axis stored last (minor), cell 12:** shown.
- **Finding 5, no spatial scale (minor), cell 13, with cell 3 for the module names:** shown.

Findings 6 to 10 concern the paper and its code, and carry no severity.

Nothing in the outputs suggests data filed under the wrong subject or session: the link check passes 12 of 12 (cell 16). One point on finding 3: subject 002's sessions are ten months apart (cell 11), so the Methods' 12 to 16 weeks cannot hold for that mouse at both. The repository also names that session Mouse002_3, so it is most likely an age or Methods error, not a mislabelled subject. Minor is right, but the authors could be asked.
