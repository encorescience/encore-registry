The attempt on perronnet-2017 is finished. Of 35 claims, 9 are reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked. The entry passes its checks, and two clean runs of the final code gave identical numbers. The handover is built, and I have not committed or verified anything.

## 1. Outcomes

"A" marks an outcome resting on an assumption about a detail the paper leaves open. "S" marks one that changes with the seed of the image registration.

| Claim | Outcome | Main result |
|---|---|---|
| fig4-motor-execution | Not reproduced, A | No cluster survives voxel-level FWE |
| fig4-execution-imagery-similar | Not reproduced, A | Same |
| fig4-all-nf-premotor-sma | Not reproduced, A | Same |
| fig4-fmri-feedback-right-network | Not reproduced, A | Same |
| fig4-fmri-nf-insula-visual | Not reproduced, A | Same |
| fig4-bimodal-m1-mtg-ipl | Not reproduced, A | Same |
| fig4-bimodal-more-widespread | Not reproduced, A | 0 voxels in all three maps |
| fig5-fmri-laterality-nf1 | Reproduced | +0.314%, p = 0.006 |
| fig5-fmri-laterality-declines | Not reproduced | p = 0.42 |
| fig5-fmri-laterality-no-condition-difference | Reproduced | p at least 0.69 |
| fig5-eeg-nf-right-m1-negative | Partially reproduced, A | Right negative, left not near zero |
| fig9-fmri-laterality-nf1-above-mipre | Not reproduced, S | p = 0.14 (0.099 to 0.138 over seeds) |
| fig6-anova-condition | Not reproduced, A, S | p = 0.11 (0.068 to 0.131) |
| fig6-bimodal-above-eeg-nf | Partially reproduced, A | p = 0.089 |
| fig6-fmri-nf-not-above-eeg-nf | Reproduced, S | p = 0.20 (0.049 to 0.289) |
| fig6-nf-above-mipre | Not reproduced | p = 0.52 and 0.27 |
| fig6-bimodal-above-mipost | Not reproduced, A | p = 0.20 |
| fig6-first-runs-above-mipre | Not reproduced | p = 0.45 and 0.61 |
| fig9-posthoc-fmri-nf-above-zero | Reproduced | p at most 0.0011 |
| fig7-eeg-laterality-nf2 | Not reproduced, A | p = 0.11 |
| fig7-eeg-laterality-improves-ns | Reproduced | NF3 - NF1 p = 0.22 |
| fig7-eeg-laterality-no-condition-difference | Reproduced | p at least 0.22 |
| discussion-asymmetric-tendency | Reproduced, A | Directions only, neither significant |
| fig9-posthoc-eeg-nf-above-zero | Reproduced, A | p at most 0.013 |
| fig8-posthoc-eeg-no-difference | Reproduced, A | Smallest p = 0.078 |
| fig8-eeg-nf-above-no-nf | Not reproduced, A | p = 0.31 and 0.12 |
| fig8-fmri-nf-above-no-nf | Not reproduced | p = 0.40 and 0.087 |
| fig8-bimodal-above-mipre | Not reproduced, A | p = 0.34 |
| fig8-nf-runs-above-mipre | Not reproduced, A | p = 0.27 to 0.43 |
| fig8-nf3-above-mipost | Not reproduced, A | p = 0.19 |
| fig9-imagery-without-nf-above-zero | Partially reproduced | fMRI part holds, EEG part does not |
| Four questionnaire claims | Blocked, data missing | No answers in the dataset |

The seven Figure 4 outcomes hinge on one assumption, that the paper's FWE correction was at voxel level. With a cluster-level correction, five would be reproduced and two partially reproduced.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Missing scan (major):** the EEG-NF BOLD run of xp102 is absent from all six snapshots. fMRI tests with EEG-NF or the first NF run lose a participant.
- **Short scan (major):** the MI_post image of xp106 has 55 volumes, against 106 for the others.
- **Block timing (major):** the events tables start every run at 2 s. The EEG markers put the first block within 1 s of the first volume in localizer and EEG-NF runs, and 2.6 to 3.3 s after it in the others. I used the markers.
- **Questionnaire (major):** the answers are not deposited.
- **Smaller problems (minor):**
  - The motion file of xp101's MI_pre is a copy of the localizer's.
  - The stored NF scores are not the paper's indices.
  - The excluded participant and the run order are not stated.

**Questions for the paper's authors** (three findings in the record)
- **Group maps:** was the FWE correction at voxel or cluster level, with which group model and which atlas?
- **fMRI measures:**
  - Which participant was excluded? I assumed xp101, who moved more.
  - What were the motor search area, smoothing, mirror plane, block onsets and z-score scope?
- **EEG measures:** which electrodes formed the bipolar derivation, how were motion segments removed, and on which band were the CSP filters computed?

Two further findings record places where the paper disagrees with itself. I had no questions for a reader.

## 3. Points where the protocol was unclear

1. **Random registration:** the protocol does not say how to seed a step shared by many claims. I seeded it from fig4-motor-execution, repeated it under the four extra seeds, and showed all five for every fMRI claim.
2. **Seed size:** a CRC32 seed can exceed the range I assumed ANTs accepts, so I reduced it to 31 bits.
3. **Empty maps:** the "more widespread" criterion does not cover three counts of zero. I applied it literally, as not reproduced, and did not break the tie with the cluster-level result.
4. **Conflicting readings:** the claims file makes the first listed reading the main one, while the protocol asks for the best supported. I used the first and gave reasons where it matters.
5. **Dataset timing:** block onsets are a choice the criteria do not name. I treated it as an assumption where it changes an outcome.
6. **Atlases and template:** the protocol limits outside data to what the claims file names, and it names no atlas. I listed the ones used under `inputs`, pinned by package version.
7. **No files on disk:** the data are read into memory, but ANTs writes its own temporary files, including transforms. The helper deletes the transform files after use.

## 4. Runtime and failures

- The notebook takes 28 minutes, and I finished at 06:18 UTC, before the 07:22 limit.
- **Seed failure, fixed:** my first two full runs gave different fMRI numbers, because ANTs silently ignored the seed I passed. I had seen those results before fixing it. The recorded outcomes use the seed the protocol prescribes, not a run I picked.
- Nothing was left untested for lack of time.
