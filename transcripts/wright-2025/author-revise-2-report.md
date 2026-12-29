The round-2 revision of `wright-2025-01` is finished. The final full run passed in 704 s, the entry check gives 0 errors, and the conclusions match the new numbers. Nothing was committed or pushed.

**Outcomes**
- No outcome changed, and no change is proposed. The verifier agreed with all 34.
- Four outcomes are now marked as resting on an assumption, namely that the nine mice recorded as "Cdh23 hom" are kept:
  - `table1-startle-genotype-age-interaction`
  - `fig1b-saline-startle-decline`
  - `fig1cd-short-gaps-no-effect`
  - `fig3c-acute-256ms-genotype`

**Corrected**
- **fig6a, dependence on single mice:** the sentence saying no single mouse carries the result was wrong. Without mouse 1400, or without mouse 1530, the claim would not be reproduced. The full leave-one-out table is now shown.
- **"Cdh23 hom" mice:** the record said four outcomes would differ without them. I reran all 29 tested claims, including histology and correlations, and eight differ.
- **Acute sex effect in auditory cortex:** a table comparing versions shows that the change since the first version comes from correcting mouse 1983 alone, not mice 1983 and 2013 together.
- **Findings:**
  - The genotype-codes finding is now rated `major`, as the verifier suggested.
  - The archive's sentence on included mice is quoted in full.
  - The sampling-rate finding has its own cell, and the stack-magnification counts are now in the cell that finding names.
- **Helper module:** the run number for the Figure 2A inset is fixed.

**Added**
- **Acute PRNc:** I added variants with the larger fields of mice 1975 and 1976 cut to the size of the others, and without those two mice. The outcomes hold, but the two significant pairs in fig6c disappear in both variants.
- **Auditory cortex:** I added variants without the three side images whose layers still bend. The outcomes are the same.
- **Printed ages:** the ages of the ten acute mice with histology are now shown.
- **Record:** round 2 is under `verifications`. No finding is rated `critical`, so that round has no `findings` list.

**Not done**
- I could not check the plaque segmentation against hand outlines or apply an atlas border for PRNc, because neither is deposited.
- I added no reader question, because the verifier found no misreading that changes a criterion.
