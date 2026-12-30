# Ramírez-Haro, Moerel, Quek, Varlet & Grootswagers (2026) from OpenNeuro ds009134

Tests the EEG findings of [Ramírez-Haro et al. (2026)](https://doi.org/10.1167/jov.26.8.4) on
[OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0, the raw EEG of
27 participants with events (the paper analyses 29). The two online behavioral experiments are not in it.

| Claim | Outcome |
|---|---|
| Accuracy and reaction times in the two behavioral experiments (four claims) | Blocked: data missing |
| Inducer alignment can be decoded from 150 ms | Reproduced (149 ms), pooling partial and full images and smoothing as the authors' code does (assumed) |
| Category of partial images is above chance from about 100 ms | Partially reproduced: above chance, other onsets |
| Object identity of partial images is above chance from about 100 ms | Partially reproduced: above chance from 77 and 86 ms |
| Category decoding lasts with aligned inducers and drops with misaligned ones | Reproduced, on an assumed measure |
| Object decoding drops before 400 ms in both conditions | Reproduced, on an assumed measure |
| No effect of alignment on category decoding | Reproduced, on an assumed threshold and the Methods' 24 folds |
| The effect of alignment on object decoding is not sustained | Not reproduced, on an assumed threshold |
| Brief advantage of misaligned inducers for objects near 105 ms and after 200 ms | Reproduced |
| Objects are decoded about 50 ms before the illusion | Reproduced, on an assumed onset rule |
| Object and category decoding peak after the illusion is recognized | Partially reproduced: category only, on smoothed curves (assumed) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The one claim not reproduced is a matter of definition. The effect found, from 99 to 111 ms, is the one the paper
reports around 100 to 110 ms. The paper calls it not sustained without saying how long an effect must last. The effect lasts 13 samples (13 ms), and the
claims file's limit, from the authors' code, is 9. A reader was asked about this limit and kept it. With a limit of 14 or more
the claim would be reproduced; the notebook shows this as a variant.

Other choices matter too. Decoding alignment from partial images alone gives 177 ms, not 149 ms, so the first of these claims would be partially
reproduced, and the lead of objects over the illusion would be 90 to 101 ms on the Bayes factors. With the 12 folds of the authors' code
in place of the Methods' 24, category decoding shows two short runs of a difference, and the claim of no effect would not be reproduced.
The authors' code smooths the accuracies over 10 ms, which the paper does not say. Without smoothing, the alignment claim and the claim of no sustained
effect on objects would change (to not reproduced and to reproduced), and the claim about the peaks would be reproduced under one combination of readings.

An outcome is marked as assumed when another plausible reading of what the paper's text leaves open would change it, even if the choice made comes from
the authors' code, or when the claims file had to supply the measure.

Checks made on the data: every event used falls on a stimulus-onset trigger in the recording; the design has the paper's
counts of stimuli, repeats, sequences and conditions; no recording or stimulus order occurs twice; partial against full
images can be decoded after onset and not before in the group, and in every participant the best accuracy after onset exceeds the best before; each stimulus code stands for one named object; the preprocessing and decoding give the
values of MNE and scikit-learn in three participants; and each recording's size was compared with its header, which showed that sub-12 is cut short.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/ramirez-haro-2026-01.yaml`](../../attempts/ramirez-haro-2026-01.yaml).

- `reproduce_ramirez_haro_2026.ipynb`: the analysis. It takes about 20 minutes, most of it streaming and decoding 24 GB of EEG.
- `kanizsa_eeg.py`: reads the recordings into memory, preprocesses and decodes them, and computes the truncated-prior Bayes
  factors. Other notebooks on this dataset can import it.
