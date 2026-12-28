`claims/schwab-2020.yaml` is brought up to the current protocol and passes the quote checker with 0 problems. I did not commit it. A second reader still has to check it.

## Text and code read
- **Paper:** the version of record (PMC7584254), with main text, Methods, Tables 1 to 3 and the legends of S1 to S14. The one supplement file is the response to reviewers. There was no PDF, so I saw no figure images.
- **Code:** the authors' MATLAB scripts, from the Zenodo mirror of the Dryad deposit (record 4000719).
- **Data:** I opened no data files. I did see the deposit's file names and sizes. The old file's opening comment also reported parts of an earlier check of 000947. Both are disclosed in the new opening comment.

## Claims

| | Number of claims |
|---|---|
| Total (46 findings, 1 link check) | 47 |
| With a quote | 47 |
| With statistics | 30 |
| With expected values | 27 |
| With a criterion | 47 |
| Resting on both datasets | 37 |
| Resting on `000947` only | 6 |
| Resting on `dryad-0cfxpnvxm` only | 4 |

## What changed
- **Coverage:** all 21 old ids are kept and 26 claims are new. They cover S5 to S9 and S12, direction effects, cross-correlation fractions and sensitivity, noise-correlation fractions, burst and pause details, error rates and trial counts.
- **Split claims:** in `fig4-ccf-rare` and `fig4-noise-corr-rare`, the fractions of significant pairs and the sign balance are now separate claims.
- **Unit selection:** the old rule was written after seeing the data. The paper's own unit list and the Methods' minima replace it.
- **EMG and simulation claims:** these now rest on the Dryad dataset instead of `elsewhere`.
- **Two datasets:** I added a rule that is mine, not the paper's. The outcome comes from recomputing on `000947`, with the Dryad values reported beside it.
- **Criteria changed on the paper's or code's evidence:**
  - The noise-correlation test now uses signed values.
  - The burst surrogates no longer use an invented 2 to 20 s offset.
  - The gating claim also tests the 4.4% of comparisons that fit gating, because the 96% figure could hardly fail.

## Details the paper leaves open
Each criterion names its readings:
- **Trials and detection:** whether outliers and the median cue time are taken per file or per direction.
- **Recording duration:** the length of the recording, or the span of the unit's spikes.
- **Spike width:** mean waveform or single spikes, and which maximum.
- **Hold-period slopes:** the period fitted, and all slopes or only significant ones.
- **Reaction time and movement duration:** session mean or median.
- **EMG onset:** no method is given. The readings are the paper's two onset rules for neurons.
- **Response form across directions:** two polyphasic forms, or one.
- **S8 latency shift:** median of the paired differences, or difference of the medians.
- **Cross-correlations:** how spikes were jittered, the test against the 5% rate, and which pairs the sensitivity percentiles cover.
- **Noise correlations:** z > 3 or |z| > 3, and whether pairs or pair-and-target are counted.
- **Bursts and pauses:** how the surrogates were made, the logarithm in the surprise value, the 0 to 100 ms rule, and how durations are averaged.

## Where the paper disagrees with itself
- **VLa unit count:** 218 in the text, 185 in Table 1.
- **Responsive VLa units:** 94% in the text, 88.1% in Table 1.
- **Median onsets:** three of them differ between the Results and Table 1.
- **VLa resting rate:** the total (13.5) is below both animals' means.
- **Test statistics:** three do not fit their p-values.
- **Response-form consistency (71% and 78%):** the script counts one cell of this table from left reaches only, which may inflate both numbers. It is kept as a variant.

## Missing
- **Undeposited code:** none was deposited for cross-correlations, noise correlations, bursts and pauses, slope fits or EMG onsets.
- **`fig1-vla-localization`:** it needs stimulation-mapping recordings that neither dataset's description mentions, so it will probably be blocked.
