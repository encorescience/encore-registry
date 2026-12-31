# Al Roumi, Planton, Wang & Dehaene (2023) from ds004483 and ds004482

Tests the MEG, fMRI and behavioural findings of [Al Roumi et al. (2023)](https://doi.org/10.7554/elife.84376) on
the two datasets of the paper, [OPENNEURO:ds004483](https://openneuro.org/datasets/ds004483/versions/1.0.0)
(MEG, 19 participants) and [OPENNEURO:ds004482](https://openneuro.org/datasets/ds004482/versions/1.0.0)
(fMRI, 23 participants), both at version 1.0.0.

| Claim | Outcome |
|---|---|
| fig6a-gfp-habituation | Reproduced |
| fig6a-gfp-standard-no-effect | Reproduced |
| fig6a-gfp-deviant | Reproduced |
| fig6b-regression-habituation | Reproduced |
| fig6b-regression-standard | Reproduced under the claim's seed, and not stable |
| fig6b-regression-deviant | Reproduced under the claim's seed, and not stable |
| fig6b-opposite-sign-deviants | Reproduced |
| fig6s1-gfp-deviant-minus-standard | Reproduced |
| fig6s1-regression-deviant-minus-standard | Reproduced |
| fig6s2-complexity-controlled-habituation | Partially reproduced |
| fig6s2-complexity-controlled-standard | Partially reproduced under the claim's seed, and not stable |
| fig6s2-complexity-controlled-deviant | Reproduced under the claim's seed, and not stable |
| fig6s3-complexity-on-residuals | Partially reproduced under the claim's seed, and not stable |
| fig6s4-transition-regressor-latencies | Reproduced by the criterion, on weak evidence |
| fig7a-decoding-by-sequence | Reproduced under the claim's seed, and not stable |
| fig7a-early-peak-simple-sequences | Reproduced under the claim's seed, and not stable |
| fig7a-decoding-correlates-with-complexity | Reproduced |
| fig7b-habituation-projection | Reproduced |
| fig7b-delay-with-complexity | Partially reproduced. This run meets the letter of the criterion on weak evidence, a proposed change the verifier did not agree with |
| fig8a-individual-deviants | Not reproduced |
| fig8a-alternate-two-peaks | Reproduced |
| fig8a-chunk-number-violations | Not reproduced |
| fig8a-pairsalt-nested-context | Not reproduced under the claim's seed, and not stable |
| fig8a-habituation-deviant-like | Not reproduced |
| fig8b-gat-by-sequence | Reproduced under the claim's seed, and not stable |
| fig8b-gat-repeat-alternate-shape | Partially reproduced under the claim's seed, and not stable |
| behav-detection-above-chance | Reproduced (assumption: count of false alarms) |
| fig2a-dprime-complexity | Reproduced (assumption: count of false alarms) |
| fig2a-rt-complexity | Reproduced |
| behav-false-alarms | Reproduced (assumption: count of false alarms) |
| behav-surprise-and-complexity | Reproduced |
| behav-quadratic-term | Reproduced |
| fig2b-lot-best-model | Reproduced under maximum likelihood |
| fig2b-surprise-improves-fit | Not reproduced |
| fig6b-sources-temporal-precentral | Blocked: data missing |
| fig2c-bracketing-lot, behav-bracketing-surprise | Blocked: data missing |
| fig3a-habituation-positive-network | Reproduced |
| table1-habituation-negative-network | Reproduced |
| fig3s1-standard-trials-network | Reproduced by the criterion only. The paper's "much smaller" network is not reproduced |
| fig4-deviant-negative-network | Partially reproduced |
| fig4-detected-deviants | Partially reproduced |
| fig3a-roi-habituation-linear | Partially reproduced |
| fig3a-roi-habituation-quadratic | Partially reproduced |
| fig3a-roi-deviant-linear | Partially reproduced |
| roi-deviant-quadratic | Not reproduced |
| roi-detected-deviants | Partially reproduced |
| fig3b-time-course | Partially reproduced |
| fig3b-ips-chunk-number | Reproduced, with the left side at the threshold |
| fig5a-overlap-math | Partially reproduced, and not stable |
| 4 fig5b claims | Blocked: no public copy of the region masks found |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

An outcome is the one under the claim's own seed. "Not stable" marks every claim whose outcome differs between the
five seeds, that is with other random starts of the artefact removal (ICA), other permutations or other folds of
the decoder. For fig5a-overlap-math it is another choice of participants that changes the outcome. The fMRI
analysis draws no random numbers. Who is included, and how epochs are rejected, changes some outcomes that are
not marked; the summaries of the two notebooks list them.

Results near a threshold also depend on the processor, as the numerical libraries round differently. Four outcomes
came out differently in the current run than in the one reviewed in the second verification round, which was made on
another processor. A third round reviewed the four changes. It agreed with three, which the table has:
fig6s2-complexity-controlled-standard, fig3s1-standard-trials-network (by the letter of the criterion only) and
fig3b-ips-chunk-number. It did not agree with a change of fig7b-delay-with-complexity to reproduced. The latency
that is significant there is mostly read before the decoder's projection has turned negative, and with a steadier
reading p is 0.051, so the outcome stays partially reproduced. The notebooks now fix the kind of code the libraries
use, which is meant to make later runs agree. That was not checked on another kind of processor.

Checks made on the data: every MEG recording has 736 sounds in its trigger channel with the timing of the
Methods; the labels of the events tables follow the sequences and deviant positions of Figure 1A; decoded
deviants peak near 150 ms after the trigger, so labels and signals are aligned; the response times computed
from the button presses equal those in the fMRI events tables.

Take the sound times of ds004483 from the trigger channel STI008 and not from the events tables, whose
onsets are wrong. In ds004482, 18 image files are cut short in the archive (all of sub-16's anatomy and field
maps among them), and the names of the field maps have the two directions swapped with respect to their JSON files. The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/roumi-2023-01.yaml`](../../attempts/roumi-2023-01.yaml).

- `reproduce_roumi_2023.ipynb`: the MEG and behavioural claims. It takes 58 to 72 minutes with 4 CPUs and 13 GB
  of memory, most of it reading and cleaning the 263 MEG recordings.
- `reproduce_roumi_2023_fmri.ipynb`: the claims about the fMRI images. It takes 24 to 28 minutes with 4 CPUs and
  8 GB of memory, most of it preprocessing the images of 22 participants.
- `abseq.py`: loads the MEG recordings with corrected labels, cleans them, and computes each participant's
  evoked responses, regressions and decoder. Other notebooks on ds004483 can import it.
- `behaviour.py`: scores the deviant detection task of ds004482, and has the complexity metrics and the mixed
  model.
- `group.py`: the cluster tests over the MEG participants.
- `fmri.py`: preprocesses the fMRI recordings of a participant (normalisation, distortion, motion, smoothing) and
  fits the first-level models, in Python only. Other notebooks on ds004482 can import it.
- `fmri_group.py`: the whole-brain tests over participants, the regions of interest and their time courses.
