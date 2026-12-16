# Round 3 verifier report: yang-2019-01 (doi:10.1093/cercor/bhz324)

I agree with both proposed changes.

The claims file has 33 claims, and the attempt record has an outcome for each of them. Two outcomes carry a `proposed` entry: supp3-foxp2 and fig6-ct-uepsp-enhanced. I reviewed only those two. Cell indices refer to the re-executed `reproduce_yang_2019.ipynb`.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| supp3-foxp2 | blocked, metadata_insufficient (verified: blocked, data_missing) | Yes | | See below. |
| fig6-ct-uepsp-enhanced | reproduced, assumed (verified: partially_reproduced) | Yes | | See below. |

## supp3-foxp2

**Where the evidence comes from.** It is in cell 24 (inventory of the folder "FoxP2 neurons in S1 cortex layer 6") and cell 25 (images and file-name search).

**What the outputs show:**
- Cell 24 counts 68 jpg files in the folder.
- Cell 25 groups the images by the kind their names give: small 29, large 20, 10X 6, 4X 6, middle 3, in between 2, other 2.
- Cell 25 finds no file anywhere in the dataset whose own name mentions foxp2, m4, alexa, fluoresc, immuno or stain (an empty list).
- No cell examines what the images contain.

**Why metadata_insufficient fits.** The images exist, and the top folder is named for FoxP2, so the staining could be among them. What the outputs establish is that no file is identified as the FoxP2 or M4 immunostaining. That is metadata_insufficient. data_missing would need the image contents to be checked in the notebook, and they are not. Nothing in this choice was made to reach the result, and the criterion (positivity judged by eye from images of recorded, classed cells) cannot be applied either way.

**Two small inaccuracies, neither affecting the outcome:**
- The comment in cell 25 says no name refers to "green" or "red", but the search pattern does not include those words.
- The proposed reason says "no file name in the dataset refers to FoxP2". That holds for file names. The top folder's path does contain "FoxP2", because the search tests only the last part of each path.

## fig6-ct-uepsp-enhanced

**Where the evidence comes from.** It is in cell 80, using the helpers in cells 27 and 65 and the workbook rows read in cell 11.

**Values from the workbook (reading W)** come from the "CT-pre" rows of the summary workbook ' Ach effec on L6A PSP.xls' (4 connections; cell 65 lists the groups).

| Measure | Control | ACh | Expected control | Expected ACh | Within tolerance | Every connection in the stated direction |
|---|---|---|---|---|---|---|
| Amplitude | 0.104 mV | 0.145 mV | 0.10 ± 0.08 | 0.15 ± 0.10 | Yes | Up in 4 of 4 |
| PPR | 3.353 | 0.578 | 3.0 ± 1.7 | 0.8 ± 0.6 | Yes | Down in 4 of 4 |

All four "within tolerance" and "every connection" checks print True for reading W. That meets the criterion as written: "under one reading of each, the four means are within tolerance and both changes hold ... in every connection" (reading (b)).

**The criterion has no rule for a partial outcome**, and it does not make the number of connections a condition. So the downgrade to partially reproduced was outside the criterion. Other claims with fewer cells than the paper were rated reproduced: fig3a (4 of 5), fig7ab (5 of 6) and supp4 (4 of 5). Rating this one reproduced is consistent with those.

**Choice of reading W.** This is the same choice I accepted in round 2 for fig5-cc-ppr-up and fig7ab. It uses the authors' own per-connection values, and cell 11 shows the workbook's 38 connections match the analysis files one to one. It was not chosen for this claim to reach the result. The dependence on it is stated, and the proposal marks it as assumed.

**What the record should keep:**
- On the values recomputed from the sweeps (reading R), the amplitude rises in only 3 of 4 connections (03082016 AB: 0.190 to 0.188 mV), and the pooled test fails: exact one-sided p = 0.125, normal approximation one-sided p = 0.072.
- Under reading (b), the paper's "in all synaptic connections" covers 7 connections. The 3 missing ones cannot be checked. The record should keep this as a deviation, which it does.

**Small item to update.** The conclusion in cell 81 and the summary table in cell 91 still say "partially reproduced (change to reproduced proposed)". They need updating if the change is accepted.

## Places where the claims file misreads the paper

I found none for these two claims.
