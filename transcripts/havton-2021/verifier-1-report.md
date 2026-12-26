**Round 1 verifier report: Havton et al. 2021, SPARC:225 v1**

The claims file has 30 claims. The notebook tests 8 and blocks 22. I agree with every block. My outcomes for the tested claims are 7 reproduced and 1 partially reproduced.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2-cervical-em-preservation | partially_reproduced | Cell 38 shows axonal membranes, neurofilament or microtubule texture, and mitochondria in both required donors (027-2, 021-1). Myelin is dense, but I see no convincing compact lamellae, and the smallest resolvable period is 17.5 nm. I cannot identify a distinct basal lamina. That is three of five structures. |
| fig2d-cervical-unmyelinated-interspersed | reproduced | Unmyelinated axons outnumber myelinated in all 7 ROIs (cell 27; closest are 259 vs 119 and 321 vs 149). 76 to 91% lie inside the myelinated fibers' hull. |
| fig3abc-abdominal-sparse-myelinated | reproduced | Cell 29: fibers are present in all 5 samples and the largest area share is 13.1% (limit 50%). Median density is 8.5 vs 24.0 per 1000 µm², or 7.7 without 008-3. This is tested on EM ROIs, which the criterion allows. |
| fig3kl-abdominal-em-unmyelinated-dominate | reproduced | Cell 40: unmyelinated axons are more numerous and cover more area in all 5 samples, narrowly in 012-4 (13.6% vs 13.1%). Remak bundles, collagen, dense myelin and cytoskeleton are visible. There is no gastric sample. |
| fig5d-ratio-higher-abdominal | reproduced | Cell 31: 4.98 vs 33.36, exact p = 0.0025. All 12 ratios equal Table 1 as printed. |
| fig5e-g-ratio-no-difference | reproduced | Cell 33: S1 gives 0.417 vs 0.424 and S2 gives 0.422 vs 0.430, both with exact p = 0.755. The pooled variant agrees. |
| fig5f-remak-ratio-no-difference | reproduced, weakly supported | Cell 35: 23.3 vs 21.7, p = 0.876 at a 0.2 µm gap. Both means are in tolerance only at the tested gaps 0.10, 0.15 and 0.20. At 0.05 and at 0.25 to 0.40 the outcome would be partial, and at 0.50 not reproduced (p = 0.018). |
| majority-unmyelinated | reproduced | Cell 25, reading (a): 79.8% and 96.7%, equal to the paper. The lowest sample is 68.3%. The extrapolation factor cancels. |
| donor-age-by-sex | blocked, data_missing | The archive has 10 of 27 donors. The criterion excludes testing on the EM subset. |
| fig1a-cervical-fascicles-vary; fig1e-cervical-myelinated-area; fig1fg-cervical-fiber-axon-diameter; fig1fg-cervical-two-size-peaks; fig1h-cervical-myelin-thickness; fig1i-cervical-g-ratio; fig1j-cervical-perineurium-ratio | blocked, data_missing | There is no light microscopy and no perineurium contour. No contour file has more than 152 myelinated fibers, against 345 in Figure 1D. |
| fig2abc-perineurium-lamellae | blocked, data_missing | There is no light microscopy, and the 027-2 image (cell 19) shows no perineurium. |
| fig3e-abdominal-myelinated-area; fig3fg-abdominal-diameters; fig3hi-abdominal-myelin-g-ratio; fig3j-abdominal-perineurium-ratio | blocked, data_missing | There is no light microscopy and no abdominal sample from a 49 year old female. |
| fig4c-cervical-em-area; fig4c-cervical-em-sizes; fig4f-abdominal-em-area; fig4f-abdominal-em-sizes | blocked, metadata_insufficient | The source samples are present (021-1, 026-4), but nothing marks the areas. In cell 22 no window matches the paper's sizes. The criterion of fig4c-cervical-em-area forbids substituting another area. |
| table1-intersubject-variability; sexes-overlap; fig5a-total-fibers-no-difference; fig5b-more-myelinated-cervical; fig5c-unmyelinated-no-difference | blocked, data_missing | Total endoneurium areas are not deposited. Taking the factors from Table 1 would be circular. |

**Archive check.** I queried the Pennsieve API, the S3 manifest, the readme files and the metadata records.
- Version 1 is the version served, with 68 files. The sample data are 12 primary TIFFs, 12 XML files, 12 JP2 files and 12 OME-TIFFs.
- No file name or record points to light micrographs, nerve areas, a Figure 4 crop or nucleus labels.
- The readme states 10 donors (4 male, 6 female).
- No blocked claim can be partly tested under its criterion.

