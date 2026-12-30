I've worked through all 14 points in the verifier's round-1 report, plus its list of things it couldn't check, and three outcomes changed. The entry re-runs cleanly (about 10 minutes, 0 check errors). I compared the decimal figures in the notebook conclusions with its output. Nothing is committed.

**Outcomes now:** 23 reproduced, 10 partially reproduced, 3 not reproduced, 1 blocked.

| Claim | Was | Now | Why |
|---|---|---|---|
| `fig3b-dendrogram-on` | reproduced (assumption) | not reproduced | The Methods and the criterion sum the spikes, which misplaces 3 of 9 odorants. Only the authors' script subtracts a baseline. The verifier said partial, but the criterion allows at most one misplaced, so the disagreement is recorded. |
| `fig6b-cross-learning` | reproduced (assumption) | partially reproduced | 5 of 6 values match. |
| `fig6cd-reward-timing` | reproduced (assumption) | partially reproduced | 6 of 7 values match. |

The verifier had agreed with "reproduced" for the last two. I changed them because a comment in the authors' notebook gives the 8 s response window, while their code runs to the end of the recording. The longer window isn't one of the criterion's readings.

**Added or corrected**
- **`supp1d` (blocked):** the search now covers every array, workbook sheet and the pickle, and found nothing.
- **`supp2a`:** fits run to convergence support the outcome. The figure's errors appear to be ten times too small.
- **`fig1f`:** the reading that passes does so from one or two locusts up, so it is hardly a test. The text now says so.
- **PN response classes:** under one baseline reading, about 80% of ON responses rest on trials with no baseline spikes. The trends hold without them.
- **PNs 53 to 60:** every claim on the PNs was re-run without them. No outcome changes, but both `supp2bc` values then fall outside tolerance.
- **Other output:** the notebook now has a table of all palp-response readings, the authors' cited code lines and the Methods' three-point smoothing. A wrong range for the infrared variant is corrected.
- **Record:** three new findings are at the end, the verification round is recorded, and two reader questions are in `questions/chandak-2023.yaml`.

**Not done**
- **Source Data file:** I couldn't read all of it. The publisher returned errors and Europe PMC sent only the first part. The 14 files that arrived whole are identical to the deposit's, but the Supplementary Figure 1 part is unseen.
- **Published main figures:** these weren't supplied, so some expected values still come from the peer review file.

**Before committing:** `git status` lists sandbox placeholders such as `.bashrc`, `.idea` and `scripts`. They aren't part of this work, so files should be staged by name.
