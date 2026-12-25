# Atanas, Kim et al. (2023) from dandiset 000776

Tests the findings of [Atanas, Kim et al. (2023)](https://doi.org/10.1016/j.cell.2023.07.035) on
[DANDI:000776](https://dandiarchive.org/dandiset/000776/0.241009.1509), which holds 38 of the
paper's 40 NeuroPAL recordings, and on the authors' deposit of processed recordings,
[doi:10.5281/zenodo.8150515](https://doi.org/10.5281/zenodo.8150515), which holds the SWF415 and
GFP recordings that the dandiset lacks.

| Claim | Outcome |
|---|---|
| GFP signals vary far less than GCaMP signals | Reproduced |
| Neurons per animal | Reproduced |
| Active neurons | Reproduced |
| Range of timescales | Partially reproduced |
| An exponential average fits best | Reproduced |
| Removing parts of the model | Partially reproduced |
| Fraction of neurons that encode behavior | Reproduced |
| Encoding neurons per animal | Reproduced |
| GFP control | Partially reproduced |
| Another animal's behavior | Not reproduced |
| Cross-validation | Reproduced |
| Generalization to the other half | Reproduced |
| Neurons that encode nothing are active | Reproduced |
| Decoding from residuals | Partially reproduced |
| Decoding from encoding neurons | Reproduced |
| Velocity is encoded most | Reproduced |
| Several behaviors in one neuron | Reproduced |
| Current and past behavior | Reproduced |
| Long timescales in forward neurons | Not reproduced |
| Decoding past velocity | Reproduced |
| Decoding future behavior | Partially reproduced |
| Decoding past head curvature | Reproduced |
| Rectified velocity tuning | Reproduced |
| Analog and slow neurons | Reproduced |
| Head curvature by direction of movement | Reproduced |
| Feeding tunings | Reproduced |
| Head curvature forward and reverse | Not reproduced |
| Angular velocity | Reproduced |
| A continuum in UMAP space | Reproduced |
| Two graded axes | Not reproduced |
| Number of clusters of traces | Reproduced |
| Variance explained by principal components | Reproduced |
| Neurons as mixtures of components | Not reproduced |
| Encoding changes in SWF415 | Reproduced |
| Simulated neurons without a change | Reproduced |
| Bleaching | Reproduced |
| Kinds of change | Reproduced |
| Change of behavior and of encoding | Partially reproduced |
| Model error at the stimulus | Reproduced |
| Encoding fraction in NeuroPAL animals | Reproduced |
| Behavior of NeuroPAL animals | Reproduced |
| Activity of NeuroPAL animals | Partially reproduced |
| Classes recorded | Reproduced |
| Left and right asymmetry | Partially reproduced |
| Velocity classes | Reproduced |
| SMD and head curvature | Reproduced |
| AIM and AUA | Reproduced |
| Uniformity of reverse neurons | Not reproduced |
| Classes that integrate velocity | Reproduced |
| Dorsal and ventral antagonism | Partially reproduced |
| RME and SAAV | Reproduced |
| SMD and SMB during forward movement | Reproduced |
| RMDD | Partially reproduced |
| Feeding neurons | Not reproduced |
| Signs of feeding neurons | Reproduced |
| Averages around events | Partially reproduced |
| Variability index | Reproduced |
| Labeling confidence | Partially reproduced |
| Generalization across animals | Reproduced |
| Link between recorded classes and the connectomes | Reproduced |
| Correlation of connected classes | Partially reproduced |
| Correlation with inputs and outputs | Partially reproduced |
| Where behaviors are encoded | Partially reproduced |
| Strong encoders and layers | Reproduced |
| Long timescales and layers | Reproduced |
| Variable classes in one community | Reproduced |
| Variable classes are interconnected | Reproduced |
| Encoding changes in NeuroPAL animals | Reproduced |
| Variability within and across animals | Reproduced |
| Connections among changing classes | Not reproduced |
| Cell types | Reproduced |
| Synchronous changes | Reproduced |
| Neurons without a change | Partially reproduced |
| Clusters of classes that change together | Not reproduced |
| Connections within the clusters | Not reproduced |
| Joint change and connections | Not reproduced |
| Immediate response to heat | Partially reproduced |
| Lasting response to heat | Partially reproduced |
| Transient responses | Reproduced |
| Sustained responses | Reproduced |
| Where transient responses lie | Partially reproduced |
| Where sustained responses lie | Reproduced |
| Lasting changes of activity | Reproduced |
| Encoding changes at the stimulus | Partially reproduced |
| Feeding decoders | Reproduced |
| The same neurons change in every animal | Partially reproduced |
| Variability in heat and baseline recordings | Reproduced |
| I2, MI and M1 after the stimulus | Reproduced |
| Activity without feeding | Reproduced |
| MI and M1 in pauses | Reproduced |
| Chemotaxis | Blocked: data missing |
| Tracking error | Blocked: data missing |
| Calibration of the inference | Blocked: not runnable |
| Silencing velocity neurons | Blocked: data missing |
| Stimulating ASG | Blocked: data missing |
| Ablating SAA and SMB | Blocked: data missing |
| Silencing M4 and MC | Blocked: data missing |
| Recovery after heat | Blocked: data missing |
| Survival after heat | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: activity, velocity and head curvature in the files equal the authors'
deposit; activity and behavior share a clock; no recording is deposited twice; the neuron labels
name the same class as the deposit in 3,318 of 3,321 neurons. Pumping is truncated to integers in five files, the heat
stimulus is on another clock than the series, and forwardness, dorsalness and feedingness hold
integers in many files.

The model is the paper's, but the sampler is not. The fits behind each outcome are repeated under five
seeds with chains of the same length, and the outcome is the one under the claim's own seed. The
cross-validation in NeuroPAL animals is run under one seed, because its outcome rests on measures that
do not depend on the fits. Nine outcomes are not the same under all five seeds; the notebooks and the
attempt record name them. UMAP and a few hierarchical fits that do not converge fully give slightly
different numbers on different machines. The attempt record, with
the reasons and the differences from the paper's method, is [`attempts/atanas-2023-01.yaml`](../../attempts/atanas-2023-01.yaml).

- `reproduce_atanas_2023_swf415.ipynb`: the claims on SWF415 and GFP recordings.
- `reproduce_atanas_2023_neuropal.ipynb`: the claims on NeuroPAL recordings.
- `cepnem.py`: the CePNEM model, its sampler and the encoding tests.
- `worms.py`: loading of the recordings, neuron classes, connectome and shared measures.
