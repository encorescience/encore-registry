The entry is written, locked, checked and run from a clean environment, and the handover package is built. One claim was tested; the other 14 are blocked because most of the EEG and ECG samples they need are missing from the dataset. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `trials-with-clicks` | Partially reproduced: 40 participants (paper 40), 264 trials (paper 235, accepted up to 258.5) |
| `stimulus-variance-zero` | Blocked, `data_missing` |
| `ecg-main-effect-right-po-alpha` | Blocked, `data_missing` |
| `fig4a`, `fig4b`, `fig4c`, `fig4d` (four interaction claims) | Blocked, `data_missing` |
| `fig4-coupling-stronger-with-familiarity` | Blocked, `data_missing` |
| `arousal-right-pf-gamma-three-way` | Blocked, `data_missing` |
| `fig5-arousal-pattern-by-familiarity` | Blocked, `data_missing` |
| `fig6-arousal-right-fc-lower-beta-by-familiarity` | Blocked, `data_missing` |
| `arousal-left-fc-alpha`, `arousal-left-po-lower-beta` | Blocked, `data_missing` |
| `arousal-left-po-no-familiarity-interaction`, `arousal-po-no-three-way` | Blocked, `data_missing` |

**Why they are blocked:** only 85 trials from 24 participants still have both a click segment and ratings (84 after flat ECG is removed). With the paper's own effect sizes, that would give a significant result 21% to 46% of the time. I set the rule to block below 50% before modelling any EEG power.

**What the remaining trials show:** I ran the paper's preprocessing and models on them for information only.
- No effect the paper reports is significant under any reading.
- One result goes against a claim of absence. The right parieto-occipital theta three-way term has p = 0.042, one of ten uncorrected tests. By its criterion alone, `arousal-po-no-three-way` would be not reproduced.

## 2. Dataset, assumptions and questions

**Major findings**
- 31 of 40 `.fdt` signal files are cut short in every snapshot that has them; seven hold under 3% of the recording.
- Six participants have no ratings file.
- Snapshots 1.0.0 to 1.0.3, including the one the paper cites, have no EEG for sub-mit081 and sub-mit108. Version 1.0.4 added them.
- The stimuli, code and feedback sheet named in the README are absent, as is the rejection sheet the paper says is online.

**Minor findings**
- Event onsets are in samples, not seconds.
- `participants.tsv` and some events and ratings files have small mismatches.
- The trial count differs from the paper's.

**Clock check:** events and signals share a clock across the recordings as a group. Four of the recordings used do not show it on their own.

**Assumptions (exploratory run only)**
- Manual rejection: electrodes above 500 µV peak to peak in more than 20% of 1 s windows.
- Blink components: ICLabel eye probability above 0.8.
- Automatic channel rejection: EEGLAB's default (kurtosis, 5 SD).

**Questions for the paper's authors (in the record)**
- Which 235 trials were analysed, and which three ECG recordings were deleted?
- What were the EEG cleaning rules?
- How were power and familiarity scaled, how were electrodes combined, and which fixed effects were in each model?

I asked no reader questions.

## 3. Protocol points

1. **Version:** the protocol says to pin the cited version (1.0.3), but the task named 1.0.6. I used 1.0.6 and showed that all shared participant files are identical.
2. **Partial data:** the protocol does not say when a surviving subset is too small to test. I used the 50% power rule above; the verifier should look at this choice first.
3. **Uncountable reading:** reading (b) of `trials-with-clicks` cannot be counted without the signals. I gave bounds: 237 to 255 trials if any three participants are left out. I based the outcome on reading (a).
4. **No "partial" rule:** that criterion does not define a partial result. I used the protocol's general meaning, "holds only in part".
5. **Results on blocked claims:** the protocol does not say whether a blocked claim may show results. I showed them and linked each cell.
6. **Assumptions on blocked claims:** the schema forbids `assumed: true` on a blocked outcome, so the assumptions are in the deviations and findings.
7. **Software:** the paper used lme4 in R. I wrote the models in Python and checked them on synthetic data, outside the notebook, against statsmodels, exact degrees of freedom and numerical quadrature.

## 4. Runtime and failures

- The notebook takes about 17 minutes, mostly ICA. I ran it in full twice, because I edited the notebook after the first run; the results matched.
- The run finished at 08:54 UTC, well inside the limit.
- Nothing failed in the final run. A few coding errors came up during development and were fixed.
