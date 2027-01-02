The claims file for `aubonnet-2026` is **ready for an attempt**, and the last check entry says `ready: true`.

**Checker result:** `claims/aubonnet-2026.yaml: 44 claims, 41 quotes, 120 statistical values, 93 problems`

All 93 problems are "VALUE NOT FOUND", and no quote or validation problems remain. They are supplement values, which the checker cannot see because it reads only the main text. I checked them by eye against Tables S1 to S3 and the images of Figures S3 to S10, and all match.

**Changes by claim**
- **Header:**
  - P6 now says the Methods name SD and CV for the graph metrics only. The CV of GCP comes from the Results and Figures S3 and S5.
  - Two discrepancies in the paper are added: the outlier notes that say "remained not significant", and the Figure S9 legend that names ANA where the axes say AVA.
- **`dynamic-no-other-group-difference`:** the quote supported coverage only, so I added the Results sentence on the only significant difference. The statement no longer says the groups are "alike".
- **`figs11-five-states`:** added readings with 11 criteria (Table S4) and with 10 (the figure's legend, which lacks the SV index).
- **`figs5-gcp-bizb-unmedicated`:** added the outlier variant from the figure's note.
- **`figs6-graph-bizb-unmedicated`, `figs10-graph-ava-unmedicated`:** the outlier variant now names the variable each note gives.
- **`figs2-pca-dimensionality`:** the SD and CV of duration, used to reach 91 metrics, are now marked as a guess and not the paper's. The ambiguous participation ratio formula is spelled out.
- **`unmedicated-lacks-medicated-differences` (new):** the Discussion says the medicated group's differences from controls are not found in unmedicated FEP. No claim covered this.

**Still open**
- **Main Figures 2 to 8 were not supplied.** Any p or r values printed in them are not recorded, and those claims carry only the 0.05 bound.
- **The three Figure 8 claims rest on inference.** The text does not name the metrics or, for BNS 5, the signs. The text and legend also disagree on which group shows the BNS 5 and attention correlations. An image of Figure 8 would likely settle this.
- **Two reported findings have no claim of their own:** graph metrics with ANA, and explained variance with BIZB, both in unmedicated FEP. The paper does not say which states they involve.
- **Several methods are in no source:** the list of 91 metrics, the ICLabel rule, ASR settings, source orientation, the wPLI phase estimate and the k-means input. The file names the readings to run.
- **Figure S12 was not opened**, because it is an EMF file I could not render. Figure S1C does confirm that pericalcarine cortex is in "Other".
