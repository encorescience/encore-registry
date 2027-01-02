I wrote `claims/kura-2025.yaml` with 37 claims, and it passes the schema. All 36 quotes are verified word for word. The checker still exits with 13 "value not found" notices. All 13 are p-values from Tables S1 and S2, which exist only as images in the supplement. I confirmed each one, and the means and errors I took from those tables, by reading the tables at full resolution.

**Text read**
- **Article:** the PubMed Central version (PMC12412631) with its Methods, and the full supplement (Figures S1 to S12, Tables S1 and S2).
- **Main figures:** `paper/` had no main PDF, so I read Figures 1 and 3 to 7 from the article's page on PubMed Central. Figure 4's numbers exist only in that image.
- **Code:** the linked task code (commit 489d697) shows that marker 1 is congruent and marker 2 is incongruent. No analysis code is linked, so I used the help text of the Homer3 functions the paper names.
- **ROI channels:** I named them by fitting the dots in Figure 3 to the linked array designs. The fit gives exactly the stated 6, 11 and 14 channels per side.

**Claims**

| Item | Count |
|---|---|
| Claims | 37 |
| With a quote | 36 (1 `inferred`, from Table S1) |
| With statistics | 20 (47 p-values) |
| With a criterion | 37 |
| With expected values | 16 |
| On both datasets | 26 |
| On `openneuro-ds006459` only | 4 |
| On `openneuro-ds006460` only | 7 |
| `with_inputs` (Colin27 head model) | 10 |

**Details the paper leaves open, with the readings named**
- **Blocks rejected by eye:** use the rejections recorded in the datasets, or reject none. The two claims on block counts need that record.
- **Per-block time course:** blocks cut from the GLM output with nuisance terms removed (best supported), from the preprocessed signal, or from a separate fit per block.
- **SNR average:** both wavelengths or each alone, with or without the 8 mm channels.
- **Cluster test:** cluster size or summed t. The cluster-forming threshold and sign flips are standard choices, stated as such.
- **Images:** long channels only or all channels, and which wavelength sets the ROI.
- **Performance:** missed trials as errors or left out, and response times over all answered or only correct trials.
- **Visual judgements:** "medial", "superior", "localized", "cross-talk" and "sensitivity" have no measure in the paper. The measures in those criteria are my readings and are labelled as such.
- **Individual claims:** a few further ambiguities are named in the criteria they affect.

**Missing from the paper**
- The list of rejected blocks.
- The analysis code and the Homer3 version.
- The units of the sensitivity matrix, so the image claims are judged on the tests and not on absolute values.
- Which subject lacks performance data.

The file's opening comment also lists four places where the paper contradicts itself. One example is Figure S9, which marks a comparison as significant that Tables S1 and S2 give as p = 0.660.
