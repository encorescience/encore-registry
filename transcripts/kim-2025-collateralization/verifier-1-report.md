# Verifier report, round 1: kim-2025-collateralization (DANDI:001514/0.250712.1457)

**Outcomes over the 34 claims:** 14 reproduced, 7 partially reproduced, 11 not reproduced, 2 blocked.

"Main" is the notebook's pre-declared reading. "n of 16" counts its density readings.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| first-stream-common-targets | reproduced | All 7 targets exceed all 4 unlabeled regions at the three sites in 15 of 16 readings [17]. The dStr margin is the narrowest (21.9 vs 14.3), and sub-ATI3 (4 of 7) and sub-IH23R21 (2 of 7) do not show it individually. |
| first-stream-unlabeled-regions | reproduced | The contrast criterion holds in 15 of 16 [19]. It shows lower labeling, not absence: Ent-L is 0.25 to 0.33 of the targets' mean, and 35% of the area in sub-OU23A10. |
| first-stream-cea-stria-terminalis | reproduced | Reading (b) holds at all 3 sites and every threshold (27.5/15.9, 37.6/28.7, 42.5/27.1). Reading (a) fails everywhere (30 to 40% in the stria) [21]. See B4. |
| first-stream-cortex-striatum-reciprocal | reproduced | 14 of 16 [23]. Part (1) is marginal (IL 15.6 vs Ent-L 14.3). By my recomputation from the printed table, it fails if sub-OU23A5 is dropped. |
| collateral-weaker-than-infusion-site | partially_reproduced | Main: (b) holds for AIC and dStr but not mPFC (15.7 vs 16.5 and 18.3); (a) holds for AIC only [25]. Three of the four gray-value readings give reproduced. |
| fig4-midline-thalamus-strategy1 | reproduced | Bodies are found at every site and in all three nuclei, with IAM highest by count and per area at thresholds 6, 8 and 12 [27]. The IAM circle was placed on the densest cluster, so that part is partly circular. |
| fig4-no-thalamic-label-strategy2 | not_reproduced | Bodies are detected in 5 of 6 rats (56 in sub-ATImPFC1). The images show cells with processes in sub-ATImPFC1 and sub-IH23R21 [29]. This rests on morphology, not on the colour check (B1). |
| fig4-collaterals-persist-strategy2 | partially_reproduced | Counts are 5, 5 and 4 of 5; BNST-L after dStr (5.4) is below Ent-L (12.7) [31]. The coarse reading gives not reproduced. There are 2 rats per site. |
| vsbc-little-collateral-labeling | reproduced | All 9 regions are lower, and only sub-OU24A2 has the NLOT deviation; 11 of 16 [33]. The AIC margin is small (2.0 vs 3.1). |
| vsbc-low-in-infused-and-rhinal | reproduced | vSBC 4.5, vHip 2.5 and Ent-L 13.4 are all below the lowest infused region, 15.7 [35]. It becomes partial if SLM is included in vHip. |
| fig5cd-lacunosum-moleculare | reproduced | SLM has the highest mean (35.8) and is highest in 2 of 3 rats [37]. This depends on circles re-placed after the first result (B5). |
| vmh-intermediate-labeling | partially_reproduced | VMH > vSBC is solid. "Below every first-stream group" holds in main (b) by 16.15 vs 16.43 only, in 7 of 16 readings and in no gray reading [39]. Applied to the main reading alone, the criterion gives reproduced. |
| vmh-collaterals-md-bnst | reproduced | 16 of 16 [41]. sub-IH23R37 has little BNST-M label (4.9). |
| fig5hi-bnst-medial-vs-lateral | reproduced | Ratio 2.63, 2 of 3 rats, pooled first stream 0.47 [43]. It fails with dL as BNST-L, but the Methods name vL. |
| fig5g-vmh-cea-labeling | reproduced, weakly | Share outside is 78.9% vs 59.6 to 69.9% [45]. The images of sub-IH23R34 and sub-OU24I8 show fibres across the CeA. The numbers are poor evidence (B4). |
| mixed-anova-site-and-location | partially_reproduced | Location and interaction p < 0.001; site F(4,13) = 1.85, p = 0.18. Site stays non-significant with all 20 rats [49]. |
| nonparametric-site-and-location | reproduced | H = 20.15, Friedman 102.44, H = 224.0, all p < 0.001 [52]. The site test treats 357 region values as independent; on 20 rat means p = 0.13. |
| fig3-twelve-of-eighteen-regions | partially_reproduced | 9 of 18, with 7 of the paper's 12. The quarters reading gives 15 of 18, with all 12, but 15 is outside tolerance [54]. |
| fig3-seven-of-eighteen-corrected | not_reproduced | (a) 2 regions, 1 of the 7; no reading reaches 4 of 7 [56]. The quarters reading was not run (B3). |
| fig6-multiple-labeled-neurons | reproduced | RR+FB 433 (chance 134), RR+CTB 271 (96), all three 120 (28); all above chance at all 9 settings [60]. |
| fig7a-nlot-mpfc-nac | not_reproduced | 53.6% and 51.6% vs 25%; chance about 20% [62]. |
| fig7b-nlot-mpfc-dstr | not_reproduced | 46.0% and 51.1% vs 36.9 to 45.1 [64]. This depends on the pixel size (B2). |
| nlot-collateralization-pooled | not_reproduced | 34.6/42.8% vs 23%; 42.1/41.8% vs 24% [66]. |
| fig7c-ipac-mpfc-nac | not_reproduced | 57.8% and 57.2% vs 41.4 to 50.6 [68]. |
| ipac-collateralization-pooled | not_reproduced | 42.2% and 42.8% vs 28%; 0 of 9 settings [70]. |
| table1-first-stream-pairs | not_reproduced | 3 and 2 of 18 within tolerance, at most 6 at any setting [72]. |
| figs4-branching-more-in-bl | partially_reproduced | BL is highest in 6 of 6 rats and both Wilcoxon p = 0.031, but Kruskal-Wallis p = 0.185 [75]. BL stays highest after I corrected for chance. |
| first-stream-cells-anterior-bl | reproduced, reading (b) only | Counts: all three p = 0.031 at main, for both field sets. The BM test fails at 5 of 10 settings. Reading (a) is partial (posterior BL p = 0.31) [77]. |
| fig7d-vmh-bnst-cea | not_reproduced | BNST 17.4/23.8% vs 37%; CeA 14.6% vs 1%, where chance alone is 8 to 9% [79]. |
| fig7e-vmh-bnst | not_reproduced | 15.2% and 18.2% vs 35%; chance 14% [81]. |
| fig7f-cea-bnst | not_reproduced | 20.9% and 21.2% vs 8%; chance 12% [83]. |
| figs5-branching-more-in-bm | partially_reproduced | (a) holds in sub-OU24R17 only, (c) in sub-OU24R12 only, and (b) fails [85]. |
| third-stream-cell-distribution | blocked (other) | The archive has only 4X slides for these 3 rats and no confocal files. In [88] the intermediate BL is 34 to 41% solid label, and many marks sit on fibres. See B9. |
| figs1-serotype-somatic-labeling | blocked (data_missing) | I checked the archive. It has 995 files and only the 20 viral rats of Table S2. The README names AAV1 at 3 weeks for strategy 1 and no AAV9. No part of the criterion can be tested. |

