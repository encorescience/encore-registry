## Check of `claims/atanas-2023.yaml`

**Checker:** `claims/atanas-2023.yaml: 98 claims, 98 quotes, 28 statistical values, 0 problems`. It also gave 0 problems before my edits, with 97 claims.

**Ready:** yes (`ready: true`). I found no wrong expected value, and no claim id changed. I read the paper's text and compared many of the code-cited details with the linked repositories at the cited commits. I did not check every one of them. I did not look at the dataset.

### Changes
- **Opening comment and `figs2a-calibration`:** removed a supposed conflict between 1997 neurons and 4,000 traces. The legend says each neuron was fitted twice, which gives about 4,000.
- **Opening comment:** now lists the descriptive panels that have no claim.
- **`fig6h-clusters-connected` (new claim):** the legend of Fig. 6H reports more connections within clusters (p < 0.0005), and no claim covered it.
- **`fig6h-co-change-clusters`:** which recordings enter is now named as open. The code uses all 40 NeuroPAL animals, so I added the dependence on `fig7-heat-encoding-change`.
- **`fig6i-co-change-connected`:** the criterion now judges "especially via gap junctions".
- **`figs7f-feeding-decoders`:**
  - added the 16 classes the Methods list as kept;
  - noted that the code's test is one-sided and also filters the heat animals.
- **`fig7-heat-encoding-change`:** removed `n` from the statistics, because it came from the code and not the paper.
- **`figs7e-sharp-at-stimulus`:** added the code's 100-point smoothing as a variant.
- **`figs4i-silencing-velocity`:** the statement now says "specifically" and "velocity", as the paper does.
- **`fig5f-long-timescale-middle`:** the statement now includes "primarily in interneurons". This is reported and does not decide the outcome.
- **`fig2a-velocity-most-prevalent`:** animals without enough feeding variance are left out for all three behaviors.
- **`fig1f-gfp-narrower`:** "more than half" is marked as an assumption.
- **`figs7a-recovery`:** noted that the text does not say whether the 10 animals are per group.

### Still open
- **Values shown only in figures:** there is no PDF, so the asterisks and percentages in several panels could not be read. The weakest level in each legend's key stands in.
- **Table S1:** it is not in the text, so the Fig. 4A class claims rest on the two readings of the class rule.
- **Fig. 6H and 6I:** I found no code in the notebooks for the connection shuffles, so the measure in the new claim is an assumption.
- **Bounds the paper does not give:** several criteria use a bound or measure of the registry's own, such as `fig3b-graded-axes` and `fig5cd-localization`. Those outcomes will rest on an assumption.

The `checks` entry is at the end of the file. Nothing was committed or pushed.
