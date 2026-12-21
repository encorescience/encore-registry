I wrote `claims/herman-2020.yaml`, and the quote checker passes it with no problems: 25 claims, 25 quotes, 75 statistical values. Nothing is committed.

**Text read:** the version of record from Europe PMC (PMC7544506, open-access full text). It has the Results, Discussion, Methods and the legends of every figure and figure supplement. The paper has no other supplement. There was no PDF, so I read no figure images. The paper links no code (the analyses were done in MATLAB), so I had no code to read.

**Claims:** 25, all with quotes and none inferred.
- **Statistics:** 21 claims record the paper's tests or confidence intervals.
- **Expected values:** 20 claims have them. The tolerance is 10% of the value, or the paper's 95% interval where it gives one.
- **Criteria:** all 25 have one.
- **Claims of absence:** five are judged on the paper's own test. They cover task-epoch independence, the opposite-side logistic regression, population firing rates, the opposite-side correlation width and the opposite-side classifier.

**Details the paper leaves open, with the readings named:**
- **Task-epoch windows:** only Figure 1B shows them and no sentence gives them. The author must take them from that figure.
- **Chi-square proportions test:** the paper's numbers show it is the uncorrected form, since 15/53 against 19/53 gives exactly the printed 0.6928. But the same-side counts with Figure 3 (63/141 to 23/141 cue-contra, 23/141 to 48/141 cue-ipsi) give 26.77 and 11.76, not the printed 27.94 and 9.38. The two readings are the statistic recomputed from the counts and the printed one.
- **ROC-area distribution for mean and skewness:** (a) per-neuron per-epoch values pooled, or (b) one value per neuron across epochs.
- **Skewness of the correlation distribution:** (a) sample skewness, or (b) the fitted stable-distribution beta parameter.
- **Bootstrap test on fitted parameters ("shuffling and refitting"):** (a) permuting before/during labels, or (b) resampling and comparing intervals.
- **Pair counts:** each pair counted once, or once per epoch and cue side.
- **Window of the per-trial firing rate:** (a) fixation to the motion change, or (b) the whole trial.
- **Microsaccade velocity threshold:** the Engbert and Kliegl default of 6 SDs, or 5 SDs.
- **Aggregate classifier rate:** (a) mean of per-session per-class rates, or (b) pooled over all vectors. The hyperparameters searched are not given; MATLAB defaults are named as a standard choice.
- **Splitting a phase into halves for the behavioral stability check:** at the middle trial or the middle block.
- **Gamma GLM terms:** which interactions enter the model is partly unstated, so the chosen model is marked as an assumption.
- **No test reported:** for the false-alarm panels (Figure 1E and 1G), the criterion fixes a measure.
- **Continuous-isolation model:** the form of regularization and the gap criterion for the spike-interval distribution are unstated. Reselecting units from raw spikes would rest on an assumption.

**Inconsistencies inside the paper, noted in the claims:**
- The same-side epoch ANOVA is printed with F = 0.9 and p = 0.98; an F of 0.9 on (4, 1400) degrees of freedom gives p near 0.46.
- The smallest p for epoch effects on prevalence is 0.26 in the Results and 0.14 in the Methods.
- The Methods call the microsaccade figure "figure supplement 2", but its legend is supplement 3.
- The Results say "table distribution" where the Methods describe a stable distribution.
- Sessions 1 and 2 of the classifier comparison are not identified.

**Missing from the paper:** nothing a claim needed, apart from the Figure 1B epoch timing, which only the figure image gives. The Dryad deposit holds data for the main figures only, so claims that rest on figure supplements or Methods-only analyses may not be testable on it. That is for the author to find.
