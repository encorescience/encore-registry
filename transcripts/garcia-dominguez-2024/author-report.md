All 23 claims were tested and none is blocked: 17 reproduced and 5 partially reproduced. One claim (comorbidities-not-associated) is reproduced only on an assumed reading. `python tools/entry.py all` passed with 0 errors, the notebook ran in 12 s, and `handover` built `executed/garcia-dominguez-2024/handover/`. I did not verify my own work, commit or push.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| cohort-size-sex, age-categories, symptom-counts, dmt-distribution, dmt-efficacy-group-counts, treatment-counts, hospitalized-count | reproduced |
| covid-status-counts, icu-ventilation, comorbidity-count | reproduced, each only under reading (b) of its criterion |
| reg-hypertension, reg-ckd, reg-neuromuscular | reproduced (B is a sixteenth to a fifth of the printed value, but inside the printed interval) |
| reg-icu, reg-any-comorbidity, reg-immunodeficiency | partially reproduced (B positive and significant, outside the printed interval under every reading) |
| comorbidities-not-associated | reproduced, `assumed: true` (the readings disagree; the criterion's named fallback is adopted) |
| table1-covid-features | partially reproduced (4 of 5 parts; loss of smell and taste is negative under every reading) |
| demographics-, ms-type-, duration-, dmt-efficacy-, steroids-not-associated | reproduced |

**2. What was found**
- **Version:** The CSV is byte-identical in 1.0.0 (the version the paper cites) and 1.0.1 (the pinned version), so every result holds for both.
- **Data findings:**
  - Major: the project page defines outcome level 0 as "has COVID-19, not hospitalised", but 857 of the 1126 at level 0 are not suspected of COVID-19, and one person who was not suspected is at level 2.
  - Minor: `has_comorbidities` appears three times as identical columns (`.1` and `.2` are in the file's header itself).
  - Minor: `year_onset` is not described on the page and includes the year 1804.
  - Minor: smoking status has "yes" or empty only, so a "no" cannot be told from a missing answer.
  - Minor: `duration_treatment_cat2` has a different name and percentages from the page's description.
  - Minor: `comorbidities_other` holds only the value 1, not names, and it and the comorbidity flags disagree with `has_comorbidities` for six people.
- **Paper findings:**
  - Table 1's symptom rows are one row off: the counts and Fisher p-values match fever, loss of smell and pneumonia. So the one significant symptom in Table 1 is pneumonia.
  - The Results' 208 suspected and 49 confirmed cases equal the data's 223 and 60 minus the hospitalized; the abstract's percentages are those of 223 and 60.
  - Table 1's duration counts come out exactly (and give p = 0.357) only with bins 0-10, 11-30, 31-40, 41-50 and over 50 years, counted to 2023, with the 1804 onset left out. These are not the printed bin labels.
  - Several unmarked Table 1 p-values are Fisher tests (hypertension 0.005, malignancy 0.21, lung disease 0.47, diabetes 0.28). Others are the three-level linear regression (neuromuscular 0.046, and the abstract's 0.003 for immunodeficiency).
- **Assumption:** only the one in comorbidities-not-associated, which the criterion itself names.
- **Questions for the paper's authors** (recorded as findings): which model, sample and outcome produced each B, interval and p-value; and which reference year and bins were used for disease duration.
- **Questions to a reader:** none. The claims file reads the paper as printed; the errors are in the paper.

**3. Where the protocol was unclear**
1. The protocol says to pin the version the paper cites (1.0.0, which the claims file also names), but the prompt said to pin 1.0.1. I pinned 1.0.1, showed the CSV is identical in both, and said so in the notebook header.
2. Criteria that pass "under one reading" become more lenient with every reading added, while step 1.6 says to run every reading of an open detail. I did not add my own reading (empty comorbidity flag coded as "no") to the decision and showed it as a variant only, since the claims file fixes complete cases.
3. It does not say how to record `measured` when no reading matches. I recorded the three-level, one-predictor, all-participants reading and said so in the notes.
4. Findings about the project page's description (as opposed to the files) have no file to show them in. One finding cell reads the page itself; the others print the file's values and quote the page.
5. Step 1.2's check for records deposited twice doesn't fit a k-anonymised table of coarse categories. I listed the five identical pairs and counted them as different people, as the paper does.

**4. Runtime and failures**
The work took about 17 minutes (03:20 to 03:37 UTC). The only bug was an int64 overflow in my r×2 Fisher test (`np.prod`), fixed with `math.prod` before the final run. The repository root has untracked dotfiles (`.bashrc`, `.mcp.json`, `.idea`, `scripts` and others) that I did not create or touch; they should probably be kept out of the workflow's commit.

Files are in `entries/garcia-dominguez-2024/`:
- `reproduce_garcia_dominguez_2024.ipynb`
- `gdsi.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The record is `attempts/garcia-dominguez-2024-01.yaml`.
