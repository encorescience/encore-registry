I've worked through all of the round-2 report. No outcome changed and nothing is proposed for a third round. The verifier agreed with all 24 outcomes (20 reproduced, 3 partially reproduced, 1 not reproduced), so round 3 is not needed. The entry re-ran cleanly with `python tools/entry.py all entries/morea-2025` (16 s, 0 errors), and `check` reports 0 errors.

**Sentences corrected (the numbers stay the same):**
- **Cell 21 and the exp1-uncrowding-160ms notes:** these no longer say the values match "to the printed precision". They now give the printed values next to the measured ones: t 4.02 against the paper's 4.04, and d 1.29 against 1.28. Both are within tolerance.
- **Cell 30 and the exp1-duration-effect notes:** "All as printed" is gone. They now say the Lines d of 0.106 rounds to 0.11, against the printed 0.10.
- **Cell 82:** now says Central-Rectangle d = 0.898 against the printed 0.89, in place of "as printed".
- **Cell 94 (log-threshold section):** this said the arcsec values reproduce the paper "to the printed precision". The verifier didn't flag it, but the two corrections above make it untrue, so it now names the values it compares.

**Outputs added for the two unsupported sentences:**
- **Cell 6:** the code comment it quotes ("A bit after vernier onset to maximize integration") is now printed by cell 5, at lines 223, 228 and 239 of `PreviewSims.py`.
- **Cell 0:** the EXP3.csv version dates (2024-10-23 and 2025-01-24) are now printed by the data check. A new helper, `version_dates` in `preview.py`, fetches every version of `EXP3.csv` and `OSFfiles.zip` from the OSF API.
- I also gave five notebook cells that lacked one a cell id, which removes an nbformat warning.

**Attempt record:** round 2 is now under `verifications`. For each of the 24 claims it records that the verifier agreed, the outcome, its reason in its own words, and my response. No finding is rated `critical`, so the round has no `findings` entries. The `reviewed` text records that the verifier confirmed the `minor` rating of data findings 1 to 4, judged the label mappings reasonable, and found round-1 problems 2 to 12 resolved.

**Not done, and why:**
- **Three points still open:** exp4-scrambled-lines-no-uncrowd and exp2-interaction already have questions for a reader in `questions/morea-2025.yaml` from round 1, so I added nothing. For exp3-isi-effect, the verifier reported no misreading by the claims file. The source of the paper's F(7, 64) is still unknown, since the deposit has no analysis script, and stays a question for the paper's authors.
- **Claims file:** unchanged, as the rules require.
- **Commit:** none, since the workflow commits the changes.
