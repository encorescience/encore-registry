The round-1 revision of `khazaei-2024-01` is finished, and none of the 14 outcomes changed. The verifier agreed with all of them. The final `all` run passed with 0 errors in 26 minutes, and nothing is committed.

## Problem the verifier did not catch
Many performance results depend on how trials are scored, and the behaviour files have two scoring problems:
- **Trials with no possible answer:** the first trial of a 1-back block and the first three of a 3-back block have nothing to compare with. The claims file's rule counts them as wrong.
- **Wrong answer key:** one whole 3-back block has a key that marks 1-back repeats, so every response in it scores as wrong. Another 26 trials per subject disagree with the letters shown.

With the unanswerable trials left out:
- `hbo-performance-highest-3back` drops from 4 of 5 region matches to 0.
- The early 3-back minimum in `performance-trial-trends` disappears.

With either problem corrected, `hpi-3back-higher-exciting` would meet its full criterion. The claims file does not name these scorings, so they are shown as variants and do not set outcomes.

## Changes for each point in the report
- **Shared performance curve (B1):** I confirmed that the same curve appears for all five participants in Figures S1 to S5. The average across participants is now run as a variant; it would make `hbo-performance-highest-3back` partial. Two questions for a reader are in `questions/khazaei-2024.yaml`.
- **HbT window (B2):** I added energy traces and other window starts. The window stays as the Methods define the session. Starting it 5 s after the first letter would meet the full criterion under one energy reading.
- **Missed responses (B3):** they cluster at the start of blocks, not at trial 22. Response rates by position and the full epochs are now printed.
- **Skin conductance impulses (B4):** the inverse filter is replaced by a sparse deconvolution following the [cited paper](https://par.nsf.gov/servlets/purl/10220610). It gives 9 of 10 on `hai-music-differs`; the skin conductance peak reading still gives 10 of 10.
- **No single reading supports everything (B5):** a new table and the summary say so.
- **Smaller points (B6 to B9):** I added the printed r values, evidence for the participant mapping, flags for weak fits, and the autocorrelation of trials. The region map now matches the label positions in the dataset's PDF.

I added three findings at the end of the record: the wrong key (major), the unanswerable trials (minor), and the shared curve (about the paper).

## Not done
- **Main-text Figures 4 to 8:** they were not supplied, so I could not compare against them.
- **Deconvolution code:** the authors' code is not public. Mine follows their description, with a penalty chosen on simulated signals only.
- **Paper's scoring:** the exact p-value matches do not show which scoring the paper used, so it is now a question for the authors.
