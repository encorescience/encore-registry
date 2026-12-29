I've revised the attempt for every point in the round-1 report and re-run the entry from a clean environment. The notebook passes in 1306 s, under the 60-minute limit, and `tools/entry.py check` gives 0 errors. Round 1 is recorded under `verifications`, with the verifier's reasons in its own words and my replies under `response`.

**Outcome changes**

| Claim | Before | Now | Why |
|---|---|---|---|
| fig1i-ss-not-different | reproduced | **not reproduced** | The reading (ii) window was a bug (problem 9): it also counted CSs after the end of a short epoch. Fixed, the raw rate differs under all four readings the criterion names. Under (i) it is lower with CSs (p = 0.0007 and 0.0002); under (ii) it is higher (p < 0.0001). The old window, kept as a variant (iii), gives p = 0.17 and 0.57, and it was the only basis for "reproduced". The verifier gave partially reproduced; I went one step further and recorded why. |
| figs3-ss-during-cs-protractions | reproduced | **partially reproduced**, still resting on reading (a) | Agrees with the verifier. When the 20 ms after each CS is masked, the pattern goes (p = 0.083), and shuffled CS times give flat thirds. So the pattern is the SS pause that follows a CS. The strict count (middle third lowest) is 98 of 228 cells, now reported as a reading. |
| fig4-higher-issr-larger-protractions | blocked | **partially reproduced** | Now tested on the single trace. The median amplitude and peak velocity rise from the low to the middle to the high group under all 8 readings. The left-right comparison the criterion asks for cannot be made. |
| fig4-low-issr-at-chance | blocked | **not reproduced** | Now tested on the single trace, with shuffles grouped the same way. The low group stays within ±2, but the middle and high groups reach at most 1.07 and 0.72, so the pattern holds for neither measure. |

fig3-subset-larger-faster-protractions stays reproduced (55 rather than 56 subset cells under reading b), and fig4-cells-with-three-issr-groups stays not reproduced.

**Added or corrected**
- **Second-side check (problem 1):** the other whisker fields are now compared with the angle trace. `NEW_angle_vector` is the same trace over a longer span, identical in all 224 cells that have it. `x1pos_vector` and `angle_fanning` follow the same whiskers (median correlation −0.85 and −0.19 at lag 0). None of them is a second side, so the 8 left-right claims stay blocked, and that is now shown from the data.
- **Cells used (problems 5 and 7):** a new section reruns every tested claim on the 114 cells recorded before 2021, without the 6 cells with backward time stamps, and without the 46 cells whose clock was not established. No outcome changes on any subset.
- **Backward time stamps (problem 6):** fixed; whisker frames are now sorted by time stamp before interpolation.
- **Problem 8 (short spike intervals):** a variant leaves SS intervals under 3 ms out of the ISSR; the fig4 shares are unchanged.
- **Problem 10 (no latency limit in reading b):** a variant keeps only protractions starting within 300 ms of the CS. No outcome changes.
- **Record text:** the README, the summary and the findings' text are updated (the findings stay in the same order).

**Not done**
- I added no question to `questions/romano-2022.yaml`, because the verifier reported no place where the claims file misreads the paper.
- Which side the averaged trace comes from still cannot be determined, as nothing in the data states it. The notes say the trace stands in for "one side".
