The Zhang et al. 2022 attempt is finished and handed over for verification: 24 claims reproduced, 9 partially reproduced, 0 not reproduced and 8 blocked. `entry.py check` gives 0 errors, and the clean-environment run passes. I haven't verified my own work, and nothing is committed.

## 1. Outcomes

\* means the outcome rests on a stated assumption (26 of the 33 tested claims).

| Claim | Outcome | Main result |
|---|---|---|
| fig1-td-cells-4box, fig1-hd-cells-4box | Blocked, data missing | Only selected cells are deposited |
| fig4-bd-cells-2box, fig4-hd-cells-2box | Blocked, data missing | Same reason |
| table2-td-after-2box-experience | Blocked, data missing | The 15 TD cells are there; the absence of BD cells can't be tested |
| fig2c-fourfold-in-all-cells | Blocked, data missing | Needs all recorded cells |
| fig8b-md-in-dysgranular | Blocked, data missing | No subregion or depth per cell |
| cluster-quality-no-difference | Blocked, data missing | Needs all recorded cells |
| fig2a-bc-td-share | Reproduced* | 9/67 |
| fig2a-bc-td-single-compartments | Partially* | 3 of 4 median vector lengths too high |
| fig2a-bc-td-rotates-90 | Reproduced* | V = 8.98 |
| bc-td-not-bidirectional | Reproduced* | p ≥ 0.79 |
| fig2b-wc-td-share | Reproduced* | 28/67 (paper 29) |
| fig2b-wc-td-single-compartments | Reproduced* | All four means within tolerance |
| fig2b-wc-td-rotates-90 | Reproduced* | V = 16.16 |
| td-unclassified-share | Reproduced* | 30/67 (paper 29) |
| no-hierarchy-of-compartments | Reproduced* | 0 directional cells in the first box baseline |
| fig3-td-kept-in-dark | Reproduced* | 20/28, 15/25, 10/25 |
| fig3b-dark-weaker-tuning | Partially | Vector length matches; the TD score also falls from dark 1 to dark 2 (p = 0.018) |
| fig3c-crosscorrelation-stable | Reproduced | D = 0.167, p = 0.378 |
| fig4b-bc-bd-share | Reproduced* | 9/48 |
| fig4b-bc-bd-single-compartments | Reproduced* | Medians 0.218 and 0.231 |
| fig4b-bc-bd-rotates-180 | Reproduced* | 174.0 degrees |
| fig4c-wc-bd-share | Partially* | 19/48 (paper 22) |
| fig4c-wc-bd-single-compartments | Partially* | Lemon mean 0.896, limit 0.88 |
| fig4c-wc-bd-rotates-180 | Reproduced* | 180.4 degrees |
| bd-unclassified-share | Partially* | 20/48 (paper 17) |
| fig5b-bd-in-open-arena | Reproduced* | 13/32 (paper 14) |
| fig5c-md-in-cylinder | Partially* | 31/74 = 41.9%, limit 41.8% |
| fig5-no-multidirectional-in-1box | Reproduced* | Counts of 3, 1 and 3 |
| fig5d-cue-rotation | Reproduced* | 21 of 24 cells follow the card in every rotated trial |
| fig6a-preferred-directions-uniform | Reproduced* | p ≥ 0.139 |
| fig6b-dwell-times-uniform | Reproduced* | p ≥ 0.36 in camera coordinates |
| fig7-few-egocentric-cells | Reproduced* | 4 cells |
| fig7-single-trial-eb-md-over-hd | Reproduced* | chi2 = 11.37, 11.55 and 0.04 |
| fig9-waveforms-md-larger-broader | Reproduced | All means and F values match |
| fig9b-gmm-clusters | Reproduced | 77/102 and 109/115 |
| fig10a-isi-latency | Partially | Direction holds; 40, 40 and 35 ms against 88, 90 and 42 |
| fig10a-burst-index | Partially | Direction holds at 6 ms; the printed values need 12 ms |
| fig10b-theta-no-difference | Reproduced | p = 0.055 |
| fig10c-tuning-width | Partially* | HD exact; TD 0.23 degrees below its limit |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Unselected cells are missing (major).** Only 142 of 743 4-box cells and 75 of 575 2-box cells are deposited.
- **Raw behaviour and anatomy are missing (major).** There are no positions, head direction samples, LFP, shuffled correlograms or subregions.
- **`burst_index` uses 12 ms (major).** The Methods say 6 ms.
- **`isi_fwhmx` was made with two settings (major).** They are spread unevenly over the cell groups and not labelled.
- **Minor problems:**
  - The open-arena outline misses part of the trial.
  - -1 is used for missing cluster quality.
  - Trial types, compartment order and the head direction sign are undocumented.

**Problems in the paper**
- The deposited code and the Methods define the tuning measures differently.
- The Fig. 3B dark 1 against dark 2 t-test does not match the data, while the panel's other five statistics do.
- Two F values in Table 3 do not match the data.

**Main assumptions**
- I used the deposited code's measures, because all 217 cells pass their selection only with those.
- Whole-box shuffle thresholds stand in for the missing single-compartment ones.
- A substitute shuffle, built from spike times and dwell maps, replaces the one that can't be rebuilt. Its thresholds are about twice the deposited ones for the BD and TD scores.

**Questions for the paper's authors** (each recorded as a finding)
1. How are compartments counted for BC-TD and WC-TD cells, and which shuffle was used?
2. Which samples do the KS tests compare?
3. How do trials combine for the egocentric criterion, and what is the 50% distance shift relative to?
4. How is tuning width defined?
5. How do dwell times enter the Rayleigh test?
6. How was the absence of a compartment hierarchy judged?

I have no questions for a reader.

## 3. Where the protocol was unclear

1. **Dependents of blocked claims.** It says a claim that depends on a blocked claim is blocked too, which would block most of this paper. Because the selected cells are deposited, I tested those claims and said so in their notes. This departs from the text, so please confirm it.
2. **Methods and code disagree.** It doesn't say which wins when the deposited thresholds fit only the code. I adopted the code's measures and ran the Methods' version as a variant for the selection and subgroup counts and some other claims.
3. **Code found inside the dataset.** The criterion for `fig10c-tuning-width` lists readings written before anyone saw the code. I let the code's definition decide, as an extra reading. Under the listed readings alone, the tests don't hold.
4. **Missing control data.** No rule covers a shuffle that can't be rebuilt. I used a substitute, marked as an assumption, instead of blocking.
5. **Share claims just outside tolerance.** It doesn't say whether these are partial or not reproduced. I used partial where the subgroup is present but its size is off.
6. **When to set `assumed`.** The flag is defined for methods the paper leaves open. I also set it where the Methods are explicit but the data fit only the code.
7. **Statistics that don't match the data.** It is unclear whether a printed statistic the data contradict is a finding about the paper or the data. I filed the Fig. 3B one under the paper.

## 4. Runtime and failures

- The notebook takes 93 s, and the full clean run 1 min 46 s. The work ran from 05:32 to about 06:15 UTC.
- My first full draft run included three HD cells in the Fig. 3 dark-trial claims, which concern TD cells only. I fixed this before writing any conclusions.
- Two early scripts crashed and were fixed; nothing failed in the final run.
- No outcome depends on the random seed.

The results are in `entries/zhang-2022/` and `attempts/zhang-2022-01.yaml`, and the verifier's files are in `executed/zhang-2022/handover/`.
