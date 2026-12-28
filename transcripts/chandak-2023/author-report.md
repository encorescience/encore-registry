The reproduction attempt on Chandak & Raman (2023) is finished. Of 37 claims, 26 are reproduced, 8 partially, 2 not, and 1 is blocked. The final `all` run gave 0 errors and executed the notebook in 400 s, and the handover for the verifier is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption.

| Claim | Outcome | Key result |
|---|---|---|
| fig1c | reproduced | Indices 0.311, 0.311, -0.112, -0.227, using the mean, not the median |
| supp1a | **not reproduced** | Linalool P = 0.070, as the paper's own figure already implies |
| fig1d | reproduced | R2 0.101 |
| fig1e | reproduced | R2 0.2355 |
| fig1f | reproduced | Holds only when the index is averaged before R2 is taken |
| supp1d | **blocked** (data_missing) | The six-presentation data are not deposited |
| fig2d | partial | ON and OFF rise with valence; inhibition does not |
| fig2f | partial | Counts 66, 7, 56, 2 against 84, 11, 70, 3 |
| fig2c | partial | 7 and 6 PNs against 8 and 11 |
| fig2e | partial | 4 ON and 0 OFF against 4 and 2 |
| fig3a | reproduced | First three components hold 32.0% |
| fig3b | reproduced* | Clean split only with a 4 s baseline subtracted |
| fig4b | reproduced | R2 0.725 |
| fig4c | reproduced | R2 0.490 |
| fig4bc | reproduced | Shuffled mean prediction 0.386 |
| fig4d | reproduced | Within-period correlations at least 0.77 |
| fig4e | reproduced | Mean ON-OFF correlation 0.278 |
| supp2a | reproduced | Error falls with PN number, but has not levelled off at 80 |
| supp2bc | partial | 0.298 and 0.278 against 0.291 and 0.156 |
| fig5b | reproduced | 0.632, 0.625, 0, 0 |
| fig5d | reproduced | 12 of 20 and 0 of 20 |
| supp4 | reproduced | Isoamyl acetate result is close to the threshold |
| fig6a | reproduced | Holds under every reading |
| fig6b | reproduced* | 6 of 6 fractions within tolerance |
| fig6cd | reproduced* | 7 of 7 fractions within tolerance |
| fig7 | reproduced | 12 of 12 correlations within tolerance |
| fig8ab | partial | Weights are similar; counts 45 and 44 against 21 and 19 |
| fig8c | reproduced | +0.76 and -0.15 Hz |
| fig9ab | partial | No clean cut into clusters |
| fig9c | reproduced | Holds under both readings |
| fig9d | reproduced | Holds with the baseline subtracted |
| supp5a | reproduced* | 0.418, but it is R, not R2 |
| supp6 | partial* | Variances match exactly; the OFF period separates less after training |
| fig10c | reproduced* | The citral result rests on one neuron |
| fig10de | reproduced | Holds only with a mean update and counts per bin |
| supp7 | reproduced | R2 0.045 (NMR) and 0.0013 (infrared) |
| supp8 | **not reproduced** | Only the first of four correlations is positive under the legend's template |

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Critical:** PNs 53 to 60 have nearly the same spike trains for hexanol and isoamyl acetate (r 0.858 to 0.995, some trials identical). No other PN and odorant pair exceeds 0.254. Without these PNs, fig3b no longer holds.
- **Major:**
  - The six-presentation hexanol data are missing.
  - No file says which locust each PN comes from, or how each behaving locust was trained.
- **Minor:**
  - Only 2 of 89 PNs meet the baseline rule as written.
  - Spike times exist for three recordings only.
  - The variables are not described.

**Problems in the paper's code**
- The 21 and 19 weight counts come from averaging weight vectors stored in different PN orders.
- The Supplementary Figure 8 values come from a different calculation in each panel.
- 14 of 18 NMR spectra are paired with another odorant's score.
- The code departs from the Methods for the preference index, response classes, Figure 2e, the regression and the palp threshold.

**Assumptions (six claims)**
- **fig3b:** a 4 s baseline is subtracted.
- **fig6b and fig6cd:** palp responses are sought up to the end of the recording.
- **supp5a:** strength is the mean of three component scores with MATLAB's signs.
- **supp6:** overlap is measured by the net angle.
- **fig10c:** the pre-stimulus period is 10 s.

**Questions for the paper's authors** (seven, recorded as findings)
1. Is inhibition judged per trial or on the average, and what rule defines PN B?
2. What are the palp response window and threshold?
3. Is a baseline subtracted before clustering?
4. Which measure of response strength was used in Supplementary Figure 5a?
5. How was overlap measured in Supplementary Figure 6?
6. How long is the pre-stimulus period in Figure 10c?
7. What are the template and curve in each panel of Supplementary Figure 8?

I have no questions for a reader.

## 3. Where the protocol was unclear

1. **Code inside the dataset.** The reader could not see it, so no criterion reflects it. I followed the Methods first and used the code only where they are silent.
2. **Code outside the criterion's readings.** For fig6b and fig6cd the code uses a window the criterion does not list. I adopted it, marked the outcomes as assumed and showed the listed readings.
3. **"Any reading" or "the one they all give".** The protocol has both rules. I used "any" for readings the criterion names, and an assumption for details I found myself.
4. **`with_inputs` claims whose inputs are in the deposit** (fig1d, supp7). I left the claims file alone and said so in the notes.
5. **Partial outcomes the criterion does not define** (fig2e). I used the protocol's general definition, "holds only in part".
6. **Heavy resampling under five seeds.** I used full draws for the claim's own seed and fewer for the other four: 200 shuffles and 50 subsets.
7. **No finding kind for one condition holding another's data.** I used `other`, about the data, rated critical.

## 4. Runtime and failures

- The work ran from 06:08 to about 07:12 UTC, well before the 10:23 limit.
- The supp2a fits use the script's 100 steps, not full convergence, because 3.9 million fits at 10,000 steps would not fit the time limit. The shuffled fits use 1,000 steps.
- The paper's Source Data file could not be retrieved because of server errors and time-outs, so I can't say whether it holds the supp1d data.
- Only the claims most exposed to the eight suspect PNs were rerun without them, not every PN claim.

The record is `attempts/chandak-2023-01.yaml`, the entry is in `entries/chandak-2023/`, and the handover is in `executed/chandak-2023/handover/`.
