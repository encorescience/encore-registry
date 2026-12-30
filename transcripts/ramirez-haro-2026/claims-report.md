I've written `claims/ramirez-haro-2026.yaml` with 14 claims, and the quote checker reports 0 problems. A second reader still has to check it.

**Text read:** the published article as served by PubMed Central (PMC13505799), main text and Methods. It cites no supplement. There was no PDF, so I read the published figures only through their legends and the Results. Draft versions of Figures 3 and 4 are in the authors' notebook, and I looked at those.

**Code read:** OSF x6fv9 has no files of its own. It links to GitHub `Almudena607/illusory-occlusion`, which I read at commit 6749109.

**Claims**

| | Count |
|---|---|
| Claims | 14 (4 behavioral, 10 EEG) |
| With quotes | 14 |
| With `statistics` | 0 |
| With `expected` values | 8 |
| With criteria | 14 |

The paper reports only Bayes factors, which the `statistics` field cannot hold. The four printed ones are under `expected`.

**Details the paper leaves open, and the readings named**
- **Bayes factor threshold and duration:** against chance, above 2 or above 6. For the aligned/misaligned difference, at least 3. All need at least 9 consecutive samples, following the notebook.
- **"Above chance from about 100 ms":** either threshold above, or the accuracy curve minus its standard error staying above chance.
- **Time courses and the brief object effect:** the paper gives no measure. The time-course measures are mine and marked as assumptions. The brief effect has readings for its window and evidence level.
- **Onset and peak comparisons:** which alignment time (onset or peak), and whether conditions are taken separately or averaged. My rule that an onset must come after 50 ms is not from the paper.
- **Behavioral tests:** how the exclusion limits apply, and whether reaction times are means or medians.
- **Smoothing:** the Methods don't mention it. I followed the code's 10 ms rolling mean, with unsmoothed data as a variant.

**Where the code and the paper disagree**
- **Cross-validation:** the Methods describe 24 folds, but the code uses 12 for category and object decoding. The Methods are the main result.
- **Behavioral Bayes factors:** the scripts run an unpaired test and save the Bayes factor for small effects, not the one described. My check with near-zero effects gives values that match the printed ones, so this is a named reading.
- **Experiment 2 accuracy:** the stated 0.50 does not fit excluding people below 60% and keeping 55 of 61.
- **Category onset:** the notebook's first runs start at 149 ms (aligned) and 219 ms (misaligned), against about 100 ms in the text.

**Missing:** the behavioral data are not in the OSF project or its repository, and the paper names no archive for them. The match record says ds009134 lacks them too, so the four behavioral claims probably cannot be tested.
