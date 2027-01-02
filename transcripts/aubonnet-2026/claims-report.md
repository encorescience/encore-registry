I wrote `claims/aubonnet-2026.yaml` with 43 claims, and the quote checker finds all 40 quotes in the main text. Nothing is committed.

**Text read**
- **Main text:** the PubMed Central version of the article (PMC13569610), including Methods.
- **Supplement:** the docx, with Figures S1–S12, Tables S1–S4 and Appendices 1–4. I read the r and p values inside Figures S3–S10 from the images.
- **Code:** the paper links none (scripts are "available upon reasonable request"), so none was read.
- **Dataset:** I did not look at any dataset files.

**Claims**

| | Count |
|---|---|
| Claims, all resting on both datasets | 43 |
| With a quote | 40 |
| Marked `inferred` (numbers only in supplement tables) | 3 |
| With statistics | 40 (118 p-values) |
| With a criterion | 43 |
| With expected values | 6 |

The checker exits non-zero. It reports 93 p-values as "not found, confirm by reading", because they appear only in the supplement:
- 47 are found when the supplement's text is added to the check.
- The other 46 are printed only inside Figures S3–S10, and I read them from the images.
- There are no schema or quote errors.

**Details the paper leaves open** (readings are in the file's header or in the criteria)
- **Preprocessing:** ICLabel rejection rule (most probable class, or EEGLAB's default flags), and whether bad time windows were deleted or kept. The ASR threshold is not stated, so EEGLAB's default is used.
- **Sources and connectivity:** how sources are averaged into regions (sign-aligned or plain mean), and how phase is computed for wPLI (Hilbert on the whole recording, or per-window spectra). The path-length convention is also unstated, so the toolbox's is used.
- **States:**
  - Whether the k-means input is raw or normalised.
  - Direction and scaling of the validity criteria.
  - Explained variance as a sum or an average.
  - No lateralisation measure is given. I set a standard one, plus a rule for matching states to the paper's BNS numbers.
- **Statistics:**
  - NBS by extent, by intensity or by edge-wise FDR.
  - Test tails are not stated, so two-tailed is used.
  - How each person is assigned to a channel array (channel names or dataset).
  - Which 91 metrics enter the PCA, and how they are scaled.
- **Figure 8:** which graph and temporal metrics are meant. The text places the BNS 5 attention correlations in unmedicated FEP, while the legend can be read as medicated FEP.

**Missing from the paper's files**
- No PDF or image of main Figures 2–8 was supplied, and PMC returned a reCAPTCHA page, which I did not try to get past. Any r or p values printed in those figures are unread. Claims resting on them use the paper's 0.05 threshold as a bound and its |r| > 0.5 reporting rule.
- If you can supply those images, check Figures 5, 7 and 8 first.

The header also lists six inconsistencies within the paper. Examples are mean ages swapped between the Methods and Table S1, and static group differences called significant although the Discussion says they would not survive multiple-comparison correction.
