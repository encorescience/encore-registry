`claims/waschke-2021.yaml` is ready for an attempt, and I set `ready: true`. I corrected eight claims and the opening comment, and added the `checks` entry. No claim ids changed.

**Checker:** `claims/waschke-2021.yaml: 37 claims, 35 quotes, 55 statistical values, 14 problems`

Every quote matches. The 14 problems are all "value not found", for `supp1-cz-tracking-model` and `supp2-oz-tracking-model`. Those numbers are only in the supplementary Word files, not in the text file, and I confirmed each one there.

I read the full text, both supplementary tables and the authors' five code files on OSF, and opened no data.

## Changes by claim
- **Opening comment:**
  - The authors' script loads its own list of rejected trials; this is now named.
  - The script mixes two scales for alpha power (log peak height, linear mean); this is now stated.
  - The tracking model's scaling was wrong: the code leaves trial number and the EEG exponent unscaled, and the printed tables fit that.
- **`supp1-cz-tracking-model`:** the scaling is corrected here too. The visual effect now reads "no significant one", not "none".
- **`fig3a-attention-clusters`:** the "at least 3 neighbouring channels" rule never took effect, because the script misspells the FieldTrip option. Both no minimum and 3 are now readings.
- **`fig4s1-erps-do-not-track-exponents`:** it borrows those cluster settings, so it now says that no minimum decides.
- **`fig4s6-exponent-models-fit-better`:** the source of the script's p-values is named, and the chi-squared test with one degree of freedom is marked as the reader's choice.
- **`fig4s6-alpha-visual-one-electrode`:** the paper found one electrode, so allowing two is now marked as the reader's margin.
- **`fig4s3-trf-shapes`:** `expected` is now a list. The functions from all trials decide, and those for each attention condition are shown.
- **`fig4s4-backward-model-visual-only`:** models are fitted per participant and then averaged over all but one. The file had said they were trained on all but one.

## Still open
- **Model comparisons (both `fig4s6` claims):** the compared models have equal numbers of parameters, so neither the paper nor the code gives a valid p-value. The outcome will rest on an assumption.
- **Anaesthesia claims (`fig1b`):** the five central electrodes appear only in a figure inset I did not have. The paper also gives both five and four participants per drug.
- **Tracking electrodes:** the code gives channel numbers only, so the names in the file need checking against the recordings.

The paper's main findings each have a claim, and no claim comes from outside the paper.
