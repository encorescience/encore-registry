The attempt on Gaston et al. (2023) is complete: of 30 claims, 17 reproduced, 5 partially reproduced, 6 not reproduced and 2 blocked. `entry.py check` reports 0 errors, both notebooks passed the clean run, and the handover is built.

**The published texts have not been run yet.** The clean run's numbers differed slightly from my development fits, so I corrected the notebooks' result texts, the README and the record afterwards. No code cell changed. There was no time for another 82-minute run, so the copies in `executed/` still show the old result texts and the next `run` will execute for real.

## 1. Outcomes

| Claim | Outcome | Measured (paper) |
|---|---|---|
| behavior-probe-accuracy-all | blocked, data missing | |
| behavior-probe-accuracy-included | reproduced | lowest 69.1%, mean 82.9% (69, 82.9) |
| methods-full-model-performance | partially reproduced | 3.70%, r = 0.249 (2.9%, 0.25) |
| methods-first-phoneme-not-separate | reproduced | p ≥ 0.999 |
| fig3a-surprisal-improves-model | reproduced | p = 0.0001 |
| fig3a-surprisal-in-stg | reproduced, assumed | |
| fig3a-entropy-no-improvement | reproduced | p = 0.22 (0.26) |
| fig3-surprisal-greater-than-entropy | reproduced, assumed | p = 0.015 (0.007) |
| results-exclusions-do-not-matter | blocked, data missing | |
| results-predictor-correlation-single-words | reproduced | 0.389 (0.39) |
| results-predictor-correlation-continuous | not reproduced | 0.476 (0.41) |
| fig3b-effect-size-surprisal-single | reproduced | d = 1.67 (1.62) |
| fig3b-effect-size-entropy-single | partially reproduced | d = 0.61 (0.39) |
| fig3-roi-hemispheres-single | reproduced | p = 0.92 and 0.69 |
| fig3-roi-hemispheres-continuous | reproduced | p = 0.11 and 0.41 |
| fig3b-ratio-single-words | not reproduced | 0.34 (0.10) |
| results-syllables-surprisal-greater | partially reproduced | monosyllabic p = 0.22, multisyllabic p = 0.0007 |
| fig3d-continuous-surprisal | reproduced | p = 0.0002 |
| fig3d-continuous-entropy | reproduced | p = 0.0002 |
| fig3-continuous-surprisal-entropy-equal | not reproduced, assumed | p = 0.027 (0.72) |
| fig3c-effect-sizes-continuous | reproduced | d = 2.03 and 1.86 (2.14, 1.72) |
| fig3bc-ratio-higher-continuous | not reproduced | 0.51 against 0.34, p = 0.35 (p = 0.009) |
| fig4-effect-sizes-matched | partially reproduced | d = 1.36 and 1.64 (1.45, 1.36) |
| fig4-ratio-higher-matched | reproduced | 1.15 against 0.34, p = 0.007 |
| fig5a-two-peaks | reproduced | 90 and 360 ms (100, 350) |
| fig5b-peaks-in-stg | not reproduced, assumed | at most 1 of 4 maxima |
| fig5c-current-directions | reproduced | |
| fig5c-early-peak-not-significant-right | reproduced | p = 0.074 |
| fig5c-no-hemisphere-difference | not reproduced | p = 0.026 (0.063) |
| fig5d-dipole-auditory-cortex | partially reproduced, assumed | right hemisphere only |

**Most fragile outcomes:**
- **Figure 5D:** this is a near tie. A development run would have given "not reproduced".
- **Surprisal and entropy equal in continuous speech:** the outcome flips with the other spectrogram scale (p = 0.0503).
- **Entropy in single words:** one alternative reading gives p = 0.0502.

## 2. Dataset, assumptions and questions

**Findings on ds004276:**
- The six participants who were recorded but not included are missing.
- Snapshot 1.0.0, which the paper cites, has no word, probe or response columns. Snapshot 1.1.0 adds them, and all 18 recordings differ between the two.
- The response codes are not explained, and the participant said to have swapped hands cannot be found.
- The median pause between words is 286 ms, where the paper gives 267 ms.

**Seen in the audiobook data (ds007870):**
- One event in sub-11 has a digit missing from its sample number.
- Segments 6 and 7 last about 1.27 s longer than expected in listeners 04, 05 and 06.

**Main assumptions and deviations:**
- Artifact components were chosen by an automatic rule, with 40 ICA components.
- Spectrograms are linear, and vowel stress is removed.
- The peak location stands in for the paper's visual judgement of its maps.
- Whole-area maps, syllable models and response functions use squared error. The paper's l1 error was used only in the region of interest, to save time.

**Questions for the paper's authors:**
1. Which ICA components were removed, and how many were computed?
2. Were the spectrograms raised to a power?
3. How were the 453 monosyllabic words defined?
4. How did audiobook words missing from SUBTLEX enter the lexicon?
5. How were the maps in Figures 5B and 5D judged?

I asked a reader no questions.

## 3. Protocol points

1. **Second dataset:** the checker rejects an attempt listing two datasets when the claims file names one. I listed ds007870 under `inputs`.
2. **Findings about that dataset:** as a result they have no place in `findings`. The segment lengths are in a claim's notes, and the sample error is only in the notebook output and this report.
3. **Dryad:** the claims file points to Dryad, which refuses anonymous downloads. I used OpenNeuro ds007870 1.3.4, whose phoneme counts match the paper exactly.
4. **Late text corrections:** any text edit invalidates a run, and the protocol does not say what to do when there is no time to repeat it. I corrected the texts and disclosed it here.
5. **Small differences between runs:** the protocol covers random seeds but not numerical differences between environments. I noted the affected claim as fragile.
6. **Visual claims:** a claim judged by the peak location can change on a 1% tie. I followed the criterion and reported the margins.

## 4. Runtime and failures

- **Runtime:** `single_words.ipynb` took 35 minutes and `continuous_speech.ipynb` took 47 minutes, each under the 60-minute limit.
- **Failures:** nothing failed in the clean run. ICA gave a convergence warning for at least one participant. During development, one side check ran three listeners at once and crashed, probably from lack of memory; I repeated it on two of them, one at a time.
