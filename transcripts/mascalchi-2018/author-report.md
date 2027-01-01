The repeat attempt at `mascalchi-2018` is finished. The final clean run passed, `entry.py check` gives 0 errors with the record in place, and the handover is built. Nothing was committed, and I saw no earlier attempt's results.

Of the 16 claims, 10 are reproduced (one rests on an assumption), 2 partially, 2 are not reproduced and 2 are blocked.

## 1. Outcomes

Values are controls, then SCA2, and p is corrected. Diffusivities are in 10^-3 mm2/s. BC is the brainstem-cerebellum.

| Claim | Outcome | Result |
|---|---|---|
| `baseline-bc-diffusivity-medians` | partially reproduced | MD 0.819, 1.246; AD 1.055, 1.460; RD 0.713, 1.154; all p 2.9e-05; 2 of 6 values within tolerance |
| `baseline-bc-fa-median` | reproduced | 0.198, 0.142; p 2.9e-05 |
| `baseline-bc-mo-median` | reproduced | 0.355, 0.245; p 0.008 (the paper has p < 0.001) |
| `baseline-bc-diffusivity-peak-locations` | reproduced | all 6 values within tolerance; largest p 1.1e-03 |
| `baseline-bc-fa-peak-location` | reproduced | 0.152, 0.121; p 5.2e-04 |
| `baseline-bc-fa-peak-height` | reproduced | 0.133, 0.191; p 2.9e-05 |
| `baseline-bc-diffusivity-mo-peak-heights` | partially reproduced | all four lower in SCA2; 3 of 8 values within tolerance |
| `baseline-bc-mo-peak-location-same` | reproduced | 0.917 in both groups |
| `baseline-cerebrum-no-difference` | reproduced, on an assumption | smallest p 0.056; 0.045 under the other reading |
| `fig3b-mo-negative-values` | reproduced | SCA2 higher in 12 of 12 bins |
| `followup-same-pattern` | reproduced | 14 of 14 metrics in the paper's direction |
| `rate-bc-md-median` | reproduced | -0.0035, 0.0188 per year; p 5.6e-04 |
| `rate-other-metrics-no-difference` | not reproduced | BC medians of AD (p 0.0038) and RD (p 0.0013) also change at different rates |
| `rate-clinical-no-correlation` | blocked, data missing | no clinical data in the dataset |
| `srm-bc-md-median` | not reproduced | 1.56 on the change, 1.53 on the rate; the paper has 1.2 ± 0.12 |
| `srm-md-between-clinical-scales` | blocked, data missing | no IACRS or ICARS scores |

**Two outcomes depend on the segmentation masks.** With my first, cruder masks, the cerebrum claim would fail (p 0.036) and the response mean would pass (1.26 on the rate). I improved the masks because they looked uneven, but only after seeing group results from the first version. The notebook and record say so, and the first version is kept as a variant.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Major:** there are no clinical data (triplets, disease duration, IACRS, ICARS).
- **Minor:**
  - The follow-up of `sub-SCA206` has 11 of 15 diffusion directions, and neither the README nor the paper mentions it.
  - Ages and intervals between examinations differ slightly from the paper.
  - The T1 images are described as sagittal but stored as 160 slices from foot to head.
  - The diffusion images have no JSON sidecar.

**Assumption:** voxels without a diffusion value are counted, as 0. The paper says the histograms are "normalized over the total number of voxels". This decides the cerebrum claim.

**Main substitutions:** SynthSeg 1.0 replaces FreeSurfer 5.3 with manual edits. The FSL and CAMINO steps are re-implemented.

**Questions for the paper's authors**
- Are voxels without a diffusion value counted, and as what value?
- Which tests form the family for the Holm-Bonferroni correction?
- Is the response mean computed on the change or on the yearly rate?
- Can the edited masks and in-house scripts be shared?

**Questions asked of a reader:** none.

## 3. Protocol points

1. **Software that cannot be locked:** the protocol does not clearly separate substituting such software (FreeSurfer, FSL, CAMINO) from `not_runnable`. I substituted and recorded deviations.
2. **Readings that disagree:** "the outcome all readings give" and "reproduced under any reading" are not reconciled with step 1.6. I followed each claim's criterion, and used `assumed` for the cerebrum claim.
3. **Changing a pipeline after seeing results:** there is no rule for this. I disclosed the change and kept the old version as a variant.
4. **Text-only edits:** correcting a number in the prose forces a full rerun, because the run stamp covers the whole entry. I did the rerun.
5. **Local-path check:** `entry.py check` flags `/data/` inside a URL as a local path. I reworded the string.

## 4. Runtime and failures

- **Runtime:** the final run took 2588 s (43 minutes) on four cores. The work ran from 03:47 to 08:04 UTC.
- **Stale numbers:** six passages in the notebook text quoted an earlier run. I corrected them and reran, and the output was identical to the run before. No outcome changed.
- **Unreadable file:** OpenNeuro returned HTTP 500 for the object behind all 50 `T1w.json` sidecars, so I never read them. The analysis does not need them.
- **Fixed during development:**
  - T1-to-diffusion registration failed in about 13 examinations.
  - The tensor fit crashed on non-finite values.
  - Brain extraction stalled inside the brain.
  - One step ran out of memory.

The record is `attempts/mascalchi-2018-02.yaml`, the entry is in `entries/mascalchi-2018`, and the verifier's files are in `executed/mascalchi-2018/handover`.
