I wrote `claims/meijer-2020.yaml` with 52 claims. The checker finds every quote and no schema errors. It still exits with 4 "value not found" notes: p < 10⁻⁵ (twice), 10⁻⁸ and 10⁻⁹. The text file garbles the minus sign in those exponents, and I confirmed all four on the PDF pages.

**Text read**
- I read the version of record (Cell Reports 31, 107636) with its STAR Methods and supplement (Methods S1, Figures S1 to S5). I also viewed the pages with Figures 1, 2, 4, 5 and S1 to S5.
- The only code the paper links is the network model, ModelDB 263992 (commit 4e6b1f6). The data-analysis code is available from the authors on request only.
- I saw no data. I did read the registry's match record, which says the archive lists 6 subjects where the paper has 9 mice.

**Counts**

| | Claims |
|---|---|
| Total | 52 |
| With a quote | 52 |
| With statistics | 39 |
| With expected values | 11 |
| With a criterion | 52 |
| Tested on the ModelDB model (`data: elsewhere`) | 2 |

**Details the paper leaves open, with the readings named**
- **Recording days:** trials pooled over days, or computed per session.
- **SD in the responsive-neuron rule:** over blank trials, or over high-intensity trials.
- **Preferred direction:** from 100% contrast trials, or from all visual trials.
- **Trials for Figure 2A to 2E, S2H and S2I:** all trials, or hits only.
- **Modulation index (never defined):** sign-reversed d′, or (AV − V)/(AV + V).
- **Hit-neuron significance:** resampling or label shuffle, each at two percentile cut-offs. The rule as the Methods word it cannot be met by a shuffle centred on 0.5.
- **Psychometric threshold:** midpoint of the attained range, or the 50% point; blank trials in or out of the fit.
- **Bayesian decoder likelihood:** a Gaussian is used as the standard choice.
- **FDR correction:** Benjamini-Hochberg is used as the standard choice, with uncorrected p shown.
- **Z-scoring for hit-miss differences:** over the trace, or over trials.
- **Single claims:** smaller choices are named in the criteria, such as the slope definition, the form of the binomial test, which neurons enter Figure 4H and the 5H decoder, and which trials count as audiovisual behaviour.

**Inconsistencies in the paper, noted in the file**
- The Figure 5F legend and the Results describe different comparisons.
- AL stimulus-type decoding is given with n = 8 mice, but AL was imaged in 7.
- A signed-rank test is named for V1 against AL neurons, which are not paired.
- The printed p < 0.001 for the behavioural threshold shift is impossible for a two-sided signed-rank test on 9 mice.
- Neither form of the binomial test I tried on the paper's counts gives its printed p-values.

**Missing from the paper**
- **No test printed:** Six claims lack one, including S2G, S2J to S2M, direction stability (S1H) and post-offset decoding. Their criteria use the direction the figure shows, or a related test from the paper.
- **My own cut-offs:** Where the paper gives no threshold, some pass marks are mine, such as "most frames" or "five of six panels". The second reader should look at these.
- **No claim written:** Findings given as "data not shown" were left out.
