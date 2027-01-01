**Round 3 verifier report: Al Roumi et al. (2023), ds004483 and ds004482**

The attempt record holds 54 outcomes, and four of them carry a `proposed` change. I reviewed only those four. "Cell n" is the MEG and behaviour notebook, and "fMRI cell n" is the fMRI one. I did not re-run any data. I recomputed the fig7b-delay correlations from the printed latencies, and they match the notebook.

**I agree with three proposals and disagree with one.**

| Claim | Proposed outcome | Agree? | My outcome, if different | Reason |
|---|---|---|---|---|
| fig6s2-complexity-controlled-standard | partially_reproduced (was reproduced) | Yes | – | Only the negative cluster passes (108–204 ms, p 0.0178). The positive one has p = 0.05, and the criterion needs p < 0.05 (cell 47). |
| fig7b-delay-with-complexity | reproduced (was partially_reproduced) | **No** | **partially_reproduced** | p = 0.018 comes from half-way points to 4 ms-scale ripples, mostly before the projection has turned negative (cell 78). Using the lowest value that follows gives r 0.75, p 0.051. |
| fig3s1-standard-trials-network | reproduced (was not_reproduced) | Yes, by the letter only | – | All regions are found under (b), and the network is smaller: 2529 or 2375 against 2748 voxels (fMRI cell 18). "Much smaller" is not supported. |
| fig3b-ips-chunk-number | reproduced (was partially_reproduced) | Yes, left side at the threshold | – | Both sides are ordered with a positive slope under (a): R-IPS p 0.0037, L-IPS p 0.042 (fMRI cell 47). |

## Details

**fig6s2-complexity-controlled-standard: agree**
- **Criterion:** the code tests p < 0.05 strictly, as written. One sign found gives partial.
- **Choice:** the test, the seed and the limit are the claim's own. The change lowers the outcome, so I see no sign that it was made to reach a result.
- **Against the change:** with the first ICA start, the four other permutation seeds all give both clusters (positive p 0.0448 to 0.0498, cell 56). The claim's seed is therefore slightly unlucky for that start.
- **For the change:** none of the four other ICA starts gives both clusters (cell 56). Neither do the 0.1 Hz filter, the run with no rejection or the autoreject thresholds; the last two find no cluster (cell 47).
- The proposed reason states both sides correctly.

**fig7b-delay-with-complexity: disagree, keep partially_reproduced**
- **The choice was not made to reach this result.** The first-local-minimum version was added after my round-1 point B4. In round 2 it gave r 0.53, p 0.22. The numbers derive from the data, and the first local minimum is one literal reading of "its following minimum".
- **It does not measure the claimed switch from deviant to standard.** All latencies are from cell 78.
  - For Repeat, the maximum is at 16 ms and the "minimum" at 20 ms, one sample later. For Quadruplets they are at 28 and 40 ms, and for Shrinking at 104 and 108 ms.
  - For Repeat, Alternate, Pairs, Quadruplets and Pairs&Alt.1, the "switch" comes before the first crossing to negative (for example 20 against 76 ms, and 36 against 128 ms).
  - For Shrinking, it is at 108 ms, while the printed curve is still at 0.07 at 120 ms.
  - Only Complex has its "switch" (168 ms) after its crossing (156 ms).
- **It is not stable.** Over the five seeds this version gives r 0.84, 0.56, 0.92, 0.67 and −0.24, and is significant in two. Rounding on another processor moved p from 0.22 to 0.018. Without Complex, my recomputation gives r 0.70, p 0.12.
- **The version that follows the whole fall is steadier.** With the lowest value, the latencies are 116 to 172 ms. All five seeds give a positive r (0.64 to 0.90). At the claim's seed p is 0.051, against 0.052 in round 1. Reading (a) gives p 0.42. Positive and not significant is partial.
- **"All five seeds meet the criterion" is weaker than it sounds.** It counts a pass under either reading, and the one that passes changes: (b) for +0 and +2000, (a) for the others. The record says this.
- **What would change my view:** a rule fixed in the claims file for "early maximum" and "following minimum", for example on smoothed curves or with a minimum depth. If the claims file's readers decide that the first local minimum of the unsmoothed curve is what they meant, "reproduced" follows by the letter.

**fig3s1-standard-trials-network: agree, by the letter only**
- **Criterion:** it asks for the listed regions and for fewer voxels than in habituation. Under (b), 5 of 5 positive and 10 of 10 negative regions are found, with both sets of regressors. The network is smaller in all three participant sets.
- **Choice:** neither the regressor sets nor reading (b) is new. Both are in the claims file.
- **Weak points:**
  - The left lobule VIII has only 2 voxels, or 1 in trials without a deviant.
  - Under (a) the result would be partial: 4 of 5 positive, and 8 or 9 of 10 negative.
  - The size ratio is 0.92 or 0.86, against 0.26 in the paper's tables.
  - The order was the opposite in the verified run (2715 or 2596 against 2466).
- The outcome should always carry the note that the paper's "much smaller" network is not reproduced. The notebook, record and README give this as "by the criterion", which is right.

**fig3b-ips-chunk-number: agree**
- **Criterion:** the means are ordered Alternate, Pairs, Quadruplets on both sides (R-IPS −0.022, 0.013, 0.031; L-IPS −0.016, 0.001, 0.005). The model is the mixed model that the criterion names. One reading is enough.
- **Other regions:** none has a significant slope; the smallest p is 0.072 (L-STG, negative). This fits "unlike in the other regions".
- **Choice:** reading (a) and the main participant set are the same as in round 2.
- **Weak points:** L-IPS has p 0.054 with sub-09 included, which would be partial, and 0.010 with the 16 complete participants. Reading (b) shows no order on either side. The proposed reason omits reading (b), though the outcome note has it.

## Points common to the four

- **The processor explanation is plausible, but I cannot check it.** These two statements in the record have no output in the notebooks:
  - The verified version also loses 8.4% of the sounds of sub-07 on this processor.
  - Three fMRI participants give the current values with the verified version.
- **"The code is the same" needs a qualification.** The first code cell of both notebooks now fixes the type of code that OpenBLAS and numpy use (cell 1, fMRI cell 1). The proposed reasons do not mention this, and no output shows its effect. That it makes later runs agree is stated as unchecked.
- **A move from 2466 to 2748 voxels is large for rounding alone.** It shows that the fMRI network sizes have a numerical uncertainty of about 10%. The size difference that decides fig3s1 (8 to 14%) is of the same order.

## Claims file against the paper

I found no misreading that changes these four outcomes. Two places are loose, and I report them without correcting them:
- **fig3s1-standard-trials-network:** the statement and quote say "much smaller", but the criterion asks only for "fewer voxels". This decides the outcome between a literal pass and a failure of the paper's wording.
- **fig7b-delay-with-complexity:** "its early maximum" and "its following minimum" are not defined for a curve with ripples. This decides the outcome. The paper reports no latency test, as the claims file says.
