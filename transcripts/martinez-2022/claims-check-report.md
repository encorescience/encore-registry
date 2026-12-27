**The claims file is ready for an attempt (`ready: true`).** I checked it against the full text only. There is no PDF, so nothing shown only in a plot could be verified.

**Checker result:** `claims/martinez-2022.yaml: 74 claims, 74 quotes, 125 statistical values, 8 problems`. All quotes match and the schema is valid. The checker still exits 1 because of 8 "value not found" lines. I confirmed all 8 by reading: the values are in the paper, printed in a form the checker misses (such as 6.10 × 10⁻⁵).

**Changes across several claims**
- **Early and late sessions (25 claims):** the Methods' 80% rule could mean 80% of timely trials or of all trials, so both readings are now named.
- **Reward rate (10 claims):** the paper prints no unit. "Per minute" is now stated as this file's choice.
- **Outcome-unit grouping (9 claims):** the paper prints no assignment rule, so both readings are now described as built by this file.
- **Header:** I added five more places where the paper disagrees with itself. For example, Figure 7N prints p = 9.60e-14, but its F gives about 1e-140.

**Claims added** (both are stated in the Results and had no claim)
- `figs2-1h-initiation-peaks-5s`
- `figs2-2-faster-decrease-with-cutoff`

**Changes by claim**
- **`figs4-1-step-in-5s-task`:** removed a reading with doubled interval bounds, which is not in the paper.
- **`fig7n-steeper-initiation-curve`, `figs7-4l-nonimplanted-steeper-curve`:** replaced an unsupported 30 s limit. The new limits, about 28.5 s and 24.6 s, are my inference from the printed degrees of freedom.
- **`fig7-same-reward-rate`:** corrected a wrong attribution of the Mann-Whitney test to the Methods.
- **`figs2-1cde-no-difference-5s`:** noted that the legend and the Methods name different tests.
- **`figs3-1a-tonic-neurons`:** added the 2.5-s task units as a reading, and the missing rule for "reproduced".
- **`fig7h-same-proportions`:** the mapping of "lick-related" to a unit class is now explicit, with a variant.
- **`fig5h-licking-same-in-unrewarded`:** it now selects sessions, not units, and its assumptions are named.
- **`fig7k-outcome-activity-no-age-effect`:** added the missing time window.
- **`fig7b-adolescent-reward-rate`, `figs7-1abc-same-speed-as-adults`:** statements corrected to match the paper.
- **Smaller clarifications:** `fig2gh`, `figs2-1a`, `figs2-1b`, `fig3c`, `fig3g`, `fig5f-no-reward-neurons`, `fig7m` and `fig7o`. All are listed under `checks`, except a small wording edit in `figs2-2fg`.

**Still open**
- The analysis code is in the Dryad deposit and no reader has opened it. It may settle many of the open readings.
- Neuron counts in Figures 4B and 7J (331 and 363) do not fit those in Figure 7M (124 and 235), and the paper does not explain why.
- Some supplement panels have no claim: Figure 2 supplement 2A and 2B, Figure 7 supplement 3C and 3D, and Figure 7 supplement 4B, 4C, 4F and 4G. Most repeat main results in other groups, and the text gives no direction of effect for most of them.

Nothing was committed or pushed.
