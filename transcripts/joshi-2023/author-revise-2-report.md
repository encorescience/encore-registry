No outcome changed. The verifier agreed with all 25, so it stays at 1 not reproduced (methods-epochs), 1 reproduced (ed1-plant-validation) and 23 blocked as `data_missing`. Nothing goes under `proposed`. I re-ran the entry with `python tools/entry.py all entries/joshi-2023`: it passed in 398 s with 0 check errors, and every number is the same as before.

**Corrections and added output, one per point in the report:**
- **Frame rates (cell 4):** it now gives the rates exactly as cell 3 prints them. 118 of the 119 sleep series are at 30 frames/s and one is at 125; 7 of Lotus's 8 `linear` series are at 125 and one is at 30.
- **Pokes:** cell 5 now prints the range of poke rates by task (W-track 3.55 to 141.7 per min, sleep 0 to 0.79) and the pokes outside every epoch (3 to 13 per file). Cell 6 now says the contrast is weaker than those ranges suggest. W-track rates differ about tenfold between subjects, Peanut-01 epoch 08 has no pokes, and nothing in the files explains this.
- **Summary:** it now includes Jaq (11 epochs against the paper's 10, within tolerance).
- **README:** it now says Peanut also has three 128-channel cortical probes, and gives the measured run time (about seven minutes).
- **finding-frame-index-as-meters:** the record and the Summary now give the conversion values and say they may be a camera's meters per pixel. The files don't say what they are.
- **Point C3 (whether the paper's epochs are a subset of the files'):** cell 20 and the methods-epochs notes now say this can't be told from the files or the paper's code. The gap may come from the paper's choice of epochs as much as from the dandiset.
- **The 15-min variant:** cells 18 and 20 and the notes now say that both epochs it removes have frame series running past their stop time, so their stop times may be too early. Counted by their frames (11.13 and 9.52 min), they are still under 15 min.
- **Round 2 in the record:** it is under `verifications`, with the verifier's reasons in its own words and my replies under `response`. No finding is rated `critical`, so the round has no `findings` entries. The verifier's notes on the three findings it looked at are summarised under `reviewed`.

**Not done, and why:**
- **The missing severity:** the verifier noted that the `code_mismatch` finding has none. I added none, because the protocol asks for a severity only on findings about the data, and this one is about the paper. The reply says so.
- **Point B2:** ED1 still tests the deposit's stored plant frames, not plant detection itself. The tracking of that video is not public, so this can't be fixed; the deviation states it.
- **Reader questions:** the verifier reported no place where the claims file misreads the paper, so I added nothing to `questions/joshi-2023.yaml`.
- **Commit:** nothing is committed, as instructed.
