# Direito et al. (2021) from OpenNeuro ds004142

Tests the findings of [Direito et al. (2021)](https://doi.org/10.3389/fnhum.2020.578119) on
[ds004142](https://openneuro.org/datasets/ds004142/versions/1.0.1), version 1.0.1, which holds the
localizer and four imagery runs of ten participants who learned to raise the activity of the visual
motion area hMT+/V5 with spoken feedback.

| Claim | Outcome |
|---|---|
| The localizer finds hMT+/V5 on both sides in all ten participants | Reproduced (assumption) |
| Mean feedback threshold 0.52%, from 0.34 to 0.74% | Not reproduced |
| Target region does not differ between two and four directions | Reproduced |
| Modulation weakens from run to run | Partially reproduced |
| 4 of 10 participants modulate the target region | Reproduced (assumption) |
| The response rises, peaks and falls to a plateau | Partially reproduced |
| The peak is higher for four directions | Reproduced (assumption) |
| The threshold is unrelated to modulation | Not reproduced (assumption, depends on the seed) |
| 15 clusters differ between the imagery conditions | Partially reproduced (assumption, depends on the seed) |
| Ventral striatum, putamen and anterior insula are among them | Reproduced (assumption) |
| Both putamina are active during motion imagery | Reproduced |
| Both putamina respond more to four directions | Reproduced |
| The same, less evident, in both anterior insulae | Partially reproduced (assumption) |
| Posterior cingulate and middle temporal gyrus are deactivated | Reproduced |
| Striatum and insula respond more to positive feedback | Reproduced |
| Cue betas are higher for positive feedback in six regions | Partially reproduced (assumption) |
| The ventral striatum tells positive from negative feedback | Reproduced (assumption, depends on sub-04) |
| Volume of the target masks; debriefing reports | Blocked: data missing |
| Weaker modulation than in Sousa et al. (2016) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

"Assumption" marks an outcome that rests on a choice the paper leaves open. The notebook shows the
result under every reading. The paper's software (BrainVoyager) cannot run here, so its steps are
rebuilt in Python and ANTs, and the hand-drawn target regions are rebuilt around each localizer
peak.

Some outcomes are close to a limit. The notebook shows each claim with sub-04 (who moves up to 18 mm) and
sub-06 (truncated runs) left out, which changes six of them. Positive and negative cues are compared
as in the paper, but the signal differs before the cue, because the cue was chosen from it. With that
difference taken away, positive cues no longer give the stronger response.

Checks made on the data: participants' sex and ages against the paper, blocks and cue times in every
run, duplicated images, auditory responses to the cue times in the runs with and without feedback,
and the logged valence against the target region's signal. Problems found: all five functional files
of sub-06 are cut short, the target regions and thresholds are absent, and the condition labels are
not described (`two_directions` is the paper's four directions). The attempt record, with the reasons
and the differences from the paper's method, is
[`attempts/direito-2021-01.yaml`](../../attempts/direito-2021-01.yaml).

- `reproduce_direito_2021.ipynb`: the analysis. It takes about 25 minutes: 10 to stream and
  preprocess the images, and most of the rest to repeat the alignment under five seeds. Its first cell
  fixes the numerical kernels, as the alignment amplifies rounding differences between processors.
- `nfmt.py`: loading the files, preprocessing, run models, target and network regions, and the group
  map. Other notebooks on this dataset can import it.
