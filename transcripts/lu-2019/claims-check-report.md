`claims/lu-2019.yaml` is ready for an attempt (`ready: true`). The figures could not be opened, so what was read only from them is unchecked.

**Checker, after the edits:** `claims/lu-2019.yaml: 17 claims, 15 quotes, 22 statistical values, 0 problems`

I also compared every expected mean and tolerance with the text and tables, and recomputed the ANOVA p-values and effect sizes. No recorded value needed changing. Each main finding has a claim, and no claim comes from outside the paper.

**Changes by claim**
- **`fig4-prestimulus-cluster`**
  - The criterion left out how the permuted statistic is formed. The Methods sum F over the points of the cluster found in the observed data, and form no new clusters per permutation. This can change the p-value, and it also applies to `tfd-baseline-corrected-no-cluster`.
  - The statement now says the cluster is dominant at alpha frequencies. This is reported but not judged, because the paper gives no measure of it.
- **`tfd-baseline-corrected-no-cluster`**
  - I removed an inference about laser-elicited oscillations that the Results do not state.
  - The criterion now says that testing all channels comes from the Methods, as the Results sentence names no channel.
- **`fig4-prestimulus-magnitude-music-lower`**: the outcome was undefined when the condition effect holds with music lowest but neither comparison is significant. It is now partially reproduced.
- **Opening comment**
  - The printed p-values fit Greenhouse-Geisser adjustment only where sphericity is violated.
  - Two more inconsistencies in the paper are listed: the Abstract states the noise effect on P2 without qualification, and the skin temperature effect size does not follow from its F.

**Still open**
- **Figures:** they are not under `paper/`, and Europe PMC timed out, then returned HTTP 500. Unchecked are:
  - the "n.s." brackets behind `fig2-unpleasantness-noise-silence` and `fig4-prestimulus-magnitude-noise-silence`
  - the three marked electrodes in `fig4-cluster-central`
  - the Figure 3 bar heights in the opening comment
- **`gender-no-influence`:** it has no criterion because Supplementary Tables 1 and 2 were not supplied. It stays `methods_underspecified`.
- **`fig3-p2-amplitude-noise-trend`:** the p < 0.10 bound for a trend is a convention, not the paper's, and the criterion says so.
- **Magnitude scale (uV/Hz):** the text does not settle it, so the three means in `fig4-prestimulus-magnitude-music-lower` may not be comparable.

Nothing was committed or pushed.
