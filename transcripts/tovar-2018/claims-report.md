I wrote `claims/tovar-2018.yaml` with 53 claims. The checker finds every quote and reports 0 problems. Nothing is committed.

**Text read**
- I read the whole version of record. The paper cites no supplement.
- The text garbles signs such as ± and <, so I read those, the figures and the electrode maps from rendered PDF pages.
- I read the linked code, `dbridges/mea-tools`, at commit 0479583. It covers spike detection, sorting, tagging of co-firing electrode pairs and averaging. It has no figure scripts, latency fits, burstiness index or tests.
- I did not open the dataset's files, only its archive description.

**Counts**

| Claims with | Number |
|---|---|
| Quotes | 53 |
| Criteria | 53 |
| Expected values | 32 |
| Statistics | 2 (Figures 1F and 4C, the only p-values the paper prints for a finding) |

**Details the paper leaves open, with the readings named**
- **Finding propagation signals:** this was done by eye. The code's pair tagger is used, with pairs joined either as connected sets or around an index electrode.
- **Which electrodes carry a spike after averaging:** either the electrodes filled in the figure's map, or the paper's six-times-noise rule applied to the average. The noise scaling in the second is my addition and is marked so.
- **Co-occurrence window:** not in the paper. The code's 0.7 ms is used, either for one pair or chained along the sequence.
- **Peak time in an average:** a fitted parabola or the lowest sample.
- **Doubled electrode spacing:** which electrodes were dropped, averaged over offsets or any single offset.
- **Array-wide interspike intervals in TTX:** pooled or per-electrode medians, and whether "respectively" refers to concentrations or cultures.
- **Mean velocity:** with or without signals whose slope is flat or negative.
- **Matching signals across days:** same index electrode plus one other in order, or same strongest pair.
- **"Stable", "comparable" and "lacking":** no thresholds are given, so these are judged by the comparisons the paper itself draws.
- **TTX amplitude (Figure 6C):** no test is named, so the Methods' general ANOVA with Bonferroni is used. The 0.05 level is a standard choice.

**Missing from the paper**
- **Burstiness index:** defined only by citing Kumbhare and Baron 2015, which I could not obtain. The author will need its formula.
- **Figure 2C:** the recording is not identified.
- **Subsets of signals:** how the groups of 62, 47 and 50 were chosen is not stated.

**Inconsistencies in the paper**, all noted in the file's opening comment:
- Figure 1F's p-value and Figure 4C's r² differ between text and legend.
- 70.4% is not a whole number of 28 groups.
- Figure 7E's electrode counts differ from the 7C maps at 11 and 26 days.

By the archive's description, the deposit holds the example recordings. The population claims (for example 75 recordings, or 17 temperature signals) rest on more data than that.
