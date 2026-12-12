# Round 2 verification: Aery Jones et al. 2026 on DANDI:001701 0.260120.0303

The claims file holds 50 claims and the attempt record gives 50 outcomes: 12 reproduced, 6 partially reproduced, 4 not reproduced and 28 blocked. Three outcomes are marked `assumed: true`: ed3bc, ed3jm and ed8bc.

## 1. Outcomes and assumptions

**Outcomes I agree with**
- fig1bd, ed1b, ed1d, fig2i, fig3c, fig3de, ed4c, ed3d, ed3e, ed8dg, fig5dh and fig5-opposite-side-reward.
- fig2bc: partial. The every-mouse rule fails (AppleBottom) and so does the mode near 130 cm.
- fig2fgh: not reproduced.
- ed3ghi: partial; firing rate p = 0.015.
- fig3b: partial, on the both-conditions reading.
- shuffle-model-controls: partial. Arms are significantly lower in only 4 of 10.
- The trial-data and open-field blocks.
- ed6jn: blocked, other. The record says plainly that it is testable.
- fig1gh: blocked. I accept the author's case for blocked over partial, but it depends on finding 1 (see section 4).

**Agree, with caveats**
- **ed4de (reproduced):** the LRT p = 0.55 comes from fits that did not converge. In cell 68 the null fit fails ("Gradient optimization failed, |grad| = 15.23") and the full model's Hessian is not positive definite. Neither the notes nor cell 69 say so. The raw means (29.2 against 30.3 cm) support the direction.
- **ed3jm (reproduced):** this holds under the criterion's literal "mean over mice". The support is weak:
  - Trained on all times: 17.6 against 16.0%, in 4 of 7 mice, p = 0.41.
  - Naive Bayes: p = 0.10.
  - The main decoder on the same sessions: p = 0.25.
  - "Nonlocal during immobility in every mouse" is tested as imm > 0, which is always true.

  The assumption (the naive Bayes form) is stated and reasonable.
- **fig5bc (reproduced):** "longest at the choice reward" depends on the sample side being low x. Swapping the sides would fail this part. This outcome should carry `assumed: true`. The support offered, that the longest pauses fall on the assumed choice side, is circular because it is the claim itself. A check that does not depend on the claim: the side of each session's first poke, since every trial starts at the sample.
- **ed3bc (reproduced, assumed):** the subset of 5 mice is stated and reasonable, and the mixed model agrees.
- **ed8bc (reproduced, assumed):** the half-plane ahead measure is stated and reasonable. Counting the animal's own bin as ahead matches the code's non-negative ahead-behind distance.

**Disagree, or the outcome is fragile**
- **fig3fg (not reproduced):** the binned test is judged on scipy's chi-square Friedman with only 5 or 6 complete mice. With n < 8 the code's rule always takes the rm ANOVA, as the attempt itself says for fig5bc. Under that rule the criterion's equal-width reading gives p = 0.0041 (cell 65), which passes.

  That leaves the outcome resting on the LRT alone, and the LRT turns on the transform: p = 0.95 on log(depth0 + 0.001), 0.044 on raw depth, and 1.5e-5 with the code's random-intercept model. Clipping negative depths to 0 and then taking the log turns those cells into outliers near −6.9. Their number is not printed.

  I would rate this partially reproduced, or at least state that it hinges on the transform. An aside on the paper's statistics: the reported "Friedman F(2.7, 22.2)" matches pingouin's Friedman method "f" with n = 9 complete mice. That is not the chi-square version the notebook runs.

## 2. Text against the printed outputs

Nearly every number I checked in the Result cells, the Summary, the README and the attempt record's notes matches the outputs. The exceptions:

- **Cell 89 (Summary) and the README:** "the two published versions hold the same files" (also in cell 0: "the same 218 assets with the same blobs"). No cell prints this check.
- **Cell 89 and the README:** "stated as 51 frames/s for three mice where the spikes fit 51.7". A fit is shown only for Lamarr (cells 9 and 17) and Franklin day 10 (cell 9). Payne's rate is never fitted. The only evidence for Payne is the pooled "position end minus last spike" figure for all 51-frame/s sessions.
- **Finding 3 ("The sessions stored at 60 frames/s are sharpest at 60.01 to 60.09"):** cell 17 shows this only for the 99 decoded single-probe sessions. Curie, Lovelace and Noether are not fitted.
- **Cell 54 ("values move by less than 0.1 point" under the five seeds):** this is true across seeds. The seed values (14.42, 17.31, 15.08) differ from the main values (14.6, 17.5, 15.3) by about 0.2 because they are computed differently. The attempt record explains that difference; cell 54 does not.
- **Cell 69 and the ed4de notes:** these omit the convergence failures in cell 68.

