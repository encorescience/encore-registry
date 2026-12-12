**Verifier report, round 2: liao-2023-02 (DANDI:000540, version 0.230515.0530)**

The claims file has 31 claims. The attempt record gives 23 reproduced, 2 partially reproduced, 6 not reproduced and 0 blocked. My count is 22 reproduced, 2 partially reproduced and 7 not reproduced, because I disagree on two claims. Cell indices below are 0-based in the re-executed notebook.

## 1. Outcomes

I agree with the record on 29 of 31 claims. The two disagreements:

- **fig2d-yaw-lag-difference.** The record says partially reproduced (assumed). I would give **not reproduced**.
  - The partial outcome needs a correction that is not among the criterion's readings: subtracting each rat's random-time average (cells 32, 35).
  - Under the criterion's own readings (cell 35, rows 0–2 and 18–20) the differences are −12.6 to +0.8 ms. The only positive value is +0.8 ms. It comes from the sign-at-onset split, which the record itself shows is biased, and it is below the 2 ms sampling.
  - After the correction, the CCW difference changes sign across the five seeds (−12.5 to +3.7 ms).
  - In cycle units the corrected CW peaks are −0.30 cycle in foraging and −0.35 in rearing (cell 32, rows 16 and 20). So much of the +14.4 ms comes from the longer rearing sniff period, not from a change of phase.
  - No peak is close to onset, so the lag being compared is not the one the claim describes.
  - The assumption is stated, and as a bias control it is reasonable. But it does not carry the claim.
- **fig5b-neck-phase-shifts.** The record says not reproduced (assumed). I would give **partially reproduced**.
  - The claim's own criterion says "under one reading of P and C".
  - Under C(b) with reading a, three shifts are within tolerance (SM 0.978, CM 0.967, CT 0.455) and CT is in phase with SP and BC (cell 58). That meets the partial rule.
  - Adopting C(a) because figure_5_B.m uses it overrides that wording. Opening comment C ("the outcome is the one both give") does not say what to do when the two readings disagree; the claim-specific criterion does.
  - This is an internal inconsistency in the claims file, not a misreading of the paper. The reader should resolve it.
  - The result is fragile: CT clears its bound of 0.45 by 0.005 π.

The other assumptions:

- **fig6bc-two-yaw-clusters**, pi/8 bins adopted (cell 93): stated and reasonable. The pi/8 density has two clear humps (CW 0.214 and 0.290, trough 0.057; CCW 0.228 and 0.247, trough 0.112). At finer bins the "two largest local maxima" rule picks up noise inside the expiratory hump. I agree with reproduced.
- **fig2d-yaw-locked-both-states**: I agree with not reproduced. In foraging the CW+CCW sum, which has no split bias, has a peak near onset above 2 SE. It is 13.1 to 20.6 deg/s uncorrected (cell 30) and 13.3 to 20.7 corrected under the claim's seed (cell 32), with a five-seed minimum of 12.9.

## 2. Text against outputs

Nearly every number in the Result cells, the Summary, the README and the record's notes matches the printed outputs. Exceptions:

- **Cell 33 and the record's notes for fig2d-yaw-locked-both-states.** "CW and CCW are still locked in all four state and frame combinations". After correction, the nearest peak is within a quarter cycle of onset only in allocentric rearing (cell 32, `near` column). Elsewhere the "modulation 18.6 to 114 deg/s" is taken from the largest value within a quarter cycle of onset, which is not a local peak. So locking in the criterion's sense ("a peak … near the onset") holds only for allocentric rearing. The outcome is unchanged.
- **Cell 36 and the record's notes for fig2d-yaw-lag-difference.** "Foraging lags rearing by +14.4 ms (CW)…, so … the criterion's partial outcome applies." The numbers are right; the inference is the disagreement in section 1.
- **Cell 59, Summary and record notes for fig5b-neck-phase-shifts.** "The outcome rests on adopting C(a)." This conflicts with the criterion, as in section 1.
- **README and Summary (cell 114).** "The counts of rats, implants, trials and coherence segments … match the paper almost exactly". This is too broad:
  - The fig2d trial counts (254 and 471) were not matched (cell 38).
  - The onset counts are 2.3 to 4.5 times the legends' (cells 62, 65). The Summary mentions this elsewhere; the README does not.
- **README.** "(about 15 minutes)". Cell 1 prints a load time of 8.8 min.

The verifications block states my round-1 reasons accurately and in substance in my words. Problem 8 (rat counts 16 against 17, and 32 against 31) is not carried into any claim's reason. It appears only as a deviation and in cell 33.

## 3. Round-1 points

**Resolved:**
- Problem 1: the bias is measured on random times and synthetic noise, and a control is applied (cell 32).
- Problem 2: C(b) is run for every coherence claim with breathing (cells 41, 44, 55, 58, 74).
- Problem 3: figs3g now has the pooled reading, the script's normalisation, the CODE_RT session types and the d7 skip. The CT curves are shown to be flat (maxima 0.009 to 0.092), which explains the lag disagreement.
- Problem 4: fig6bc is run without the inter-peak-interval rule and with 10° bins.
- Problems 5, 6, 7 and 13: the missing readings and counts are added.
- Problems 9, 11 and 12: now disclosed in the text.
- Problem 10: the sum is now tested as a peak near onset.
- Code provenance: the code-sources cell (cell 7) prints the README hash and the script lines, and confirms that EMG_MAP, FIG5_CHANNELS and CODE_RT equal the repository's.

**Remaining that bears on a conclusion:**
- The fig2d-yaw-lag-difference outcome (section 1).
- The fig5b-neck-phase-shifts outcome, which depends on the conflict between the claims file's opening comment C and the claim's criterion. The reader should settle this.
- Thermocouple polarity is still only made plausible, not tested. Inspiration takes 0.31 to 0.38 of a cycle (cell 5). Every phase claim (fig2e, fig5a, fig5c, fig6bc, fig6de) rests on it.
- fig6bc depends on bin width. Checking for a local maximum in the inspiratory half of the cycle at pi/16 bins would firm it up.

## 4. Critical findings

No finding in the attempt record is rated `critical`.

One minor-rated finding fits the definition of critical. **Finding 3** (an uncorrected, undocumented 9.5 ms sensor delay in columns 9 to 35) describes "signals on different clocks" that nothing in the files shows. However:

- It names no `notebook` or `output`.
- No printed output shows the offset in the data. The only clock check is a 1 s shift contrast (cell 5), which cannot detect 9.5 ms.
- The 9.5 ms value comes from the authors' code, and `liao2023.py` applies it.

I would rate it critical once a cell shows the offset, for example a head-velocity against breathing or EMG lag with and without the shift. As recorded, it is unsupported at any rating.

Finding 1 (major) is shown by cell 8, and finding 2 (minor) by cell 9. Both ratings fit.
