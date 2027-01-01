# Cavanagh et al. (2018) from OpenNeuro ds003490

Tests the findings of [Cavanagh et al. (2018)](https://doi.org/10.1016/j.clinph.2017.11.023) on
[OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0: EEG of
25 people with Parkinson's disease, ON and OFF medication, and 25 controls in an auditory oddball
task. All 35 claims could be tested.

| Claim | Outcome |
|---|---|
| Groups matched in sex, age, education, MMSE, NAART and BDI | Reproduced |
| Target counts within one: ON and CTL 100%, OFF 92% | Partially reproduced (assumption) |
| UPDRS does not differ between ON and OFF | Reproduced |
| Years since diagnosis correlate with levodopa dose | Reproduced |
| Late standard ERP larger in PD, ON and OFF | Partially reproduced |
| Novel ERP larger ON, a trend OFF | Reproduced |
| PD larger at frontal midline sites in every condition | Partially reproduced (assumption) |
| P3a tends to be larger in PD, not significantly | Reproduced |
| A 1 Hz high-pass reverses the P3a trend | Partially reproduced |
| No EEG contrast differs between ON and OFF | Reproduced |
| Controls' novel ERP gets smaller, 400 to 700 ms | Not reproduced |
| ON, the novel ERP gets larger, 700 to 900 ms | Partially reproduced |
| PD change over trials larger than controls' | Not reproduced (assumption) |
| Group difference over frontal midline after a Laplacian | Reproduced |
| OFF, change correlates with years since diagnosis | Not reproduced (assumption); proposed, not agreed: partially reproduced |
| ON, no correlation with years since diagnosis | Reproduced |
| OFF correlation specific to frontal midline | Not reproduced (assumption); proposed, not agreed: partially reproduced |
| No change over trials for standards and targets | Reproduced (assumption); proposed, not agreed: not reproduced |
| Phase consistency to novels at 2 to 4 Hz | Reproduced |
| Controls' phase consistency declines | Reproduced |
| PD phase consistency does not change | Reproduced |
| Decline larger in controls than OFF | Reproduced (assumption) |
| Decline larger in controls than ON, only uncorrected | Reproduced |
| Three PCA factors: P3a, P3b and novelty P3 | Reproduced |
| Change differs in both P3b-like and novelty-P3-like factors | Reproduced (assumption) |
| Highest accuracy 82%, OFF, novel sounds | Reproduced |
| Novel sounds classify best, alike ON and OFF | Partially reproduced |
| Classifier confidence follows years since diagnosis, ON only | Reproduced (assumption) (seed) |
| Thirds classify less well, their difference worst | Reproduced (assumption) |
| Accuracy rises from the first to the last third | Reproduced (assumption) (seed) |
| OFF, confidence and years: correlation grows over thirds | Reproduced (assumption) |
| ON, the same correlation falls over thirds | Partially reproduced (assumption) (seed); proposed, not agreed: reproduced |
| About 30 of 3000 features are enough | Reproduced (assumption) (seed) |
| Delta band holds the most discriminating features | Reproduced (assumption) |
| Midline areas heavily represented | Partially reproduced (assumption) (seed); proposed, not agreed: reproduced |

"Assumption" marks an outcome that rests on a choice the paper leaves open and that other readings
would change; "seed" marks one that is not the same under all five seeds. "Proposed, not agreed" is an
outcome the author proposed after the second verification round and the verifier of the third round did
not agree with. The verified outcome is kept.

The numbers depend on the machine. With the instruction set fixed, runs on one machine repeat digit for
digit, but on another machine the ICA of some recordings can end in another solution, and outcomes close
to a threshold can change. The five proposals came from one such run. The numbers in the notebook and the
record are those of the copy the verifier read in the third round, in which the criteria give the
verified outcomes. The five outcomes remain fragile. Above all, "No change over trials for standards and
targets" is not firmly shown, because the other rule for removing blinks and two restarts of the ICA give
a change in controls.

"Reproduced" for the two claims on the change over novel trials after a Laplacian and in the PCA
factors means that a group difference exists. Its direction is opposite to the paper's words: the
change of the ERP at Fz over the task is lower in PD. ON medication the ERP falls; in controls it
tends to rise, which is not significant by itself (p = 0.146).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: number of trials per condition, sampling and amplitude range, agreement of
age, sex and clinical scores between the dataset's tables, no recording deposited twice, and the
timing of the first negative peak after each kind of sound, which supports the 450 ms delay of the
tones. The attempt record, with the reasons, the assumptions and the questions for the paper's
authors, is [`attempts/cavanagh-2018-01.yaml`](../../attempts/cavanagh-2018-01.yaml).

- `reproduce_cavanagh_2018.ipynb`: the analysis. It takes about 50 minutes on 4 CPUs, more
  than half of it streaming and preprocessing the recordings. It needs a processor with AVX2.
- `oddball.py`: loading a recording, artifact rejection, ICA, filters, ERPs and phase consistency.
- `oddball_stats.py`: cluster permutation tests, surface Laplacian, temporal PCA and the classifier.
  Other notebooks on this dataset can import both.