## B. Problems

1. **[affects a conclusion] Cell 29, wrong bead colour.** The comment says "retrobeads are red and EYFP green". The paper mixed **green** retrobeads into the retro-AAV infusate (Methods, Viruses; Figure S2 legend).
   - Green bodies in strategy 2 thalamus could therefore be bead-filled cells, and the RGB check excludes nothing.
   - The outcome stands only because some cells show filled processes. The bodies in sub-IH23R24 CMT, without clear processes, are not secure.
   - Beads could also add signal at the infused regions of strategy 2 rats. That matters for collateral-weaker-than-infusion-site and the "retro" weighting.

2. **[affects a conclusion] `tag_um`, cells 8 and 64, pixel size.** Six rats have a TIFF tag of 0.621 um and a sidecar value of 0.478 um, and the notebook uses the tag.
   - The BL-area argument is weak: 0.64 or 0.38 mm2 against 0.52, and not matched for level.
   - With the sidecar value, fig7b gives 43.8%, which is within tolerance. The notebook prints this without a tolerance flag.

3. **[affects a conclusion] Cell 56, reading not run.** The corrected-threshold claim uses the p-values of the 12-of-18 claim, which allow one value per sampled area. That reading gave 15 significant regions in cell 54 but was never carried into cell 56. It could plausibly reach 4 of the 7 named regions, which would be partial. Quarters of one circle are also not independent sampled areas.

4. **[affects a conclusion] Cells 21 and 45, stria outline.** The 180 um strip does not follow the bundle.
   - In sub-123, sub-CL5 and sub-100 the line runs along the bundle's lateral side and leaves labeled bundle outside. This biases reading (a) of the first-stream claim downward.
   - In sub-OU24I8 the strip covers 1.8% of the CeA circle, so "98% outside" is geometric. Without that rat, the VMH share outside is about 69%, below AIC (69.9%).
   - For reading (b), the notebook takes the ratio of group means. The mean of the per-rat ratios is about 0.87 for VMH and 1.03 for AIC, so VMH is above only 2 of 3 groups.

