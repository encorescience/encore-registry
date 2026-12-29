# Verifier report, round 2: connolly-2024-01

I read the notebook outputs and figures, record, README, claims file, paper and supplement. I queried DANDI metadata only and tested the new `pulse_rate` helper on synthetic trains. I did not stream traces or re-run the notebook.

## 1. Outcomes and assumptions

The claims file, the record's outcomes and its round-1 results each have the same 20 claim ids. All 20 outcomes are `blocked`, `data_missing`.

**I agree with all 20.**

| Claims | Reason |
|---|---|
| epc-sessions-blocks | One of the two EPC animals is published (cell 7), so 2 animals, 16 sessions and 48 blocks cannot be tested. The count for the female (26 blocks, 23 at a paper pulse rate, 8 days; cell 14) is sound as a description. |
| gin-sessions-blocks, suppfig1-ring-admes-artifact-fluctuation | No GIN recordings in the version or the draft (cell 7). |
| table1-gin-seizure-metrics, the four fig3d claims, tables2-gin-other-phase-effects-absent, tables4-gin-settings-do-not-differ | No GIN recordings and no seizure marks (cells 7, 8). |
| table2-epc-seizure-metrics, the two fig4d claims, tables2-epc-other-phase-effects-absent, tables4-epc-settings-do-not-differ | No seizure marks (cell 8), and one of two animals is missing (cell 7). |
| post-stimulation-decrease-both-cohorts, no-therapeutic-effect | The claims they rest on are blocked. |
| pcn-volume, seizure-behaviour, fig3c-fig4c-electrode-placement | No volumes, notes, video or histology (cell 8). Electrode location is "unknown" (cell 9). |

**Assumptions.** No entry carries `assumed: true`, and no blocked outcome rests on an assumption. The count for the female rests on these:
- **chan33 to chan56 are the 24 contacts.** Stated and reasonable (cell 14).
- **A day with a block is a penicillin session.** Stated, reasonable and marked as unchecked.
- **Dory is EPC 2.** Stated in cells 4 and 25. In the record it appears only as "taken to be EPC 2" in a note, not among the deviations. Reasonable.

**Claims file.** I found no misreading of the paper that changes how a claim is judged. The criterion of epc-sessions-blocks still says "not reproduced otherwise" without covering a missing animal. Blocked is the right outcome.

## 2. Sentences against the outputs

The numbers in the "**Result:" conclusion (cell 23) are supported by cells 13 to 17 and 22. I checked the Table S5 values typed in cell 17 against the supplement, and they are correct. The points below do not change an outcome.

**Not shown by any output**
1. Record, nine GIN notes: "A search of DANDI and Zenodo found no other deposit of them." The notebook contains no such search.
2. Record, finding 1: "though the dandiset's description covers both cohorts." This is true (I checked the DANDI metadata), but cell 7 does not print the description.
3. README: "an earlier run on a slower connection took 30." This cannot be checked. "About five minutes" fits the cell timestamps (4.6 min).

**Broader than the outputs**

4. Record, finding 4: "The analog inputs ainp1, ainp2 and ainp4 have large pulses during stimulation and none between trains, so they could time the stimulation". Cell 25 says the same.
   - Cell 19 shows this inside the 26 blocks only.
   - Cell 18 gives 0 s of ainp1 activity in 2020-10-30-004 (27,750 pulses) and in 2020-10-26-001, both of which have clear stimulation trains in the cell 19 figure.
   - "ainp1, which pulses with the stimulator" (record note; also cell 13 and the README) needs the same limit. It holds for the blocks and for the four sustained files.
   - The finding points to cell 9, which shows nothing about the analog inputs. The evidence is in cell 19, which has no tag.
