I wrote `claims/emmorey-2025.yaml` with 43 claims. The checker reports 0 problems, and nothing is committed.

## Text read
- **Version:** I read the PubMed Central full text (PMC12302020, the NIH author manuscript), including the Methods, figure legends and Tables 1 to 7.
- **Supplement and code:** the text cites no supplement and links no code.
- **Dataset:** I did not look at its files or its archive page.

## Claims
| | Count |
|---|---|
| Claims | 43 |
| With a quote | 42 |
| Marked `inferred` (Table 3 accuracies, stated in no sentence) | 1 |
| With statistics | 39 |
| With a criterion | 43 |
| With expected values (Table 3, 10% tolerance) | 1 |

The four claims without statistics are Table 3 and three absences of correlation for which the paper prints no p-value.

## Details left open, and the readings named
- **Analysed sites:** the text names only 9 of the 15.
  - Reading (a) adds FP1, FPz, FP2 and F3, Fz, F4.
  - Reading (b) is the sites marked in Figure 2, which replaces (a) if the author can see it and they differ.
- **Reference:** left mastoid as recorded, or the average of the two mastoids.
- **Final-word N400 window:** 350 to 550 ms (Methods and legends) or 350 to 500 ms (Results headings).
- **Artifact rejection:** a threshold on the eye channels only, or on the eye and scalp channels, set to match the reported rejection rates.
- **d' scores:** false alarms from each violation's own controls or from all controls pooled, and two corrections for rates of 0 or 1.
- **Tukey tests:** a repeated-measures or an independent error term.
- **Table 3 control row:** both control types pooled, or type 1 only.
- **Control-word N400 comparison:** 15 or 9 sites; the paper does not name the test.
- **No readings needed:** the paper states no high-pass filter, so none is applied. A standard zero-phase low-pass filter is used.
- **Tails of the t-tests:** not stated. I used one-tailed because the printed p-values fit that.

## Missing from the paper
- **Figure 2:** there is no PDF or figure image. I tried to fetch it from Europe PMC, but one request was refused and the other timed out. Supplying it would settle the site list.
- **Excluded participants:** the four are not identified.

## Contradictions in the paper, noted in the file
- **Word order d' and reading:** the Discussion says the link is in hearing readers, but the Results and Table 4 say deaf readers. I followed the Results.
- **Word order P600 and reading:** the conclusion claims a link in hearing readers that Table 5 does not show. I followed the table.
- **d' group tests:** the printed t(60) = −1.57 does not fit the printed p < .002.
- **Agreement P600 in the deaf regression:** p is .734 in the Discussion and .104 in Table 6. I followed the table.
- **Rejected trials:** the printed counts and percentages imply about 123 and 112 trials per participant, not 180.
