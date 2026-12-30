**Checker:** `claims/polonenko-2024.yaml: 23 claims, 23 quotes, 13 statistical values, 0 problems` (same result before and after my edits)

I checked the file against the full text and the paper's code at the commit it cites. All quotes, statistics and expected values match the paper, so I changed none of them. Each main finding has a claim, and no claim comes from another source.

**The file is ready for an attempt (`ready: true`).** Nothing was committed.

**Changes**
- **Opening comment:**
  - The click code draws a separate train for each ear, though the Methods say diotic.
  - Figure 3(b) plots the average of the two peak-picking passes.
  - The Discussion says split-half correlations were above 0.9, which favours the medians as printed.
  - The paper and README cite different dataset versions.
  - The code that applies the fitted model settings to all stimuli is not in the repository.
- **`fig1b-ratio-as-in-previous-work`:** the two-sided test is now credited to the code, since the Methods do not state it.
- **`fig3b-amplitude-falls-with-f0`, `fig3b-latency-rises-with-f0`:** the criteria now say how each narrator's slope is read, and what happens if the two p-value readings differ.
- **`fig3a-clicks-distinct-early-waves`:** "visible" is now "more distinct", because the paper does not say these waves are absent from speech.
- **`click-speech-gap-smaller-than-before`:** the paper does not say which narrator's speech is meant, so I added two readings.
- **`fig2-isi-distributions`:** two vague bin criteria are now defined, and the checks of the exponential shape are marked as the registry's.
- **`fig4-model-speech-f0-trend`:** it now cites the README for the shared settings and the sources of the outside models. The one-sample allowance is marked as the registry's.
- **All four `fig4` claims:** now `data: with_inputs`, because they run outside models, which I read protocol step 4 as counting as outside data.
- **`fig4-model-no-talker-difference`:** reworded a reading that could be taken two ways.

**Still open**
- **Supplement:** it was not supplied, so the two slopes on f0 have no expected values, and it is unclear which test their p < 0.001 belongs to.
- **Correlation medians:** the code's print labels are swapped, so the male/female and split-half medians may be exchanged. The text and code cannot settle this.
- **`fig3b-click-slopes-similar`:** the amplitude slope difference (0.32 ± 0.21) does not fit its printed p < 0.001. The p-value does not decide the outcome.
- **Wave V picking:** peaks were picked by eye with no written rule, so these claims rest on the listed readings unless the authors' picks are available.
