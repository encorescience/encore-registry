Round 1 of the verification is recorded for `scarano-2023-01`. The verifier agreed with all 32 outcomes, and **none changed**: 26 are reproduced and 6 partially reproduced. The full re-run and the entry check both passed. Every earlier number is unchanged, and the text matches the new outputs.

**Added or corrected**
- **Model patterns, Figure 4e (problem 1):**
  - The new table shows the change in response by glomerulus rank, and part (iii) of the criterion under other cutoffs. Part (iii) holds in all ten runs for the strongest 3 or 5 glomeruli, and in none for 12 or the claims file's 16.
  - The paper speaks of glomeruli strongly activated by "IAA" and "geosmin", but the criterion ranks by IAA alone. I asked a reader about this in `questions/scarano-2023.yaml` and left the claim unchanged.
- **Glomerulus 19 (problem 2):** I kept frames 31 to 60, as the verifier advised. Each printed p-value is now shown next to the p its printed t implies; several differ by up to a factor of two, which is a new finding about the paper.
- **Glomerulus 43 (problem 8):** Per-bee differences for 43 and 27 are now printed. Two bees have both labels, so 27 is not 43 renamed. Why the file has 4 bees where the paper implies 7 is still unexplained.
- **EAG stars in Supplementary Fig. 1a (problem 10):** More test variants still give p = 1 for geosmin 10^-5. This is also a new finding about the paper.
- **Wording and display (problems 3, 4, 5 and 13):**
  - The text now says where the evidence is weak and why the 18-of-24-bees claim is only partial.
  - The concentration table no longer rounds small values to zero.

**Not done, and why**
- **EAG ties:** the three tied bees can't be resolved, because unrounded amplitudes are not deposited.
- **Receptor reset:** I could not confirm this explanation, because PyGeNN can't be installed in the locked environment.
- **Verifier's own simulation:** its check of the projection neurons is quoted in the record but not added to the notebook.
- **Problems 6, 7, 9, 11 and 12:** these needed no change, as the entry already covered them.

**Run time:** the 100-odour notebook took 49 minutes this time, against 29 before, on a slower machine. That is under the 60-minute limit but close to it, and `entry.yaml` still lists 35 minutes.

Nothing was committed or pushed.
