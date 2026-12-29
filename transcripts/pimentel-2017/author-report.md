The pimentel-2017 attempt is finished and ready for verification. All 33 claims were tested: 14 reproduced, 7 partially reproduced, 12 not reproduced and none blocked. The entry passes `entry.py all`, and the handover is in `executed/pimentel-2017/handover/`. I did not verify my own work, commit or push.

## 1. Outcomes

MAE values are medians in breaths per minute. "Assumed" means the outcome rests on an assumption recorded in the attempt.

| Claim | Outcome | Assumed | Main numbers (paper in brackets) |
|---|---|---|---|
| bidmc-valid-reference-windows | not reproduced | | 92.98% (97.5) |
| bidmc-reference-rr-range | partially | yes | 99.99% of windows in the widened range; one window at 4.15 is outside |
| bidmc-proposed-retention | reproduced | yes | 95.6 / 96.6% (94) |
| bidmc-karlen-retention | reproduced | yes | 38.1 / 36.3% (35 / 34) |
| bidmc-proposed-mae-32s | partially | yes | 5.43 (4.0) |
| bidmc-proposed-mae-64s | not reproduced | | 6.39 (2.7) |
| bidmc-comparators-mae-32s | not reproduced | | 4.46, 4.45, 2.84, 1.44 (5.8, 5.2, 3.5, 5.4) |
| bidmc-comparators-mae-64s | partially | yes | 5.17, 3.40, 2.28, 1.56 (5.7, 5.5, 2.3, 4.6) |
| bidmc-methods-no-difference-32s | not reproduced | | p 1.9e-08 (0.068) |
| bidmc-methods-differ-64s | reproduced | | p 7.5e-08 (0.028), but the order of the methods differs |
| bidmc-proposed-better-than-nilsson-64s | not reproduced | | significant in the opposite direction |
| bidmc-window-size-no-difference | reproduced | | p 0.359 (0.127) |
| bidmc-larger-window-trend | not reproduced | yes | 2 of 5 methods improve; varies with the reading |
| bidmc-karlen-larger-error | not reproduced | yes | Karlen is lower at both sizes |
| bidmc-proposed-underestimates | reproduced | yes | 57.0% under, 3.3% over |
| bidmc-underestimation-low-frequency | reproduced | yes | 61.1% of these estimates are at most 9 per minute |
| bidmc-spectrum-magnitude-weights-noise | reproduced | yes | 69.2% of windows |
| bidmc-fleming-order-11-best | partially | yes | within 10% of the best order |
| capnobase-proposed-retention | reproduced | yes | 95.8 / 96.7% (92) |
| capnobase-karlen-retention | reproduced | yes | 65.2 / 66.9% (61 / 64) |
| capnobase-proposed-mae-32s | partially | | 2.35 (1.5) |
| capnobase-proposed-mae-64s | partially | | 2.44 (1.9) |
| capnobase-comparators-mae-32s | not reproduced | | 1.11, 3.21, 12.80, 0.45 (1.2, 1.4, 4.5, 10.5) |
| capnobase-comparators-mae-64s | not reproduced | | 1.06, 2.15, 12.03, 0.36 (0.8, 1.1, 2.2, 10.2) |
| capnobase-methods-differ-32s | reproduced | yes | p 5.8e-07 (below 0.001) |
| capnobase-proposed-posthoc-32s | not reproduced | yes | differs from no method after correction |
| capnobase-methods-differ-64s | partially | yes | p 4.3e-05, but no difference from Nilsson |
| capnobase-window-size-no-difference | reproduced | | p 0.354 (0.106) |
| capnobase-larger-window-trend | reproduced | yes | 4 of 5 methods improve, with the paper's exception |
| capnobase-reference-rr-range | reproduced | | 78.8% in 9 to 22; highest 43.7 |
| capnobase-largest-errors-low-rr | not reproduced | yes | 35.1%, less than half |
| capnobase-fleming-order-11-best | not reproduced | | 3.21 against 1.80 for order 7 |
| controlled-vs-spontaneous-no-difference | reproduced | yes | p 0.715 and 0.566 |

Comparator values are in the order Karlen, Fleming, Shelley, Nilsson.

The amounts of data kept are close to the paper's, but its ranking of the methods does not hold. The proposed method has the highest median error of the five on BIDMC, and Nilsson has the lowest on both datasets. Nilsson's result depends on how I automated it.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical, for the verifier to review:** the `.breath` files lack 216 of annotator 1's marks, across 50 of the 53 recordings. Every missing mark is at a sample both annotators marked.
    - Using these files drops the annotators' agreement from 92.9% to 79.3%.
    - The CSV and MATLAB copies are complete, so I used the CSV marks.
- **Minor:**
    - The 53 recordings come from 46 subjects, and one recording has no age or sex.
    - The annotators agree less often than the paper says.
    - Nine recordings have a PPG that runs up to between 3.1 and 4.0 instead of 1.
    - Four CSV breath lists have a repeated or out-of-order mark.
- **About the paper:** the "median age 64.81" is the mean; the median is 68. The RIIV formula uses troughs, while the text and figure use peaks.

**Main assumptions**
- A flat line is at least 1 s with no change in the signal.
- The signal quality index matches beat peaks, using the PPG version of the second beat detector (`qppg`).
- RIIV comes from the peaks, and the spectrum includes the noise term.
- Fleming runs at 1 Hz.
- Nilsson's rate comes from the interval between peaks of the filtered signal.

**Questions for the paper's authors**
- What was the flat-line threshold, and which points of the beats were matched?
- How was the blood-pressure beat detector applied to a PPG?
- Was RIIV taken from peaks or troughs, and was the noise term used?
- How were the ends of the 4 Hz series filled?
- Which filter and sampling rate were used for Fleming?
- How was Nilsson automated?
- Can the code or the per-window estimates be shared?

**Questions for a reader:** none.

## 3. Protocol points

1. **First readings:** the claims file asks for its first readings as the main analysis, but its flat-line reading discards clean data. I adopted other readings as assumptions and ran the first ones as variants.
2. **Readings that keep no windows:** the protocol does not cover these. The 1% and 5% flat-line thresholds keep none, so I listed them and left them out of the counts.
3. **Thresholds set by the claims file:** it is unclear whether these count as `assumed`. I marked them so.
4. **File hashes:** the archive guide wants each file's SHA-256 in the header, which is impractical for this many files. The header has the hash of `SHA256SUMS.txt`; a cell prints shortened hashes, and every file is checked in full.
5. **Reading with `wfdb`:** version 7 needs an extra package for `pn_dir` and does not expose bytes for hashing. The helper decodes the files itself.
6. **Licences:** the protocol does not cover ported GPL code. `entry.yaml` lists Apache-2.0, BSD-2-Clause, GPL-2.0-or-later and GPL-3.0-or-later; please check that this is acceptable.
7. **CapnoBase terms:** the data are public but have their own terms of use.
8. **Severity ratings:** there is no rule for a defect in one of several copies of the same data; I rated the `.breath` defect critical. The PPG scale could be read as major, but I rated it minor because the values show it.
9. **Missing path:** `papers/author-notes`, which the protocol mentions, does not exist.

## 4. Runtime and failures

The notebook takes about 9 minutes, over 2 of them loading data. The run lasted from 15:09 to 16:16 UTC.

I ran the full notebook three times, and all three passed. The second run added the "50 of 53" count behind the critical finding. The third added a reading I had left out: with the original `wabp` detector, `bidmc-fleming-order-11-best` would be reproduced.

During development, a CapnoBase download was reset and one step was too slow; both are fixed. The working tree also has changes to five files under `tools/` that I did not make and left alone.
