The round 1 revision is finished. One outcome changed, all 12 of the verifier's problems have a fix or a reply, and the entry re-runs cleanly with 0 errors (167 s). Every number from the first version came out the same. Nothing is committed.

The record now has 9 claims reproduced, 5 partially reproduced and 16 blocked.

## Outcome change
- **`fig3b-alpha1-minimum-near-one-year`** goes from reproduced to partially reproduced, as the verifier graded it.
    - I had preferred two joined lines because the paper draws line segments, but that passage names only beta and alpha2.
    - The data don't favour either form: joined lines put the minimum at 1.75 years and a quadratic at 3.62, and both fit equally well.

`fig23-rise-in-old-age` stays partially reproduced but is now marked as resting on an assumption. The rise depends on cutting gaps out of the comparison recordings. The grade holds with gaps defined as intervals above 2 to 4 s. At 5 s it fails from age 40, and at 10 s it fails from both starting ages.

## Added
- **Data tables:** every person's values, and the list of comparison recordings with which ones pass.
- **Fit checks:** beta fit quality, the per-person upper frequency limits, and how far the slope p-values depend on where the minimum is placed.
- **Small adult sample:** the power of the tests with only 15 people over 12.
- **Blocked claims:** the missing variants, and a visible search for the literature values.

## Corrected
- **Frequency range:** the beta minimum (fig2) and q (fig4) conclusions now say which frequency-range readings they rest on. fig4 also reports a variant I had left out: with all 72 comparison recordings, 88.2% fall in the band, which would be partial.
- **Blocked-claim summary:** it now includes the results that go against the paper.
- **rMSSD:** the twofold difference from the paper is now stated as unexplained.
- **Grading function:** it now allows only one failed condition for a partial grade; no grade changed.

## Disagreement with the verifier
The verifier said some cut ages were skipped in the SDRR search (point 6). None were, because 8 volunteers are over 30. I removed the unused condition and now print the counts.

## Not done
- **Reference 34 (thesis):** the server refused the request (HTTP 403), so I couldn't check whether it tabulates usable values. The notebook says so.
- **Questions for a reader:** none added, as the verifier found no misreading of the paper that changes a test.
- **Critical finding (403/404 duplicate):** unchanged; its review comes in round 2.

`tools/runner/chain.sh` was already modified when I started, and I left it alone.
