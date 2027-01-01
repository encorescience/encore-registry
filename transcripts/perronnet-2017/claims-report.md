I've written `claims/perronnet-2017.yaml` with 34 claims. All 32 quotes pass the checker and the file fits the schema. The checker still exits non-zero because it can't find eight p-values in the text. Those are printed only in the image of Figure 9, and I confirmed each one there.

## Text read
- **Version:** the version of record (PMC5397479), read in full from the text under `paper/`.
- **Gaps in that text:** it drops the four equations defining the laterality indices, and all figure content; there is no PDF. I read the equations from PubMed Central's XML and Figures 4 to 9 from the journal's page.
- **Supplement and code:** the XML lists no supplement, and the paper links no code or data deposit.
- **Not read:** the methods papers it cites, and the dataset's data and files.

## Claims

| | Count |
|---|---|
| Claims | 34 |
| With a quote | 32 |
| With an `inferred` note (Figure 9 only) | 2 |
| With statistics | 20 |
| With expected values (questionnaire counts, zero tolerance) | 4 |
| With a criterion | 34 |

Most claims are judged on direction and significance. "Partially reproduced" often uses p < 0.1, the band Figure 9 calls a tendency.

## Details the paper leaves open, with the readings named
- **Excluded participant:** one of the two without `MI_pre` and `MI_post`; either the one with more head motion, or the other.
- **Group maps:**
  - one-sample or full mixed-effects model
  - voxel-level or cluster-level FWE correction
  - macroanatomical or Brodmann-type atlas
- **fMRI laterality:**
  - with or without averaging over three volumes
  - unsmoothed or smoothed images
  - mirror plane at the image midline or the anatomical midline
  - peak search in the precentral gyrus alone, or with the postcentral gyrus
- **Post-hoc fMRI:**
  - left motor area as the precentral gyrus alone, or with premotor cortex and SMA
  - unsmoothed or smoothed signal
  - z-scores over all values, or within each participant
- **EEG laterality:**
  - derivation as FC1-CP1/FC2-CP2, C3-Cz/C4-Cz, or C1/C2 alone
  - 1 s or 2 s power windows
  - motion rejection by the dataset's marks, a standard amplitude limit, or none
- **Post-hoc EEG:** spatial filters computed on 8 to 12 Hz or 8 to 30 Hz data; z-scoring as for fMRI.
- **Questionnaire:** how a scaled answer counts as "yes".

## Missing from the paper
- Offline EEG artifact-correction settings; the online settings stand in.
- The questionnaire's wording and answer scale.
- The analysis pipeline, AutoMRI, is proprietary.

## Errors in the paper, noted in the file
- **NF1 fMRI laterality:** t is 4.4832 in the Results and Figure 9 but 4.1067 in the Figure 5 legend. Only the first agrees with its p-value.
- **NF2 EEG laterality:** the printed p of 0.0441 should be about 0.048 for its t; still below 0.05.
- **ANOVA:** the p-value for F(2, 8) fits (2, 16) degrees of freedom.
