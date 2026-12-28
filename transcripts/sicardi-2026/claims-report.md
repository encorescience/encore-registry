I wrote `claims/sicardi-2026.yaml`, and the quote checker passes it: 34 claims, 34 quotes, 28 statistical values, 0 problems. Nothing was committed.

**Text read.** `paper/10.64898-2026.01.08.698542.txt`. Its header says "preprint", but the main text is the Nature Communications Article in Press (doi 10.1038/s41467-026-79208-y), with full Methods and figure legends. It has three supplements:
- **supp1:** the legends of Supplementary Figs 1 to 3 and Tables S1 to S5.
- **supp2:** the Reporting Summary.
- **supp3:** the Peer Review File with the authors' rebuttals.

The paper links no analysis code; it only names the software it used (Ginkgo, RABIES, FSL, NBS, LCModel, Prism).

**Claims.**
- **Counts:** 34 claims, one of them a dataset link. All 34 have quotes and criteria, 16 have statistics (28 entries) and 14 have expected values.
- **Testable on EBRAINS:YWYK-MGF:** 12 claims, all on the rs-fMRI. Eleven use the paper's HypoAtlas labels, which are deposited on EBRAINS (doi:10.25493/2SN7-JH7 and BCZD-T18), so they are marked `with_inputs`. The atlas claim itself is marked `elsewhere`. The claims cover:
  - which nuclei were excluded in functional space
  - no sex difference in connectivity (Mann-Whitney with FDR, and NBS)
  - no sex difference in ICA dual regression
  - the new hypothalamic ICA components and the four networks known from earlier studies
  - the significant pooled connections (Fig 8c and 8d)
  - three specific connections: ARH-VMH, subiculum-MPOA, LHA-DMH
  - no functional lateralization (fLi)
- **Not testable on this dataset:** the volume, diffusion, tractography, structure-function coupling (wDSC) and MRS claims. The paper says those data are available only on request.

**Details the paper leaves open, with the readings named:**
- **Edge volumes removed:** the first and last 20 volumes (Methods) or 20 seconds (Reporting Summary). Whether frames were dropped at the 0.05 mm framewise displacement threshold is not stated. The CSF mask is not named.
- **The pooled "Mann-Whitney U against nothing" test, and the sLi test against zero:** read as (a) a Wilcoxon signed-rank test against 0 or (b) a Mann-Whitney test against zeros. Left and right nuclei kept apart or combined. For sLi, with or without FDR.
- **FDR family for the sex test:** all comparisons together, or each network apart. The NBS threshold and permutation count are not given; the NBS defaults are run as a variant only.
- **Dual regression:** permutation count and inference not given; read as TFCE or voxelwise corrected p < 0.05.
- **ICA:** spatial-map threshold read as z > 2 or Melodic's 0.5. How a component "involves" a region, and how a network is named, are fixed in the file and marked as not coming from the paper.
- **fLi:** the denominator ("the overall mean") is read as the mean of the two hemisphere means or the combined nucleus's mean. Which regions count as the hemisphere is fixed in the file.
- **wDSC formula:** read as the sum of the smaller weights or as 2 × sum of products over sum of squares. Negative z values set to 0 or taken as absolute.
- **Excluded nuclei:** the masking used to count voxels; "strong" ARH-VMH connectivity; "resolved" serine.

**Inconsistencies recorded in the file:**
- **fMRI sample:** the text says n = 13, Table S5 lists 12 mice (6 female, 6 male), and the archive says 13 (6 male, 7 female).
- **AHA volume:** the Results print the male and female values swapped; I used Table S1's values, which agree with the text's "greater in males".
- **p-values:** text and legends differ for SO (0.0041 against 0.041), GABA, NAA+NAAG, and the MPN and MPOA lateralization.
- **Group sizes:** they vary between text and legends (6 or 7 per sex).
- **Partially altered nucleus:** the Results name the VMH, but the Fig 8b legend marks the ARH.
- **Number excluded:** the Results list six nuclei, the Discussion says five.

**Missing:**
- **Figures:** I could not view them (no PDF renderer here), so values shown only in figure panels, such as the Fig 8c/d edges and the per-nucleus wDSC values, are not recorded.
- **Source data:** the Source Data file the legends cite was not supplied.
