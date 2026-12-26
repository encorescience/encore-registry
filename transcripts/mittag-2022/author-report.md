The attempt on Mittag et al. (2022) is recorded, passes the entry checks and is ready for verification. One claim is reproduced, in a single infant and on an assumption. The other 20 are blocked because the dataset holds only that one infant.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| `sec32-reliable-assr` | Reproduced, on an assumption, in the one infant available |
| `fig2c-auditory-cortex-maximum` | Blocked, `data_missing` (needs an average over infants) |
| `fig3-…`, both `table2-…`, and `disc41-…` (5 claims on group, age or hemisphere effects) | Blocked, `data_missing` |
| All `fig4-…` and `disc43-…` (11 claims on later language and gesture scores) | Blocked, `data_missing` |
| Both `table1-…` and `methods-infant-groups-matched` (3 claims) | Blocked, `data_missing` |

For the tested claim, the averaged response follows the stimulus sweep in the temporal sensors:
- **Strength:** it exceeds the 95th percentile of noise-only averages for both measures and both baselines, under all five seeds and in all 20 all-temporal tests. The correlation with the stimulus is small (0.036 or 0.065, depending on the baseline).
- **Timing:** the correlation peaks at the paper's 40 ms lag.
- **Disagreement:** one reading fails. Averaging single-epoch power over the cleanest 60 epochs shows no response.
- **Not settled:** the paper's "high signal-to-noise ratio", because it gives no level for it.

## 2. Findings, assumptions and questions

**Dataset**
- **Major:** it holds one infant where the paper has 53, with no age group, risk group or scores.
- **Major:** the FreeSurfer files its README describes are in no snapshot.
- **Minor:**
  - The infant's age is given as 15 years.
  - The silence between stimuli is 2.0 to 4.0 s, where the paper says 1 to 1.2 s.
  - The ECG channel holds no heartbeats.

**Paper**
- The 12-month sample does not add up: 48 less 17 is 31, but the paper reports 29.

**Main assumptions**
- "Reliable" means above the 95th percentile of sign-flipped averages.
- The time-frequency response is taken from the average over epochs.
- The wavelet width, stimulus envelope and temporal sensor set are also assumed, and are listed in the record.

**Questions for the paper's authors**
- How was a reliable response judged, and was the response taken from the average or from single epochs?
- How was the locking measure computed, and how was the number of sensors accounted for? At theta, noise alone gives 0.94 to 0.96 here, against 0.96 to 0.98 for the recording.

I had no questions for a reader.

## 3. Protocol points

1. It doesn't say when a claim about "all infants" or a "grand average" can be tested on one subject. I tested the per-infant claim and blocked the grand average.
2. "Do not download files to disk" conflicts with MNE, which needs the recording preloaded. I streamed all 1.7 GB into memory.
3. The instruction to read only parts of large recordings didn't fit either, because this claim needs every epoch.
4. It asks for variation over seeds but not for a noise reference when the claims file gives only "above zero". Every noise-only average passed that test, so I added the reference as an assumption.
5. It doesn't ask for analysis code to be tested on known signals. That check would have caught my worst bug (section 4), so I put one in the notebook.
6. It doesn't say how to record a decision rule that was fixed while the code was still faulty. I recorded it as a deviation.

## 4. Runtime and failures

The final clean run took 411 s, and the session took about 70 minutes.

- **Two bugs of mine, both fixed:** a transposed cross-talk matrix added large artefacts, and a wavelet error copied one frequency to every row. Until the second was fixed, the analysis wrongly showed no response. The verifier should look closely at `tfr` and `read_crosstalk` in `amnoise.py`.
- **Memory:** one early run ran out of memory, so the workers now copy only their own slice.
- **Scratch files:** the command to delete them was denied, so they remain in the runner's temp directory, outside the repository. They include epoch averages computed from the recording, but no dataset files.
- **Archive search:** Zenodo, figshare and OSF showed no other deposit of the paper's data. My OpenNeuro keyword search returned nothing usable.

Nothing was committed. The new files are `entries/mittag-2022/` and `attempts/mittag-2022-01.yaml`, and the handover package is in `executed/mittag-2022/handover/`.
