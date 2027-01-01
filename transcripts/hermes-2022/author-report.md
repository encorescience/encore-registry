The attempt on hermes-2022 is finished and handed over. Of 41 claims, 32 are reproduced, 6 partially reproduced, 1 not reproduced and 2 blocked. The entry checks report 0 errors, the last clean run passed in 319 s, and I looked at every plot. I did not commit, push or verify my own work.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2a-reliable-voxels | reproduced | 6 of 6 scans; 4213 to 9389 reliable voxels, 0 to 55 by chance over five seeds |
| fig2bc-sinus-minimum | reproduced | R2 98.8 and 94.8; minima at 0.05 s |
| fig2de-csf-maximum | partially | the rule calls the ventricle voxel a minimum, though its highest point is at 0 s |
| fig2fgh-arteries-early-minimum | reproduced | 0.10 to 0.20 s before the sinus minimum |
| fig2i-distant-gray-matter-small | reproduced | R2 0; amplitude 0.55% against at least 2.21% |
| fig2j-group-reliability-map | reproduced | all four structures |
| fig3d-anterior-cingulate-minimum | reproduced | -0.106 cycles |
| fig3d-sagittal-sinus-minimum | reproduced | 0.051 cycles |
| fig3d-ventricle-maximum | partially* | maximum at -0.106; the type changes with filter and axis |
| fig3d-shapes-consistent | partially | 15 of 18 curves |
| fig3d-opposite-carotid-flow | blocked, data_missing | flow curve values are not public |
| fig4d-decrease-with-distance | reproduced | all three arteries |
| fig4d-decrease-across-subjects | reproduced | 6 of 6 scans per artery |
| fig4d-one-low-subject | reproduced | subject 2 |
| fig4c-early-minima-three-arteries | reproduced | -0.106 to -0.122 cycles |
| fig5a-components-consistent | partially* | 95.7% with two components per subject, 67.4% with three |
| fig5b-two-components-variance | reproduced | lowest 69.3% |
| fig5d-model-beats-retest | reproduced | 45.1 to 83.1% |
| fig6a-arterial-minima-earlier | reproduced* | arteries before zero, sinus after |
| fig6a-artery-vein-separation | partially | 4.6 to 12.3% of a cycle; paper about 20% |
| fig6b-ventricle-maxima-earlier | reproduced* | ventricles before zero, subarachnoid after |
| fig6b-csf-separation | not reproduced | 3.1 and 9.97%; the limit for partial is 10% |
| fig7ab-individual-minima | reproduced | 5 of 5 subjects |
| fig7c-arteries-200ms-earlier | partially | 192 and 129 ms |
| fig8-individual-maxima | reproduced | 5 of 5 subjects |
| fig8-individual-differences | reproduced* | overlap 0.140 early, 0.052 late |
| suppfig4b-two-weight-groups | reproduced | 57 to 88% of voxels in the two groups |
| suppfig4b-heart-rates | reproduced | within 0.4 beats per minute |
| fig9a-resting-insula-minimum | reproduced | -0.145 cycles, by a small margin |
| fig9b-resting-ventricle-maximum | reproduced | -0.025 cycles |
| fig9d-resting-decrease-with-distance | reproduced | 5 of 5 subjects per artery |
| fig9-resting-noisier | blocked, data_missing | needs the raw resting-state series |
| fig9-sms-larger-modulation | reproduced | reverses for two regions if both scans use the same statistic |
| signal-equation-t1-sensitivity | reproduced* | reverses for blood and CSF if the change is absolute |
| waveform-not-sinusoidal | reproduced | fall 2.4 times steeper than rise |
| suppfig1-fewer-false-peaks | reproduced | 23 short intervals against 0 |
| suppfig2-ecg-ppg-delay | reproduced* | 0.1580 and 0.2009 s, with the code's filter |
| suppfig3-heart-rate-variability | reproduced | all six within 10% |
| suppfig5a-fewer-reliable-voxels | reproduced | 0.438, 0.745, 0.905 |
| suppfig5c-spatial-pattern-correlation | reproduced | all five values |
| suppfig6-respiration-stable | reproduced* | halves within 17%; spread 0.10 to 0.21 |

## 2. Findings and questions

**Dataset (no critical findings)**
- **Major:** the raw resting-state series and their pulse recordings are missing.
- **Minor:**
  - Three of the five resting-state averages store missing samples at the end as 0.
  - The venogram, Freesurfer volumes and SPM tissue maps are missing.
  - Three figure files hold another panel's picture.
  - There are small metadata errors, such as the ECG column being named "ppg".
  - Subject 5's second run is not reversed, although the README says it is.

**Paper and code**
- **Settings:** the published results used an order-10 pulse filter and three components per subject. The text says third order and two. With the code's settings I match the deposited R2 maps to rounding in all ten scans.
- **Time axis:** the code's heartbeat axis is off by up to 0.065 cycle when a heartbeat lasts longer than 1 s.
- **Smaller mismatches:** Figure 9a's code plots the right insula where the text says left, and the SMS and resting-state code use different region statistics. Two small inconsistencies in the paper are also recorded.

**Assumptions**
- The 70% limit for consistent components, and the limits for stable breathing.
- Time zero as on the code's axis.
- The comparison set for Figure 8.
- Sensitivity taken relative to the signal.
- The code's filter for the ECG delay.
- "Partial" for the ventricle maximum, where the readings disagree.

**Questions for the authors:** six are in the record:
- how the resting-state averages were made
- the carotid curve's values and placement
- which voxels give the 20% and 200 ms gaps
- time zero and the minimum/maximum rule
- the tissue values and the definition of sensitivity
- the measures behind "consistent", "variable" and "stable"

**Questions for a reader:** none. I found no misreading of the paper in the claims file.

## 3. Protocol problems

1. The protocol says to pin the version the paper cites (1.0.0), but the prompt allowed a choice. I pinned 1.0.1: the recordings are identical, and only it has the deformation fields the group maps need.
2. The Methods and the code disagree on the filter. I used the Methods' filter as the main analysis and ran both. For the ECG delay I adopted the code's filter, as an assumption.
3. Some criteria accept any matching reading, while others need all readings to agree. I followed each criterion's own wording.
4. fig2de and fig3d-ventricle have no rule for a partial result. I used "partially reproduced" where the effect was present in part, and said so.
5. Nothing covers a two-reading criterion when only one reading can be run (fig9-resting-noisier). I blocked it and showed the other reading.
6. The criteria don't say how to place group regions in MNI space. I used a majority of the six segmentations and showed other cut-offs.
7. The criteria use the code's flawed heartbeat axis. I kept it and showed the true axis beside it.
8. The protocol asks for streaming, but each 400 MB scan is decompressed whole in memory. I ran three at a time, which fit.

## 4. Runtime and failures

- **Time:** the author run took about one hour (12:08 to 13:09 UTC). Nothing was blocked for time.
- **Notebook:** about 5.3 minutes, mostly downloads. Three full clean runs all passed; I repeated it after finding the zero-filled averages and again to correct one sentence.
- **Failures:** only in development, such as a missing Python package and formatting errors in my record script. All are fixed.

The record is `attempts/hermes-2022-01.yaml`, the entry is in `entries/hermes-2022/`, and the verifier's files are in `executed/hermes-2022/handover/`.
