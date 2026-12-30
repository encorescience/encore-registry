**Round 1 is answered: no outcome changed, and all 20 claims stay `reproduced`.** The verifier agreed with every outcome and found no problem that affects a conclusion. The entry re-ran from a clean environment in 311 s, and its check and the record's schema check pass.

## Added
- **Detector re-run:** I ported the authors' CCEP detector and ran it on every stimulated pair of all 13 patients. It returns all 8,733 deposited responses and no others, two of them one sample away.
- **Methods' version:** I also ran the baseline and reference as the Methods describe them. This finds 96.5% of the deposited responses.
- **Claims on other effective networks:** each claim that uses the effective networks was recomputed on three variants.
    - **No visual check:** the structural and effective degree correlate in 6 of 13 patients, not 9. The effective degree no longer predicts the structural degree (0.050, p = 0.19). The Methods never mention this check. The claims file makes the checked responses primary, so the outcomes stand, and the dependence is now stated.
    - **Methods' baseline and reference:** the betweenness counts differ from the paper's. The median effective density also leaves its tolerance if the responses only this version finds are kept.
- **Node order:** the match with Figure S1 is now tested under small row swaps. It supports the assumed order but does not prove it.
- **Smaller outputs:**
    - the probability the Jaccard test covers
    - pairs that did not get ten pulses
    - a bar-by-bar comparison with Figure S3

## Corrected
- The conclusions now say that `network-density` holds only with medians, and `soz-share-of-nodes` only if patients 9 and 13 count as having no onset zone.
- "Reproduced" is now defined as following from the authors' deposited networks, not from repeated tractography.
- Four findings about the paper were added at the end of the list:
    - the undocumented visual check
    - the baseline and reference mismatch
    - averages that mix two currents, or use 12 pulses
    - misprinted axes in Figure S3

## Not done
- **Structural networks and contact volumes:** they cannot be rebuilt, because the images are not in the dataset.
- **Visual ratings:** they were a person's judgement and cannot be repeated.
- **Figures 4, 6 and 7A:** their per-patient values were not compared, because the images were not supplied.
- **Mixed-current averages:** I did not test their effect on the networks.
- **Reader questions:** none were added, as the verifier found no misreading in the claims file.
