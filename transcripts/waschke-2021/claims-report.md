I've written `claims/waschke-2021.yaml` with 37 claims. The checker reports 0 problems when it is run on the main text plus the text of the two supplementary tables. On the main text alone it flags 14 values, because those are printed only in the supplements.

## Text and code read
- **Paper:** the full text as served by PubMed Central (PMC8585481), with Methods and all legends, plus Supplementary files 1 and 2 (the Cz and Oz model tables).
- **Code:** the paper's OSF code component (75tqe, all files at version 1), under parent project xchkq. It covers the spectral fitting, attention and tracking statistics, model comparisons and partial least squares (PLS).
- **Not in the code:** preprocessing, computing the spectra, event-related potentials (ERPs), temporal response functions (TRFs), fitting the stimulus exponents, and the anaesthesia analysis.
- I saw the OSF data components by name only and opened none of them.

## Counts
| | Claims |
|---|---|
| Total | 37 |
| With a quote | 35 (the other 2 are supplementary tables, marked `inferred`) |
| With statistics | 27 |
| With a criterion | 37 |
| With expected values | 8 |
| On data elsewhere | 4 (anaesthesia, Zenodo 10.5281/zenodo.806176) |

## Likely error in the paper's code
In both ANOVAs, on exponents and on alpha power, the script swaps the attention and region columns and does not centre them. The printed "main effect of attention" is therefore probably a different term. That would explain why it nearly equals the interaction (F = 12.98 and 12.91; 20.3 and 20.4). The criteria follow the Methods, and the code's version is a variant.

## Details left open, with the readings named
- **EEG preprocessing:** components and trials were rejected by eye with no list given, so the authors' preprocessed data is preferred if it exists. Spectral resolution is 0.5 Hz (Methods) or 0.25 Hz (code).
- **Anaesthesia:** the five electrodes appear only in a figure inset (two readings). The unit permuted is participant means or 5 s epochs; with five participants, swapping means cannot give the reported p < 0.0009. The paper also gives both five and four participants per drug.
- **Accuracy:** all trials, or only those kept after EEG rejection. What counts as "correct" is not defined.
- **ANOVAs:** mixed model or repeated measures.
- **Cluster test:** attention residuals or regression coefficients.
- **Tracking split by attention:** regression fitted within each condition or over all trials.
- **ERPs:** the time range, and voltage or current density.
- **Model comparisons:** the compared models have equal numbers of parameters, so the likelihood ratio test has no degrees of freedom. Two readings are given.
- **TRFs:** electrodes, ridge parameter, lags, scaling, and how individual tests are summed up.

PLS is a disagreement, not a gap: the Methods and code define the behavioural measures differently, so the code's version is a variant.

## For the second reader
- **My own cutoffs:** where the paper gives none, I set the cutoff and in most cases labelled it as the reader's. Examples are three of four auditory electrodes, two of three visual electrodes, and the scalp fractions for the anaesthesia maps.
- **Electrode names:** the code gives the tracking electrodes only as channel numbers. I read them as FC2, Cz, C1, C2 and Oz, O2, POz from the usual cap order, which should be checked against the recordings.

## Missing from the paper
- No PDF or figures were supplied, so anything shown only in a figure was not read.
- The stimulus exponents and behaviour are in separate OSF components (6sntb, asv7p). The author may need them if ds004010 lacks them.
