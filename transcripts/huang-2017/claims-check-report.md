The checker reports `claims/huang-2017.yaml: 25 claims, 25 quotes, 12 statistical values, 0 problems`. I made the corrections below and added a new claim. Nothing is committed.

**Changes, by claim**
- **Opening comment, detail 1:** The file assumed the t-tests were two-sided by default. The paper's own t, df and p values show it: two-sided p matches every printed p except one. That one is t(12) = 4.39, printed as p = 10^-4, where the two-sided p is about 9e-4. The comment now says so.
- **electrode-counts:** It needed only 8 of the 10 per-subject counts to match, a cut the paper never makes, even though the tolerance on exact counts is zero. It now needs all ten.
- **fig5e-p03-field-correlation, fig5fg-pooled-correlation:** Dropped the invented p thresholds (p < 0.001 and p < 1e-10). p follows from r and N, so it is now reported, not required.
- **depth-fields-as-strong:** Removed a partial outcome that rested on an invented 90% ratio.
- **voltage-correlation, fig6a-max-field-midline, fig5fg-pooled-correlation, depth-fields-as-strong:** These treated P014A as P014's mid-line montage. The text never says which letter that is. They now say "P014's mid-line montage", with P014A named as the likely reading in voltage-correlation and fig6a-max-field-midline, to be confirmed from the electrode positions.
- **p014-lateral-montages:** The paper has three off-midline montages but gives only two values. The criterion now tries each montage against each value.
- **prediction-error-maxima:** The paper reads the spread from Figure 5E (P03) only, so I dropped the pooled reading. The measured maximum now comes from cortical electrodes (Figure 5F), as the paper cites. How the spread is measured is named as open.
- **optimal-conductivities:** Replaced an invented "two of four" partial cut. Also noted that gray and white matter are not independent, because their ratio is fixed at 2.19.
- **individual-anatomy-matters:** p < 0.001 became p < 0.05, the level the paper uses elsewhere. The criterion now says which P014 montage enters.
- **csf-matters-for-magnitude:** Noted the t/p mismatch above.
- **three-layer-skull-no-gain:** The statement now says "appears to give" a worse distribution. The paper says "seems to".
- **fig3a-linear-with-intensity, dti-no-advantage:** The invented thresholds are now labelled as this file's choice, not the paper's.
- **peak-under-electrodes (new):** The paper's Discussion lists the strongest fields under the stimulating electrodes (Figure 2C/D) as a main finding, and no claim covered it.

**What remains open**
- Which of P014A to P014D is the mid-line, fronto-lateral and lateral occipital montage. The text lacks panel A of the Figure 2 legend, and no PDF was supplied.
- Three method details the paper doesn't fix, so both readings stay named: whether the t-tests use r or Fisher's z of r, which inter-electrode distance divides the voltage difference, and how electrode pairs are counted.
- The published correction (doi:10.7554/eLife.35178) was not available. All numbers are from the original version of record.
- The thresholds in readings for three findings shown only in figures (fig3a-linear-with-intensity, dti-no-advantage, peak-under-electrodes) are this file's choices, labelled as such.

**Ready:** yes. The `checks` entry is recorded with `ready: true`.
