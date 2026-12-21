One question had been answered, and the reader amended the claim it was about, `fmri-togetherness-main-effects`. I re-ran that claim under the amended criterion and it is now reproduced. It was partially reproduced before. The lock, check and run commands passed with 0 errors; the notebook ran in 95 s. The handover is built in `executed/cross-2024/handover/`. I did not verify my own work, and nothing is committed or pushed.

**The question.** The criterion required the post hoc contrasts to have p < 0.001 under two readings of "post hoc":
- **Reading (a):** each factor averaged over the other.
- **Reading (b):** the Tukey pairwise contrasts of the four cells.

I asked whether only reading (a) should be required.

**The answer.** Yes. The paper's own Supplementary Table 2b prints the Tukey gaze contrasts within each synchrony level at p = 0.0060 and 0.0020, so the text's p < 0.001 can only be reading (a). The criterion now requires reading (a), and reading (b) is reported against Table 2b.

**What changed for `fmri-togetherness-main-effects`:**
- **Outcome:** reproduced, earlier partially reproduced.
- **Main effects:** unchanged. Synchrony is 1.010 (t = 13.36) and gaze is 0.394 (t = 5.21), both within tolerance with p < 0.001. The interaction has p = 0.795.
- **Reading (a), now decisive:** synchrony p = 1.2e-19 and gaze p = 2.4e-06.
- **Reading (b), now only reported:** the gaze pairs have Tukey p = 0.0015 (synchronous) and 0.0048 (asynchronous). Table 2b prints 0.0020 and 0.0060. These two values were what made the claim fail before.
- **New variant:** to compare with Table 2b, I added a refit of the model by REML (the original fit, following the authors' script, is ML). The REML refit gives exactly the table's standard error (0.1097) and t values (3.773 and 3.413), with Tukey p of 0.0021 and 0.0064. So the table's post hoc tests were computed on the REML fit. This is reported only and does not affect the outcome.
- **Notes:** the record's notes for the claim say what the answer changed and the earlier outcome. A new deviation records the REML variant.

**Claims that depend on it:** `fmri-togetherness-covariates` stays partially reproduced and `fmri-variance-explained` stays reproduced. The amendment only changed the post hoc part of this claim's criterion, which neither of them uses.

**Files changed:** the notebook (this claim's header, code cell, conclusion and the summary table), the outcome table in `entries/cross-2024/README.md`, and `attempts/cross-2024-01.yaml`.
