**A. Outcomes**

The claims file has 20 claims. Only epc-sessions-blocks gets any computation, and for one animal. I judge all 20 blocked. I queried the DANDI API: version 0.240701.1903 has 117 NWB files, all `sub-Dory`, and no other file type. The draft has 302 files: Dory 117, EPCNHP1 107, EPCNHP2 78.

| Claim | Outcome | Reason |
|---|---|---|
| epc-sessions-blocks | blocked (data_missing) | Only one of two EPC animals is published, so 16 sessions, 2 animals and 48 blocks cannot be checked. For the female, cell 14 finds 26 blocks on 8 days, 23 with a pulse interval of a paper setting (7 Hz Full 6, 7 Hz Ring 4, 31 Hz 13). This does not contradict the paper. Full and Ring meet the minimum of 3; Wide and Dual Ring are not separated. |
| gin-sessions-blocks | blocked (data_missing) | No file comes from the GIN cohort (two males, 500 Hz). Cells 3 and 7 show one female at 2000 Hz. |
| suppfig1-ring-admes-artifact-fluctuation | blocked (data_missing) | The criterion needs GIN sessions, and none exist in the version or the draft. |
| table1-gin-seizure-metrics | blocked (data_missing) | No GIN recordings and no seizure marks (cells 7, 8). |
| fig3d-gin-ring-time-stim-above-post | blocked (data_missing) | As for Table 1. |
| fig3d-gin-ring-frequency-stim-above-post | blocked (data_missing) | As for Table 1. |
| fig3d-gin-ring-frequency-post-below-pre | blocked (data_missing) | As for Table 1. |
| fig3d-gin-no-pre-stim-difference | blocked (data_missing) | As for Table 1. |
| tables2-gin-other-phase-effects-absent | blocked (data_missing) | As for Table 1. |
| tables4-gin-settings-do-not-differ | blocked (data_missing) | As for Table 1. |
| table2-epc-seizure-metrics | blocked (data_missing) | Cell 8 lists every dataset kind, and none holds seizure times. The claims file requires the authors' marks because the paper gives no detection rule. One of two animals is also missing. |
| fig4d-epc-full-frequency-stim-above-pre | blocked (data_missing) | As for Table 2. |
| fig4d-epc-ring-frequency-stim-above-post | blocked (data_missing) | As for Table 2. |
| tables2-epc-other-phase-effects-absent | blocked (data_missing) | As for Table 2. |
| tables4-epc-settings-do-not-differ | blocked (data_missing) | As for Table 2. |
| post-stimulation-decrease-both-cohorts | blocked (data_missing) | Both claims it depends on are blocked. |
| no-therapeutic-effect | blocked (data_missing) | It needs the pre against stim tests of both cohorts. |
| pcn-volume | blocked (data_missing) | No injection volume in any dataset or in the version metadata. |
| seizure-behaviour | blocked (data_missing) | No notes or video; session descriptions are empty (cell 8). |
| fig3c-fig4c-electrode-placement | blocked (data_missing) | No histology images; electrode location is "unknown" (cell 9). |

**Could any blocked claim be partly tested?** Not under the claims file.
- The female's raw LFP could feed a seizure detector and be compared with her rows in Table S5, but the detector would be the analyst's own. The notebook is right not to run one.
- The unpublished draft adds the EPC male's LFP, still without marks. It adds nothing for GIN.

**B. Problems**

None changes an outcome, because the missing animal and missing marks decide every claim. Items 1 to 4 affect how far the count for the female can be trusted.

1. [does not affect a conclusion] `periodic_share`, `find_blocks`, cells 13 to 15: the block finder only sees trains near 10.5 s.
   - On synthetic 20 min blocks it found periods of 10.4 to 10.6 s and missed 9, 10, 10.2, 10.8, 11 and 12 s. The paper's own 5 s on, 5 s off (10.0 s) would be missed.
   - The 10.5 s value was scanned in three files that all have blocks. The cell comment says "one file per day that has stimulation", but there are 8 block days.
   - Cell 15 varies the cut and the length, never the period, so its constant 26 does not test this.
