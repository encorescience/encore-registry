Round 1 of the verification is answered, and no outcome changed: 21 claims reproduced and 5 blocked, and the verifier agreed with all 26. `entry.py all` gives 0 errors and the notebook runs from a clean environment in 26 s. The handover package is rebuilt; nothing is committed or pushed.

**Outcomes**
- **Now marked as assumed:** `fig5a-plc-agonist-rescues-ltp-d2` stays reproduced, but rests on treating all 11 unlabelled columns of its workbook as raclopride + agonist.
    - **For:** the workbook's caption ("N =11"), its deposited mean and SEM, and the paper's values all agree with 11.
    - **Against:** Dryad describes two groups. If only the last six columns were co-treated, the mean would be 178.58 and the claim partially reproduced. The notebook and record now say so.
- **Fig 2A success:** it still depends on controls shared with Fig 4B. It would be partially reproduced without the 5 shared agonist rats, and not reproduced without all 8 shared rats.

**New critical finding (14), not in the verifier's report**
- In 14 of 31 LTP recordings and 12 of 29 amplitude recordings, runs of responses repeat an earlier stretch of the same recording exactly.
- In 12 LTP recordings, at least 16 of the 20 responses behind the deposited value are copies.
- Leaving the copies out changes no outcome. Round 2 should review this finding with the other critical ones.

**Added or corrected**
- **Repeated session (B5):** Dunnett's tests without the repeated first session match the verifier's own figures.
- **Shared rats (B1):** every pair of experiments is compared, and only Figs 2A and 4B share rats. Latencies also match closely for six of the seven shared controls that have them. The Fig 2A latency claims hold without the shared rats.
- **Missing data (B7):** every sheet, table, caption and cached link is listed, and the blocked claims stay blocked.
- **Agonist-alone LTP (B3):** the time courses, the rival group and more evidence for the group's identity are shown.
- **Averaging windows (B4):** the last-10 results are in the conclusions. One docstring count is corrected (59 responses, not 60).
- **Findings:** the shared-controls finding, the two-group workbook finding and the LTP methods question are updated.

**Not done**
- The 13 raclopride + agonist amplitude recordings are not analysed as separate blocks of 7 and 6 (B6), because that claim is blocked.
- No question went to a reader, since the verifier found no misreading that changes a criterion. Which columns were co-treated, and why responses repeat, are recorded as questions for the paper's authors.
