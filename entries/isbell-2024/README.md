# Childhood family SES and adult MMN and P3b (Isbell et al. 2024)

Tests the findings of Isbell, Rodas De León and Richardson (2024, PLOS ONE, doi:10.1371/journal.pone.0307406) on OpenNeuro
ds005863, snapshot 2.0.0, from the raw EEG of the passive auditory and active visual oddball tasks.

- `reproduce_isbell_2024.ipynb` has every claim, under every reading the claims file names and several processing variants.
- `seeds_isbell_2024.ipynb` repeats the analysis under four more seeds of the ICA and the bootstrap.
- `oddball.py` loads and processes a recording, `fast_infomax.py` is the compiled ICA, and `claims_tests.py` holds the tests and criteria.

Outcome. 21 of 26 claims are reproduced, 4 partially and 1 not (the correlation of MMN with P3b, r = -.23 against -.26, p = .075).
The count includes one check of the registry's own, that the paper's participants can be found in the dataset.
A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Outside the dataset. The paper's table on OSF (https://osf.io/43h75/) gives the participant IDs and exclusion flags. Its measured values are
shown beside the ones computed here and enter no outcome.

Checks made, with no problem found. Channel names, units and sampling rate of the 212 oddball recordings; event tables equal to the marker files, code by
code and sample by sample; no recording deposited twice; trial counts equal to the design, apart from two visual recordings with lost data;
evoked responses at the same latency across participants, as far as each recording's response is strong enough to tell.
