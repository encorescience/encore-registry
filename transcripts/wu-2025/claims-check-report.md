## Report: `claims/wu-2025.yaml`

**The file is ready for an attempt** (`ready: true`). Nothing was committed or pushed.

**Checker:** `37 claims, 35 quotes, 34 statistical values, 0 problems`. This needs the SI text given along with the main text. With only the `.txt` under `paper/`, it reports 2 problems, because the quotes for `figs2cd-opposite-directions` and `appendix2-space-time-symmetric-null` are in the SI PDF.

### Changes, by claim
- **r² definition, in header (L)** (`fig5c`, `fig5d`, `fig5e`, `fig5f-symmetry-model-contrast-time`, `figs4cf`): this was the main error. The file defined r² as that of the fit over individual values. In the authors' notebook the plotted r² is the squared correlation between predicted and mean metrics over the 32 measurements. I corrected it and kept the old definition as a variant.
- **Header:**
  - Added the dataset version the paper cites, 0.250125.0601.
  - Added how the code applies the 0.8 threshold for keeping networks.
  - Noted that the Results and SI disagree on the mirrored training movies. The code agrees with the Results, so that is followed.
- **`fig3-symmetry-suite`:** now says that patterns with space reversal symmetry were left out.
- **`figs3-mean-responses`:** the statement implied that S4, S12 and S16 were all the stimuli with net motion. S8 has it too, with a small response.
- **`fig4-s2-s20-contrast-and-contrast-time`:** notes two S20 metrics that are not significant when unpooled.
- **`fig5a-many-break-time`, `fig5b-many-break-contrast-time`:** the partial outcome now also covers counts above the tolerance, and for `fig5a` means outside it.
- **`fig6-models-same-direction-as-flies`:** reworded to "stimulus parameters such as contrast". `data` is now `with_inputs`, because the test also uses the fly responses.
- **`fig7ij-depth-restores-symmetry`:** removed the "6 of 8 cases" bound, which was not in the paper. "Tended to" and "remained" are now marked as open. The readings given for them are mine, not the paper's.

### Still open
- **Printed panels:** Figures 1, 4, 6 and 7 are not in the supplied text. I checked the significance marks for 1E to 1H, 4A and 4B only against image files in the authors' repository.
- **Contradictions in the paper:** it disagrees with itself on S20, on S4, on the sixth strongest contrast-time response, and on Gaussian networks with S14. The claims name each conflict.
- **Multiple-comparison correction:** the Figure 5 legend and the code differ, so both stay as readings.
- **Network responses:** the paper gives no bound for "nonzero", "negligible" or "similar", so those claims are judged on signs and order.

I did not open any data files. One read of a saved tool output was denied, so I read the same source code from a clone of the public repository instead.