2. [does not affect a conclusion] Cells 17 and 18: a likely stimulation period is not explained. File 2020-10-30-004 has 27,750 pulses, and the figure shows about 20 min of strong intermittent artifact. It is listed only among "other files with over 3000 pulses". Its period was not measured, so 26 may be an undercount.
3. [does not affect a conclusion] Cell 17: the list of continuous stimulation is incomplete. The figure shows about 20 min of sustained high line length late on 2021-03-01. This matches 2021-03-01-006, with 21,485 pulses, or about 17 per s. The filter of more than 20 pulses per s probably dropped it.
4. [does not affect a conclusion] Cells 14 and 20: "days with a block" is set beside the paper's 16 PCN sessions. No file shows that penicillin was injected on a given day, and the notebook does not state this as an assumption.
5. [does not affect a conclusion] Cells 14 and 17: three blocks with a 7.0 ms interval are "none of the four" and left unexplained. Reporting both 26 and 23 is the right treatment.
6. [does not affect a conclusion] Cell 16: the 31 Hz grouping does not identify Wide or Dual Ring. Two groups give 10 and 3, three give 7, 3 and 3, and neither number is justified. The notebook does not claim an identification.
7. [does not affect a conclusion] `shortest_interval`, `setting_of`: these are fragile when programs differ in amplitude.
   - In synthetic 31 Hz trains with unequal pulses, the full cycle (32.5 ms) was often returned and labelled 7 Hz Ring ADMES, because the 10% margin reaches down to 32.1 ms.
   - The published Ring blocks read 36.0 ms, so they are not this error.
   - The draft male's 34.0 ms and 11.0 ms blocks are accepted only through the wide margin.
8. [does not affect a conclusion] `stimblocks.py` docstring: it says the artifact "is large on all 24" contacts. No output shows this.
9. [does not affect a conclusion] Cell 10: "same stored bytes" rests on one chunk per file plus start time and length. That is strong evidence of duplication, not a full comparison.
10. [does not affect a conclusion] `snippet`: it indexes the longest series by file time and ignores that series' start time. This would be wrong for split files. No published block is in one.
11. [does not affect a conclusion] Claims file, epc-sessions-blocks: read literally, "not reproduced otherwise" would apply when only one animal is available. The criterion should say that a missing animal means blocked.
12. [does not affect a conclusion] Claims file, pcn-volume: it has expected values but no criterion.

Checks that passed:
- Every number derives from loaded data; there is no model training, so leakage does not arise.
- Pulse intervals of 11.9, 35.7 and 16.1 ms follow from the paper's Methods.
- On 10.5 s synthetic trains at 14 to 84 pulses per s, block start and length were recovered correctly. With equal pulse amplitudes, all three pulse patterns were classified correctly.
- Taking the animal as EPC 2 is reasonable, given sex, sampling rate and the draft's name for the same recordings.
- The draft is kept as a variant and decides nothing.
- I found no misreading of the paper in the claims file that changes how a claim is judged. The conflicts I checked are real: the abstract against the Results, the swapped blocks and the 2.20 in Table S5, and the Table S3 durations.

**C. What I could not check**

- Whether 2020-10-30-004 is an intermittent block. A period scan of every file with over 3000 pulses, with train length and train spacing, would settle it.
- Whether any block has a 10.0 s period. Rerunning `find_blocks` over periods of 9 to 12 s would show this.
- What the 7.0 ms pattern is. The autocorrelation, pulses per second and a short trace for each pattern would help.
- Which 31 Hz blocks are Wide and which are Dual Ring. The contact profiles were computed but not printed. The analog inputs `ainp1` to `ainp5` were listed and never examined; a plot of them during a block would show whether they carry a stimulation signal.
- Whether the female's count agrees with the paper's own tables. Tables 2 and S5 imply shares of blocks per animal (EPC 1 to EPC 2 about 1:1 for Full and Ring, 3:5 for Wide, 7:3 for Dual). The notebook could compare its counts with these.
- The raw traces, since I did not stream data. `docs/protocol.md` and `docs/archives/` were not among the files supplied, so I worked from the instructions given to me.
