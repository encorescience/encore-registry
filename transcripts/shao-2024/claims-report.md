I wrote `claims/shao-2024.yaml` with 39 claims, and nothing is committed. All 36 quotes pass the checker.

**Text read**
- I read the PubMed Central full text (PMC11534331): main text, Methods and figure legends. I also read Supplementary file 1 (docx), tables a to f.
- No PDF was supplied, so I saw no figure images.
- The paper links no analysis code. Its toolbox is sent on request only and is described as map reconstruction.

**Claims**

| | Count |
|---|---|
| With a quote | 36 |
| Marked `inferred` (numbers only in table 1a) | 3 |
| With statistics | 25 |
| With expected values | 24 |
| With a criterion | 39 |

- **Checker:** run on the main text alone, it reports 127 values as not found, all p-values or CI bounds. With the docx text added as a second input, it reports 0 problems. The file's opening comment explains this.

**Details the paper leaves open** (readings are in the file's method blocks)
- **MARS (the spline regression):**
  - model size chosen by GCV or by 10-fold error
  - how race enters the model
  - whether a sex main effect stays in the refit
  - how the age x sex term is coded when no threshold age is given

  Each of these claims is judged on a free fit. A refit with the paper's own terms and threshold gives at most a partial reproduction.
- **Regions:** how gray and white matter are defined, which AAL labels form the lobes and the medial temporal lobe, and whether regions are limited to gray matter voxels.
- **Group maps:** the brain mask, the age-group limits (the Results and Figure 3 legend differ), whether means and SDs run over participants or voxels, and the ANOVA unit.
- **Voxel-wise models:** cluster connectivity, the analysis mask, whether T is a cluster mean or a peak, and how "majority of brain regions" is counted.
- **Others:** what the "~18%" male kw decline is measured against, whether race is a covariate in table 1f, and how voxels are pooled in Figure 3-figure supplement 1.
- **My cut-offs:** the paper gives none for partial reproduction or for "most", so I set them and labelled most of them that way in the criteria.

**Inconsistencies in the paper, noted in the file**
- The parietal and hippocampal female kw slopes, and the hippocampal CBF slopes, have confidence intervals centred on the male slopes.
- If the printed SDs are across participants, p < 0.001 is not possible for the kw and ATT sex differences in the oldest group.
- The printed equation for the age x sex model is garbled, so I used its heading and prose.

**Missing from the paper**
- **Voxel-wise claims:** they need intracranial volume and gray matter density. The paper doesn't say these, or the T1w images, were deposited.
- **60 ms ATT simulation:** it needs the raw signals or the kw model equations, and the paper gives neither.
