I've revised the attempt in reply to round 1: all three outcomes the verifier disagreed with now match its view, and each change follows from the claim's criterion. The clean re-run passed (13 minutes), the entry checks give 0 errors, and the round 2 handover package is built. The record now has 26 claims reproduced, 9 partially reproduced, 10 not reproduced and 8 blocked.

## Outcomes that changed

| Claim | Was | Now | Why |
|---|---|---|---|
| `fig1f-first-electrode-peak-scaled` | reproduced | partially reproduced | My signal-finding rule picks the first electrode by spike count, which favours large spikes. Without spike counts, the first position is still highest (0.80 and 0.82 for the two tie orders), but the post hoc tests don't all pass. |
| `fig7b-stable-electrodes` | partially reproduced | not reproduced | The claim is about most electrodes, and only 2 of 15 are stable. A looser bound gives 7 of 15. The criterion has no partial result. |
| `fig7e-expansion-contraction` | partially reproduced | not reproduced | The electrode count doesn't fall by 26 days in vitro, and the criterion has no partial result. |

## What I added or corrected
- **Figure 1B:** using F10 as the reference gives 1,523 events, so the narrow miss stands.
- **Temperature and TTX fits (`fig4c`, `fig6f`):** I added per-signal tables, plots and restricted peak windows. Peaks jumping between unrelated dips cause much of the failure, and the text now says so. Both stay not reproduced.
- **Signal lifetimes (`fig7f`):** each signal now shows, day by day, which rule failed. On most missing days an electrode is nearly silent, so the grouping rule explains only part of the failure.
- **Mean velocity (`fig3c`):** now described as reproduced by the letter only, because dropping the four largest speeds moves it out of range.
- **Code checks:** the file decoder matches a plain h5py read in all 23 files. The spike-sorting port finds the same number of units as the authors' code on 24 electrodes.
- **Choice of signal-finding rule:** I no longer justify it by its closeness to Figure 2B, which is itself a tested result. The text says no single reading reproduces both Figures 2A and 2B.
- **Smaller points:** I added means by array, the 15 h time span, the rule for dropped signals and latencies on the days without a map.

## Questions for a reader
`questions/tovar-2018.yaml` is new and asks two things:
- whether the Figure 3A test should use spikes before averaging;
- whether signals should be indexed by the earliest electrode.

## Not done
- **`fig1f-shallow-amplitude-decline` stays not reproduced:** without spike counts, the decline matches the paper under one tie order (37 to 44%) but not the other (29 to 35%).
- **Stability bound in Figure 7B:** I didn't ask a reader about it, because the verifier reported no misreading of the paper there.
- **Critical findings:** none are rated critical, so there are none to review in round 2.

Untracked sandbox placeholders such as `.bashrc` and `scripts` are in the working tree and should not be committed. The files to commit are the attempt record, `entries/tovar-2018/` and the questions file.
