Round 2 is done, and no outcome changed. The verifier agreed with all 26 (20 reproduced, 5 partially reproduced, 1 not reproduced), so nothing is under `proposed`. `python tools/entry.py all entries/rocha-2020` passes with 0 errors, and the re-run gives the same numbers as the version the verifier reviewed.

**What I corrected.** The verifier found several sentences that claimed more than the printed outputs show. I fixed each one in the notebook, the README and the record:
- **Cell 83:** the adjusted OR with id 217 counted obese now reads 6.06, against 7.1 and 6.1 printed, and the cell now also gives that variant's 47 mm ORs (8.00 and 6.90, against 7.0 and 5.8).
- **Cells 10, 86, 96, the README and finding 1:** these no longer say the obese rows of Table 2 "match to the decimal" when id 217 is counted obese. Only the 45 mm row does. The 47 mm values are now given against the printed ones.
- **BMI row (cell 89, its notes and finding 1):** they now say that in that variant the percentages match, and give the ORs against the printed ones (adjusted lower bound 0.95 against 0.96). I also softened finding 1 from "so the paper had her BMI" to "most likely had".
- **Cell 96 and finding 4:** I removed "the rest of Tables 1 and 2 agree with the file". They now list the other results that differ: the gestational-age, ethnicity and three-group C-section p values, the pairwise patterns for past pregnancies and VAT, and the 47 mm rows.
- **README odds ratios:** it now names only what does match as printed: the 45 mm counts (total and non-obese), the crude 45 mm ORs and the non-obese adjusted 45 mm OR. The other ORs lie inside the paper's intervals but differ, and it gives the 47 mm PPV and NPV against the printed values.
- **README table:** the Table 2 row now says "9 claims", so the table covers all 26.

**What I recorded.** There is a round-2 entry under `verifications` with all 26 claims marked agreed, the verifier's reasons from its report, and my response to each. There is no findings review for this round, because none of the six findings is rated `critical`.

**Not done, and why:**
- I added nothing to `questions/rocha-2020.yaml`. The verifier reported no place where the claims file misreads the paper.
- I revised no assumptions. It found O4 reasonable.
- I took no action on its notes that the fasting-glucose result is weak and that the claims file defines no partial outcome for vat-gdm and vat-vs-bmi. The record already says both, and the second is about the claims file, which I may not change.
- There are untracked files in the repo root (`.bashrc`, `.profile`, `.idea`, `scripts`, and others) that I did not create. I left them alone. They may need to be kept out of the workflow's commit.
