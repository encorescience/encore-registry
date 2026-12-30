The attempt on Polonenko & Maddox (2025) is finished and handed over. All 29 claims were tested: 25 reproduced, 4 partially reproduced, none blocked. The checks pass with 0 errors, the final clean run passed, and nothing was committed.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| `fig2-peaky-thresholds-same` | reproduced | 1.41 and 1.57 dB, p = 0.46 |
| `fig3-clear-abr-all-conditions` | reproduced, assumed | peaks at 7.3 to 7.5 ms; lowest waveform SNR 5.4 dB |
| `fig3-waves-i-and-iii-visible` | reproduced | wave I at 3.1 ms, wave III at 5.8 ms; "most participants" not confirmed |
| `fig3-wave-iii-amplitude-not-latency` | reproduced, assumed | falls 79% and 65%; latency -0.1 ms (wave V +0.2 ms) |
| `fig4a-amplitude-means` | reproduced | 0.144, 0.103, 0.079, 0.049 µV |
| `fig4a-amplitude-falls-every-participant` | reproduced | 25 of 25 |
| `fig4a-amplitude-snr-effect` | reproduced | intercept 0.158, slope -0.045 |
| `fig4a-amplitude-gender-effect` | reproduced | p = 0.004 to 0.008 |
| `fig4a-oldest-have-small-responses` | reproduced | all 3 among the 4 smallest |
| `fig4a-two-thirds-reduction` | reproduced | 0.66 to 0.68 |
| `fig4b-slope-proportional-to-clean-amplitude` | reproduced, assumed | r = -0.95 to -0.99 |
| `fig4b-normalized-amplitude-snr-effect` | reproduced | 0.999 and -0.288 |
| `fig4b-normalized-amplitude-no-gender-effect` | reproduced | p = 0.58 and 0.26 |
| `fig4c-latency-means` | **partial** | 7.35, 7.42, 7.45, 7.66 ms; three are outside 0.1 ms |
| `fig4c-latency-rises-every-participant` | **partial** | 24 of 25; one slope is zero |
| `fig4c-latency-snr-effect` | **partial** | p = 0.034; intercept and slope outside tolerance |
| `fig4c-latency-longer-in-males` | reproduced | +0.38 ms, p = 0.012 |
| `fig4c-latency-slope-no-gender-difference` | reproduced | p = 0.54 |
| `fig5a-fast-recording-clean-to-minus3` | reproduced | 90% by 2.8 to 3.1 min, all by 4.6 min |
| `fig5a-recording-time-minus6` | reproduced | 7.8 and 8.7 min |
| `fig5a-median-under-2-min` | reproduced | highest median 1.90 min |
| `fig5b-waveform-snr` | reproduced | 15.8, 15.5, 14.7, 11.8 dB |
| `extreme-snrs-amplitude-slope` | reproduced | 99.6% |
| `extreme-snrs-latency-slope` | reproduced | 99.9% |
| `inner-snrs-predict-poorly` | **partial** | amplitude 38%; latency 5.3% (7.2 to 8.8% allowed) |
| `fig6a-amplitude-slope-no-correlation` | reproduced | r = 0.02 |
| `fig6b-normalized-slope-no-correlation` | reproduced | r = -0.06 |
| `fig6c-latency-slope-no-correlation` | reproduced | r = 0.00 |
| `behavior-participant-link` (added) | reproduced | 24 of 25 recorded on the same day as the EEG |

**Why latency is partial:** the paper's Methods and its deposited code pick wave V differently. The code's picking gives the paper's first three means exactly. The fourth matches only if participant 6's -6 dB pick is moved from 10.7 ms to an earlier peak.

The recording-time claims rest on the code's extrapolation from 30 min. Deriving the response from growing numbers of trials gives longer times, with a -6 dB median of 3.0 min.

## 2. Dataset, assumptions and questions

**Dataset:** EEG, stimuli and pulse times are there for all 25 participants, and the labels agree with the raw triggers. These problems were found:
- **Major:** the behavioral data are not in the dataset, though the paper says they are. They are in the paper's code repository.
- **Minor:**
  - Participant 19 has one missing trial and one cut short.
  - Participant 23 has irregular trigger intervals.
  - Inverted-polarity trials are not marked in `events.tsv`.
  - Onsets are corrected by 0.8 ms; the paper says 0.9 ms.
  - Two pairs of participants have identical audiograms.
  - 19 participants are aged 19 to 25; the paper says 20.

**Assumptions:**
- "Clear" means a waveform SNR above 0 dB.
- Wave III is judged by two measures on the grand average.
- "Highly related" is judged with Pearson's r.

**Questions for the paper's authors:**
- Was participant 6's -6 dB pick moved by hand?
- Which amplitude, mixed-model formula and ANOVA type were used?
- What rules lie behind the three assumptions above?

The record also notes that the paper does not say which behavioral file was used for participants 1 and 2.

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Version to pin.** The protocol says to pin the version the paper cites (1.0.0), but the task pinned 1.0.1. I used 1.0.1 and showed by checksum that only `CHANGES`, `README` and `dataset_description.json` differ.
2. **Link claims.** The author must add them, but the protocol does not say how to handle a criterion written after seeing the data. I had already listed the dates, and the record says so.
3. **Tube delay.** The claims file makes 0.9 ms the main result but forbids a second correction, and the dataset is already corrected by 0.8 ms. I applied 0.9 ms once to the raw triggers.
4. **`measured` with several readings.** It is unclear what to record when only a later reading matches, or when the first reading has more values than expected. I recorded the matching reading, or the single pooled value, and said so.
5. **File ids in the header.** The OpenNeuro guide wants the `id` of every file read, which is about 2,000 here. A cell prints those of the recordings and top-level files, plus one digest over all files.
6. **R-only methods.** The protocol does not say whether an R method may be rewritten in Python. I rewrote the lme4/lmerTest tests and checked them against ordinary tests on balanced data.
7. **Severity of a suspicion that cannot be settled.** The protocol gives only an upper limit. I rated the identical audiograms minor.

## 4. Runtime and failures

- **Runtime:** the notebook takes 4.4 min and streams 16 GB. The work finished at 06:44 UTC, well inside the limit.
- **Fixed during development:**
  - Loading pulse times first took 8 min and now takes about 30 s.
  - Trigger decoding failed on click trials.
  - A mixed-model fit hit a singular matrix.
- **Not verified:** I did not verify my own work. The handover package is in `executed/polonenko-2025/handover/`.
- **For the commit:** `git status` lists untracked sandbox placeholders such as `.bashrc` and `.mcp.json`. The workflow should stage only `claims/polonenko-2025.yaml`, `attempts/polonenko-2025-01.yaml` and `entries/polonenko-2025/`.
