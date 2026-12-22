**Verifier report, round 2: obando-2025-01**

**1. Outcomes**

The claims file has 31 claims, and the attempt record has 31 outcomes: 28 reproduced, 2 partially_reproduced, 1 blocked. I agree with 30 of them. I re-checked each against its printed cell; the numbers match.

- **sample-exclusions (cell 24):** agree. Counting "completed" the way the paper's code does is a third reading, beyond the claims file's (a) and (b), and the record states it as a deviation.
- **figs6 (cells 72–73):** agree with partially_reproduced. The record marks this outcome `assumed: true`, and it is the only one that is. The assumption is stated: "lies within 0.05" is read as the whole interval inside 0.45–0.55. That is the literal and reasonable reading. Both readings are shown, and the bootstrap only moves the 5% condition.
- **figs2 (cells 20, 76):** agree with blocked (data_missing). The criterion needs the n = 594 pilot and its confidence judgments, and pilot8 has neither (0 of 157200 trials carry a confidence probe; there is no 10% condition).
- **figs21 (cells 91–92): I still disagree.**
  - The criterion says "Reproduced when all three hold" and, unlike most other criteria, defines no partial outcome. Condition 3 (the order of conditions at the start of Block 2) fails: model 5 < 15 < 10, data 5 < 10 < 15.
  - The record's "two of three conditions hold" needs reading (ii) of "near 0.5" for condition 1. Under reading (i), the one this same attempt adopts as its assumption for figs6, the data are near 0.5 in only 19 of 24 bins over all 195 participants (the criterion's main set) and 20 of 24 over the 159.
  - So under the attempt's own reading only condition 2 (decision times falling) holds. The outcome uses reading (ii) yet is not marked `assumed`.
  - I would record not_reproduced. If partially_reproduced is kept, it should carry `assumed: true` and say which reading it uses.
- **Claims-file issue (report only):** cell 92 shows the paper's own Fig. S21 code gives exactly the same model values (0.868, 0.975, 0.932 s; difference from the port 0). The authors called this "qualitatively matched", so the criterion's third condition (same order at the start of Block 2) probably reads the paper more strictly than the paper means it.
- **Assumptions behind the other outcomes:** these are the claims file's own standard choices (89% HDI overlap, the 50 ms bound for "near 0") or details settled by the paper's code, each cited as a deviation. None needs `assumed`.

**2. Sentences the printed numbers do not support**

- **Cell 29:** "Over the 159 included, every value is also within tolerance." Cell 27 prints a mean of 46.5 trials (response < 500 ms) and 44.9 (the code's bounds) for the 159. The tolerance is 40 ± 4, so both are outside it. The record's notes only list the values, so they are fine.
- **Cell 25:** "(17 and 0, or 0 and 0, excluded on signal detection trials)". In each pair the second number is the test-trial exclusion count (cell 24), not a signal detection one. This is a wording slip.
- **README:** "about twelve minutes". Cell 95 prints "run time: 6.0 min".
- **Attempt record, figs21 notes:** "Two of the three conditions hold." See section 1: this holds only under reading (ii), which the record notes but does not flag as an assumption.

Everything else checks out against the outputs: all other "**Result:**" sentences, the Summary (cell 94), the README and the attempt record's notes and findings. That includes the medians in cells 40 and 55, which are printed in cell 65.

The record states my round-1 reasons faithfully, in paraphrase, for all 31 claims. The figs21 entry correctly records that I disagreed.

**3. My round-1 points**

Resolved:
- **B1 (figs2):** pilot8's survey answers, its 5%/15% bins and the worker-id overlap (none shared) are now printed (cell 76).
- **B2 (figs6):** the reading is chosen and flagged as assumed, a bootstrap over participants is added, and the question is put to a reader.
- **B4 (DDM fits):** every fit's specification is now printed (cell 10).
- **B5 (trial 200 coded as 0):** the effect is quantified with a least-squares proxy (cell 18).
- **B7 (pseudo-replication in Tables S3–S5):** clustered standard errors and a one-row-per-participant regression are added (cell 69).
- **B9 (posterior medians, pooled fit):** medians are shown, and the pooled fit is explained as a different model.
- **B10 (signal detection "stable"; RTs over the limit):** stability is now examined and the over-limit RTs broken down (cell 28).
- **B11 (model port):** the port is checked against the paper's own functions (cell 12, difference 0), and the error-rate clamp was corrected.
- **All "could not check" items:**
  - the model port, the fits' specification and figs2 are covered by the points above;
  - figs21: the paper's own model output is now run (cell 92);
  - the raw files: all 197 are compared with the combined CSV, with no participant differing (cell 5).

B6 and B8 needed no change.

Remaining points that bear on a conclusion:
- **B3 (figs21):** the outcome, and the inconsistency in which reading of "near 0.5" it uses (section 1).
- **Cell 29:** the false sentence about the 159 (section 2). It does not change the figs3 outcome.

**4. Critical findings**

No finding in the attempt record's `findings` is rated `critical`. The four rated findings are pilot-not-deposited (major) and three minor ones: signal detection RTs over the limit, trial 200 coded as 0, and worker ids in the public files. The other six have no severity because they are about the paper.

None of these would qualify as critical. The trial-200 coding is the closest, but the paper's own `linear_regressions.ipynb` notes the bug, and cell 18 shows it moves the slopes very little (correlation between the two codings 0.998 and 0.986). Minor is the right rating.
