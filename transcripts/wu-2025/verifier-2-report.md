# Verifier report, round 2: doi:10.1073/pnas.2410768122

The claims file and the attempt record both hold 38 claims, with the same ids. The attempt states 33 reproduced, 4 partially reproduced and 1 not reproduced. Cell indices below are those of the round-2 notebook, counted from 0.

I did not have `docs/protocol.md`; I take its seed rule as the record quotes it. I had no tool to extract the SI PDF text, so I did not recheck statements that rest on the SI alone.

## 1. Outcomes and assumptions

**I agree with all 38 stated outcomes.**

- **fig1e-sinusoid-obeys-symmetry: I now agree with `not_reproduced`, seed sensitive.**
  - In round 1 I gave "reproduced, open to dispute", because the criterion does not say which split decides.
  - The quoted rule (the claim's own seed decides) settles that. Cell 18 gives p = 0.046 for that seed, and 0.47, 0.095, 0.69 and 0.27 for the other four.
  - The caveats are now stated: 4.2% of 1000 further splits fail, and the expected value is 0 whatever the fly does. The outcome is not evidence against the paper.
- **The four partial outcomes hold:**
  - fig5a-contrast-symmetric-stimuli-break-time (cell 73): S4 has corrected p = 0.092.
  - fig5b-strongest-contrast-time-net-zero (cell 76): the sixth response is S8.
  - fig5d-symmetry-model-time (cell 87): r2 = 0.210, below the lower bound of 0.227.
  - fig7ij-depth-restores-symmetry (cell 127): 31 of 32 cases.
- **The other 33 are supported by their tagged cells.** Two hold only under the code's correction (fig4b, fig5a-many), and figs2a holds only with one outlying fly removed. All three say so.

**Assumptions.** No outcome carries `assumed: true`, and I found none that should. The choices that matter are stated as deviations or come from the claims file: the fly selection, reading (i) of the correction, pooled values as separate observations, the stored network outputs and the third-order kernel. The sawtooth orientation, asserted in round 1, is now shown in cell 114.

**Misreadings in the claims file.** None changes a test. The header repeats the paper's own strain statement (Oregon R), which the repository's folder names do not match. The record covers this in finding 8.

## 2. Sentences against the printed outputs

**"Result" conclusions.** The numbers match the outputs, with one exception in precision:

- **Cell 124 (also the fig7dg notes):** "none of the 500 has a positive metric". Finding 12 says the same: "all 500 Gaussian networks … have a negative metric".
  - Cells 103 and 123 print the share positive as 0.00, rounded to two decimals. One or two positive networks of 500 would also print as 0.00.
  - The contrast reversed networks show this: cell 103 prints 0.00 for light edges, and cell 117 prints 0.002.
  - Print the count, or write "at least 99%". The outcome is unaffected.

**Summary (cell 139).** The table and counts are right. Two sentences go slightly beyond the outputs:

- "The folders of the same recordings in the repository are named Nathan_IsoD1." The outputs show this for two of the 12 groups only: nosymm_1 (cell 16) and C,XT,XCT (cell 7). Finding 8 makes the same general statement.
- "S15 and S16 rest on one run per fly, where the paper pooled two." Cell 7 shows two runs for 8 of the 9 flies and one for the ninth. Finding 2 has this right. The deviations worded "one of the two runs per fly" share the slip.

**README.** The counts, table and p values match. "It takes about five minutes, most of it streaming the files" is not shown: cell 1 prints 130 s for loading, and no total is printed.

**Attempt record notes.** They repeat the conclusions, plus the stored-outputs sentence for Figures 6 and 7. The numbers match, apart from the fig7dg point above.

**Attempt record findings.**

- **Finding 5:** "the archive's summary counts 184 subjects" is not printed. Cell 10 prints 184 subject folders, which is a different source.
- **Finding 4:** "Nothing in the files says what the stimuli are" is a little strong. Cell 9 shows that the session description names the symmetry group (T,XC,XCT), and the epoch suffixes name the reversals. The patterns and the link to S1 to S24 are indeed absent.
- **Finding 2:** "The conversion code writes both runs of a fly to one file name" is a statement about code that no cell shows. The inference from it is properly hedged.

**My round-1 reasons.** They are stated in my words, with some points condensed and none distorted. Two remarks:

- They cite round-1 cell numbers, which no longer match. For example, my "Cell 17" is now cell 18, and my "Cell 43" is now cell 55. The record should say so.
- For fig1e, my outcome was "reproduced, open to dispute". The record gives "reproduced", with the dispute visible only in the reason.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, fig1e seed and empty test | Resolved. The rule, all five seeds and the limit of the test are stated. |
| B2, stored network outputs | Resolved. Every Figure 6 and 7 outcome carries the qualification. |
| B3, fly filter in figs2a | Resolved. Cell 30 also shows that one fly (−47.2) decides it. |
| B4, choice of correction | Resolved in the conclusions, Summary and README. |
| B5, missing runs and fig5d | Resolved. |
| B6, pooled values as separate observations | Resolved, including the shift of the smallest p in fig5d. |
| B7, near tie for the sixth response | Resolved. |
| B8, fly numbers | Resolved as far as possible; kept as a question to the authors. |
| B9, strain names | Resolved, apart from the coverage remark in section 2. |
| B10, variant reversed in space and time | Resolved. It is stated as not run. |
| B11, sawtooth orientation | Resolved in cell 114. |
| C, image library closure | Resolved. Cell 102 shows HTTP 403 and the closure dates. |
| C, failing case in fig7ij | Resolved. Cell 127 prints the percentiles and counts. |
| C, MATLAB seed 14 | Not done, with a reason given. The seed rule makes it unnecessary for the outcome. |
| C, network training, test split and leakage | Still cannot be checked. Cell 102 shows that the predictions are not in the repository. |

**What remains that bears on a conclusion.** Nothing that changes an outcome. Two additions would help:

- **fig1e:** cell 18 also shows that, with no fly dropped, the claim's own seed gives p = 0.22 (n = 15). The conclusion omits this. It is further evidence that the outcome is fragile.
- **fig7ij:** a second case passes only narrowly. Phase randomized training with 4 channels and 1 layer on the sawtooth has a MAD of 5.36 against a bound of 5.46 (cells 125 and 127). The conclusion presents the Gaussian case as the only exception and does not mention this.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1, duplicate recordings (`finding-duplicate-recordings`, cell 6).**

- **Does the cell show it?** Yes.
  - It prints 220 files, 110 different recordings and two copies of each. The match is on a digest of the turning and the epoch codes together.
  - All 110 pairs consist of one folder with the group name and one without. The printed example pair is the one the finding quotes.
  - That an analysis of every file counts each fly twice follows directly.
- **Is `critical` right?** Yes. One recording deposited as two is a named case of the definition, and no error or odd value would warn a user who pools all files.
  - One qualification: the duplication can be found from the names. Both paths of the printed pair carry the same fly number and session time, and cell 10 shows only 110 subject ids across the 220 files. The finding could say this, as it gives users a way to remove the copies.
- **Versions.** The finding gives no `versions` or `fixed_in`, so there is nothing to check.

I would not raise any other finding to `critical`. The missing runs (finding 2) are also silent and move fig5d out of tolerance. However, the data present are correct and incomplete rather than wrong, so `major` fits.
