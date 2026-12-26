**Verifier report, round 2: doi:10.1038/s41598-020-70216-6 against SPARC:124 v2**

I agree with all 39 outcomes, and nothing that remains changes one. I worked from the printed outputs and did not re-run the notebook or download data. I viewed two of the five trace figures in cell 21: the first compression page and the last stretch page.

## 1. Outcomes and assumptions

The claims file and the attempt record hold the same 39 ids in the same order. The tables in cells 0 and 23 match the record.

| Outcome | Claims | Agree |
|---|---|---|
| blocked: data_missing | 34 | Yes, all. Cells 3, 5 and 6 show one trace per neuron. They show no neuron totals, areas, staining results or human samples, and no ganglion with both stimuli. |
| blocked: metadata_insufficient | 5: fig1a, fig1b, fig2a, fig2b, no-age-effect-responsiveness | Yes, all. Cell 5 finds the two regions named only for the study as a whole. |

- **`assumed: true`:** no outcome carries this flag, and none needs it, because each block follows from what is absent.
- **Assumptions behind the pooled age comparison:** these are the spike rule, every trace counted as a responder, first-to-last-spike duration, artefact windows and independence. They are stated and reasonable for a comparison that decides nothing.
- **Independence:** the record's deviation mentions only ganglia. The per-neuron tests also treat neurons as independent, which cell 22 does say.
- **Second reason for the age claim:** `methods_underspecified` is fair, since significance under stretch changes with the detector setting (cell 19).
- **Claims file:** I found no misreading of the paper.

## 2. Sentences against the printed outputs

Every number in the "Result" conclusion (cell 22) matches cells 19 and 20. The README's claim counts add to 39. The points below are small, and none bears on an outcome.

**Not supported as worded**
1. Cell 23: "It holds one trace for each of 158 neurons." The README also says "traces of 158 neurons". Cell 11 shows two of the 158 traces are identical, so there are 157 distinct traces.
2. Cell 18: "over all compression files it changes most in frames 251 to 500". In cell 17, block 251 to 300 is 1.4, below blocks 501 (1.7), 551 (1.5), 601 (1.7) and 801 (1.5). The numbers support 301 to 500.
3. Record, `stretch-sensitive-percent`: "The files hold traces of 1 to 9 neurons per ganglion". That is the range over all files. Stretch files hold 1 to 8 (cell 3).

**Stated but not printed in the notebook**

4. Cell 4 and finding 10: the workbooks' legend calls the values "change in fluorescence". Cell 6 leaves out the neuron lines of the legend, and the phrase is not in what it prints.
5. Finding 10: "All pigs are listed as adult". No output shows this field.
6. Cell 10, cell 23 and finding 13: the meaning given for "hasNEXT" (more data on other subjects to come). Cell 7 prints only the value.
7. Finding 6: that the readme gives a 500 ms injection, and "The frame rate is only in the readme". Neither readme passage is printed. The 500 ms is in the paper and in the protocol steps (cell 9).
8. Finding 5: "The sheets and the readme count 54 subjects (31 male, 23 female)". The table in cell 3 gives 31 and 23, but the readme's count is not printed.

**My round-1 reasons in the record**
- 38 of the 39 are verbatim.
- The reason for `no-age-effect-responsiveness` is my table entry plus a fair condensation of problems 1 and 2.
- The cell numbers in these reasons refer to the round-1 notebook. "Cell 13" is now cell 19, and cell 13 now holds the file-name check. A note saying so would prevent confusion.
- The `reviewed` text describes round 1 correctly.

## 3. Round-1 points

| Problem | Status |
|---|---|
| 1. Stimulus artefacts | Resolved. Cell 20 prints detection times and exclusion variants. The text says the burst frequencies are not measurements. |
| 2. Stretch age result depends on the detector | Resolved in cell 22, the README and the record. |
| 3. Traces that drop out | Resolved. 21 of 97 and 29 of 60 are stated. |
| 4. Second reading of responders | Resolved (cell 20). |
| 5. Label search | Resolved. It covers all rows, all sheets, the readme and metadata records, using parts of words (cell 5). |
| 6. Incomplete deposit | Resolved (cell 7). The dataset's parent field prints as empty, so I withdraw my statement that it names a parent dataset. |
| 7. Second protocol | Resolved. The steps are identical and no analysis words are found (cell 9). |
| 8. Time base | Resolved as far as the files allow. The conflict between 400 and 500 ms stays open and is reported. |
| 9. File identities | Resolved. The saved folder agrees with the file name for both files, and the tests are repeated without them (cells 13, 20). |
| 10. Second block reason | Resolved in the notes and tables. |

My round-1 requests for workbook contents, a figure of all traces, protocol steps and portal searches are also met (cells 6, 21, 9 and 8).

**Remaining points that bear on a conclusion:** none.

**One unreported detail:** the stretch mark of 20190828_G1 contains a stray "v" at frame 1636 (cells 3 and 6). It is minor and could be added to a finding.

## 4. Findings rated critical

There is one, number 1 of 14 (the duplicated stretch trace).

- **Cell named:** the output `finding-duplicate-trace` is cell 11, and it exists.
- **What it shows:** 3750 samples each, all identical, with marks on frames 1 to 861 and 212 to 1302. The mark of 20190912_G1 equals that of 20190916_G1. This is the only repeated trace among the 158.
- **Only marks starting on frame 1:** this part is shown by cell 17 (also cell 3), not by cell 11.
- **Versions:** the finding names 1 and 2. Cell 3 shows all 58 files under `files/` have the same SHA-256 in both, so the problem is in both. No `fixed_in` is given, which is correct.
- **Rating:** I agree with `critical`. One recording is deposited under two subject ids, no file says so, and an analysis that takes the files as given counts 25 stretch ganglia instead of 24. The effect is small, at one trace of 61.
- **Wording:** "One ganglion is thus counted twice" is one explanation. Two ganglia may have been recorded, with one file holding the other's trace. Both legends list four neurons where each file holds one (cell 6), so missing data is possible. "One recording is counted twice" is what the output supports. "At least one mark is wrong" does follow from identical traces with different marks.

I would not raise any other finding to `critical`. Finding 7 (two misnamed subject folders) is evident from the file names, so `minor` is right.
