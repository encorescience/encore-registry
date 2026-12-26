I wrote `claims/mikkelsen-2017.yaml` with 21 claims, and `tools/claims_check.py` reports 0 problems. **Figure 6, the confusion matrices, could not be fetched**, so the three claims that rest on it need a check against the image.

## Text read
- **Main text:** the open access article from Europe PMC (PMC5606130), with Methods, legends and Appendices A and B. There is no separate supplement, and no PDF was supplied.
- **Fetched from outside `paper/`:** the article's XML from Europe PMC, because the text file had lost the equation for the three derivations. I also fetched the images of Figures 3, 4, 5, 7 and 8 from the publisher.
- **Not seen:** Figures 2 and 6, because the publisher's server returned errors.
- **Code:** the paper links none; it is available "upon request".
- **Dataset:** I looked only at its archive title.

## Claims
| Field | Claims |
|---|---|
| Quotes | 18 |
| `inferred` notes (Table 2 numbers only) | 3 |
| Statistics (the paper reports no tests or intervals for its findings) | 0 |
| Expected values | 14 |
| Criteria | 21 |

Figure 4 prints no numbers, so I measured its values from the image, to about 0.005 in kappa.

## Details the paper leaves open
- **Contiguous test sets in Total:** either 20 blocks cut from the pooled sequence (best supported), or one block per subject in each set.
- **Features drawn at each tree split:** the square root of the number of features, or all 99.
- **Spindle and wavelet features (F32, F33):** wavelet settings and signal units are missing. The readings are microvolts with a wavelet centred at 11 to 16 Hz, or both features left out.
- **Electrode rejection:** power averaged over the whole recording, or over scored epochs only.
- **Figure 3a:** all epochs pooled, the mean over subjects, or single subjects.
- **Sleep-wake result (0.94 and 0.52):** sleep or wake as the positive class. The abstract says sleep, but Figure 4's numbers fit wake.
- **"Identified very well" (NREM2 and NREM3):** no threshold is given, so I set two rank-based readings.
- **Neighbour effect:** the 6-point average could be over five-stage results pooled, over all stage counts, or per subject.
- **Extrapolation to 30 subjects:** kappa pooled or averaged per subject, and 30 or 29 training subjects.
- **Feature elimination:** the 20 parts contiguous or random.
- **Standard choices:** filter design, random seed and leaving out unscored epochs.

Some partial-outcome rules, and the order tests for Figures 3a and 6, are my own because the paper gives no measure. The second reader should look at these closely.

## Missing from the paper
- **Feature definitions:** 21 of the 33 are only in reference 15, and F26 is only in reference 32.
- **Extrapolation procedure:** it is only in reference 29.
- **Other gaps:** the list of known bad electrodes, the sleep questionnaire answers, and the subject and time of the events in Figure 3b.
- **Inconsistent rejection rate:** the paper says 14 of 72 electrodes (19%), but its own Table 2 implies 14 of 108 (13%). The claim is judged on the count of 14.
