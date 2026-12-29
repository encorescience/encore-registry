**Checker:** `claims/brezovec-2022.yaml: 54 claims, 54 quotes, 1 statistical values, 0 problems`. It was 52 claims with 0 problems before my edits.

I checked the file against the text, the supplement figures and the paper's code at commit bc5b65c. I did not look at the dataset's data.

## Changes, by claim
- **Header:**
  - Added that the paper cites the draft version of the dandiset.
  - Added a Figure 3 script that the account of the code had left out.
  - Added three inconsistencies in the paper: LHCENT3_R is in both network lists, the Figure S7E and S7G bars add up to about 59 turning cells and not 48, and the impulse response has opposite signs in the Methods and the code.
- **fig1c-39-percent-correlated:** says how left and right turning velocity are formed.
- **fig1d-tuning-category-volumes, figs6a-turning-voxels-connected:** two tolerances were narrower than the rounding of the printed numbers (4% and 0.01), so I widened them to 0.5 and 0.005. figs6a also notes that the code averages the two directions of each pair.
- **fig3-peak-time-range:** notes the sign of the impulse response.
- **fig3cd-angular-motor-regions-lead:** the quote now covers the olfactory regions and mushroom body.
- **fig5a-unique-maps-sparser:** negative held-out variance explained is named as an open detail, set to zero as an assumption.
- **fig5c-correlated-when-stopped, fig5c-one-component-when-moving:** sources corrected. In the first, one comparison is now marked as the reader's own.
- **fig6d-network-sizes:** added how the code scores a network, and a variant grid from Figure S7A.
- **fig6d-two-turning-subnetworks:** says how the cell in both lists is treated.
- **fig6e-forward-network-composition:** now tests for OA-VPM3, which the statement names.
- **New claims:** `fig6d-networks-distinct` (Introduction) and `fig3cd-turning-input-regions-lead` (Discussion).

## Still open
- The main figure images were not available, so the Figure 1D numbers, the panels of Figures 2 to 4 and the Figure 5C stars are unchecked.
- The paper gives 48 turning cells in the text and 59 in Table S1. Both stay as readings.
- The paper does not give the notch filter width, three of the four network contours, the fly used for clustering or the Figure 5C test.
- Many map and gradient claims rest on measures and cutoffs the reader chose, because the paper gives none. They are marked as such.
- The remark that the inputs to the three descending neurons are highly interconnected has no number or panel, so it has no claim.

**Ready:** yes (`ready: true`). Nothing was committed or pushed.