5. **[affects a conclusion] Cell 37, circles moved after the result.** The first circles give not reproduced (SLM not highest in the mean, 1 of 3 rats). The replacements give reproduced. The correction is disclosed and looks anatomically justified in the image, but it was made after seeing the outcome. In sub-OU24A12, Or (60.1) nearly equals SLM (63.5), which weakens "sole exception".

6. **[affects a conclusion] `detect` and `match`, cells 58 to 85, detector not validated.**
   - It finds 1061 VMH cells in three fields of sub-OU24R12 (paper 399) and 597 in sub-OU24R17 (paper 201).
   - It finds 2612 blobs in a channel whose tracer sub-OU24R12 never received; 11 to 14.5% of real cells "overlap" with them.
   - Overlap is at chance in sub-OU24R12 (15.2 vs 14.1) and sub-IH23R29 (11.5 vs 10.0).
   - Chance alone exceeds the 1% target of fig7d, so this method could not confirm that value. The eleven tracing percentages show that this detector disagrees with the paper, not that the paper's counts are wrong.

7. **[affects a conclusion] `densities`, weighting has almost no effect.** The paper says EYFP was consistently dimmer. Here infusion brightness is 2.54 vs 2.43, a factor of 1.05. Brightness is divided by section background, and any clipping at 8 bits would compress it. Per-rat weighting ("a") changes several outcomes. With site = "retro" it sets every infused region to the same value (36.5), so vsbc-low-in-infused-and-rhinal and collateral-weaker reading (a) are not meaningful there.

8. **[affects a conclusion] Cell 14, choice of measure.** The paper describes "intensity values", yet area fraction is the main reading. Gray value changes collateral-weaker (to reproduced) and vmh-intermediate (to partial). Gray was not crossed with thresholds or pixel size, except in cell 31.

9. **[does not affect a conclusion] Cell 88, incomplete support for the block.** Counts are given for BL only, with no LA or BM and no dorsomedial/ventrolateral split. The anterior and posterior levels are only 0.3 to 11% solid, so presence in each nucleus might have been testable there.

10. **[does not affect a conclusion, as far as can be checked] Cell 3, fields left out.** "All fields" is 53 of 62, with no reason given for the other nine: sub-OU24R10 S7a; sub-IH23R26 S6c, S8d, S8e, S8f; sub-IH23R31 S7c, S7d, S7e, S7f.

11. **[does not affect a conclusion, as far as can be checked] `placements.py`, unblinded placement.** Regions and levels were set by eye on images that show the label. Each region is one circle on one section, with no atlas or second placement. The sub-OU23I2 PL circle and its mirror are only 176 um apart, so it crosses the midline.

12. **[does not affect a conclusion] `_axon_rat`, saturation not reported.** The `sat` column is computed and never printed. The sub-123 NLOT panel in cell 19 looks clipped.

13. **[does not affect a conclusion] Claims file.**
    - Every quote matches the paper's text.
    - The header says retrobeads mark the infusion site but omits that they are green, which is the source of B1.
    - The criterion for first-stream-unlabeled-regions tests "lower", not "absent", as the file itself says.

**Checks that passed**
- The ANOVA code matches textbook sums of squares on balanced synthetic data, and it returns the notebook's F values from the printed table.
- `ridge`, `match` and `detect` behave as described on synthetic inputs.
- Apart from the PL case in B11, each rat's circles stay on one hemisphere.
- The tracer channel files of each field have equal sizes.
- There is no model training, so no leakage question arises.

## C. What I could not check

- **Region placement.** Only a few crops are shown. A contact sheet of every circle and nucleus outline, with the assigned level, would allow it.
- **Detector accuracy.** Needed: detections drawn on crops for each tracer and rat, with precision and recall against a hand-marked sample.
- **Channel alignment.** Overlap at chance in two rats could come from misregistration. A plot of match rate against shift, from 0 to 20 um in each direction, would show it.
- **Pixel size.** Soma diameters per rat under both scales, or a level-matched BL area, would settle B2.
- **The overlay files (acq-4).** The README says these were "used to quantify the number of labeled cells". The notebook does not say whether they carry count marks. One displayed overlay would answer this.
- **Thalamic bodies in strategy 2.** High-zoom crops of every detected body would separate EYFP-filled cells from green beads.
- **Saturation.** The `sat` column by rat and region, including the BLA circle, would show how far the gray readings and weights are clipped.
- **The per-area reading of the corrected claim.** The 18 quarter-based p-values from cell 54 would decide B3.
- **"Fixed before results".** The notebook states this for the main density reading, the cell threshold and the placements. Nothing in the materials lets me confirm it.
