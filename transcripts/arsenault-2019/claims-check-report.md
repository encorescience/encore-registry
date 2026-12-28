I checked `claims/arsenault-2019.yaml` against the paper, made nine corrections, and marked the file ready for an attempt (`ready: true`). Nothing was committed.

**Checker result:** `claims/arsenault-2019.yaml: 20 claims, 20 quotes, 23 statistical values, 1 problems`. The one problem is the p-value 1.73e-6 in fig4g-c-criterion-interaction, which the tool can't parse. It is printed as "p = 1.73*10 –6" in the Methods, section "Experiment 2 analysis of c-criterion data", and I confirmed it there.

**Changes, by claim:**
- **fig1-detection-response:** the statement said "all stimuli evoked" a response. The paper runs one signed-rank test on all 23,538 trials pooled, so the statement now says that.
- **fig1b-reward-probability-effect** (also fig1b-all-pairs-differ and fig1-all-sessions): the criterion said the Methods use normalized MUA, but the Methods say only "mean MUA"; Fig. 1b is what shows normalized values. Normalized and raw MUA are now listed as two readings.
- **suppfig2-pitv-interaction:** the statement now includes the paper's finding that no interaction was significant for control-field presentations. The criterion already required this.
- **fig2e-paired-vf-increase:** the run count now gives both figures for M2: 78 in the Fig. 2 legend, 74 in the Methods.
- **fig2d-control-vf-no-change:** the cluster size is given as an area (40 mm²), but the maps are 1 mm³ voxels. Both readings are now named: 40 voxels in the volume, or 40 mm² on the flat map. The same applies to Experiment 3's 30 mm².
- **fig3-searchlight-pitv-post:**
  - I removed the statistic p = 0.0225. It is a threshold, not a result: the chance of a 25-voxel cluster under the null. The pre-association analyses, which found no cluster, have similar values.
  - Shuffling labels within runs or across runs could change the null, so both are now equal readings. Before, one was the main choice and the other a variant.
- **exp2-parathreshold-dprime-level:** the paper's range of 3 to 4, widened by 10% at each end, is 2.7 to 4.4. The expected value is now centre 3.55 with tolerance 0.85; the file had 3.5 and 0.9, which gives 2.6 to 4.4.
- **fig5b-exp3-paired-vf-increase:** the criterion required the cluster to be in the contralateral hemisphere, which the text never states. The hemisphere is now reported, not required. The run counts now also give the Methods' numbers, which differ from the Fig. 5 legend.

**What remains open:**
- In Supplementary Table 2, five of the six Friedman results can't be matched to their phase and measure from the extracted text, and no PDF renderer was available to read the table.
- I read none of the figures as images (Figs. 2 to 5, Supplementary Figs. 2 and 4), so I couldn't check the cluster locations they show.

Every main finding has a claim, and every claim comes from this paper.
