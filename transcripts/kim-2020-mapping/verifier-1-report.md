**Scope.** I read the notebook with its outputs and figures, `vagal.py`, the claims file and the paper text. I queried the SPARC API and read the file manifest and the subjects, samples and description sheets. I ran the helpers on synthetic inputs only and downloaded no images. The claims file has 65 claims; the notebook treats 32 as tested and 33 as blocked, with matching ids.

My outcomes for the 32 tested claims are 12 reproduced, 8 partially reproduced and 12 not reproduced. The other 33 are blocked.

## A. Outcomes

"Primary" means IsoData threshold, multiple 1.0, boundary as drawn.

| Claim | Outcome | Reason |
|---|---|---|
| fig1a-pirt-widespread | reproduced | All four groups are filled in all 3 animals (smallest 11, cell 23). The smallest group falls to 0 with Li or a 0.5 second-label threshold. |
| fig2b-pirt-trpv1-fraction | not_reproduced | Nodose is 75.8% and jugular 71.5%, against 31.5–44%. No setting brings either ganglion into range (cell 25). |
| fig2c-pirt-covers-trpv1-neurons | not_reproduced | Nodose is 48.9% pooled (59.3% by animal) and jugular 23.0%, against >85.5%. The highest value in any setting is 72.7% (cell 27). |
| fig2b-trpv1-tdt-immunoreactive-fraction | reproduced | Pooled values are 74.3% and 50.8%; animal means are 67.8% and 46.2%. All are in tolerance (cell 29). It fails with Li, IsoData x0.7 and both laxer second-label rules (pooled). |
| fig2a-nodose-jugular-ratios | partially_reproduced | Pooled ratios are 5.88, 4.68 and 1.98, none in tolerance. The order holds pooled and by mean shares, but not by mean of ratios (5.93 < 6.56) (cell 31). |
| fig2b-5ht3-trpv1-fraction | not_reproduced | Primary gives 55–58% under every ganglion reading, against 36–44%. Only the stricter x1.4 variant gets there (nodose 42.6%, all 43.6%) (cell 33). |
| fig2a-tac1-mostly-jugular | reproduced | The jugular share is 62.5% pooled and 65.6% by animal, and above half in every setting. One of four mice is at 25% (cell 35). |
| fig2-tac1-trpv1-overlap-jugular | partially_reproduced | The ratio is 0.154, 0.331 or 0.231 by reading, against 0.162–0.198. The TRPV1+ fraction is lower in nodose (14.6% vs 56.8%) (cell 37). |
| fig3a-diameter-overlap | partially_reproduced | The ranges overlap. The limits are 6.0 and 44.8 um, both out of tolerance, but they mostly reflect the 6–45 um size gate (cell 39). |
| fig3b-tac1-smaller | partially_reproduced | Tac1 is smaller than Pirt and 5-HT3 (p < 1e-5) but larger than TRPV1 by 0.68 um (cell 41). |
| fig3c-nodose-larger | reproduced | Nodose is larger by 3.0, 1.6 and 1.7 um, significant in all three ANOVA readings and every setting shown (cell 43). |
| fig3c-tac1-no-ganglion-difference | reproduced | Nodose is smaller than jugular by 1.3 um, so it is not larger (cell 45). |
| fig3de-trpv1-positive-smaller | not_reproduced | TRPV1+ somata are larger in both strains (+1.4 and +4.8 um), the opposite sign (cell 47). See B1. |
| fig3e-tac1-no-size-difference | not_reproduced | Adjusted p is 0.28 (a), 0.046 (b) and 0.012 (c). Two of three O4 readings reject, so the outcome depends on the reading. The criterion does not say how to combine them (cell 49). |
| fig3e-5ht3-trpv1-positive-larger | reproduced | +1.54 um, p < 1e-8 in every reading (cell 51). This is weak evidence: every strain shows the same sign, and B1 can produce it. |
| fig3f-trpv1-size-both-ganglia | not_reproduced | TRPV1+ somata are larger in both ganglia (+5.3 and +3.7 um) (cell 53). |
| fig6a-trka-jugular-trkb-nodose | reproduced | 71.2% of TRKA+ are jugular and 73.8% of TRKB+ are nodose (cell 57). This meets "more than half", but is far from "almost exclusively". |
| fig6bc-trka-trkb-little-overlap | not_reproduced | TRKB in TRKA+ is 29.8% pooled and 69.4% in nodose. TRKA in TRKB+ is 7.3% pooled and 21% in jugular. Neither reading is met (cell 59). |
| fig6b-trka-in-trpv1-tdt | partially_reproduced | Nodose is 6.4% (<7.7%). Jugular is 50.6%, against 54.9–67.1% (cell 61). |
| fig6c-trkb-in-trpv1-tdt | not_reproduced | Nodose is 67.2% (needs ≥74.7%) and jugular 6.4% (needs <1.1%), from one mouse. Looser thresholds would make it partial (cell 63). |
| fig6b-trka-in-tac1-tdt | partially_reproduced | 26.0% rises to 58.5% with TRPV1. The order holds but both values are out of tolerance (cell 65). |
| fig6c-trkb-in-tac1-tdt | not_reproduced | 15.4% overall, and at least 10.2% in every setting, against <8.8%. One mouse (cell 67). |
| fig6d-tac1-in-trka-jugular | not_reproduced | 41.0% pooled and 37.6% by animal, against 53.1–64.9%. Only Li pooled reaches it (cell 69). |
| fig6e-trpv1-in-trka-trkb | not_reproduced | Jugular is 77.6% (needs >81%) and nodose 29.7% (needs 72–88%). It would be partial with Li or a laxer second label (cell 71). |
| fig8-pirt-medulla-distribution | reproduced | All eight areas exceed REST in 4/4 mice and OUT in at least 3/4, including with regions moved (cell 75). |
| fig9-5ht3-medulla-distribution | reproduced | The five robust areas are labelled. No pair is out of order under any scaling or shift (cell 77). |
| fig10-trpv1-medulla-distribution | reproduced | All seven areas exceed REST in 6/6 mice, and OUT is below all five areas (cell 79). The evidence for 12N and for neurons is weak (B3, B4). |
| fig11-tac1-medulla-widespread | partially_reproduced | TS is 5/5, Pa5 4/5 and 12N 5/5, but Sp5 is 0/5 against the whole section (cell 81). See B5. |
| fig12ab-pirt-5ht3-throughout-nts | partially_reproduced | Pirt passes at every level and subnucleus. In 5-HT3, SolC at 0 um (2/4), SolG at −200 (2/4) and SolDL at −200 (1/4) are not labelled in most mice (cell 83). It is reproduced only if subnuclei are averaged into groups. |
| fig12-5ht3-low-in-dorsal-column | reproduced | 5-HT3 is lower in 4 of 4 structures under both readings, all scalings, all shifts and the other strain labels (cells 85, 91). |
| fig12-trpv1-medial-caudal | reproduced | All three tests hold in 6/6 mice under all medial groupings and scalings (cell 87). |
| fig12c-tac1-trpv1-overlap | not_reproduced | At 2x REST the shares are nTS 0.32, Pa5 0.27 and Sp5 0.41. nTS is lowest under only 1 of 5 thresholds, so reading (ii) fails (cell 89). |
| fig7-whole-mount-targets, fig7bc-ts-rootlets | blocked (data_missing) | The manifest has no cleared-medulla volumes. |
| fig13a-pirt-nts-subnuclei, fig13a-pirt-intrinsic-neurons, fig13b-5ht3-nts-subnuclei, fig13c-trpv1-nts-subnuclei, fig13d-tac1-intrinsic-neurons | blocked (data_missing) | There are no Nissl or high-magnification medulla sections. The intensity parts of 13a, 13b and 13c could be partly tested (B9). |
| fig15abc-trpv1-fibres-immunoreactive, fig15ac-intrinsic-neurons-not-immunoreactive, fig15d-tac1-trpv1-band, fig15f-tac1-pa5-immunoreactive | blocked (data_missing) | Every medulla sample is reporter only. |
| fig16a-trpv1-tdt-aav-efficiency, fig16b-tac1-tdt-aav-efficiency, fig16c-coinjection-coexpression, fig16-aav-specific-to-injected-afferents | blocked (data_missing) | There are no AAV or GFP ganglia. |
| fig17-trpv1-afferents-targets, fig17-trpv1-densest-dorsomedial, fig17-no-area-of-gfp-negative-fibres, fig17-contralateral-weaker, fig17cf-pa5-minor-population | blocked (data_missing) | There is no medulla from AAV-injected mice. |
| fig18-tac1-afferents-targets, fig18-tac1-rostrocaudal-extent, fig18-no-transsynaptic-gfp, fig19-trpv1-positive-negative-segregation, fig19g-pa5-trpv1-negative, disc-contralateral-mostly-trpv1, disc-area-postrema-trpv1 | blocked (data_missing) | Same as above. |
| fig20a-lung-afferent-counts, fig20b-lung-trpv1-terminations, fig20c-lung-tac1-terminations, fig20-lung-ts-entry, fig20-lung-no-pa5, fig20de-lung-tac1-branching | blocked (data_missing) | There are no lung-instilled mice. |

