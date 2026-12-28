I wrote `claims/garcia-dominguez-2024.yaml`. `tools/claims_check.py` passes it: 23 claims, 18 quotes, 33 statistical values, 0 problems. Nothing was committed.

**Text read:** the published version, open access from Europe PMC (PMC10849302): Methods, Results, Table 1, Discussion and Conclusions. The paper has no supplement and links no code. No PDF was supplied, so I did not see Figure 2 (DMT distribution). The Results give its numbers in words. In the extracted text, Table 1 has lost its bold (which marked significance), and its Pneumonia row is empty. No claim comes from the abstract, whose p-values for any comorbidity (0.01) and immunodeficiency (0.003) differ from the Results.

**Claims:**
- **Counts (10):** cohort and sex, age categories, COVID-19 status, symptoms, DMT agents, DMT efficacy groups, current DMT and corticosteroids, number hospitalized, ICU and ventilation, comorbidities.
- **Associations (6):** a regression coefficient B for each of ICU admission, any comorbidity, hypertension, chronic kidney disease, neuromuscular disorder and immunodeficiency.
- **Table 1 associations (1):** confirmed case, loss of smell and taste, ventilation, any symptom and fever.
- **No association (6):** other comorbidities; sex, age, BMI and current DMT; MS type; disease duration; DMT efficacy; corticosteroids.

Four claims (the efficacy-group totals, the hospitalized count, and two Table 1 groups) have no sentence that states them. Each has an `inferred` note saying it was read from Table 1. 21 claims have a criterion.

**One check that settles a method:** recomputing Fisher's exact test from the printed Table 1 counts (1126 not hospitalized, 15 hospitalized) gives exactly the p-values the table marks as Fisher. The unmarked p-values do not come out that way, so I read them as the regression results.

**Details the paper leaves open, with the readings named:**
- **Regression outcome:** (a) the three-level outcome (0, 1, 2); (b) hospitalized or not.
- **Regression model:** (i) one predictor per model, as the Methods say; (ii) adjusted for age, sex and disease duration, which the same paragraph mentions as confounders.
- **Sample:** (a) all participants; (b) only those with suspected or confirmed COVID-19.
- **"Any comorbidity":** the dataset's own variable, or any of the listed comorbidities present. The Results say 148, Table 1 says 328.
- **Table 1 against the Results:** they disagree on several counts:
  - age category 1: 883 against 893;
  - confirmed cases: 49 against 60;
  - any symptom: 360 against 141, and the fever and smell/taste counts also differ.

  Both readings are listed. The table's symptom rows may cover a subset (suspected or confirmed cases) that the paper never names.
- **Tests for the unmarked Table 1 rows:** read as the regression, with Fisher's test shown as a variant.
- **"Any symptom":** the dataset's own variable, or any listed symptom present.
- **DMT percentages:** they are computed over all 1141 participants, although the text says the 161 with no DMT data were excluded. The percentages are not judged.

**Inconsistencies in the paper that the claims need to know about:**
- **The printed coefficients are impossible as stated.** A linear regression of a 0/1 or 0/1/2 outcome on a yes/no predictor cannot give B = 7.33 for ICU admission. With the table's counts, neuromuscular disorder would give about 0.03, not 1.07. So the regression claims judge direction and significance apart from size, with "partially reproduced" when only the size fails.
- **ICU admission is circular as a predictor:** it partly defines outcome level 2.
- **Kidney disease:** its 95% interval (−0.53 to 3.77) includes zero, yet p < 0.0001 is printed.
- **Smell and taste:** the Discussion says no specific symptom was linked to worse outcomes, but Table 1 gives p = 0.003 for loss of smell and taste.
- **Corticosteroids:** the "no correlation" statement comes with no test or number.
