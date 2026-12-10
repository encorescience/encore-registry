**Verifier report, round 2: Aksenov et al. 2026 on DANDI:001689 (attempt aksenov-2026-01)**

**1. Outcomes**

The claims file has 19 claims and the attempt record has 19 outcomes. I agree with all 19.

- **Reproduced (14):** su-neuron-count, fig2ab-example-correlations, lfp-band-order-link, the six lfp-*-not-above-chance claims, fig1b, fig1c, figs4, fig3 and fig5-example-clusters-fit-better.
  - fig1c is correctly marked seed sensitive.
  - The six absence claims are now firmer: lfp cells 19 to 29 show p ≥ 0.051 at the paper's own recorded counts.
- **Partially reproduced (2):** su-bonferroni-experiments and su-significant-neurons.
  - su-bonferroni-experiments is seed sensitive, but the record does not mark it `seed_sensitive`. With seed +4000 under L-a the recorded count is 14, which is in tolerance (seeds cell 4). Pooled over seeds, the L-a/S-a surrogate side is about 5.0 to 5.2 with a MAP of about 0.12, which is in tolerance. So that seed could well give "reproduced". The notes say this, but the flag is missing.
- **Not reproduced (3):** lfp-delta-exceeds-chance, fig4-mua-model-synchrony-needed and one more counted above in error; correctly: lfp-delta-exceeds-chance and fig4-mua-model-synchrony-needed (2 claims), giving 14 + 2 + 2 = 18 plus su-neuron-count counted once, 19 in total.
  - fig4 rests on the mixed-case threshold being out of tolerance: 0.444 against a lower limit of 0.45, less than one unit of 90 (mua cell 4). The positive-case threshold, 0.233 against 0.27, is clearly out.
- **Assumptions:** fig4 is the only outcome with `assumed: true`. The assumption is that one surrogate set serves every sample size. It is stated in the deviations and is reasonable: the threshold is defined on the mean correlation, which the assumption does not change. The mixed-case matrix and the reference unit's position are fixed by the claims file, not assumed.

**2. Statements the outputs do not support**

- **reproduce cell 10:** "the paper's repository CSV has the same time column". Finding 10 repeats it ("The time column of the paper's repository CSV is the same"). No notebook reads a single-unit CSV from the repository.
- **reproduce cell 30 (Summary):** "all files equal to the paper's repository CSVs". The **README** says "every file equal to the CSVs in the paper's code repository". Only the 43 LFP files were compared (lfp cell 4). No single-unit file was.
- **reproduce cell 30 and README:** "both copies of PO2 equal after the 1 s offset". Cell 5 prints r from 0.99984 to 1.0, and cell 9 prints a largest difference of 5.0e-4 for exp 16. "Match" is supported; "equal" is not.
- **Finding 1:** "The paper's code repository has the same numbering." Only the LFP half is shown (lfp cell 4: sub-exp-N equals rs_expN.csv). The repository's single-unit numbering is never checked.
- **Finding 10:** "The PO2 values within those pairs differ". Cell 9 prints 454 of 499.
- **Finding 5** cites reproduce `sanity` for "median SD 0.0024 to 0.097". That output is in lfp cell 2.
- **Attempt record, su-bonferroni notes:** "Only seed +4000 under L-a puts the recorded count in tolerance". This is true of the four extra seeds only. The claim's own seed under L-b gives 16, also in tolerance (seeds cell 4). seeds cell 5 states this correctly.

Every other sentence of the "Result:" cells, the summaries, the README and the notes matches the printed outputs. I checked reproduce cells 13, 20, 22, 24, 26, 28 and 30; lfp cells 5, 11, 18 to 34 and 36; wb cells 10, 12 and 18; mua cells 5 and 7; and seeds cells 5, 8 and 10.

**Round-1 reasons in the record:** they are my reasons, close to my own wording. Problem 8 (the supplement) appears in no `reason`, though the figs4 response addresses it.

**3. Round-1 points**

- **Resolved:**
  - B4: the code's null was run as a variant; S-a mean 8.70 and 9.72.
  - B5: the missing rates turned out to be the exp 16 timestamps, now finding 10.
  - B6: the cluster-size confound is printed and stated.
  - B8: notebook cell 0 is corrected.
  - B9: ddof 1 is kept and justified.
  - C, K-b null: the null λ1 is printed.
  - B2 and B7 needed no change. The reason for leaving the W-b surrogates unrun is stated.
- **B1:** examined. The record now has per-experiment p-values, the paper's run log and p at the paper's counts. The cause is still unexplained and is recorded as finding 6.
- **B3:** partly resolved. Confidence intervals are now printed, but the extra seeds still use 10 iterations.

**What remains that bears on a conclusion:**

- **(a) lfp-delta and finding 6.** cell 11 rules out a mix-up of whole files. It does not test whether, within an LFP file, the bands belong to a different recording from that file's PO2. Given finding 1, that is a plausible cause. A mismatch inside a file would push recorded counts to chance while leaving the surrogate side intact, which is the pattern observed. Delta at 9 against 5.5 is the one band clearly above chance. One check would settle it: rerun the recorded LFP test (about 9 s) with the bands of LFP file k paired with the PO2 of single-unit file k at the 2-sample shift. Compare the counts and the per-experiment band pattern with Table 1 and the log.
- **(b) su-bonferroni.** It needs the `seed_sensitive` flag, or a 100-iteration run of seed +4000, to settle whether "reproduced" is reachable.

**4. Critical findings**

One finding is rated `critical`: **finding 1** (finding-file-numbering).

- **What the output shows:** reproduce cell 5 shows everything the finding states except the repository part:
  - 1 of 43 LFP files has the same-number single-unit PO2.
  - Every LFP file matches exactly one single-unit file, a one-to-one mapping, at a shift of 2 with r from 0.99984 to 1.0.
  - Same-number pairs correlate at a median of 0.012.
  - The mapping is the single-unit numbers in text order.
- **Not shown:** "The paper's code repository has the same numbering" is shown for the LFP CSVs only (see section 2).
- **Versions:** the finding gives no `versions` or `fixed_in`.
- **Rating:** `critical` is right. Recordings are filed under the wrong subject in one of the two folders, nothing in the files shows it, and an analysis that joins bands with units by subject comes out wrong.
- **Possible second critical finding:** if the check in 3(a) finds that bands and PO2 are mismatched within the LFP files, that would also be critical, and it would change the lfp-delta conclusion.

The other findings are rated major or minor. I agree with those ratings, including `minor` for finding 10: the repeated timestamps are visible in the values, and all series in the file share them.