The attempt record restates my round-1 reasons faithfully in its own words, claim by claim. That includes my partially_reproduced for fig1gh and my blocked (not run) for ed3jm and ed6jn.

## 3. Round-1 points

**Resolved**
1. Lamarr's depth sign: there is now a per-mouse geometry table, and the code's formula is used (cell 65).
2. The frame clock: the rate is fitted in every session, spatial information is printed per session, and the Fig. 2 values are shown at the stated rate.
3. Movement is decoded in all 114 sessions.
4. ed3bc: the paper's test is run, with the assumption stated.
5. Duration matching is now per mouse, with durations printed. TopHat is off by 17%, and on days 1 to 10 Lamarr is 495 against 377 ms, which is not stated. Exact matching gives the same pattern.
6. ed3e: the corrected variant has been run and the question asked.
8. Head-direction variance.
9. Cell 5.
12. Field smoothing across edges.

The decode check (cell 18, 99.93 and 99.97% of bins agree) and the counts of units by location are also done.

**Partly resolved**
- 7: ed3jm is run. ed6jn, the SWR share in ed5c and the ed10 parts are still not run, but they are honestly recorded.
- 10 and 13 are stated as deviations.

**Remaining points that bear on a conclusion**
- **Sample and choice sides (11):** this affects fig5bc, as explained in section 1.
- **fig3fg:** the inconsistent choice of test and the dependence on the transform (section 1).
- **ed4de:** the LRT rests on fits that did not converge.
- **Frame rate at 60 frames/s (new):** the rate is fitted on the first 600 s only, with the start time fixed. A constant video lag of about 150 ms would produce the same shift as a rate of 60.03. Applying that rate to a 45-minute session would then misalign the later part by about 1 s.

  The round-2 changes of outcome rest on this correction: ed3d, fig5-opposite-side-reward, ed8dg and ed3bc. The Methods' per-frame sync pulses make a rate error plausible, but the fit should also be run on the last 600 s, or with lag and rate fitted jointly.
- **Finding 1's inference:** this decides whether fig1gh and the CA1-only quantities are blocked (section 4).

## 4. Critical findings

Two findings are rated critical: numbers 1 and 3. Neither gives `versions` or `fixed_in`.

**Finding 1 (units on probe 0; cell 7, `finding-units-on-probe0`)**
- Cell 7 confirms:
  - All 50,728 unit references are to probe_0, and the highest electrode index is 382.
  - Curie's probe_1 lies in ENTm2 and VISpl5.
  - No unit in a dual-probe session is labelled MEC.
  - Lamarr has 851 units on day 7 and 577 on day 8, when it goes from two probes to one.
- Cell 7 does not show the key inference, "so the files hold units of both probes under probe 0 locations". The drop from 851 to 577 fits equally well with the dual-probe files holding only probe-0 units.
- If both probes' units are there, this is MEC units filed under the wrong area and nothing in the files shows it, so critical is right.
- If only probe-0 units are there, the MEC units are missing, which a user would notice: major, data_missing. In that case the CA1-labelled units (49 to 468 per session) would be usable, and fig1gh's CA1 half could be tested.
- On the outputs shown I would rate it major until a check settles it. One option: on Lamarr day 7, look for units with MEC-like spatial tuning that match the day-8 MEC units.

**Finding 3 (frame rate; cell 9, `finding-frame-rate`)**
- Cell 9 confirms Lamarr day 10 (0.323 → 1.035 bits/spike at 51.71) and Franklin day 10 (0.399 → 0.732), a drift of about 17 s, and positions running 6.8 to 131.2 s past the last spike.
- Cell 9 does not cover:
  - Payne, which is never fitted.
  - The 60.01 to 60.09 fits and the 59-frame/s sessions. These are in cell 17, decoded sessions only.
  - The Lamarr figures of 76.6/80.8% at the stated rate against 10.4/6.0% at the fitted rate. These are in cell 29, not the named cell.
  - The "about 1.4 s of drift" at 60 frames/s, which is extrapolated from a 600-s fit and not separated from a constant lag.
- Critical is right for the 51- and 59-frame/s sessions. Position and spikes are on different clocks, the files give only a weak sign of it, and taking the stated rate breaks the analysis (Lamarr decodes nonlocally in about 77 to 81% of bins). For the 60-frame/s part the statement should be limited to what the outputs show.
