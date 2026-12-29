**`claims/majumder-2026.yaml` is ready for an attempt (`ready: true`).** I corrected 11 claims and the header, and every claim id is unchanged. Nothing was committed.

**Checker:** `65 claims, 65 quotes, 136 statistical values, 4 problems`. All quotes match. The four problems are p-values printed only inside supplement panels, and I confirmed each by eye: 0.518 (S4i), 0.69 (S9j), 0.38 (S9q) and 0.049 (S13g).

**Changes by claim**
- **Header:**
  - Reworded the participation ratio, which was ambiguous.
  - Added three inconsistencies in the paper: what "Mode 1" means, the text on trial numbers against Supplementary Table 3, and that table's highlighting for Fig. 3l.
- **`figs1f`:** noted that the legend says the time from jaw onset to lick also changed.
- **`figs1gi`:** listed all six highlighted trial-number changes; the file had two.
- **`fig1e`:** named the bootstrap's resampling unit as open, with two readings.
- **`fig2e`:** added the tests and criterion for spine enlargement, which the statement claimed but nothing tested.
- **`figs3-4`:** added the p-values for spine density and volume.
- **`figs10c`:** noted that the paper prints no test of the slopes against zero.
- **`fig4eh`, `figs13h`:** corrected the model's input angles and amplitudes from the paper's code.
- **`fig5-tagged-counts`:** specified that the recorded cells are pyramidal units, from the legend's sums.
- **`fig5jk`:** named both possible group comparisons.
- **`fig6c`:** removed the statement that PTupper and IT manipulation do not differ from control, which the text never says.
- **`fig6i`:** changed the PC1 p-value to the Fig. 6i legend's < 0.002.

**Still open**
- The main article PDF was not supplied, so p-values printed only inside Figs. 3n to 3p (left), 5g, 5i to 5k and 6b to 6d are unread. The PTupper p-value in Fig. 6h is also unread.
- Fig. 6b has no claim, because no sentence in the paper states its result.
- `fig3l` rests on p = 0.012 against a level of 0.0125, so its outcome may change with the bootstrap seed.
- The paper and code do not give the cells entering the modes, the window for activity explained, or the unit of the Kruskal-Wallis tests. The file lists the readings for each.
- Six claims that the paper judges by eye use decision rules written for this file.

**Temporary files:** a cleanup command was blocked, so the rendered pages, the code clone and my scripts remain in `/tmp/claude-1001`. `git status` also shows untracked entries such as `.bashrc` and `.mcp.json`. They look like sandbox placeholders; I did not create them, and they should not be staged.
