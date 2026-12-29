# Ribeiro & Castelo-Branco (2022) from OpenNeuro ds003690

Tests the findings of [Ribeiro and Castelo-Branco (2022)](https://doi.org/10.7554/elife.75722) on
[ds003690](https://openneuro.org/datasets/ds003690/versions/1.0.0), version 1.0.0, which holds the raw EEG and pupil
recordings of 36 young and 39 older adults. All 75 claims are tested: 52 are recorded as reproduced, 18 as partially
reproduced and 5 as not reproduced. For two of the reproduced ones the present run gives partially reproduced. That change is
proposed and waits for another round of verification; with it the counts are 50, 20 and 5.

| Claim | Outcome |
|---|---|
| Older participants were on average slower to respond to the go stimulus, but the group difference in median reaction time was not significant. | Reproduced |
| Reaction time variability (within-subject SD across trials) was higher in the older group. | Reproduced |
| The coefficient of variation of reaction time (SD over mean) did not differ significantly between the groups. | Reproduced |
| The total number of errors was low, with a median of 2 in the young and 4 in the older group out of 120 trials. | Reproduced |
| The number of responses to the no-go stimulus did not differ between groups, with a median of one per participant and 64% of young and 66% of older participants responding at least once. | Reproduced |
| Missed go trials were more frequent in the older group, 38% of whom missed at least one trial against 22% of the young. | Partially reproduced |
| Responses to the cue were more frequent in the older group, 36% of whom made at least one against 14% of the young. | Reproduced |
| The number of trials included in the evoked response analyses did not differ between groups, with means of 72 (young) and 71 (older) for the EEG and 66 and 62 for the pupil. | Partially reproduced, on an assumption |
| The cue elicited a frontocentral negative potential (the CNV) in both groups, strongest at FCz. | Reproduced |
| CNV amplitude at FCz did not differ significantly between groups after correction across channels. | Reproduced |
| The CNV was on average stronger (more negative) in the older group, with significant group differences that were largest in left central electrodes. | Partially reproduced, on an assumption |
| Trial-by-trial variability of the CNV amplitude at FCz was lower in the older group. | Reproduced |
| The group difference in CNV variability was largest in parieto-occipital electrodes, a different distribution from that of the CNV amplitude. | Reproduced, on an assumption |
| Single-trial CNV amplitude correlated with reaction time in a left frontocentral cluster of electrodes that includes C5, over all participants. | Reproduced, on an assumption; a change to partially reproduced is proposed |
| The correlation between CNV amplitude and reaction time was on average closer to zero in the young group but did not differ significantly between groups. | Reproduced |
| At C5, fast responses went with more negative CNV amplitudes in both groups. | Reproduced |
| The cue elicited a pupil dilation response that peaked around 3 s after cue onset. | Not reproduced |
| The amplitude of the pupil dilation response did not differ significantly between groups. | Reproduced |
| Trial-by-trial variability of the pupil dilation response was lower in the older group. | Reproduced |
| Without adjustment, single-trial pupil dilation amplitude did not correlate with reaction time, and the coefficients did not differ between groups. | Reproduced |
| The spectral exponent of the EEG before the cue was lower in the older group (a flatter spectrum). | Reproduced |
| The aperiodic offset of the EEG spectrum before the cue was lower in the older group (less power at low frequencies). | Reproduced |
| Alpha power before the cue was lower in the older group, mainly in occipital channels. | Reproduced, on an assumption |
| Beta power before the cue was higher in the older group in frontal and central channels. | Reproduced |
| The FOOOF fits of the EEG spectra were good in both groups (mean R2 of 0.99 and 0.97) but significantly worse in the older group in most electrodes. | Partially reproduced |
| Participants with lower R2 of the EEG fits had lower exponents and offsets, in both groups. | Reproduced |
| The spectral exponent of the ongoing pupil signal in the passive run was lower in the older group. | Reproduced |
| The aperiodic offset of the ongoing pupil signal in the passive run was lower in the older group. | Reproduced |
| The spectrum of the ongoing pupil signal followed a 1/f distribution, with no obvious peaks. | Reproduced |
| The FOOOF fits of the pupil spectra were equally good in both groups (mean R2 of 0.99 and 0.98). | Partially reproduced |
| The R of the pupil fits correlated with the offset but not with the exponent. | Not reproduced |
| Participants with a higher exponent and offset of the EEG spectrum at FCz had higher CNV variability. | Partially reproduced, on an assumption |
| The association of CNV variability with the spectral exponent and offset was also seen in EEG channels other than FCz, including those where CNV amplitude correlated with reaction time. | Partially reproduced, on an assumption |
| Alpha power correlated positively with CNV variability only in the young group and in posterior channels. | Reproduced, on an assumption |
| Beta power was not associated with CNV variability. | Reproduced, on an assumption |
| Participants with a higher exponent and offset of the ongoing pupil spectrum had higher variability of the pupil dilation response. | Reproduced |
| CNV variability correlated most strongly with EEG power at the lowest frequencies, in both the aperiodic fit and the raw spectrum, with the maximum at 1 Hz, the lowest frequency analysed. | Partially reproduced, on an assumption |
| The variability of the pupil dilation response correlated most strongly with raw pupil power around 0.44 Hz, less so at lower frequencies, and also correlated with the aperiodic fit. | Reproduced |
| Adjusting CNV variability at FCz for the spectral exponent, offset or slow power markedly reduced the group difference, shown by adjustment x group interactions. | Reproduced |
| After adjusting for exponent, offset or slow power, CNV variability at FCz no longer differed between groups. | Partially reproduced, on an assumption |
| Over all channels, a group difference in CNV variability remained after adjusting for the exponent only in PO8 and CB2, and in no channel after adjusting for offset or slow power. | Partially reproduced, on an assumption |
| Adjusting pupil dilation variability for the exponent, offset or slow power of the ongoing pupil signal reduced the group difference, shown by adjustment x group interactions. | Reproduced |
| After adjusting for the power of slow pupil fluctuations, pupil dilation variability no longer differed between groups. | Reproduced |
| After adjusting for the exponent or the offset, pupil dilation variability was still lower in the older group. | Partially reproduced |
| The amplitude of the evoked EEG and pupil responses depended on the phase of the slow ongoing fluctuation at cue onset, as expected if response and ongoing signal add up, being more positive when the ongoing signal is rising and more negative when it is falling. | Reproduced |
| Models with time-on-task, alpha power, run and the slow ongoing fluctuation at cue onset explained most of the trial-by-trial variance of the evoked responses, with mean R2 of 67% (EEG young), 63% (EEG older), 73% (pupil young) and 67% (pupil older). | Reproduced |
| Without the r sin(theta) predictor, which carries the phase, the models explained much less variance, with mean R2 of 27%, 28%, 40% and 37%. | Reproduced, on an assumption |
| The full models explained more variance in the young than in the older group, for both signals. | Partially reproduced, on an assumption |
| The CNV became less negative with time-on-task. | Not reproduced, on an assumption |
| The effect of time-on-task on the CNV was stronger in the young than in the older group. | Reproduced |
| The CNV amplitude depended strongly and negatively on both the cosine and the sine terms of the slow EEG fluctuation at cue onset. | Reproduced |
| The CNV amplitude did not depend on run or on alpha power before the cue. | Reproduced |
| Apart from time-on-task, the coefficients of the EEG models did not differ between groups. | Partially reproduced, on an assumption |
| The pupil dilation amplitude depended strongly and negatively on both the cosine and the sine terms of the slow pupil fluctuation at cue onset. | Reproduced |
| Run, time-on-task and alpha power did not contribute to the pupil dilation amplitude. | Partially reproduced, on an assumption |
| None of the coefficients of the pupil models differed between groups. | Reproduced, on an assumption |
| After regressing out the slow fluctuation, CNV amplitude correlated with reaction time in more electrodes than before, including frontal electrodes where no correlation was seen without the adjustment. | Reproduced, on an assumption |
| The correlation of CNV amplitude with reaction time was slightly more positive with the adjustment than without it, significantly so in three channels (F4, C1 and C4). | Reproduced, on an assumption; a change to partially reproduced is proposed |
| After regressing out the slow pupil fluctuation, larger pupil dilation responses went with faster reaction times. | Reproduced |
| The correlation of pupil dilation amplitude with reaction time was significantly more negative with the adjustment than without it. | Reproduced |
| After regressing out the slow fluctuation at cue onset, CNV variability was still lower in the older group. | Reproduced, on an assumption |
| After regressing out the slow fluctuation at cue onset, the variability of the pupil dilation response was still lower in the older group. | Reproduced |
| Single-trial CNV and pupil dilation amplitudes were significantly correlated, most strongly in posterior channels. | Partially reproduced, on an assumption |
| The CNV and pupil correlation was strongest for the pupil window 500 ms after the CNV window and stronger after adjustment; the effect of window was stronger in the older group and the effect of adjustment stronger for the later windows. | Partially reproduced, on an assumption |
| The mean CNV and pupil correlation showed no effect of group, no group x adjustment and no three-way interaction. | Reproduced |
| Models of single-trial reaction time explained on average 2% (young) and 2% (older) of the variance with the adjusted pupil response, 2% and 4% with the adjusted CNV, and 4% and 7% with both. | Partially reproduced, on an assumption |
| The model with both CNV and pupil responses explained more reaction time variance than either alone, so each contributes independently. | Reproduced |
| The reaction time variance explained by the pupil only and the CNV only models did not differ, and there was no group x model interaction. | Reproduced, on an assumption |
| The evoked responses explained more reaction time variance in the older than in the young group. | Not reproduced, on an assumption |
| The sine term of the slow EEG fluctuation at cue onset predicted reaction time in two left temporal channels (FT7 and T7), with negative coefficients, so faster responses came in the descending phase. | Not reproduced, on an assumption |
| The cosine term of the slow EEG fluctuation did not predict reaction time in any channel, and neither term differed between groups. | Reproduced |
| Larger pupils at cue onset (the cosine term of the slow pupil fluctuation) went with faster responses. | Reproduced |
| The association of pupil size at cue onset with reaction time held when time-on-task was controlled for. | Reproduced |
| The sine term of the slow pupil fluctuation did not predict reaction time, and neither term differed between groups. | Reproduced |
| In the simple RT task, unlike the go/no-go task, pupil dilation amplitude correlated with reaction time even without the adjustment, and the correlation was significantly stronger after it. | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The authors rejected independent components, EEG periods and pupil epochs by eye and published neither rule nor lists. Here
rules do this. Every EEG result is shown with all nonbrain or only ocular components removed, and with an artefact limit of 200 uV (the
main analysis), 100 uV or none. The pupil's blinks are corrected with a copy of the paper's stublinks.m, and a second blink rule is a variant.
The independent components of a recording are not unique: a second fit changes 11 of the 47 outcomes that use the EEG, all near a limit, and
the notebook shows which. `agingcue.py` fixes the processor instructions so that a new run repeats the first fit.
"On an assumption" marks the outcomes that depend on such a choice. The attempt record, with the
reasons, is [`attempts/ribeiro-2022-01.yaml`](../../attempts/ribeiro-2022-01.yaml).

- `reproduce_ribeiro_2022.ipynb`: the analysis. It takes about 40 minutes, nearly all of it streaming and preprocessing
  23 GB of recordings in four processes.
- `agingcue.py`: reads the recordings and repeats the preprocessing. Other notebooks on this dataset can import it.
- `measures.py`: the measures of each participant, and the driver for all participants.
- `cuestats.py`: the permutation tests, the skipped correlation and the mixed ANOVA.
