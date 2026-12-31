I answered all 12 of the verifier's problems, and no outcome changed: 21 reproduced, 4 partially reproduced, 1 not reproduced. The headline P3b result is more fragile than round 1 showed. The entry was re-run from clean, both notebooks passed, and the entry's check reports 0 errors. Nothing is committed.

## New findings
These come from the paper's own averaged `.erp` files on OSF, which record how the authors processed the data.

- **Artifact channels:** the authors tested 19 scalp channels. The claims file names only "all" (26 here) or "the cluster", and calls "all" better supported.
    - With all channels, the parent education and P3b correlation is r = .25, p = .032 (reproduced).
    - With the authors' 19 channels it is r = .22, p = .057 (not reproduced), and Step 1 of the regression becomes partially reproduced. Across four more seeds, p runs from .043 to .062.
    - With the rest of the authors' processing added, p = .036.
    - I kept the outcome as the claims file directs, stated this dependence, and asked a reader.
- **20 ms shift:** the Methods say stimulus codes were shifted by 20 ms, but in the visual task they were not. Without the shift, all 74 visual waveforms line up with the paper's (median r = 1.000). This is recorded as a finding.
- **Visual data quality:** the paper's "cluster" aSME column appears to be channel Pz alone. At Pz, all six values fall within tolerance. The outcome stays partial, and a reader is asked.
- **MMN frequent tones:** the choice I had assumed is confirmed by the files, so the trial-count claim no longer rests on an assumption.

## Corrected or added
- **MMN and P3b correlation:** now described as a borderline miss with one recording missing, not a contradiction. The notebook computes the test's power (53%).
- **Headline result:** the text now says it does not hold in the wider sample (p = .095).
- **Lost data:** sub-114's rejected trials come almost entirely from Fp2, which the authors did not test. The participant missing under the `filter` variant is sub-040.
- **d' outlier:** the check now runs under all eight d' readings. The z below -3.29 appears only if participants excluded for low accuracy are kept.
- **Also added:** a per-participant table, labels on the wider sample's assumed rules, three new findings, the round-1 verification record and two reader questions in `questions/isbell-2024.yaml`.

## Not done
- **EEGLAB's ICA settings:** compared on 21 recordings only, because the full sample did not fit the time. Differences were small (median 0.02 uV), but one participant changed by about 1 uV, so an effect on results near p = .05 is not ruled out.
- **EEGLAB itself:** not run, because it needs MATLAB.
- **Run time:** the main notebook took 59 minutes, just under the 60-minute limit. `entry.yaml` still says 52 (and 42 for the seeds notebook, which took 48), because changing it would have forced another full run.
- **Finish time:** the final run ended at 16:08, after the 15:58 stop. Only the record, the reader questions and checks came after it.
