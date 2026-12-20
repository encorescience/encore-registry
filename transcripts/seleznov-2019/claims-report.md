I wrote `claims/seleznov-2019.yaml` and the quote checker passes it: 26 claims, 26 quotes, 16 statistical values, 0 problems. There are no em dashes, no "rather", and no ": " inside plain scalars. Nothing is committed.

**Text read:** the version of record, as open-access JATS from Europe PMC (PMC6694837), with main text, Methods and figure legends. The paper has no supplement. It links no code; it says only that the analysis used Python 3.6 and SciPy. I didn't need the PDF.

**Claims:** 26 findings. All 26 have quotes and none needed an `inferred` note. 10 have `statistics` (16 entries) and all 26 have a criterion. 13 have `expected` values: the group sizes, means and SDs, and the reported DFA exponent levels. The claims cover:
- the B/G grouping and the DFA-order check;
- resting PSD, coherence and DFA, for each group where the paper reports it;
- task-against-rest PSD, coherence and DFA, per group and subband;
- three Discussion findings: exponents are largest during the task, correlations are stronger in G (theta, right posterior), and resting correlation is low.

**Details the paper leaves open, with the readings named:**
- **Grouping:** no cut point is given. Readings are a group label held with the data, or the 12 lowest-ranked subjects. The operation count is read either over the 4-minute task or per minute.
- **Welch PSD:** segment length is not given (SciPy default of 256 samples, or 10 s Hamming). Normalization "to the maximum" is read either as for the maps only or applied per subject before the test.
- **DFA:**
  - **"0.1 s overlap":** read as a 0.1 s step. A literal 0.1 s overlap leaves about 6 points per minute, too few for DFA.
  - **Window sizes:** not given; a standard log-spaced 4 to N/4 is used, with N/2 as a variant.
  - **AIC crossover fit:** taken as a two-segment line against one line.
- **Coherence:**
  - **Segment length:** not given.
  - **Surrogate t-test:** read as a one-sample test of the 100 surrogates against the observed value.
  - **Invalid values:** either the subject is dropped from that pair or the value is set to 0.
  - **Low/middle/high ranges:** which value is classed is open (the count median, or the larger of the two medians).
- **Coherence threshold:** the Methods give p < 0.0125 (Bonferroni over 4 bands) but the Figure 5 legend says p < 0.05. Both are named.
- **Group values:** "exponent > 0.8" and similar are read as the group median, with the mean as a second reading.
- **The p < 0.05 printed beside resting DFA values:** read as the rest-against-count Wilcoxon test, or as B against G.
- **"Respectively":** in the G beta1 DFA sentence it pairs two values with three areas; both pairings are named.
- **Unnamed group:** Results paragraph 13 (PSD during the task) names no group. It is read as B from where it sits, with G as a second reading.
- **Site names and counts:** which electrodes make up "orbito-frontal" or "right fronto-temporal" is open, and the paper never says how many sites must agree. The header fixes a rule: more than half of the named sites, with none changing significantly the other way.

**Missing from the paper:**
- **No between-group test:** none is named, yet the paper reports "significantly higher" resting beta power in G and "no significant differences" in coherence between groups. For those claims, a Mann-Whitney U test is given only as a reading the paper does not state. The coherence absence claim may need blocking as `methods_underspecified`.
- **No code:** none is linked.
- **Topographic findings rest on maps:** no numbers or measures are given, so the criteria apply the site rule above.
