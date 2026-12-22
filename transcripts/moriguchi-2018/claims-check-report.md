**Checker result:** `claims/moriguchi-2018.yaml: 17 claims, 17 quotes, 25 statistical values, 0 problems`. I got this before and after my edits. The paper text is `paper/10.1371-journal.pone.0195309.txt`, not `moriguchi-2018.txt`.

**Changes, by claim**
- **fig12-midfoot-unchanged:** The quote stopped at a dangling "(PP". I extended it to the full parenthesis so it carries the midfoot values the statement gives.
- **muscle-activation-sequence:** The criterion counted the claim reproduced if the sequence held in 90% of trials. That margin was made up; the paper says "In all gait trials". It now requires every trial, gives a partial result when the means match but some trials fail, and reports the fraction of trials that hold.
- **muscle-activation-sequence:** The Methods compute RMS over stance only, so they don't fix how to test "TA active prior to HS". I named it as open with two readings: TA above threshold at HS, or above threshold in the 50 ms before HS.
- **table3-gm-onset-delayed, table3-gm-peak-delayed, table3-gm-unchanged, table3-ta-unchanged:** The paper names no test for each variable. The test fields now say the test is inferred from Table 3 showing mean ± SD (paired t-test) or median (Wilcoxon), instead of reading as if the paper named it.

Everything else matched the paper: the statements, sources, p-values, expected values, and the 10% tolerances with their stated reason. Every main finding has a claim, and none comes from another source.

**Still open** (recorded under `checks`)
- The three Figure 3 claims have no expected values, units or named test, because S1 Table and S2 are not in the text. They are judged only on whether the change goes the paper's way at P < 0.05.
- fig3-rearfoot-contact-decrease rests on one Discussion sentence. The Results don't state its significance, and I couldn't see the asterisks on Figure 3.
- The paper doesn't fix which foot was used, which gait cycles were taken, the Sartor et al. region boundaries, how PP and PTI are defined, or the %IEMG window (O1 to O4 and O7 in the header). The readings the header lists for these stand.

**Ready:** yes. I set `ready: true` in the new `checks` entry. Nothing is committed.
