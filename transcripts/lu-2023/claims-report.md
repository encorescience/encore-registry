I wrote `claims/lu-2023.yaml` with 23 claims. The quote checker reports 0 problems. A second reader has not checked it yet.

**Text read**
- **Paper:** the PubMed Central full text (PMC10711494, main text and STAR Methods), the supplement PDF (Figures S1 to S3), and Figures 1, 2 and 4 as images.
- **Code:** the scripts on OSF `unhzm`, plus the defaults of NeuroRA, the toolbox they call. I read NeuroRA 1.1.6.4, picked by date because the paper gives no version.
- **Not opened:** the EEG data, the authors' `EEGdata.zip` and their stored results. Of the dataset I saw only its archive title and version.

**Claims**

| | Count |
|---|---|
| With a quote | 21 |
| Read from a figure (`inferred`) | 2 |
| With statistics | 15 |
| With a criterion | 23 |
| With expected values | 14 |

Eight model-to-EEG claims need outside inputs (the stimuli and VGG-Face weights). One claim, the 307 PCA components, uses no EEG. The rules for judging time windows (10% tolerance on each edge) and for partial reproduction are mine, because the paper gives no uncertainty.

**Details left open, with readings named**
- **ICA:** the algorithm and the component choice are not given. Use the EEGLAB default, or the authors' own epochs.
- **Filter:** its design and order are not given; a standard choice is stated.
- **Smoothing of decoding accuracies:** the code smooths by default and the text doesn't mention it. Both are named.
- **"p < 0.01":** it is either the threshold per time point (as in the code) or the p-value of the cluster.
- **Fatigue parameters:** α and β are swapped between Equation 1 and the parameter section. Read them by meaning (better supported) or by symbol.
- **Model steps:** readings are named for the node count, how PCA is fitted, and how layer 16's negative values are ranked. The code has two parameter sets; the Methods' single set is followed.
- **Networks:** the VGG-Face version, image preprocessing and random initialisation are not given. Standard choices are stated, with several seeds to be shown.
- **Smoothing of similarities (Figure 4A):** with or without.

**Conflicts in the paper**
- **Scrambled faces, New vs. Immediate:** the text says decoding lasts to 1500 ms, but Figure 2A shows it ending near 1060 ms. Both are readings.
- **Figure 4A:** the legend names a cluster test, but the scripts that draw it use uncorrected t-tests on smoothed values. The legend is followed and the code is a variant.
- **Repeats:** the Methods say 100 decoding iterations and 5000 permutations; the code uses 10 and 1000. The Methods are followed.

**Missing**
- The `dcnn/` scripts, which extract the network features and apply the Fatigue and Sharpening models, are listed by the authors but not deposited. All eight model-to-EEG claims rest on them.
- There is no preprocessing script and no address for the VGG-Face weights.
- The paper gives no measure for "most pronounced", "minimal", "more substantial", "extensive" or "weak", so those criteria use quantities shown in the figures.
