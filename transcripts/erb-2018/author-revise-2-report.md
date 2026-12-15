No outcome changed. All 34 claims are still blocked, and the verifier agreed with every one of them in round 2, so nothing is proposed for a third round. The entry re-ran cleanly: `tools/entry.py all` reported 0 errors and the notebook passed in 116 s.

**What I corrected (section 2 of the report):**
- **Cell 12:** the two most-correlated runs are consecutive only in M1 (runs 12 and 13). The cell now names the pairs: runs 16 and 18 in M2, runs 5 and 9 in M3, all within one day.
- **Run counts (cell 20, finding 3, summary):** these now say only M2's deposit is ruled out as the analysed set. Its 77 runs are neither the 80 completed nor the 60 analysed, and dropping the 20 excluded runs would leave 57. M1's 53 may be what is left after the paper's movement exclusion, which has no count. Finding 3 stays `major`, as the verifier agreed.
- **Cell 10:** the design gives about 220 to 236 volumes per train run. The cell now says train4 (245) is above that and that the files do not explain the excess.
- **Cell 23:** dropped "written by the DICOM converter". Cell 22 now prints the field's bytes, which show the leading `?` is a literal `?` (byte 63).
- **Version:** the README now says "(v1)" without "the only version". Cell 27 prints the version the EBRAINS Knowledge Graph gives (v1), and cell 0 points to that output. I made the same change for the Dryad "(version 9827, the only one)".
- **Myelin notes:** cell 4 now prints every mention of "T2" in the data descriptor and how often it mentions myelin. The only mentions are the T2*-weighted functional runs, and myelin appears 0 times. The notes cite the paper passages that mention T2-weighted images, which give no acquisition.
- **Macaque notes and finding 1:** the paper says the design was identical to Moerel et al. 2012/2013 and Santoro et al. 2014. These now say the Dryad protocols are from Santoro et al. 2017, so using them for the macaque runs would be an assumption. Cells 25 and 29 now read the same way.
- **Human outcomes:** the Dryad cell, which shows the 401 and 403 errors, is now also tagged `dryad-access`. The 5 human outcomes name it as their notebook output.

**Recorded:** round 2 is under `verifications` in `attempts/erb-2018-01.yaml`. For each claim it gives `agrees: true`, the outcome `blocked`, the verifier's reason in its own words, and my response. No finding is rated `critical`, so the round has no `findings` list; the `reviewed` text notes this. The report raised no new place where the claims file misreads the paper, so `questions/erb-2018.yaml` is unchanged.

**Not done:** the verifier's main open point is still open. I could not check whether the Dryad protocol files (`.prt`) fit the macaque runs, because Dryad again refused the downloads (HTTP 401 and 403) and this run has no Dryad token. Settling it would need a later attempt that can download from Dryad. Nothing is committed or pushed, as instructed.
