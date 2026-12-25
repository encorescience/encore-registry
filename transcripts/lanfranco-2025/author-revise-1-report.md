I've revised the attempt for every point in the round-1 report. No outcome changed, because the verifier agreed with all 35 (21 tested, 14 blocked). The entry re-ran cleanly with `python tools/entry.py all entries/lanfranco-2025` (0 errors, notebook passes), and the text matches the new numbers. Nothing is committed.

**Outcomes**
- **`exp3-rt-no-asynchrony-effect`** stays blocked, because the post-decision times aren't deposited. The notebook now judges the decision-time half for each sample and reading, both in a new conclusion cell and in the summary:
  - **Between groups:** it holds (p = 0.053, 0.119 and 0.382).
  - **Repeated measures:** it fails, with F(3, 120) = 26.7 and 20.4 and every p below 1e-5. This is the design the printed degrees of freedom fit.
  - **Caveats now stated:** a between-groups design on 31 per group would also give 120, and treating rows 25 to 65 as the paper's 41 is an assumption. Both row subsets give the same verdicts.
- **`exp1-mratio-bayes-anova`** stays not reproduced (BF01 = 1.43 with the stated priors). The added grid over fixed-effect prior scales from 0.3 to 1.5 gives BF01 from 0.796 to 21.77. The paper's 6.199 needs a scale of 0.989, and only scales from 0.951 to 1.024 land within tolerance. The paper states 0.5. The text now says the paper's MATLAB software may use other defaults.

**Added or corrected**
- **Experiment 2 interaction sphericity:** the notebook prints pingouin 0.7.0 and its Mauchly test next to one computed directly. Both give the same W; p is 0.793 and 0.792 for d', 0.836 for meta-d'. So no correction applies.
- **Row alignment:** in 2000 shuffles of the meta-d' rows, none reproduces Table S2's M-ratio standard deviations, while the deposited row order does. The text now says the Experiment 1 d' and meta-d' rows are confirmed aligned, instead of "neither confirm nor refute".
- **Questions for a reader:** I created `questions/lanfranco-2025.yaml` with the two places the verifier says the claims file misreads the paper. The claims themselves are unchanged.
  - `exp2-metad-asynchrony`: the printed degrees of freedom do fit 44 participants, so "2.22" is a misprint for 2.02.
  - `exp2-metad-touches`: the printed F = 4.02 disagrees with the printed partial eta squared of 0.089, which implies F = 4.20, the value found.
- **New finding 13** (paper inconsistency) records the 4.02 against 4.20 mismatch. It is added at the end, so the other findings keep their numbers.
- **Attempt record:** round 1 is under `verifications`, with all 35 claims marked as agreed, the verifier's reasons in its own words, and my responses. The notes for the claims above are updated. The README describes the Bayes factor and response-time results.

**Not done**
- **No change was needed** for the two points the verifier marked as already correct: the readings that need trial data, and the direction of the one-sided bias tests.
- **No answer can be added** for which rows are the 41 participants with post-decision times, or which Bayes factor software the paper used. The files have no participant identifiers and the paper doesn't name the software.
