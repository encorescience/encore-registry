**Round 2 verifier report: ramachandran-2022-02 (DANDI:000173 version 0.220927.0404)**

The claims file has 23 claims and the attempt record has 23 outcomes: 8 reproduced, 4 partially reproduced, 4 not reproduced and 7 blocked.

**1. Outcomes and assumptions**

| claim | agree? | comment |
|---|---|---|
| fig3a-psth-shape | yes | The lowest bin after the burst is 2.7 to 3.4 baseline SDs above baseline (cell 21). The assumption is stated. |
| fig3b-ultrasound-increase-vs-sham | yes | 5 of 5 SRFs hold under both B1 and B2 (cell 26). The pooled-units assumption is stated, and the session-level p values (0.11 to 0.50, cell 24) are disclosed. |
| fig3b-sham-no-increase | yes | Cell 29. |
| fig3b-10hz-highest | yes | Cell 32. |
| fig3b-75hz-least | yes | Cell 35. |
| 7 blocked claims | yes | Cells 4, 7 and 10. |
| fig3c-increase-duration | yes | It holds in the variant without short post blocks too (E1 median 15 min, cell 38). One weakness in the claims file's criterion, reported and not corrected: the median is taken over all sessions with an elevated first bin, so it mixes the "generally" and "occasionally" groups. Under E1, 9 of 21 sessions last 5 min and 9 last to the end, so only 3 actually fall in 10 to 20 min, and the median over the sessions that end is 5 min (cell 38). "Occasionally" sits poorly with 9 of 21. |
| fig4a-correlation-vs-sham | yes, but fragile | Under the main selection the outcome is not_reproduced (cell 43). The 10 Hz difference that decides it comes from BH256_10sham, which the record does not flag. That session fails G2 (ratio 1.46, cell 14), has a single 10-min baseline bin (cell 17) and an 18.2-min post block (cell 38). Under G2 the outcome would be partial (cell 19). So the outcome rests on choosing G1 over G2 as well as on the length rule. |
| fig4a-100hz-highest | yes | Cell 46. |
| fig4a-50hz-lowest | yes | Cell 49. |
| fig4a-direction-by-srf | yes | Cell 52. |
| fig4b-significant-change-ratio | yes | Cell 55. |
| fig4-mixed-changes | yes | Cell 58. |
| fig4ce-correlation-duration | **no** | Main reading gives 0.509. It depends on the assumption that a case lasting through a short post block "lasts to the end". That assumption is stated, but it is not reasonable for blocks far shorter than 60 min: BH269_10sham (11.5 min), BH301_50sham (25.2) and BH249_50sham (28.5) count as lasting the session (cell 61). Without the post blocks under 55 min the fraction is 0.444, inside the partial band only (cell 61). That variant is shown for one reading only. Unless some reading reaches 0.45 to 0.55 without those blocks, I rate this **partially_reproduced**. The pass also comes from 6 of 48 readings. |
| fig4fh-few-neurons-drive-changes | yes, with reservations | Reading R1 is stated. It rests on S3 and on a single 50 Hz session, BH246_50sham at 0.80 (cell 64). Under S1 and S2 no 50 Hz session holds. Sham has hubs at a similar rate (3 of 22 sessions). |
| correlation-75hz-least | yes | Cell 67. |
| large-correlation-change-with-firing-change | yes | Under F1, which is the claims file's own reading (cell 70). |

**2. Sentences the printed outputs do not support**

- **Summary (cell 74):** "The 118 assets are 59 recordings, each deposited two or three times". Cells 4 and 6 show BH274_75sham deposited once ("58 of them are deposited more than once").
- **Summary (cell 74):** "One copy of every recording is filed under the session date 2021-11-03 whatever the rat". Cell 9 shows 55 assets under 20211103 and 1 under 20211021, out of 59 recordings. Finding 6's "almost every" is correct.
- **Summary (cell 74), README and finding 1:** the sham session is "in every file of the rat". In cell 12 a shared sham part is found in 55 of 59 files. None is found for BH252_100sham, BH265_75sham, BH279_100sham or BH280_100sham.
- **Attempt record, fig4a-100hz-highest notes:** "corrected p 0.87 under B1" (without the lock check). The current outputs print no such value. Cell 19 gives only the count "4".
- **Cell 22 and the record's fig3a notes:** "average PSTH over the 1,119 units". Cell 21 counts shapes "of 1114" units. The outputs do not show which units the average uses.
- **Record, fig3b-control notes and cell 72:** "between the end of an ultrasound session's 60 min block and the start of the sham part". Cell 12 shows no join near 60 min in these files, for example BH243_50sham with joins at [30.4, 97.3, 127.5]. In cell 38 the post blocks run 66.9 to 71.4 min. The extra minutes are continuous with the post block, not a separate segment.
- **Record, fig4ce-correlation-duration:** the reproduced outcome is not supported once the short-block cases are left out (see section 1).

All other sentences in the "**Result:" cells, the Summary table, the README and the outcome notes match the outputs.

The verification block puts my round-1 reasons in my own words, accurately. It leaves out my point 7 (BH249 has three ultrasound files, and the counts differ from the paper), which does not bear on a conclusion.

**3. Round-1 points**

Resolved:
- 2: STTC windows are now clipped to each session's blocks (`tfus.py:433-436`).
- 3: lock check G1 added, with the per-session table in cell 14 and the variants in cell 19.
- 4: latency point now stated in the helper's docstring.
- 5: nine sessions with a single 10-min baseline bin are listed (cell 17), and the 5-min readings are unaffected.
- 6: a session's series now ends at its first missing bin.
- 7: session-level tests added (cells 24 and 43).
- 9: O1 is now described as marking about 1% of units by construction.
- C items: G1 table, PSTH trough in baseline SDs and per-session PSTH, leave-one-session-out for 10 Hz, R1/R2 hub table, and per-session duration tables.

Remaining items that bear on a conclusion:
- **fig4ce-correlation-duration:** short post blocks counted as lasting to the end. This changes the outcome (section 1).
- **fig4a-correlation-vs-sham (point 1, partly resolved):** the outcome depends on BH256_10sham, a weakly locked session that fails G2. G2 gives partial.
- **fig4fh-few-neurons-drive-changes:** the outcome rests on S3, R1 and a single 50 Hz session.

**4. Critical findings**

There is one: finding 1 (the sham session is shared across a rat's files).
- **Named cell:** `finding-sham-shared`, cell 8. It shows BH249_100sham against BH249_125sham and BH249_50sham. At fixed lags of −73.7 s and −1967.9 s, 0.275 and 0.290 of spikes fall on the same sample, against 0.002 at chance. This is exactly what the finding states for BH249.
- **The general statement ("every file"):** cell 8 does not show it. Cell 12 supports it for 55 of 59 files, with the shared fraction far above chance; four files show no shared part (listed in section 2). The statement should say "55 of 59 files" or name the exceptions.
- **Versions:** the finding gives no `versions` or `fixed_in`.
- **Rating:** `critical` is right. One sham recording is deposited as two or three sessions inside files whose identifiers name different SRFs. Nothing in the files says so, and an analysis that takes each file's sham part as a session counts sham recordings two or three times.

Finding 2 (identical recordings under different asset paths) also fits "one recording deposited as two". But both copies carry the same identifier, which makes the duplication visible, so `major` is defensible.
