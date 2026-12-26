I wrote `claims/goard-2016.yaml` with 46 claims, and the checker reports 0 problems. It is not committed.

**Text read**
- I read the eLife version of record as PMC full text (PMC4974053): main text, Methods, and all figure and figure-supplement legends. There is no other supplement.
- The paper links no analysis code, so the criteria rest on the Methods, Results and legends.
- No PDF was supplied, so I saw no figure images.
- From Dryad I read the title, abstract and usage note. The note also shows the name of the deposited file (`Goard_DFF_data.zip`). I opened no file list and no data, and the file's opening comment records this.

**Counts**

| Claims | Quotes | With statistics | With expected values | With a criterion |
|---|---|---|---|---|
| 46 | 46 | 12 | 25 | 46 |

By the archive's description, the dataset holds only the calcium imaging. These 14 claims need other recordings, though whether the dataset has them is for the author to confirm:
- **Photoinhibition behaviour:** 9 claims
- **Silencing recordings and c-Fos histology:** 2 claims
- **Video:** 1 claim
- **V1 silicon-probe recordings:** 1 claim
- **Interneuron imaging:** 1 claim

The V1 orientation-tuning claim needs grating responses that are not part of the task recordings. The d-prime claim rests on 80 behavioural sessions, against 26 imaging sessions.

**Details the paper leaves open, with the readings named**
- **Responsive neurons:** how samples are paired with baseline, whether the 10 samples must be consecutive, which window is tested, and neurons significant in both directions.
- **Preferred trial type and selectivity:** integrated or peak response, which delays, and non-preferred responses of opposite sign.
- **Clustering:** three delays joined or 6 s only, how clusters are named, and the denominator for class shares.
- **Latency:** the density estimate for the first mode, the source of the baseline SD, and which trials are averaged.
- **Delay modulation:** the integration window, and what counts as "high".
- **Figure 5C:** delay activity averaged over the whole delay or its last second.
- **Figure 6A correlations:** per neuron over time, pooled, or across neurons at each time point, plus the time span.
- **Decoding:** neurons pooled across sessions or drawn within one, how the two trial pairs combine, the permutation bound, and the signal used.
- **Dimensionality reduction:** the form of the regression, the number of components, and which axis is kept when they are made orthogonal.
- **Behaviour:** rates of 0 or 1, sessions or mice as the unit, the Bonferroni count, and which laser-off trials are used.

**Inconsistencies in the paper**
- The Figure 4 legend names a signed-rank test for comparisons between separate groups. I used the rank-sum test given in the Results and marked it as a deviation for Figure 4D.
- The Results say V1 preferred go and no-go trials "in roughly equal numbers", but the Discussion gives 65.3% target-preferring.

**Missing from the paper**
- Session counts for Figure 9.
- p-values for Figure 4D and 4E.
- A threshold for calling a V1 neuron orientation selective.
- A test for suppressed units in the V1 recordings.
- A measure of c-Fos reduction.
- A statistic for "uncorrelated" latencies.
- Values shown only in plots (Figures 1C, 3C, 4D and 4E), which are not recorded.
