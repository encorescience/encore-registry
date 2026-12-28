I wrote `claims/gong-2026.yaml` with 39 claims. The quote checker reports 0 problems, and a second reader has not yet checked the file.

**Text read**
- I read bioRxiv preprint version 1 in full (main text, legends, Methods), plus the supplement PDF: Extended Data Figs. 1 to 6 and Tables 1 and 2, read as page images.
- I read the linked package Microstructure.jl at commit 1e53cfb. It has the models and estimators, but not this paper's settings.
- I also searched the later `fiber_template` code (same macaques) for mentions of this paper; no criterion uses it.

**Claims**

| | Count |
|---|---|
| With a quote | 34 |
| With an `inferred` note (values only in the supplement) | 5 |
| With statistics (the paper reports no test, p-value or interval) | 0 |
| With a criterion | 39 |
| With expected values | 12 |

- **Macaque data (17 claims):** 8 use the dataset alone, one of which is a simulation of the macaque protocol. The other 9 are `with_inputs`, because they also need the CIVM template.
- **Human data (22 claims):** these are `elsewhere`, since the paper places the human data in DANDI:001278. That dandiset is not in `papers/datasets/gong-2026.yaml`, so consider listing the paper on it.

**Details the paper leaves open** (O1 to O9 in the opening comment)
- **SNR mask:** whole brain, or white and gray matter only.
- **T2 fit:** all 32 echoes, or without the first; summarised by mean, median or mode. The "typical" macaque is not named, so the readings are any one brain or the average of four.
- **Network design:** the package's automatic architecture, or the one in its SANDI guide.
- **Fixed diffusivities:** soma diffusivity is 2.0 or 3.0 µm²/ms. The symbol fixed to 0.6 is lost in the text, and I read it as neurite parallel diffusivity.
- **Region labels:** the merged CIVM labels are not listed, so the author must choose and list them.
- **Boxplot unit in Fig. 6b:** voxels, or one value per macaque.
- **Comparisons in Fig. 6:** the paper does not say what "larger" motor-cortex cell bodies or a "highlighted" cerebellum are compared with; readings are named in each claim.
- **Dot fraction:** the source data are not stated. The readings are the macaque multi-dimensional, macaque high-resolution or human data.
- **Figures judged by eye:** Figs. 2, 3 and 5 and Extended Data Figs. 2 and 3 have no measure, so any measure would be the author's assumption.
- **Tractography and axon-diameter MCMC settings:** not given. The package's guide has an MCMC example, but nothing covers the tractography settings.

**Inconsistencies in the paper**
- Human high-resolution SNR is about 25 in the text, but 35.2 and 23.4 in the table. Both are named as readings.
- The intermediate macaque Δ is 15.2 ms in the Results and 15 ms in the Methods. Either is accepted.

**Missing**
- **Main-text PDF:** I read Figs. 1 to 6 from their legends and the Results only. The values plotted in Figs. 4 and 6 are not in the file, nor are the regions and direction of the axon-diameter trend in Fig. 6e.
- **Analysis code:** the paper says it "will be available", and I found no repository described as this paper's code.

For three claims the paper gives no usable measure, so I chose one: the white-matter dot-fraction tolerance (0.05), and the posterior-spread comparisons in the two axon-diameter claims. The second reader should look at these first.
