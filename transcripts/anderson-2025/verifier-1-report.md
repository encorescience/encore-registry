## A. Outcomes

I compared the port with the authors' code at the cited commit. The archive lists 52, 52, 37 and 36 assets for the four pinned versions, all valid.

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-temperature-position | reproduced | Median error against Equation 1 is 0.0069 in Plaid and 0.299 in Replay. There are 52 distinct partners with identical power sequences at a lag of 1 tracked frame (behavior [10]). |
| fig1c-temperature-range | reproduced | All three readings are within 0.3 C: 28.27/25.07, 28.19/25.13 and 28.27/25.07 C ([12]). |
| fig1e-plaid-bout-vs-random | reproduced | Medians are 0.1533 and 0.0840 C, z = 7.81, stable over seeds and both edge readings ([16]). |
| fig1e-plaid-vs-replay | reproduced | Medians are 0.1533 and 0.0789 C, z = 7.99 ([18]). |
| fig1e-replay-no-difference | reproduced | Medians are 0.0789 and 0.0798 C, p = 0.92. Every seed gives p ≥ 0.8 ([20]). |
| fig2a-ibi-plaid-replay | reproduced | KS = 0.0512, p = 0.278. The four readings give p of 0.278 to 0.346 ([24]). |
| fig2a-short-ibi-replay | reproduced | 0.793 in Plaid against 0.741 in Replay, same direction in every reading and variant ([26]). |
| fig2a-ibi-vs-baseline | reproduced | Both p < 1e-16. Medians are 0.604 and 0.636 s against 0.828 s, and all readings agree ([28]). |
| fig2b-displacement-plaid-replay | reproduced | KS = 0.0715, p = 0.228; the other reading gives 0.231 ([30]). |
| fig2b-displacement-vs-baseline | reproduced | p = 1.5e-11 and 0.0012. Medians are 2.11 and 1.98 mm against 1.71 mm ([32]). |
| fig2c-turn-plaid-replay | reproduced | p = 0.862 and 0.804 ([34]). |
| fig2c-turn-vs-baseline | reproduced, not robust | At the claim's seed, Plaid against baseline gives p = 0.054 (`start`) and 0.0525 (`both`), and Replay gives 0.137 and 0.121. Other seeds put the Plaid p on either side of 0.05 ([36]; B1). |
| figs1a-autocorrelation | reproduced | The mean curve reaches 0.5 at 1.398 s and zero at 3.713 s ([38]). |
| fig3b-auc-68 | reproduced | Medians are 0.703 and 0.691, against 0.504 naive and 0.512 control (networks [6]). |
| fig3b-plaid-better-than-replay | reproduced | Difference +0.0115, z = 8.29. It holds under all edge readings and reverses in the 10 s history variant (B7). |
| figs1d-calibration | partially_reproduced | (a) fails, 0.0111 against 0.0105. (b) holds, 0.00148 against 0.00283 ([10]). The failure of (a) rests on one sparse bin (B4). |
| fig3c-mixed-sign | reproduced | 12 points above and 11 below zero in Plaid, 11 and 12 in Replay, by more than 2 SE. It holds in every reading ([14]). |
| fig3c-larger-magnitude | partially_reproduced | (a) fails, larger in Plaid at 11 of 23 significant points. (b) holds, RMS 0.0336 against 0.0301 ([16]). |
| fig3c-600ms-negative | not_reproduced | At -0.60 s, -0.0404 against -0.0384, p = 0.097. It fails under every edge reading run, and holds in the variant without edge exclusion ([18]; readings [5], [6], [8]). |
| fig3d-refractory-transition | partially_reproduced | Crossings are at 318 and 303 ms. The slope is lower in Plaid (27.6 against 30.6) and the step is larger (7.37 against 5.84) ([20]). |
| fig3d-history-differences | partially_reproduced | The period below 100 ms holds. The 400 to 600 ms period fails only at -0.44 s, p = 0.0033 against a threshold of 0.002 ([22]). |
| fig3e-wider-modulation | reproduced | KS = 0.306, p ≈ 1e-56, SD 0.108 against 0.024. It holds in all readings ([25]). |
| fig3f-sd-per-experiment | reproduced | 52 of 52 stimuli, W = 0 ([27]). |
| figs1b-weight-decay | reproduced | AUC is 0.500 at 1e-1 and 1e-2, and 0.6789 at 1e-5 against 0.6795 and 0.6780 at weaker penalties. It holds with and without the edge rule (hyperparameters [7]). |
| figs1c-epochs | reproduced, fragile | 100 against 1 epoch is +0.0028 and +0.0019. 500 against 100 is -0.0001 and -0.0006 ([9]; B5). |
| classifier-inputs-link | partially_reproduced | All 104 match exactly and 99.9998% of bins agree. The criterion also requires every equal-numbered pair to be yoked, and only 50 of 52 are; Replay_5 and Replay_6 are swapped (classifier [5]). |
| fig4-pca-variance | reproduced | 90.61%, on the deposited responses only ([7]). |
| fig4d-neurons-above-chance | reproduced | Median 0.5686, with 97% of splits above 0.5. Five seeds agree on the outcome ([9]). The evidence against chance is weaker than this suggests (B6). |
| fig4d-inputs-need-10s | not_reproduced, low confidence | At the claim's seed the inputs do not match at 10 s under (a) or (b), with any edge rule. The result depends on the seed (B2; [11]). |

