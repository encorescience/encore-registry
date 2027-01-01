I wrote `claims/bezmaternykh-2021.yaml` with 46 claims. The quote checker reports 0 problems across 41 quotes and 58 statistical values. Nothing is committed.

## Text read
- **Paper:** I read the PubMed Central full text (PMC7822653), including the Methods, all figure legends and Tables 1 to 11. The text mentions no supplement. No PDF was supplied, so I did not see the figures, but every number used is printed in the text or a table.
- **Code:** the paper links no analysis code. The FNC toolbox address now leads to a short description with no code, manual or default values.
- **Datasets:** I read only the title and readme of each on OpenNeuro. Study 1 is ds002748 and study 2 is ds003007.

## Claims

| | Count |
|---|---|
| Claims | 46 |
| With a quote | 41 |
| Marked `inferred` (table only) | 5 |
| With statistics | 34 |
| With expected values | 38 |
| With a criterion | 46 |

- **Datasets:** 14 claims rest on ds002748, 30 on ds003007 and 2 on both.
- **Outside data:** 44 claims are `with_inputs`, because naming components needs the FMRIB and Stanford network maps. The two on symptom improvement use the dataset alone.
- **Tolerances:** mean connectivity values carry the 95% half-width I computed from the printed SD and N, because 10% of a value near zero is meaningless. Everything else carries 10%.

## Details the paper leaves open
The file lists these as O1 to O10, and the criteria cite them by number.

| | Open detail | Readings named |
|---|---|---|
| O1 | Two excluded patients | 51 is the count after exclusion, or before it (49 analysed); head movement as displacement or range |
| O2 | Slice order and normalization | Dataset metadata, else ascending and interleaved; normalization through the T1 image or directly |
| O3 | ICA settings | GIFT 3.0a defaults only |
| O4 | Tissue rule | Signed or absolute correlation; neither fully reproduces Table 2 |
| O5 | Matching components to the paper's numbers | Template plus anatomy, or template alone |
| O6 | Maximum lag and filtering | Toolbox defaults if a copy is found, else up to 1 or 2 TR unfiltered (these two bounds are mine, and the file says so) |
| O7 | Connectivity scale | Raw coefficients or Fisher z |
| O8 | t-test variances | Equal or Welch; the printed t for pair 1-16 fits Welch better |
| O9 | Motion correlation at 0.4 | Absolute or signed |
| O10 | Score correlations | All patients with both values; p from the t approximation or exact permutation |

Some criteria name further readings of their own, such as what "most patients improved" means.

## Missing from the paper
- **Component maps:** the text gives no link to them. IC14 and IC17 of study 2 match no template, so only the Discussion's anatomy can identify them.
- **Score data:** post-course scores, the patients who lack them, and the N for the study 1 score correlation are not given. The printed p-values fit about 66 participants.
- **Dataset version:** none is cited for either dataset.

## Where the paper disagrees with itself
I followed the tables, and the file's opening comment lists each case:
- Pair 5-17 becomes significant only after the motion exclusion, which the text does not mention.
- The printed means and SDs for pair 11-17 give t near -1.7, not the printed -2.13.
- The Discussion contradicts the tables on the direction of the occipital to superior parietal change and of the DMN to ECN group difference.
- The Discussion calls one pair the only one related to depression score, while Table 4 has two.
