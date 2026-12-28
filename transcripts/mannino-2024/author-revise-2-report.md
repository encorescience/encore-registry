Round 2 of the verification is answered and recorded. No outcome changed and none is proposed for change, so no third round is needed. The counts stay at 11 reproduced, 10 partially reproduced, 9 not reproduced and 2 blocked. The full re-run passed in 26 minutes, `tools/entry.py all` ends with 0 errors, and earlier printed values I compared are unchanged.

## Verifier's result
- **Outcomes:** the verifier agreed with 31 outcomes outright. It accepted `fig7b-equal-mixed-sex-model` as what the criterion gives, and its reservation about the evidence is recorded.
- **Critical finding:** it agreed that finding 1 (total sleep and the other states filed a day apart in cohorts 1 to 3) is shown by the outputs and rated correctly.

## Corrected
- **"Not different data":** this no longer covers WAKE bout lengths (`fig5d-wake-bouts`), which fail on direction. Females have the shorter bouts in 10 of the 20 tests where the paper says longer.
- **"Matched almost exactly":** the model without cohort intercepts gives all twelve Table 1 p-values and most effect sizes, but the sex differences only in part. The text now says so.
- **Seed dependence:** the README table now marks it. The power analysis is reproduced with the script's own seed and under none of the claim's five.
- **Smaller points:** the verifier's other seven wording corrections are made, in the notebook, README, record or `sleepsex.py` as needed.
- **Round-1 record:** the three omissions the verifier listed are filled in.

## Added
- **WAKE bouts:** hourly values and significant hours without cohort intercepts. Seven tests are significant against the paper's direction.
- **Effect sizes:** the outcome using Cohen's d of the observed values. It would be not reproduced for the hourly effect sizes, as the verifier said. I found the same for the daily ones and recorded it.
- **Model comparison:** a table of every hourly pattern with and without cohort intercepts, and the hours of the four significant REM-like tests in the dark.

## Not done
- **DataCite search:** the search for the EEG/EMG recordings is still outside the notebook. I repeated it, found nothing, and put the queries and date in the two blocked notes.
- **Reader questions:** the verifier found no new misreading of the paper, so I added none. I clarified the existing one on zero-length bouts.
- **Older dataset version:** the notebook still states, without a printed check, that version 314006 holds the same files.
