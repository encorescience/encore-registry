# Bender et al. (2026) from SPARC dataset 655

Tests the findings of [Bender et al. (2026)](https://doi.org/10.1109/tnsre.2026.3663907) on
[SPARC:655](https://sparc.science/datasets/655), version 1
([doi:10.26275/5cwo-mkpz](https://doi.org/10.26275/5cwo-mkpz)). It holds the 27 controlled trials of six rats, in
which one electrode on the vagus nerve lowered heart rate by stimulation or raised it by 10 kHz block. The
calibration recordings and the four trials without control are not in it.

| Claim | Outcome |
|---|---|
| Gain 2 is too slow: average heart rate under 40% for 298.5 s (Figure 5B) | Reproduced |
| Gain 5 stays near the setpoint (Figure 5C) | Reproduced |
| Gain 10 stays near the setpoint, with ringing in single trials (Figure 5D) | Reproduced |
| Time to the target zone, by gain (Figure 7) | Reproduced |
| Two gain 2 trials reach the zone after the perturbation begins (Figure 7) | Reproduced |
| Gain 2 is slower to the zone than gains 5 and 10 (Figure 7) | Reproduced |
| Gains 5 and 10 do not differ in time to the zone (Figure 7) | Reproduced |
| Time in the target zone, by gain (Figure 8) | Reproduced |
| Time in the zone does not differ between gains at the 0.005 level (Figure 8) | Reproduced |
| Categories at gain 2: 8 slow, 1 stable (Figure 6) | Partially reproduced |
| Categories at gain 5: 9 stable (Figure 6) | Partially reproduced |
| Categories at gain 10: 6 stable, 3 oscillating (Figure 6) | Partially reproduced |
| One electrode moves heart rate both ways, switching to block and back (Figure 3) | Partially reproduced |
| Block starting amplitude, 0.5 to 3 mA (Figure 4) | Partially reproduced, assuming the recorded current is peak-to-peak |
| Sensitivity to stimulation, sensitivity to block, and R2 of the calibration fits (Figure 4) | Blocked: data missing |
| Heart rate follows the perturbation without control (Figure 5A) | Blocked: data missing |
| Slow transition from block to stimulation; no impact of the onset response (Discussion) | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Each result of Figures 5 to 8 is computed from the authors' deposited normalized traces and again from the beat times
in the raw recordings. The first part of the Figure 3 test uses the deposited traces only. The paper's values in Figures 5, 7 and 8 come back only with 0% levels close to the ones the authors chose, near the heart rate at the end
of the test stimulation. With the lowest heart rate as 0%, as the Methods say, they are not recovered. The two findings of no difference (gains 5 and 10 in Figure 7, all gains in Figure 8) hold under every reading. The checks made: every raw recording matches one deposited trace, with the gain of its file name; the
deposited traces come back from the raw beats, their smoothing and the saved 0% and 100% levels (closely in 23 of 27 trials); the saved setpoint is the midpoint of the two levels; the electrode envelopes
share the clock of the heart rate; and the sweep and block are present in every trial. The attempt record, with the
reasons and the problems found in the dataset, is
[`attempts/bender-2026-01.yaml`](../../attempts/bender-2026-01.yaml).

- `reproduce_bender_2026.ipynb`: the analysis. It prints its run time, which is under a minute.
- `vagal_control.py`: reading the Spike2 files from the archive, the heart rate signals and their normalization, and the
  measures of the target zone. Other notebooks on this dataset can import it.
