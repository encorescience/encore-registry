# Hubscher et al. (2026) from SPARC dataset 691

Tests the findings of [Hubscher et al. (2026)](https://doi.org/10.1177/2689288x261447881) on
[SPARC 691](https://doi.org/10.26275/j4ga-dvrv), version 1, which holds the LabChart blood pressure
recordings, the Laborie bladder pressure exports and the scanned questionnaires of 56 people with
spinal cord injury.

| Claim | Outcome |
|---|---|
| Example participant, rise of 60 (bladder filling, CMG) and 50 mmHg (anorectal manometry, ARM) | Partially reproduced |
| 90.9% rise above 20 mmHg in CMG; mean 45 mmHg (two claims) | Reproduced |
| 85.4% rise above 20 mmHg in ARM; mean 37 mmHg (two claims) | Reproduced |
| Participants injured below T6 are among them | Reproduced |
| Symptoms in 43.6% during CMG | Reproduced |
| Symptoms in 23.6% during ARM | Not reproduced |
| More than half without symptoms | Reproduced |
| 28.6% without symptoms above 60 mmHg | Not reproduced |
| More symptoms on the questionnaires than in the tests (two claims) | Partially reproduced |
| Reasons for stopping the fill | Blocked: data missing |
| CMG and ARM comparable, higher in CMG | Partially reproduced |
| Rise in pressure and fall in heart rate correlate in CMG; not in ARM (two claims) | Reproduced |
| No difference by sex | Partially reproduced |
| No difference by AIS grade | Reproduced |
| No difference by level apart from heart rate in CMG | Partially reproduced |
| Heart rate change differs at T6 and below from each other level | Partially reproduced |
| No fall in heart rate at T6 and below; low heart rate before filling (two claims) | Reproduced |
| Heart rate falls less in upper than in lower cervical injury | Partially reproduced |
| Heart rate before filling and its change, r = -0.63 | Partially reproduced |
| Larger rise with symptoms in CMG | Partially reproduced |
| No difference with symptoms in ARM | Reproduced |
| CMG maximum at maximum bladder pressure or sensation | Reproduced |
| Bladder pressure is the most common trigger | Blocked: methods underspecified |
| ARM maximum at catheter insertion or removal | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

`sci_bp.py` reads LabChart files without LabChart, which runs on Windows only. The checks made on
it and on the data are in the notebook's data check: decoded samples against the extremes stored in
the files, beats against the device's own values and the typed cuff readings, the clock of the
comments, infusion times against typed fills, and participant counts against the paper. A table in the
overview shows how the results change with the artefact limit, the length of the baselines and the
length of the ARM periods that were not typed.

The bladder blood pressure file of participant A243 is a copy of A252's, so A243 is left out of the
CMG results. The dataset has no table of events, symptoms or stop reasons; these come from comments
typed during the recordings. The attempt record is
[`attempts/hubscher-2026-01.yaml`](../../attempts/hubscher-2026-01.yaml).
