**`claims/widge-2019.yaml` is ready for an attempt.** It has been corrected, and a `checks` entry dated 2026-12-26 records `ready: true`.

**Checker result:** `39 claims, 39 quotes, 31 statistical values, 3 problems`. All quotes match word for word. The three problems are 0.86, 0.51 and 0.88 in `fig5ab-rt-change-not-clinical`. They are printed only in Figure 5a and 5b, where I confirmed them.

I read the full text, the supplement and its figures, Figures 2 to 5 (from the PMC open data copy) and the authors' code at the cited commit. I did not look at the dataset.

**Changes, by claim**
- **Header:** the picture stays on screen behind the MSIT numbers; it is not shown for only 400 ms.
- **`fig3ab-task-theta-peak-fz`:** the order of averaging now follows the code. Each frequency is normalized first, then the median over the three frequencies is taken.
- **`fig4c-dacc-erp-interference`:** the Methods are ambiguous on whether the baseline is per trial. The criterion now quotes them and follows the code, which does it per trial.
- **`figs1a-valence-effect`:** added what the figure's fitted line shows. The judgement is unchanged.
- **`fig3d-dbs-theta-aifg-resp`:** corrected the reason given for the tolerance. The tolerance is unchanged.
- **`discussion-dbs-theta-medial-lateral` (new):** DBS raised theta in both medial and lateral PFC. This headline finding had no claim.
- **`results-aifg-largest-theta-effects` (new):** anterior IFG had the largest task and DBS theta effects. The paper gives no ranking method, so the criterion states its assumption.

No claim ids changed, and no claim comes from outside this paper.

**Still open**
- The printed 72 ms (valence) and 59 ms per step (arousal) do not fit the lines drawn in Supplementary Figure 1. Only the authors can settle this.
- The Supplementary Figure 4A legend prints the end of the response-locked cluster as 295 ms, but the figure shows about -0.30 s. The claim uses -295 ms.
- The Methods give four subjects for resting data in one place and five in another. The claim uses five, as in Table 1.
- The atlas parcels for SFG and right aIFG are unclear, because Supplementary Table 1 and the code disagree or are incomplete.
- The paper does not define its binomial test, "nearly the entire", "around the mean response time" or "largest". Each criterion states what it uses.

Nothing was committed or pushed.
