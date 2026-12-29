I wrote `claims/jernigan-2026.yaml`, and the quote checker passes: 45 claims, 44 quotes, 17 statistical values, 0 problems. Nothing is committed.

**Text read.** The author manuscript from PubMed Central (PMC13795034): main text, STAR Methods and the legends of Figures 1 to 6. No PDF was supplied and no figure was read. The Cell supplement is not in `paper/`: Figures S1 to S12, Tables S1 to S3, and Data S1 to S9. Data S9 is the paper's R script, and the paper links no other code, so no code was read. I also read five tables from the bioRxiv preprint's supplement, which the header says may differ from the Cell files. They match the per-unit SI tables for stimulus sets 1 and 2, Table S2 and Table S1 (sets 1 to 3 only). The preprint's Table S2 settles one method detail: the per-cell face against body F-test is R's two-sided `var.test`, Benjamini-Hochberg adjusted. I wrote claims despite the missing supplement because the main findings and their statistics are all in the main text and Methods.

**Counts**
- 45 claims: 44 findings and one link claim that matches the dataset's units to the preprint's SI tables.
- 44 have quotes; the link claim has none.
- 13 claims carry 17 statistics entries.
- All 45 have criteria.
- 6 claims are `data: with_inputs`. The face-pattern PCA and Mantel tests need the face distance matrices (Data S4 and S5, not supplied), recomputed with patternize as in Tumulty et al.

**Details the paper leaves open, with the readings named**
- **Which units are visually responsive** (chosen by hand from rasters): (a) as the dandiset marks them; (b) the preprint tables' units for sets 1 and 2.
- **Which categories enter the SI**: (a) for front wasp, silhouette or scramble targets, the other two are left out, and for other targets the three are pooled as one category; (b) for those three targets, the other two are pooled; (c) all categories kept separate. For set 2, "front wasp" is either the photos or the patterns.
- **Where a unit is**: the neuropil the dandiset records, or the preprint table's neuropil column.
- **Peak window** (chosen by hand per unit): (a) a window the dandiset records; (b) the whole 0 to 600 ms on period; (c) a 200 ms window around the PSTH peak, a width I chose.
- **Net rate for sets 1 to 3** (defined only for set 4): the set 4 baseline subtraction, or no subtraction.
- **z-scoring**: over trials, or over the per-stimulus means.
- **Per-claim details:**
  - Whether the CV is taken per stimulus or per trial.
  - How the mixed-model p-values were computed: Satterthwaite, Kenward-Roger or a likelihood ratio test.
  - Which PCs go into the Mantel distances: all, the PCs reaching 75%, or the first 3.
  - Whether PCA scales the data.
  - The unit of observation for the pigment correlations.
  - The test behind "4 of 8 cells vary between faces".
  - The spike density kernel width for the set 4 analysis.
  - The shank depth bins (Figure S5).
  - Which units make up the "242" population.
  - Thresholds I chose for "few", "similar" and "idiosyncratic", each labelled as mine in its criterion.

**Inconsistencies in the paper, recorded in the criteria**
- The wasp-cell counts imply 5 exceptions to "all scramble co-selective units are silhouette selective" (43 against 38).
- The set 3 wasp-cell count is 9 in the Results and 8 in the Methods.
- The Methods give 242 SI > 0 units in one analysis and 239 in another.
- The Methods say only one cell was shown faces without a body, but the Figure S4 ANOVA's degrees of freedom imply about 55 units.
- The F(5, 594) in Figure 4F implies one example unit, not a population.
- The preprint Table S2 gives 11 significant cells where the paper says 12.

**Missing from the paper that claims needed**
- Figures S3 to S7 and S9 to S11: the claims citing them rest on the main-text sentence and Methods alone.
- Table S3: the set 4 pigment-location models.
- Data S2: the binned SI values.
- Data S4 to S6: face-pattern PCA results, the face distance matrix, and stimulus colour areas.
- Data S9: the R script.
- Table S1 for the set 4 wasps.
