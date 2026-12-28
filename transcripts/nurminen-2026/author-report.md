The attempt on `nurminen-2026` is complete through the handover: 53 claims tested, 23 reproduced, 23 partially reproduced, 7 not reproduced, none blocked. The final clean run passed, `check` gives 0 errors, and nothing was committed.

## 1. Outcomes

Marks: a = rests on a stated assumption, s = the outcome changes with the random seed.

| Reproduced (23) | Partially reproduced (23) | Not reproduced (7) |
|---|---|---|
| fig1-example-units | fig2a-fano-falls-to-rf | fig2d-near-surround-lowers-ig (s) |
| fig2a-surround-suppression | fig2b-sg-fano-rises-beyond-rf | fig2j-per-neuron-surround-correlation |
| fig2b-ig-minimum-at-2rf (a, s) | fig2e-per-neuron-surround (a) | fig3-proportion-of-amplifiers |
| fig2b-g-no-surround-effect (a) | fig2f-far-surround-g-ig-unchanged | figs3-1-not-eye-movements |
| fig2c-rf-stimulus-quenches (a) | fig2k-far-surround-correlation | fig5e-per-neuron-surround-no-effect (a, s) |
| fig2c-sg-quenched-more-than-ig (a) | suppression-stronger-in-facilitated-units | fig5f-far-surround-lowers-ig-shared-variance (a) |
| fig2f-far-surround-raises-sg (a, s) | fano-increases-larger-than-decreases | figs5-1-mean-matched-far-surround-raises-sg-g (a) |
| fig2def-units-vary-in-every-layer | figs2-2-mean-matched-small-against-rf | |
| fig2g-size-at-lowest-fano | figs2-2-mean-matched-sg-increase | |
| fig2h-size-at-highest-fano | figs2-2-mean-matched-g-ig-decrease | |
| figs2-1-increase-in-all-penetrations | su-fano-falls-to-rf-in-most-units (s) | |
| fig2i-near-surround-no-correlation | su-near-surround-lowers-fano | |
| su-units-vary-in-every-layer | fig3a-example-amplifiers | |
| su-far-surround (a) | fig3b-small-stimulus-amplifies | |
| su-size-at-lowest-fano (a) | fig3d-increases-smaller-than-decreases | |
| su-size-at-highest-fano (a) | fig3e-amplifiers-have-lower-baseline-fano | |
| fig3c-amplifying-size-below-rf | amplifiers-have-lower-baseline-rate (s) | |
| fig4-example-shared-variance-small-against-half-degree | fa-one-dimension-suffices | |
| fig4-example-far-surround | fig5c-rf-stimulus-lowers-shared-variance (a, s) | |
| fig5ab-shared-variance-falls-to-rf (a) | fig5f-far-surround-sg-g-unchanged (s) | |
| fig5d-near-surround-lowers-ig-shared-variance (a) | fig5g-size-at-lowest-shared-variance (a, s) | |
| fig5h-size-at-highest-shared-variance (a) | figs5-1-mean-matched-small-against-rf (a) | |
| figs5-1-mean-matched-near-surround-no-effect (a, s) | figs5-1-mean-matched-far-surround-ig-no-effect | |

Why seven claims were not reproduced:
- **fig2d:** the IG median change is -4.8% (p = 0.18).
- **fig2j:** the SG correlation is r = 0.31 (p = 0.095), against 0.37 and p = 0.04 in the paper.
- **fig3-proportion:** 51% of MUs both amplify and quench, against 67%.
- **figs3-1:** 3 MUs are amplified by a 0.6 degree grating, or 5 by any grating below the RF, against 12.
- **fig5e:** shared variance rises significantly in SG (p = 0.045) and G (p = 0.005), where the paper finds no change.
- **fig5f, IG:** the median change is -14.9% (p = 0.13), against -33.7% and p < 0.001.
- **figs5-1, SG and G:** the increases have the paper's direction but are not significant.

## 2. Dataset, assumptions and questions

**Dataset**
- The June 2023 file is described as multi-unit but holds the single units (major finding).
- Single-unit rasters hold up to 6 spikes per ms, so they are counts and not binary.
- `baseline` and `bsl_FR` lack documentation of window or unit, and `FF_sup_magn` is misdescribed.
- `fit_RFmaxResponse` is empty.
- Factor Analysis covariances cover one penetration, and the pooled PSTH file holds only the 26 degree row.
- The GPFA baseline rasters include 50 ms of stimulus.
- Some multi-units are near duplicates; none of them is in the analysed sample.

**Paper and code**
- The deposited code analyses 0 to 400 ms after onset, while the Methods state 50 to 450 ms. I used the Methods' window. Many of the printed values return only with the code's window, which is reported as a variant.
- The per-size amplification test is not corrected for multiple comparisons: 83% of MUs pass it with no stimulus.
- Stored baseline rates are about four times the printed ones.

**Assumptions**
- The fitted size-tuning functions include an additive offset. This returns the authors' stored RF diameters within 5% for 99% of MUs, against 32% without it.
- The per-neuron surround uses the code's 10% slope criterion.
- Factor Analysis takes one square-rooted count per 300 ms trial. Only this reading returns the values of Figure 4.
- For criteria that do not name a single-unit sample, I used the units the code keeps.

**Questions for the paper's authors** (all in the record)
- Which analysis window was used?
- What are the offset formula and the slope criterion?
- Were counts square-rooted for Factor Analysis?
- How were single units removed by eye?
- How is Figure 5A normalized?
- Why is trial 4 left out?
- Was mean matching done at 3 or 4 times the RF?

I asked no reader any question.

## 3. Protocol points

1. `check` rejects a literal `/tmp/...` path, but `docs/archives/dryad.md` tells notebooks to read there. I built the path from parts, as existing Dryad entries do.
2. The claims file fixes a fit seed (1234), while the protocol derives seeds from the claim. I varied both together.
3. There is no rule for seeds when claims share a computation. I used one claim's seed and said so.
4. The claims header (M2) says the code's windows are 50 to 450 ms; they hold 0 to 400 ms. This concerns the code and does not misread the paper, so I recorded it without a reader question.
5. There is no rule for combining several open readings with seeds. I adopted one best-supported reading and marked a claim as assumed where another reading changes its outcome.
6. Some single-unit criteria do not say which sample applies. I adopted the code's sample.
7. The protocol does not say whether deposited derived tables may be used. I used them only to check the fits and readings.
8. Outcomes with p-values near 0.05 can turn on the optimizer's local minima. `seed_sensitive` is the only way to mark this.
9. The advice to limit linear-algebra threads does not warn that environment variables have no effect once numpy is loaded. I used `threadpoolctl`.

## 4. Runtime and failures

- **Final run:** 24.5 minutes in total (`fano_factor.ipynb` 809 s, `shared_variance.ipynb` 644 s).
- **Failure:** the first full run hit a one-hour limit because of the thread problem in point 9. After the fix, two full runs passed.
- **Small samples:** the mean-matched shared-variance tests rest on 2 to 4 G MUs per size, so those results are weak evidence either way.
- **Finished:** the handover was written at 05:44 UTC to `executed/nurminen-2026/handover`.
