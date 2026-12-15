I re-ran the entry with the reader's answer applied. The reader kept the claims file as it was, so all five affected outcomes are the same as before.

**The question.** It was on `fig6-spikes-retained`. I asked whether the z-score reference should be the mean of each feature over the cell's spikes, which is what the paper's code uses and which gives the paper's 85.4%. The claims file's main reading uses the features of the cell's PSTA (the average waveform) instead.

**The answer.** The claim stands. The Results compute each spike's z-score "relative to that of the average waveform", and the PSTA is that average waveform. The text names the PSTA's features as the reference, and the paper's text is the main reading where the code departs from it. The code's reference stays a variant, reported but not judged.

**What it changed.** Only the wording: no statement, value, criterion or main reading moved, so no analysis changed. I re-ran the whole notebook and every number came out the same.

| Claim | Earlier outcome | Outcome now | Result now |
|---|---|---|---|
| fig6-spikes-retained | not reproduced | not reproduced | 53.6% retained on average (expected 85.4 ± 8.54); the code's reference, a variant, gives 85.4% |
| fig6b-feature-cv | reproduced | reproduced | Uses the retained spikes; unchanged |
| fig6b-sd-under-20-and-30-percent | reproduced | reproduced | Uses the retained spikes; unchanged |
| fig6c-amplitude-decline | reproduced | reproduced | Uses the retained spikes; unchanged |
| fig6-c14-amplitude-drift | partially reproduced | partially reproduced | 106.5 to 88.5 µV; the code's reference gives 118.8 to 94.0 µV, a variant |

**Edits.**
- **Notebook:** the result text for `fig6-spikes-retained` now states the reader's answer, and the summary has a short paragraph on the question and its effect.
- **Attempt record** (`attempts/marques-smith-2018-01.yaml`): each of the five claims' notes now says what the answer changed, which is nothing.
- **Unchanged:** the README, the claims file and the outcomes.

**Checks.**
- `lock` left the requirements lock file unchanged.
- `all` passed with 0 errors; the notebook ran from a clean environment in 45.4 minutes.
- `handover` wrote `executed/marques-smith-2018/handover`.

I did not verify my own work, and nothing is committed or pushed.
