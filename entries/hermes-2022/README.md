# Hermes, Wu, Kerr & Wandell (2022) from OpenNeuro ds004213

Tests the findings of [Hermes et al. (2022)](https://doi.org/10.1002/hbm.26128), "Measuring brain beats", on
[OpenNeuro ds004213](https://openneuro.org/datasets/ds004213/versions/1.0.1), snapshot 1.0.1. The dataset holds ten fast
fMRI scans of five people with pulse, breathing and ECG recordings, and averages of five resting-state scans. The average
response to a heartbeat is computed here from the raw scans.

| Claim | Outcome |
|---|---|
| Reliable voxels near vessels, CSF and some gray matter in every scan (`fig2a-reliable-voxels`) | Reproduced |
| Sinus voxels have a minimum near the PPG peak (`fig2bc-sinus-minimum`) | Reproduced |
| CSF voxels have a maximum near the PPG peak (`fig2de-csf-maximum`) | Partially reproduced, on an assumption; a change to not reproduced is proposed |
| Artery voxels have a minimum 0.1 to 0.2 s before that of the sinus; before the PPG peak, as the paper words it, 0.05 to 0.15 s (`fig2fgh-arteries-early-minimum`) | Reproduced, on an assumption (the sinus minimum as the reference) |
| Distant posterior gray matter has little pulsation (`fig2i-distant-gray-matter-small`) | Reproduced |
| Group map: sinus, ventricles, ACA, MCA above R2 30 (`fig2j-group-reliability-map`) | Reproduced |
| Anterior cingulate: minimum before the peak (`fig3d-anterior-cingulate-minimum`) | Reproduced |
| Sagittal sinus: minimum near the peak (`fig3d-sagittal-sinus-minimum`) | Reproduced |
| Lateral ventricles: maximum at the peak (`fig3d-ventricle-maximum`) | Partially reproduced, on an assumption |
| Region shapes alike in all subjects (`fig3d-shapes-consistent`) | Partially reproduced |
| Cingulate drop aligns with carotid flow rise (`fig3d-opposite-carotid-flow`) | Blocked: data missing |
| Amplitude largest nearest each artery's input (`fig4d-decrease-with-distance`) | Reproduced |
| That decrease holds across subjects (`fig4d-decrease-across-subjects`) | Reproduced |
| One subject lowest in the closest zone for all arteries (`fig4d-one-low-subject`) | Reproduced |
| Early minima in the closest zone of all three arteries (`fig4c-early-minima-three-arteries`) | Reproduced |
| First two components consistent across subjects (`fig5a-components-consistent`) | Partially reproduced, on an assumption |
| Two components explain over 68% of held-out variance (`fig5b-two-components-variance`) | Reproduced |
| Model beats retest in 46.5 to 83% of voxels (`fig5d-model-beats-retest`) | Reproduced |
| Group: arterial minima before, sinus minimum after the peak (`fig6a-arterial-minima-earlier`) | Reproduced, on an assumption |
| Arteries and sinus about 20% of the cycle apart (`fig6a-artery-vein-separation`) | Partially reproduced |
| Group: ventricle maxima before, subarachnoid after the peak (`fig6b-ventricle-maxima-earlier`) | Reproduced, on an assumption |
| CSF spaces about 20% of the cycle apart (`fig6b-csf-separation`) | Not reproduced |
| Each subject: arterial minima earlier than venous (`fig7ab-individual-minima`) | Reproduced |
| Arteries about 200 ms before veins in subjects 1 and 2 (`fig7c-arteries-200ms-earlier`) | Partially reproduced |
| Each subject: ventricle maxima earlier than subarachnoid (`fig8-individual-maxima`) | Reproduced |
| Later maxima vary more across subjects (`fig8-individual-differences`) | Partially reproduced, on an assumption |
| Two groups of component weights in every scan (`suppfig4b-two-weight-groups`) | Reproduced |
| Heart rates of the six scans (`suppfig4b-heart-rates`) | Reproduced |
| Resting state: left insula has a minimum (`fig9a-resting-insula-minimum`) | Reproduced, on an assumption |
| Resting state: lateral ventricles have a maximum (`fig9b-resting-ventricle-maximum`) | Reproduced, on an assumption |
| Resting state: amplitude falls with distance (`fig9d-resting-decrease-with-distance`) | Reproduced |
| Resting state is noisier (`fig9-resting-noisier`) | Blocked: data missing |
| SMS modulation is larger (`fig9-sms-larger-modulation`) | Reproduced |
| SMS more sensitive to T1, slightly less to T2* (`signal-equation-t1-sensitivity`) | Reproduced, on an assumption |
| Responses are not sinusoidal (`waveform-not-sinusoidal`) | Reproduced |
| Fewer false peaks than the scanner's detection (`suppfig1-fewer-false-peaks`) | Reproduced |
| ECG to PPG delay 0.158 and 0.201 s, low spread (`suppfig2-ecg-ppg-delay`) | Partially reproduced |
| Heart rate variability (RMSSD) of the six scans (`suppfig3-heart-rate-variability`) | Reproduced |
| Fewer reliable voxels with less data (`suppfig5a-fewer-reliable-voxels`) | Reproduced |
| R2 pattern of part of a scan matches a second scan (`suppfig5c-spatial-pattern-correlation`) | Reproduced |
| Respiration stable within scans (`suppfig6-respiration-stable`) | Reproduced, on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data, all shown in the notebook or listed here as done while preparing:

- Counts, matrix, repetition time, slice times, ages and sexes agree with the paper, except for one extra volume in two scans.
- No scan or pulse recording is stored twice.
- The `StartTime` of each pulse recording equals its length less the scan's, and reliability falls when the pulse is moved by seconds.
  This fits the stored alignment to about half a second and does not prove a finer one.
- Whether a curve counts as a maximum or a minimum was tested by drawing the heartbeats again. The mean curves of the
  cingulate and the veins never change type and the mean ventricle curve does. Of the single vessel voxels of subject 1, the PCA is called a
  maximum in 10 to 13% of draws, the straight sinus in 3 to 4% and the others in under 1%.
- R2 maps computed from the raw scans equal the deposited ones in all ten scans when the filter of the authors' code is used.
- The deposited MNI maps are matched in all six scans, but for 3 to 7 voxels in each.
- Looked at while preparing and not shown in the notebook, so they cannot be checked there and no result is rested on them: functional and
  anatomical images line up in all ten runs, and the slice times of the second runs fit their signal.

Files:

- `reproduce_hermes_2022.ipynb`: the analysis. It takes about eight minutes, most of it reading ten scans of about 400 MB each.
- `brainbeat.py`: reading the snapshot, pulse peaks, the cardiac aligned response, R2, the component model and the MNI transform.
  Its docstrings name the lines of the paper's code each function follows.

The reasons, the differences from the paper's method and the findings about the dataset are in
[`attempts/hermes-2022-01.yaml`](../../attempts/hermes-2022-01.yaml).
