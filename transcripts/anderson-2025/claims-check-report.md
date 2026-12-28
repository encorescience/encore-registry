**Checker:** `claims/anderson-2025.yaml: 28 claims, 28 quotes, 17 statistical values, 0 problems`

**The file is ready for an attempt** (`ready: true`). I checked it against the full text, the article XML (equations and Data Availability), Figures 1 to 4, S1 and S2 Figs, and the paper's code at the cited commit. I did not open any dataset data. The statements, quotes, statistics and expected values match the paper. Every main finding has a claim, and every claim comes from this paper.

**Changes to the header (shared methods)**
- **Datasets:** added the version the paper cites for all four Dandisets, 0.241014.2127.
- **Bouts (B):** corrected how the interbout interval is computed. It uses the length filter only, before bouts with missing kinematics are dropped. I also noted that the code averages 4 frames after a bout, where the Methods say 5.
- **Networks (N):**
  - The reason given for a 1 s history was wrong, because the code crops every receptive field to its last 25 points. The choice of 1 s stands, on the Results, Figure 3A and the code.
  - How edge bouts leave the network data is now named as open, with its readings.
  - The naive and control networks are now described as made from Plaid data only.

**Changes by claim**
- **`fig2a-short-ibi-replay`:** the code fixes the normalization that the file called open. That measure now decides the outcome, and the other two are variants.
- **`figs1d-calibration`:** now says the closer match in Plaid is read from the panel. The text cites S1D Fig only for increased predictability.
- **`fig4-pca-variance`:** added the missing phase, temperature, bout and edge rules, and how bins without a bout are filled.
- **`fig4d-inputs-need-10s`:** added that the inputs drop each experiment's first 49 time points.

**Still open (recorded under `checks`)**
- **Published fits:** the paper and its code conflict on history length (1 s or 10 s) and training epochs (100 or 10). Only the authors can say which were used, and 50 fits at 100 epochs may be costly to run.
- **Edge exclusion:** the 4 mm rule in the Methods is in none of the code, so the published numbers may have been made without it.
- **S1B and S1C Figs:** they give different AUCs for what should be the same settings (about 0.688 and 0.674), with no explanation.
- **Findings without a measure in the paper:** several criteria use measures or margins set in this file, and each says so or names its readings. They cover S1A to S1D Figs, the overall receptive field magnitude, the sharpness of the refractory transition, and the 10 s match in Figure 4D.

Only `claims/anderson-2025.yaml` was edited, and nothing was committed or pushed.
