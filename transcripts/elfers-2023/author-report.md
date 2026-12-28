I finished Author steps 1 to 6 for elfers-2023. `entry.py all` passes with 0 errors, and the notebook ran from a clean environment in 127 s. Of 39 claims, 14 are reproduced, 5 partially reproduced, 3 not reproduced and 17 blocked. The handover is in `executed/elfers-2023/handover/`, and nothing is committed.

## 1. Outcomes

"Assumed" means the outcome rests on a method detail the paper leaves open.

| Claim | Outcome | Key numbers |
|---|---|---|
| human-response-outlasts-pressure | reproduced | peaks at 105.7 s (serosal) and 144.0 s (mucosal) |
| human-pser-peak-time | reproduced | 109.2, 108.8, 101.8, 104.8 s |
| human-pmuc-peak-time | reproduced | 143.7, 144.0, 139.5, 144.0 s |
| human-pser-duration | reproduced, assumed | 700, 868, 600, 649 s |
| human-pmuc-duration | reproduced, assumed | 754.5, 705.8, 519, 587.9 s |
| fig2a-pser-larger-than-pmuc | reproduced, assumed | p = 0.012, 0.0037, 1.7e-6 |
| fig2a-descending-no-difference | reproduced | p = 0.088, only 8 mucosal tissues |
| fig2a-transverse-largest | partially, assumed | not separated from ascending (p = 0.077) |
| fig3a-pressure-dependence | partially, assumed | 2 tissues each at 10 and 60 mmHg |
| human-pressure-correlation | partially | r = 0.98 over 4 levels, none below 10 mmHg |
| fig4a-human-reproducible | reproduced | ANOVA p from 0.071 to 0.16 |
| fig5a-human-cl-free | reproduced | 69.5% reduction (paper 71%) |
| fig5a-human-cl-hco3-free | reproduced | 99.4% reduction |
| fig6a-ttx-ascending | partially, assumed | p = 0.034, 23.3% (paper 27%) |
| fig6a-ttx-other-regions | reproduced | p = 0.195, 0.142, 1 |
| human-pmuc-ttx-insensitive | reproduced | p = 0.60 |
| fig7a-piroxicam-human | partially, assumed | p = 0.0057, reduction 0 to 33% (paper 42%) |
| fig7a-piroxicam-ttx-human | not reproduced | adjusted p = 1 |
| human-pge2-ttx | reproduced | p = 0.95, n = 14 |
| human-conotoxin | not reproduced, assumed | p = 0.38, n = 12 (paper p = 0.02) |
| human-neostigmine | reproduced, assumed | 12.9 to 22.8 uA/cm2, p = 0.013 |
| human-neostigmine-ttx | not reproduced, assumed | p = 0.013 where the paper reports no effect |
| human-volume-correlation, human-volume-at-20-mmhg, fig8a-filter-human | blocked, data missing | no volumes, no recording marked with a filter |
| 14 porcine claims | blocked, data missing | human tissue only |

## 2. Dataset, assumptions and questions

**Dataset (version 1, the only one)**
- **Missing experiments (major):** there are no volumes, filter labels, porcine recordings or 60 s distensions below 10 mmHg. The readme says the dataset is complete.
- **Current unit (major):** one recording's embedded header says µA, while the Legend sheets say µA/cm², an 8% difference.
- **Minor problems:**
  - It has 433 samples from 95 patients (50 female), where the paper has 540 from 108 (48 female).
  - 35 files have an irregular layout.
  - Ten distensions labelled 20 mmHg have a pressure trace below 15 mmHg.
  - Treatments appear only in free-text comments, and one patient's dates conflict.
- No recording was deposited twice.

**Main assumptions**
- The amplitude is the uncorrected peak at the depositors' "max" mark.
- Each tissue is compared with itself before the drug.
- A tissue counts once, by its first distension.
- A response ends at the depositors' "Integral end" mark.

**Questions for the paper's authors** (recorded as findings)
1. Were amplitudes corrected for baseline drift, as the dataset's Legend describes? With the correction, neither neostigmine result would be significant.
2. Which drug experiments paired the same tissue, and which paired different tissues of one patient? This decides the conotoxin and neostigmine outcomes.
3. Was the Shapiro-Wilk test run on the differences or on each condition?
4. In Figure 2A, which side was tested, and which pairs did Dunn's test cover?
5. How do repeated distensions of one tissue count, and what is n in Figure 3A?
6. What rule set the end of a response?

I also recorded that the abstract and the Results disagree on TTX in ascending colon. I asked a reader nothing.

## 3. Protocol points

1. **Dataset documentation as a method source:** the order of sources does not cover it. The Legend's drift correction is absent from the paper, so I showed it as a variant and marked an outcome as assumed where it changed the result.
2. **Several readings:** "reproduced under any reading" applies to ambiguous numbers, and "the outcome all readings give" applies to methods. Many criteria mix the two. I fixed one main reading before computing any claim and marked the outcomes that depend on it.
3. **fig3a:** its result fits neither the "reproduced" nor the "partially" condition of its criterion. I used the protocol's general definition of partial.
4. **human-pressure-correlation:** r meets the criterion, but the pressure series it asks for is incomplete. I lowered the outcome to partial.
5. **Unlabelled conditions:** possible unlabelled filter recordings sit between `data_missing` and `metadata_insufficient`. I used `data_missing`.
6. **Conflicting units in a dataset:** there is no clear severity rule. I rated it major, as a small-factor scale that the values cannot settle.
7. **SHA-256 of every file:** printing 433 hashes in the header is impractical. The loader checks each file against the manifest and stops on a mismatch.

## 4. Runtime and failures

- The full lock-environment check and run took 2 min 23 s, and the handover took 40 s. The run was well inside the time limit.
- During development the loader failed on one Legend sheet saved under another name, and an early viability rule dropped valid tissues. Both are fixed.
- Only the abstract of the protocols.io page was readable, so its steps were not used.