**Archive check for the blocked claims.** The manifest lists 19 medulla mice (`.nd2`), 13 anti-TRPV1 ganglion subjects and 4 TRK subjects, plus derivative conversions. The sheets name no virus, Nissl stain, clearing or lung treatment. Apart from B9, I found no testable part.

## B. Problems

1. **[affects a conclusion] Measured diameter depends on brightness** (`segment`, cells 41–53).
   - The outline is cut at one threshold per image, so brighter somata come out larger. In my synthetic test at 1.51 um/pixel, 12 um discs measured 10.3 um when dim and 15.0 um when bright; 8 um discs measured 6.3 and 11.4 um.
   - With identical size distributions and correlated labels, TRPV1+ cells came out 1.2 um larger. That is about the size of the Pirt, 5-HT3 and Tac1 differences.
   - The notebook's own check agrees. Diameter correlates with tdT brightness at 0.59 (Pirt) and 0.70 (TRPV1), and the 4.8 um TRPV1 difference shrinks to 0.3–2.0 um within brightness quarters.
   - Cell 47 runs that check for Pirt and TRPV1 only, not for 5-HT3 or Tac1. It most weakens fig3e-5ht3, fig3e-tac1, fig3de and fig3f, and may also affect fig3b and fig3c.

2. **[affects a conclusion] The size gate sets the fig3a limits** (`segment`, `dmin=6`, `dmax=45`). The observed extremes are 6.0 and 44.8 um in cell 39. Only 1.9% of somata fall outside 6.3–33 um. At 10x a 6 um soma is about 4 pixels wide.

