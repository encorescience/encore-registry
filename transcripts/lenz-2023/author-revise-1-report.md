The round-1 revision of `lenz-2023-01` is done, and no outcome changed. The verifier agreed with all 26: 25 reproduced, 1 not reproduced, none blocked. The entry re-ran from a clean environment in 156 s, its checks give 0 errors, and the conclusions match the new numbers.

**Corrected or made clearer**
- **`fig6c` (the claim not reproduced):**
  - The conclusion now gives the outcome together with its caveat. The result comes from the pooled variance the criterion prescribes, not from the test the authors ran.
  - I repeated the verifier's synthetic check on the real cells by shuffling the treatment labels. The pooled test finds a "significant" bin in 43% to 46% of shuffles, against 1.4% to 2.5% with each bin's own variance.
- **`fig6f`:** it now shows both arms of Figure 6 under one rule for the variance. The effect after entorhinal silencing holds either way.
- **`fig4f` (both claims) and `figs1`:** the conclusions now say the enrichment disappears against the genes in the paper's own tables. The reason for counting all significant terms for Figure S1 is given before the results.
- **`fig3c` (two endpoint claims):** they are stated to hold for normalized spine density only.
- **`fig1b` (Schaffer collateral lesion claim):** the conclusion says which layer decides the outcome and that the claims file favours the other reading.

**Added**
- **Requested output:** the README's file descriptions, every table and column with its first values, and the raw items of the two stored ANOVA sheets. The F values from those sheets match mine.
- **TOP-6 orderings:** a sentence in the Results suggests ranking terms by number of regulated genes, which I had missed. Under that ranking the only oxidation term for `fig4f-oxidative-terms-scl` is no longer shown, so its support is thinner than before.
- **New finding, about the paper:** the pooled Sidak test gives too many false positives on these data.
- **Question for a reader:** `questions/lenz-2023.yaml` asks whether the `fig6c` criterion should fix the pooled variance.

**Not done**
- The share of degenerating synapses in Figure 2 cannot be computed, because no table holds a count of all synapses.
- The 150-count filter cannot be checked inside the notebook. I checked it separately in Supplementary Tables S1 and S2, and it agrees with the verifier.
- DESeq2 was not re-run, because the reads are not in this deposit.
- The terms shown in Figures 4E, 4F and S1 could not be compared, because no figure images were supplied.
- g:Profiler still answers with a different build from the one the paper names; this is disclosed.
