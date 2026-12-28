**doi:10.1371/journal.pone.0282732: `partial`**

- **Deciding evidence:** the paper's Data Availability statement reads "Data are freely available at https://doi.org/10.26275/pa9i-likc", which is SPARC:330's own DOI. The stored text under `paper/` leaves this statement out, so the checks missed it. I read it in the Europe PMC full text and the PLOS XML.
- **Why not `primary`:** the paper reports both human and porcine colon, but the dataset's metadata describe human colon only. The pig findings cannot be tested on it, and the paper names no other location for those data, so I left out `data_in`.
- **Uncertain:** the dataset lists 95 patients and the paper reports 108. Neither source explains the difference, so some human results may not reproduce with the exact sample sizes.
- **The other dataset the checks flagged:** 10.26275/4qvr-kwzq (SPARC:68) is the build description of the pressure pump, not recordings.

`papers/match/sparc-330.yaml` passes validation. I opened no data files.
