I wrote `claims/montero-crespo-2020.yaml`, and the quote checker reports 0 problems. Nothing was committed.

## Text read
- **Paper:** the PubMed Central open access text (PMC7375818), including Methods, legends, Table 1 and Appendix 1.
- **Supplement:** all 50 pages of Supplementary file 1. I did not open the figures, because the supplied files contain only their legends.
- **Code:** the paper links no analysis code, only names of software.
- **Datasets:** I used titles and descriptions. The registry listing that holds them also printed some file names and sizes; I opened no data file.

## Claims

| | Count |
|---|---|
| Claims | 59 (58 findings, 1 added link check on per-case counts) |
| With quotes | 58 |
| With statistics | 38 |
| With criteria | 58 (the other is settled by its expected values) |
| With expected values | 26 |

I set tolerances at 10% rather than the paper's SD or sem, which describe spread between subjects or synapses. The file states this and the few exceptions.

## Details the paper leaves open
- **Density:** the fixation artifact factor per stack is not given. Readings: the volumes held with the data, or the per-case volumes in the supplement.
- **Intersynaptic distance:** all synapses, counting-frame synapses with neighbours from the whole stack, or counting-frame synapses only.
- **Density and distance correlation:** one point per stack, per subject and layer, or per layer.
- **Area and perimeter correlation, and SAS (synaptic apposition surface) area against junction size:** a linear or a log-log fit.
- **Size distribution fits:** maximum likelihood, or least squares to the histogram.
- **Spiny against aspiny shafts, shaft associations and shaft shares:** the table tested or the denominator is not stated; two readings each.
- **Complex-shaped AS mean area:** the mean of the three shape means, or all complex synapses pooled.
- **AB4 comparisons:** perforated or non-macular synapses for shape; stack means or single synapses for size.
- **F, G and K functions:** edge correction, distance range and envelope type are not stated, so spatstat defaults are used.
- **Chi-squared tests:** Yates' and multiple-comparison corrections are not stated. The uncorrected test is used, with Yates' version shown.

## Missing or inconsistent
- **Light microscopy:** four claims rest on neither dataset by description, and the paper names no archive, so they have no `datasets:` field.
- **Cases:** by description, sSP and SR data for AB4 and M17 are in neither dataset (12 of the 75 stacks).
- **Variables:** 6HRE-F2Y's description does not mention postsynaptic targets, and neither description mentions synaptic shape.
- **Printed results:** some chi-squared results do not reach the stated significance on the paper's own counts. Examples are horseshoe-shaped synapses in sSP and SLM, axospinous SS in dSP against sSP, and AB4 perforated AS in SLM. The criteria say so.
- **Table errors:** several supplementary table inconsistencies are listed in the file's opening comment.
