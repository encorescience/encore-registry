I wrote `claims/stephan-otto-2017.yaml` with 30 claims. The checker reports 0 problems against both the schema and the quotes. Nothing is committed.

## Text read
- **Main text:** the PubMed Central full text (PMC5207728), with Methods, Tables 1 to 5 and the legends.
- **Not supplied:** there was no PDF. The supplement is two figures of activity by trial type (S1 and S2). I had only their legends, which state no finding, so no claim rests on them.
- **Code:** the paper links none.
- **Dataset:** I opened no data files. I did read the registry's own record of ds000203, which gives its title plus file names, sizes and counts.

## Claims

| | Count |
|---|---|
| Claims | 30 |
| With a quote | 26 |
| Marked `inferred` (results shown only in a table) | 4 |
| With statistics | 17 (42 p-values) |
| With expected values | 6 |
| With a criterion | 30 |

They cover recall scores and response times, the imagery subgroups and correlations, the whole-sample and subgroup brain maps for both runs, the hallucination and delusion null results, and the regressions.

## Details the paper leaves open
Claims of presence run every reading. Claims of absence are judged on the first reading of the model, normalization, variance and sub-score details, with the others shown as variants.
- **Event duration in the model:** zero, or 3.5 s.
- **Normalization target:** an EPI template in SRI24 space, or SPM's MNI template.
- **Variances in the subgroup t-test:** unequal, or equal.
- **When a region counts as found:** a cluster maximum carries the region's label, or a cluster lies within 8 mm of the printed peak. The 8 mm limit is my choice, equal to the smoothing kernel.
- **Auditory hallucination proneness score:** both sub-scores summed, verbal alone, or non-verbal alone.
- **Response time per participant:** mean, or median.
- **Sample for the imagery correlations:** all 26 participants, or the 25 with usable encoding scans.
- **Run timing:** whether the 270 volumes include the seven discarded ones is left to be settled from the files. The paper's numbers also disagree: 90 trials take about 600 s, but 270 volumes take 540 s.
- **"Trend level":** no bound is given, so I used p < 0.10.

## Problems in the paper
- **"Bilateral" lateral occipital activation:** the right cluster fails the paper's own threshold (FWE p = 0.107). The claim says so and names two readings of "bilateral".
- **Left angular cluster (WW > PP, encoding):** it also fails (FWE p = 0.099), so it is reported but does not decide the claim.

## Missing for a claim
- **Comparison with the general population:** `imagery-lower-than-norm` needs scores from 210 other people. The paper cites these only as a personal communication and names no deposit.
- **Excluded participants:** the paper does not identify the three left out of the fMRI analyses (one from encoding, two from recall). The author will have to find them in the dataset.
