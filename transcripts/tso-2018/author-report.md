The attempt on Tso et al. (2018) is recorded and handed over. The clean run passed in 470 s with 0 check errors, and nothing is committed. Of the 12 claims, 3 are reproduced, 4 partially reproduced, 2 not reproduced and 3 blocked.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig1a-ratings-matched | blocked, `data_missing` | no ratings in the dataset |
| fig1b-appraisal-time | blocked, `data_missing` | no button presses or response times |
| neurosynth-eleven-clusters | reproduced | 135 clusters, 11 large; both exact |
| table1-neurosynth-values | reproduced (assumed) | all 11 sizes exact, peaks within 0.015 |
| table2-social-regions | partially reproduced (assumed) | 5 of 9 regions; 4 with affine normalization |
| table2-cluster-values | not reproduced | 2 of 17 values within 10%; 4 with affine |
| fig2-map-overlap | partially reproduced (assumed) | 6 of 9 regions overlap, none in right IFG |
| fig3-social-higher-all-rois | reproduced | 11 of 11 in every combination run |
| fig3-bf-nine-of-eleven | partially reproduced | 7 of 9 above 3 in every combination |
| fig3-no-credible-effect-ifg-ltp | partially reproduced (assumed) | right IFG 0.54, left temporal pole 1.79 |
| fig3-bayes-factor-values | not reproduced | 0 of 11 within 10% in the adopted reading, at most 2 in any; log values correlate at 0.91 to 0.97 |
| discussion-tpj-absent | blocked, `methods_underspecified` | the paper does not define the TPJ |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Critical:** sub-04's images are copies of sub-14's in all three snapshots. Only 13 distinct participants remain, so the main analysis uses 13.
- **Critical:** left and right are reversed in the functional headers relative to the T1 images, in all 13 participants. The analysis mirrors the functional images.
- **Major:** ratings, appraisal times, age and sex are missing, and there is no README.
- **Minor:**
  - The condition codes are not described, and picture 3030 is shown where S1 Table lists 3053.
  - The T1 images are skull-stripped and resampled without saying so.
  - The `DatasetDOI` field is malformed.

**Assumptions**
- **Normalization:** SPM8 style, because the Table 2 peaks lie on SPM's default 3 mm grid and not on FSL's.
- **NeuroSynth masks at 3 mm:** nearest-neighbour resampling, then clusters formed again. I found this reading by comparing variants with Table 1.
- **Figure 2:** significant clusters only, following its legend. Using all voxels at p < .005 would give "reproduced".

**Questions for the paper's authors** (all in the record)
- Which normalization was used?
- How was the NeuroSynth map downsampled, and from which database release?
- What threshold was used for the study's map in Figure 2?
- Over which images was the eigenvector taken?
- Where is the TPJ for the Discussion's statement?

I asked a reader no questions.

## 3. Protocol points

1. **Version to pin.** The protocol says to pin the version the paper cites (00001), but you specified 00003. I used 00003; the events files in 00001 do not give conditions.
2. **Paper's software unavailable.** The protocol does not say when a reimplementation is acceptable and when to block as `not_runnable`. I reimplemented the SPM and FSL steps in Python and recorded it as a deviation.
3. **Outside map offline.** neurosynth.org answered 503. I recomputed the map from NeuroSynth release 0.6 at a fixed commit, identified by its 1,000 "social" studies.
4. **Choosing a reading by its fit to the expected values.** The claims file allows this for Table 1, but the protocol does not discuss the circularity. I marked the outcome as assumed and showed every reading.
5. **Duplicated participant.** "Count each recording once" conflicts with matching the paper's 14. I used 13 and showed 14 as a variant.
6. **`measured` with missing values.** The field has no way to mark a region with no cluster. I left it out for table2-cluster-values and put the numbers in the notes.
7. **Bold text.** The example entry uses bold in its header, which your instructions forbid. I used bold only for the Result openers.

## 4. Runtime and failures

- The notebook takes about 8 minutes on 4 CPUs. The work ran from about 21:30 to 22:21 UTC.
- The first full run failed on a column-order error in the last analysis cell, which I fixed.
- One harmless pandas deprecation warning remains in the data check cell.
- `git status` also lists dotfiles such as `.bashrc` and `.mcp.json`, and `scripts`, which I did not create. The dotfiles are sandbox placeholders and `scripts` probably is too, though I did not check it. The workflow should commit only `entries/tso-2018/` and `attempts/tso-2018-01.yaml`.
