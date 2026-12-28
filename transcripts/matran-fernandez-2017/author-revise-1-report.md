I went through the round-1 report. I changed two outcomes, corrected the localisation conclusions, added every output the verifier asked for, and left the outcomes of the other claims as they were. `python tools/entry.py all entries/matran-fernandez-2017` passes (26 min and 8 min) and `check` reports 0 errors. I committed nothing.

**Outcomes changed**
- **fig6-gain-tracks-similarity**: reproduced → partially reproduced, as the verifier proposed. Reading (b) is partly circular, and the independent reading (a) meets the criterion at 0 of 4 sizes with the claim's seed. I added two variants that pick the best member by its inner-loop AUC, so the choice does not use the test trials. One of them (d) meets the criterion at all 4 sizes under all 5 seeds. So the trend is there without the circularity. But it uses a different best member from the paper's Table 6, and almost all gains are negative, so it stays partial.
- **fig7-model-similar-gain**: reproduced → partially reproduced, for the same reason. Under variant (d) the model and data gains correlate at +0.251 (p 0.0023) for pairs.

**Corrected**
- **Localisation numbers.** The record and the conclusion cells had numbers from the original author's development run in another environment, and the executed notebook the verifier saw did not show them. For example, the record said 6 Hz was highest in Table 7; the executed run shows 10 Hz highest. Two runs in the locked environment gave identical values. I rewrote all six localisation notes, measured values and conclusion cells to match the executed run, and noted that these small networks vary between environments about as much as between seeds. No outcome changed.
- **Annotation finding.** I had stated that the annotations stop because each one-second record only has room for one annotation. That was wrong: each record uses at most 58 of its 114 bytes. The recorder wrote one annotation per record, fell behind, and ran out of records. The finding (still `major`) and the notebook now say this, with a byte dump of the first and last record of every file.
- **Parser.** `parse_edf` dropped the second annotation when a time stamp carried two. It now reads all of them, and a test on a synthetic EDF+ checks it. The real files have exactly one annotation per record, so no number changed.
- **Clock check.** The summary said the check was consistent with the annotations sharing the EEG's clock. It is not conclusive: in the fine scan the lateralisation AUC stays at 0.52 to 0.54 across ±100 ms. The text now says a delay of tens of milliseconds can be neither found nor excluded.
- **Notes on the data.** Notes for Tables 2 to 10 now say the level mismatches reflect what the published data allow (about a quarter of the paper's training trials), not the paper's method. The Table 5 notes now say the KS p-values are too small, because the test treats overlapping group-splits as independent.

**Outputs added**
- A fine clock scan from −100 to +100 ms in one-sample steps, over all 1169 lateral epochs.
- The grand-average contra-minus-ipsi table per rate and epoch reading.
- The four "2-3" epochs of Fig 5: they are one trial, b02-043, seen by four participants.
- Fig 5 read as the number of non-targets between the two targets.
- How often C hits the bottom of the grid: 63% of fits.
- SC-cBCI under all five seeds at 6 Hz. No Table 4 to 6 or decision-fusion outcome changes under any seed.

**Recorded**
- Round 1 is under `verifications`, with the verifier's reasons in its own words and my responses.
- `questions/matran-fernandez-2017.yaml` is new. It asks a reader whether Table 2's SDs can be over the inner folds, as the claims file reads them (verifier point 7).

**Not done**
- No variant with a C grid below 1e-3: the grid is the claims file's choice.
- No artefact rejection for the bad P7 and P8 channels: the verifier rated it as not affecting a conclusion.
- No question for a reader on the circular reading (b) of Fig 6: it is a weakness of the method, not a misreading of the paper, so I handled it in the outcomes.
- The localisation runs with the out-of-fold regressor and scheme (b) are still under the claim's seed only. Fig 9's dependence on the seed is therefore unknown, and its notes say so.