No claim is treated as blocked, and I found none that should be.

## B. Problems

1. **[affects a conclusion]** behavior [36], fig2c-turn-vs-baseline. The five seeds give Plaid p values of 0.0489 to 0.054 (`start`) and 0.0473 to 0.0525 (`both`). Their means are 0.0511 and 0.0499. With 10,000 resamples the Monte Carlo error is about 0.002, so the seed decides between reproduced and partially reproduced.

2. **[affects a conclusion]** classifier [11], fig4d-inputs-need-10s.
   - Without edge exclusion, seeds 0 and 1 give not reproduced, seeds 2 and 3 give partial, and seed 4 gives reproduced.
   - Over the 500 pooled splits, the 10 s inputs (0.5664) fall 0.0087 below the neurons (0.5751), so (a) fails. Test (b) is not reported for the pool.
   - The notebook puts the no-exclusion inputs first, although shared method E makes them the variant. This is reasonable, because the deposit was made that way. The two edge readings were run at one seed only, and both fail.
   - In every run, inputs shorter than 10 s fall below the neurons.

3. **[affects a conclusion]** network_readings [1], [5], [6]. The other edge readings (`both`, frames removed) were run only at 10 epochs with 30 fits. The main reading is 100 epochs with 50 fits.
   - Epoch number alone changes two outcomes under the main edge rule. fig3c-larger-magnitude and fig3d-history-differences are partial at 100 epochs and reproduced at 10.
   - The rule that an outcome is the one all readings give therefore cannot be applied at 100 epochs to these two, figs1d-calibration, fig3d-refractory-transition or fig3c-600ms-negative.
   - The extra seeds were also run only at 10 epochs, with 10 fits. They change the outcomes of four of these five claims; fig3c-600ms-negative fails at every seed.

4. **[affects a conclusion]** networks [10], `measure_calibration`. Reading (a) fails because of a bin with 4 Plaid frames in total over 50 fits, which adds about 0.005 to the Plaid mean. With at least 100 frames per bin, Plaid is closer (0.0065 against 0.0079). The code follows the criterion, so partial stands, but it is not evidence of worse calibration in Plaid.

5. **[affects a conclusion]** hyperparameters [5], [9], figs1c-epochs. The `start` result rests on a difference of -0.0001, with 3 of 5 fits higher at 500 epochs. The paper's code trains new networks for each epoch number; here each fit is one run tested at checkpoints. This is disclosed, but the points are not independent. No further seeds were run, unlike S1B.

