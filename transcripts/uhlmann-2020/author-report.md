The attempt on Uhlmann et al. (2020) is finished: 23 of 25 claims are reproduced and 2 are blocked for missing data. The entry passes its checks and a clean run, and the handover package is built. Nothing is committed.

**The map claims are a limited test.** Zenodo 2621302 holds only the authors' own thresholded group T maps, with no participant images. Those outcomes show that the deposited maps match the paper's tables, but the group model was not rerun.

## 1. Outcomes

| Claims | Outcome | Main numbers |
|---|---|---|
| fig3b-threshold-agency, -self, -other | reproduced | F = 20.762, 7.524, 23.599, as printed |
| threshold-no-hand-identity-effect, threshold-no-interaction | reproduced | p = .671, .332 |
| slope-no-effects | reproduced | p = .398, .125, .320; sensitive to the fit (see section 2) |
| movement-duration-no-difference | reproduced | 1,229 and 1,240 ms, p = .820 |
| ownership-rating-self-higher, tables1-hands-distinguishable | reproduced | 7.61 and 4.83, t = 3.959; 2.74 and 1.70 |
| prep-threshold-no-effects, prep-slope-no-effects, figs1-prep-threshold-direction | reproduced | all p ≥ .157; 201 and 184 ms |
| table1-passive-over-active, table1-other-over-self, table2-interaction-parietal, -frontal, -temporal | reproduced (deposited maps) | every peak, T and cluster size as printed |
| passive-over-active-visual-areas | reproduced | 14 of 14 regions, the left cuneus by a single voxel |
| interaction-not-in-sensory-areas | reproduced | 0 of 39 local maxima in a sensory region |
| fig5b-interaction-pattern | reproduced | 8 of 8 clusters |
| figs2-overlap-with-agency, figs2-no-overlap-with-other-over-self | reproduced | 7 of 7 shares within tolerance; 0 shared voxels |
| tables2-precentral-over-baseline | reproduced (deposited maps) | T = 12.77 and 12.95 |
| table1-active-over-passive-none, table1-self-over-other | blocked, `data_missing` | no map of either reverse contrast |

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Missing images (major):** there are no participant images and no maps of the two reverse contrasts.
- **Wrong side in a file name (minor):** `MedFG_left.txt` belongs to a cluster that peaks on the right.
- **Excluded trial counted (minor):** participant 4's preparatory passive-other fit includes a trial marked as excluded. A refit gives 255.1 ms with it and 246.5 without; the deposited value is 255.2.

**Problems in the paper**
- The "slopes (standard deviations)" are derivatives at the threshold, as the dataset's readme says.
- One effect size in the supplement (0.089) is the partial eta squared, not the partial omega squared.
- Supplementary Table 2 prints one coordinate twice.

**Assumptions:** no outcome is marked as resting on one.

**Question for the paper's authors:** how were the asymptotes treated in Psignifit4, and did the options differ between fits? Every deposited fMRI threshold is within 1.4 ms of one of the two readings, but neither reading gives them all. It matters for the slopes: for hand identity, the standard deviations of my refits give p = .086 with free asymptotes and p = .048 with both fixed at 0. The deposited fits decide the outcome, as the claims file directs.

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Authors' own results as data.** The protocol does not say whether a deposited group map can test a claim whose criterion describes the full pipeline. I tested against the maps and recorded the limit as a deviation on each claim that uses them.
2. **Atlas as outside data.** The criteria need the AAL atlas, but the claims are marked `data: dataset`. The `with_labels` rules (a link claim and a missing-names finding) do not fit a standard atlas. I listed it under `inputs`, pinned to a commit, and checked it against every printed peak instead of adding a link claim.
3. **Refits that disagree with deposited fits.** The claims file makes the deposited fits decide, while the protocol asks for the outcome that all readings give. I followed the claims file and reported the disagreement.
4. **Slope definition.** The criterion asks for standard deviations, but the deposited slopes are derivatives. I tested both, and neither shows an effect.
5. **Assumptions written into a criterion.** The fig5b criterion states two assumptions about how the eigenvariates were extracted. The deposited eigenvariates made them unnecessary, so I did not set `assumed`.
6. **Finding kind.** No kind fits "a fit includes an excluded trial", so I used `other`.

## 4. Runtime and failures

The notebook takes 250 s, of which about 225 s is the 188 refits. The work finished at 01:06 UTC, and no claim was cut for time. The final notebook run had no failures. During development, one test script and one patch script failed and were fixed. I ran the full notebook twice, because I corrected two sentences after the first run.

The files are `entries/uhlmann-2020/` and `attempts/uhlmann-2020-01.yaml`; the handover package is in `executed/uhlmann-2020/handover/`.
