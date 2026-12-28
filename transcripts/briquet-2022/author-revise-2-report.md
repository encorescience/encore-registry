Round 2 is recorded and the text is corrected, but **I could not re-run the entry**, so the outputs the verifier asked for do not exist yet. Zenodo refused the notebook's client at every check from 05:51 to 09:36 UTC. It returned HTTP 403, citing "unusual traffic from your network".

Zenodo offers an unblock link, but only to a person, so I did not use it or change the client's identity to get past the block. A plain `curl` request got through before I had read the notice; I did not use that route for the data.

`entry.py all` passes its checks with 0 errors, then fails at the download. The conclusions still rest on the numbers from the previous run.

**Outcomes:** none changed and none are proposed. The record still has 36 reproduced, 2 partially reproduced and 2 blocked, and the verifier agreed with all 40.

**Critical finding lowered to major:** this is finding 1, the eighth row of the human sEPSC amplitude table. The verifier agreed with `critical` only if the row has no label, and no output shows that yet. If the raw rows show no label, the rating should go back to `critical`.

**Corrected**
- **`fig5c`:** the record now says that matching the printed values shows which source the paper used, not which is right. It also says the curves are internally consistent.
- **`fig2a`:** the README and summary now say low confidence, and that the object could be a process or a cell at the layer's border.
- **`fig2b`:** the bias in the CA3 boxes is stated.
- **`suppfig1`:** the notes say a Cq of exactly 45.00 could be the last cycle of the run.
- **Unsupported statements:** I removed or narrowed the ones the verifier listed, such as "no note", "no patient data is kept" and the README file listing.
- **Round-1 reasons:** those for `fig5b` and `fig5c` now follow the verifier's report.

**Added to the notebook, not yet run on the real data**
- The raw rows of the human amplitude and knockout sheets, and the text of every table of cells.
- All strings in the embedded plot, and the 11 cells kept in the workbook's link.
- The README lines on `f06_c` and `f06_d`, the block means by age, and a second pair of CA3 boxes.

The changed analysis cells I tried ran on synthetic data. The loader now makes one request per file and stops at a 403.

**Still to do**
1. Run `python tools/entry.py all entries/briquet-2022` once Zenodo allows access.
2. Compare the new outputs with the text, and settle the rating of finding 1.
3. Update the "not yet run" notes in the README and the record.
