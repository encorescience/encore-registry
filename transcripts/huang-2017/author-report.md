## Report: huang-2017, author run

### 1. Outcome per claim

| Claim | Outcome |
|---|---|
| electrode-counts | Reproduced (1205 of 1380 usable; all ten per-subject counts match exactly) |
| depth-fields-as-strong | Reproduced on the current release (0.0593 and 0.0658 V/m against 0.059 and 0.065) |
| fig7-literature-slopes | Partially reproduced (current release: means 0.795 voltage and 0.731 field are within tolerance; P03's field slope is 1.093 against 0.72) |
| individual-anatomy-matters | Reproduced under the MNI-distance pairs (t(89) = 3.91) and the nominal-spacing pairs (t(89) = 2.35). Not under the voxel-distance pairs (t = 0.66, p = 0.51). It is weaker than the paper's t = 5.60 under every reading. |
| fig3a, fig3b, fig3c, extended-fov-better, csf-matters-for-magnitude, three-layer-skull-no-gain, dti-no-advantage | Blocked, `data_missing` |
| voltage-correlation, fig5e, field-correlation-per-subject, fig5fg, fig6a, p014-lateral-montages, max-field-08-at-2ma, prediction-error-maxima, fig6c, optimal-conductivities, median-better-distribution, median-magnitude-not-different, calibrated-magnitude-unbiased, peak-under-electrodes (14) | Blocked, `too_large` |

The models are my own substitute: a finite-volume solver on the data set's 1 mm segmentations, with the paper's literature conductivities. The paper's FEM software (ScanIP and Abaqus) is commercial and could not be installed.

### 2. What was found about the dataset
- **Versions:** the current `live/data.tar.gz` holds exactly twice the voltages of `live/old/data.tar.gz`. I pinned the current release (unversioned; MD5 sums are in the notebook header). The paper's field SDs match the current voltages, not the older ones.
- **Sign of the voltages (minor):** the sign relative to the stimulation pads differs between subjects. P06, P010 and P011 have the opposite sign to the other ten montages, and nothing documents it.
- **Voxel coordinates (minor):** they are voxel indices, not the millimetres the descriptor states. This shows in P010, which has 1.5 mm voxels along y.
- **P014 montages (minor):** the descriptor does not say which is which. The pad positions show P014B is the mid-line montage, not P014A as the claims file guessed.
- **Missing data (major):** there are no raw, per-session, per-current or per-frequency values, no DTI, no alternative models and no model predictions.
- **Checks that passed:** counts, duplicate tables (none found), segmentation labels, Corrected files (only the occipital pad moved), and the contact spacing that separates depth from cortical electrodes.

**Assumptions:**
- Each montage's model sign is set from its own voltages.
- The subgaleal electrodes are treated as insulating.
- Voxel coordinates count from 1 (Matlab).
- Positions are moved between subjects with an affine fitted to each subject's electrodes.

**Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
- Which coordinates set the distance between paired electrodes? For P03 the voxel coordinates give 69 pairs, against the paper's 45.
- Which pad does the voltage sign refer to?
- What conductivity did the subgaleal electrodes have?
- What were the start point, bounds and mesh of the Pattern Search?
- Which release's voltages did the published analysis use?

No questions were asked of a reader.

### 3. Where the protocol was unclear, wrong or missing something
1. CRCNS has no versions, but this data set keeps an older release under `live/old/` whose voltages differ by a factor of 2. The protocol does not say how to treat an old release in the same unversioned data set. I pinned the current one and showed both side by side.
2. Data set versus readings: the release is not a method reading, yet it decides the magnitude claims. I judged each claim on the pinned release and said so in a deviation.
3. Substituting a solver for commercial software is not covered (`not_runnable` versus a substituted model). I treated the voxel solver as a substituted model and recorded it as a deviation.
4. Readings that differ in outcome: the "reproduced under any reading" rule made individual-anatomy-matters reproduced, even though the main voxel reading fails. I applied the rule and reported every reading in the notes.
5. A `major` finding needs a dedicated output cell. The missing-data finding points at the shared `sanity` tag, because adding a cell would have meant another full run.
6. Splitting work across notebooks is not addressed, and notebooks cannot pass results to each other (no local files). That made it impossible to split the conductivity search into pieces under 60 minutes each.

### 4. Runtime and failures
- About 3 h 25 min wall time.
- The final notebook runs in 15 min. `tools/entry.py lock`, `all` (0 errors, pass) and `handover` have all been run.
- **Failure:** the second notebook, which ran the 2 mm conductivity search for 13 subject-montages and then the 1 mm models, did not finish within a 100-minute limit and was stopped. In development, one search on P03 took 4.5 min, so I had expected about 40 min. Its progress was not saved, so how far it got is unknown.
- I removed that notebook from the entry and recorded its 14 claims as `too_large`.

Nothing is committed.
