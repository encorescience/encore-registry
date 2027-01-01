Round 1 is answered, and **no outcome changed**. The verifier agreed with all 33: 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked. The final version of the entry passes its check (0 errors) and ran cleanly in 96 s. The round is recorded under `verifications`, claim by claim. Nothing is committed.

**Corrected**
- **Drug order (problem 1):** the notebook, README, record and finding 1 now quote the dataset README's sentence that supports `participants.tsv`. They say the true direction of the drug effect is unresolved. Table 1's "higher under cabergoline" is now described as built into the choice of order.
- **Unanswered trials (problem 2):** the text now says four claims would be reproduced with the task code's score: `fig3a-ospan-kdelta-placebo`, `fig2b-group-tests-not-significant`, `fig4-partial-correlations` and `fig3c-ospan-kdeltadd`.
- **FA-in probes (problem 3):** that the paper used the probes away from distractors is now called inferred, not shown. The summary says the paper's reading about encoding distractor locations is not supported on the probes it describes.
- **Smaller points (problems 4, 6 and 7):**
  - The rule that reading (a) decides when readings differ is stated as an assumption.
  - The FA-in results give 22 people, where the paper has 20.
  - The Figure 2A result says the printed p > .319 does not hold for the six tests.

**Added output**
- **Drug-order files:** the raw `DRUG SESSION` column has no legend, and its number is the placebo session of `Placebo_Sessions.mat` for all 27 people. `Quex_DRUG.mat`, `DR_Genes.mat`, `CC_Quex.mat` and `Blinks.xlsx` hold no drug code. People's own guesses of having had the drug don't settle the order (p = .136).
- **Per-person values:** K by cell, the unanswered trials, and a raw excerpt around missing triggers.
- **New result:** with the task code's score, the paper's two non-significant results (Figure 3A and the high-span test) both become significant if sub-009 is left out (p = .013 and .008). That person left 19 trials unanswered under placebo. My own Figure 3A result also depends on one person: without sub-016, p = .110.

**Not done**
- **Sub-008's open error (problem 5):** no new analysis, since both placements were already run and no outcome depends on it.
- **Question for a reader (problem 8):** none added, because the verifier found no misreading of the paper. Its notes on the claims file are in the record.
- **True drug order:** only the paper's authors can settle it, and the record asks them.
