**Checker:** `35 claims, 34 quotes, 0 statistical values, 0 problems`

The file is ready for an attempt (`ready: true`). I checked it against the full text, the supplement and the paper's code. Every Bayes factor (BF) and median it quotes from Figures S1 to S5 matches the page images. Each main finding has a claim, and every claim comes from this paper.

## Changes
- **Opening comment:** added a third slip in the paper. The Figure 4B legend describes a difference, but the Results and the code compute a correlation.
- **`figs1-engel-groups-similar`:** reading (a) now needs the same sign in at least seven of the eight effects, not all eight. The paper's own Figure S1 does not clearly show all eight: for ictal ANM in Engel II-IV, the BF is 0.32 and the SOZ median is no higher than the non-SOZ one.
- **`figs3-interictal-out-strength`, `figs3-ictal-in-strength`, `figs5-epochs-above-chance`:** some results had no outcome under the criteria. They now count as partially reproduced.
- **`fig4a-cross-patient-correlation`:** removed the `statistics` entry. Its p < 0.01 is the threshold used to count measures; the counts stay in `expected`.
- **`fig6a-patient-range`:** removed the expected value of 0.5 ± 0.05, which contradicted the criterion. The criterion already judges both ends of the range.
- **`fig6a-interictal-as-good-as-ictal`:** the file called the interictal against ictal test "the test of the Methods", but the paper reports no such comparison. The criterion now says so, and marks the 10% margin as the file's own.
- **`figs4-no-demographic-effects`:** noted that the code appears to keep one insular patient whom the Methods exclude.

## Still open
- **Figures 3 to 6:** the numbers printed inside them could not be checked, because the main article's PDF was not supplied.
- **Method details O1 to O5:** these are matrix orientation, path lengths, first passage time, the contact cap and the PySpi release. Neither the paper nor its code settles them, so the file names readings for O1 to O4 and asks the author to name a release for O5. Orientation matters most, as it can change outcomes for DTF, DCOH, PDCOH and SGC.
- **Paired or unpaired tests:** the paper does not say which it used against chance or between epochs.
- **Toolbox notes:** I checked the PySpi notes in its code, but not the notes on the Brain Connectivity Toolbox and bayesFactor.

Nothing was committed or pushed.
