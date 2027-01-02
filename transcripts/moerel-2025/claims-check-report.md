**The claims file is ready for an attempt** (`ready: true`).

**Checker:** `claims/moerel-2025.yaml: 20 claims, 20 quotes, 0 statistical values, 0 problems`

I read the file against the full text, the paper's OSF code (hashes match the header) and the three OSF figure files. I did not open the dataset or the example data.

The statements, quotes, sources, expected values and printed Bayes factors all hold, so none were changed. Every main finding has a claim, and no claim comes from outside the paper. There are no `statistics` entries because the schema needs a p-value or an interval, and the paper prints neither.

**Changes to the shared header**
- **Data:** added dataset version 1.0.0, which the paper cites.
- **Winner:** noted that the code cannot split a pair with equal wins; the paper's 31 winners and 31 losers imply there was none.
- **Decoding:** added that each trial is reused about five times across pseudo-trials and that the folds are fixed, not random. Corrected the claim that the random draws cannot be repeated outside MATLAB.
- **Bayes factors:** values read from Figure 2 give about 61, 742,000 and 87,000 under the code's definition, against 57, 729,735 and 87,847 printed. The alternative "ratio" reading gives 0.3, 17 and 6, so it stays only as a variant.
- **Evidence cut:** the file did not say which outcome to adopt when its two cuts disagree. It now names the low cut (4.5), which agrees with the text and with the values measured in the figures.
- **Statistics:** corrected the reason given for having no entries.

**Changes by claim**
- `fig1f-markov-above-chance`: spelled out how the code handles missing responses, block boundaries and window length.
- `fig2-topographies`: the code's neighbour count of 4 includes the main channel, unlike the Methods, so the main result and the variant are now separate. Added the missing outcome rules.
- `fig3-no-group-difference`: "nearly all bins below 1" is now the measured count, 78 of 80.

**Still open**
- The paper states no Bayes factor cut; the preference for the low one is inferred from the figures.
- The paper gives no measure for the topographies and no rule for choosing neighbours. The file's measure mainly tests the posterior part of that finding.
- The Methods and the code re-reference at different steps. The Methods' order is the main result, although the figures come from the code.
- I read the current CoSMoMVPA source, not release 1.1.0, so its defaults should be confirmed in the release used.
