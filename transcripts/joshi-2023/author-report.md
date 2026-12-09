I did steps 1 to 5 and ran the handover (step 6). `tools/entry.py all` passes with 0 errors, and the notebook runs in 35 min. I did not commit anything.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| methods-epochs | not_reproduced |
| ed1-plant-validation (data elsewhere: Zenodo 10.5281/zenodo.7615939) | reproduced |
| The other 23 claims | blocked, `data_missing` |

- **methods-epochs:** the files hold 68 W-track epochs against the paper's 61. Per rat it is 11/20/11/18/8 against 10/17/14/12/8, so only rats 1 and 5 are within tolerance. The 24 epochs that pass the decode criteria cannot be counted, because there are no positions to decode.
- **ed1-plant-validation:** the median offsets are 0.008 s for both annotation types, the IQRs are 0.016 s and 0.008 s, and the annotation counts are 114 and 66. The plant times are the paper's own algorithm output as deposited; I could not re-detect them because the tracking is not public.
- **The 23 blocked claims** all need the nose or forelimb positions, and some also need sorted units. Neither the dandiset nor Zenodo has them.

**2. Dataset**

I pinned version 0.260915.1202. It is the only published version, the paper cites the draft, and the draft has identical assets.

What I found in the data:
- **No behaviour (major):** the files hold raw broadband signal, IMU, epoch and task tables, and video frame timestamps. There is no tracking, video, LFP, spikes or units.
- **Mislabelled positions (minor):** the `Position` series are video frame indices stored as `SpatialSeries` in meters.
- **Epoch counts (major):** the W-track counts differ from the paper's, and Lotus session 03 is absent.
- **Electrode locations (minor):** the electrode table's location is `None` everywhere. Only the electrode groups carry an area.
- **Missing samples (minor):** one sleep epoch in Peanut_01 is missing 519 s of samples.
- **Short epochs (minor):** three Roqui epochs end, in the epoch table and the signal, before their video does. One sleep epoch is 6.5 s long against 1190 s of video.
- **IMU (minor):** the headstage sensors are all zero in 14 of 20 files.
- **Lotus_02 (minor):** the sleep tags are misnumbered.

Clock check: the run epochs have a higher theta peak than the sleep epochs in 21 of 22 sessions, against 2 of 22 with the labels shifted by one epoch. It does not hold for Roqui_05.

Findings about the paper:
- `validate_plant_times.m` computes the touchdown IQR from the fingersplay offsets. That code gives 0.016 s; the paper's 0.008 s is the correct value.
- The Methods say "eight to twenty" run sessions, but the per-rat counts in the same sentence go only up to 17.

I made no assumptions, apart from the rat numbering, which I took from the claims file; the tetrode counts in the files agree with it. There are no questions for the paper's authors and none for a reader.

**3. Where the protocol was unclear**

1. `measured` must have one value per expected value and allows no null. For methods-epochs I recorded 6 of the 7 values and said in the notes that the decode count was not measured.
2. There is no outcome for a claim that is partly blocked by missing data. I applied the criterion to the part I could test; that part fails, so it decides the outcome anyway.
3. The clock-check contrasts in the protocol assume behaviour or trials. With neither, I compared theta peaks in run and sleep epochs, with shifted labels as the control. That check takes about 33 of the 35 minutes, against the "aim for under ten minutes" guidance, and the protocol doesn't say how to weigh the two.
4. The protocol doesn't say whether checking the paper's numbers against its own deposited intermediate output (here, plant frames) counts as a test of a `data: elsewhere` claim. I counted it as one and recorded the deviation.
5. The Zenodo deposit has per-epoch result files for many of the blocked claims. I did not use them, because they are the paper's own outputs and the claims file names Zenodo only for ED1.
6. Any edit to the entry forces a full run. Fixing text cost three runs of about 35 minutes each.

**4. Runtime and failures**

The session ran from 02:45 to about 05:56 UTC. My first scratch run failed on the Peanut files, which have no analog module; I fixed that in the helper.

The repository root has untracked files (`.bashrc`, `.gitconfig`, `.idea`, `.mcp.json`, `scripts` and a few others). They were created at 02:43, before this run, and are character devices; I believe they are mount points from the sandbox. I left them alone.

I did not search other archives for another deposit of this paper's data.
