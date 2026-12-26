# Havton et al. (2021) from SPARC dataset 225

Tests the findings of [Havton et al. (2021)](https://doi.org/10.1038/s41598-021-03248-1) that can be tested on [SPARC:225](https://doi.org/10.26275/rt8g-gu2v), version 1. The dataset holds a tiled electron micrograph and its Neurolucida contours for each of the 7 cervical and 5 abdominal vagus nerve samples of the paper's Table 1.

| Claim | Outcome |
|---|---|
| donor-age-by-sex | blocked, data missing (17 of 27 donors) |
| fig1a-cervical-fascicles-vary | blocked, data missing (light micrographs) |
| fig1e-cervical-myelinated-area | blocked, data missing (light micrographs) |
| fig1fg-cervical-fiber-axon-diameter | blocked, data missing (light micrographs) |
| fig1fg-cervical-two-size-peaks | blocked, data missing (light micrographs) |
| fig1h-cervical-myelin-thickness | blocked, data missing (light micrographs) |
| fig1i-cervical-g-ratio | blocked, data missing (light micrographs) |
| fig1j-cervical-perineurium-ratio | blocked, data missing (light micrographs) |
| fig2abc-perineurium-lamellae | blocked, data missing (light micrographs) |
| fig2-cervical-em-preservation | partially reproduced |
| fig2d-cervical-unmyelinated-interspersed | reproduced |
| fig3abc-abdominal-sparse-myelinated | reproduced |
| fig3e-abdominal-myelinated-area | blocked, data missing (light micrographs) |
| fig3fg-abdominal-diameters | blocked, data missing (light micrographs) |
| fig3hi-abdominal-myelin-g-ratio | blocked, data missing (light micrographs) |
| fig3j-abdominal-perineurium-ratio | blocked, data missing (light micrographs) |
| fig3kl-abdominal-em-unmyelinated-dominate | reproduced, on an assumption |
| fig4c-cervical-em-area | blocked, metadata insufficient (area not marked) |
| fig4c-cervical-em-sizes | blocked, metadata insufficient (area not marked) |
| fig4f-abdominal-em-area | blocked, metadata insufficient (area not marked) |
| fig4f-abdominal-em-sizes | blocked, metadata insufficient (area not marked) |
| table1-intersubject-variability | blocked, data missing (nerve areas) |
| sexes-overlap | blocked, data missing (nerve areas) |
| fig5a-total-fibers-no-difference | blocked, data missing (nerve areas) |
| fig5b-more-myelinated-cervical | blocked, data missing (nerve areas) |
| fig5c-unmyelinated-no-difference | blocked, data missing (nerve areas) |
| fig5d-ratio-higher-abdominal | reproduced |
| fig5e-g-ratio-no-difference | reproduced |
| fig5f-remak-ratio-no-difference | reproduced, on an assumption |
| majority-unmyelinated | reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**Checks made.** Sex, age and site against Table 1; the ratio of the fiber counts against Table 1 (equal in 12 of 12 samples); pairing of axons and fibers; contours inside the region of interest; the stated scale against the burned-in scale bar and against the size of nuclei and axons; region areas against the Methods; the SHA-256 of every file read whole.

**Problems found.** The scale of sample 008-3 makes its structures about 2.5 times too small (medians 2.5 to 2.8 times below the median of the other samples). It is a Photoshop preset that ten of the 12 images share. The cervical region areas do not give the paper's mean. The contour file of 025-2 is not valid XML. The light micrographs, perineurium outlines and whole-nerve areas are not in the dataset, and the areas of Figure 4 are not marked.

**Assumptions.** fig5f rests on which nuclei count as associated with a myelinated axon, for which the paper gives no rule. Its cervical mean is close to the upper limit of the tolerance, and one combination of variants would make it partially reproduced. fig3kl takes "compact myelin" as a dense sheath, since lamellae are not resolved, and would be partially reproduced if they were required.

**Judged by eye.** Which Schwann cell nuclei belong to a myelin-forming cell (fig5f) and which structures are seen (fig2, fig3kl). The answers for the nuclei are in `hvn.py`, and the notebook shows a panel for each of the 628.

`hvn.py` loads the contours and image windows and computes the shape-adjusted ellipse diameters. The notebook takes about four minutes.
