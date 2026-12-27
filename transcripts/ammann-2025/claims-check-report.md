**Checker's result line:** `claims/ammann-2025.yaml: 30 claims, 29 quotes, 101 statistical values, 64 problems`. The line was the same before and after my edits.

All 64 problems are "VALUE NOT FOUND" for p-values and interval bounds. Those values come from Table S2, which exists only as a picture in the supplement. I read the picture and the recorded values agree with it. Every quote was found word for word.

I also recomputed the printed Bayes factors for t-tests, correlations and mediation from the paper's own printed statistics, to test the methods in the header.

**Changes to the header**
- **Kendall's tau prior:** the file gave a uniform prior on tau. The printed values fit JASP's default instead: for patients it gives 41.6 (printed 41.57), while a uniform prior gives 30.3.
- **ICF and SICF:** how these are pooled was credited to Data S1, which doesn't say. It is now marked as a reading based on the main Methods. I also added that in SICF the conditioning stimulus comes after the test stimulus.
- **Disagreements inside the paper:** I added three:
  - The RMT Bayes factor is labelled one-tailed, but its value is two-tailed.
  - Two z-values or Bayes factors look swapped in the direct effect without the outlier.
  - The evidence in levodopa-naive patients is worded three different ways.

**Changes by claim**
- **`tables1-groups-matched`:** added the expected shares of women.
- **`tables2-rmt-test-amplitude-similar`:** the two-tailed RMT value is now shown as well; the verdict rule is unchanged.
- **`fig2-hemispheres-similar`:** how the dominant hemisphere was determined is now named as open.
- **`fig4b-sici-sst12-patients`:** "very strong" evidence is now "strong", as Table S2 labels it.
- **`fig5a-pd-not-moderator-sici-predicts-sst12`, `fig5cd-indirect-effect-favours-model-1`, `supp-facilitation-not-increased`:** closed a gap in the "partially reproduced" rule. The `fig5b` claim follows `fig5a`.
- **`fig5cd-direct-effect-equal`:** noted that the ratio may be 1.03, which is within tolerance.
- **`supp-icf-sst12-correlation`:** the statement now says "anecdotal evidence of absence" in controls.
- **`supp-sicf-sst12-correlation`:** added the patients' coefficients as expected values, now required for "reproduced".

The paper's main findings each have a claim, and none comes from another source.

**Still open**
- The paper doesn't give the ANOVA subject terms, the competing regression terms or the mediation standard errors. The file lists the possible readings.
- It doesn't say whether the outlier was left out of the ICF and SICF correlations and moderations.
- It doesn't define the lateralized MDS-UPDRS-III score.
- The 9.3% of controls with anosmia matches no whole number out of 35.
- The main figures weren't available as images, so those claims rest on the text, legends and Table S2.

**Ready:** yes, `ready: true` is recorded in the `checks` entry. Nothing was committed or pushed, and I did not look at the dataset.
