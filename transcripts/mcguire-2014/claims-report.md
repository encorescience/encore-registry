I wrote `claims/mcguire-2014.yaml`, with 42 claims. The checker passes with 0 problems: every quote was found word for word, and so was every recorded p-value.

**Text read**
- I read the accepted author manuscript from PubMed Central (PMC4437663), not the copyedited version of record. It includes the full Methods, Tables 1 and 2, and the legends of Figures S1 to S5, Table S1 and Movie S1.
- The paper links no analysis code, so no open detail is settled by code.
- I did not look at the dataset's data or files. I did read the registry's match record, which says the dataset has no files from the follow-up eye-tracking session.

**Counts**

| Claims | With quote | With statistics | With expected values | With criterion |
|---|---|---|---|---|
| 42 | 42 | 22 | 19 | 42 |

**Details the paper leaves open, with the readings named**
- **Model start in each run:** the first outcome is a change point, or the belief starts at 150 with relative uncertainty 0.5.
- **Edge term:** quadratic distance from the centre of the current outcome, or of the current prediction. Its scale is not given, so the printed 1.37 is not judged.
- **Reward coding:** 1/0, or +1/-1.
- **Invalid trials in the behavioural fits:** left out, or kept.
- **HRF:** an AFNI shape, or the double-gamma canonical.
- **Residual-update modulator:** the residual times the sign of the prediction error, or divided by the prediction error.
- **Single-trial BOLD amplitudes:** one GLM per trial, or one GLM with a regressor per trial.
- **Z-scoring of modulators:** over all trials, or valid trials only.
- **Single claims:** further readings are in the criteria. They cover the noise-sensitivity model's other terms, the PPI contrast scale and amplitudes, the ROI tests, the prediction error used in the Figure S4 fMRI control, trials before a run's first change point, and which Figure 4 peaks are plotted.

**Choices of mine for the second reader to check**
- A printed cluster counts as found if a surviving voxel lies within 15 mm of its peak. That is the paper's own sphere radius, but the paper does not use it for matching.
- Regions named only in words are located with the Harvard-Oxford atlas.
- Where the paper gives an IQR, the tolerance is half its width.
- The cut-offs for "partially reproduced", and for wording such as "tended to be positive", are mine.
- The two DMFC residual clusters are tested for other effects with an uncorrected signed-rank test, recorded as an assumption.

**Missing from the paper as supplied**
- **Table S1 contents:** its regions are named in the Results, so I continued. Its peaks would sharpen the three Figure 3 claims and might locate the Figure 6A clusters, which have no printed coordinates.
- **All figure images, and no PDF:** the regression equation printed inside Figure 2C may settle the edge term and reward coding.
- **Saccade and blink detection:** the paper calls these custom algorithms and does not describe them, which affects `figs4-saccades-track-error-size`.
