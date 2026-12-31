The round 1 revision is finished. The notebook re-ran from a clean environment in 39 minutes, the entry's checks give 0 errors, and I matched the conclusions to the new outputs. Nothing is committed.

## Main correction
**Channel rejection was wrong (B4).** I had used the 40% limit inside `clean_channels.m`. The authors call it through `pop_clean_rawdata`, which passes 50%. With that fixed, the average number of channels removed falls from 4.3 to 3.3 (paper: 2), and every EEG number was recomputed. The remaining gap is unexplained, because the authors don't publish which channels they removed.

## Outcomes
There are now 16 reproduced, 10 partially reproduced, 3 not reproduced and 1 blocked.

| Claim | Before | Now | Why |
|---|---|---|---|
| `supp-pipeline-comparison` | partially reproduced | not reproduced | Pipeline D now changes the footprint more than E, including under three of five seeds |
| `supp-dipolar-clustering-similar` | reproduced | partially reproduced | The beta increase appears in only one of the two windows |

- **Now seed-sensitive:** `terrain-cluster-sources` keeps its outcome, but two of five seeds would give not reproduced.
- **Disagreement kept:** the verifier would give `gpm-terrain-cluster` partially reproduced. I kept reproduced because the protocol uses the claim's own seed. There d is 1.332 against a limit of 1.342, and three of the five seeds exceed it.

## Added
- **Gait clocks (B1):**
  - The terrain effect survives leaving out the two misaligned recordings (p = 0.03), but not correcting their clocks (p = 0.084).
  - The notebook now has a leave-one-out table and per-condition clock checks.
- **Pipeline C/D bug (B6):** confirmed in the authors' script and run as a variant. With their call, E ranks first as in the paper. It is recorded as a new finding.
- **Other outputs:**
  - the p-values under the authors' own decision rule
  - the signed topography reading, where Cz comes first
  - the two code faults behind the power decreases, separately and together
  - ICA convergence, eye probabilities, rejection reasons and channel order
- **Checks of rewritten steps:** on one recording, channel rejection matches a line-by-line port of the original, and ASR (artifact subspace reconstruction) matches asrpy.
- **Questions for a reader:** two, on the significance level of the cluster test and on signed or absolute topography.

## Not done
- `clean_rawdata` itself was not run, because MATLAB is not available; the port stands in for it.
- The IClabel, dipole and clustering steps were not tested separately. The verifier had only read them, and both changed outcomes rest on the dipole and clustering steps.
