# Ramachandran et al. (2022) on dandiset 000173

Tests the findings of Ramachandran, Niu, Yu and He (2022), "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex" (doi:10.1088/1741-2552/ac889f), on DANDI:000173 at version 0.220927.0404, against the claims in `claims/ramachandran-2022.yaml`.

- `reproduce_ramachandran_2022.ipynb` streams the 118 NWB files, finds the 59 distinct recordings, recovers each file's session layout and the stimulus times from the spikes, and tests each claim.
- `tfus.py` holds the loading, the layout recovery, the elicited-spike measure, the STTC and the group tests, with the source of each parameter.

The files hold spike times only. Each holds an ultrasound session followed by the rat's sham session, which is also in the rat's other files (all 56 files of the 27 rats with more than one file). The 30 min before and the 60 min after ultrasound were recorded as separate blocks and joined, and the join is found from the change of phase of the 5 s stimulus train. Every tested outcome rests on that recovery.

Checks made in the notebook: the two published versions list the same assets; spike times are whole samples at 24414.0625 Hz and sorted within each unit; the population response around the recovered stimulus times is far above that half a period later (median 19.8 against 3.0 spikes per trial); the join separates two stimulus trains (96 and 99 of 99 sessions); the fitted stimulus period is 5 s within 0.2 ms. Sessions that fail this lock check (5 of 99; 4 that would otherwise be analysed) are left out, and the group claims are also shown without the check, with a stricter one, and with every session length. The two duration claims use only the sessions whose post block is 55 min or more, with every length as a variant.

Outcomes: 8 reproduced, 4 partially reproduced, 4 not reproduced, 7 blocked (no control sessions and no unit depth in the dataset). A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
