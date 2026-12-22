**Round 2 verification: Gonzalez, Voroslakos et al. (2026), DANDI:001695, attempt gonzalez-2026-01**

Cell indices count from 0 (M = `maze_subspaces.ipynb`, S = `sleep_membership.ipynb`, O = `odor_sessions.ipynb`). The claims file holds 39 claims. The attempt record gives 14 reproduced, 6 partially reproduced, 3 not reproduced and 16 blocked.

**1. Outcomes**

I disagree with one outcome:

- **fig5b-pre-sleep-near-zero should be not_reproduced, not partially_reproduced (S20).**
  - The claims file's reading (a) drops sessions for CA1-CA3 only. It keeps all 12 sessions for CA1-RSC, as the paper's S(11) implies.
  - The notebook applies `k >= 1` to both pairs, which gives n = 11 for CA1-RSC. Cell S19 itself notes that "the claim names this for CA1-CA3".
  - With all 12 CA1-RSC sessions, the CA1-RSC ripple test gives t = 2.09, p = 0.061. That is not significant, so the significance pattern fails, and with it the partial clause.

I agree with the other 22 tested outcomes, with these remarks:

- **fig1g reproduced (M20).** This follows the criterion, but it rests on reading (b) alone, and (a) and (c) go significantly the other way (p = 0.021 and 0.010). See the claims-file misreading below.
- **ed5a reproduced (M23).** It also holds under (a), p = 0.0039, so it does not depend on (b).
- **ed5b not reproduced (`assumed: true`, M26).** The assumption is stated, and it is reasonable, because the criterion fixes the across angle over significant dimensions. The outcome is fragile: the matched-dimension and first-dimension variants reverse it.
- **ed5c reproduced (M29).** The test uses n = 10 sessions where the paper has 12, and only the CA1 part holds.
- **fig2c reproduced (M38).** This rests on reading (b), which has no scale null. Under (a), the null mean is 0.258 against an observed 0.395.
- **fig3c partially reproduced (S14).** I accept this. My round-1 not_reproduced contradicted my own stated rule.
- **fig5b-post reproduced (S17).** The CA1-RSC ripple "absence" part passes at p = 0.052, which is borderline.
- **ed17d reproduced (`assumed: true`, S26).** The assumption is stated and reasonable. The p-values are 0.042 and 0.034.
- **ed15 not reproduced (S32).** S33 says the result "rests on the low-contamination form of Hill's measure", which the paper does not give. The outcome should carry `assumed: true`. CA1 medians of 0.13 to 0.22 also suggest the measure is not on the paper's scale.
- **The 16 blocked claims.** I agree, with one caveat: ed7 was run and then removed, so it was not simply "not attempted".

**Claims-file misreading (reported, not corrected).** Reading (b) of fig1g compares a half-session fit with the whole-session fit, which contains that half. The Results (paper line 33) describe "the same subspace when computed from separate portions of the recording (for example … first versus the second half)". That supports (a) and (c) only. Under those readings the main analysis fails fig1g, and only the first-dimension variant holds (M20: p = 0.010 and 0.033).

**2. Text against the outputs**

- **S12, and the record's note on fig3b-burst-more:** "CA1 and CA3 under all 8 readings (p = 6.6e-13 to 0.0010)". The smallest p in S11 is 1.5e-13 (CA1, reading b, 6 ms, per s).
- **The record's fig5b-pre note:** "Signs and significance pattern match under (a)". This holds only under the misapplied reading (point 1). The same applies to "only the last within tolerance": under the claims file's reading, the CA1-RSC NREM value (1.94) is the one within tolerance.
- **README:** "Time lags, RNN, … spatial weights (15 claims) | Blocked: not attempted". The record has 13 such claims (16 blocked, minus ed10d and the 2 Allen claims), and ed7 was attempted.
- **README:** "sleep_membership.ipynb … About 17 minutes". S32 prints a total time of 554 s, about 9 minutes.
- **README:** "odor_sessions.ipynb … About 37 minutes". O prints no total time; its last timestamp is 1211 s.
- **README:** the checks list "against the odor table". The check was made, but M5 and O14 say it was inconclusive. The README also lists "the canonical correlations against circular-shift surrogates" as a check, and no sanity cell shows one.
- **Finding 3:** "It also holds 8 NaN values" and "the other 14 … span about 4 to 117". M7 shows 4 NaN in x (M4 shows 8, presumably x and y), and the minimum is 2.40 (M03 20240623).
- **M0:** "`sleep_membership.ipynb` tests the sleep, membership and odor claims". The odor claims are now in O.

Every other Result sentence, both Summary sections and the other record notes match the printed outputs.

**My round-1 reasons in the record.** They are my words. Some have a parenthetical summary of a problem appended, and these are fair paraphrases. Two small issues:

- The fig1e reason now carries problem 5, but I had said fig1e was supported by the per-session results.
- The fig2d reason drops my clause "the smallest p possible with n = 6".

**3. Round-1 points**

Resolved:

- 1 (RSC population)
- 2 (`matched_angles` filling the subspace: fixed, and no comparison was affected)
- 4 (MUA as summed rates, trials taken from position)
- 5 for fig1e (shuffle null)
- 7 (stated deviations)
- From "could not check": the trials table (there is none), the clock check, ed5c without the cap, angles with matched dimensions, MUA from raw sums, and fig2c R per region and per session.

Remaining, bearing on a conclusion:

- **fig5b-pre.** The reading is applied against the claims file (point 1).
- **Clock offset in sub-M05 20240731 (finding 10).** This session's speed mask and trials are 6 s off, and it enters every novel-maze fit, so also the sleep and membership claims built on those fits. No outcome was recomputed without it or with the 6 s shift, and several outcomes are borderline: fig1g (b) p = 0.040, fig5b-post CA1-RSC ripples p = 0.052, ed17d p = 0.042 and 0.034.
- **Problem 3.** ed5b's outcome turns on the dimensions the window fits keep. fig1g holds only under reading (b), which the Results text does not support.
- **Problem 5 for fig2c.** Reading (b), the one accepted, has no scale null.
- **ed15** rests on an unflagged assumption about the Hill form.
- **Problem 6.** The surrogate seed check covers one session, in which k changes with the seed (M47). This is minor.

**4. Findings rated critical**

Only finding 10 (sub-M05 20240731: position and speed are about 6 s off the spike clock) is rated critical.

- It names M8 (`finding-position-clock-offset`), and M8 shows what the finding states:
  - Spatial information peaks at +6 s, 0.543 against 0.139 at zero shift.
  - sub-M05 20240730 peaks at +1 s.
  - The CA1 ripple ratio peaks at 0 in both sessions (4.96 and 5.57).
- M4 agrees on the coarser grid: the peak is at +5 s, while the other 17 maze epochs peak between −0.25 and +1 s.
- The finding gives no `versions` or `fixed_in`.
- One point is not shown directly: that speed shares position's timestamps. It is plausible from the file layout (M6).
- `critical` is the right rating: signals sit on different clocks, nothing in the file marks it, and speed thresholds or place-field analyses that take the timestamps as given come out wrong for that session.
