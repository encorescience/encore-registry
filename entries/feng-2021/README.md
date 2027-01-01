# Feng et al. (2021) from OpenNeuro ds003764

Tests the findings of [Feng et al. (2021)](https://doi.org/10.1016/j.neuroimage.2021.118565) on
[ds003764](https://openneuro.org/datasets/ds003764/versions/1.0.5), version 1.0.5: fMRI and behaviour of 60 adults who learned
four sound categories in six training blocks, 30 with an information-integration (II) and 30 with a rule-based (RB) structure.

| Claim | Outcome |
|---|---|
| Categorization accuracy rises from the first to the last training block in both groups (II learners 0.31 to 0.46, RB learners 0.28 to 0.45) | Reproduced |
| Accuracy depends on the training block in a linear mixed-effects analysis of both groups | Reproduced |
| Accuracy does not differ between II and RB learners, and the change over blocks does not differ between the groups | Reproduced |
| Response time increases over training blocks in general (1146 ms in block 1, 1200 ms in block 6) | Not reproduced |
| RB learners respond more slowly than II learners (1219 ms against 1155 ms) | Reproduced |
| The change of response time over blocks does not differ between the groups | Reproduced |
| The learners' response confusion patterns become more similar to the perceptual distances between the sounds over training, in both groups | Reproduced |
| The behavioural similarity to the perceptual distances does not differ between the groups, nor does its change over blocks | Reproduced |
| The perceptual dissimilarity matrices of the II and RB structures are correlated almost at the ceiling (r = 0.97) | Reproduced |
| II learners use information-integration strategies more than rule-based or random strategies | Partially reproduced (assumption) |
| RB learners use rule-based strategies more than information-integration or random strategies | Partially reproduced (assumption) |
| The groups differ in the strategies they use. II learners use II strategies, relative to RB and to random strategies, more than RB learners do, while the RB against random ratio does not differ significantly | Partially reproduced (assumption) |
| Few scans are outliers in intensity or head motion (1.75% overall, 1.93% in II and 1.57% in RB learners), and the groups do not differ | Partially reproduced |
| Feedback, compared with baseline, activates bilateral IFG/MFG and IPL, the insula, the left MTG and occipital cortex | Reproduced (assumption) |
| No region differs between the groups in overall feedback activation | Reproduced |
| Correct feedback activates the bilateral putamen and head of the caudate more than incorrect feedback in both groups | Reproduced |
| No region differs between the groups in the correct minus incorrect feedback contrast | Reproduced |
| The change of feedback activation over blocks differs between the groups in a corticostriatal network of frontal, parietal, occipital and striatal regions | Partially reproduced (assumption) |
| Feedback activation in the bilateral STG, IPL and PreCG decreases over training blocks in both groups | Partially reproduced (assumption) |
| The change of feedback activation over blocks differs between the groups in the caudate, putamen, IFG, IPL and PreCG | Partially reproduced (assumption) |
| No ROI shows a main effect of group in feedback activation | Reproduced (assumption) |
| Feedback activation in frontoparietal and striatal regions increases over blocks in RB learners and decreases or stays stable in II learners | Reproduced |
| In II learners sound categorization activates bilateral IFG, insula, PreCG and PostCG, IPL, auditory cortex and striatum | Reproduced |
| In II learners sound categorization activation decreases over training in a dorsal auditory pathway | Reproduced (assumption) |
| In RB learners sound categorization activates a network like that of II learners, and the decrease over training is limited to dorsal medial prefrontal cortex, SMG and middle temporal regions | Partially reproduced (assumption) |
| Sound categorization activation shows no main effect of group and no group-by-block interaction in any region | Not reproduced |
| The neural representation of perceptual category distance changes over blocks, across groups, in bilateral frontoparietal regions, the SMA and the PCC | Not reproduced |
| The left dorsal PreCG and left anterior IPL represent perceptual category distance more robustly in II than in RB learners across blocks | Reproduced |
| The change of neural representation over blocks differs between the groups in the left STG and the left triangular IFG | Not reproduced |
| In the left STG and left triangular IFG the representation increases over training in II learners and decreases in RB learners | Partially reproduced (assumption) |
| Representations in the left STG and left IFG emerge faster (steeper slope over block pairs) in II than in RB learners | Not reproduced |
| In II learners stronger neural representations in the left STG and left triangular IFG go with higher accuracy in the middle and late blocks | Partially reproduced (assumption) |
| The correlation between neural representation and accuracy in II learners grows over training | Reproduced (assumption) |
| In RB learners the neural representations in the left STG and left triangular IFG are not correlated with accuracy | Not reproduced (assumption) |
| In II learners the neural representation of perceptual category distance increases over training, like the learning curve, in a fronto-temporoparietal network | Not reproduced (assumption) |
| In II learners no region shows a decreasing or an inverted-U pattern of neural representation | Reproduced |
| In RB learners the neural representation of perceptual category distance decreases over training in the bilateral STG and the left middle occipital cortex | Not reproduced |
| In RB learners the representation peaks in the middle of training in right PreCG, right IPL/SPL, right ACC, right precuneus and right hippocampus and parahippocampus | Not reproduced |
| In RB learners the neural representation of perceptual category distance increases over training in the SMA, right dorsal PreCG and right IPL | Not reproduced |

"Assumption" marks an outcome that rests on a choice the paper leaves open. For the growth of the correlation in II learners,
reproduced means that the direction matches: the growth is not statistically established, and in the left IFG it depends on the reading. A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The behaviour gives the paper's accuracy statistics exactly. The activation maps agree in the main. Of the
similarity analysis, the group difference in the left precentral and parietal cortex is found, and the changes over training
mostly do not survive the cluster correction. The deposited similarity maps use cluster extents that 23 to 79% of null datasets reach here in the
tests of blocks, interaction and patterns, and 99% in the test of the group effect.
Coverage of the group mask explains a few of the missing regions; in most the effect is weak.
A wider mask, which fills missing participants with their group's mean, is shown as a variant; counting only those with data changes no outcome.
The reasons and the differences from the paper's method are in
[`attempts/feng-2021-01.yaml`](../../attempts/feng-2021-01.yaml).

Checks of the data that passed. All 420 images are present and none is deposited twice. The events files agree with the
behaviour table, each block holds every sound once, accuracy follows from response and category, the sound parameters follow from
the authors' generator, and the images and events share a clock. The normalized images overlap the template evenly over participants and groups.

Two runs on one machine give the same numbers. A run on another processor can move late digits; between the last two runs no outcome changed.

- `reproduce_feng_2021.ipynb`: the analysis, from the raw images. It takes about 20 minutes on four CPUs and up to 2 GB per process.
- `ds003764.py`: streaming the pinned snapshot, the events, the sounds, the atlas and the template.
- `behaviour.py`: the mixed model, the perceptual distances and the strategy models.
- `imaging.py`: realignment to single-trial maps and the searchlight, compiled with numba.
- `groupstats.py`: factorial models, cluster correction by random-field theory, its check by permutation, and the region rule.
