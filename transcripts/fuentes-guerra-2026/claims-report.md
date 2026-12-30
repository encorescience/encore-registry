I wrote `claims/fuentes-guerra-2026.yaml` with 12 claims. The quote checker reports 0 problems. Nothing is committed.

## Text read
- **Paper:** the PubMed Central full text (PMC13075773), with Methods, legends and Table 1. No PDF was supplied, so I read the figures through their legends only.
- **Supplement:** it was not under `paper/`. It is one figure in the paper's OSF project (e3gxj), which I read there.
- **Code:** I read the OSF analysis scripts and relevant parts of the task scripts. I did not open the behavioural data, the JASP files, the saved R workspace or the design and stimulus zips.

## Claims
| | Count |
|---|---|
| Claims | 12 |
| With a quote | 12 |
| With statistics | 8 |
| With expected values | 9 |
| With a criterion | 12 |

They cover reaction time, accuracy (test and Bayes factor), the drift diffusion model (selection and drift rate), animacy decoding (four claims), the searchlight map, and the early and late probe ERP clusters.

## Details left open, with the readings named
- **ICA components and rejected trials:** these were chosen by eye and no list is deposited. Readings: a rule-based selection aiming at the reported trial counts (main), or no trial rejection.
- **Decoding sampling rate:** 250 Hz from the Methods (main), or 128 Hz from the code.
- **Cluster test level:** 0.05 per direction (main), or 0.025.
- **Preprobe t tests:** on smoothed time courses (main) or unsmoothed ones. Smoothing can let probe-period signal into the 0 to 250 ms mean.
- **Left/right-cue decoding:** no code is deposited. The test window is 0 to 1000 ms (main), or to the end of the epoch at 1500 ms.
- **"Predominantly posterior":** the paper gives no measure or test. Readings: posterior mean against the rest, or the top five electrodes. The map window is 128 to 520 ms (main), or 128 to 504 ms from the Figure 3B legend.
- **"Intercept-only" null model for accuracy:** with (main) or without the participant random intercept.
- **DIC values:** taken from the last chain, or from all chains.

## Problems in the paper or its code
- **Model selection:** the paper picks the drift-only model because its DIC is "closest to zero". That is the highest DIC of the three; the usual lowest-DIC rule, which the code uses, picks the nondecision-time model. The claim is judged on the paper's rule, with the other shown beside it.
- **Searchlight:** the code applies a surface Laplacian and balances trials differently from the Methods. Both are recorded as variants.
- **Script errors:** the ERP group script marks only positive clusters, though the reported ones are negative. The final accuracy test runs on a reaction-time model. The text is followed in both cases.

## Missing from the paper
No claim was blocked. The gaps that matter most are the lists of removed components and rejected trials, and the code for the left/right-cue decoding and the preprobe t tests.
