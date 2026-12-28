I wrote `claims/braunwarth-2026.yaml` and the quote checker passes on it with 0 problems.

**Text read:** the version of record from Europe PMC (PMC13082964, open-access JATS, flattened). It has the main text, Methods, Table 1 and the figure legends. The paper has no supplement and cites none. It links no code: its data statement names only OSF:qm37x. The analyses were done in Matlab with EEGLAB/ERPLAB and then in R. I did not read the PsyArXiv preprint, the PDF or any files in the dataset.

**Counts:**
- 21 claims. 20 have a quote; the sample-size claim has an `inferred` note instead, because its numbers are only in Table 1.
- 67 statistics entries, 82 expected values and 21 criteria (one per claim).
- 4 behavioural claims cover accuracy, 3 cover reaction times, 5 cover the FRN, 5 cover the P3b, and 2 cover the sample and its cognitive tests.
- Tolerances are 10% of each value. The exceptions are counts (exact) and the ERP trial counts, where the reported SD is the tolerance.
- Absence claims are judged on the paper's own test: no FRN effect besides Age, no P3b effect of emotional intensity in younger adults, and the non-significant follow-up comparisons.

**Details the paper leaves open, with the readings named for each:**
- **O1, how follow-up t-tests are formed:** the printed df and Cohen's d show one row per participant for each level of the factors not being compared. That is reading (a); (b) averages each participant over those levels first and is shown as a variant. The printed d values for the FRN learning-half comparisons don't fit this formula.
- **O2, Bonferroni correction:** the Methods say it was applied, but the printed p-values are the uncorrected ones. Readings: (a) uncorrected p < 0.05; (b) Bonferroni within each family of follow-up comparisons.
- **O3, ANOVA sums of squares:** (a) type III or (b) type II. The two can differ because the groups are unequal (26 and 23).
- **O4, Greenhouse-Geisser "if necessary":** (a) applied when Mauchly's test is significant; (b) always applied for factors with more than two levels.
- **O5, timeouts in accuracy:** (a) left out of the count; (b) counted as errors.
- **O6, FRN peak picking:** (a) the window extreme; (b) the ERPLAB local peak.
- **O7, learning halves:** (a) blocks 1–2 against blocks 3–4, which the text best supports; (b) the first and second half of each block.
- **O8, epoch valence:** (a) the valence of the feedback shown; (b) whether the response was correct.
- **O9, 75 µV artifact rejection:** (a) applied to all EEG channels; (b) applied only to the analysed channels. The trial counts the paper reports serve as the check.
- **O10, ICA:** the components were removed "semi manually". Readings: (a) use preprocessed data if the dataset holds it; (b) ICLabel with a 0.9 probability threshold, stated as an assumption.

**Also noted in the file:**
- The direction of every printed t-value fits a level order of first minus second alphabetically (old minus young, negative minus positive, and so on). I inferred this from the numbers and recorded it.
- The older group's mean age is 71.6 in Table 1 but 71.9 in the abstract; the sample claim accepts either.

**Missing:** nothing that a claim needed. No figure values were required beyond those the text states.
