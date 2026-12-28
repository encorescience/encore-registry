I did author steps 1 to 6 for romano-2022 and built the verifier's package. The entry passes `python tools/entry.py all` with 0 errors, and the notebook takes 533 s in a clean environment. Nothing is committed.

**1. Outcomes (22 claims)**

| Claim | Outcome |
|---|---|
| fig1i-ss-not-different | reproduced, `assumed: true` (p = 0.17 and 0.56 under the adopted reading; p < 0.001 under the other) |
| fig3-subset-larger-faster-protractions | reproduced on the single averaged whisker trace (subset of 40 to 58 cells; population Z within ±2 under every reading, all 5 seeds and both variants) |
| figs3-ss-during-cs-protractions | reproduced, `assumed: true` (middle third 51.1 Hz against 63.3 and 52.1 Hz under reading (a); not under reading (b)) |
| fig4-cells-with-three-issr-groups | not reproduced (81.7% to 98.7% of cells against 58.1% to 71.1%, under every reading) |
| fig1b, fig1d ×2, fig1f, fig2e, fig2g, fig2h, fig3kl, fig4-higher, fig4-low | blocked, `data_missing` (no left and right traces; fig2h also has no grid positions) |
| fig5 ×3, figs5b, fig6, figs6, fig7, figs7 | blocked, `data_missing` (no optogenetic, cerebellar nuclei or histology data) |

**2. The dataset, assumptions and questions**
- **Version:** v1, the only published version.
- **Main finding:** each cell has a single whisker angle trace, averaged across whiskers, with no left or right side (major). That is why 10 of the whisker claims are blocked.
- **Paper's cells not marked:** nothing says which of the 233 cells are the paper's 127, which mouse each came from, or each cell's electrode position (major). I used the 229 cells of at least 40 s, the paper's own rule, and compared counts as fractions.
- **Minor findings:**
  - Spike times (seconds) and whisker times (milliseconds) have no stated units.
  - 108 cells have SS intervals under 3 ms, and 21 cells have SSs at exactly the same time.
  - Six 2015 cells have whisker time stamps that go backwards, and one cell's frames are 1.35 ms apart.
  - In 18 cells the spikes run past the whisker trace.
  - Five recordings are each split into 2 or 3 units over consecutive time spans.
- **Clock check:** spikes and whisker trace look consistent with one clock. In 132 of 229 cells the SS rate and whisking correlate most within 100 ms of lag 0, against 23 with the trace shifted by 60 s. The check cannot settle 46 cells; their names are printed.
- **Assumptions:**
  - fig1i: an epoch counts as "with CSs" if a CS falls anywhere in it, based on the Results' "period at which on average the CSs were observed".
  - figs3: a CS-related protraction is one with a CS inside it, based on the Figure S2C and S3C legends.
  - Detection details (both shown not to change any outcome): a 10th-order Butterworth filter, as in the paper's code, and my own rule for double pumps. Variants with a 4th-order filter and with double pumps kept are in the notebook.
- **Questions for the paper's authors** (two `methods_unavailable` findings): how whisking epochs, their onset and "with CSs" were defined, and how a protraction was tied to a CS.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. "A claim that depends on a blocked claim is blocked for the same reason": fig1i depends on fig1d only for how epochs are defined, which needs no left and right traces. I tested it under every reading fig1d names and said so in its notes.
2. Several criteria refer to "the reading that reproduced" a claim that is blocked here. I ran every reading.
3. The criteria name each side ("right-side", "both sides") but the dataset has one trace of unknown side. Where the statement allowed it (fig3, figs3) I tested on that trace and recorded a deviation; where the criterion compares sides I blocked the claim as `data_missing`.
4. The severity table gives "one unit deposited as two" as critical, but the split units here are visible from their names (suffixes -1/-2, _1/_2). I rated them minor.
5. The EBRAINS archive notes say nothing about retries. The data proxy returns occasional HTTP 500 errors, so the helper has its own range reader with retries.

**4. Runtime and failures**
- About 1 h 35 min of the 5 h budget (11:47 to 13:21 UTC).
- My first survey of the file died on a proxy HTTP 500; the retrying reader fixed it.
- The filter-order variant was silently not applied in the first full run. I fixed it, re-ran, and updated the numbers.
- Nothing is still failing.
- Untracked dotfiles such as `.bashrc` and `.idea` in the repo root are not mine and I left them alone.

The handover package is in `executed/romano-2022/handover/`; the attempt record is `attempts/romano-2022-01.yaml`.
