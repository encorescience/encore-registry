I wrote `claims/azimi-2020.yaml`. The checker finds all 49 quotes and statistical values and reports 0 problems.

## Text read
- **Article:** the full text of the eLife article (PMC7138610, served by Europe PMC), including the Methods and all figure-supplement legends.
- **Read from outside `paper/`:** the stored text has no equations or figures. I read Equations 1 to 7 from the same article's XML at Europe PMC, and Figures 3 to 9 with their supplements from eLife's images.
- **Supplement:** the only supplementary file is the transparent reporting form, which I did not read.
- **Code:** the paper links none.
- **Dataset:** I read only the title and abstract on Dryad, not the files.

## Claims

| | Count |
|---|---|
| Claims | 49 |
| With quotes | 49 |
| With statistics | 39 |
| With expected values | 28 |
| With criteria | 49 |

## Details the paper leaves open, with the readings named
- **Permutation correction:** never described. The readings are the largest t under sign flips, a sign-flip p-value per comparison, or the t test's own p-value. Sign flips over 4 animals cannot reach p < 0.05, so claims with n = 4 use the t test's own p-value. The two larger-sample absence claims (`fig5biii-magnitude-equals-component`, `fig6b-mdl-magnitude-restored`) assume the largest-t correction.
- **Response window (w1):** centred on each condition's own peak, or on the control peak.
- **Early window (red rectangle):** the bounds as drawn (about 0.7 to 6.9 s), or the significant period.
- **Unit for multi-unit tests:** animals or pooled units, plus recordings for the onset latency.
- **Contrast "magnitude" (Figures 8 and 9):** with or without baseline subtraction, or the peak.
- **Naka-Rushton R2:** over mean peaks or single animals.
- **Gray stippled curve (Figure 8Di):** the legend and the text define it differently.
- **Smaller points:** detrending method, gain per animal or per mean trace, time zero for time to peak, "two-paired t test", and what the 0.78 and 0.52 values measure.

Three criteria use a rule of mine where the paper judges by eye: `fig5s1-mua-baseline-explained`, `fig8d-normalization-needs-spontaneous` and `fig9c-awake-normalization-by-gain`. Only the first and third say in the file that the rule is not the paper's.

## Problems in the paper
- **Misprints:** "−0.450.02" is read as −0.45 ± 0.02, and the awake "−0.11±0.3" as ± 0.03, which matches the figure.
- **p-values that don't follow from the printed mean, SEM and n:** for example −0.18 ± 0.03 with n = 6 and p > 0.05. That test is reported but does not decide the outcome.
- **Grating onset:** the Methods put it 700 ms after photostimulation onset, but Figures 8 and 9 draw it earlier.

No claim was dropped for missing information. The example DRN recording and the cortical maps (Figures 1 and 2) are probably not in the dataset, since the paper describes it as source data for Figures 3 to 9.
