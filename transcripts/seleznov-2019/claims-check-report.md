I made nine corrections to `claims/seleznov-2019.yaml`, and I think the file is ready for an attempt. I did not commit anything.

**Checker:** `claims/seleznov-2019.yaml: 26 claims, 26 quotes, 16 statistical values, 0 problems` (same result before and after my edits).

**Changes, by claim:**
- **rest-psd-beta-groups:** the paper doesn't say what group G's beta power is "significantly higher" than. "Higher than group B" is now marked as a reading.
- **rest-coherence-groups-similar:** the old statement could be read as "theta coherence is like beta coherence", which the criterion never tests. It now says the two groups are similar in each band, marked as read from the next sentence.
- **rest-dfa-g-near-half:** the paper says values are near 0.5 in general and most clearly at right fronto-temporal sites, but the criterion only tested those sites. It now also requires more than half of the 19 sites (marked "fixed here").
- **count-psd-g-theta1:** the allowance of two other sites for "exclusively" is now marked "fixed here".
- **count-coh-g-beta1:** the criterion had dropped "of both hemispheres". I added it back.
- **count-coh-g-beta2:** the allowance of one other changed pair for "only" is now marked "fixed here".
- **count-psd-b-beta:** the rank cutoffs (three largest, six smallest) are now marked "fixed here".
- **count-coh-b-beta:** the claim had left out the paper's words "compared to G group". This is now named as open, with two readings: (a) a contrast with group G, tested rest against count within B; (b) a between-group comparison of the changes, for which the paper names no test.
- **dfa-g-stronger-theta-right:** the Discussion sentence doesn't say which state it means. The criterion now names "count" as a reading and gives the reason: the preceding sentence is about the task, and at rest the paper gives B the higher exponents.

The other claims matched the paper, and every main finding has a claim. Nothing in the file comes from outside this paper.

**Still open** (also listed in the `checks` entry):
- The paper names no test between groups G and B, and gives most findings about where on the scalp things happen only as maps. So the rule for how many sites must agree, the 10% tolerances and the between-group readings are set by the file, not taken from the paper.
- The DFA-orders claim (dfa-orders-converge) rests on a single example figure. Its 10% agreement rule is also set by the file.
- Results paragraph 13 names no group. It is read as group B from its position in the text, with group G as the second reading.

**Ready:** yes. A `checks` entry with `ready: true` and 12 change lines is at the end of the file.
