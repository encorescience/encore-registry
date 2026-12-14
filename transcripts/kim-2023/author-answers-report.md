I re-ran the Figure 5 claims against the amended claims file and updated the notebook, conclusions and attempt record. Neither outcome changed. The entry was locked and run with `python tools/entry.py all`, which reported 0 errors and passed in 1373 s. `check` passed again after that, and the handover is built in `executed/kim-2023/handover/`. I did not verify my own work, commit or push.

**Question (fig5-base-sawtooth, also decides fig5-apex-larger-polarization).** I asked which location the Figure 5 inset marks as Cell 1 and which as Cell 2.

**Answer.** The reader read the inset. Cell 2 is midway between E2 and E1 and swings about 10% with each pulse. Cell 1 is just below the ground (apex) electrode and holds about 25%. The reader amended both criteria in two ways:
- The location assignment is no longer called an assumption.
- The location decides the claim. The pole names follow the figure's orientation, so in images oriented another way the poles are the ones along the field gradient at each location.

**What it changed.** The earlier fallback assigned files by pole name: the files whose cells polarize left and right (ground0) were taken as the base location. That gave the opposite outcome, and it is no longer a reading of the criterion. The other way of assigning files to locations stays in the notebook as a variant, labelled as such, and it still fails. The answer left one thing open: which files were recorded at which location. The files don't say. I added a cell showing the mean frame of each strobe series, and no electrode is visible in any of them to place the field of view. So the outcomes still rest on reading the file names as distances from the ground electrode: ground0 near the apex, ground2204 between the base electrodes. `assumed: true` stays on both. Each claim's notes now say what the answer changed.

| Claim | Earlier outcome | Outcome now | Numbers (unchanged) |
|---|---|---|---|
| fig5-base-sawtooth | reproduced, assumed | reproduced, assumed (which file is which location) | ground2204, top and bottom poles: mean per-pulse peaks +10.7% and −10.1% (expected 10 ± 1); the direction reverses at 100% of pulse changes |
| fig5-apex-larger-polarization | reproduced, assumed | reproduced, assumed (which file is which location) | ground0, left and right poles: 24.0% (expected 25 ± 2.5); 2.23 times the base location's peak; each pole keeps one sign through the train |

The other 13 claims were not affected by the answer. Their outputs in the fresh run match the record.
