# garcia-dominguez-2024, Garcia-Dominguez et al. 2024

Nineteen claims reproduced and four partially reproduced; none is blocked.
One outcome, `comorbidities-not-associated`, rests on an assumption, the
reading its criterion names for when the readings disagree (three-level
outcome, one predictor, all participants), and `covid-status-counts`,
`icu-ventilation` and `comorbidity-count` each hold only under reading (b) of
their criteria. Both verification rounds agreed with all 23 outcomes, and
nothing was proposed after the second, so there was no third round. It pins
version 1.0.1, where the paper cites 1.0.0; the CSV is byte-identical in both.
The paper, Garcia-Dominguez, Kipkorir and Srichawla (Annals of Medicine and
Surgery, 2024), analyses the COVID-19 in MS Global Data Sharing Initiative
table of 1141 people with MS (904 women, 237 men), describes their COVID-19
status, symptoms, DMTs and comorbidities, and reports by univariate linear
regression that ICU admission, any comorbidity, hypertension, chronic kidney
disease, neuromuscular disorder and immunodeficiency are associated with worse
COVID-19 outcome, while sex, age, BMI, current DMT, MS type, disease duration,
DMT efficacy and corticosteroids are not. The claims were written from the
version of record as served by Europe PMC, without Figure 2; the paper has no
supplement and links no code. The ten count claims reproduce, most exactly,
though the paper's 208 suspected cases equal the data's 223 less the 15
hospitalized, arithmetic the paper does not describe, and the 148 with a
comorbidity needs chronic liver disease, a ninth flag. No reading gives the
printed coefficients, as a yes/no predictor of a 0 to 2 outcome cannot give B
7.33. ICU admission, any comorbidity and immunodeficiency are positive and
significant but outside the printed intervals under every reading, so they are
partial; hypertension, chronic kidney disease and neuromuscular disorder fall
inside their wide intervals, with B a tenth to a fifth of the printed value
for hypertension and about a sixteenth for neuromuscular disorder, and all
three rest on the OLS t-test, as with HC3 robust standard errors none has p <
0.05 and Fisher's test gives 0.06 for kidney disease (4 people, 1
hospitalized) and 0.33 for neuromuscular disorder. `table1-covid-features`
holds in at most 4 of 5 parts, as loss of smell and taste is negative under
every reading. The null associations reproduce. Round 1 found that a missing
outcome was coded as not hospitalized, that the onset year 1804 entered the
adjusted fits, that several unmarked Table 1 p-values are Fisher tests, that
Table 1's symptom rows seem one row off, that the kidney and neuromuscular
results rest on very few cases, that the 208 match is weak, and that a
chi-square test comes nearer the MS type and DMT efficacy p-values than
Fisher's; in reply the coding was fixed, 1804 was set missing, HC3 p-values,
a kidney disease crosstab and chi-square variants were added, and two
questions went to a reader in `questions/garcia-dominguez-2024.yaml`, whether
the unmarked p-values should be read as Fisher tests and whether the symptom
rows should be read one row down, under which all five parts of
`table1-covid-features` would hold. Round 2 found sentences the outputs did
not support, among them a Fisher p for ICU admission given as below 1e-9
where it is about 7e-9, which were corrected. The author's session took about
17 minutes (03:20 to 03:37 UTC), and the notebook ran in 12 s at first and
11 s at the end; the one bug, an int64 overflow in the r by 2 Fisher test,
was fixed before the final run.

The project page defines outcome level 0 of covid19_outcome_levels_2 as a
person who has COVID-19 and was not hospitalised, but 857 of the 1126 at
level 0 are recorded as not suspected of COVID-19, and one person not
suspected is at level 2, so an analysis that takes the outcome as defined, as
the paper's does, treats people without suspected COVID-19 as non-hospitalized
cases (major); the one hospitalized person with chronic kidney disease is that
person. has_comorbidities appears three times as identical columns, and the
page describes only the first. year_onset and covid19_outcome_recovered are
not described, and year_onset, the only variable that gives disease duration,
ranges from 1804 to 2020. The page gives current_or_former_smoker as "No" for
0.00% and missing for 0.00%, but the file holds "yes" for 495 and an empty
cell for 646, so a "no" cannot be told from a missing answer. The page
describes duration_treatment_cat with "0" and "1" at 3.59% each, where the
file's column is duration_treatment_cat2, with 0 at 3.59% and 1 at 15.86%.
comorbidities_other holds only the value 1 (232 people), not names, and the
comorbidity flags disagree with has_comorbidities for six people (all minor).
In the paper, Table 1's "COVID-19 symptoms", "Fever" and "Loss of smell/taste"
rows hold the counts of fever, loss of smell and taste and pneumonia, so its
one significant symptom is pneumonia, while the Discussion says no symptom
correlated with worse outcomes; the Results give 208 suspected and 49
confirmed cases where the data hold 223 and 60, and Table 1 puts the age
category 1 total (883) in the not hospitalized column, where the data give
873; and Table 1's duration counts are those of bins 0-10, 11-30, 31-40, 41-50
and over 50 years counted to 2023, not its printed labels. Two questions are
put to the paper's authors: which model, sample and outcome produced each B,
interval and p-value in the Results and Table 1, and which reference year and
bins were used for disease duration.

The author's points on the protocol: it says to pin the version the paper
cites (1.0.0) where the prompt said 1.0.1, which was pinned with the CSV shown
identical in both; criteria that pass under one reading grow more lenient with
every reading step 1.6 asks to run, so the author's own reading of an empty
comorbidity flag was shown as a variant only; it does not say what to record
as `measured` when no reading matches; findings about the project page have
no file to show them in; and step 1.2's check for records deposited twice
does not fit a k-anonymised table of coarse categories, whose five identical
pairs were counted as different people, as the paper does.
