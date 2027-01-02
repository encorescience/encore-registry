**Verifier report, round 2: Park et al. (2022), ds004228 v1.0.1**

The claims file and the attempt record each have 34 claims. The record gives 27 reproduced, 1 partially reproduced, 5 not reproduced and 1 blocked. Cell numbers are zero-based indices in `reproduce_park_2022.ipynb`; "seeds" means `seeds.ipynb`.

## 1. Outcomes and assumptions

**I agree with all 34 outcomes.** The three I disputed in round 1 now match the printed outputs:
- `fig3-event-regressors`: not reproduced (cell 30, 90 s against 91 s).
- `ses-no-other-effects`: reproduced (cell 75, 0 of 5 maps at volume times).
- `vta-cerebellum-robust-to-outliers`: partially reproduced (cell 93, cerebellum p = .040, VTA p = .20).

**Fragile outcomes.** I agree with these only because the claims file judges absences on the (a) readings.
- `positive-parenting-no-effects`: one of three seeds gives a cluster at volume times (seeds cell 5).
- `ses-no-other-effects`: the cluster appears at +1 s under all three seeds. It also appears at volume times without the three weak-signal children, or with scaled images.
- `no-age-gender-stress-effects`: clusters appear under O3b, O4b and two +1 s combinations. Under seed + 2000 they appear at O3b and at +1 s.

**Assumptions.** Fifteen outcomes have `assumed: true`, and all fifteen assumptions are reasonable.

| Outcomes | Assumption | Stated? |
|---|---|---|
| fig4a, fig4b, fig4c | Movie starts at volume 1; Harvard-Oxford atlas names the regions | Yes |
| ses-no-other-effects | Regressor read at volume times | Yes |
| fig6b, whole-brain-cluster-values | Regressor not filtered (O3a) | Yes, in the notes |
| vta-cerebellum-robust | 6 mm voxels used; volume times | Yes |
| Six amygdala claims | Deposited columns decide | Yes |
| no-age-gender-stress, positive-parenting | O3a and volume times | Only indirectly; neither entry says in words what is assumed |

**`assumed` is missing from three outcomes.** The record marks amygdala claims as assumed because "readings computed here give a different outcome". The same is true of these, by the record's own notes:
- `amygdala-interaction-stress-not-robust`: p = .041 at volume times, and three readings below .05 at +1 s (cell 125).
- `motion-summary`: would be partial when computed here (cell 48).
- `motion-age-ses`: would be partial when computed here (cell 51).

The README and Summary tables need the same change.

**Claims file.** I found no place where it misreads the paper.

## 2. Sentences the numbers do not support

**Notebook conclusions and Summary**
- **Cell 134:** "clusters near the size needed appear under other readings or other seeds". The SES clusters have 203 to 213 voxels where about 157 are needed (cell 75), and 233 and 247 under the other seeds. One gender cluster has 226 where 156 are needed (cell 68). These are well above the size needed.
- **Cell 134:** "The cerebellar one is significant if the event regressor is high-pass filtered". This is too strong. It fails at +1 s with O3b (146 of 148 voxels, cell 81) and under O3b with seed + 2000 (seeds cell 5). Cell 82 and the record say this correctly.
- **Cell 94 and the record's note:** the VTA "is [significant] when the regressor is read 1 s later (p = 0.035)". Both omit that the other two seeds give p = .12 and .16 at +1 s. Seeds cell 6 does say so.
- **Cells 111 and 129 and their notes:** "as printed". The t values are −1.80 and −1.47; the paper prints −1.81 and −1.48. The p-values match.

**Attempt record**
- **All 11 amygdala claims:** O1 to O4, O7 and O8 "are run on the values computed here and shown". Cells 98 to 128 show only O7 and O8, at volume times and +1 s. For O1b to O4b, only the correlation with the deposited values is printed (cell 44), not the claims' tests.
- **`vta-cerebellum-robust-to-outliers`:** outliers counted here "are shown as a variant and change no outcome". Cell 93 does not run that variant.
- **Whole-brain claims:** each seed "adds about 16 minutes". Seeds cell 3 prints 69.2 minutes for two seeds. Seeds cell 0 repeats the claim. It is the stated reason for not running five seeds, so it should be corrected.
- **`no-age-gender-stress-effects`:** "a fourth seed gave clusters for age and for stressful life events". No output shows this, as the record admits, yet `seed_sensitive` rests on it. The note omits the printed evidence: seed + 2000 has a stress cluster under O3b (203 voxels) and at +1 s (160).
- **`positive-parenting-no-effects`:** the note omits the 183-voxel cluster at +1 s under seed + 1000.
- **Finding 5:** sub-39, sub-60 and sub-61 "all with much motion". No cell prints these children's motion. Cell 42 repeats it.