**Helper checks.**
- `sae_exact` and `sae_approx` recovered known ellipse minor diameters.
- The area, perimeter and centroid functions were correct on a rectangle.
- `compare` gave p = 0.0025 for complete separation of 7 against 5.
- `windows` returned correct counts, percentages and means on synthetic circles.

## B. Problems

1. **[affects a conclusion]** `NUCLEUS_GAP_UM`, cells 34 to 36 (fig5f).
   - The criterion asks for each nucleus to be judged on the image. The notebook uses a 0.2 µm distance cutoff instead.
   - It discloses that the cutoff was set after seeing the counts Table 1 implies.
   - The cutoff fits 018-2 poorly: 42 non-associated nuclei against 51 implied. Several 018-2 nuclei with gaps of 0.11 to 0.20 µm in cell 36 (for example #30, #37) appear to hold unmyelinated axons, so they are probably Remak nuclei.
   - The finding of no difference holds from 0 to 0.4 µm. Agreement of the means depends on the cutoff.
2. **[does not affect a conclusion]** Cells 34 to 36. The cutoff was set on four cervical samples and no abdominal nucleus is shown. In 008-3 it gives 85 nuclei against 100.9 implied. The rescaled variant still passes (21.1).
3. **[does not affect a conclusion]** Cell 38. Windows were hand-picked, two per key donor. No per-donor record of the five structures is given, although the criterion asks for one. A wider search might change the myelin or basal lamina judgement.
4. **[does not affect a conclusion]** Cells 38 and 40. Myelin lamellae are not clearly resolved in the panels. For fig3kl I accepted dense, continuous sheaths as "compact myelin". A stricter reading would make that claim partial.
5. **[does not affect a conclusion]** Cell 10. That 008-3 was "reduced after acquisition" is an inference; acquisition at lower magnification is not excluded. "The true scale cannot be recovered from the files" is too strong, because no output shows the primary TIFF's metadata was inspected.
6. **[does not affect a conclusion]** Cell 13. The explanation that the scale of 027-2 changed rests on two summary numbers and assumes one ROI is responsible. It is labelled as an inference. The cervical ROI mean remains unexplained (5630 vs 5435 µm²).
7. **[does not affect a conclusion]** Cell 22, `windows`.
   - The search covers only axis-parallel rectangles at least 8 µm wide, inside the ROI, with whole contours counted by centroid.
   - Clipped contours, which the criterion lists as reading (i), were not run. Rotated, narrower or outside-ROI areas would be missed.
   - G-ratio and myelin thickness were not used in the search.
   - "Not located" is supported; "not present" is not.
8. **[does not affect a conclusion]** Cell 22. The 026-4 fiber of 3.19 µm was picked as the closest of 40 to the published values, so its match is not evidence for fig4f-abdominal-em-sizes.
9. **[does not affect a conclusion]** Cells 31 and 33. Donors 013 and 025 each contribute two samples. The one-sample-per-donor check was run for fig5d (p = 0.0079) but not for fig5e or fig5f.
10. **[does not affect a conclusion]** fig5e, claims file and cell 33. The paper's ±0.08 and ±0.06 match the notebook's SDs (0.084, 0.063), not its SEs (0.032, 0.028). The tolerance is therefore probably an SD. The means would also pass at SE width. The notebook prints both but does not say this.
11. **[does not affect a conclusion]** Cell 27. The hull and Delaunay measures are the author's own and are stated as such. The hull share is a weak test of interspersion, but the pair measure (22 to 59%) and the image in cell 19 support it.

I found no misreading of the paper in the claims file that changes an outcome. Its notes on the paper's inconsistencies are correct where I checked them, including the abdominal myelinated SE, where the rows give 1029 and the paper prints 1209. No number that decides an outcome comes from Table 1, apart from the influence described in problem 1.

## C. What I could not check

- **Protocol and archive page.** `docs/protocol.md` and `docs/archives/` were not in the working directory. I followed the instructions in the request.
- **Loading and contour measurements.** I did not re-run these on the real files, as instructed. The evidence is the printed output, including the match to Table 1 ratios in all 12 samples.
- **Nucleus association.** An image panel and a yes/no judgement for every nucleus with a gap of roughly 0.05 to 0.4 µm, in all 12 samples and made without sight of Table 1, would settle problem 1.
- **Myelin lamellae and basal lamina.** Higher-zoom crops of sheath edges and Schwann cell borders in 027-2 and 021-1, with a five-item table per donor, would settle fig2.
- **Scale of 008-3 and 027-2.** Printing the resolution tags and image descriptions of the primary TIFFs would show whether another scale is recorded.
- **Figure 4 areas.** The published figure images were not available. A search using clipped contours, G-ratio and thickness, plus the closest-matching windows, would make the block firmer.
