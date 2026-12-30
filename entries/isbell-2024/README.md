# Childhood family SES and adult MMN and P3b (Isbell et al. 2024)

Tests the findings of Isbell, Rodas De León and Richardson (2024, PLOS ONE, doi:10.1371/journal.pone.0307406) on OpenNeuro
ds005863, snapshot 2.0.0, from the raw EEG of the passive auditory and active visual oddball tasks.

- `reproduce_isbell_2024.ipynb` has every claim, under every reading the claims file names and several processing variants.
- `seeds_isbell_2024.ipynb` repeats the analysis under four more seeds of the ICA and the bootstrap, and compares two settings of the ICA.
- `oddball.py` loads and processes a recording, `fast_infomax.py` is the compiled ICA, and `claims_tests.py` holds the tests and criteria.

Outcome. 21 of 26 claims are reproduced, 4 partially and 1 not (the correlation of MMN with P3b, r = -.23 against -.26, p = .075).
The count includes one check of the registry's own, that the paper's participants can be found in the dataset.
The main finding, parent education with the P3b (r = .25, p = .032), is close to the threshold. With the 19 artifact channels that the paper's own files record,
in place of all 26, p = .057, and that result depends on the seed of the ICA (p = .043 to .062 under four further seeds, significant under two). In everyone in the dataset who passes the stated rules p = .095. The MMN and P3b correlation is a borderline miss with one recording missing, not a contradiction.
A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Outside the dataset. The paper's table on OSF (https://osf.io/43h75/) gives the participant IDs and exclusion flags. Its measured values, and the paper's
averaged .erp files there, are shown beside the ones computed here and enter no outcome. The .erp files show that the paper's visual codes were not shifted by the
20 ms its Methods state.

Checks made, with no problem found. Channel names, units and sampling rate of the 212 oddball recordings; event tables equal to the marker files, code by
code and sample by sample; no recording deposited twice; trial counts equal to the design in the visual task, apart from two recordings with lost data, and
at most two tones short of it in the auditory task;
the waveforms of the paper's sample equal to the paper's own in timing (at a lag of 0 ms, once the visual codes are left unshifted as in the paper's files). For recordings
outside that sample the timing was checked only against the group's mean, which is a weak check.

Run time. The main notebook took 45 minutes on one runner and 79 on a slower one, where the cell that processes the recordings took 69, longer than the default limit of 60 minutes for a cell in
`tools/entry.py run` (pass `--timeout 7200`). The two runs agree on every outcome.
