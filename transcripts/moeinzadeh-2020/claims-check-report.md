The claims file is fit for an attempt, and I've marked it `ready: true`. Nothing is committed.

**Checker:** `claims/moeinzadeh-2020.yaml: 16 claims, 15 quotes, 0 statistical values, 0 problems`. It gives the same line before and after my edits.

**Changes, by claim:**
- **Wrong paragraph numbers:** Section 4 of the paper has four body paragraphs. Seven places cited paragraphs 3 to 5 and pointed one paragraph too late, so I moved each back by one. These were the sources of `fig5-patient13-ra-dominant`, `fig6-ra-above-la`, `fig7b-ra-amplitude`, `fig7c-la-amplitude`, `fig7d-ll-not-negligible` and `limb-mean-order`, and the paragraph cited in the `fig7a-wct-amplitude` criterion.
- **`table3-reconstructed-precordials`:** the dataset stores only a cleaned WCT, yet the paper says the raw leads were reconstructed too. The check on the raw flagged leads did not say which WCT to subtract. I named two readings: (a) the cleaned WCT, or (b) the mean of raw LA, RA and LL. The header flags now decide the outcome.
- **`table4-correlation`:** the raw-signal reading needs a raw WCT, which the dataset does not hold. I defined it as the mean of the raw limb potentials (Equation 3), in the criterion and the opening comment.
- **Made-up thresholds for a partial result, now removed:**
  - `fig7a-wct-amplitude` (largest ratio above 1.5) and `fig7d-ll-not-negligible` (largest ratio above 1): partial now means the mean is within tolerance but a bound is outside, as in fig7b and fig7c.
  - `fig6-ra-above-la` (at least 15 patients): partial now means RA is above LA in some patients, which is the paper's own conclusion. I also added the ratio readings from fig7a.
  - `fig5-patient13-ra-dominant` (RA at least 3 times larger): partial now means RA is the largest of the three, as the text says.
- **`fig4-wct-polarity`:** "mostly positive" was only tested as positive outnumbering negative. It now requires more than half of the patients to be positive. The "under 10%" limit for "a handful" is now labelled as a reading, not the paper's number.

**Still open** (logged under `checks`):
- **`fig5-patient13-ra-dominant`:** one reading allows a single beat from any segment, which is loose. The paper does not say which segment or beat Figure 5 shows.
- **`fig3-patient32-large-wct`:** the paper never defines "large", so both thresholds used (ratio above 1, or above the 0.78 mean) are readings.
- **`fig4-wct-polarity` and `wct-p-and-t-waves`:** the paper does not give the neutral-polarity cutoffs (80% or 50%), the 3 SD detection rule, or what "most patients" means. The outcomes depend on these choices, and the criteria say so.
- **`table4-sprague-geers`:** the paper's equations are missing from the text. Table 4 prints a phase error of 0 next to correlations below 1, which the standard formula cannot produce. The criterion records this mismatch.

All of the paper's main findings have a claim, and every claim comes from this paper.
