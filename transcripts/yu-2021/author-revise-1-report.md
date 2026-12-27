I've revised `yu-2021-01` after verifier round 1. No outcome changed, but following up one of the verifier's requests turned up a new, serious problem in the dataset. The entry re-ran with `tools/entry.py all`: 0 errors, notebook passed in 74 s.

## Outcomes
The verifier agreed with all 48 outcomes, and that is recorded claim by claim under `verifications`: 9 reproduced, 1 partially reproduced, 3 not reproduced, 35 blocked.

`fig5gh-sshk43-no-effect` stays partially reproduced. Its conclusion now gives both results: regular-spiking units (RSUs) have p = 0.0215 on each unit's own trials and 0.382 with the deposited script as written. It also says this is not good evidence either way.

## New critical finding
The verifier asked whether other spike times had been rescaled. They had, in every file:
- **What is wrong:** times before and after onset are on different scales, with a ratio of 0.9, 0.8 or 0.741. The shortest intervals and the firing rate both shift at time 0 by about the same ratio.
- **Effect on SSHK_43:** the scale goes with pulse repetition frequency, so its rates can't be compared across frequencies as deposited.
- **Effect on Figure 5a and 5c:** the time scale I restored is an assumption. On it, most of the tFUS response comes after 60 ms, near the end of the 67 ms of ultrasound. Using only the first 67 ms, the interaction disappears and the RSU effect is weak or absent.

I show restored-time results as variants only; they decide no outcome. Round 2 should review this finding and its critical rating.

## Added or corrected
- **Printed in the notebook:** the deposited scripts and README, p-values for each animal left out, and exact and approximate post hoc p-values.
- **Extra checks:** a search for copies across animals (none found), the pairs within one recording, and the time-locking tests without the 76 copied units.
- **Conclusions:** they now name the animals that the no-effect results depend on, and say that matching the deposited labels is circular.
- **Question for a reader:** the Figure 5e–h legend mentions a Bonferroni correction that the claims file omits (`questions/yu-2021.yaml`).
- **Question for the paper's authors:** how the spike times were scaled, recorded as a finding.

## Not done
- **Source Data and Supplementary Information:** not read. The supplement was not supplied, and the journal's site still returns 503.
- **Late tFUS response:** still unexplained; the rescaling does not account for it.
