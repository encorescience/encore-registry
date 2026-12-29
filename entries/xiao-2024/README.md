# Xiao, Sharma, Kreiman & Livingstone (2024) from DANDI:000628

Tests the claims of [Xiao et al. (2024)](https://doi.org/10.1038/s41593-024-01631-5) on
[DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912): 679 sessions in which 13 macaques freely
viewed natural images while multi-unit activity was recorded along the ventral visual pathway.

| Claim | Outcome |
|---|---|
| Sessions and units match the code's tables (`code-db-link`) | Reproduced |
| 679 sessions, 883 h, 13 monkeys, 4.6 million fixations (`dataset-scale`) | Reproduced |
| Monkeys per area (`areas-per-monkey`) | Partially reproduced |
| 1.5-s presentations and 16 x 16 dva images (`presentation-design`) | Reproduced |
| Fixation and saccade durations, saccade size (`fig1cde-eye-movements`) | Reproduced |
| Rates rise with the image and return to baseline (`fig1g-fr-follows-presentation`) | Partially reproduced |
| 2,683 of 6,312 neurons are face neurons (`fig2b-face-neurons`) | Partially reproduced |
| FSI correlates between zeroth and nonzeroth fixations (`fig2b-fsi-correlated`) | Reproduced |
| Few neurons differ in FSI between them (`fig2b-few-fsi-differ`) | Partially reproduced |
| Face-neuron responses follow fixations, from before onset (`fig2e-face-responses-follow-fixation`) | Reproduced |
| Lower responses after face-to-face saccades (`fig2e-face-adaptation`) | Reproduced |
| Prefixation differences persist for large saccades (`ed1-large-saccades`) | Reproduced |
| 40.7% of neurons are visually selective (`fig3b-visually-selective`) | Reproduced |
| Return fixations beat same-image pairs in 95.7%, significantly in 60.7% (`fig3c-gaze-specific`) | Reproduced |
| Example neuron (`fig3e-example-neuron`) | Reproduced |
| Gaze specificity in every area (`fig3h-gaze-specific-dynamics`) | Reproduced |
| The same within and between presentations (`ed2a-within-between`) | Reproduced |
| Zeroth against nonzeroth self-consistency (`ed2bc-zeroth-vs-nonzeroth`) | Partially reproduced |
| Precision down to 0.25 dva (`fig4a-spatial-precision`) | Partially reproduced |
| Return, same-image and distant pairs stay different (`fig4c-no-integration`) | Partially reproduced |
| Latencies and fractions of negative latencies (`fig5ab-latency`) | Partially reproduced |
| Fixation-onset latencies shorter than image-onset ones (`fig5c-fixation-faster-than-image`) | Partially reproduced |
| No face neurons predict once saccades are matched (`fig5f-no-individual-face-prediction`) | Reproduced |
| No neuron predicts features once saccades are matched (`fig5hi-no-individual-feature-prediction`) | Not reproduced |
| ViT models predict responses (`fig6b-models-predict-free-viewing`) | Blocked: too large |
| Example RF from the model (`fig6d-example-rf`) | Blocked: too large |
| RF 1 and RF 2 around the saccade (`fig6f-rf-follows-saccade`) | Blocked: too large |
| No expansion, limited prediction in V4 (`fig7d-no-expansion-limited-prediction`) | Blocked: too large |
| The same in well-fit neurons (`ed9b-well-fit-prediction`) | Blocked: too large |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Most counts agree closely with the paper. The main differences are these.

- `fig5hi`: a few V2 and V4 neurons (24 of 19,158, in four sessions) are significant 175 to 375 ms before fixation onset under the
  FDR correction of the paper's code. With other seeds, a 10-ms grid or a looser match a few hits also lie 55 to 145 ms before
  onset. No neuron is significant when each time bin is corrected over all neurons. The paper does not say which neurons and bins it
  corrected together.
- `fig2b`, `fig2e`: the paper's Methods take nonface fixations only from images with a face, while its code and the
  claims file take them from any image with outlines. Under the Methods' rule 26.5% of neurons are face neurons
  and the FSI correlation is 0.51, outside the tolerance. A reader is asked which the claims file should use.
- `fig2b`: 7,584 neurons have a valid face selectivity index, against 6,312. In the sessions the paper's code
  analysed there are 6,329. The code chose sessions by image folder, and the dandiset puts all images in one. Five of the
  31 other sessions show only images the code's sessions show too, so why they were left out is not known.
- `fig5c`: 1,772 neurons have both latencies, more than twice the paper's 787, with trials that showed a fixation dot
  left out as in the paper's code.
- `areas-per-monkey`: one more monkey than the paper in CIT and in AIT. The paper's rule for rare monkeys, applied to its
  code's selective units, drops both.
- `fig3c`: the fraction of significant neurons depends on how the test divides its pairs (62.7% with the code's
  rule, 75.5% with equal numbers).

`fig6b` stays blocked, but `03_models.ipynb` tries it on one session per area. Models of nonzeroth fixations predict
above shuffled responses in all six areas and models of zeroth fixations in two, with too few fixations to judge the claim.
Only in CIT is the mean correlation above 0, with its interval, for both.

The fixation times in the dandiset still carry the delay of the eye tracker, 5 to 46 ms, and the files do not say so. In array 1 of monkey Pa the
firing dips 65, 43, 28 and 16 ms after the fixation times in the files with trackers whose delays are 5, 24, 37 and 46 ms. Subtract the delay before
aligning spikes to fixations. The `_behavior` files name the tracker of each session, and the paper's Methods give the delay of each tracker.

The dandiset does not hold the area of each array, the eye-tracker delay, RF estimates or face outlines. They come
from the `db` folder of the paper's code ([willwx/free_viewing](https://github.com/willwx/free_viewing) at commit
8b0c4af). The events that mark fixation dots, and the images, come from the paper's OSF deposit
([sde8m](https://osf.io/sde8m/)). The notebooks also check that all sessions and units match the code's tables, that no session is
deposited twice, that no trial holds several presentations, and that the permutation tests agree with direct
permutation. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/xiao-2024-02.yaml`](../../attempts/xiao-2024-02.yaml).

- `01_claims.ipynb`: every claim, on all sessions. It takes 30 to 50 minutes on 4 CPUs and streams 6.4 GB.
- `02_seeds.ipynb`: the same analysis on every fifteenth session under five seeds, and with the code's time step.
  It also repeats the matched comparison of `fig5hi` on all V2 and V4 sessions.
- `03_models.ipynb`: the reduced test of `fig6b`. It takes 10 to 25 minutes, depending on how fast the machine
  computes the image features.
- `earlier_findings.ipynb`: written by the reconcile step after this attempt was verified. It checks the findings of the
  earlier attempt xiao-2024-01 that this attempt did not report, on the same version. It takes about 3 minutes.
- `freeview.py`: loading a session (presentations, corrected and selected fixations, spike counts), pairs of
  fixations, self-consistency, latencies, permutation tests and FDR. Other notebooks on this dandiset can import it.
- `passes.py`: what is computed for each session.
- `population.py`: summaries over neurons and monkeys.
- `vit.py`: images from OSF, image patches, features of the vision transformer and cross-validated ridge models.
