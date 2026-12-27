**Checker:** `claims/baier-2025.yaml: 60 claims, 60 quotes, 136 statistical values, 10 problems`

All 60 quotes match. The 10 problems are P-values printed as "4*10 −5" and similar in the Extended Data legends, a form the checker does not know. I read each one there and it is right.

**The file is ready for an attempt** (`ready: true`). No claim was added or removed, and no ID, expected value or recorded statistic changed.

## Changes
- **P1, `fig2a-low-contrast`, `fig2a-freezing-by-contrast`:** the file left open whether a mouse that escapes also counts as freezing. The printed numbers settle this for Fig. 2a. Only 1 of 27 and 10 of 32 freezing mice give P = 0.0177, and 10 is the number of *P. polionotus* that did not escape. Escaping mice are therefore not counted, and the other reading is a variant.
- **`fig3i-dpag-inhibitory`:** the nine control sections are per species. The 72 sections less 7 excluded match the legend's numbers only that way, so the option to pool them is gone.
- **`ed3p-inhibitory-enrichment`:** the statement went beyond the paper ("unlike in *P. polionotus*") and is reworded.
- **`ed5e-selectivity-firing-rate`, `fig4h-explained-variance`, `ed5-periescape-correlations`:** the statements now cover all the tests that are judged. The `fig4h` criterion now describes its second measure, the running weight minus the stimulus weight.
- **`fig4i-spontaneous-escape`:** recordings under all light conditions enter, as the Methods say.
- **`ed6-visual-responses-similar`:** the cells are named, and the decision rule is marked as the registry's.
- **`ed6-spontaneous-stops`:** z > 4 is added as a reading beside z > 2.
- **`fig5jk-laser-power`:** "more often" now points to `fig5i-opto-acceleration`, where it is judged.
- **`ed9-adjusted-speed-index`:** the 1 s baseline and the deceleration results are added. With the slope measure, ChR2 does not differ from sham in *P. polionotus* (P = 0.605).
- **`fig5n-control-species-difference`:** "with greater vigour" is added, from the quoted sentence.
- **Header:** it now notes that the FOS mouse counts disagree (21 and 66 in Methods, 19 and 42 in Fig. 3b). It also lists Extended Data Fig. 3c, 3e and 3g as having no claim.

## Still open
- The paper's code is only in the Dryad deposit and was not read. It may settle some of the points below.
- The P-values for Fig. 5j, 5k and 5n and Extended Data Fig. 7d are printed only in the panels, which were not available.
- The paper does not state:
  - the window for counting escape and freezing in most panels
  - whether escaping mice can count as freezing outside Fig. 2a
  - the multiple-comparison correction for the recordings
  - how "approximately twofold" was obtained
  - which distributions Extended Data Fig. 5k, 5o and 5s compare
  - which area the cells in Fig. 4g and 4h come from
- The Results say *P. maniculatus* escaped more often and faster in the FOS experiment, but give no test or number. It has no claim, and this is recorded under `checks`.
