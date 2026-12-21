The claims file is ready for an attempt. I found no wrong quotes or expected values, but I corrected five claims and added one.

**Checker:** `claims/ramachandran-2026.yaml: 34 claims, 34 quotes, 14 statistical values, 0 problems`. The first run gave 33 claims, 33 quotes, 15 statistical values, 0 problems; the counts changed because of the edits below.

**Changes:**
- **Header, trials:** reading T1 used trials 6 to 505, which nothing in the paper supports. It now uses the first 500 trials; T2 (all 505) is unchanged.
- **fig4a-rsu-time-locked-pressure:** the source now cites Figure 4A, 4B and 4D, the panels the post hoc sentence cites. The post hoc count on 4B and 4D is reported but not judged.
- **fig4efh-30hz-high-pressures-only:** I removed the post hoc p < 0.005. The paper prints no p-value for the 30 Hz results; that bound belongs to the 1500 Hz sentence before them.
- **fig6-prf-100:** the paper says "In the 100 kPa condition pressure level was also a significant factor", but pressure does not vary within that condition. The statement now uses the paper's own wording, and I added a third reading: that "pressure level" is a misprint for PRF.
- **fig6-prf-1300-highest:** one statistics entry said the comparison was against lower PRFs. The paper does not name the comparison, and the entry now says so.
- **figs3a-rsu-nonlinear-pressure:** the criterion requires an upward-curving (convex) fit, and justified it by the figure's curve and the abstract's "positive nonlinear". It now cites Discussion paragraph 2 (intensity scales with the square of pressure). "Positive" in the abstract means increasing, not curving upward.
- **New claim fig2jl-average-displacement:** the simulated average displacements over 0 to 3 mm (Figure 2J to 2L) are reported numbers that had no claim.

**Still open (recorded in `checks`):**
- Several criteria use thresholds the paper does not give, each named in the file as a choice:
  - a factor of two (fig1-flexible-no-artifact)
  - spectral peak ratios of 3 and 10 (fig1m-vibration-peak)
  - r above 0.9 (fig1n-artifact-linear)
  - signal-to-noise above 1 (figs1c-snr-over-weeks)
  - 13 of 15 pairs (fig4a-rsu-time-locked-pressure)
  - Spearman rho above 0.8 (fig4dh-fsu-delayed-pressure)
  - 10% for "comparable" (disc-30hz-delayed-dominant)

  The paper offers nothing to replace them.
- **disc-sham-no-response:** the paper names no test for this claim that the sham gives no response. The test the file uses is a chosen one, not the paper's.
- **fig5-dc-1300-60-highest, part (2):** it reads "responses generally increased with DC" as a strict increase across the four duty cycles, which is stricter than "generally". I left it, because a failure of that part alone gives only a partial outcome.
- **Supplementary Figures 2, 3 and 5:** I could not view these, because no PDF renderer is installed. The readings that depend on what they plot rest on their legends and the text.

**Ready:** yes (`ready: true`). Only the claims file was modified, and nothing was committed. The working tree also shows untracked files (`.bashrc`, `.idea`, `scripts` and others) that I did not create; I left them alone.
