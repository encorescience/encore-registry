I wrote `claims/gramann-2021.yaml` with 42 claims. The quote checker reports 0 problems when it is given the main text and the supplement together.

**To check it:** the prescribed command, with the main text only, reports 26 problems (18 quotes and 8 p-values). All of them come from the supplement, which is stored only as a PDF. The second reader has to extract its text and pass it as a second file. I did that with pypdf, and the extracted file is not kept.

## Text read
- **Main text:** the version of record (PMC8440696), including Methods.
- **Supplement:** MOESM1, all 23 pages.
- **Figures:** there is no PDF of the main text, so I read Figures 1 to 3 as images on the publisher's site.
- **Code:** the paper links none. I read two toolboxes it relies on: the authors' `bemobil-pipeline` (4161fd5f) and the RSA toolbox (91ad4335). The first is later than the paper, so it may differ from what was run. It names this paper as the source of its movement detector.
- **Dataset:** I saw only its title, description and README on the archive.

## Claims

| | Count |
|---|---|
| Claims | 42 |
| With a quote | 42 |
| With statistics | 21 |
| With a criterion | 42 |
| With expected values | 15 |

They cover heading error, reaction time, questionnaires, source clusters, velocity binning with RSA, and the time-frequency results (ERSPs).

## Details the paper leaves open
- **Movement markers:** the threshold quantile is taken over the whole recording or per condition. The toolbox's fine threshold is a variant.
- **Heading error:**
  - The 3 SD outlier rule applies to absolute or signed errors.
  - The initial heading is taken at the button press or over the 200 ms before it.
  - Directions are averaged as two means or pooled.
- **Bonferroni family:** 9 or 3 comparisons for absolute error, and 6 or 18 for signed error.
- **Overshoot to undershoot at about 110°:** group median or mean.
- **ICA:** the channels and segments removed by hand are not listed, nor are the AMICA settings. The readings are the authors' deposited cleaning, or an automatic one named as a substitution.
- **Other four clusters:** the paper does not say how they were picked. I take the qualifying cluster nearest each printed centroid.
- **RSA:** the permutation is paired or unpaired. The condition in which eye-cluster theta amplitude falls is also open.
- **Velocity-bin averages:** the mean of the two conditions, or all epochs pooled.
- **ERSP:**
  - Alpha is 8 to 12 or 7 to 12.5 Hz.
  - The pre-stimulus movement check covers 500 or 200 ms.
  - The 100 ms EEG shift is applied or not.

**Rules I set:** the paper judges ERSP contours and velocity "striping" by eye, without numbers. The decision rules for those claims, and the allowed distance from a printed centroid, are mine and are marked as such.

## Contradictions in the paper
- **Signed error:** the supplement's text and its Figure 1 disagree on which cells differ between conditions. Both are readings.
- **RSC during physical rotation:** Results say velocity modulates alpha, while the Discussion says mainly theta. I follow Results and show theta as a variant.
- **Parietal cortex:** Results both deny and describe an initial synchronization in physical rotation. I follow the more specific sentence.
- **RSC centroid:** it is 11.7 units from the target by its printed coordinates, but the Methods say 10.2.

## Missing from the paper
No text or supplement needed for the claims was missing. The gaps that matter most are the analysis scripts and the manual rejection lists, because every EEG claim except the velocity bins rests on the clusters.
