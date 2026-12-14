I revised the attempt after round 1. One outcome changed: **fig4d-easy-detection is now `not_reproduced`**. The final run, `python tools/entry.py all entries/neto-2016`, passes with 0 errors in 27.3 min, and the conclusions match its numbers.

**Changed outcome**
- **fig4d-easy-detection:** `reproduced` (assumed) → `not_reproduced`. The claims file names two ways to build the probe's adjacency graph, readings (a) and (b). Under both, channel 18 has 387 events in the 0 ms bin and channel 13 has 388, so the claim fails by one event.
  - The graph from the authors' prb generator, under which the claim passed, is now shown only as a variant. A reader is asked whether it should count as a reading.
  - That graph matches the authors' own function exactly (135 edges, none differ). But their repository's call to the generator fails with a TypeError, so we can't tell which graph they actually ran.
  - Four SpikeDetekt settings variants put channel 18 first once, tied once and second twice, so which channel comes out largest is not stable.

**Kept outcomes, with new evidence**
- **fig5c-propagation-velocity:** still `reproduced`, but no longer an assumption. I found the paper's figures in Europe PMC's supplementary files. The asterisks in Fig. 5B and the channel map in Fig. 2D identify the blue and red traces as sites 29 and 21, 200 um apart.
  - That gives 0.545 m/s at sample resolution and 0.531 to 0.533 m/s with sub-sample peak timing. The mirror-image sites give 0.566 to 0.600 m/s, all within 0.55 ± 0.055.
  - The least-squares figure is no longer cited. Under the claims file's stand-in reading (a), the result would depend on the interpolation method (0.498 vs 0.435 m/s).
- **beyond-150-no-spike:** still `not_reproduced`. I added 20 time-shifted controls as a noise floor. 2014_11_13_Pair3.0's 6.56 and 5.65 uV are above the largest of its controls (4.34 and 2.75 uV), so the failure is real.
- **test-pulse-nearest:** still blocked. A screen of all 272 ADC channels (158,560 one-second windows) for 20 Hz pulse trains finds none. The screen does catch made-up trains with mains noise added.
- **fig5e-localized-signature:** still `reproduced`. The notebook now prints the group's positions: channel 127 sits apart, at 180 um. Read literally, the second reading of the criterion cannot hold (largest ratio inside the group is 1.65, below the factor of 2 it requires), which would make the claim only partial. That is asked of a reader.
- **negative-first-juxta-pairs:** still `reproduced`. For negative thresholds, the authors' code keeps the least negative minimum as the spike time. Keeping the most negative instead moves 78% of the spike times in 2015_09_03_Pair9.0, but both shapes and the amplitude comparison still hold.
- **sample-counts:** still `reproduced`. The match on 11 animals relies on counting only dates with a pair within 200 um. All pairs together come from 14 dates, which is asked of a reader.

**Other additions**
- DataSummary.xlsx is now compared with the paper's Table_1.xlsx column by column. The 34 shared rows match in every column, and the missing 35th row is printed.
- The two Fig. 5C and SpikeDetekt "questions for the authors" findings are updated. Two code findings are added at the end of the record: the TypeError in the prb call, and the least-negative-minimum choice for negative thresholds. Findings 1 to 12 keep their numbers.
- The verification round is recorded under `verifications`, and the README and entry.yaml are updated.

**New file:** `questions/neto-2016.yaml`, with three reader questions (fig4d, fig5e, sample-counts). No claim was changed.

**Not changed**
- The 2013_12_20 reference point (verifier point B5): site 17 and site 22 are both within tolerance, and the record already gives both.
- The 5,000 Hz filter choice (B10): the verifier confirmed it.

Nothing is committed. The checkout also has untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others); I left them alone.
