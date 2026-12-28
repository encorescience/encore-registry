`claims/chinta-2023.yaml` is ready for an attempt (`ready: true`). I corrected it, added two claims and a `checks` entry, and did not commit or push.

**Checker result:** `claims/chinta-2023.yaml: 40 claims, 39 quotes, 18 statistical values, 4 problems`

The file is valid and every quote is found. The four problems are p-values printed only inside supplement figures: 0.9 (Supplementary Fig. 1c), 0.13 (4e), and 3e-06 and 1.2e-06 (4f). I read all four in the PDF and they are right.

**Changes, by claim**
- **Header:**
  - Added the dataset version the paper cites, 0.230806.0034.
  - Added two inconsistencies: the 8 mice of Supplementary Fig. 2b and 2f do not fit Fig. 6d, and the Supplementary Fig. 7a counts sum to 492.
  - Noted that "p = 526" may be a garbled 5e-26.
- **`fig2-single-whisker-sufficient`:** new claim, for a finding stated in the Results that had none.
- **`fig3b-almost-all-prefer-external`:** new claim, for the same reason. Its 90% bound for "almost all" is my reading, and the file says so.
- **`figs2b-gow-preferred`:** which 8 mice enter is now named as open, with two readings.
- **`figs3-velocity-no-effect`:** it judged the time of the peak. It now judges response onset, as the legend says, with two readings because the paper does not define onset.
- **`figs4e-gow-whisker-number`:** corrected the reason for using raw firing rates.
- **`figs4f-low-whisker-number`:** the peer review file says responses lasted longer, not that they were larger. Corrected.
- **`fig3e-external-over-self-gow`:** removed the unsupported statement that touch onsets were marked by hand.
- **`figs6c-external-habituation`, `figs6c-self-stable`:** the paper does not say the drift exclusion was applied to this experiment, so it is now open.
- **`fig6a-decoding-accuracy`:** the alignment of trials that stay at the center is now open, and z-scoring over all trials is a variant.
- **`fig6b-self-persistent-external-transient`:** removed the wrong statement that the two groups cover all responsive neurons, and added a second way to assign neurons that meet both definitions.
- **`fig6d-accuracy-follows-contact-change`:** corrected the description of the neurons in Supplementary Fig. 7a.

**Still open**
- The paper does not list which movements gained or lost contact in each mouse, or how many whiskers were involved. Many claims need dataset labels, or whisker kinematics for which the paper gives no threshold.
- The Fig. 2c legend means contradict the Results, and the paper does not settle which is right.
- Two statements have no count or test and no claim of their own: some neurons responded only to external gains while most responded to both, and most neurons rose transiently as the surface moved.
- Main Figs. 1 to 6 and the Source Data file were not available, so anything shown only there is unchecked.
