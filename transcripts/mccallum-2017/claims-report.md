I wrote `claims/mccallum-2017.yaml` with 30 claims. The quote checker reports 0 problems. **The main gap is that I could not see any figure**, so what exists only as an image is missing from the claims.

**Text read**
- I read the version of record (Europe PMC, PMC5601469): main text, Methods, legends and Tables 1 and 2.
- I also read the text of the Supplementary Information (Supplementary Figs 1 to 7).
- The paper links no code of its own. I read the public package it names for cluster quality, UltraMegaSort2000 (commit 07e99b1), for its metric definitions and defaults. The paper does not say which version or parameters it used.
- From the archive I read only the dataset's title and description.

**Counts**

| Field | Claims |
|---|---|
| Quotes | 30 |
| Statistics (11 p-values) | 9 |
| Criteria | 29 |
| Expected values | 5 |

The one claim without a criterion is settled by its expected values. By its description, the dataset holds the glossopharyngeal hypoxia experiment: 11 events on days 7, 10 and 16. That bears on 16 claims, plus the glossopharyngeal half of the SNR above 10 dB claim. The other 13 concern data not in that description: vagus, 10-week impedance and SNR, stimulation, histology and bench tests.

**Details the paper leaves open, with the readings named**
- **Spike threshold:** 3.9 SD (the package default), or the level that best matches Table 2's undetected fractions for Group 1.
- **Clustering unit:** all recordings of a day together, or each recording alone.
- **Firing rate:** the 2 s sliding-window rate averaged over 5 s, or a plain count over 5 s.
- **Recovery window:** the 5 s ending, or the 5 s starting, 90 s after hypoxia.
- **SNR:** 20 log10 or 10 log10 for dB, plus how the amplitude groups are divided and which spikes are used.
- **Principal components:** computed per day, or on all days together.
- **Cross-correlation:** the order of the two groups.
- **Refractory violations:** a count, or an estimated fraction.
- **Regressions:** what one data point is.
- **Vagal bursts:** no definition is given, so two are named.

Words such as "distinct", "small", "stable" and "identical" have no stated limits. The criteria take limits from the paper's own tables or state how the word is read. The rules for vagal bursts and triboelectric noise are marked as assumptions of the file. The histology claim has no decision rule, because the paper gives none.

**Missing from the paper as supplied**
- **Figure 3d's inset table:** it holds the firing rates with SDs, so the six rate claims rest on direction and p-value, with no expected rates.
- **Plotted values of Figs 2a, 4, 5 and 8:** no PDF was supplied, and the publisher, PMC and Europe PMC all refused my downloads. Supplying Figure 3 would let a second reader add the rates.
- **Events per day and exact n per test:** neither is stated.
