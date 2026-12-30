`claims/li-2015.yaml` is ready for an attempt: I set `ready: true` in the new `checks` entry.

**Checker result:** `38 claims, 38 quotes, 21 statistical values, 1 problems`. The one problem is P = 0.004 in `ed2c-error-trials-predict-choice`. It is printed only inside Extended Data Fig. 2c, and I confirmed it in the PDF.

**Changes, by claim**
- **`behaviour-performance`:** this was a misreading. The PDF says "~13%" of responses came before the go cue, not "<13%", because the text extraction prints both symbols as a comma. I corrected the statement and added 13 ± 1.3% as an expected value. The criterion now tests it on both sides and names the denominator as open.
- **`ed2c-error-trials-predict-choice`:** the figure draws values beyond ±15 spikes per s at its edge, and the paper doesn't say whether r was computed with that limit. Limited values are now a variant.
- **`ed1-no-population-contra-bias`:** the decision rule was ambiguous and had a gap when the readings disagree. Both are fixed.
- **`antidromic-latencies`:** leaving out collision pulses read as the paper's method. It is now marked as this file's choice, with keeping them as a variant.
- **`ed7-pt-activation-persistent`:** the paper says the changes last "for seconds", but only the 1.3 s delay was covered. The response epoch is now reported as well.
- **Header:**
  - It now lists the "~" extraction problem.
  - It notes that the paper's data DOI matches neither CRCNS description.
  - It names two minor observations as not claimed.

No main finding lacks a claim, and none comes from outside the paper. The figure readings and recomputed P values I checked agree with the file.

**Still open** (recorded in the file)
- The text and Fig. 2d swap the 389 and 304 neuron groups.
- The number of neurons behind the Extended Data Fig. 2c correlations is not given, and P = 0.004 does not fit 912.
- "Subthreshold" power is under 0.25 mW in the Results but 0.12 to 0.8 mW in the Fig. 5 legend.
- The paper does not define the response epoch length, the spike rate modulation window and denominator, the 570 ms onset rule or the reaction time rule.
- Several criteria use this file's own decision rules, because the paper reports no test.
- No dataset description mentions the photoinhibition, photoactivation or anatomy data, so the author must check whether they are there.

I installed PyMuPDF, NumPy and SciPy in a temporary environment to read the figures. In the repository I edited only the claims file, and nothing was committed.
