**Checker:** `claims/pavlov-2020.yaml: 28 claims, 19 quotes, 23 statistical values, 0 problems`

I compared the claims with the text, the supplement tables (S1 to S4), the images of Figures S1 to S4 and the numbers embedded in Figure S5. Every recorded value matches the paper.

**The file is ready for an attempt (`ready: true`).** Each of the paper's main findings has a claim, and no claim comes from another source. I did not look at the dataset's data.

**Changes, by claim**
- `figs1-evoked-response-early-delay`:
  - The rule for counting spikes is not in the paper and could change the outcome. It was called a standard choice and is now named an assumption.
  - The ERP filter was not listed as open. The Methods give the 1 Hz high-pass only for the time-frequency analysis, and Figure S1 shows a slow drift such a filter would remove. The claim is now judged without it, with the filtered waveform shown too.
- `figs2-s4-roi-topography`:
  - I removed the "highest signed power" reading. For beta it would count the opposite of Figure S4 as agreement.
  - The rule comparing a region with the other channels is now named an assumption.
- `fig3-alpha-no-performance-effect`: the statement covered only the interaction with Task. The paper reports no significant interaction with Performance at all, so Load and Hemisphere were added.
- `tables4-reliability-eeg` and `tables4-reliability-accuracy`: the source now names Statistics paragraph 8 and the supplement's Reliability analysis section.

**What remains open (recorded under `checks`)**
- **Model coding:** the size of the effect codes and the scale of Load are not stated. The sign of Task is inferred from the Results, and for alpha only by analogy with theta and beta.
- **Alpha main effect of Performance:** the Results print p = 0.359 and Table S2 prints 0.395. The t value fits 0.395, and the outcome is the same either way.
- **Methods the paper does not specify:**
  - the pairwise test and its correction
  - the Bayes factor prior
  - the residual change score
  - the inputs to the alpha load regression
  - the items for Cronbach's alpha
- **Not claimed:** the alpha Hemisphere by Task interaction (p < 0.001) appears only in Table S2 and is never discussed.
- **Not checked:** the images of Figures 1 to 4 were not supplied. No expected value rests on them.
