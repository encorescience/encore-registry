The round 1 revision of `pagan-2025-02` is done, and no outcome changed. The count is still 17 reproduced, 3 partially reproduced, 2 not reproduced and 1 blocked, and the verifier gave the same outcome on all 23 claims. The entry ran clean from start to finish in 29 minutes, its checks report 0 errors, and the main conclusions match the executed numbers.

## Outcomes now marked as resting on an assumption
- **`ed3g-halfsplit` and `fig5d-behaviour-neural`:** the paper's Methods describe a plain ridge fit, while its code penalises differences between neighbouring weights.
    - I kept the code's form because the claims file fixes it and it reproduces the paper's saved weights to within 0.004.
    - With a plain ridge, both claims would be partially reproduced (r = 0.687 and r = -0.606). The notebook shows this for all five seeds and for fixed weights.

## Corrected
- **`fig5c-engineered-rnn`:** the neural index now uses the fixed point the paper's code uses. Location gives r = -0.927 and frequency 0.061. The pooled correlation is -0.070; it was -0.626 at the earlier fixed point, so the verifier's negative pooled value came from the uncorrected indices.
- **Plain ridge grid:** it was too narrow. It now runs from 0.1 to 1000 and contains every chosen weight.
- **`fig1e-choice-axis`:** the text now quotes the paper's attribution of the 81.3% to targeted dimensionality reduction (TDR). A cleaner TDR test matches only the first of the two values.
- **`neural-link`:** now described as a failure of the matching rule, not of the link between cells and sessions.

## Added
- **`ed4-bilateral-fof-impairs`:** all 42,596 laser epochs were on at 25 mW, so none needed excluding.
- **`fig1f-irrelevant-encoded`:** tests on FOF rats only and without P100 show that the result leans on P100.
- **`fig5d-behaviour-neural`:** permuting whole rats gives p = 0.008, and the published kernels do use first-half pulses.
- **`ed2g-learning-2-5-months`:** a variant using the smoothed index still supports the claim. I added a question for a reader, because the paper's code smooths the index and the criterion does not.
- **Findings:** three new ones, all about the paper, added at the end of the list.

## Not done
- **`fig3a-trained-rnn-svm`** stays blocked as `not_runnable`. The verifier suggested `data_missing`, but the protocol does not allow that for `elsewhere` claims. One network takes more than an hour to train, so a smaller sample does not fit either.
- **`choice-axes-parallel`:** the per-rat angles are printed only in the figure image, so I could not compare them. The permutation test against 0 was not run, as the criterion says.
- **The three optogenetic rats** remain unidentified, because the paper marks them only by label colour in a figure.
- **Session count in the claims file header:** it says 16,115, which belongs to the older dandiset version. The notebook now says so, and I left the claims file alone.
