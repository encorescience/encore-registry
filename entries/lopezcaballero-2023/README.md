# Lopez-Caballero, Curtis, Coffman & Salisbury (2023) from OpenNeuro ds004837

Tests the findings of [Lopez-Caballero et al. (2023)](https://doi.org/10.1111/ejn.16107) on
[OPENNEURO:ds004837](https://openneuro.org/datasets/ds004837/versions/1.0.2), snapshot 1.0.2: MEG
recordings of an oddball paradigm and T1w images of 26 controls (C), 26 patients with first-episode
schizophrenia spectrum psychosis (FEsz) and 8 with affective psychosis (FEAff).

| Claim | Outcome |
|---|---|
| Patients and controls do not differ in age, gender, parental socioeconomic status or premorbid IQ (WASI Vocabulary), in the full sample and in the matched subsample. | Reproduced |
| Patients have lower socioeconomic status, WASI Matrix Reasoning scores and overall cognitive ability (MCCB) than controls. | Reproduced |
| The chlorpromazine-equivalent dose does not correlate with any neuroimaging measure in any condition. | Reproduced |
| Both controls and FEsz patients show sizable MMN fields to pitch and to duration deviants, with low activity before the stimulus. | Reproduced |
| pMMN peaks at about 110 ms and dMMN at about 160 ms after sound onset, the 50 ms shift expected from the later onset of duration deviance. | Reproduced |
| pMMN and dMMN sources lie mainly in bilateral auditory cortex in both groups, strongest in its core, belt and parabelt areas (A1, MBelt, LBelt, PBelt). | Partially reproduced |
| The location of the MMN sources does not differ between the groups or between pitch and duration deviants. | Not reproduced |
| No MMN generator is seen in the inferior frontal gyri. | Reproduced |
| Among the four auditory parcels, A1 has the largest MMN source activity. | Reproduced |
| A1 source waveforms show clear MMN peaks to pitch and to duration deviants at the expected latencies, in both hemispheres. | Reproduced |
| Mean MMN source activity in A1 is 0.27 to 0.33 for pMMN in both groups; for dMMN it is 0.30 (left) and 0.46 (right) in FEsz against 0.47 and 0.51 in controls. | Not reproduced |
| Mean MMN source activity in the belt and parabelt parcels ranges from 0.20 to 0.51, and is lower in FEsz than in controls or equal to it in each parcel, hemisphere and deviant. | Not reproduced |
| pMMN source activity in A1 does not differ significantly between FEsz and controls over both hemispheres, though the reduction approaches significance. | Reproduced |
| pMMN values in A1 do not differ between FEsz and controls in the left or the right hemisphere. | Reproduced |
| dMMN source activity in A1 is reduced in FEsz relative to controls over both hemispheres. | Reproduced |
| The dMMN reduction in A1 does not depend on hemisphere (no hemisphere by group interaction). | Reproduced |
| dMMN in left A1 is reduced in FEsz relative to controls, with a moderate effect size (d = 0.61). | Reproduced |
| dMMN in right A1 does not differ between FEsz and controls. | Reproduced |
| pMMN source activity in MBelt, LBelt and PBelt does not differ between FEsz and controls. | Reproduced |
| dMMN source activity in MBelt, LBelt and PBelt does not differ significantly between FEsz and controls, though the reductions approach significance. | Not reproduced |
| First-episode patients with affective psychosis have A1 MMN values close to those of controls, with small effect sizes for pMMN (left 0.13, right 0.29) and negligible ones for dMMN (left 0.01, right 0.11). | Partially reproduced |
| FEsz patients have smaller A1 MMN values than both affective psychosis patients and controls, in both hemispheres and for both deviants; the effect sizes against affective patients are 0.57 (left) and 0.84 (right) for pMMN, 0.76 (left) and 0.27 (right) for dMMN. | Partially reproduced |
| In the full sample, pMMN in A1 does not differ significantly between all first-episode patients and controls, overall or in either hemisphere, though the overall reduction approaches significance. | Reproduced |
| In the full sample, dMMN in A1 is reduced in first-episode patients relative to controls. | Not reproduced |
| In the full sample, dMMN in left A1 is reduced in first-episode patients (d = 0.53). | Not reproduced |
| In the full sample, dMMN in right A1 does not differ between first-episode patients and controls. | Reproduced |
| The effect size of the left A1 dMMN reduction in FEsz (d = 0.61) is larger than the one reported by a meta-analysis of scalp dMMN (d = 0.47). | Reproduced |
| For most FEsz patients the dMMN amplitude overlaps with that of controls, so that its effect size may be insufficient for clinical use as a diagnostic biomarker. | Reproduced |
| Grey matter volumes of A1, MBelt, LBelt and PBelt do not differ between FEsz patients and controls after correction for multiple comparisons. | Blocked: data missing |
| Grey matter volumes of A1, MBelt, LBelt and PBelt do not differ between all first-episode patients and controls after correction for multiple comparisons. | Blocked: data missing |
| dMMN source activity in A1 does not correlate with grey matter volume in A1. | Blocked: data missing |
| dMMN in right A1 correlates negatively with the duration of illness in FEsz and in FEP patients, so that longer illness goes with smaller MMN (uncorrected). | Partially reproduced |
| The correlation of right A1 dMMN with duration of illness does not survive correction for multiple comparisons. | Reproduced |
| Apart from duration of illness, dMMN in A1 does not correlate with most clinical measures. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The dataset has no cortical surfaces or parcels, so a template cortex with the HCP-MMP labels is warped
into each T1. The paper leaves several choices of the source analysis open. One reading is adopted
as an assumption, and every claim is also shown under the others. Three outcomes depend on that choice:
the absence of a pitch MMN difference in A1 (not reproduced with magnetometers alone), the left A1
duration MMN reduction (reproduced under one reading of four) and the belt means of Table 3 (partially
reproduced with magnetometers alone). The choice was not blind, as group results of an earlier version
had been seen. No outcome changes under five random seeds of the image registration.

The results on duration MMN also depend on ten participants, seven of them FEsz, in whom an eye or heart
artefact may be incompletely removed. Without them five outcomes would change: the A1 reduction, the left
A1 reduction, its comparison with the scalp meta-analysis and the correlation with duration of illness
would be not reproduced, and the absence of a difference in the belt parcels would be reproduced. That
selection was made after the results were known, so it decides no outcome.

The source values depend slightly on the processor, as its linear algebra routines round differently and the
fit of the head positions then ends at slightly different places. The notebooks fix these routines
(`OPENBLAS_CORETYPE`), and the main one shows the size of the effect in four participants.

Checks made on the data: participants and group means against Table 2, tone counts, trigger codes and
intervals, sampling rates, the join between split recordings, MEG dates against the recordings, the
range of every clinical score used, clinical means against Table 2, PANSS scores against their items,
sensors, removal of eye and heart artefacts, head movement, and coregistration and registration with
overlays on three T1 images. The attempt record, with
the reasons and the differences from the paper's method, is
[`attempts/lopezcaballero-2023-01.yaml`](../../attempts/lopezcaballero-2023-01.yaml).

- `reproduce_lopezcaballero_2023.ipynb`: the analysis. It took 59 minutes on four cores, nearly
  all of it streaming and processing 128 GB of recordings.
- `registration_seeds_1.ipynb` and `registration_seeds_2.ipynb`: every claim on source values under four more
  random seeds of the image registration, two in each. Each took 65 minutes, as it reads the
  recordings again. That is over the hour the protocol aims for and within the eighty minutes it allows a
  re-run. All three take longer when the archive or the machine is slow.
- `mmn_io.py`: reads the recordings and images as streams. `mmn_anat.py`: head and cortex models.
  `mmn_meg.py`: averages, forward model and dSPM. `mmn_run.py`: one participant from start to end.
  `mmn_stats.py`: the paper's tests. `mmn_judge.py`: the criteria of the claims file, applied to any
  reading or seed.
