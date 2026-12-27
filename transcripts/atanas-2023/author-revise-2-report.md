Round 2 is answered. No outcome changed and I propose no changes, so a third round isn't needed. All 99 stay as you verified them: 58 reproduced, 21 partially reproduced, 11 not reproduced and 9 blocked. `entry.py all` passed on both notebooks (47 and 49 minutes), and `check` gives 0 errors after the record edits. Nothing is committed.

**The verifier's main point: shorter chains under the four further seeds**
- All five seeds now use full chains.
- A new cell, `chain-length`, compares short and full chains under the same seed. Short chains flag more neurons, which explains most of the one-sided shift.
- The same nine outcomes stay seed sensitive. This is how the further seeds now fall:

| Claim | Further seeds that differ from the recorded outcome |
|---|---|
| `fig7-heat-encoding-change` | 3 of 4 would give reproduced (was 4) |
| `fig6i-co-change-connected` | 3 would give reproduced, 1 partially reproduced (was 4 reproduced) |
| `fig6b-changing-interconnected` | 2 would give reproduced (was 3) |
| `figs6d-cell-types` | 3 would give not reproduced (unchanged) |

- All five pooled values of `fig6-encoding-change-neuropal` are now within tolerance.

**Added**
- **Five seeds:** the SWF415 heat fits and animal 2022-04-05-01 are now refitted under every seed.
- **Printed outputs:**
  - the stop times of the heat stimulus
  - the stimulus time from the authors' fit ranges
  - the 37 of 38 files with opposite head-curvature sign
  - the 33 files with fractional pumping rates
- **Assumptions:** ten more outcomes are marked `assumed`, each with its assumption stated.
- **Question for a reader:** how to grade matching percentages when the test fails (`fig7-heat-encoding-change`).

**Corrected**
- **Finding 15** (integer forwardness, dorsalness and feedingness) is now critical, as the verifier asked. Findings 1, 2, 3 and 7 are updated.
- **Text:** I updated the outdated numbers and the overly broad sentences about seeds and labels. The five "As above" reasons now read as the verifier asked; the report counted six, but I found five.
- **Code:** the sampler is about 24% faster, with identical samples in a direct test. Downloads now wait when Zenodo limits requests.

**Not done**
- **`figs2a-calibration`** stays blocked. I did not try to install Julia, and the record now calls that a choice of effort.
- **One seed only:** the NeuroPAL cross-validation and the variants of the borrowed-behavior control. The text says so.
- **Claims file:** unchanged; its open points are in `questions/atanas-2023.yaml`.
- **Small differences between machines:** UMAP and a few unconverged hierarchical fits vary slightly. For example, 4 of 95 fits hit the iteration limit here, against 2 in the run the verifier saw. The notebooks now say that these numbers can vary.
