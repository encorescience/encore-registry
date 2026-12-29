The attempt on connolly-2024-seizure is finished: 5 of the 22 claims were tested and 17 are blocked. `entry.py all` gives 0 errors, and the handover for the verifier is built. I committed nothing.

## 1. Outcomes

All five tested outcomes rest on assumptions (`assumed: true`).

| Claim | Outcome |
|---|---|
| `fig2e-hpc-power-onset` | reproduced |
| `fig2e-hpc-power-offset` | partially reproduced: 1-7 Hz stays raised in NHP 2 |
| `fig2e-sn-power-onset` | partially reproduced: 1-7 Hz changes too |
| `fig2e-sn-power-offset` | reproduced, but fragile |
| `fig3b-hpc-sn-coherence-onset` | partially reproduced: significant in NHP 2 only, all four means within tolerance |
| `seizure-counts` | blocked, `metadata_insufficient` |
| `fig4c-onset-patterns`, `fig5d-offset-patterns` | blocked, `metadata_insufficient` |
| `fig4d` (1 claim), `fig4e` (2), `fig5e` (1), `fig5f` (3) | blocked, `metadata_insufficient` |
| `fig6b` (2), `fig6c` (1), `fig6d` (2), `fig6e` (2) | blocked, `metadata_insufficient` |

The two reproduced outcomes are the ones to check hardest:
- **SN power at offset:** it holds only with a whole-recording z-score and Dunnett's test on ranks. No reading with the other normalization, or with the test on values, reproduces it.
- **HPC power at onset:** in NHP 2 at 1-7 Hz, 29 of 39 seizures rise but the mean falls slightly. If the mean had to rise too, the outcome would be partial.

## 2. Dataset, assumptions and questions

**Problems found in the data** (version 0.240621.2139, the only published one):
- **No annotations (major):** there are no seizure times and no onset or offset pattern labels.
- **No electrode locations (major):** every location is "unknown".
- **Missing seizures (major):** a new count finds 14 seizures in NHP 1, as in the paper, but 40 of 59 in NHP 2, whose files cover one day.
- **Minor:**
  - NHP 1 has only 9 neural channels.
  - Unusable contacts are not flagged.
  - The dandiset does not name the paper.

**Assumptions:**
- Seizures are marked again with an explicit rule.
- Electrodes and rings are inferred from channel numbers.
- The hippocampal electrode is taken as the one with the larger seizure signal. That holds in 14 of 14 seizures in NHP 1 but only 25 of 39 in NHP 2; swapping the electrodes in NHP 2 changes no outcome.
- The main reading of the open methods was fixed before any test was run, and all the other readings are shown.

**Questions for the paper's authors:**
- How was each contact normalized?
- Which tapers were used?
- Was Dunnett's test run on ranks or on values?
- Can they share the seizure times, pattern labels and channel map?

I asked a reader no questions. The paper also names two different post hoc tests, Dunnett's and Tukey's, which I recorded as a finding.

## 3. Where the protocol was unclear

1. **Rebuilding missing annotations:** step 1.6 covers missing method details, not missing marks or channel labels. I rebuilt both as assumptions for the five all-seizure claims, and blocked the claims that rest on the authors' own labels.
2. **Two reasons to block:** `seizure-counts` lacks both the marks and some recordings. I used `metadata_insufficient` and put the rest in the notes.
3. **Readings multiply:** the open details gave 64 combinations, and the protocol does not say how to choose a main one. I fixed one in advance and tallied the rest.
4. **Direction of a rank test:** neither the protocol nor the criterion says whether "above" means by mean or by rank. I used rank and disclosed the one case where they differ.
5. **Absence claims with several readings:** the protocol says to use the paper's test alone, but that test is itself open here. I applied the main reading.
6. **Findings that rest on an inference:** there is no guidance on rating these. I worded the missing seizures as "seem not to be deposited" and rated the finding major.

## 4. Runtime and failures

The notebook runs in about 1 minute. The work took about 25 minutes of the 5 hours, and no claim was blocked for time. An early exploratory script overwrote some of its own results because of a naming error; I fixed and re-ran it, and it did not affect the entry. No entry run failed.

The changes under `tools/` were there before I started, and I left them alone.
