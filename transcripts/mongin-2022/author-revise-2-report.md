The round-2 revision is done. No outcome changed: the verifier agreed with all 20 (18 reproduced, 2 partially reproduced), and I propose no changes, so no third round is needed. The entry passes its checks with 0 errors, and the notebook runs from a clean environment in 54 s.

## Corrected
All ten sentences the verifier flagged are fixed:
- **Figure 4 offset:** I removed the unsupported argument about r of about -0.48. The text and my round-1 response now say only that the reason was not found.
- **R runs outside the notebook:** their numbers are gone from the notebook and the record, because no output backs them. So is the claim that the Python rewrite "does not explain the quartiles". The notebook still mentions the runs and says nothing rests on them.
- **Wording and numbers:**
  - The RR check covers 50896 beats.
  - Duplicate tests were compared on their first 200 RR values only.
  - The model 1 margin is 295.8.
  - Fits at the bound of b are 184 of 2646 on the code's windows.
  - The lowest p for VO2max per kg is 0.17 when blank beats are dropped.
- **Round-1 reasons:** I added the three remarks the verifier said were left out.

## Added
- **Authors' copy of VO2:** a new section runs Table 1, the correlations of b, the analysis by sex, a Figure 3C comparison and the sensitivity counts on it. No outcome changes, and VO2max moves by at most 0.0041 L/min.
- **Figure 4:** r is now printed at every window size, with and without the fits at the bound. Leaving those fits out does not bring size 5 closer to the published figure.
- **RR resolution:** the median SDRR above 170 beats/min is now printed (3.7 ms, against RR steps of 4 ms).

Round 2 is recorded for all 20 claims. No finding is rated critical, so there were none to review. The VO2 shift stays `major`, as the verifier advised.

## Not done
- **R output:** I did not add the output the verifier could not confirm, since R is not part of the entry's Python environment.
- **Still unexplained:** the third cleaning step's percentage, the lower R2 quartile, the offset from Figure 4 and the paper's PVT2 rank correlation of 0.64.
- **For the paper's authors:** which correlations the analysis by sex covered, and which VO2 alignment is right.
- **Reader questions:** none added, as the verifier found no misreading that changes a test.

Nothing was committed. The changed files are `attempts/mongin-2022-01.yaml`, and the notebook and `README.md` in `entries/mongin-2022/`.
