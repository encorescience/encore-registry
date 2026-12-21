**Verifier report, round 2: Gado & Gamer (2025), OSF:mc85y**

I count 36 claims in the claims file and 36 outcomes in the attempt record: 34 reproduced and 2 partially reproduced (physio-data-quality and dist-exp2-condition). None is blocked. No outcome is marked `assumed: true`; the only assumed outcome from round 1, dist-exp2-condition, now has the assumption removed.

### 1. Outcomes

I agree with 35 of the 36 outcomes. The notebook's printed values support each of them. Cell indices have changed since round 1: the conclusions are now in cells 16–127.

The one I disagree with is **acq-hr-exp1**. I would rate it partially reproduced; the record says reproduced, with `seed_sensitive: true`.
- **The criterion's own rule.** The claims file says a cluster is significant "when its length exceeds the 95th percentile" of the null. The notebook instead decides on `p_cluster < .05` (`sig_clusters`, cell 41). That p is computed with `percentileofscore`, which counts ties at half weight (the midpoint).
- **Under the claim's seed, the cluster passes.** The early cluster is 11 samples long and the critical length is 10.0, so it is significant (cell 43).
- **Every more precise estimate puts the critical length at 11.0.** This holds for the pooled 5,000-permutation null and for all five 10,000-permutation runs (cell 44), and for the acq-physio-no-spai reruns (cell 56). An 11-sample cluster does not exceed 11, so under the criterion's rule it is significant in none of those runs.
- **The pooled p only falls below .05 with ties at half weight.** Over 50,000 permutations, P(longest ≥ 11) is .055 and P(> 11) is .042. The ".049 as the code computes it" depends on the midpoint convention. The notebook does not show that the paper's code uses that convention.
- **Conclusion.** With a stable estimate, the rule the claims file states gives one significant cluster, so partially reproduced. The record's reasoning (take the claim's seed with 1,000 permutations) is stated openly. But it rests on one draw that lands on the critical length, not on a stable property of the data.

### 2. Sentences the outputs do not support

- **Cell 51 (acq-pupil):** "The legend's N of 48 is not met in the data: 47 and 48 participants have pupil traces". Cell 10 prints 48 and 48 participants in `pupil_interaction.csv`, which equals the legend's N. Cell 13, the record's acq-pupil notes and the Summary all say the legend's N is met. 47 is the number with a friendly or unfriendly trace.
- **Cell 45 (acq-hr-exp1):** "under other draws the early cluster is not significant". With `p_cluster` as the measure, it is significant under seed +3000 (cell 43) and in 4 of the 5 runs with 10,000 permutations (cell 44). "Under some other draws" would be accurate.
- **Cell 30:** "For previous behavior the participant variance is estimated at zero". Cell 29 prints `False` for Experiment 1 and `True` only for Experiment 2. The record's wording, "at or near zero", is correct.
- **Cell 54:** the Experiment 2 skin conductance cluster is "at 3.6 to 4.7 s … p = .10 with the LMM". The LMM cluster is at 3.7 to 4.6 s (cell 53).
- **Cell 13 and finding 3:** the gaze windows are "shorter than the phase durations". For the test phase the ratio runs from 0.85 to 1.04 (cell 12), so some windows are longer. It is true on average.
- **Statements with no printed output behind them.** These appear in the physio-data-quality notes, finding 1 and cell 0:
  - "the paper's code printed 88.23% (SD 3.09) … (physio.ipynb output)";
  - "Earlier versions of pupil.csv have no Proportion column";
  - "the API listing … gave the same versions and hashes".

  No notebook cell prints any of these.
- **Cell 101 and the record's notes:** "13,930 samples where both agents are flagged as visible at once". The 13,930 includes 6 samples with the neutral agent (cell 100); 13,924 samples have exactly the friendly and unfriendly agents.
- **Summary, README and finding 2:** "both interactions for only 17 and 18 participants". Cell 10 supports this for the file as deposited. The judged test runs on 17 and 16 (cell 41), after the code's check drops 2 more interactions. The record's acq-scr-none notes give 17 and 16 correctly; the Summary should say which count it means.

Everything else checks against the outputs: the other "**Result:**" cells, the Summary table, the README table (whose rows add up to 36 claims) and the record's remaining notes.

The record states my round-1 reasons in my own words, almost verbatim, with problems 1–5 and 7 attached to their claims and problems 6 and 8 in `reviewed`. The cell numbers in those reasons refer to the round-1 notebook.

**A point in the claims file, reported and not corrected.** The acq-scr-none criterion says the code's skin conductance response check "gives the Figure 3 legend's N of 37 and 41". Cell 10 shows the legend's N is the number of participants in `eda_interaction.csv` after the exclusion. The check itself drops 0 and 2 interactions (cell 41).

### 3. Round-1 points

**Resolved:**
- **2, dist-exp2-condition:** now partially reproduced. The missing rule for combining the readings is asked of a reader, and the question for the authors remains as finding 5.
- **3, pupil usable data:** other phase selections give 96.05 to 96.72% (cell 9), and the 50 Hz samples are not in the dataset.
- **4, skin conductance N:** explained in cell 10 and finding 2.
- **5, ECG absences:** cell 11 lists the participants; no file gives a reason.
- **6, code location:** cell 0 now agrees with the claims file.
- **7, Experiment 1 pupil N:** cell 10 names participant 22. Cell 51's conclusion now misstates the legend's N (section 2).
- **8, scores_summary rows:** no change needed.
- **Gaze definitions** (from "could not check"): shown in cell 12.

**Remaining, bearing on a conclusion:**
- **acq-hr-exp1:** the 10,000-permutation runs settle the early cluster's p only under the midpoint tie rule. Under the criterion's "exceeds the 95th percentile" rule they show it is not significant (section 1). I keep partially reproduced.
- **Cell 51:** its statement about the legend's N should be corrected.

### 4. Critical findings

No finding in the attempt record is rated `critical`. Findings 1 and 3 are minor and finding 2 is major; findings 4 and 5 have no severity. Finding 2 is not critical: the selection can be seen by comparing `eda.csv` with `eda_interaction.csv`, which is how the notebook found it (cell 10).
