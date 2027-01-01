I wrote `claims/eichert-2020.yaml` with 41 claims. The quote checker finds no problems, and nothing is committed.

**Text read**
- **Paper:** the full text as served by PubMed Central (PMC7610685), including the Methods and legends.
- **Supplement:** the docx, with Figures S1 to S3, Table S1 and the ROI definitions.
- **Code:** the paper's GitLab repository (`neichert/project_larynx` at `844974f`).
- **Dataset:** only its title and archive record; no data and no file list.

**Counts**

| Item | Claims |
|---|---|
| With a quote | 37 |
| With an `inferred` note (coordinates only in Table S1) | 4 |
| With statistics (9 entries) | 7 |
| With expected values | 14 |
| With a criterion | 41 |

**Details the paper leaves open, with the readings named**
- **First-level model:** the haemodynamic response is either FEAT's default gamma with derivative, or double-gamma without.
- **Group maxima:** the search region is either the Destrieux somatomotor labels, or the local maximum nearest the printed coordinate.
- **Ventral larynx ROI (hand-drawn):** either the authors' masks, if the dataset holds them, or one built from the supplement's rules.
- **Discriminant accuracy (0.94):** training data, leave-one-subject-out, or 5-fold.
- **Judged by eye in the paper:** breathing shape, spread of maxima, map patterns, the somatomotor boundary, map overlap and thickness variability. Readings or a standard choice are named in each claim.
- **Smaller points:** the threshold for the breathing maps, the hemisphere where the vowel regions connect, how two cerebellar maxima are told apart, and what "most dissimilar" means.

**Conflicts, noted in the file**
- **z-scoring:** the Methods' wording (within each ROI) would remove the ROI effect being tested, so I followed the code, which scores within each map.
- **Tongue mask:** the supplement's size is the main result and the code's is a variant.
- **Right dorsal vowel peak:** Table S1 and the Discussion give different coordinates; either counts.
- **Hemisphere effect:** the paper calls it stronger after exclusion, but its F falls from 43.54 to 20.81.
- **Degrees of freedom:** the reported 600 is not explained by 19 complete subjects.

**Missing**
- The images of main Figures 1 to 5 were not supplied; the text and legends covered what the claims needed.
- The code has no FEAT designs, ROI masks, script for reading values at the maxima, or discriminant analysis.
- The archive record names only the two vocal tasks. Two claims use the hand localizer directly, and the hand values also enter the z-scores, so the author should check whether those data are held.

**My choices:** coordinates have a tolerance of 5 mm per axis (the smoothing kernel), and subject counts have 2 of 20. The file gives the reasons.
