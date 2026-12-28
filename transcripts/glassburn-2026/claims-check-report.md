**Checker:** `claims/glassburn-2026.yaml: 46 claims, 45 quotes, 41 statistical values, 0 problems` (same before and after my edits)

I checked all 46 claims against the paper text. I found no wrong statement, quote, source, p-value or expected value. I recomputed the chi-square and Fisher tests from the paper's counts, and they give the printed P values. No claim comes from outside this paper, and every main finding has one. No claim id was changed.

**Changes**
- **Header, burst-wave firing:** the paper does not say whether cells were classed from recordings at rest or from about -60 mV. Both are now named as readings.
- **Header, proportions:** the count that decides between Fisher and chi-square is now stated as the total over both groups. Only that reading fits the tests the paper reports.
- **`figa2c-tac1-negative-rebound`:** added variants on the paper's own counts, Fisher P = 0.099 and continuity-corrected chi-square P = 0.100. The criterion still uses the paper's chi-square test (P = 0.0487).
- **`fig3e-pv-fast-spiking`:** the baseline of the current steps is now named as open. The Results give 13 cells, and Figure A2I shows 10 from -60 mV.
- **`fig5-burst-wave-subset`:** the step at which the first interspike interval is measured is now marked as an assumption. The denominator is stated as all 290 patched cells.
- **`fig1c-fg-cells-increase-posterior`:** the comparison of halves and the rank correlation are now labelled as the reader's measures, not the paper's.
- **`figa5c-inward-outward-latency-similar`:** added `depends_on` for the two claims that select its responding cells.
- **`fig2g-anterior-posterior-similar`, `fig2h-dorsal-ipsi-contra-similar`, `tablea2-ventral-nos-no-region-preference`:** recorded the Tukey-Kramer correction, as the other post hoc entries do.

**Still open (recorded under `checks`)**
- No PDF of the article was supplied, so the figures were not seen. Claims on panels rest on the legends and the Results.
- The paper gives no numeric rule for a light-evoked response, a failed release, rebound firing or burst-wave firing. Thresholds for calls made from the traces will be assumptions.
- 27 of the 290 cells, 5 of the 65 mice and 2 of the 22 burst-wave cells belong to no group the paper describes.
- The paper does not say whether the amplitudes in Figure A5D are signed or absolute. The file's preference for signed has thin support.
- The mediolateral interactions in Table A1 and the absence of a virus effect have no claim, because the paper does not present them as main findings.

**Ready:** yes. The check entry has `ready: true`. Nothing was committed or pushed.
