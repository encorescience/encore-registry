I wrote `claims/schneider-2019.yaml`, and the quote checker passes: 23 claims, 0 problems. Nothing is committed.

**Text read**
- The version of record from Europe PMC (PMC6421420, open access JATS): main text, figure legends and Materials and Methods.
- The SI Appendix (`pnas.1814504116.sapp.pdf`, 28 pages): SI Methods, SI Results, SI Discussion, the legends of Figs. S1 to S13, and Tables S1 to S4 as text.
- The SI text has line numbers mixed into it, so quotes that cross a line break are cut with "...".
- Code read: `github.com/MSchnei/motion_quartet_scripts` at commit 68aa2c4. It holds only the PsychoPy stimulus scripts and the preprocessing scripts (BrainVoyager, SPM12, FSL). There is no code for the statistics. For settings the Methods leave out, I used the software defaults, on the strength of the SI's sentence "Where not specified otherwise, default settings were used".

**Counts**
- 23 claims: 21 have quotes, and the two Table S2 claims use `inferred` because no sentence states those numbers.
- 54 statistical values are recorded.
- 21 claims have expected values, mostly with 10% tolerance. Table S2 values use the paper's standard errors as tolerance, and the behavioural means use the across-subject SDs.
- All 23 claims have a criterion.
- Coverage: the hMT+ localizer and the ROI, the physical-motion clusters, the group and per-subject modulation with the perceived axis (permutation tests, the voxel-number robustness, both halves of Table S2), physical against ambiguous motion, the voxel preference correlations (Fig. 3B and S6), control experiments I to III, columnarity (Meng's z, Moran's I, and the weaker effect for ambiguous motion), behaviour, and cortical thickness.

**Details the paper leaves open, with the readings named**
- **FDR set:** ROI voxels, or all voxels in the slab or the brain.
- **Serial correlation in the experiment GLMs:** none (the default), or AR(2). The SI names AR(2) only for the localizer.
- **Permutation test:**
  - What is permuted: the label of each perceptual period, or the label of each volume.
  - P is read as two-sided, twice the share of permuted t at or above the empirical t.
- **GLM for the cluster test:** fit to the cluster-mean time course (as control II states), or voxelwise with t averaged over the cluster.
- **Event-related windows:**
  - Time 0: the volume during which the button press falls, or the next volume.
  - Periods counted: only those after a switch from the other axis, or also the first period of each block.
  - For physical motion: periods from the button presses, or from the times the stimulus axis changed.
  - Table S2 means: taken per period, or from the event-related average.
- **Voxel-number analyses (Figs. S5 and S6):**
  - How the top N voxels are chosen: largest physical-motion t (as control II does), or largest localizer t.
  - "Robust": significant at all six sizes, or at a majority of them.
- **Voxel set for Fig. 3B:** the hMT+ ROI, or every voxel passing the localizer threshold.
- **Columnarity:**
  - Grid spacing: BrainVoyager's default, or 0.8 mm.
  - How the random partner point about 2 mm away is drawn: two schemes are named.
  - Hemispheres pooled per subject, with per-hemisphere results as a variant.
  - Depth levels for Moran's I: only the two levels used for Meng's z, or several levels between them.
- **Control I:** which way t is demeaned (per voxel, or across voxels per axis).
- **Behaviour:** whether a period cut off by the baseline counts, whether repeated presses of the same button start a new period, and how the range of period lengths is taken.
- **Cortical thickness:** the paper's segmentation was polished by hand, so an automatic one is a variant.
- **Physical larger than ambiguous:** the paper reports no test, so I fixed a threshold for it (16 of 20 table cells).

**Missing from the paper or inputs**
- **Main reference list:** the main-text references are not in the text. I identified refs 43 and 44 (data and scripts) from the SI and the repository's README.
- **Main PDF:** it is not under `paper/`, so the values in Figs. 3B and 4D can only be described, not read.
- **Hand-made inputs:** the ROIs were drawn by hand and the segmentation corrected by hand, and the paper does not say either was deposited. So the ROI voxel counts (Table S1) are reported but don't decide their claim, and the thickness claim may rest on an assumption.
- **Software:** the columnarity claims need BrainVoyager's grid sampling, which is commercial software.
- **Data location:**
  - The paper deposited its data on Zenodo (10.5281/zenodo.1489227). The EBRAINS dataset names that record as its source.
  - The registry's match record says the control sessions are not in the dataset's file list. Checking that is left to the author.
