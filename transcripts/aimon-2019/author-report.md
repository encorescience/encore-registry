I finished steps 1 to 6 for aimon-2019. Of the 25 claims, 4 were tested: 3 reproduced (two of them resting on stated assumptions) and 1 not reproduced. The other 21 are blocked. `entry.py all` passes with 0 errors (notebook run 659 s), and the handover is in `executed/aimon-2019/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| s2-psf-resolution | reproduced, using the paper's own bead widths in S1 Data (`data: elsewhere`) |
| walk-global-r2 | reproduced: mean R2 0.379 with the hand-annotated walk column (5 flies); 0.373 with the sum of the ball columns (6 flies) |
| fig5-turning-components-r | reproduced, assumed: R 0.518 for the claw-like components and 0.524 for the inverted V ones |
| fig5-v-precedes-lag | not reproduced, assumed: the V component leads in both pairs, but the mean lag is 155 ms against 68 ± 11 |
| methods-photobleaching | blocked, too_large: about 215 GB of raw volumes, estimated at about 55 min on top of an 11-min notebook |
| fig2c, s9, fig2a, groom-local, fig2b, fig4, s14, s14c, s17, fig6b, s22, s23, fig8, s25, s28 | blocked, metadata_insufficient |
| norpa, cha-walk-r2, s18-cha, th-walk-locked, thddc, s26 | blocked, data_missing |
| s27-two-photon-comparison | blocked, other: the source of the two-photon data cannot be identified |

## 2. Dataset, assumptions, questions

**Version.** CRCNS has one published state of fly-1 (descriptor v0.51, the one the paper's DOI points to), recorded as `unversioned`. The notebook prints the MD5 sums of the files it reads in full.

**Data findings:**
- **Behaviour column order (major):** the data suggest that ball columns 1 and 2 are left and right turning and column 3 is forward speed. The descriptor gives the order as forward, right, left.
- **Missing behaviour (major):** 5 flies have no behaviour file and 3 have no hand annotation. GSB1 to GSB4 have 2 extra columns the descriptor does not describe.
- **Template alignment (major):** it holds only the fly-side landmarks. The template's landmarks, the transform and the region masks are not deposited, and the background volume has 34 to 37 layers against 9 to 12 in the preprocessed volumes. This is what blocks the 15 region-based claims.
- **Component sets (major):** the deposited sets hold every ICA component, with no label for which ones are activity-related.
- **Sample rate (major):** the preprocessed series of the behaving flies were resampled (to about 100 Hz), and neither the resampling nor the rate is documented.
- **NIfTI axes (minor):** 4 raw files store time before the layers, and no header gives voxel size or frame rate.
- **Missing recordings (major):** the norpA fly, the Cha-Gal4 behaving fly, the GFP controls, the TH+DDC ArcLight flies and the bead recordings are not deposited.
- **Duplicates:** none found.

**Assumptions:**
- I could not judge the inverted V and claw shapes from the maps myself. I took the labels from the colours in the paper's code, which covers only GSB2.
- I took the 0.01 s sample interval from the code. At the 50 Hz in the Renaming notes, the lags would double.

**Questions for the paper's authors:**
- Which components in each fly are the V-shaped and claw-like ones, and which six pairs give the 68 ms lag?
- Could the template landmarks or transform, or the region masks in each fly's space, be published?
- The code computes the lag one sample short (argmax minus the series length). This is recorded as a `code_mismatch` finding.

**Questions for a reader:** none.

## 3. Protocol gaps

1. The step 3 rule ("do not read local paths") and the outside S1 Data conflict: the S1 Data sheet is under `paper/`. I streamed it from PLOS by its DOI.
2. The `entry.py` check flags `tifffile.imread` as "reads an image file", even though the file is a data volume. I read only its shape through `TiffFile`.
3. The protocol does not cover the case where the paper's code fixes a visual judgment (the shape labels) for one fly only. I adopted those labels as an assumption and showed pooled results for the other flies.
4. The protocol gives no rule for how much below 60 min a `too_large` estimate must be. The estimate varied between runs (48 to 66 MB/s, so 55 to 75 min). I blocked because it plus the rest of the notebook exceeds 60 min.
5. Protocol step 1.4 has no category for an outside source the paper needs (the template on GitHub) when the paired files that would make it usable are missing. I blocked those claims as `metadata_insufficient` and did not build a registration from guessed landmarks.

## 4. Runtime and failures

The work ran from 02:20 to about 03:28 UTC. Each full notebook run takes 11 to 15 min, mostly streaming 38 GB, with peak memory of 3.4 GB. Two development runs failed on bugs in my notebook (a landmark regex, and a DataFrame column named `columns`); both were fixed.

Untracked files I did not create (`.bashrc`, `.idea`, `scripts` and similar) appear in `git status`. I left them alone.
