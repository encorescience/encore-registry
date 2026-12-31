I wrote `claims/duncan-2009.yaml` with 31 claims. The quote checker reports 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC2686646): Methods, Tables 1 to 3 and all figure legends.
- The text cites no supplement and links no analysis code, so no method detail is settled by code.
- I did not look at the dataset beyond its title.

**Counts**

| | Claims |
|---|---|
| Total | 31 |
| With a quote | 31 |
| With statistics | 6 (13 p-values) |
| With expected values | 21 |
| With a criterion | 31 |

**Details the paper leaves open, with the readings named**
- **High-pass filter:** none, or the FSL default of 100 s.
- **Standard-space voxel size:** 1 mm (the paper prints odd peak coordinates), or 2 mm.
- **Region masks:** the whole printed box, or the box limited to the named gyri and sulci.
- **Grey-matter source:** the template, the averaged subject scans, or each subject's own scan.
- **Group maps:** no threshold is given. I use p < 0.001, from the Figure 2D legend. The FLAME stage is named as open without separate readings.
- **Subject lacking activation at a threshold:** no active voxel in either run, or none in at least one run.
- **Overlap of 0.30 and 0.21 at the top thresholds:** both regions averaged, words only, or objects only.
- **9 mm regions:** cluster formed before or inside the sphere, voxels outside the mask counted or not, and 26 or 6 neighbours.
- **"Within 1 voxel":** 3 mm in distance, or 3 mm along each axis.
- **Group peak used for distances:** computed, or as printed.
- **Peak anatomy:** labelled by eye or automatically.
- **d' at rates of 0 and 1:** 1/(2N) replacement, or log-linear.
- **Smaller points:** the button-press window, where the objects against words Z-score was read, what "reliable" means for words against consonants, and how separation of clusters is measured each have readings in their claims.
- **ANOVA significance level:** not stated, so 0.05 is used as the standard level.

**Missing from the paper as supplied**
- **Figure images:** there was no PDF, and my attempts to fetch the figures failed. I could not read the Figure 2D bars and asterisks, the mean overlaps at Z > 2.3 and Z > 3.09, or the numbers of included subjects in Figure 3. No claim gives a value for these.
- **Objects against words in the ventral region:** the paper names neither the test nor the place for this "no difference" finding. The criterion fixes both and says so.
- **Which 45 subjects:** the paper reports no exclusions, so it does not say which 45 are meant if the dataset holds another number.

**Inconsistencies in the paper, noted in the file**
- The Abstract says "less than 25%" overlap for p < 10⁻⁴ to 10⁻⁶, but the Results give 0.30 at Z > 4.0.
- "Roughly 33%" of peaks at the same place is 31% by the paper's own counts.
- The Threshold effect has 179 error degrees of freedom where the design gives 176.
