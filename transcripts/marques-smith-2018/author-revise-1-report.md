I've addressed all twelve points in the verifier's round-1 report. The entry re-ran from a clean environment: the main notebook took 41 min and the new one 35 min. `python tools/entry.py all entries/marques-smith-2018` gives 0 errors, and its numbers are identical to my preparatory run.

**Outcome changes (round 2 will review them)**
- **interneurons-lower-amplitude:** partially reproduced → **reproduced**. With the interneurons read in full, their median is 13.0 µV (expected 12.7 ± 1.27) and the pyramidal median is 66.0 µV. Both IQRs also match. The partial reads had inflated the small amplitudes (c22 was 32.1 µV, now 17.2).
- **predicted-channel-accuracy:** not reproduced → **reproduced, resting on an assumption**. The verifier found my reconstruction of the targeted channel depth unsupported, so I replaced it.
  - The new main reading is the table's `chan_predicted`, the authors' own output of the formula. It gives 14 of 21 (expected 15 ± 1.5).
  - With full reads the computed highest channel now equals the table's in all 21 cells.
  - Three reconstructed depths are shown as variants: 11, 8 and 3 of 21, the last with the paper's 137 µm tip offset.
- **interneurons-5-of-21** and **distance-not-different-pc-in** keep their outcomes but no longer rest on an assumption. On full recordings the code's feature function runs as written on all 21 cells, with no fallback.

**Kept, with the disagreement recorded**
- **inclusion-21-of-43** (the verifier would say partially reproduced): the criterion itself names the figure's six excluded cells as a valid reading, and under it all four counts match. The 16 and the 2 now come from the data; the notes say the count of 4 non-canonical cells is not tested on the data.
- **fig6-spikes-retained** (the verifier would say partially reproduced): the main reading gives 53.6% against 85.4%. A reader already decided the main reading, and the code's reference, which gives 85.4%, is reported as a variant.

**What I added or corrected**
- **All 21 included cells are now read in full.** The 11 that were read for 270 s are now centred on the actual patch spike times.
- **New second notebook,** `reproduce_marques_smith_2018_inclusion.ipynb`. A single notebook would have run over the 60-minute limit.
  - It computes the PSTAs of the 16 cells below 10 µV. Exactly the table's 16 come out below 10 µV; the two 9.4 µV cells are 9.8 µV (c8) and 7.0 µV (c32).
  - It also holds the 6 excluded cells and the inclusion claim. `entry.yaml` and the README list it.
- **Detection on data truncated as the paper's code does** is now a variant. One threshold moves (c29), but no outcome changes.
- **Interneuron features:** each cell now also shows the Methods' half-width and the features at the code's starting threshold. Both give the same five interneurons.
- **Code fixes:** `classify_waveform` now slices as the paper's code does, which leaves the counts unchanged. The leftover comment in the firing-rate cell is gone.
- **Two questions for a reader** in `questions/marques-smith-2018.yaml`: on sessions-classified (c2 and c15 are both among the 21 included cells and in the paper's seven candidates) and on distance-major-factor (the claims file tests it with a correlation over all 43 cells).
- **Record:** I added the round-1 `verifications` entry, with all 25 claims. Findings 1, 5, 6 and 7 are updated to the new numbers, in their original order.
  - Finding 1, the shift in `extracellular_spikes.npy`, now reads −14 to +15 samples, measured in all 21 cells.
  - Finding 5: the code's feature function fails only on the earlier 270-second PSTAs, not on the full-recording ones.
  - Finding 6: the reconstructed targeted depths give 11, 8 and 3 of 21; the table's values give 14.
  - Finding 7: the code's patch-spike filter matches the archive's spike files in 42 of 43 cells.

**Not done**
- The 6 excluded cells are still read for their first 270 s only. The verifier did not ask for them, and reading them in full would have pushed the second notebook toward the time limit.
- Nothing is committed, as instructed.
