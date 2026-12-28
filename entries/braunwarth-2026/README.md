# Braunwarth & Ferdinand (2026) from OSF qm37x

Tests the findings of [Braunwarth and Ferdinand (2026)](https://doi.org/10.3389/fnagi.2026.1756618)
on [OSF:qm37x](https://osf.io/qm37x/), which holds the E-Prime logs of the probabilistic learning
task (younger and older adults, strong and weak emotional face feedback), the MWT-B and DSST
scores, a demographic questionnaire, and raw EEG without its header and marker files.

| Claim | Outcome |
|---|---|
| Final sample of 26 younger and 23 older adults | Partially reproduced (counts match only on a sample chosen to match them; older sex counts reversed) |
| Younger higher on the DSST, older higher on the MWT-B | Reproduced |
| Accuracy rises over learning blocks | Reproduced (on the reconstructed sample) |
| Accuracy higher after strong than weak emotional feedback | Reproduced (on the reconstructed sample) |
| Age effect on accuracy and its interactions | Partially reproduced |
| Accuracy rises LB1 to LB3 in each group and condition | Reproduced |
| Age differences in accuracy by block and condition | Partially reproduced (on the reconstructed sample) |
| Younger adults respond faster | Reproduced (on the reconstructed sample) |
| Reaction times fall over blocks, each step significant | Partially reproduced (on the reconstructed sample) |
| Faster responses after strong feedback, more so in older adults | Partially reproduced (on the reconstructed sample) |
| FRN and P3b (11 claims) | Blocked: data missing (no EEG header or marker files) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper does not name its excluded participants; the sample is reconstructed as the unique set
whose Table 1 statistics match (younger 305, older 357 and 370 dropped). Every analysis is also
shown on all participants, and the eight behavioural claims after cognitive-tests are re-run on the
15 samples within 0.1 of Table 1, which show which outcomes depend on the choice. The EEG files have no `.vhdr` or `.vmrk`, so no ERP can be computed.
The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/braunwarth-2026-01.yaml`](../../attempts/braunwarth-2026-01.yaml).

Checks made in the notebook: the project's live file list against the pinned versions and hashes;
participants in each file; trials per participant, block and condition, objects per block,
invalid-feedback rate and response window against the Methods; accuracy against response and
correct key; how timeouts are coded; duplicate recordings (behaviour and EEG); the layout of the EEG
binary files; whether any EEG channel carries the task's events (one file read whole, with a
positive control and, as the null, the onsets of ten other participants); the first languages of the reconstructed sample against Table 1.

- `reproduce_braunwarth_2026.ipynb`: the analysis. It takes about three minutes, streaming about 170 MB
  (one EEG file is read whole).
- `braunwarth.py`: loading the files at their pinned versions, the trial table, the sample
  reconstruction, cell means, the split-plot ANOVA (type II and III, Greenhouse-Geisser, Mauchly)
  and the t-tests, the outcome numbers for any choice of participants, and the EEG layout and
  event-channel checks.
