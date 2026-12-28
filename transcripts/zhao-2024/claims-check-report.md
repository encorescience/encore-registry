`claims/zhao-2024.yaml` is ready for an attempt (`ready: true`). I corrected five claims and the header, and added one claim.

**Checker:** `claims/zhao-2024.yaml: 35 claims, 35 quotes, 29 statistical values, 0 problems`

I also viewed Figures 1 to 7 and the Reporting Summary on the publisher's site, and the two MVGC toolbox files the Granger criteria cite. I did not look at the dataset.

**Changes**
- **Header:**
  - The accelerometer signal rests near 0 in Fig. 1d and 1e, so a plain norm that includes gravity is ruled out.
  - I noted two more inconsistencies in the figures: the AC-MD arrows in Fig. 4f point against the text, and the colour key in Fig. 1g swaps states 1 and 2.
- **`fig1bc-relabelling-likelihood`:** the thresholds are now the paper's, P < 0.001 over frames and P < 0.01 over segments. The file had 0.01 for both.
- **`fig2b-output-symbols`:** the tolerance goes from 0.074 to 0.04, the printed SEM.
- **`fig3f-time-in-states`:** the state 1 tolerance goes from 5.4 to 3, the printed SEM.
- **`fig4a-vp-example-spectrum`:** a gamma peak is now reported, not required, because the quoted finding does not claim one.
- **`fig7ab-md-example-cycle`:** the statement is limited to the single example cycle the paper describes. The paper does not give that example's behavioural state, so the three states are now readings.
- **`discussion-coupling-strength-sleep-similar`:** new claim. The Discussion says coupling strength is similar across sites in sleeping posture and differs during wakeful behaviours, and no claim covered this.

**Still open (the paper does not settle these)**
- **HMM inputs:** the time step, how the accelerometer signal is built, and how low-likelihood frames are treated. Every claim on HMM states depends on these unless the dataset holds the state sequence.
- **Granger analysis:** how the band-limited values were computed, the unit of the Wilcoxon test in Fig. 4f, and how F tests were combined over sessions.
- **Bimodality test:** the Results imply all epochs, while the Fig. 6 legend and Methods say sleeping-posture epochs only. Both are readings.
- **Post hoc tests:** those behind Figs. 2a, 3f, 4g and 7f are not named.
- **New claim's test:** the paper reports no test within a state, so the criterion's one-way repeated-measures ANOVA is marked as an assumption.

Nothing was committed or pushed.
