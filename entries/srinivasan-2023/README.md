# Srinivasan et al. (2023) from dandiset 000167

Tests the findings of [Srinivasan et al. (2023)](https://doi.org/10.1371/journal.pbio.3002206), "Effects of
stochastic coding on olfactory discrimination in flies and mice". The mouse claims use
[DANDI:000167](https://dandiarchive.org/dandiset/000167/0.220928.1306), two-photon calcium imaging of piriform
cortex in five mice, 80 trials of 10 odors each. The fly claims use the recordings the authors deposited on
[Zenodo](https://doi.org/10.5281/zenodo.8166598), and the model claims a port of their circuit model.

| Claim | Where | Outcome |
|---|---|---|
| mouse-odor-name-link | S1 Data, sheet fig1f (names), and S12 Data, sheet figs6b (response sizes of single trials) | Reproduced, on an assumption |
| mouse-fig1f-per-trial | Results, Mouse, paragraph 2 | Reproduced, on an assumption |
| mouse-fig1g-across-trials | Results, Mouse, paragraph 2 | Reproduced, on an assumption |
| mouse-fig1h-size-reliability | Figure 1H | Reproduced |
| mouse-table-e-fractions | Results, Mouse, paragraph 2 | Reproduced, on an assumption |
| mouse-table-e-exponents | Table E in S1 Text, columns exp. fit, a and b, rows 163, 7, 8 and 9 | Reproduced, on an assumption |
| mouse-fig2e-reliability-gamma | Results, Cell reliability, response size, and odor specificity levels lie on a continuum, paragraph 2 | Reproduced, on an assumption |
| mouse-fig2f-size-gamma | Results, Cell reliability, response size, and odor specificity levels lie on a continuum, paragraph 3 | Reproduced, on an assumption |
| mouse-fig2g-overlap-gamma | Results, Cell reliability, response size, and odor specificity levels lie on a continuum, paragraph 4 | Reproduced, on an assumption |
| mouse-fig2g-overlap-low | Results, Cell reliability, response size, and odor specificity levels lie on a continuum, paragraph 4 | Partially reproduced |
| mouse-fige-overlap-similar-vs-dissimilar | Fig E in S1 Text, panels D and E, legend | Reproduced, on an assumption |
| mouse-fige-similarity-uniform | Fig E in S1 Text, panel F, legend | Reproduced |
| mouse-figf-mixed-reliability | Fig F in S1 Text, panels B and E | Partially reproduced, on an assumption |
| mouse-figb-variability | Methods, Fig B in S1 Text, paragraph 2 | Reproduced |
| mouse-figb-sd-signal | Fig B in S1 Text, panel D | Reproduced |
| figb-mouse-more-variable-than-fly | Fig B in S1 Text, legend title and panel B | Reproduced, on an assumption |
| mouse-figc-unreliable-decorrelated | Fig C in S1 Text, panel F | Reproduced |
| mouse-fig4e-overlap-similar | Results, Reliable and unreliable cells encode different amounts of odor information, paragraph 6 | Reproduced |
| mouse-fig4g-overlap-dissimilar | Results, Reliable and unreliable cells encode different amounts of odor information, paragraph 6 | Partially reproduced |
| mouse-figd-class-sizes | Fig D in S1 Text, panel E, legend | Reproduced |
| mouse-figd-bias | Fig D in S1 Text, panel G, legend | Reproduced, on an assumption |
| mouse-fig5c-sparsening | Results, Reliable cells cannot by themselves distinguish similar odors, paragraph 3 | Reproduced |
| mouse-fig5d-top-bottom-cells | Figure 5B and 5D legend | Reproduced |
| mouse-figh-top-quartile | Methods, Fig 5 and panels A and B in Fig H in S1 Text, last paragraph | Reproduced |
| mouse-fig5e-lda-accuracy | Figure 5E | Reproduced, on an assumption |
| mouse-fig5f-lda-auc | Figure 5F | Partially reproduced, on an assumption |
| mouse-figc-knn-svm | Fig C in S1 Text, panels G and H | Partially reproduced |
| mouse-figc-auc-similar-dissimilar | Results, Discriminating odors using reliable and unreliable cells, paragraph 4 | Partially reproduced |
| mouse-fig6cd-unreliable-gain | Results, The role of unreliable cells towards discriminating similar odors, paragraph 7 | Reproduced |
| mouse-fig6-similar-odors-harder | Results, The role of unreliable cells towards discriminating similar odors, paragraph 8 | Reproduced, on an assumption |
| mouse-fig6f-low-reliability-gain | Figure 6F legend | Reproduced |
| mouse-figi-cell-numbers | Fig I in S1 Text, panel D | Reproduced |
| mouse-figi-discrimination-robust | Fig I in S1 Text, panels E and F | Reproduced |
| mouse-fig8-motion-negligible | Methods, Analysis of imaging data, Mouse | Partially reproduced |
| fly-fig1cd-fractions | Figure 1C and 1D legend | Reproduced |
| fly-fig1e-size-reliability | Figure 1E | Reproduced |
| fly-table-d-other-flies | Results, Fly, paragraph 1 | Partially reproduced |
| fly-fig2-gammas | Figure 2B, 2C and 2D legend | Not reproduced |
| fly-figf-mixed-reliability | Fig F in S1 Text, panels A and D | Reproduced |
| fly-fig4abc-similarity-preserved | Results, Reliable and unreliable cells encode different amounts of odor information, paragraphs 2 and 3 | Partially reproduced |
| fly-fig4df-overlap | Results, Reliable and unreliable cells encode different amounts of odor information, paragraph 6 | Partially reproduced |
| fly-fig5ab-sparsening | Figure 5A and 5B legend | Reproduced |
| fly-fig5ef-decoding | Figure 5E and 5F | Partially reproduced |
| fly-fig6abe-learning | Figure 6A, 6B and 6E legend | Partially reproduced |
| fly-fig8-signal-above-noise | Methods, Analysis of imaging data, Fly, paragraph 3 | Not reproduced |
| model-single-synapse-apl-noise | Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 5 | Not reproduced |
| model-fig3c-feedforward-noise-implausible | Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 7 | Reproduced, on an assumption |
| model-multi-synapse-apl-noise | Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 6 | Not reproduced |
| model-fig3h-kc-apl-tradeoff | Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 8 | Reproduced |
| model-figk-size-independent | Results, Circuit mechanism for producing reliable and unreliable cells, paragraph 4 | Reproduced, on an assumption |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Many mouse outcomes, 14 of 33, turn on one step. The claims file judges on dF/F of the fluorescence minus 0.7 times neuropil, and
neither the paper nor its code states the baseline or any smoothing. The entry smooths the signal with a Gaussian of SD 1
frame and divides by a running baseline over 60 s. This is an assumption, chosen because it gives the paper's single-trial
sizes in S12 Data. With it 57 of the 69 printed values for mice are met. Without the smoothing most of them are not, whichever baseline
is used. Every claim is shown with two other readings of dF/F and with the undivided signal, and the outcomes that would
change under another reading of dF/F are marked "on an assumption". For mouse 164 the match shows that the steps behind the figures were recovered. The
other four mice (Table E) are the independent check.

The comparison of mouse and fly variability rests on another assumption, that each species keeps the response size of the
paper's code. The code subtracts the threshold for the mouse and not for the fly. With the threshold subtracted in both, over
significant trials, the fly is slightly the more variable (mean CV 0.766 against 0.757).

The accuracies of the decoders for reliable and unreliable cells have no chance level of 0.10 or 0.5, because the paper's
method sets cells outside a class to zero in test trials too. The notebooks show what the decoders give with shuffled odors.
With the code's split, the lead of reliable cells in LDA accuracy is within what shuffled odors
give, in the mouse and in the fly.

Checks made on the data: counts of cells, trials and odors against the paper, frame rate and clocks of the planes, the
odor's onset against the mean response, and the alignment of odor codes and frames, from the correlation of trials of the
same odor before and after onset. The odor codes have no names in the files; they were matched to the paper's names through
S12 Data.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/srinivasan-2023-01.yaml`](../../attempts/srinivasan-2023-01.yaml).

- `reproduce_mouse.ipynb`, `reproduce_fly.ipynb`, `reproduce_model.ipynb`: the analysis.
- `pcx.py`: loads the dandiset, with the traces and the response rule. `fly.py`: loads the fly recordings and the
  receptor table.
- `stoch.py`: the measures of the paper (reliability classes, overlap, similarity, decoders, the learning model).
  `circuit.py`: the circuit model. `web.py`: requests that are tried again when a server is briefly down.
