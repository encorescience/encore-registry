**Round 3 verification: Gonzalez, Voroslakos et al. (2026), DANDI:001695, attempt gonzalez-2026-01**

I count from the claims file and the attempt record directly. The claims file holds 39 claims, and the record has 39 outcomes: 14 reproduced, 6 partially reproduced, 3 not reproduced and 16 blocked. Two outcomes carry a `proposed` change, and I reviewed only those two. Cell indices count from 0: S is `sleep_membership.ipynb` and M is `maze_subspaces.ipynb`.

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| fig5b-pre-sleep-near-zero | not_reproduced | Yes | | See point 1. |
| ed17d-ca1-ca3-aligns-after-maze | partially_reproduced (`assumed: true` kept) | Yes | | See point 2. |

**1. fig5b-pre-sleep-near-zero: I agree with not_reproduced (S20, with S17 and S35).**
- **Data.** S20 tests the per-session pre-maze values from S17's table, which comes from the sleep covariance matrices of the maze fits.
- **Readings.** The readings now follow the claims file: (a) drops sessions with no significant dimension for CA1-CA3 only, and (b) keeps all 12 sessions for both pairs. The old (a′) is kept but labelled as a variant against the claims file.
- **Both readings fail the criterion:**
  - Only one t value of four is within tolerance (CA1-RSC NREM, 1.94 against 1.95), so the reproduced clause fails.
  - The signs match, but the significance pattern does not: CA1-RSC ripples give t = 2.09, p = 0.061. The partial clause therefore fails too.
- **Clock-offset check (S35).** With sub-M05 20240731 corrected for its offset, CA1-RSC ripples give p = 0.051. Without the session they give p = 0.053. The outcome is the same either way.
- **No result-seeking.** The change lowers the outcome and follows my round-2 point.
- **Minor.** Reading (a) gives n = 11 for CA1-CA3, where the paper's S(9) implies 10. The record reports this, and it does not change the outcome.

**2. ed17d-ca1-ca3-aligns-after-maze: I agree with partially_reproduced (S26, S35, M8, M47).**
- **The correction is justified.** M8 shows the session's spatial information peaking at +6 s. M47 refits it with the behaviour timestamps moved 6 s earlier (`subspace.py:128-130`), and spatial information then peaks at 0 s (0.543). I accept the corrected fit, for three reasons:
  - The correction is made on the data, not chosen for a result.
  - It is applied to every claim in S35.
  - Per S36, it changes no other outcome in this notebook.
- **Results with the corrected session (S35):**
  - The main test (CA1 weights) gives post smaller in 8 of 12 sessions, p = 0.052, so it fails p < 0.05.
  - The partner-weight variant named in the criterion holds: 9 of 12, p = 0.034.
  - The CA1-RSC part holds: p = 0.68 and 0.27.
  - The angle code in S35 matches S26's.
- **Why partial.** The criterion defines only a reproduced clause. My stated rule from round 1 is to use partially_reproduced when a multi-part criterion holds in some parts. Here the CA1-RSC part holds and the CA1-CA3 part holds only in the variant, so partial fits that rule.
- **Remaining caveats:**
  - Without the session, both CA1-CA3 tests fail (p = 0.083 and 0.054, n = 11).
  - The outcome sits at the 0.05 boundary either way (0.042 as given, 0.052 corrected).
  - The sleep subspaces' number of dimensions is still an assumption, so `assumed: true` remains correct.
