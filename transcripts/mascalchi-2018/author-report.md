The reproduction attempt for `mascalchi-2018` is finished: 9 claims reproduced, 3 partially reproduced, 1 not reproduced, and 2 blocked by missing clinical data. The final clean run passed, `entry.py check` gives 0 errors, and the handover is built. I have not verified my own work, and nothing is committed.

**Please deal with this before publishing:** image headers in the public snapshot appear to hold people's names. All 100 images have non-empty free-text header fields, and the six I printed look like real names.
- I left this out of the notebook, README and attempt record, because publishing it would point people to the names.
- This run's transcript contains those printed values, so redact it before sharing.
- OpenNeuro and the data owner should be told privately.

## 1. Outcomes

"Main" is the claims file's first reading of the methods. "Corrected" means after Holm-Bonferroni correction. Medians are given as controls / SCA2. "Brainstem-cerebellum" is shortened to BC.

| Claim | Outcome | Main numbers |
|---|---|---|
| `baseline-bc-diffusivity-medians` | partially reproduced | MD 0.851 / 1.340, AD 1.089 / 1.546, RD 0.755 / 1.236. All tests hold, 0 of 6 values in tolerance |
| `baseline-bc-fa-median` | reproduced | 0.192 / 0.141 |
| `baseline-bc-mo-median` | reproduced | 0.380 / 0.212. Corrected p 0.002 to 0.017, not the paper's < 0.001 |
| `baseline-bc-diffusivity-peak-locations` | reproduced, on an assumption | MD 0.707 / 0.859, AD 0.909 / 1.111, RD 0.606 / 0.808 |
| `baseline-bc-fa-peak-location` | reproduced | 0.152 / 0.121 |
| `baseline-bc-fa-peak-height` | reproduced | 0.143 / 0.185 |
| `baseline-bc-diffusivity-mo-peak-heights` | partially reproduced | All 4 tests hold, 2 of 8 values in tolerance |
| `baseline-bc-mo-peak-location-same` | reproduced | 0.917 / 0.917 |
| `baseline-cerebrum-no-difference` | reproduced | 0 of 15 metrics significant |
| `fig3b-mo-negative-values` | reproduced | SCA2 higher in 12 of 12 bins, at both visits |
| `followup-same-pattern` | reproduced | 14 of 14 metrics |
| `rate-bc-md-median` | partially reproduced, on an assumption | 0.0035 / 0.0251 per year. The test holds, but the values are out of tolerance |
| `rate-other-metrics-no-difference` | not reproduced, on an assumption | BC medians of AD and RD also rise faster in SCA2 |
| `srm-bc-md-median` | reproduced, on an assumption | 1.19 (main reading 1.34, out of tolerance) |
| `rate-clinical-no-correlation` | blocked | Clinical data missing |
| `srm-md-between-clinical-scales` | blocked | Clinical data missing |

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Clinical data (major):** triplet number, disease duration, IACRS and ICARS are absent.
- **Visits not equivalent (major):** the diffusion images differ between visits in both groups. More weighted signal is cut to zero at visit 1, and the MD of CSF is higher at visit 1 in 24 of 25 subjects. The cause is not documented.
- **Missing directions (minor):** sub-SCA206 has 11 of 15 diffusion directions at follow-up.
- **Intervals (minor):** the days between visits do not give the paper's summary (patients 3.40 ± 0.56 years, against 3.6 ± 0.7).
- **Sidecars (minor):** the 50 T1 JSON files are not valid UTF-8, and the archive returns an error for them.
- **Coverage (minor):** 4% to 11% of the brainstem and cerebellum lies outside the follow-up image in three controls.

**Assumptions**
- **Masks:** unedited SynthSeg labels stand in for the paper's hand-edited FreeSurfer labels, and this decides the longitudinal results. With CSF-like voxels removed, both MD rates match the paper, but the MD test is no longer significant after correction. That would make `rate-bc-md-median` not reproduced.
- **Voxels with no value:** I left these out of the MD, AD and RD histograms because Figure 3b shows MD and RD empty at 0. **I made this choice after seeing the results of every reading.** Under the main reading, the peak locations would be partially reproduced in two of the three correction families, and the SRM not reproduced.

**Questions for the paper's authors**
1. Can the edited masks be shared, or the rule used for CSF between the cerebellar folia?
2. Were voxels with no diffusion value counted in the histograms and medians?
3. Over which comparisons was the Holm-Bonferroni correction made?
4. What noise level was RESTORE given?
5. Was the SRM computed from the change or the yearly rate, and with what formula?

The record also notes that the abstract gives peak heights a diffusivity unit. I asked a reader no questions.

## 3. Protocol points

1. **File ids in the header:** the protocol asks for the `id` of every file read, which is impractical for over 200 files. A notebook cell prints the ids of the 100 images instead.
2. **Which reading decides:** the claims file calls the first reading "main", but the protocol says to adopt the best supported one when readings differ. I followed the protocol and disclosed the timing.
3. **Software that cannot be run:** it is unclear when to substitute and when to mark a claim not runnable. I substituted SynthSeg and ran a variant without CSF.
4. **Pretrained weights:** the outside-data rule does not mention them. I listed them under `inputs` with their checksum.
5. **Personal data in a dataset:** there is no guidance. I kept it out of the public record and reported it here.
6. **Scope of `assumed`:** it is unclear whether it covers substituted software. I marked only the claims whose outcome depends on it.
7. **Seeds:** the rule has no effect here, because no claim uses random draws.
8. **Not reading other attempts:** listing the folder shows their filenames. I opened none except the permitted example.

## 4. Runtime and failures

- **Runtime:** the final clean run took 2,923 s (49 minutes) on 4 CPUs, with about 10 GB of memory at peak. Two clean runs gave the same results. The second was needed only to correct wording.
- **`antspyx`:** it would not build, so I dropped it.
- **SynthSeg conversion:** the automatic conversion to OpenVINO failed, so I built the network by hand. In a test, 1 voxel in 4.9 million differed from the PyTorch version.
- **My own errors, both fixed:** voxels with zero b0 signal first returned negative MD, and the first draft of the attempt record was invalid YAML.

The new files are `attempts/mascalchi-2018-01.yaml` and the folder `entries/mascalchi-2018/`. The handover is in `executed/mascalchi-2018/handover`, which git ignores.