3. **[affects a conclusion] "Labelled" means only brighter than REST (ratio > 1)** (cell 73).
   - The reticular formation between nTS and Sp5, a region not named as labelled for Pirt, 5-HT3 or TRPV1, passes this rule in all 19 mice, at 1.09–1.41 (cell 81). The rule therefore does not separate label from background.
   - TRPV1 12N is only 1.03 and 1.04 in two mice. 5-HT3 Sp5 is 1.14–1.19 at the rostral levels.
   - fig10 (12N) and the 5-HT3 part of fig12ab rest on this. The main fig8 and fig9 areas clear that background.

4. **[affects a conclusion] The spot count does not show neurons** (`spots`, cell 79). The threshold comes from REST, so bright fibre texture in DMX can exceed it. Counts are 3–10 spots per mouse in DMX, with no check by eye or against Nissl. The "intrinsic neurons" part of fig10 is not established.

5. **[affects a conclusion] Sp5 regions look misplaced** (`ROI`, figure in cell 73).
   - From +480 to −360 um the Sp5 ellipse sits in the interior. The bright superficial band lies outside it, clearly so in Tac1 and TRPV1.
   - Tac1 Sp5 over the whole section jumps from 0.59 at −360 to 1.93 at −720, where the ellipse definition changes. The Sp5 failure in fig11 may come from placement.
   - The "Sp5 side" variant also gives 0/5, but it averages a whole quadrant.
   - For fig12-trpv1 the same variant supports the result.

6. **[affects a conclusion] fig12c is dominated by misalignment** (cell 89). In the overlay, the Tac1 and TRPV1 Sp5 bands at −1080 um run side by side rather than overlapping. The sections were warped, not matched for size as the criterion asks. Reading (i), by eye, has a figure but no recorded judgement.

