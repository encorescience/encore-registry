**The claims file for `peterson-2020` is ready for an attempt (`ready: true`).** I corrected it and added the `checks` entry. Nothing is committed.

**Checker:** `claims/peterson-2020.yaml: 16 claims, 16 quotes, 0 statistical values, 0 problems`

No statement, quote, source, expected value or tolerance needed changing. I recomputed the accuracy thresholds: 85/150 is 56.67% (printed as 56.66%) and 90/160 is 56.25%. I also read the linked code at the commits the file gives.

**Changes**
- **Header, subjects:** the paper counts 12 subjects and loses two, while the repository has 13 identifiers and loses three. Both keep 10. The file now says the accounts differ.
- **Header M7 (cross-validation):** fitting every learning step on the training folds was credited to the paper, which does not say it. It is now named as the usual meaning of cross-validation.
- **Header O5 (GSDA settings):** features were said to be standardised. The code scales them to unit length, and one reading's penalty bound depends on that scale. This is the correction most likely to affect results.
- **`emg-one-subject-excluded`:** I removed the "both channels" reading, which neither the paper nor the code supports. I also added how the code computes the rest envelope.
- **`fig7-filter-removes-50hz` and `fig7-50hz-noise-2-to-4-times`:** the criteria now say that their measures and decision rules are this file's choice.
- **`fig11-kviq-no-correlation`:** the criterion now says which accuracies enter the correlation when the readings differ.

**Still open**
- **CSP toolbox (RCSP):** I could not download it, so what M4 and O2 to O4 say about its files was not rechecked.
- **Reference [26]:** the file says it could not be read, and I did not try again. The GSDA settings behind the PFBCSP and PTFBCSP accuracies are therefore readings from the first author's other code, not the paper's stated method.
- **Figures 9 to 11:** no PDF was supplied, so per-subject accuracies, maps, and R and p values could not be compared.
- **Simultaneous EEG and EMG:** the paper also reports that both could not be acquired at once. I added no claim, because it is a practical limitation with no measure.
