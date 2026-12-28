No outcome changed in round 2, and there are no `proposed` changes. The verifier agreed with all 22: 16 reproduced, 1 partially reproduced, 2 not reproduced and 3 blocked. I re-ran the entry in full (52 minutes, 0 check errors), and every number behind an outcome came out the same.

**Corrected**
- **`rejected-electrodes`:** the text no longer says the rule "finds the paper's electrodes". It now says that leaving out the 14 highest values gives the paper's count of useable electrodes for every subject.
- **`fig8-feature-elimination`:** the notes now use only times printed in the notebook, 1.5 to 3.4 s per forest or about 20 hours in all.
- **`cohort-of-30`:** the deviations and the conclusion now say that only the assumed pipeline was extrapolated.
- **Scoring clock (cell 5):** the best fit is now given as 10 s before to 90 s after "Lights Off".
- **README:** it no longer claims that stage counts were checked against Table 2.
- **Round-1 reasons:** I restored the condition dropped from `neighbour-effect` and the missing part of problem 11 under `fig6-sleep-wake`.

**Added to the notebook**
- **Median variant:** only 8 of its 14 highest values belong to the 14 electrodes left out, and its counts do not match Table 2.
- **Findings 2, 3 and 6:** the cells now print all nine subjects, and all three findings hold for every night.

Round 2 is recorded under `verifications`. No finding is rated critical, so the round has no `findings` to record. The 14 findings keep their order and severity.

**Not done**
- **`neighbour-effect`, other seeds:** two alternative readings fall just under the 5.4 bound, at 5.38 and 5.37, and were run with one seed only. The notebook is near its 60-minute limit, and the outcome follows the assumed pipeline, which stays outside under all five seeds.
- **Question for a reader:** none added, because the verifier found no clear misreading in the claims file.
- **README timing:** it still says two minutes for streaming and features, but this run took four. Changing it would have meant another full run.

Nothing was committed or pushed.