**README**
- `seeds.ipynb` "takes about 55 minutes". It printed 73.3 minutes (seeds cell 5).

**Other text**
- **Cell 32:** "one child is run under four more seeds". Cell 33 only repeats the same seed for sub-01.
- **Cell 0:** +1 s is shown "for every claim, alone and with O1b, O2b and O3b". The amygdala claims show +1 s alone.

Every other number in the conclusions, Summary, README and notes that I checked agrees with the outputs.

**My round-1 reasons in the record.** They are mostly faithful to my wording, and the three disagreements are correctly marked against the earlier record. Three defects:
- The reason for `interrater-reliability` says "see below", which points to nothing in the record.
- B4's sentence on `amygdala-interaction-stress` is attached to both motion claims, where it does not belong.
- B6, B7 and B9 are not recorded as my points, although the analysis addresses them.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, split timing | Resolved. Volume times decide effects and absences alike. |
| B2, stability and stale text | Mostly resolved. The stale text is gone, the same seed gives a difference of 0.0 for one child (cell 33), and two more seeds are run. Five were asked for. |
| B3, O3b with +1 s | Resolved (cells 81, 84). |
| B4, deposited values decide | Resolved in the text; the three missing `assumed` flags remain. |
| B5, OFC column on SES | Resolved (cell 72, t(64) = 4.76). |
| B6, substitutes | Disclosed, including the fMRIPrep derivative. It remains a limit on the failures. |
| B7, small departures | Resolved. They are disclosed, and the covariate variant is shown for the group maps. |
| B8, lenient region rule | Resolved. For fig4a the named regions barely stand out (16% against 12%). |
| B9, three weak children | Resolved with the n = 67 variant, which changes `ses-no-other-effects`; this is stated. |
| B10, sign of z | Resolved. |
| Missing second in the events | Resolved as far as the file allows (cell 30). |
| `flame1` check | Resolved (cell 55, largest difference 7.8e-04). `clusters` is still not compared with FSL. |
| Bootstrap on timing | Resolved (cell 44). |

**What remains and bears on a conclusion**
1. The three missing `assumed` flags.
2. The Summary's wording on fragility and on the cerebellar cluster.
3. Only three seeds were run, with an incorrect time given as the reason. `positive-parenting-no-effects` is the outcome most exposed.
4. The seed dependence of the VTA result at +1 s is missing from cell 94 and the record.
5. The failures for fig5, fig6a and fig6b cannot be separated from the software substitutes. This is stated.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to `critical`.** None gives `versions` or `fixed_in`.

The one `major` finding is number 1, the undocumented columns:
- Cell 131 shows the nine columns without an entry and the three misnamed entries.
- It does not show the rest of the statement. The t(64) = 4.76 is in cell 72, the cerebellum and VTA assignment in cell 93, and the match with the printed statistics in cells 98 to 128. The finding should name those cells.
- I would rate it `minor`. The gap is evident, the names are suggestive, and the printed statistics identify the columns. `major` is defensible because the amygdala claims rest on that identification.

## 5. Plots

I opened every image in the claims' cells, those in cells 36, 38, 41 and 44, and the one in seeds.

**Misleading**
- **Cells 98, 104, 107, 110, 113, 116, 119, 122, 125, 128:** the "computed here" points are at +1 s only, although the notebook says +1 s decides nothing. In cell 98 the computed interval for positive affect excludes zero, while at volume times the two-sided p is .11. Volume times should be plotted too.
- **Cell 41:** the title "All runs follow one movie on one clock" contradicts three flat lines in the plot and finding 5.

**Hard to read**
- **Cell 16:** the legend covers a data point at about age 11.
- **Cell 122:** the legend covers points in the SES panel.
- **Cells 72, 78, 81:** the maps are small, and the colored voxels (|z| > 2) are not marked as non-significant.

**Missing where one would help**
- **Cell 81:** no O3b map, although the outcome depends on that reading.
- **Cell 93:** the deposited VTA and cerebellum values, which give the paper's statistics, are not plotted.
- **Seeds cell 5:** the main notebook's seed is not shown beside the other two.
- **Cell 101:** has no plot of its own and correctly refers to cell 98.
- **Cell 131 (finding 1):** a list of names, so no plot is needed.

The remaining plots agree with the printed numbers.
