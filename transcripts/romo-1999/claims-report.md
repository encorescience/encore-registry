I wrote `claims/romo-1999.yaml` with 22 claims, and the quote checker reports 0 problems.

**Text read:** the version of record (Nature 399, 470-473), all four pages including the Methods. The paper cites no supplement and links no code. I read Figures 1b, 1c and 3 from the PDF because the text garbles them. I opened no data files, only the dataset's description.

**Counts**

| | Claims |
|---|---|
| Total | 22 |
| With a quote | 22 |
| With a criterion | 22 |
| With expected values | 14 |
| With statistics | 0 |

No claim has statistics because the paper reports no test whose result is a finding. Its P < 0.01 and Q > 0.05 only select time points.

**Details the paper leaves open, and the readings named**
- **Trials:** all trials, or correct trials only.
- **Slope test:** a fit weighted by the standard errors with a normal test, or a t test on the residuals.
- **"2" and "4 degrees of freedom":** the number of fitted parameters, or the degrees of freedom of the chi-squared itself.
- **Conditions with zero s.e.m.:** the time point is not marked, or the condition is left out of the fit.
- **"Task-related" neurons:** all deposited or flagged neurons, or a stand-in test on firing rates that is not the paper's.
- **The set B monkey, which is not identified:** each monkey alone, or all together.
- **"Approximately linear" (soft or hard sigmoid):** two working rules, neither from the paper. This is the weakest point and may block the claims about fit shape.
- **"Per cent of the time":** pooled over neurons, or the mean per neuron.
- **"Overall" per cent correct:** pooled trials, or the mean over sessions.
- **P in set B (chance that "lower" is correct):** counted over stimulus pairs, or over trials.
- **Denominator of the set B timing groups:** neurons with a 3-s delay, or all 85.
- **Population in Figure 3g:** set A only, or all neurons with a 3-s delay.
- **"Strongest signal":** the largest slope over its standard error, or the largest slope.
- **"Function of time":** a change in firing rate, or a change in signal. "Many" is taken as at least 23%, from the paper's own usage.

The sigmoid formula, edge correction, time step and 0.1-s bins are standard choices and are labelled as such.

**My own readings to check**
- The Figure 3g counts are given as shares of 260 neurons, a denominator I inferred.
- The shuffle rate has a tolerance of 0.022, from sampling error, not the usual 10%.
- "Signal during a second" means at least one significant time in it, based on the bars in Figures 3c and 3d.

**Missing from the paper**
- Monkey numbers, and the identity of the example neurons.
- The data behind the 6-s delay result, which is given as unpublished.
- Counts and data for the pilot recordings and the two somatosensory areas.

**Fit with the dataset:** its description lists base frequencies of 10, 14, 18, 24, 30 and 34 Hz for both monkeys, each paired with a higher and a lower comparison. That is the set B design, so the claims that rest on set A may not be testable. The file says set A numbers must not be judged on set B data.
