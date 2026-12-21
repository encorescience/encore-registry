I've worked through the round-2 report. No outcome changed and nothing is proposed for round 3. The verifier agreed with all 47 outcomes and with the four assumptions behind fig2e, fig3h, figs5-2 and fig6eh. The tally is still 37 reproduced, 2 partially reproduced, 1 not reproduced and 7 blocked. `python tools/entry.py all entries/li-2021` passes (7 s) and `check` reports 0 errors.

**Added**
- **fig2g caveat.** The cell `integrity-by-claim` now also counts, in each open-field panel, how many pairs of different animals share a single value, against what chance gives under the values' own spread. It flags a panel when that many would happen by chance less than 1% of the time. Figure 2G is flagged with 5 shared values where 0.91 are expected (probability 0.0024). No other panel is newly flagged, so 16 of the 40 tested claims now rest on anomalous panels instead of 15. The fig2g result, its record notes, the Summary and the README now carry the same caveat as fig1k.

**Corrected**
- **Summary, Figure 3:** it now gives all 8 shared values by panel (3I, 3G and supplement 2C). Finding 5 now includes the three supplement 2C values and says the two 3G values (5 and 4 significant digits) are weaker evidence on their own. The fig3g result says the same.
- **README, Figure 2 supplement 2:** it now says only the male 24 h allogrooming times are another group's values, which is all cell 9 shows.
- **README and Summary, Figure 6:** they now name the 8 printed F values that are not reproduced. Two are male 6C values about 2% off; the 6C male treatment 2 F matches.
- **Cell 137 and the fig6cd notes:** 4.789 is now described as within tolerance but not equal to the printed 4.680.
- **fig3g:** female Dio gives p = 0.971 where the legend prints 0.977. I corrected this in cell 80, the fig3g notes, and the Tukey deviation (in every outcome that carries it). The Summary and the Tukey question now say the pooled form matches the printed post hoc p values to within 0.01.
- **figs1-5:** -7.550 is now given against the printed -7.548 (cell 48 and the notes).
- **Finding 1:** the statement now says the other values differ by round amounts, among them 1, -10, 1000, 2000 and 3000.
- **Finding 12:** severity changed from minor to major, as the verifier gave.

**Recorded**
- Round 2 is under `verifications`, with all 47 claims marked as agreed, the verifier's reasons in its own words, and my responses.
- Its `findings` list has findings 1 to 5, all agreed as critical and kept, and finding 12, which the verifier disagreed with and I changed to major.

**Not done**
- The photometry windows and baseline are still uncheckable, because the deposit holds only per-animal means. I recorded this as unchanged.
- The report raised no new place where the claims file misreads the paper, so I added nothing to `questions/li-2021.yaml`.
- Several untracked dotfiles and directories (`.bashrc`, `.idea`, `scripts` and others) are in the checkout. They are not mine and I left them alone.
