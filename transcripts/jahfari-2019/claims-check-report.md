**Checker:** `claims/jahfari-2019.yaml: 35 claims, 32 quotes, 4 statistical values, 0 problems`. The result was the same before and after my edits.

**Ready:** yes, `ready: true`.

I read the full text and the supplement with its figures. I also read the main figures in the authors' revised manuscript, and the scripts the criteria rest on most in both linked repositories. I opened no data files. I changed no statement, source, quote, statistic or expected value. Each main finding has a claim, and no claim comes from another paper.

**Changes, by claim**
- **`figs4-no-delta-value-correlation`:**
  - The criterion left open which Delta Value the figure uses. The figure's own script (`Ranking_correlation.R`) uses chosen minus unchosen, so that is now the main result. Optimal minus suboptimal is a variant.
  - I gave the reason for the symmetric range and added `good-learners-34` to `depends_on`.
- **`figs4-single-trial-correlations`:** Pearson's coefficient is now credited to that same script.
- **`fig5a-accumbens-unsigned-rpe`:** the paper does not define the "tail" of the response. The rule used is now marked as the file's own reading.
- **Shared note O1 (starting Q):** Figure 1c supports a start at 0.5, because the first prediction error after negative feedback is about -0.5. Both readings stay.
- **Shared note M8 (importance):** the 1000-forest scripts scale importance by its standard error, but the printed rankings do not. The scaled version is now a variant.

**Still open**
- **Single-trial BOLD estimates:** they are described only in Jahfari et al. 2018, which was not available. All the Random Forest claims and both `figs4` claims depend on them.
- **Published main figures:** they were not supplied. The R² of 0.38 in Figure 6c, the full Figure 6d order and the Figure 5 timings come from the manuscript version.
- **Significance of a time course:** the paper does not say how many time points must pass. One or more at p < 0.0125 is used, so the claims of absence can fail by chance.
- **FFA above vmPFC in good learners:** this order is fragile. It reverses in the manuscript's own control forest with the random variable added.
