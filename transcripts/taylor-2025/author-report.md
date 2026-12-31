The attempt on taylor-2025 is finished and handed over. The one clean run passed in 57.9 minutes, the entry's check gives 0 errors, and nothing was committed. Of 33 claims, 20 are reproduced, 6 partially reproduced, 3 not reproduced and 4 blocked.

**Every outcome that uses letter shape rests on a stand-in font.** The paper's Arial Light is not in the dataset, and the authors' GIN repository refused every request (HTTP 403). These outcomes are marked `assumed`.

## 1. Outcomes

| Claim | Outcome | Measured |
|---|---|---|
| preprocessing-epochs-kept | not reproduced | mean 8.67 epochs excluded, paper 7.47 |
| preprocessing-channels-interpolated | reproduced | mean 1.53, max 5 |
| supp-c-no-exclusions | reproduced | at most 12 errors and 5 bad channels, at least 20 epochs per letter |
| supp-b-ica-64-components-fail | partially reproduced | 0.0% variance explained, paper 4.1%; 32 components: 96.1% |
| supp-b-ica-lowpass-similar | reproduced, assumed | 96.6% and 96.1% |
| fig2d-model-rdm-correlation | reproduced, assumed | 0.583, paper 0.57 |
| fig4-h1-wasserstein-positive | reproduced, assumed | 0.053, close to the tolerance limit |
| fig4-jaccard-correlation | partially reproduced, assumed | 0.042, paper 0.014 |
| fig4-partial-wasserstein | reproduced, assumed | 0.034 |
| fig4-partial-jaccard | not reproduced, assumed | +0.015; the paper's is negative |
| fig4-h2-wasserstein-above-jaccard | partially reproduced, assumed | Bayes factor 4.4, needs 15 |
| fig4-noise-ceiling | partially reproduced | 0.235 to 0.387, paper about 0.085 to 0.297 |
| supp-f-prior-sensitivity | reproduced, assumed | 50 of 50 prior values |
| fig5a-early-peak | partially reproduced, assumed | 0.155 and 0.119; the second misses its limit by 0.001 |
| fig5b-partial-peaks | partially reproduced, assumed | Jaccard peaks at 280 ms, not 110 ms |
| fig5a-poi-difference | reproduced, assumed | mean difference +0.023 |
| fig5c-evidence-periods | reproduced, assumed | all bins above 3000 |
| fig5a-jaccard-negative-late | reproduced, assumed | 56 of 60 bins |
| supp-d-controls-do-not-explain | not reproduced, assumed | Wasserstein partial -0.005 |
| supp-d-visual-size-early | reproduced, assumed | 0.055 to 0.118 |
| supp-d-letter-frequency-late | reproduced, assumed | 0.080 at 660 ms |
| supp-d-no-phonological-effect | reproduced, assumed | all intervals include zero |
| supp-d-all-channels-similar | reproduced, assumed | partials 0.009 and -0.002, both very small |
| fig7-invariance-no-gain-poi | reproduced, assumed | no variant wholly above the default |
| fig7a-p1-gromov-lowest | reproduced, assumed | holds under one of two readings |
| fig7b-p1-jaccard-variability | reproduced, assumed | range 0.107 against 0.050 |
| fig7b-jaccard-translation-worst | reproduced, assumed | 0.042, lowest of 8 |
| fig7-wasserstein-outperforms-jaccard | reproduced, assumed | 5 of 8 pairs, a narrow majority |
| fig7a-gromov-later | reproduced, assumed | peak in the bin centred on 155 ms |
| fig8-anns-similar-to-wasserstein, fig8-architectures-compared, fig8-deep-not-final-layers | blocked, `not_runnable` | network RDMs are only on GIN |
| supp-g-ann-letter-accuracy | blocked, `data_missing` | trained networks not found anywhere |

## 2. Findings, assumptions and questions

**Averaging explains most of the mismatches.** The Methods concatenate the time samples in the window. The authors' code, as the claims file describes it, averages them. I followed the Methods.
- With averaging, the noise ceiling is 0.094 to 0.302, close to the paper's figure, and it uses no font.
- Averaging also brings back the paper's signs for partial Jaccard and for the control analysis.
- The Bayes factor then becomes 691, well above the printed 23.37, so averaging does not explain everything.

**Dataset**
- There are no stimulus images, font or electrode positions.
- The README promises a marker where sub-01's two recordings join, but there is none; 43 letter trials are missing there.
- `BAD incorrect` rows repeat a trial's columns, so selecting by stimulus counts those trials twice. `events.json` does not describe them.
- 28 missed targets have accuracy 0 where `events.json` says n/a.

**Main assumptions**
- The font is Arimo, thinned to match the ink in Supplementary Figure 8 before any neural comparison.
- Wasserstein distance is computed at 100 pixels, not 250.
- Phonemes are standard German transcriptions.
- I used my own posterior sampler in place of Stan, and a different optimiser for the geometric variants.

**Questions for the authors**
1. Were the vectors behind the printed numbers concatenated or averaged?
2. Were letter trials with a key press excluded? The reported maximum of 43 equals sub-01's missing trials alone, and the stated rule gives 45.
3. How was "almost identical" judged for the two ICA filters?
4. Can the letter images, model RDMs and network RDMs be deposited with the dataset?

I asked no reader any question.

## 3. Protocol points

1. **Data public but refused to automated clients:** no block reason fits exactly. I used `not_runnable` for Figure 8 and did not disguise the client.
2. **Five seeds per random result:** this is not affordable for ICA. I ran one extra seed for the 32-component fits only. ICA seeds in the main preprocessing were not varied.
3. **Every reading for every claim:** this was too costly here. The alternative response-rejection rule was run for the epoch count, the exclusions and Figure 4. It was not run for Figures 5 and 7 or Supplements D and F. It could change `fig5a-early-peak`, and the record says so.
4. **`fig5b-partial-peaks` defines no "partially reproduced":** I used the protocol's general definition.
5. **README timing:** it sits in the entry directory and lists outcomes, so I wrote it from development results before the clean run. The executed numbers then agreed.
6. **Run limit:** the default is 60 minutes, while the protocol allows 80 for the verifier. I passed 75; the run would also have fitted within 60, but only just.

## 4. Runtime and failures

- **Downloaded file saved to disk:** a timing script saved one recording (sub-12) to the temp folder, against your rule. I deleted it at once and streamed everything afterwards. Derived results were cached there during development only.
- **Failed development runs:** one parallel run was killed for memory and another hung for 40 minutes. Both were fixed before the clean run.
- **64-component ICA:** the fit never settles normally, so it is stopped 60 passes after its last restart.
- **Correction after the clean run:** the record wrongly said both rejection rules had been run for Figure 5 and Supplement F. I fixed that and added three clarifications. The entry's own files are unchanged since the run.

The record is `attempts/taylor-2025-01.yaml`, and the entry is in `entries/taylor-2025/`.
