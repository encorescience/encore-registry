# Zeydabadinezhad et al. (2023), vagus nerve stimulation in ferrets

Reproduction of the claims of doi:10.1371/journal.pone.0295297 on SPARC dataset 537, version 1
(doi:10.26275/le2j-j2gf). Seven ferrets had 10 minutes of baseline and 10 minutes of vagus nerve stimulation at
10 or 30 Hz. The paper computes 29 features of the gastric signal per minute, selects some by a vote of several
methods, and trains a Random Forest to separate baseline from stimulation.

- `reproduce_zeydabadinezhad_2023.ipynb` checks the data and tests all 22 claims.
- `robustness_selection_and_scores.ipynb` repeats the selection with every method cross-validated, on permuted labels,
  inside each training fold and on ten 80 % training sets, and the scores with other resampling and a tuned forest.
- `robustness_signal_processing.ipynb` uses the band and windows of the Methods, takes the stimulation line out of the
  signal, and tries other readings of the features.
- `checks.py` holds what the two robustness notebooks share.
- `egg.py` reads the dataset by byte range from the archive, recomputes the features from the raw signal, and holds
  the feature selection and the classification.

The main analysis starts from the deposited feature tables. Raw traces of two sessions that SPARC:537 lacks come
from the paper's Zenodo deposit (doi:10.5281/zenodo.8421901).

## Checks of the data

- Feature tables against the raw signal, for all 14 sessions. RMS is recovered to a median of 0.001 % when each minute
  is filtered from 0.01 to 40 Hz. The documentation and the paper say 0.01 to 0.5 Hz.
- 25 of the 29 features are recovered with the definitions in `egg.py`. Mean, near 0 after the filter, agrees within
  0.07 uV in 95 % of windows but not in rank. Mode, SpEn and HI are not matched.
- The minute labels against the stimulation pulses in the raw signal. The pulses start in minute 11 in most sessions;
  in 63-21 at 10 Hz none are visible, and in 87-21 at 30 Hz the change is within the spread of the baseline.
- No session is deposited twice, by the RMS values of its windows.
- One trace was compared between the two archives (60-21 at 10 Hz) and is the same sample for sample.
- No deposited code, text file or spreadsheet mentions the 40 Hz limit. The only filter bounds in use there
  are 0.01 and 0.5 Hz.

## Reading the result

The outcomes are for the feature tables the authors deposited. Their band (0.01 to 40 Hz) and windows (no overlap) are
not those of the Methods. The summary of the first notebook lists what 17 of the claims would be with the band and windows of
the Methods; the selection and the scores still follow the authors' code there. Four claims were not judged that way,
and one is tested on the filter as written.

Selected features beat all features and random features in Figs 3 and 5, and here under the same scheme, in which the
features are chosen on the samples that are then scored. Permuted labels give a gain as large as
this attempt's (about 0.05 in AUC; the paper's are 0.07 to 0.08), and selection inside each training fold leaves none.

The outcomes for Figs 3 and 5 assume that all samples are used, as in the authors' code. On an 80 % training set, at the
claims' own seeds, the AUC claim fails at 10 Hz and is partial at 30 Hz. At 10 Hz a contribution of the stimulation
pulses to the scores cannot be excluded.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

Most outcomes (18 of 22) rest on an assumption about a detail the paper leaves open, and four depend on the random seed. The
notebook shows every reading that was run.
