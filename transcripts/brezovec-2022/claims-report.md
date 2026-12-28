I wrote `claims/brezovec-2022.yaml` with 52 claims. It passes `claims_check.py` with 0 problems, and nothing is committed.

**Text read**
- **Paper:** the PubMed Central author manuscript (PMC13747254), full text with STAR Methods. I did not read the version of record.
- **Supplement:** Figures S1 to S7 and Table S1. I viewed S2 to S7 as images.
- **Code:** `lukebrez/brezovec_topography` at commit bc5b65c.
- **Dataset:** only its archive title and description. `attempts/brezovec-2022-01.yaml` already exists; I did not open it.

**Counts**

| Item | Claims |
|---|---|
| Quote | 52 |
| Criterion | 52 |
| Expected values | 13 |
| Statistics | 1 (descending-neuron enrichment, p < 0.0001) |
| Need outside data (neuropil atlas or hemibrain connectome) | 36 |

**Details the paper leaves open, with the readings named**
- **Correlation maps:**
  - supervoxel or voxel map
  - forward velocity signed or clipped at zero
  - any significant correlation or positive only
  - brain volume as atlas regions or a brain mask
- **Movement threshold (0.75 s.d.):** pooled over flies or averaged per fly, signed or clipped.
- **Temporal filters:**
  - notch width is not given, so three are run
  - "strongest 40%" by filter peak or by instantaneous correlation
  - a region's time as mode, median or an early percentile
- **Linear models:**
  - held-out accuracy (Methods) or fitted accuracy (code)
  - what is left out: time points or flies
  - three definitions of "walking"; the code's line ignores rotation
- **Connectome clusters:** which fly was used, volume in voxels or µm³, and which distance bin "100 µm" means.
- **Networks:** the contour rule is not stated, so either the code's cut-offs (given for one of four searches) or the contours in Figure S7. Connectivity is raw or normalized.
- **Qualitative wording:** "strong", "nearly all", "layers", "gradients" and similar have no measure in the paper. The cut-offs there are mine, and most are marked in the criteria as assumptions or as this reader's choice. The second reader should look at these first.

**Inconsistencies in the paper, noted in the file**
- The text gives 48 turning cells; Table S1 lists 59.
- The text cites Figure 2G for the Nodulus; its legend says Ellipsoid Body.
- The forward-network counts (13 output neurons and so on) match Table S1 by cell type, not by cell.

**Missing**
- **Main figures:** the images of Figures 1 to 7 were not supplied, only their legends. No values were read from them, and the Figure 5C significance stars, whose test is unnamed, are not recorded.
- **Code:** the repository has no script for peak times and filter widths, the Figure 1D categories, the Figure 5B to 5E regions or the NBLAST comparison.
