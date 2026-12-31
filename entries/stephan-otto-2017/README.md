# Stephan-Otto et al. (2017) from OpenNeuro ds000203

Tests the findings of [Stephan-Otto et al. (2017)](https://doi.org/10.1371/journal.pone.0169551) on
[OpenNeuro ds000203](https://openneuro.org/datasets/ds000203/versions/00001), snapshot 00001. The
dataset holds questionnaire scores, recall scores and fMRI of 26 healthy participants who saw words
with or without pictures (encoding) and then said which had a picture (recall).

| Claim | Outcome |
|---|---|
| recall-scores | Reproduced |
| rt-false-memories-longer | Reproduced |
| imagery-subgroups | Reproduced |
| imagery-correlates-with-proneness | Reproduced |
| imagery-lower-than-norm | Blocked: data missing |
| table1-pictures-over-words | Reproduced |
| table1-words-over-pictures | Not reproduced |
| table1-encoding-pictures-loc | Partially reproduced |
| table1-encoding-words-none | Reproduced |
| table1-encoding-words-over-pictures | Partially reproduced |
| table1-false-memory-none-over-ww | Reproduced |
| table1-false-memory-over-pp | Not reproduced |
| table2-imagery-correct-none | Not reproduced |
| table2-imagery-wp-ww | Not reproduced |
| table2-imagery-wp-pp | Not reproduced |
| encoding-hallucination-none | Reproduced |
| encoding-delusion-none | Not reproduced |
| table3-recall-pp-pw | Partially reproduced |
| table3-recall-pp-ww | Partially reproduced |
| table3-recall-ww-none | Reproduced |
| table3-recall-false-none | Reproduced |
| table4-imagery-pp-ww | Not reproduced |
| table4-imagery-correct-none | Reproduced |
| table4-imagery-wp-ww | Not reproduced |
| table4-imagery-wp-pp | Not reproduced |
| recall-hallucination-none | Reproduced |
| recall-delusion-none | Reproduced |
| scores-not-associated-with-imagery | Reproduced |
| table5-imagery-slower-false-memories | Reproduced |
| table5-other-response-times | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The paper used SPM8. This entry uses a Python port of the SPM8 steps its Methods name. The paper
leaves open the event duration, the exact template, and which auditory score is a covariate, among
other details. The notebook shows every reading, and several outcomes rest on the ones the claims
file lets decide. With events of 3.5 s and the non-verbal auditory score, the main recall finding
(table4-imagery-wp-ww) would be reproduced in full under one of the two rules for matching regions.

The attempt asked a reader whether the non-verbal score should decide, since only that score matches
Table 5 to within 0.01. The reader kept the claims file as it is: the paper does not say which score
it used, so the sum decides. No outcome changed. With only the score changed to the non-verbal one,
table2-imagery-correct-none and encoding-delusion-none would be reproduced, and table2-imagery-wp-pp
and table4-imagery-wp-ww partially reproduced.

The dataset describes the non-verbal items as "related to auditory hallucinations", so the sum is very
probably not the score the paper used.

The files' event times are too late for the images. They are used 4 s earlier, the shift that fits
events of 3.5 s best. Impulses, the model that decides, fit best 1 to 3 s earlier, and equally well, so
-4 s is not the best fit for them and the size of the shift is an assumption. With impulses at -3 s eight
of the 22 image outcomes would differ. The notebook's summary lists them. The files do not say which runs
the paper left out, so they are inferred. The notebook shows every image claim at six shifts, with the
paper's 263 volumes kept, and for every choice of left-out runs. table3-recall-pp-pw depends on these
choices most of all.

Checks made: scores, counts and subgroup sizes against the paper; event labels against
`participants.tsv`; duplicate images and event files; matrix, voxel size and TR; the clock of the
events against the images, by run length; the normalisation on known deformations and on the
participants' images; the voxels tested around each printed peak; atlas labels and template
warp against the printed coordinates.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/stephan-otto-2017-01.yaml`](../../attempts/stephan-otto-2017-01.yaml).

- `reproduce_stephan_otto_2017.ipynb`: the analysis. It takes about 15 minutes on 4 CPUs, most of it
  realigning and normalising the 52 runs, once and again for the 263-volume variant.
- `falsememory.py`: loading the dataset and the templates, the event clock check, and the
  first-level analysis.
- `grouptests.py`: the paper's group tests and the rules that decide whether a region is found.
- `spmlike.py`: a NumPy port of parts of SPM8 (realignment, old normalisation, first-level model,
  random-field p-values). Other notebooks can import it.
