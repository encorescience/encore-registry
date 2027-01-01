I wrote `claims/song-2023.yaml` with 29 claims; the quote checker reports 0 problems. I did not commit anything.

**Text read**
- I read the version of record as served by PubMed Central (PMC10562562), including Methods and figure legends. The article cites no supplement.
- There was no PDF, so no claim is read off a figure image.
- I read the authors' code at commit `81be0e3`. The behavioural result files in that repository were not opened, and neither was the dataset.

**Counts**

| | Claims |
|---|---|
| Total | 29 |
| With a quote | 29 |
| With statistics | 15 |
| With a criterion | 29 |
| With expected values | 3 |

**Details the paper leaves open, with the readings named**
- **Erasing speeds of 1.7 and 2.4 dots/s:** the day is not stated. Readings are day 2, day 1, or the mean of both.
- **Day 2 improvement:** it may mean each context or the mean over contexts.
- **Region names:** no atlas, coordinates or rule for "found" is given.
  - The atlas is either Harvard-Oxford with the AAL cerebellum, or AAL.
  - A region is found by any significant voxel, or by a local maximum.
  - The premotor area is either the precentral gyrus or Juelich area 6.
- **Whole-brain correction (TFCE):** the program and parameters are not given, so I used the cited reference's values as a standard choice. For models with covariates, the permutation scheme is Freedman-Lane or Draper-Stoneman.
- **FDR method:** not stated. I named Benjamini-Hochberg as the standard choice.
- **Region-of-interest tests:**
  - The occipital threshold is family-wise error or FDR.
  - The value is averaged from smoothed or unsmoothed maps.
  - The BOLD check uses all clusters or only the frontal ones.
  - One- or two-sided testing is not stated for the Discussion correlations; the criteria use one-sided tests and show both.
- **Map comparisons:** the preparation-versus-erasing difference is by voxel count or peak t. Overlap and "rotation structure" areas are compared by voxel or by region.

**Where the code departs from the Methods**
- **Outlier trials:** the code's distance formula allows about 238 pixels, not 168, and it checks only trials 1 to 15 of 17. The criteria follow the Methods, with the code as a variant.
- **Preparation regressor:** the code adds a context-switch modulator that the Methods do not mention. This is also a variant.
- **Mirror BOLD regression:** the code uses rotation performance where the text says mirror performance. The criterion follows the text.

**Missing from the paper or its code**
- The code has no TFCE, FDR, region-of-interest or region-labelling step.
- The extracted text lost the erasing-speed formula. The Methods' wording and the code both define it.
- The paper gives no measure for trajectory adherence or map overlap, and no test for the similarity between contexts. The cut-offs for these, and the rule for counting listed regions, are mine and are marked as such in the file.
