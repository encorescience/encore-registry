The blind attempt on `chang-2023` is finished: all 49 claims were tested, with 40 reproduced, 8 partially reproduced, 1 not reproduced and none blocked. The final check has 0 errors, and the handover package is in `executed/chang-2023/handover`. I came across no earlier attempt's results. Nothing was committed, and I did not verify my own work.

A failure to reproduce here may be a failure of this attempt, not of the paper.

## 1. Outcomes

**(s)** means the five seeds do not all give the same outcome; the one shown is for the claim's own seed.

| Claim | Outcome |
|---|---|
| fig1d-trial-outcomes | reproduced |
| fig1d-performance-equal | reproduced (p = 0.561, paper 0.56) |
| fig1-lick-onsets-after-stimulus | reproduced |
| fig1g-alm-gating | **partially**: a small response to light in ALM from 90 ms |
| fig1s1k-amm-visual | reproduced |
| fig1s2b-rates-span-orders | reproduced |
| fig1h-thit-tcr-discriminability | **partially** (s): MM 37.1% against 32.9 ± 3.3; three other seeds reproduce |
| fig1h-enhanced-when-relevant | reproduced |
| disc-thit-tfa-similar | reproduced (s) |
| disc-no-lick-mostly-cr | reproduced |
| disc-wrong-port-rare | reproduced |
| fig2b-both-preferences | reproduced |
| fig2c-rule-discriminability | reproduced (s) |
| fig2d-no-stimulus-discriminability-before | reproduced (s) |
| fig2e-stimulus-discriminability-after | **partially** (s): MM 17.9% against 15 ± 1.5 |
| fig2f-prestim-predicts-touch-response | reproduced |
| fig3b-lda-rule-decoding | reproduced |
| fig3s1a-svm-rule-decoding | reproduced |
| fig3s1b-random-forest-rule-decoding | **partially** (s): ALM 0.626, lower limit 0.63; the other four seeds reproduce |
| fig3c-motor-rule-decoding-robust | reproduced |
| fig3c-sensory-rule-decoding-limited | reproduced |
| fig3e-stimulus-decoding-after | reproduced |
| fig3d-no-stimulus-decoding-before | reproduced |
| fig4c-prestim-distance-predicts-poststim | **partially**: p = 0.009, paper < 0.001 |
| fig4e-subspace-overlap-lower | **partially**: significant in all areas, values outside tolerance |
| fig4f-overlap-pre-post-correlated | reproduced |
| fig4s1e-stimulus-cd-aligned | **partially**: S1 and S2, not MM |
| fig4s1e-stimulus-cd-alm-not-aligned | reproduced |
| fig4s1f-choice-cd-not-aligned | reproduced |
| fig4s1h-choice-cd-lick-direction | reproduced |
| fig5a-lick-switch | reproduced |
| fig5b-first-hit-near-cue | reproduced |
| fig5d-motor-touch-to-light | reproduced (s) |
| fig5e-motor-light-to-touch | **partially**: the ALM interval includes 0 |
| fig5s1-sensory-no-trend | reproduced |
| fig6c-motor-prestim-tactile | reproduced |
| fig6c-sensory-sham-amm-prestim-tactile | reproduced |
| fig6s1b-prestim-hit-rate | **not reproduced** (s): the ALM interval ends at 0.005; the other four seeds and 10,000 bootstraps reproduce |
| fig6d-poststim-tactile | reproduced |
| fig6s2g-prestim-visual | reproduced |
| fig6s2h-poststim-visual | reproduced |
| fig6s2gh-sensory-visual-unaffected | reproduced |
| fig6-ppc-sensitivity | reproduced (s) |
| fig6s12-ppc-hit-and-fa | reproduced (s) |
| fig6f-simple-task-prestim-unaffected | reproduced |
| fig6g-simple-task-poststim | reproduced |
| fig6fg-simple-task-amm-ppc-unaffected | reproduced |
| fig6i-lick-production-cross-modal | reproduced |
| fig6j-lick-production-simple-task | reproduced |

## 2. Findings, assumptions and questions

**Dataset.** Mouse, session and neuron counts match the paper exactly.
- **Major:**
  - Trials the paper removed are missing from the files without any note, and the original trial numbers are absent.
  - `trialType` labels the simple task's NoGo trials as visual stimuli. In the cross-modal task, 369 trials carry the label used for trials with light but have no laser time.
- **Minor:**
  - Few trial columns are described, and every electrode location is "unknown".
  - 12 of 845 units exceed the paper's limit on interval violations, and some spike times are duplicated.
  - YT080_190503 has its 31 short laser-only trials aligned to laser onset, not offset; I realigned them.
  - `start_time` equals stimulus onset in all 130 behavior files.

**Assumptions.** No outcome is marked `assumed`. Where the paper is silent I used its code or a standard choice, and showed the variants. Two of these matter:
- **Trial numbers (Figure 5b):** estimated from gaps in time, and shown beside the authors' own numbers from Zenodo.
- **Centering (Figure 4f):** not centered, as in the code. A centered PCA would make this claim partially reproduced.

**Questions for the paper's authors:**
- Figure 5d and 5e: was the fraction of trials or the posterior probability ranked? The printed values match the posterior, which would reproduce 5e.
- Figure 4c: was the constant 5 used in the normalization? Without it, p < 0.001.
- Figure 6i: which laser trains? The printed intervals match the long ones, not the short ones the legend describes.
- Figure 4e: was the data centered, and which random split is shown?
- MM coding dimensions: which sessions were used, and how were trials shuffled?
- Figure 6: can they confirm several printed intervals that no variant gives, such as the ALM hit-rate bound of -0.07 (here -0.004)?
- They are also asked about the 97% of lick onsets, the 88 and 91 "switches" (these equal all blocks), the test behind "no visual activity in ALM", the bootstrap settings and the decoder details.

**Questions for a reader:** none, so there is no `questions/chang-2023.yaml`.

## 3. Protocol points

1. **One seed, several areas.** The protocol does not say whether each area counts as another generator. I started every area from the claim's seed.
2. **Borderline intervals.** The own-seed rule makes `fig6s1b` "not reproduced" although four of five seeds reproduce it. I applied the rule and explained this in the notes and README.
3. **Gap in a criterion.** `fig6s1b` does not say what applies when only one of MM and ALM is significant. I read it as not reproduced.
4. **Shared results.** Claims that use another claim's neurons have no seed rule. I used the parent claim's seed and said so.
5. **Authors' processed data.** The Zenodo deposit (10.5281/zenodo.11176244) is not in `papers/datasets/chang-2023.yaml`. I listed it under `inputs`; it probably belongs in that file.
6. **No downloads to disk.** The MATLAB reader needs a file, so 5 MB of Zenodo data pass through a temporary one. The NWB files are only streamed.
7. **Clock check.** It has no rule for recordings with very few units. For YT085_200322 (AMM, 2 units) I could not establish the shared clock, and the record says so.
8. **Attempt number.** I used `-02` as you asked, although no `-01` record is in the checkout.

## 4. Runtime and failures

- **Full clean run:** about 12 minutes (139, 524 and 43 s per notebook), all passing. Printed results match my development runs.
- **Session time:** 19:16 to 20:17 UTC, well inside the limit.
- **Failures, all fixed before the final run:**
  - a compiler error in the helper
  - the Zenodo reader rejecting in-memory data
  - two verdict lines that counted booleans wrongly
  - a malformed first version of the attempt record
- **Leftover folder:** the sandbox left an empty `.claude` folder in `entries/chang-2023/`. I did not touch it, and it should not be committed.
