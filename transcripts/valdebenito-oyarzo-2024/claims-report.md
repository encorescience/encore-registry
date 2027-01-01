I've written `claims/valdebenito-oyarzo-2024.yaml` with 58 claims. It fits the schema and every quote checks word for word. The checker still exits with one flag. For `fig2b-ambiguity-degree` the paper prints "p = 5-e7", a typo that I recorded as 5e-7 and confirmed by reading. Nothing is committed.

## Text read
- **Paper:** the version of record (PMC10824459), with main text, Methods and legends.
- **Supplement:** S1 to S3 Tables and both peer-review response files. For S1 to S3 Figs I had only the legends.
- **Publisher's site:** I took Eqs 4, 6, 8 and 10 to 19 from the article's XML, because the stored text drops them. I viewed Figures 2, 5 and 6 there for signs and time windows.
- **Code:** the "Scripts for Behavior" component on OSF, dated April 2023. It covers only the fMRI sample's behaviour and predates the revision. I opened no data files.

## Counts

| | Claims |
|---|---|
| Total | 58 |
| With a quote | 58 |
| With statistics | 45 |
| With expected values | 23 |
| With a criterion | 58 |

Six claims, on the 20-person replication sample, are marked `data: elsewhere` (OSF).

## Details the paper leaves open
Each is named in the criteria with its readings.
- **Behaviour:**
  - whether trials with equal visible shares are kept or excluded
  - whether the decision shift is a rate difference or a model slope
- **Prediction-error and discount models:** neither equation is printed. The readings cover which `tau_i` and which preceding trial the prediction error uses, and whether the discount model keeps probability weighting.
- **Simulations:** the grid of `tau_i` values and what counts as recovery.
- **TMS behaviour:**
  - the random effects
  - how ambiguity is coded in the three-way interaction
- **fMRI:**
  - event durations
  - how the two probability regressors are orthogonalized
  - the definition of reward prediction error
  - the connectivity seed signal
  - how single-trial signals are extracted
  - how regions are identified
  - smoothing, filtering and group model, which fall back on FSL defaults as an assumption
- **EEG:**
  - which trials enter the feedback analysis
  - how the two parietal sites are pooled
  - the regressors for the decision period
  - the threshold of the Figure 5C maps
  - visual trial rejection, which cannot be repeated

## Missing or inconsistent in the paper
- There is no code for the TMS behaviour, fMRI, EEG, simulations, or the prediction-error and discount models.
- The connectivity list in S2 Table is identical to the "Win" list, so it gives no usable peaks.
- The TMS effect on `tau_i` is 0.66 in the Results but 0.497 in S3 Table, with the same interval. Other TMS values that show no effect also differ between the two.
- By the code's DIC formula, the `tau_i + Wr` model scores slightly better than the `tau_i` model the paper calls best. This holds in both samples.
