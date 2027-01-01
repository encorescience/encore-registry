Round 1 is answered and recorded. No outcome changed: the verifier gave the same outcome as the record on all 34 claims (18 reproduced, 4 partially reproduced, 4 not reproduced, 8 blocked). The entry ran cleanly in 371 s with no check errors, and I looked at every plot I added or whose data I changed.

## Corrected
- **GRIN2B-424 repair:** the factor was too coarse. It is now 1.02396, and no constant offset is left on either day.
  - The 2 s offset the verifier saw came from rounding the factor to 1.024.
  - Overlap with the lab's detector rises from 0.45–0.53 to 0.71–0.86.
  - The three outcomes that depend on the repair are unchanged.
- **Spectral channel:** the notebook no longer says the paper names `S1_Tr_R`. The paper only says "one representative channel".
- **Scorer's channel:** 375 and 404 were scored on a different channel each day. The report missed this, and the variants now follow the day.
- **Figure S5B:** the text now says the outcome covers the Het value only and that the test was not blind.

## Added
- **Spectral variants:** other baselines, slope-step readings and minimum epoch counts, plus runs without 132, without 139, and with each Het left out.
- **Spectral grid:** each of the four spectral claims is now judged under 64 combinations of settings. No combination reproduces more than two of them, and the notes say these outcomes depend on the method.
- **Checks:** SWDs that follow another SWD epoch, lost samples on each channel, and the statistics functions against other implementations.
- **First author's code:** I found a public analysis repository by one of the paper's first authors ([melissafasol/GRIN2B](https://github.com/melissafasol/GRIN2B)).
  - It plots channel 2, `M2_anterior_R`, where Figure 4C would be reproduced.
  - The paper does not link this code, so I used it for variants only.
- **Record:** five questions for a reader in `questions/hristova-2025.yaml`, and one new finding at the end of the list, on the unclear normalization.

## Not done
- **Spectral outcomes kept:** the claims file fixes the channel and baseline and omits the slope step. I kept its method and asked a reader about all three.
- **WT side of Figure S5B:** it cannot be tested, because only one WT has such an SWD.
- **Detector port:** I did not compare it with the lab's own code, which the verifier also could not check.
