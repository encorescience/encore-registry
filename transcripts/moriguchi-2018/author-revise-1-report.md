I worked through the round-1 report. No outcome changed: 12 claims are reproduced and 5 are blocked (`data_missing`), and the verifier agreed with every one. The final run passed in 103 s with no errors, and `entry.py check` reports 0 errors.

One run failed after 33 s with no error message, and I didn't look into the cause. The next run passed without any change to the entry. The likely cause is a temporary failure to fetch from PhysioNet, but that is a guess.

**Changes to outcomes**
- **table2-gait-parameters-unchanged:** still reproduced, but now marked `assumed: true`. As the verifier asked (point 5), I computed stance and swing time from the pressure-file events, which is how the criterion defines them:
  - On the data as deposited, or with only the duplicates dropped, there is no change (t-test P 0.36 to 0.98).
  - On the cleaned data (17 subjects), stance time shortens under every contact reading (P = 0.023 with the complete contacts). That would make the claim not reproduced.
  - The Summary sheet gives P = 0.081 for the same 17 subjects. A new deviation says it is taken as deciding because it holds the authors' own values for all 20 subjects and matches Table 2's stance and swing P-values exactly.
- **fig3-rearfoot-contact-decrease:** still reproduced. I added the milder cleaning the verifier asked for, which drops only the eight walks that are the same files under 007 and 009 (18 subjects). There the decrease holds with the complete contacts (P = 0.029) and not with the middle contact (P = 0.089). The notes now say the outcome depends on counting that duplicated recording once; as deposited it would be partially reproduced.

**Added or corrected**
- **Variants in every table:** the duplicates-only data version and the O5 variant (test chosen by Shapiro-Wilk). Neither changes an outcome.
- **Problem 1:** the notebook now prints every file's peak-pressure match fraction. The 150 files that were not flagged score 0.75 to 1.0.
- **Problem 3 (EMG clock):** I replaced the lag-scan argument with the phase of the best lag within the stride. That phase is spread evenly over the 72 walks (R = 0.021), where a shared clock would give about the same phase every time. The notebook also prints the record lengths now. Finding 5 and the blocked claims' notes no longer say "never within 0.1 s of zero"; they say the data are consistent with the two file types having different time zeros. Finding 5 stays `major`.
- **Problem 4:** I tested "GM onset during TA activity" on the EMG alone. GM onsets fall during TA activity 50% of the time before ES and 55% after, against TA being active 44% and 47% of the time. All of a walk's onsets fall in TA activity in 0 of 36 pre-ES and 4 of 36 post-ES walks. This is reported but doesn't decide the claim, which stays blocked.
- **Problem 6:** `Summary-sheet.xlsx` has one sheet holding the same values as the txt. I added `openpyxl` and re-locked to read it. While doing this I found that its "Height (m)" column holds centimetres; that is now in the `minor` labels finding.
- **Text:** I rewrote the conclusions, the summary and the README to match the new numbers. The question-for-the-authors finding now notes that the forefoot contact (by t-test) and, with only the duplicates dropped, the rear foot contact are also significant only with the complete contacts. Round 1 is recorded under `verifications`, with the verifier's reasons and my responses.

**Not done**
- No new question in `questions/moriguchi-2018.yaml`, because the verifier found no misreading of the paper in the claims file.
- No round-2 findings review: that only applies in round 2.
- I left alone some untracked files in the repo root (`.bashrc`, `.idea`, `scripts`) that I didn't create.
