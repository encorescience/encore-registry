I tested all 22 claims in Holtze et al. (2022): 20 reproduced, 1 partially reproduced, 1 not reproduced, none blocked. The final clean run passed in 41.7 minutes with the same results as the run before it. `entry.py check` gives 0 errors and the handover is built. I have not verified my own work, and nothing is committed or pushed.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| fig2a-decoding-above-chance | reproduced | 72.41% (72.13), chance 64.1% |
| fig2a-asr-no-effect | reproduced | 71.20 and 72.41%, p = 0.43 (71.3 and 72.13, p = 0.4) |
| fig2b-group-hyperparameters | partially reproduced, assumed | 95 to 140 ms, lambda 10^-3 (10^-2) |
| figs1-asr-power-change | reproduced | 73.03 and 5.67% (73.41 and 6.12) |
| fig2c-individual-hyperparameters-better | reproduced | 82.87% (82.59) |
| fig2d-nested-cv-group-better | reproduced | 69.14 against 66.09%, Z = -2.80 (-3.88) |
| fig3a-isc-same-higher | reproduced | t = 7.70 (8.24) |
| fig3a-isc-same-higher-33-of-36 | reproduced | 32 (33) |
| fig3c-components-1-2-higher | reproduced | t = 7.78 and 5.22 (7.93 and 6.2) |
| fig3c-component-3-no-difference | reproduced | p = 0.070 (0.14) |
| fig3c-components-above-chance | reproduced | components 1 and 2 only |
| fig3b-classify-left | reproduced | 92.26% (97.83) |
| fig3b-classify-right | reproduced | 78.64% (80.05) |
| figs2-patterns-similar | reproduced, assumed | judged by eye |
| disc-isc-less-above-chance-than-cap | reproduced, with inputs | 89% of participants against 100% for cap EEG |
| fig4b-entropy-decreases | reproduced | rho = -0.826 (-0.81) |
| figs3-entropy-individual | reproduced | 13 down, 3 up, 20 unchanged (figure 12, 3, 21; text 12, 5, 19) |
| fig4c-alpha-increases | reproduced | rho = 0.818 (0.82) |
| fig5-gain-isc-correlate | **not reproduced** | rho = 0.077, one-sided p = 0.33 (0.3, p = 0.04) |
| figs4a-gain-entropy-none | reproduced | rho = -0.305, p = 0.070 (-0.22, p = 0.19) |
| results-gain-entropy-none-within | reproduced, assumed | 0 of 36 participants |
| figs4b-isc-entropy-none | reproduced | rho = 0.051 (0.06) |

- **Lambda (fig2b):** the paper's pair is one segment of 1080 below the best pair here.
- **Figure 5:** the correlation depends on small processing choices. One of the 16 versions I ran is significant (0.327, one-sided p = 0.026). With 36 participants, a true 0.3 is compatible with the value found here.
- **Component 3:** the absence is fragile. A 512 MB memory setting for the artifact correction (ASR) gives p = 0.021.
- **Random seeds:** no outcome changes over the five seeds.

## 2. Dataset, assumptions and questions

**Dataset**
- It does not say whether the 54 and 70 ms delays in the Methods are already corrected (rated major).
- The audio files were removed in snapshot 1.0.2, and the envelope files that remain are not described (minor).
- Four recordings have block markers sitting on their last sample. No selected block is affected (minor).
- `Calib_End` has no description, event durations are in samples, and BIDSVersion is "v5.2" (minor).

**Assumptions**
- The archived markers are already corrected for the delay. The brain response to the beeps comes about 105 ms after them in both studies, which supports this. Without it, fig2b and results-gain-entropy-none-within would not reproduce.
- "Did not differ strongly" for the spatial patterns means agreement by eye.

**Questions for the paper's authors**
1. Are the archived recordings or markers already corrected for the delay?
2. Which build and memory setting of clean_rawdata produced the results?
3. How were the spatial patterns compared?
4. Which three participants and channels were flagged as artifactual? My draws flag five to nine participants.

The record also lists three inconsistencies within the paper, four mismatches between its Methods and its code, and the one-sided test in Figure 5 that the text does not mention.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Rewritten software:** it does not say how to show that a rewritten toolbox is faithful. I compared the ASR and mTRF ports with the original code in Octave on one participant's data. They agreed to rounding error. The notebook says this comparison is not run there. MATLAB's `pmtm` could not be compared.
2. **Software settings as open details:** it does not say whether a tool's default, such as ASR memory, counts as a reading that can decide an outcome. I used the default of the version the paper names and showed the others as variants.
3. **Absence claims with open methods:** absence is "judged on the paper's test alone", but step 1.6 asks for every reading. For the within-participant claim the readings disagree, so I marked it `assumed`.
4. **Random draws shared by several claims:** seeds are per claim, but the entropy claims share one set of flagged channels. I used the seed of fig4b-entropy-decreases for all of them.
5. **Counts from different sample sizes:** the cap EEG claim compares counts from 41 and 36 participants. I compared shares.
6. **Bold text:** the example entry uses bold labels, which your instructions exclude. I kept bold for the Result openers only.
7. **Text edits force a full re-run:** any markdown change re-executes the notebook, so conclusions written after the first run cost another 42 minutes.

## 4. Runtime and failures

- The notebook takes about 42 minutes on four CPUs, 28 of them for the nested cross-validation. That is within the 60-minute limit but well over the ten-minute aim.
- I ran it in full twice, and both runs passed. All work finished at 13:52 UTC and nothing is left running.
- One Europe PMC request failed with a 503 during preparation and worked on retry.

The files are `entries/holtze-2022/`, `attempts/holtze-2022-01.yaml` and `executed/holtze-2022/handover/`.
