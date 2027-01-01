I wrote `claims/gaston-2023.yaml`: 29 claims, and the checker reports 0 problems. Nothing was committed.

**Text read**
- I read the published article from PubMed Central (PMC10205071): main text, Methods and legends. It cites no supplement.
- There was no PDF and no figure images, so nothing is read off a figure.

**Code read**
- The OSF page (u56ea) holds the stimulus table, the probe list and the Presentation scripts. Its wiki links to the TRF-Tools repository, read at commit 238081a.
- TRF-Tools is a general toolbox with **no script for this study**: no parameters, participant list, ICA selection or cohort calculation.
- I also read Eelbrain v0.34, which the Methods name, and the Methods of Brodbeck et al. 2022b, which the paper refers to. I did not look at the dataset's files.

**Claims**

| | Count |
|---|---|
| Claims, each with a quote and a criterion | 29 |
| With statistics | 13 |
| With expected values | 13 |
| `with_inputs` (MALD, SUBTLEX, CMU; two also need the Dryad data) | 20 |
| `with_labels` (probe accuracy) | 2 |
| `elsewhere` (audiobook data, Dryad doi:10.5061/dryad.nvx0k6dv0) | 7 |

**Details left open, with the readings named**
- **ICA components:** chosen by hand and not listed, so they cannot be recovered. A documented selection is an assumption, with no ICA as a variant.
- **The 18 participants:** not identified. Use the archive's list, or the accuracy rule.
- **Lexicon:** vowel stress stripped or kept.
- **Spectrogram scale:** as the filterbank returns it, or to the power 0.6.
- **Fit metric:** proportion explained on the l1 norm, or on squares.
- **Tail of the map tests:** one-tailed (the code's form) or two-tailed.
- **Region of interest:** superior temporal gyrus alone, or joined with Heschl's gyrus.
- **PCA:** centred over time or not.
- **Participant with swapped hands:** scored as 13 or 84 correct in the overall mean. For the included group, reversed or left out.
- **Smaller points, in their own criteria:** the formula for d, how peak centres and map windows were set, and which outcomes were rechecked without exclusions.

**Problems in the paper**
- The syllable tests print t(28), but p = 0.027 for t = 2.42 fits 17 degrees of freedom, a paired test over 18 people.
- The paper counts 453 monosyllabic words; its own stimulus table gives 436. Two definitions are named.
- A minimum accuracy of 69% cannot hold for the participant with 13 of 97 correct unless their answers are reversed or left out.

**Tolerances other than 10%**
- The three mean ratios use one standard error from the paper's own spread.
- The early peak uses 25 ms, half the basis window.
