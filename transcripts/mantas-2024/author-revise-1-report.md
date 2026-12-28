The round-1 revision of `mantas-2024-02` is done: one outcome changed, and every point in the verifier's report is fixed or answered. The entry ran from a clean environment in 172 s, its check gives 0 errors, and the conclusions match the new numbers. Nothing was committed or pushed.

## Outcomes
The record now has 5 reproduced, 6 partially reproduced, 1 not reproduced and 26 blocked.

- **`fig3d-anxa1-ramp-to-touch`** changes from partially to not reproduced, as the verifier said. Neither half of the criterion is met in any of the 8 readings.
- **`fig1b-anxa1-downregulated-rnaseq`** stays blocked as `other`, although the verifier asked for `data_missing`. The protocol and the entry's check don't allow `data_missing` for a claim whose data are in another archive. The notes explain this.

## Added or corrected
- **Maze counts:** the low counts come from the claims file's definition of a transition.
  - Counting every move between end zones, as rewarded when it ends at a drop, comes close to Figure S6 (group F 17.06 against 17).
  - With that definition, every part of `fig6d-maze-preference-learning` holds. I found it by comparing definitions with the figure, so the outcome stays partial and a reader is asked.
- **Maze efficiency:** distance now uses the tail base and 60 px zones, and the claim stays reproduced. It is fragile: it fails with the six-point distance, and without smoothing.
- **Clock drift:** the dLight-cCP response peaks at about 0.2 s in both halves of the sessions, so there is no sign of drift in that group.
- **Sensitivity checks:** I added other z-score baselines, random recording subsets, varied pose settings, single-mouse exclusions for all 8 reaching readings, and the RNA-seq library variant.
- **Reaching mice:** the left-paw fractions agree with Figure S6C, and one Arch mouse in the figure has no files.
- **My errors:** the module docstring wrongly said the pose settings change no result. A note that one open field session lasts 150 s was also wrong.
- **New finding (major):** in eight sessions the pose has twice as many frames as its linked video.
- **Reader questions:** `questions/mantas-2024.yaml` asks four, on the transition definition and on Figures S1I, S2 and S5H.

## Not done
- **Drift in the other photometry groups:** it can't be ruled out for single recordings, because their touch responses are too weak to test.
- **Unseen or unavailable material:** the Figure 3D window edges and main-figure panels were not supplied, and I did not check the Zenodo code record again.
