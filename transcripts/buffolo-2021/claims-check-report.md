**The claims file is ready for an attempt** (`ready: true`). I made corrections and recorded them under `checks`; no claim id changed and nothing was committed.

**Checker, after the edits:** `claims/buffolo-2021.yaml: 42 claims, 41 quotes, 45 statistical values, 0 problems`

I checked every claim against the full text and the supplement. I read Figures 1 to 6 from the open-access PDF in the PMC public bucket, because `paper/` holds no PDF. Every significance mark in the file matches the figures. Each main finding has a claim, and no claim comes from outside this paper. The 2023 correction changes only the funding statement, as the file says.

## Changes
- **Header:**
  - It dated Figure 4a to 4c from 7 DIV, but the paper gives no age for them.
  - I added the sample sizes for Figure 2d and Supplementary Figure 3, and the data availability statement.
- **mEPSC and mIPSC claims (Figures 4 and 5):** the file gave `n` as neurons, but the legends name no unit. One point per neuron is now stated as a reading.
- **fig1e mRNA, fig1f:** the control bar is not at 1 in Figure 1f (it is about 0.3), so the scaling is now named as open. In Figure 1e it is at about 1.
- **fig2d:** only the normal approximation without correction can give p < 0.05 with three points per group. The criterion now says so.
- **fig3a:** the smallest group has three points, not two.
- **fig3c, fig6bd:** I added when each claim is not reproduced. In fig3c, the 24, 48 and 72 h results do not decide.
- **figs1:** I noted that the figure labels the groups NS and Stim.
- **figs3:** the protein panel plots about four points per group, while the legend says 5 to 9. Both are now given.
- **Five mEPSC claims (Figure 5b, 5c):** the ΔCre IL-1β amplitude curve leaves zero at 2 to 3 pA, not near 5 pA.
- **Figure 6b and 6d claims:** I added the missing puncta size limit from the Methods. Whether a point is one dendrite or a coverslip mean is now open, with both readings.
- **Figure 6e claims:** how cells are combined per coverslip is now open, with both readings.

## Still open
The paper does not settle these:
- Which comparisons the Bonferroni correction covers, and which test each Figure 1 panel used. The criteria list the readings.
- The control bars in Figures 1e and 1f look closer to medians than means, by eye, although the legend says means.
- Puncta areas are printed in mm²; μm² is a reading.
- The event detection threshold, recording length, densitometry method and nuclear outline are not given. Claims on those measures need per-point values in the dataset.