7. **[affects a conclusion] 20x TRPV1 images were not used for Figs. 2 and 3** (`ganglia_20x`, cells 28–53).
   - Samples 2, 3, 5 and 6 have 20x FV1200 fields with tdT and TRPV1, closer to the paper's method than the 10x Keyence set.
   - They are used only for the TRKA claims. TRPV1+ shares and diameters from them are never reported.
   - They bear on fig2b-trpv1, fig2-tac1 and the TRPV1 and Tac1 parts of Fig. 3.

8. **[affects a conclusion] Whole-ganglion 10x TRK images are left out without saying so** (`ganglia_20x`). All six TRK samples have 10x images. fig6a is a share between ganglia, yet it is computed from one chosen field per ganglion, so field choice affects it.

9. **[affects a conclusion] fig13a, 13b and 13c are blocked in full, though part is testable.**
   - Fig. 14, which these claims cite, plots mean native tdT per subnucleus for n = 5–8 mice, which fits the 2x series.
   - The notebook already has the values at −360 um over REST. Pirt SolC/SolG/SolDL/SolM are 5.8/6.1/5.1/2.8, against SolV/SolVL 1.5/1.2.
   - 5-HT3 SolC/SolG average about 2.9, against about 2.4 for the rest. TRPV1 SolC/SolG/SolDL are 7.1/8.9/4.2, SolM 5.1 and SolV/SolVL 2.2/1.6.
   - The stated group orders hold for these subnuclei. SolIM and the neuron parts remain blocked.

10. **[affects a conclusion] Outcomes depend on the threshold.** IsoData is a stated assumption, and cell 20 admits first results were seen while outlines were checked. fig2b-trpv1, fig2b-5ht3, fig3e-tac1, fig6c-trpv1, fig6d and fig6e change under listed variants. Counting by eye, the other O2 reading, was not done, and this is stated.

11. **[does not affect a conclusion] Double-label counts are not symmetric** (`find_cells`). In TRPV1 nodose, 86 cells are tdT+TRKB+ when found by tdT but 47 when found by TRKB (cells 63, 71). Using 86 of 158 gives 54%, still outside 72–88%.

12. **[does not affect a conclusion] Four medulla mice have conflicting strain labels** (cell 14). Using `subjects.xlsx` is reasonable; I confirmed the conflict for the three of these mice whose sample rows I printed. In cell 91, fig8 drops to 7 of 8 areas with the other labels, which would make it partial. M4MAR0601 is the least certain.

13. **[does not affect a conclusion] Obex offset** (`FIRST_SLOT`). The 320 um shift for two Pirt mice is an assumption supported by images, but no result is shown without it.

14. **[does not affect a conclusion] Sampling and group make-up.** "All levels" means seven levels, and 480 um is missing in five mice. The nTS mean includes SolC and SolG only from obex caudally, but SolM and SolV alone also rise caudally in TRPV1.

15. **[does not affect a conclusion] Few animals.** TRKB comes from one mouse per strain and TRKA from two. Pirt and 5-HT3 medulla have 4 mice each, against 8 and 6 in the paper. The notebook states this.

**Checks that passed.** `anova_sidak` matches a hand calculation. The field selection picks the right channels. Numbers derive from loaded data, and no training or test split exists to leak. I found no misreading of the paper in the claims file, but two criteria are ambiguous: fig3e-tac1 (how to combine O4 readings) and fig12ab (each subnucleus or group means).

## C. What I could not check

- **Segmentation accuracy.** Only four small overlays are shown. Enlarged crops with outlines, plus a hand count on a few images, would allow it.
- **Size claims without the brightness bias.** Diameters at half of each soma's own maximum, and the brightness-quarter check for 5-HT3 and Tac1, would settle B1.
- **20x results.** TRPV1+ shares and diameters from samples 2, 3, 5 and 6 would test fig2b-trpv1, fig2-tac1 and parts of Fig. 3.
- **Boundary lines and medulla regions.** Both were placed by eye, and regions are drawn for one mouse per strain. Overlays for all 24 ganglion images and all 19 mice would allow a check.
- **Sp5 in Tac1.** A region that follows the superficial band at each level would show whether the fig11 failure is real.
- **Neurons in DMX and 12N.** Full-resolution crops with detected spots marked would allow a judgement.
- **Obex offset.** The medulla results with `FIRST_SLOT` set to 0 would show its effect.
- **Figure-only values.** The paper's bars and curves were not supplied, so I could not compare against them.
