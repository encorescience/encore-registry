I wrote `claims/roumi-2023.yaml`. The quote checker reports 0 problems.

## What I read
- **Text:** the PubMed Central full text (PMC10619979) with Methods and legends, and supplementary files 1 to 3. There was no PDF.
- **Figures:** the text has none, so I viewed seven on eLife's image server: Figures 1, 2, 6, 7 and 8, and supplements 1 and 3 of Figure 6. Figure 1A is the only place in the paper that prints the complexity values and deviant positions.
- **Code:** the text links no code. A web search found first author Al Roumi's repository, titled as this paper's MEG scripts ([Fosca/Binary_Sequences](https://github.com/Fosca/Binary_Sequences), commit 9528a5a). I used it as the paper's code and say so in the opening comment. **The second reader should confirm that choice**, because many MEG details rest on it.

## Claims

| | Count |
|---|---|
| Claims | 53 |
| With a quote | 53 |
| With statistics | 26 |
| With expected values | 10 |
| With a criterion | 53 |

- **MEG:** 27 claims rest on ds004483.
- **fMRI and its behaviour:** 24 claims are marked `elsewhere`, in ds004482.
- **Bracketing task:** 2 claims are `with_inputs`, because they pool participants from both experiments.

"Partially reproduced" grades are mine; the paper sets none. Cluster time windows are matched by overlap and are not expected values.

## Details left open, with the readings named

**MEG**
- **Software filter:** none beyond resampling.
- **ICA components confirmed by eye:** the automatic choice.
- **Random choice of decoder runs:** a fixed seed, with a second one shown.
- **Deviant minus standard contrast:** all matched standards or equal numbers; regression on evoked differences or on single epochs.
- **Whole-sequence epochs (Figure 8A):** cleaned or not; time windows labelled by start or centre.
- **Measures the paper describes but never defines:** two readings each for sensor overlap, source threshold, peak latency, decoder delay and habituation projection. The later decoding onset in Figure 7A also has two.

**fMRI and behaviour**
- **False alarms:** the denominator and the unit.
- **Surprise model:** its memory length, and which transition probabilities the bracketing analysis uses.
- **Model comparison (AIC):** the fitting method.
- **Regions of interest:** random slope or not (degrees of freedom differ between analyses), and whether the quadratic tests are corrected.
- **Whole-brain maps:** the atlas, and which items count as standard.
- **Time courses:** the time windows.

## Missing from the paper or code
- MEG preprocessing settings, and any code for fMRI, behaviour, the deviant minus standard contrast or Figure 7C.
- Where the bracketing responses are deposited, and where to get the language and mathematics masks.
- Formulas for the rival complexity metrics, which the paper leaves to Planton et al. 2021.
- Minus signs in Table 1 of the text version.

I noted apparent slips in the paper inside the relevant claims, such as a repeated AIC of 610.8 and Pairs&Alt.1 position 12 printed for 11. Figure 7C has no claim, because no sentence states a finding for it.
