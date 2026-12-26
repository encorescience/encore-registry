# Report: rose-2025 on OPENNEURO:ds006366 (snapshot 1.0.1)

Of the 27 claims, 2 are reproduced, 9 are partially reproduced and 16 are blocked. The entry passes its checks and a clean run, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Main numbers (paper's values in brackets) |
|---|---|---|
| fig2a-emg-recall-wt | partially reproduced | wake 92.9 (96.3), NREM 86.9 (89.2), REM 43.5 (35.3), REM as NREM 53.9 (59), NREM as REM 10.4 (6.7) % |
| figs1c-emg-precision-wt | partially reproduced | 97.6 (96.7), 83.8 (85.4), REM 36.6 (45.5) % |
| fig2c-eeg-recall-wt | partially reproduced | 91.7 (94.7), 91.7 (96.1), 84.4 (77.8); REM as wake 7.4 (10.3), REM as NREM 8.2 (11.9) % |
| figs1a-eeg-precision-wt | partially reproduced | 96.2 (97.1), 92.4 (92.0), REM 57.9 (80.7) % |
| fig2-rem-hardest-stage | reproduced | REM has the lowest recall and precision for both models |
| tables4-eeg-state-of-the-art | reproduced | wake and NREM within 10% of both published models |
| fig2e-emg-amplitude-misclassified-wake | partially reproduced | direction holds in wild-type mice; no NT1 mice |
| fig2f-delta-wake-as-nrem, fig2f-delta-nrem-as-wake | partially reproduced | same |
| fig2g-theta-wake-as-rem-unchanged, fig2g-theta-nrem-rem-misclassified | partially reproduced | same |
| fig2b, fig2d, fig3 (4 claims), fig4 (3), fig5b (3), tables3, fig6b, fig6ef, disc-held-out-accuracy | blocked, `data_missing` | need NT1 mice or cohorts G and H |

## 2. Dataset, assumptions and questions

**Found in the dataset**
- **Missing data (major):** there are no NT1 mice and no cohorts G or H.
- **Cohort F not marked (major):** nothing says which mice of laboratory 3 were held out from training.
- **Electrodes (major):** positions are not given for any EEG channel.
- **Start times (major):** the EDF start times are when the files were written, and no file gives the light and dark phases.
- **Minor:**
  - Some laboratory 3 recordings have a poor channel that no file mentions.
  - There are 92 mice where the paper has 94.
  - The last epoch of every events file lasts 3 s, not 4 s.

**Assumption behind every tested claim:** all 32 mice of laboratory 3 (53 recordings) stand in for the 11 of cohort F, as the claims file's reading C2 allows. Most of them trained the models, so this is not a held-out test.

**Two outcomes are fragile**
- **EEG precision (figs1a):** one mouse, sub-045, with a poor EEG2 channel, causes more than half of the false REM epochs. Without the three recordings with a poor EEG2, all three values are within tolerance. About 46% of random sets of 11 mice also meet them.
- **EMG precision (figs1c):** with the preprocessing order of `psg_utils`, the package the paper lists, all three values are within tolerance. With the order in the Methods, which the claims file fixes, REM precision is not.

**Questions for the paper's authors**
1. Which laboratory 3 subjects are cohort F?
2. In what order were the signals filtered, clipped and scaled for the published models?
3. Which electrode is EEG2?
4. Which recording is "12", and why do the scripts skip it?

I asked a reader no questions.

## 3. Protocol points

1. **Preprocessing order.** The claims file fixes the Methods' order, but the software the paper lists uses another, and one outcome depends on it. I let the claims file decide, showed the other order as a variant and recorded a `code_mismatch`.
2. **Standing in for a held-out set.** The protocol does not say how to treat a test set that can only be replaced by one containing training data. I followed C2, marked the outcomes `assumed`, and added random sets of 11 mice as a sensitivity check.
3. **Claims covering two groups when only one is in the dataset.** The protocol has no general rule. The criteria here said "at most partially reproduced", so I used that.
4. **Checksums in the header.** `openneuro.md` asks for each file's `id` in the notebook header. With 106 files, I print them in the data check.
5. **Weights from GitHub.** The protocol does not say how a notebook should load a binary input held in a repository. I read it into memory at the pinned commit.
6. **Checks made outside the notebook.** There is no set place for these. I compared my rewrite of the network with the original class on random input (largest difference 4e-6) and noted it in the README as not run in the notebook.

## 4. Runtime and failures

- **Runtime:** the notebook takes 10.4 minutes (623 s), slightly over the 10-minute aim and well under the limit. The work ran from about 11:03 to 11:46 UTC.
- **Failures:** only small errors in my own development scripts, all fixed. No analysis failed or was cut short.
- **Package version:** utime 1.1.8, which the code names, is not on PyPI, so I worked from 1.1.7.

Files are in the repository root:
- `entries/rose-2025/`
- `attempts/rose-2025-01.yaml`
- `executed/rose-2025/handover/`
