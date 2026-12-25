The entry and the record are written, and both `check` and `run` pass. The run took about 10.5 min, and the handover is built in `executed/joshi-2023/handover/`. Of the 25 claims, one is reproduced, one is not reproduced and 23 are blocked, because the dandiset has no position or limb tracking. I did not come across any earlier attempt's results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| methods-epochs | not reproduced: the files hold 68 W-track epochs where the paper reports 61. By rat: Jaq 11 (paper 10), Roqui 20 (17), Lotus 11 (14), Monty 18 (12), Peanut 8 (8). The 24-epoch decode count could not be computed. |
| ed1-plant-validation (tested on the Zenodo deposit) | reproduced: medians 0.008 s for both annotation types, IQRs 0.016 and 0.008 s, 114 and 66 annotations |
| the other 23 claims | blocked, `data_missing` |

**2. The dataset (version 0.260915.1202)**
- **Version.** This is the only published version. The draft the paper cites holds the same assets, sizes and blobs, so I pinned the published one.
- **What the files hold.** Each of the 22 files is one day of raw 30 kHz voltage, plus epochs, a task table and well pokes. There is no nose position, no DeepLabCut tracking of any body part, no video, no LFP and no sorted units. Nearly every claim needs the tracking, which is why 23 are blocked.
- **Findings recorded**, with severity:
  - The tracking is missing (major).
  - The position series hold video frame indices but are stored as positions in meters (minor).
  - Which epochs the paper used is not documented; the files hold 68 W-track epochs, the paper 61 (major).
  - Lotus has no session 03 and 3 fewer W-track epochs than the paper reports for that rat (major).
  - In three Roqui epochs the video frames run past the epoch's stop time; one is a 7 s sleep epoch with 19.8 min of frames (minor).
  - One Peanut sleep epoch has voltage for only 486 of its 1005 s (minor).
  - Every electrode's location is `None`, and nothing marks the cell-layer or theta reference tetrodes (minor).
- **Finding about the paper's code.** `validate_plant_times.m` computes the touchdown IQR from the fingersplay offsets, which gives 0.016 s where the paper reports 0.008 s.
- **Checks that passed.** The voltage, video frames and pokes share the epochs' clock: pokes come at 10 to 140 per minute in W-track epochs and about 0 in sleep. Run video is 125 frames/s, as the paper states. The voltage is in µV at 30 kHz.
- **Assumptions:** none. **Questions for the paper's authors:** none. **Questions to a reader:** none.
- **Possible extra dataset:** none found. A DANDI search turned up no other dandiset from the authors.

**3. Where the protocol was unclear or missing something**
1. The Zenodo deposit holds the paper's per-epoch results behind the figures (for example the per-epoch correlations in `Figure1EF_EDFigure2.mat`). The protocol does not say whether such outputs can decide a claim when the dataset lacks the inputs. I did not use them, since they are results and not data, and said so in each blocked claim's notes.
2. ed1 is `data: elsewhere`, but the deposit holds the algorithm's plant frames, not the tracking, so the claims file's plant-detection method cannot be applied. I tested the deposit's plant frames against its annotations, as the deposit's script does, and recorded this as a deviation.
3. methods-epochs has two parts and only one could be tested. The protocol has no rule for that case. I applied the criterion as written: the W-track counts fail, so not reproduced, and `measured` omits the decode count.
4. `EDFigure3.mat` (52 MB) may hold per-run stepping cycles that could test ed3-trotting as `elsewhere`. The claims file names no outside data for that claim, so I did not open it beyond its top level. A reader may want to look.
5. The DANDI API returned 503 for about 10 minutes at the start. I read the version manifests from the S3 bucket meanwhile, and the helper module retries.

**4. Runtime and failures**
- The notebook takes about 10.5 min, just over the 10-minute aim. Most of it is the per-epoch check that each epoch has voltage samples, which reads the voltage timestamps by bisection.
- Peak memory was under 0.2 GB in development.
- Nothing failed in the final run. The work took about 1 h 15 min of the 5-hour window.

Files are in `entries/joshi-2023`:
- `reproduce_joshi_2023.ipynb`
- `joshi_data.py`
- `entry.yaml`
- `README.md`
- `requirements.in` and `requirements.lock.txt`

The record is `attempts/joshi-2023-02.yaml`.
