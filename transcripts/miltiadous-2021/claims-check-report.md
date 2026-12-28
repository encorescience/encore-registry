**Checker:** `claims/miltiadous-2021.yaml: 15 claims, 13 quotes, 0 statistical values, 0 problems` (same result before and after my edits).

**Ready:** yes, `ready: true`. The statements, quotes, sources and expected values match the paper, and each main finding has a claim. I recomputed the figures derived from Tables 2 and 3, and they hold. No claim id, statement or expected value changed.

**Changes**
- **Header M1 (channels):** using all 18 derivations is now a variant that cannot decide an outcome. The paper fixes 17 channels and 137 headers.
- **Header, tolerances:** the rule now says that the Table 1 means use the SDs given in Table 1.
- **`lopo-adftd-low-accuracy`:** the 9.9 bound comes from the lowest AD/FTD SD (11), not the lowest in Table 3 (5.8). I corrected the wording and left the bound as it was.
- **`lopo-adftd-ftd-called-ad`:**
  - The weak reading, a tendency without "most", now gives at most partially reproduced, because the paper says "most FTD cases".
  - The Table 2 comparison is now marked as supporting the claim only if AD is the positive class.

**Open**
- **Figure 1 is unchecked:** PubMed Central asked for a CAPTCHA and two other addresses refused the image. What the file says about filter order, FFT and "Spectrum Average" rests on the first reader. I did confirm Equations 1 to 4 in the Europe PMC XML, and the Weka options in Weka's documentation.
- **Band energy:** the file puts the reading from Figure 1 (FFT amplitude) first, but the text is closer to band-pass filtering and then energy. I kept the order; the author must weigh this if the readings give different outcomes.
- **Not fixed by the paper:** these are named in the file with readings or stated assumptions:
  - which 17 channels were used
  - the "maxFolds" setting and the other classifier settings
  - how held-out participants are paired
  - the positive class for AD/FTD
- **Participants:** the paper gives no identifiers, so its 28 participants may not be identifiable in a larger dataset.
- **Judging bounds:** the bounds for "almost all", "far above", "low" and "high", and the rules for partial reproduction, are the file's choices, not the paper's.

Nothing was committed or pushed.
