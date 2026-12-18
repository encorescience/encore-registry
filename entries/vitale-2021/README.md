# Vitale et al. (2021) from EBRAINS dataset YJFW-HPY

Tests the findings of [Vitale et al. (2021)](https://doi.org/10.3389/fnagi.2021.668948) that can be
tested on [EBRAINS 10.25493/YJFW-HPY](https://doi.org/10.25493/YJFW-HPY) (v1), which holds 73
current-clamp recordings of CA1 pyramidal neurons from APPPS1 and wild-type mice at 3-4 and 9-10
months. The 1-month recordings, the resting potentials and holding currents, and the biochemistry
are not in it.

| Claim | Outcome |
|---|---|
| Time constant faster in AD at 4 months (-50 pA) | Reproduced |
| Time constant faster in AD at 10 months, all currents | Partially reproduced |
| Time constant about 20% faster with stronger hyperpolarization | Reproduced (4 groups) |
| Sag present and growing with the step | Reproduced (4 groups) |
| Sag unchanged at 1 and 4 months | Not reproduced (4 months) |
| Sag smaller in AD at 10 months (-200 and -50 pA) | Partially reproduced |
| I_h model fit, AD-10m against WT-10m | Not reproduced |
| First AP narrower in AD at 4 months | Reproduced |
| First AP narrower in AD at 10 months | Partially reproduced (rests on an assumption) |
| AP narrowing of 10 to 15% | Reproduced (rests on an assumption) |
| dV/dt of the first AP unchanged | Reproduced (4 and 10 months) |
| Spike count normal at 4 months | Reproduced |
| Spike count higher in AD at 10 months | Not reproduced |
| Instantaneous frequency normal at 4 months | Reproduced |
| Instantaneous frequency lower in AD at 10 months | Not reproduced |
| First-ISI frequency higher in AD at 10 months | Reproduced |
| Other features mostly unchanged | Reproduced (4 and 10 months) |
| Genotype classification about 75% per age | Partially reproduced |
| Biochemistry, input resistance, RMP, 1-month findings, pooled and age classification (11 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The experimental traces the authors deposited with their model in
[ModelDB 266848](https://github.com/ModelDBRepository/266848) are recordings of this dataset shifted
by exactly -15 mV, and the paper's voltage features lie 15 mV below the files. The paper does not
state this shift; features are extracted here on the shifted traces, with the unshifted ones as a
variant. The dataset holds six more recordings than the paper analysed, and all are used. Which six
the paper left out is not known; leaving out every possible set of that size changes the 10-month
outcomes of the time constant, the sag and the AP width on half of the sets or more. The 4-month
outcomes of the time constant, the AP width and the spike count stay the same on every set, and
the 4-month sag outcome on 1694 of 1768.

Checks made on the data: counts of files, mice and investigators per group against the Methods; the
protocol, sampling rate, units, step currents and timing in every file; the pre-step baseline
against the -65 mV holding potential; duplicates across all pairs of files (none); the response at
the step onset read from each file's command waveform; the voltage offset against Table S2 and the
ModelDB traces; each file's mouse, genotype and age against the dataset's Knowledge Graph record; the
NEURON model's morphology and settings against the ModelDB files and a run of the unmodified
Figure3D.hoc.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/vitale-2021-01.yaml`](../../attempts/vitale-2021-01.yaml).