6. **[does not affect a conclusion]** classifier [9], fig4d-neurons-above-chance. In the notebook's label exchange, null medians run from 0.462 to 0.583, and 1 of 20 is at or above the observed one (p of about 0.1). The criterion is met, but the 100 splits reuse the same 52 pairs, and 97% of splits above 0.5 overstates the evidence. The paper gives no chance level beyond 0.5.

7. **[does not affect a conclusion]** network_readings [9]. With a 10 s history, stated in the Methods and the Figure 3A legend, Replay is predicted better than Plaid (-0.0020, p = 0.016; 10 fits, 10 epochs). The claims file makes this a variant. It should be reported with fig3b-plaid-better-than-replay.

8. **[does not affect a conclusion under the criteria]** Claims file, shared method E. The published numbers appear to have been made without the 4 mm exclusion.
   - The no-exclusion variant gives KS values of 0.0486, 0.2282, 0.1896, 0.0662, 0.1968, 0.1357, 0.0122, 0.0362 and 0.0332. The paper prints 0.0486, 0.2283, 0.1897, 0.0664, 0.1975, 0.1362, 0.0121, 0.0362 and 0.0338.
   - The deposited classifier inputs match only without the exclusion.
   - Without it, at 10 epochs, all ten Figure 3 claims are reproduced, including fig3c-600ms-negative, with AUCs of 0.682 and 0.674.
   - The file follows the Methods text, so this is not a misreading. The failures should be described as failures under the stated edge rule.

9. **[does not affect a conclusion]** behavior [16]. The Results say the 0.08 C comparison used intervals "during inter-bout periods". Intervals placed only between bouts give 0.0598 C for Plaid, outside the tolerance. The claims file follows the legend and code and makes this a variant.

10. **[does not affect a conclusion]** behavior [10]. The criterion asks for partner sequences to be compared on camera frames. The notebook compares tracked frames at the best lag. The match is exact, so the concern about dropped frames does not arise.

11. **[does not affect a conclusion]** networks [4]. The control has 5 fits, not 50. This is disclosed, and its range (0.508 to 0.513) is far below 0.69.

12. **[does not affect a conclusion]** classifier `classify` and `principal_components`. Z-scoring and PCA use training and test data together. This is label-free leakage, and it is what the criterion and the paper's code do.

13. **[does not affect a conclusion]** hyperparameters [4]. This set used 50 to 1000 mW and a 20 mm period, unlike the Methods, and one Plaid file has no Replay partner. The notebook reports both.

**Code checks on synthetic data:**
- Bout detection, displacement, turn angle, interbout interval and temperature match the authors' functions to rounding error, using their 4-frame window.
- The KS statistic equals SciPy's, with a similar bootstrap null.
- The ridge solver matches scikit-learn's AUC within 0.0001 on 200 correlated features.
- The gradients, Adam step, dropout rate and receptive field are correct, and a planted field is recovered at the right lags.

**Claims file:** it holds 29 claims, every quote is in the paper text, and I found no misreading of the paper.

## C. What I could not check

- **Network readings at 100 epochs.** Needed: the `both`, frames-removed and no-exclusion fits at 100 epochs with 50 fits, plus a second seed for the main reading.
- **Which side of 0.05 the turn-angle p falls on.** Needed: about 1,000,000 resamples for Plaid against baseline under both edge readings.
- **Whether inputs match neurons at 10 s.** Needed: test (b) on the pooled splits, several seeds for the edge readings, and neurons and inputs scored on the same splits.
- **The strength of the neuron classifier against chance.** Needed: several hundred label exchanges.
- **Stability of figs1c-epochs.** Needed: independently trained networks per epoch number and more seeds.
- **The neuron models themselves.** The Figure 4 neuron results test the deposited responses only. Needed: predictions rerun from the weights for a subset of neurons.
- **The numba network against TensorFlow on real data.** I checked its parts, not a full fit. Needed: a few TensorFlow fits at 10 epochs with their AUCs and fields.
- **Values read by eye from figures** (S1A, S1B, S1C, 3B, 4D). The materials contain no figures.
