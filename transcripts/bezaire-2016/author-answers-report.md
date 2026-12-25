I re-ran every claim that uses local cells under the amended open detail 4. Lock, check and run all passed: the notebook ran clean in 587 s, the entry's checks reported 0 errors, and the handover package is built. Nothing is committed or pushed.

**Question (fig4-pyr-theta-peak and the Table 7 and Table 5 claims): which radius and electrode point to use for "local cells".**

The reader amended open detail 4 to two readings:
- (i) 100 um around the Methods' electrode point, as the legends say.
- (ii) each run's own MaxEDist and ElectrodePoint, as the paper's code does. An outcome under (ii) rests on the code.

No expected value or tolerance changed.

The run records show a mistake in my question. It said the runs record MaxEDist = 500, but they differ:
- **4 s control, Figure 6C runs and Figure 6D runs:** MaxEDist 100, point 2000;500;120. For these, (ii) is the "run's point at 100 um" reading I had already run, so their outcomes do not move.
- **Most other 2000 ms runs:** MaxEDist 500 and no recorded point. I ran three points for them:
  - 2000;500;120, the point every other run records. I adopted this one, so those outcomes are marked `assumed: true`.
  - 200;100;120, the code's default.
  - 200;500;120, the Methods' point.

  Under either of the other two points the newly reproduced claims would be partially reproduced, and fig6a and fig6b would not be reproduced. I added a `methods_unavailable` finding asking the authors where the electrode was. I also rewrote the `code_mismatch` finding: the Table 7 powers come out only with 500 um around (2000, 500), including for runs that record 100 um.
- **ca1oVgH_PV_04_rmp8:** records 500 um and 200;100;120, so (ii) is fixed by its receipt.

Under (ii), a perturbation run is compared only with a control of the same radius. The 4 s control (100 um) is not compared with the 500 um runs.

| Claim | Earlier | Now |
|---|---|---|
| fig4-pyr-theta-peak | partially reproduced | reproduced, assumed (via ctrl_03 under (ii); the 4 s control at 100 um still misses the powers) |
| fig6a-excitation-levels | partially reproduced | reproduced, assumed |
| fig6b-muting-cell-types | partially reproduced | reproduced, assumed |
| fig6-supp1b-muting-frequency | reproduced | reproduced, now assumed (the 100 um reading it rested on is no longer a reading for these runs) |
| fig6e-single-ephys-profile | partially reproduced | reproduced, assumed |
| fig6f-converge-to-pv | partially reproduced | reproduced, assumed |
| fig6g-all-pv-excitation | partially reproduced | reproduced, assumed |
| fig6c-pyr-pyr-connections | not reproduced | not reproduced (the runs' own radius is 100 um, so halving leaves 26.2% of control theta power, above 25%) |
| fig6d-pv-vs-som-disinhibition | partially reproduced | partially reproduced (100 um; powers 59 and 852 against 3.2e4 and 4.7e5) |
| table5-modulation | partially reproduced | partially reproduced (the 4 s control's own radius is 100 um, so the 500 um match is only a variant) |
| fig4b-celltype-theta | reproduced | reproduced (I also ran it on the 2000 ms controls, as open detail 3 allows) |
| fig4d-gamma-71hz | not reproduced | not reproduced (at most 4 of 8 types near 71 Hz) |
| table5-phases, fig5a, fig5c, fig5d, discussion-axo-pv-state, fig4a-theta-onset, afferent-spikes-per-cycle | reproduced | reproduced, unchanged |
| fig6f-variable-rmp, fig6h-gabab-theta, fig6-supp1h-gabab-frequency | reproduced | reproduced, unchanged |

Each affected claim's notes in `attempts/bezaire-2016-01.yaml` say what the answer changed. The helper (`ca1sim.py`), the notebook's readings, conclusions and summary, and the README are updated to match.
