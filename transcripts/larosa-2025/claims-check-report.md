**Checker result:** `claims/larosa-2025.yaml: 38 claims, 38 quotes, 100 statistical values, 92 problems`

All 38 quotes are word for word. All 92 problems are p-values missing from the main text. They come from the supplement's spreadsheet (mmc2), where I read them and they match. I also compared the criteria with the paper's code at commit f428913. I did not look at the dataset's data, only at the paper's own supplement.

**Changes**
- **Tukey's test (header F):** the file left open which means the test compares. The summary rows in mmc2 give its printed values only with least-squares means, so that is now fixed.
- **Cosine similarity index (header E):** I added an open detail. The code counts interaction runs shorter than 5 frames, while the Methods can be read as excluding them. The code's version is the main result and the other is a second reading.
- **`figs1b-susceptible-less-interaction`:** I added the form of the Wilcoxon test that gives the printed p-values.
- **`figs1c-susceptible-more-corner`:** the file treated this finding as unsupported (p = 0.073), but that p-value is a misprint. The printed H means p = 0.0345, and the pairwise tests (0.0237 and 0.0456) are printed on the wrong sheet, Fig S3. The data support the text.
- **`figs3-avoidance-second-cohort`:** the corner tests printed there belong to Fig S1C. The cohort's own ratios give H = 10.04, p = 0.0066. I also noted a weight-change difference that contradicts the legend's title.
- **`fig5b-controls-explore-familiar-less`:** new claim. The Results state this finding for all three memory measures, and no claim covered it.
- **`fig5d-novelty-preference-predicts-interaction`:** I added evidence that column titles in that block of mmc2 are swapped.

**Still open** (recorded in the file)
- Neuron reactivation (`fig3d`, `fig3e` claims) is defined nowhere in the paper, supplement or code.
- How approaches, escapes and cup exploration were scored is not stated.
- Figure S3A and mmc2 give different interaction ratios.
- For Fig 5D, the paper does not settle whether the novel and familiar titles or the groups are swapped.
- No PDF of the main text was supplied, so Figures 1 to 5 were not seen.

**Ready:** yes, `ready: true`. The open points are named in the criteria or the check entry, with readings or assumptions where a method is missing. Nothing was committed or pushed.
