I finished steps 1 to 6 by 06:10 UTC, about one hour into the five. The entry is at `entries/gou-2024/` and the record at `attempts/gou-2024-02.yaml`. `check` gives 0 errors, the clean run passes in 111 s, and the handover is built in `executed/gou-2024/handover/` without the conclusions. I saw nothing from earlier attempts. Nothing is committed.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| figs1e-ln-model-no-change (simulation) | reproduced, rests on an assumption (`assumed: true`) |
| figs3-lnl-model (simulation) | reproduced, `seed_sensitive: true` |
| fig1b-natural-sparsity-varies (outside image database) | blocked, `other` |
| The other 39 claims (stimulus SI and all recording claims) | blocked, `data_missing` |

- **LN model:** at 360,000 frames per fill fraction the six normalized filters are 0.014 to 0.021 apart over the five seeds, under the 5% limit. At 3600 frames (0.16 to 0.19) and 36,000 frames (0.055 to 0.092) the criterion fails. The spread shrinks like sampling error, so the outcome rests on a long model stimulus.
- **LNL model:** under the claim's seed every part of the criterion holds under all three time-scale readings and both stimulus lengths. At 3600 frames, the seed plus 1000 fails the impulse-response part under two readings, which is why it is marked seed sensitive.

**(2) The dataset, assumptions and questions**

- **What it holds:** version 0.250602.0251 is the only published version, and the paper cites none. It has 282 files, one subject each. Each file holds one motion-corrected image series plus genotype, cell type and indicator. There is no stimulus, no epoch or laser timing, no ROIs and no dF/F traces in any file.
- **Findings recorded:**
  - Stimulus and timing missing (major).
  - The series carries a 3 Hz rate while the imaging plane says 13 Hz (major). The data support 13 Hz: the 2 s flash probe repeats every 27 frames, and the usual 11,994 frames come to 15.4 min.
  - The series is labelled dF/F but holds raw integer fluorescence (minor).
  - Nothing says which experiment a file belongs to, and file counts per cell type do not match the paper's fly counts (major).
  - No duplicate recordings were found.
- **Paper's Dryad deposit:** doi:10.5061/dryad.t1g1jwtbs holds processed data and figure code, but its files return 401 without credentials and were not staged for this run. I listed it under `missing_datasets`. The paper should be listed on DRYAD:t1g1jwtbs.
- **Paper's model code:** github.com/ClarkLabCode/SparsityLNL returns 404.
- **Assumption:** the LN model stimulus was long; the Figure S1E legend says the filters "fall exactly on top of one another".
- **Questions for the paper's authors:** the time unit, time step and stimulus length of the model simulations; and which 44 natural scene images were used.
- **Questions to a reader:** none.

**(3) Where the protocol was unclear**

1. It doesn't say whether to use `data_missing` or `dataset_missing` when the paper's own second deposit exists but can't be read and its contents are unknown. I used `data_missing` and gave `dataset_missing` as a second reason in the notes.
2. For an `elsewhere` claim whose source can't be reached from the run's network, none of the listed block reasons fits. I used `other` for fig1b. The Bielefeld database host was refused by the sandbox, and I did not bypass it.
3. Pure simulation claims are marked `data: elsewhere`, and `check` then requires `inputs` even though no outside data exist. I listed the paper's Methods as the input.
4. It's unclear how `seed_sensitive` applies when the seeds differ under only one of several readings. I set it true for the LNL claim.
5. The clock check has only one data stream to test. I limited it to checking the sampling rate against the flash-probe period.

**(4) Runtime and failures**

- The notebook takes about 2 minutes; the whole session took about one hour.
- My first metadata survey used threads and hung until its 30-minute timeout; it worked with processes in 30 s.
- A HEAD request to the S3 download link returned 403. I now take the S3 address from the asset's metadata instead.
