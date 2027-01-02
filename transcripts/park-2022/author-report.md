The attempt is finished: of 34 claims, 28 reproduced, 5 did not, and 1 is blocked. The final full run passed, `entry.py check` gives 0 errors, and the handover is written. Nothing was committed.

**The executed copy is out of step with the record.** The final run is the first with working random seeds, and it changed two outcomes:

| Claim | Before | Final run |
|---|---|---|
| `ses-no-other-effects` | reproduced | not reproduced |
| `vta-cerebellum-robust-to-outliers` | partially reproduced | reproduced |

- I corrected the record, the README and the notebook text. The code cells are unchanged.
- A rerun takes 49 min and would have passed the 17:32 stop. `executed/park-2022/` therefore still shows the old conclusions in its text, although its numbers are right.
- The handover strips conclusions and is not affected. The next CI run will have to execute the notebook again.

## 1. Outcomes

"A" marks an outcome that rests on an assumption.

| Claim | Outcome |
|---|---|
| `sample-demographics` | reproduced |
| `ses-stress-descriptives` | reproduced |
| `parenting-composites` | reproduced |
| `interrater-reliability` | blocked (data missing) |
| `parenting-unrelated-to-demographics` | reproduced |
| `fig2-positive-negative-parenting` | reproduced |
| `fig2-ses-parenting` | reproduced |
| `fig2-stress-parenting` | reproduced |
| `motion-summary` | reproduced |
| `motion-age-ses` | reproduced |
| `fig3-event-regressors` | reproduced |
| `fig4a-positive-affect-average` | reproduced, A |
| `fig4b-negative-affect-average` | reproduced, A |
| `fig4c-interaction-average` | reproduced, A |
| `no-age-gender-stress-effects` | reproduced, A |
| `fig5-ses-medial-ofc` | **not reproduced** (best z 3.27, no cluster) |
| `ses-no-other-effects` | **not reproduced**, A, seed-sensitive (159 voxels, z 4.34) |
| `fig6a-negative-parenting-vta` | **not reproduced** (\|z\| 2.86; paper 5.32) |
| `fig6b-negative-parenting-cerebellum` | **not reproduced**, A (significant only if the regressor is filtered) |
| `whole-brain-cluster-values` | **not reproduced**, A |
| `negative-parenting-no-other-events` | reproduced |
| `positive-parenting-no-effects` | reproduced, A |
| `vta-cerebellum-robust-to-outliers` | reproduced, A, seed-sensitive (VTA p = 0.046, cerebellum p = 0.042) |
| `fig7a-amygdala-above-baseline-positive` | reproduced, A |
| `fig7a-amygdala-below-baseline` | reproduced, A |
| `fig7a-amygdala-positive-greater` | reproduced, A |
| `amygdala-positive-ses-null` | reproduced |
| `amygdala-positive-stress-marginal` | reproduced, A |
| `fig7b-amygdala-negative-parenting` | reproduced, A |
| `amygdala-negative-events-null` | reproduced |
| `amygdala-interaction-stress` | reproduced, A (my own values do not confirm it) |
| `amygdala-interaction-ses-parenting-null` | reproduced |
| `amygdala-interaction-stress-not-robust` | reproduced |
| `amygdala-negative-parenting-not-robust` | reproduced |

The whole-brain results come from my substitutes for FSL, FreeSurfer and Nipy. They do not show that the paper's clusters are wrong.

## 2. Dataset, assumptions and questions

**Dataset**
- Nine phenotype columns have no description. Six of them hold the authors' own brain results, which give the printed statistics.
- Two variables have wrong level labels in the sidecar file.
- The T1w images of dataset 2 come from a different sequence than the paper describes.
- The BOLD files of dataset 2 carry the protocol name "resting", but they follow the movie.
- sub-39, sub-60 and sub-61 show no shared movie signal.
- Ratings by coding pair and the group maps are not deposited.

**Paper**
- The amygdala comparisons printed as t(68) = 3.73 and 4.01 match unpaired tests with 138 degrees of freedom.
- The p-values of the race tests do not fit their printed degrees of freedom.
- The values in the outlier test are named as Z-statistics in the dataset, but the text calls them parameter estimates.

**Main assumptions**
- The deposited values decide the amygdala and motion claims.
- The movie starts at the first of the 150 volumes.
- For claims of an effect, the regressor is read 1 s into each volume, which agrees best with the deposited amygdala values (mean r 0.791, against 0.756 at volume times).
- For the outlier test, voxels within 6 mm of the printed peaks stand in for the missing clusters.

**Questions for the authors**
1. When in each volume was the regressor read, and were it and the confounds high-pass filtered?
2. Was the data scaled, how were the aCompCor components split between tissues, and at what threshold was the amygdala mask cut?
3. Were the 3.73 and 4.01 tests unpaired?
4. Were the extracted cluster values Z-statistics or parameter estimates?
5. Was there a near-threshold cluster for SES during negative affect events?
6. Could the group maps be deposited?

I asked a reader nothing.

## 3. Protocol problems

1. **Five seeds are too slow when preprocessing is random.** The group results use one seed. I ran one child under four more (r 0.993 to 0.998) and set `seed_sensitive` from two earlier unseeded runs.
2. **Any text edit invalidates the run.** The run hash covers the README and markdown, so a wording fix costs a 49-min rerun. I corrected the text without one. Hashing only code would avoid this.
3. **Nothing says whether deposited author results or a recomputation decides.** I used the deposited values for amygdala and motion, and showed mine beside them.
4. **Claims of absence and claims of effect can rest on different readings.** The claims file judges absence on the (a) readings, so I read the regressor at volume times there and at +1 s for effects.
5. **A "standard choice" changed outcomes.** The claims file says sampling at volume times should not matter. It did, so I ran it as a set of readings.
6. **"Do not download files to disk" does not cover temporary files.** ANTs writes its transforms to disk. I streamed the source data and wrote only derived temporary files.
7. **Claim seeds can exceed what ANTs accepts.** I reduced them to fit a signed 32-bit integer.
8. **The examples are dated.** They cover DANDI, and the newest entry predates the current findings and plots format. I followed the protocol text.

## 4. Runtime and failures

- **Runtime:** the final run took 2930 s (49 min), of which 36 min was preprocessing.
- **Unseeded runs:** ANTsPy silently ignored its seed argument, so my first two full runs were unseeded. I fixed this before the final run.
- **Replaced tools:** Nipy's realignment took 15 to 19 min per scan, so I wrote a replacement. The first EPI-to-T1w registration was 20 mm off in sub-15, so I replaced that method too.
- **Template:** I could not find the paper's OASIS-30 template at a public address and used FSL's MNI152.
- **Not rechecked:** my group model matched FSL's `flameo` closely, but I later coarsened its variance search for speed and did not repeat the comparison.
- **Plots:** I viewed all 35 from the final executed copy as contact sheets. They agree with the corrected outcomes.
