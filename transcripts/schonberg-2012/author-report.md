The attempt is finished and handed over: of 32 claims, 20 are reproduced, 2 partially, 1 is not, and 9 are blocked. The entry passes its checks and its clean run. Nothing is committed or pushed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `table1-pumps-by-balloon`, `table1-adjusted-pumps-by-balloon`, `adjusted-pumps-below-tolerance`, `table1-number-of-trials`, `table1-cashout-trials`, `table1-trial-win`, `rt-no-balloon-effect`, `no-balloon-run-interaction`, `no-difference-between-balloons` | blocked, `data_missing` |
| `rt-run-effect` | reproduced |
| `no-run-effect` | partially reproduced (pump RT changes over runs, p = 0.026) |
| `fig3a-parametric-risk-regions` | reproduced |
| `fig3a-vmpfc-decrease` | reproduced (z 3.92, paper 4.25) |
| `fig3a-temporal-decrease` | reproduced, assumed |
| `vmpfc-decrease-vs-baseline` | reproduced, assumed |
| `fig3b-average-pumps`, `fig3b-average-control-dmn` | reproduced |
| `pumps-rt-occipital`, `pumps-rt-no-negative` | reproduced |
| `cash-parametric`, `cash-parametric-no-negative` | reproduced |
| `fig4a-cash-average`, `cash-average-no-negative` | reproduced |
| `fig4b-cash-rt`, `cash-rt-no-negative` | reproduced |
| `fig5a-explosion-parametric`, `explosion-parametric-no-negative` | reproduced |
| `fig5b-explosion-average` | reproduced |
| `fig5b-explosion-vmpfc-negative` | not reproduced (no significant cluster; z up to 3.22 near the peak, paper 3.61) |
| `explosion-no-ventral-striatum` | reproduced |
| `table2-peak-z` | partially reproduced (24 of 33 within 10%) |
| `neurosynth-vmpfc-terms` | reproduced, assumed (0.91, 0.80, 0.73) |

## 2. Dataset, assumptions and questions

**Dataset**
- **Match with the paper:** trials (72.38) and cash-outs (41.88) per participant equal the sums in Table 1. Age and sex match too.
- **Balloon colour is missing (major):** it is in none of the five snapshots, and I did not find it in the original OpenfMRI deposit. This blocks the nine claims.
- **Minor problems:**
  - The event columns are not described, and one control pump has no response time.
  - `duration` is a constant 0.772 s for every event.
  - sub-01 has 33 slices where the paper has 34.
  - One sex entry has a stray comma.

**Assumptions**
- **Motion and durations:** the model has no motion regressors, and cash-outs get the mean cash-out RT as their fixed duration. With motion regressors, `vmpfc-decrease-vs-baseline` would be not reproduced. With either alternative, `fig3a-temporal-decrease` would be partially reproduced.
- **NeuroSynth:** I used its own default method on the May 2013 release. The value for "losses" rests on no active study, only on the counts NeuroSynth adds.
- **Behaviour over runs:** colours are pooled and all 16 participants are used. This is recorded as a deviation.

**Questions for the paper's authors**
1. Were motion parameters in the first-level model?
2. Which fixed duration did cash-outs have?
3. How was the press that explodes the balloon modelled?
4. When were the NeuroSynth values read, and with which radius?

I asked a reader no questions.

## 3. Protocol points

1. **Streaming only:** FSL needs files. I streamed the data and wrote intermediates to a temporary directory that is deleted.
2. **Old software outside the lock file:** `lock` covers Python packages only. FSL 4.1.6 comes from the Debian archive, with each package's SHA256 checked in the helper.
3. **Slow original programs:** the protocol does not say whether they may be replaced. I rewrote `film_gls` and `flameo` in Python, compared them with the originals in the notebook, and recorded a deviation.
4. **A main factor missing, but its margin testable:** the protocol does not cover this. I tested the run effects with colours pooled and showed how much pooling could matter.
5. **`measured` for a value with no match:** three Table 2 rows have no significant voxel. I gave the largest uncorrected Z there and said so in the notes.
6. **Seeds for software checks:** the rule covers claims only. I used the seed of `table2-peak-z`.
7. **An unversioned source:** the OpenfMRI bucket has no version to pin. I used it only to look for the colour and to describe a sign error in its model files.
8. **Bold text:** the protocol's own example headings are bold, but your prompt allows bold only in the "Result" openers. I followed the prompt.

## 4. Runtime and failures

- **Runtime:** `behaviour.ipynb` takes 1.5 minutes and `imaging.ipynb` 41 minutes on four processors. I ran the full entry twice, the second time after text-only edits; the results were identical.
- **Failures:** FSL's own package server kept dropping connections, so I used the Debian packages. `flameo` was stopped after 25 minutes on a single contrast, which is why it was rewritten.
- **Licence:** FSL is free for non-commercial use only.
