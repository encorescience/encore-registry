I wrote `claims/washington-2024.yaml` with 38 claims. The quote checker reports 0 problems, and nothing was committed.

**Text read**
- **Main text:** the version of record (PMC11228507, open access JATS), including Methods and legends.
- **Supplement:** the full 39-page SI Appendix text. I read about 20 of its figures as images extracted from the PDF.
- **Code:** the paper links none. It names only SPM12, the Geodesic Shooting Toolbox and GIFT with default parameters.

**Counts**

| Claims with | Number |
|---|---|
| Quotes | 37 |
| `inferred` note (tSNR, Table S1) | 1 |
| Statistics | 11 (23 values) |
| Expected values | 21 |
| Criteria | 38 |

**Details the paper leaves open, with the readings named**
- **Labelling of ICA components:** by overlap with the bars of Figures S1 to S15, or by peak location.
- **Threshold for network extent and penetrance:** Z = 2.0, or 1.
- **Seed connectivity Z per bat:** voxelwise regression, or correlation of the ROI means. The centre of an overlap ROI also has two readings.
- **Noise analysis:** random or fixed effects, and clusters formed at p < 0.001 or T = 1. The position of the 32 s that the blocks do not account for is also open.
- **When a network "emerges" in a jack-knife run:** by its label, or by covering the original peak.
- **Auditory cortex ROI in Figure S31:** all subfields together, or a 4 mm sphere.
- **Averages of the CG-CN-LL and MGB-Dien correlations:** significant pairs only, or all pairs.
- **tSNR:** with or without the first five volumes.

The paper does not name its correlation test or spell out its FDR step. The numbers in Figure S19 fit a two-sided one-sample t test over nine bats. Benjamini-Hochberg over 105 pairs then keeps exactly the 16 starred correlations. The criteria use both.

Some criteria also rest on cut-offs I set because the paper gives none, mainly for "bilateral" and for partial reproduction. The bilateral comparison is marked as such in its criterion.

**Missing from the paper**
- **Region masks:** no location is given for the authors' delineations, which every regional-overlap claim needs.
- **Echolocation runs:** the acquisition is not described.
- **Scanner sound recordings:** no deposit is named.
- **Main-text PDF:** not supplied, so main Figures 1 to 4 were read from their legends.
- **Reference list:** empty, so methods given only by citation were not followed.

**For the second reader**
- **Accession:** the paper cites OpenNeuro ds005229, not ds005233.
- **Inconsistencies:** the paper contradicts itself in places, such as eight or nine bats, and 6 or 7 of 9 bats for Te-OC-IC. These are listed in the opening comment.
- **Exposure to dataset contents:** I opened no data files, but I did read the registry's match note. It says ds005233 lacks some bats' scans and has no echolocation run. The opening comment discloses this, and no criterion was based on it.
