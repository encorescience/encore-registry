The attempt on Grandjean et al. 2019 is finished and handed over. The entry passes `check` and its full run, and the handover package is built. I have not verified my own work, and nothing is committed or pushed.

Of 34 claims, 11 are reproduced, 7 partially reproduced, 3 not reproduced and 13 blocked. The entry is in `entries/grandjean-2019/` and the record is `attempts/grandjean-2019-01.yaml`.

## 1. Outcomes

"Seed" marks an outcome that is not the same under all five registration seeds. "Assumed" is set on every tested claim except the voxel-wise maps of 2c and 4b, mostly because the region masks had to be remade from the Allen atlas.

| Claim | Outcome | Main result |
|---|---|---|
| fmri-minimal-motion | not reproduced | 0.0078 mm against 0.021 mm; motion is smaller |
| figs9g-cbv-larger-than-bold | partial | ratio 3.65, not 7 |
| figs9f-bold-same-pattern | partial | cortex only, no DRN voxel |
| fig2a-opposite-responses | reproduced | short-protocol DRN response is small |
| fig2a-rebound-overshoot | reproduced | small overshoot |
| fig2a-adaptation | reproduced | 2.52 to 1.76%, in 2 of 24 readings |
| fig2b-cope-by-region | reproduced | DRN median +0.084% |
| fig2c-voxelwise-map | partial | negative part only |
| figs9e-no-response-without-chr2 | not reproduced (seed) | 1 of 39 regions significant; none under the other four seeds |
| figs9e-laser-power | reproduced | 5 of 6 mice |
| fig2d-no-correlation-with-projections | reproduced | r = -0.116, p = 0.488 |
| figs12f-htr1f-correlation | partial | 30.9% of variance, paper 52.6% |
| fig2e-htr2a-correlation | partial | 49.5% of variance, paper 21.2% |
| figs12e-htr2c-correlation | reproduced (seed) | 29.1% of variance, paper 30.8% |
| figs12bc-htr1a-htr1b-no-correlation | reproduced | holds for expression energy and density, not intensity |
| receptors-better-than-projections | reproduced | all three receptors above projections |
| fig4b-restraint-blunts-voxelwise | reproduced | cluster p = 0.0061 |
| fig4c-restraint-blunts-regions | partial (seed) | 21 of 39 regions, not the DRN |
| fig4d-blunting-persists | partial | mPFC in all scans, DRN in scan 1 only |
| figs14-normalised-no-difference | blocked, other | the DRN divisor is about zero |
| fig5b-fluoxetine-voxelwise | reproduced | only when scans are averaged first |
| fig5c-fluoxetine-regions | not reproduced (seed) | Cg adjusted p = 0.068; two other seeds give "partial" |
| 12 histology and electrophysiology claims (fig1c, 1de, 1h, 1k; three figs8; fig3b, 3cd, 3e, 3f; figs10) | blocked, data missing | not in the dataset |

## 2. Dataset, assumptions and questions

**Problems found in the dataset**
- **Critical:** the BOLD scan of sub-603 session 5 is a copy of the one in session 6.
- **Critical:** the listed light onsets do not fit the signal in four CBV scans: sub-562 session 2 runs 2 and 3, sub-620 session 2 run 1, and sub-620 session 3 run 3.
- **Major:**
  - One laser-power session of sub-562 is missing.
  - The BOLD sidecars repeat the CBV echo time and description.
  - Condition codes g100, o100 and ul100 are not described.
  - There are no region masks, histology or electrophysiology.
- **Minor:** `CHANGES` reports a corrected `participants.tsv` that is unchanged, and the stated weight range is wrong.

**About the paper:** its sample sizes appear to count sessions as animals. In the files, the 10 ChR2 "mice" are sessions of 5 mice, and the 9 fluoxetine mice are 9 sessions of 6 mice.

**Main assumptions**
- Allen structures stand in for the paper's 39 regions.
- The n = 10 group is the control plus laser-power sessions.
- Scans are averaged before testing.
- Regions are compared with a t-test on animals or sessions.
- Rotations use a 5 mm radius for the motion measure.

**Questions for the paper's authors** (recorded as findings):
- the region masks
- the region test and its unit
- averaging before the test, or scans as rows
- which sessions form n = 10, 8 and 7
- the displacement formula
- how 2.6 to 1.7% was measured
- the Allen expression measure, and whether the 5-HT1F and 5-HT2A values are in the right order
- the non-responder rule

No questions were asked of a reader.

## 3. Protocol points

1. The prompt pins 1.1.3, but the protocol says to pin the version the paper cites (1.1.2). I used 1.1.3 and showed that only `CHANGES` and `dataset_description.json` differ.
2. There is no seed rule for a random step shared by all claims. I seeded the registration with the checksum of `grandjean-2019/registration`, plus four more seeds.
3. An outcome must follow the first seed even when the other four disagree. This decided the eYFP claim (`figs9e-no-response-without-chr2`); I followed the rule and flagged it.
4. No block reason fits a criterion that divides by a response near zero (`figs14`). I used `other`. Read literally, the criterion gives "not reproduced" (37 of 38 regions), so a verifier should look at this one.
5. Some criteria define no partial outcome (motion, `fig2b`, eYFP). I applied them as written.
6. It is unclear whether `assumed` applies when the claims file itself calls a choice an assumption. I set it for the region masks.
7. The ten-minute target does not fit 7.5 GB of scans with five registrations. I stayed under the 60-minute limit.
8. AFNI, FSL and BROCCOLI cannot be locked in a Python environment. I repeated their steps in Python and with ANTs, and recorded that as a deviation.
9. A major `data_missing` finding needs a cell that shows it. I pointed to the `sanity` cell.
10. The run stamp covers the README, so a wording fix there would force a full re-run. I left one lowercase "drn" in its table for that reason.

## 4. Runtime and failures

- The final run took 39 minutes and matched the development run exactly.
- Two earlier full runs disagreed with each other because the `random_seed` argument of the ANTs package has no effect. I now set the seed through the `ANTS_RANDOM_SEED` environment variable, and all results come from after that fix.
- Several results sit close to a threshold, mainly the region tests for restraint and fluoxetine and the DRN response in the short protocol. Treat those outcomes as fragile.
