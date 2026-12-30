The round-1 revision of `bai-2025-01` is finished. The entry re-ran cleanly in 53 minutes, its checks pass with 0 errors, and I checked the decimal numbers in the rewritten conclusions against the new outputs. Nothing is committed.

**Main correction**
- **Problem:** the copy the verifier read had different microstate numbers from my record, although the code was the same. The number libraries pick their code by processor type, and the clustering turned those tiny differences into different group maps.
- **Fix:** I fixed that code path and re-ran everything. I tested this only on this machine, not on a second one.

**Outcomes:** of 30 claims, 18 are reproduced, 1 partially reproduced, 10 not reproduced and 1 blocked. Two changed:

| Claim | Was | Now | Why |
|---|---|---|---|
| `fig2a-canonical-topographies` | not reproduced | partially reproduced | The sleep deprivation maps now match the four classes without conflict; the normal sleep maps still do not. |
| `fig2c-occurrence-a-decrease` | not reproduced | reproduced, depends on the seed | The claim's own seed gives p = 0.040. The other four seeds give 0.059 to 0.066. |

**One disagreement kept:** the verifier would call `mood-change-no-correlation` partially reproduced. I kept it as reproduced because the claim's own seed decides (smallest p = 0.052). The notes say that two other seeds and the stricter cleaning would make it not reproduced.

**Added in reply to the verifier**
- **Electrode names as stored:** these now run under all 48 readings. With them, 7 or 8 of the paper's 8 microstate changes appear; with corrected names, 3 or 4 do. The conclusions now separate what holds in corrected data from what the deposited files give.
- **Explained variance:** I ran it for the other cleanings, with FCz put back and with all 71 participants. It fails in every reading with corrected names.
- **Group maps:** the notebook prints how well each solution fits. The best leads the next different one by only about 0.005.
- **Class labels:** they are printed for each reading. Label conflicts explain the largest effects seen with condition maps.
- **Cleaning:** there is now a stricter variant that keeps 224 and 225 s, a run without sub-06, and a cleaning log for each recording.
- **sub-06:** its file history shows an author had already cleaned it. It also supports my choices of filtering before ICA and using 61 electrodes.

**Not done**
- The stricter cleaning does not interpolate more electrodes, and explained variance was not run with it.
- Explained variance for the other seeds and cleanings uses only four and seven classes, to stay within the time limit.
- I asked no reader question, since the verifier found no misreading that changes an outcome.

`tools/runner/chain.sh` was already modified when I started, and I left it alone.
