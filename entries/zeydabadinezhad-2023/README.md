# Zeydabadinezhad et al. (2023), vagus nerve stimulation in ferrets

Reproduction of the claims of doi:10.1371/journal.pone.0295297 on SPARC dataset 537, version 1
(doi:10.26275/le2j-j2gf). Seven ferrets had 10 minutes of baseline and 10 minutes of vagus nerve stimulation at
10 or 30 Hz. The paper computes 29 features of the gastric signal per minute, selects some by a vote of several
methods, and trains a Random Forest to separate baseline from stimulation.

- `reproduce_zeydabadinezhad_2023.ipynb` checks the data and tests all 22 claims.
- `egg.py` reads the dataset by byte range from the archive, recomputes the features from the raw signal, and holds
  the feature selection and the classification.

The main analysis starts from the deposited feature tables. Raw traces of two sessions that SPARC:537 lacks come
from the paper's Zenodo deposit (doi:10.5281/zenodo.8421901).

## Checks of the data

- Feature tables against the raw signal, for all 14 sessions. RMS is recovered to a median of 0.001 % when each minute
  is filtered from 0.01 to 40 Hz. The documentation and the paper say 0.01 to 0.5 Hz.
- 26 of the 29 features are recovered with the definitions in `egg.py`. Mode, SpEn and HI are not matched exactly.
- The minute labels against the stimulation pulses in the raw signal. The pulses start in minute 11 in most sessions;
  in 63-21 at 10 Hz none are visible, and in 87-21 at 30 Hz the change is within the spread of the baseline.
- No session is deposited twice, by the RMS values of its windows.
- The one trace present in both archives (60-21 at 10 Hz) is the same sample for sample.

## Reading the result

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences
from the paper's method.

Several outcomes rest on an assumption about a detail the paper leaves open, and four depend on the random seed. The
notebook shows every reading that was run.