5. Cell 25: "The recordings include stimulation the paper does not describe: three blocks at 144 pulses per s, four stretches of 11 to 28 min without a pause, and about 21 min of trains every 22 s". Finding 5 has the same list. Both omit 2020-10-26-001, which has 29 trains at a period of about 20 s and a share of 0.77 (cells 13, 18, 19). That period is the upper edge of the scan, so the true one may be longer.
6. Record, epc-sessions-blocks: "On 3 of the 8 days all blocks have the same pulse rate, where the paper says 2 to 5 settings were tested in each session." The numbers are right. The note leaves out the caveat in cell 23 that blocks at 31 Hz on one day could be two settings. That applies to two of the three days. 2020-09-28 has four Full ADMES blocks.
7. README: "that files do not overlap in time". Cell 3 computes file ends from sample counts, so gaps inside the three split files are ignored. The check is sound for the other 114.

**My round-1 reasons.** They are stated in my words for all 20 claims. "As for Table 1" and "As for Table 2" are expanded with my own text. The summary of my 12 problems is fair.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Period fixed near 10.5 s | Resolved. Periods of 9 to 12 s are searched, all 26 blocks are at 10.5 s, and the share at 10.0 s is 0.04. The ainp1 trains give the same 26 files (cell 13). |
| 2. 2020-10-30-004 | Resolved. It has 57 trains, 22.0 s start to start, with mixed pulse rates (cell 18). It is not a block of the paper's design. |
| 3. 2021-03-01-006 | Resolved. 21.6 min at 144 pulses per s (cell 18). |
| 4. Days as sessions | Resolved. Stated as an assumption. |
| 5. The 7.0 ms blocks | Resolved as far as the data allow. Measured at 144 per s, plotted, and put to the authors. |
| 6. Groups at 31 Hz | Resolved. Profiles and silhouettes are printed, and the statement is limited to three or four groups. |
| 7. Fragile setting assignment | Resolved. In my synthetic trains with pulses reduced by up to 90%, `pulse_rate` returned 84, 28 and 62 per s in every run. |
| 8. Artifact on all 24 contacts | Resolved. The lowest ratio is 10, on chan36 (cell 14). |
| 9. Duplicates from one chunk | Resolved. All 2505 chunk sizes match in 78 pairs, and all stored bytes match in 10 pairs (cell 10). |
| 10. `snippet` start time | Resolved in the code. |
| 11. Criterion wording | Open. It is a matter for the claims file and is acknowledged in the record. |
| 12. pcn-volume has no criterion | Answered by reference to `docs/protocol.md`, which I was not given. |

**What remains that bears on a conclusion:** nothing that bears on an outcome. For the count of the female, two questions stay open and are stated as open: which 31 Hz blocks are Wide and which Dual, and which days were penicillin sessions. Items 4 and 5 of section 2 should be corrected in the text.

## 4. Critical findings

One finding is rated `critical`: **number 6**, the 78 draft recordings deposited twice.

**Do the outputs show it?** Yes. It names `finding-draft-duplicates`, which is cell 10.

| Statement | Shown in |
|---|---|
| 78 recordings with the same start, length and stored size of every chunk (2505) | cell 10 |
| 10 of 10 pairs with identical stored bytes | cell 10 |
| Ages P8Y and P7Y | cell 10 |
| Six Dory days without a copy | cell 10 |
| Three of those days have blocks (2020-12-21, 2021-01-04, 2021-01-20) | cells 10 and 14 together |
| Three subject names for two animals | cell 7 |

For the other 68 pairs the evidence is matching start, length and chunk sizes, and the finding says so correctly.

**Versions.** It names `draft`, and the outputs show the problem there. "The published version has no copies" is supported by cell 7 (Dory is the only subject) and cell 3 (start times increase and no files overlap), not by cell 10. No `fixed_in` is given, which is right.

**Rating.** `critical` is right. One set of recordings is deposited under two subjects, no field says so, and an analysis by subject would count one animal twice. A user could find it only by comparing start times across subjects. It affects the unpublished draft only and no outcome here.

I would not raise any other finding to `critical`.
