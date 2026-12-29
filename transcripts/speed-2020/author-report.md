The attempt on speed-2020 is finished. Of 50 claims, 17 are reproduced, 4 partially reproduced, 7 not reproduced and 22 blocked. The entry passes its checks and runs from a clean environment. The handover package is built, and I have not verified my own work.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2ab-pupil-area-stable | reproduced | 0.029 to 0.042, p = 0.32 |
| fig2c-pupil-position-stable | reproduced | 1.58 to 0.14 degrees |
| fig3b-lfp-probe-response-outside-rf | reproduced | −8%, p = 0.61 |
| fig3c-fs-probe-response-inside-rf | reproduced* | +1.26 spikes/s |
| fig3d-rs-probe-response-inside-rf | reproduced* | +0.22 spikes/s |
| fig3e-fs-early-and-late | reproduced* | all four means within tolerance |
| fig3f-rs-early-and-late | reproduced* | all four within tolerance, one by only 0.002 |
| fig3ef-late-greater-than-early | reproduced* | both cell types, p ≤ 2e-4 |
| fig4-arousal-does-not-explain-enhancement | reproduced* | the peak measure would not reproduce it |
| text-noise-correlations-reduced, fig5a, fig5b, fig5c | reproduced (4) | means match, and p matches where a value is printed |
| fig6b-l56-low-frequency-power | reproduced | MI −0.12, p = 0.007 |
| text-l23-low-frequency-power | reproduced | MI −0.09, p = 0.52 |
| fig7c-vm-depolarization | reproduced* | 4.94 and 2.33 mV |
| fig7d-vm-transient-percent | reproduced* | +108% |
| text-criterion-decreases | partial* | 0.62 to 0.49 (paper 0.37 to 0.22) |
| text-fs-enhanced-more-than-rs | partial | 27% and 11% (paper 32% and 13%) |
| fig7d-vm-sd-increases | partial* | 2.30 and 1.82 mV (paper 2.5 and 2.1) |
| fig7d-lfp-modulated-more-than-spiking | partial* | 66%, 27% and 11% |
| fig1f-hit-miss-false-alarm-rates | not reproduced | +7%, −19%, +25% |
| fig1f-dprime-improves | not reproduced | 1.90 to 1.87 |
| fig1gj-l4-lfp-response-increases | not reproduced | +19% by session, sign test p = 0.36 |
| fig3b-lfp-probe-response-inside-rf | not reproduced* | +29%, p = 0.13 |
| fig3cd-no-change-outside-rf | not reproduced* | small but significant falls |
| fig6b-l4-low-frequency-power | not reproduced | MI −0.07 as printed, but p = 0.080 |
| fig7d-lfp-inside-vs-outside | not reproduced* | 0.17 and 0.21 mV, p = 0.17 |
| text-gamma-not-modulated-across-trials, text-gamma-larger-inside-rf | blocked | methods underspecified |
| 20 others (listed in the entry's README) | blocked | data missing |

## 2. The dataset, assumptions and questions

**Problems in the dataset**
- **Missing content:** it holds processed arrays for only parts of the main figures. Contrast, reaction time, inactivation, blank-trial, spike-width and out-of-task data are absent.
- **Behaviour counts:** they do not give Fig. 1f, even with the authors' own script.
- **Membrane potential:** two of the five neurons have no data for detection outside the RF.
- **LFP sessions:** three pairs of sessions share the same trials, and two sessions are empty.
- **Unidentified rows:** the spike array rows are not neurons, and the noise correlation rows are not pairs.

**Problems in the paper**
- The L2/3 p = 0.70 matches a one-sided sign test, not the signed-rank test the paper names.
- The 2.2 mV transient is a maximum in the script. The mean over that window is 0.50 mV.

**Assumptions**
- **LFP peak window:** 0 to 0.15 s. Fig. 3b inside the RF would be reproduced in 12 of the 49 other windows tried.
- **LFP measure for Fig. 4 and the LFP against spiking comparison:** the mean from 0.075 to 0.15 s.
- **Spike tests:** the sample is the array rows.
- **Criterion and membrane potential:** the scripts' own samples and measures.

**Questions for the paper's authors** (recorded as findings)
- Which LFP window and measure were used?
- What is one row of the spike arrays?
- What are the gamma band, layer and dB reference?
- How were the behavioural rates and samples defined?
- What are the membrane potential baseline and measure, and why do two neurons lack data?

I asked a reader nothing.

## 3. Protocol points

1. **Blocked dependencies:** a claim that depends on a blocked claim must be blocked, even when its criterion can be run. I blocked `text-lfp-same-time-constant` and showed the fits for information.
2. **Continuous choices:** "run every reading" does not say what to do with something like a peak window. I adopted the paper's only bound for "early" and showed a 49-window sweep.
3. **Conflicting rules:** step 3 accepts a match under any reading, while step 1.6 asks for the best-supported one. I used step 1.6 for method details.
4. **Matching value, failed test:** the protocol does not cover this case (L4 power). The claims file's rule gives "not reproduced", which I followed.
5. **Deposited code:** the protocol covers code the paper links, not code inside the dataset. I followed the claims file and let that code choose among readings.
6. **Invalid samples:** nothing covers paper tests run on resampled averages. I ran them as written and flagged the p-values.
7. **Finding kinds:** none fits "the file does not reproduce its own figure". I used `other`, about the data.
8. **Supplement:** it was not under `paper/`. I read it and Figures 1, 3 and 7 from the PMC open-access bucket, in a temporary folder outside the repository.

## 4. Runtime and failures

The notebook runs in 20 s, and the whole attempt took about 30 minutes. No final run failed, and no claim was blocked for time or size.

`git status` also lists untracked items I did not create: dotfiles such as `.bashrc` and `.mcp.json`, and `scripts`. The dotfiles look like sandbox placeholders. The workflow should commit only `entries/speed-2020/` and `attempts/speed-2020-01.yaml`.
