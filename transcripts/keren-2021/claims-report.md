I wrote `claims/keren-2021.yaml` with 32 claims; it is valid against the schema and has not been committed.

**Checks.** All 32 quotes were found in the paper text. The checker, run on the paper text alone as you gave it, reports four p-values as not found, all in `model-recovery`. They come from Supplementary file 1. With that file added, two remain, because it prints them as 1.70E-06 and 6.10E-05. I confirmed all four by reading.

**Text read**
- **Paper:** the version of record (PubMed Central, PMC8241441) with Methods, legends, tables and Supplementary files 1 and 2.
- **From the eLife site:** three figures, needed for equations S1 and S2 and the axes, and the published author response.
- **Code:** the scripts on OSF `vw7sz`, and the preregistration.
- **Results I saw:** the notebooks print some results for the online adults, which I recorded in the file. I listed the OSF behavioral file names but opened none of them. For ds003709 I read only the title and readme.

**Counts**

| | Claims |
|---|---|
| With a quote | 32 |
| With a criterion | 32 |
| With statistics | 24 |
| With expected values | 24 |
| Resting on the dataset (adolescents) | 15 |
| Resting on OSF data (`elsewhere`) | 14 |
| Needing both (`with_inputs`) | 3 |

**Main open point: what Table 1's tests compare.** The text says the Wilcoxon tests run across participants. Every printed z-value fits exactly 20 pairs in all five samples, and no other number from 10 to 89. That suggests the pairs were rating positions. Both readings are named; if they disagree, the text's reading is adopted as an assumption.

**Other details the paper leaves open, with the readings named**
- **Ratings kept for the streaming error:** 11 to 34, or 15 to 34.
- **Certain-choice trials in the Recency variants:** expectation and prediction error set to zero, or not.
- **Baseline mood:** the first rating, or the fitted baseline. The correlation is Pearson or Spearman.
- **Who is in the samples:**
  - The adolescent row of Table 1 is all 72, or the 29 healthy.
  - The depressed group is fitted alone, or with everyone.
  - The adult sample for the CESD claims is not named.
  - The sample for the expectation versus prediction-error weights is not named.
- **Mood change:** the units of the time coefficients and the definition of effect size. The effect-size readings are my own.
- **Group mixed models:** the formulas are not printed. One is fixed in each criterion, with variants.
- **Brain analysis:** which 56 of the 72 adolescents were used, how voxels join into clusters, and the group test for mood encoding.
- **Model recovery:** whether the residual variance is per participant or pooled.

**Missing from the paper or its code**
- The settings of the five decay models; only three examples are shown.
- Code for the Recency variants, simulations and mixed models.
- The reason 16 adolescents were left out of the brain analysis.
- Any statement that the CESD, MFQ or diagnosis data, or the adolescents' behavioral data, were deposited.

**Inconsistencies in the paper, noted in the file**
- The random sample is 60 in the text and 67 in Table 2, whose sexes add to 69.
- Depressed adolescents are 40% in the Table 1 title but 43 of 72 in the Methods.
- Two standard deviations for the structured task look like misprints.
- Figure 4C's t is a difference between two t maps, according to the image header.
