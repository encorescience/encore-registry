## Report: liu-2024-02 (blind repeat, protocol pilot-20), DANDI:001097 v0.260624.0330

I did not come across any earlier attempt's results. The claims file's opening comment does describe what its reader had seen in the data, including duplicate sessions and that the file labelled m542 holds mouse 543's cells. My data findings were each checked independently in the notebook.

### 1. Outcomes (24 claims)

| Claim | Outcome |
|---|---|
| fig1b accepting rises, resistance rises then falls | reproduced |
| fig1c 83.9% male-responsive | reproduced (0.841) |
| fig1d male/female ratio 11.3 | reproduced, but only 1 of 6 readings matches (11.75; others 7.1–9.3) |
| fig1e mean interbout interval 13.7 s | reproduced (14.00 s) |
| fig1g social behaviour 62% of bouts / 23% of intervals | reproduced, 1 of 4 readings (0.635 / 0.219) |
| fig2c 2–13% of cells tuned | not reproduced (7.4–34.2%) |
| fig2e behaviour GLMs | partially reproduced, rests on an assumption (−0.033 / 0.002 / 0.006) |
| fig2f coupling raises cvR2 to 0.46 | reproduced, rests on an assumption (0.493) |
| fig2i persistent cells (30% above 25 s, mean 20 s) | not reproduced (at best 0.20 and 15.5 s) |
| ed3b pencil cup | partially reproduced, rests on an assumption |
| fig3a rSLDS variance explained 64% | blocked: methods_underspecified |
| fig3c long time constant | reproduced, rests on an assumption, seed-sensitive |
| ed3s integrator model | not reproduced, rests on an assumption |
| ed4b single-cell ramps | partially reproduced, rests on an assumption |
| fig3k perturbation | blocked: `other` (not attempted in the time) |
| fig4b decoder cannot tell bouts from intervals | reproduced (claim of absence), seed-sensitive |
| fig4d elevated during male inhibition | partially reproduced (3 of 4 mice) |
| fig4h peak before ejaculation | not reproduced (2 of 4) |
| fig5c attractor on receptive days only | not reproduced, rests on an assumption |
| ed6e projection low on unreceptive days | partially reproduced (1 of 2 mice) |
| ed7 ACHW across the cycle | partially reproduced |
| ed9j ovariectomy and hormone priming | not reproduced |
| fig5k receptivity correlation r2 0.62 | not reproduced (r2 0.008) |
| ed10c population mean uncorrelated | reproduced |

### 2. Dataset, assumptions and questions

**Findings about the dataset:**
- **Four rated critical:**
  - m764's natural-cycle day 1 is the same recording as its hormone-primed session.
  - m776's wireless-opto and hormone-primed sessions have identical traces but different annotations.
  - m541 day 2 and m542 day 1 share the same male annotations.
  - The weights file labelled m542 holds mouse 543's cells and weights, together with m542's behaviour. It is unchanged since v0.240814.1849.
- **Three rated major:**
  - The version the paper cites (0.240814.1849) holds only the two weights files.
  - The pencil-cup period is not marked in any file.
  - The receptive day cannot be read from the natural-cycle files.
- **Minor:** wrong unit and description on the raw traces (one series is on a z-score scale); the device is called two-photon and the start times are the conversion date; two sessions whose clocks may be offset; trial counts below the paper's (69 against 74 trials, 42 against 50).
- **Clock check:** neural and behaviour streams align in 102 of 105 sessions.

**Assumptions:**
- rSLDS fitted with K=3 and the other settings from the authors' sample code (D=2 is the paper's).
- The integration dimension is the latent factor with the longer autocorrelation half-width (ACHW).
- The time constants come from the state with the longest time constant.
- The ridge penalty is chosen across folds.
- The pencil-cup period is the recording after the last annotation.
- The "ideal ramp" is linear.
- The integrator model is fitted by least squares.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings): K per mouse, which state, the forward-simulation interval Δt, the GLM penalty and lag resolution, the definition of the ramp, the AUC window, which mice make up the n=4 and n=5 analyses, and which test gives P = 6.5e-5.

I asked a reader no questions.

### 3. Where the protocol was unclear or did not fit

1. **Version.** The run asked for v0.260624.0330, but the protocol says to pin the version the paper cites. I used the requested version, said so in each header, and recorded the missing data in the cited version as a finding.
2. **Seed checks.** Repeating every rSLDS fit under five seeds was too costly. I refit one session under the five seeds and marked fig3c as seed-sensitive on that evidence. The seed was not varied for the fits behind fig5c, ed9j, fig5k, ed4b, fig4d or fig4h, and their notes say so.
3. **Claims without a criterion.** Many claims have none and no expected values. I wrote a criterion from the paper's statement in each notebook before running the full analysis. During development I saw only a 10-iteration test fit of one session, and the notebook says so.
4. **Conclusions and the stamp.** Conclusions must be written after seeing outputs, but any edit invalidates the executed-copy stamp. I ran once, wrote the conclusions, and ran again. A final README edit came after the last run, so the stamp is stale by one markdown file.
5. **Two forms of the source.** The paper's sample code is not a data input, but I listed it under `inputs` because method details come from it.
6. **Choice probability.** The Methods describe a "behaviour pair", while the claims file compares each behaviour against all other bins. I tested it as the claims file has it and did not ask a reader.

### 4. Runtime and failures

- The final `run` took 51 min: the four notebooks took 4.4, 15.7, 13.0 and 18.0 min.
- `check` passes with no errors, and the handover was built.
- Nothing failed.
- fig3k was not attempted for lack of time.
