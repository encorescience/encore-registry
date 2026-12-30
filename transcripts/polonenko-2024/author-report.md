The attempt is finished. Of the 23 claims, 17 are reproduced, 4 partially reproduced and 2 blocked. The clean run passed, `entry.py check` reports 0 errors, and the handover is built. Nothing is committed. The record is `attempts/polonenko-2024-01.yaml` and the entry is `entries/polonenko-2024/`.

## 1. Outcomes

"Order" below means the order in which the EEG is filtered: the Methods and the paper's code differ (section 2). Outcomes follow the Methods.

| Claim | Outcome | Main result (paper in brackets) |
|---|---|---|
| fig1b-natural-ratio | reproduced | 1.79 (1.80) |
| fig1b-natural-male-earlier | reproduced | 0.46 ms earlier |
| fig1b-ratio-as-in-previous-work | blocked, `dataset_missing` | 2021 recordings are on Dryad and need an account token |
| fig3a-correlation-male-female | reproduced | 0.94, 0.92, 0.88 (0.89, 0.89, 0.80) |
| fig3a-correlation-split-half | partially reproduced | test pattern holds; 183 Hz median 0.94 (0.83) |
| matched-f0-reduces-talker-difference | reproduced | 67 to 95% of the amplitude difference removed |
| fig3b-male-larger | reproduced | 12.0 nV (16.3 ± 5.1) |
| fig3b-male-earlier | reproduced | -0.145 ms (-0.17 ± 0.03) |
| fig3b-talker-difference-largest-at-150 | reproduced | 3, 21, 13 nV |
| fig3b-amplitude-falls-with-f0 | reproduced | p < 0.001 |
| fig3b-latency-rises-with-f0 | reproduced | p < 0.001 |
| fig3b-narrator-slopes-similar | reproduced | p = 0.41 and 0.14 |
| fig3b-female-smallest-latest | reproduced | at all three rates |
| fig3b-clicks-larger | reproduced | 36.9 nV (35.1) |
| fig3b-clicks-earlier | partially reproduced | -0.42 ms (-0.35 ± 0.03) |
| fig3b-click-slopes-similar | partially reproduced | amplitude slope matches, latency slope does not |
| fig3a-clicks-distinct-early-waves | partially reproduced, on an assumption | only the first early wave is larger for clicks |
| click-speech-gap-smaller-than-before | blocked, `data_missing` | neither cited study gives comparable click and speech amplitudes |
| fig2-isi-distributions | reproduced | two of six speech conditions at 9.9% against a 10% limit |
| fig4-model-speech-f0-trend | reproduced | amplitude falls and latency rises for both narrators |
| fig4-model-clicks-larger-earlier | reproduced | by at least 57 nV and 0.3 ms |
| fig4-model-click-latency-flat | reproduced | 7.0, 7.0, 6.9 ms |
| fig4-model-no-talker-difference | reproduced | mean 2.1 nV, against 12.0 measured |

## 2. Findings, assumptions and questions

**The paper**
- **Filter order:** the published correlation tests come from the code's order, not the one in the Methods. The code's order gives the paper's W = 10, 28 and 44 exactly. Under it, fig3a-correlation-split-half would be reproduced.
- **Exchanged labels:** the labels in the code's print loop are swapped, but the values printed in the paper are the right way round.
- **Printed numbers:** p < 0.001 for the amplitude slope difference does not fit 0.32 ± 0.21, which gives p = 0.13. The split-half median printed as 0.83 comes out as 0.86.
- **Model code:** the deposited `create_model.py` cannot produce the modeled speech ABRs.

**The dataset**
- It has all the measured data the paper needs, and triggers, trial tables and pulse times agree. Snapshots 1.0.2 (cited by the paper) and 1.0.4 hold the same data.
- There are five minor problems:
  - The amount of the tubing correction is not documented (0.8 ms in the files, 0.9 in the paper).
  - Click trains differ between the ears, and two of the three rates are 1 click per s below the stated rate.
  - The stored nerve-model output has no description.
  - One trial of sub-02 has unmarked amplifier saturation.
  - The metadata has a wrong-looking reference electrode (FCz, where the paper says Fz) and two wrong file names.

**Assumption:** for the early waves, I let the reading nearest the Discussion's wording decide, and counted one larger wave out of two as partial.

**Questions for the paper's authors**
- Can the wave V peaks picked by eye be shared, and which latency windows were used for waves I, III and V?
- By what measure are waves I and III "more distinct" for clicks?

I asked a reader no questions. The paper should also be listed on DRYAD:12jm63xwd, the 2021 recordings.

## 3. Protocol points

1. **Methods against code:** the protocol does not say what to do when the data show that the published numbers came from the code. I kept the Methods as the main result and reported both.
2. **Public data behind a login:** no block reason fits exactly. I used `dataset_missing` and listed the Dryad dataset.
3. **Criteria without a "partial" rule:** the early-waves criterion does not say what a part-match is. I used the general definition and marked the outcome as assumed.
4. **Stored intermediate data:** the protocol does not cover replacing a model run with output already in the dataset. I used the stored nerve-model output, since the later stages are linear, and recorded it as a deviation.
5. **Checker false positive:** the local-path check flagged the text `trial's:\n` as a Windows path. I reworded the label.
6. **Notebook reference:** the checker requires `notebook` and `output` on every tested outcome, which the protocol's field list does not mention. I added them.

## 4. Runtime and failures

- The notebook ran in 253 s, streaming about 20 GB, with no failed cells. No random numbers are used.
- The Python nerve-model package (`cochlea`) did not install in my one attempt. It was not needed, but it means the stored nerve-model output was not checked against a fresh run.
- The mixed models were computed in closed form in place of R's lme4, and match statsmodels.
