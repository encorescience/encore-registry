I wrote `claims/cavanagh-2019-joint.yaml` with 33 claims, and it is ready for the second reader. Every quote passes the checker and the schema is valid. The checker still exits non-zero on three p-values (0.18, 0.33, 0.82). Table 3 prints them without the decimal point (`p=18`, `p=33`, `p=82`), and I confirmed them by reading.

**Text read**
- I read the PubMed Central full text (PMC6992511): main text, Methods, Tables 1 to 3, the footnote and the figure legends. There was no PDF, so values shown only in figures are not recorded.
- **The supplement is missing** (Supplemental Figures 1 to 11 and Supplemental Table 1). It was not supplied, and PubMed Central asked for a captcha. I went ahead because the main text states in words every result I claim; the file says this too.

**Code read**
- I read the 19 analysis scripts in the PRED+CT d010 folder the paper links to (dated 2019-05-01, no commit).
- I opened no data or result files there, and nothing in the dataset.

**Counts**

| Claims with | Number |
|---|---|
| a quote | 31 (the other 2 are read from tables) |
| statistics | 17 (39 entries) |
| expected values | 9 |
| a criterion | 33 |

**Details left open, with the readings named**
- **Blink components:** the authors picked them by hand. Readings are the VEOG correlation rule or the frontopolar template rule.
- **Session in the mixed models:** the Methods call it continuous, but Table 3's degrees of freedom need a three-level factor. The factor is the main test and continuous is a variant.
- **Reliability:** average-measures ICC or Cronbach's alpha.
- **Bilateral synchrony model:** two ways of tying the left and right rows together.
- **Cluster-forming threshold:** p < 0.05 or p < 0.01.
- **Synchrony input to the joint ICA:** both sites, FCz-F5 alone, or their mean.
- **Scaling of the component's FA map:** over the whole map, or along one dimension as the code does.
- **Single claims:** readings are also named for:
  - which scores enter the NSI sub-scale correlations
  - where the session 3 synchrony peak is looked for
  - "relative number" of voxels
  - "z>3"
- **My own choices, flagged as such:** "nearly all" thresholds is read as at least six of seven. A binomial test stands in for the unnamed comparison of the FA region tests with chance.

**For the author to watch**
- **RT and accuracy may be swapped:** the code exports them under each other's names for the mixed models, so those rows of Table 3 may be exchanged. The claims follow the paper's wording, and the criteria ask for the other assignment to be shown.
- **bX cost:** the paper says bX minus aX, but the code uses the ratio. The ratio is a variant.

**Missing details that claims needed**
- The posterior electrode sites are only in Supplemental Figure 11. That claim has two readings and may need the supplement to settle.
- The type of TOPF correlation is only in Supplemental Figure 10, so I used Pearson.
- The code folder lacks the scripts for the mixed models, reliability, behavior scoring, cluster test, whole-brain FDR and TOPF tests.
