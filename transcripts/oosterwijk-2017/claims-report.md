I've written `claims/oosterwijk-2017.yaml`: 33 claims, and nothing the claims needed was missing.

**Quote check:** run exactly as you gave it, with only `paper/10.1093-scan-nsx037.txt`, `claims_check.py` reports 27 problems. 18 are quotes and 9 are p-values, and all of them come from the supplement. The supplement is only in `paper/` as a `.docx`, which the checker can't read. I extracted its text to a temporary file and passed it as a second text, which gives 0 problems. The next reader has to do the same; the file's header says so.

## Text and code read
- **Article:** the PubMed Central full text (PMC5490677), including Methods and legends. There was no PDF, and the main figure images were not supplied.
- **Supplement:** `nsx037_supp.docx`, all text, tables and figure images.
- **Code:** `lukassnoek/SharedStates` at `8be60c7c` and `lukassnoek/skbold` (branch SharedStates) at `8f791d72`.
- **Authors' printed results:** the notebooks show the authors' own outputs, including per-subject scores, and I saw these. I did not look at the dataset's files.

## Claims

| | Count |
|---|---|
| Claims | 33 |
| With quotes | 33 |
| With statistics | 15 |
| With expected values | 12 |
| With criteria | 33 |

They cover self and cross decoding, recall, individual differences, other-to-self decoding, condition-average decoding, the optimization set, success ratings, the weight map and the univariate contrasts.

## Details the paper leaves open
- **High-pass filter:** 100 s (the FEAT default), or none.
- **Confound regressors:** nothing added, six motion parameters, or temporal derivatives.
- **Bonferroni count:** 3 tests (best supported by the supplement), or 6.
- **Univariate voxel threshold:** the paper prints "0.005 (z = 2.7)", but p = 0.005 is z = 2.58. Both are readings.
- **Registration to standard space:** nonlinear (FNIRT), or linear.
- **Combining the two self-task runs:** fixed effects, stated as an assumption.
- **Condition-average scores:** averaged over folds, or pooled counts.
- **Weight map:** absolute value taken after averaging over iterations (as in the code), or before.
- **Parameter search:** the settings held fixed during the first step are assumed to be the final ones.

Some cut-offs are the registry's own, because the paper gives no rule. Examples are how many named regions must be present and what counts as "two groups" of subjects. Each is labelled that way.

## Where the code departs from the Methods
The criteria follow the Methods, and the code's choice is kept as a variant:
- The code selects voxels before standardizing, and scales class means by their standard deviation.
- It leaves undefined precision unset in the permutations.

## Gaps and inconsistencies
- **Not in the repository:** the FEAT design files, the preprocessing scripts and the parameter-search code. The paper also doesn't say which two subjects were excluded.
- **Numbers taken from images or notebooks:** Figure 3's values come from Supplementary Figure 5 and the authors' notebook. Supplementary Figure 8 shows bars only, so its values come from a notebook.
- **Supplementary Figure 8:** its legend says all scores except interoception in the cross-analysis have p < 0.001. The notebook disagrees, for example p = 0.098 for action recall in the cross-analysis. This and smaller mismatches are listed in the header.
