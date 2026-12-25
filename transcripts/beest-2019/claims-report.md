I wrote `claims/beest-2019.yaml`. The quote checker reports 30 claims, 30 quotes, 20 statistical values and 0 problems. Nothing is committed.

**Text read.** The registry names the SSRN preprint ("A Fovea-Like Representation of Space in Mouse Visual Cortex"). The text under `paper/` is its version of record instead: Nature Communications 12:4029 (2021), "Mouse visual cortex contains a region of enhanced spatial resolution". It has the main text, Methods, Supplementary Information (Supp. Figs 1 to 8), the peer review file and the reporting summary. All claims come from that version.

**Code read.** github.com/fattsmellf/Focea-pRF-Fits at commit af76819, which only covers the wide-field pRF fit for one example session. It settles two details: Gaussians with a negative gain are excluded, and fit quality is Pearson's r. The rest of the analysis code is deposited among the dataset's own files on EBRAINS, so I did not read it.

**Counts.**
- 30 claims, all with quotes.
- 16 claims record statistics (20 entries).
- 16 have expected values.
- All 30 have a criterion.
- 5 are claims of absence, each judged on the paper's own test: stimulus-morphing control, binocular against monocular scatter, cell number against eccentricity, RL/AM/PM slopes, and the layer ANCOVA.

**Details the paper leaves open, with the readings named:**
- **Fig 1f bin width:** 5° (the bin Fig 2c uses) or 10°.
- **Where r² > 0.9 is computed:** on the binned surface or per pixel. Supp. Fig 3b's 81% per hemisphere favours the binned surface.
- **How the minimum-size location was fitted:** focea centre as free parameters on pooled pixels, per hemisphere then averaged, or the minimum of the interpolated surface.
- **Wide-field CMF method:** Jacobian of the maps, or cortical area per visual-field bin.
- **Binocular boundary in Supp. Fig 3b:** 15° or 30°. Also whether the regressions are per pixel or per bin.
- **Scatter binning:** the Methods say ten 10%-of-cells bins, while the Results and legend say 10° sliding windows. Both are named.
- **Equation 13:** the text layer garbles it; the reading is x = exp(log(a·v)/b), and the author should check it in the PDF.
- **r-eccentricity of a window's pRF:** hull centroid, mean RF centre, or the centre cell's RF. Also the minimum cells per window (3 or 2), and whether 0.25 is the mean over mice or the example mouse.
- **Raw-image window placement:** every pixel or a grid.
- **Higher-area regressions:** cells pooled across mice, or with mouse as a covariate.
- **Behaviour:**
  - The across-location test: 1 degree of freedom as the Methods state, or positions minus 1.
  - Pooling the four lateral positions: pool their trials, or average four fitted thresholds.
  - Fig 7a prints 0.43 for the inferior location against the text's mean of 0.47; I read the figure value as the example mouse.
- **Eye tracking:**
  - The denominator for the 99.5% figure: example mouse, all mice pooled, or mean over mice.
  - What the paired t-tests pair: eyes, mice, or recordings.
  - The torsion gain: mean of two slopes or one pooled fit.
  - The FOE definition and the regression behind the Wald test.

Choices that cannot change an outcome are flagged as standard choices: the null-draw count and the stratification seed. A few thresholds were set by me because the paper gives none, and each criterion says so: "approached", "close", and the bounds of the small-pRF region.

**Missing or unreadable:**
- The PDF could not be rendered (pdftoppm is not installed). So the layer assignment of the Fig 2d per-layer slopes (n = 1003/337/452, β = 0.032/0.094/0.057) is left for the author to read off the figure.
- AL, AM and PM cell counts are not given in the paper.
- The dataset description covers the wide-field, electrophysiology and two-photon data, but not the acuity task or the freely-moving eye tracking. The Data Availability statement places "All data" at this DOI anyway, so I left those claims on the default (`data: dataset`) for the author to check.
