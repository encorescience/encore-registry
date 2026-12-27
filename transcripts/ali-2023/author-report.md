The attempt on Ali et al. 2023 (SPARC:406, version 1) is finished and handed over for verification. Of 25 claims, 10 are reproduced, 8 partially reproduced, 6 not reproduced and 1 blocked. The entry passes `check`, the notebook runs from a clean environment, and nothing was committed.

## 1. Outcomes

"Assumed" means another plausible choice for a detail the paper leaves open gives a different outcome. The notebook shows each one.

| Claim | Outcome | Main numbers |
|---|---|---|
| rd-pressure-and-duration | Reproduced | 47.76 mmHg, 9.02 min |
| visit1-si-increase | Reproduced, assumed | +88.0%, p = 3e-05 |
| visit1-sdnn-decrease | Partial, assumed | -22.2%, p = 0.0004 |
| visit1-sdnn-index-decrease | Partial | -18.2%, p = 0.0095 |
| visit1-sd2-and-ratio-decrease | Partial, assumed | SD2 -22.3%; ratio -7.5%, p = 0.23 |
| visit1-si-largest-change | Reproduced | SI +88.0%, next is pNN50 at -22.6% |
| visit2-si-increase | Partial, assumed | +63.4%, p = 0.0026 |
| visit2-sd2-and-ratio-decrease | Not reproduced, assumed | SD2 p = 0.053; ratio +2.8% |
| visits3to5-si-not-significant | Reproduced, assumed | p = 0.23, 0.24, 0.30 |
| parasympathetic-only-sdnn-visit1 | Partial | four other parameters also fall in visit 1 |
| visits3to5-sd2-sd1-ratio | Not reproduced | p = 0.35, 0.36, 0.31 |
| si-increase-every-visit | Reproduced, assumed | SI rises in 5 of 5 visits |
| si-change-exceeds-parasympathetic | Reproduced, assumed | visit 4 is close, 15.3 against 15.1% |
| response-habituates | Reproduced | largest in visit 1, but depends on one patient |
| average-si-increase | Partial, assumed | +37.2%, p = 0.0008 |
| average-sdnn-decrease | Not reproduced, assumed | -7.5%, p = 0.14 |
| average-other-parasympathetic-unchanged | Reproduced | smallest p = 0.10 |
| average-sd2-and-ratio-decrease | Not reproduced, assumed | p = 0.071 and 0.85 |
| frequency-domain-unchanged | Not reproduced, assumed | 2 of 36 tests below 0.05; chance gives 1.8 |
| baseline-no-difference-among-visits | Reproduced | smallest p = 0.20 |
| rd-no-difference-among-visits | Reproduced | smallest p = 0.59 |
| visit-means-within-two-sd | Partial, assumed | visit 1 at 1.60 SD |
| baseline-percent-variation | Not reproduced | SI 10.59% against a limit of 10% |
| baseline-visit1-farthest-from-mean | Partial | 11 of 15 parameters |
| pain-correlates-frequency-domain-only | Blocked, `methods_underspecified` | 7 of 24 analyses match; at least one matches in about 63% of permutations |

**One patient carries the visit 1 SI result.** Patient 1016 goes from 35.6 to 236.2. Without them the rise is 46.7%, still significant, but it is smaller than in visit 2, so the habituation claim would not be reproduced. The record says this.

## 2. Dataset, assumptions and questions

**Dataset findings**
- The first-distension ECG is missing for 1003-E, 1008-E and 1020-A, and lasts 16 s for 1004-E. Visits 1 and 5 therefore have 16 patients, not the paper's 17.
- Every visit also included one of five stimulation treatments, which the paper never mentions. The second baseline and second distension ECGs are not deposited.
- There are no HRV values, no MedHRV software and no table of pain scores, only scanned worksheets.
- The ECG files have no start times, so inflations cannot be placed in them.
- The deposited script's fixed peak threshold is above the R peaks in 41 of 203 files. Its frequency axis is also mislabelled.
- Clipping the distension ECG the way the authors' one intermediate file was clipped brings SD2/SD1 close to the paper's values. This suggests, but does not prove, that the paper's falls in that ratio come from peak detection.
- **Privacy, for you to consider:** the public scans carry visit dates and staff names or signatures. I left this out of the public record.

**Main assumptions**
- The excluded outliers are 1008 and 1004, identified by the baseline SI values the paper prints.
- R peaks use a threshold of half of each recording's own peak height.
- All RR intervals of 400 to 1400 ms are kept.
- The whole distension period is used, rests included.
- HF and LF are in decibels.
- Normality is tested on each condition.

**Questions for the paper's authors** (recorded as findings)
- How were R peaks detected, clipped and cleaned of artifacts in each file?
- How were HF and LF computed, and how was the last SDNN Index segment treated?
- Does the distension value cover the whole period or only the inflations?
- What was the Shapiro-Wilk test run on, and at what threshold?
- How is n = 17 in visits 1 and 5, and which visit of 1007 is visit 1?
- How was the pain correlation made?
- When were the stimulation treatments given, and could they carry over between visits?

I asked a reader nothing, as I found no misreading in the claims file.

## 3. Protocol points

1. **`assumed` when only a variant differs.** The protocol covers readings that disagree, but not variants of my own choices, such as the peak threshold. I set `assumed: true` for those too, except for SI bin widths, which the authors' script settles.
2. **Reproduced or blocked for pain.** The criterion allows either. I added a permutation test, and since chance matches are common, I blocked the claim.
3. **Authors' code inside the dataset.** The protocol only covers code the paper links. I used the deposited script as a method source, did not list it under `inputs`, and cited it.
4. **Robustness to one patient.** Nothing says what to do when an outcome depends on one patient. I kept the criterion's outcome and stated the dependence.
5. **Absence claims with many tests.** "None below 0.05" in 36 tests fails by chance most of the time. I applied it as written and gave the chance count.
6. **Finding cells.** They should load only what they need, but two depend on earlier cells (excluded patients and pain scans).
7. **Personal information in public data.** There is no guidance on this, so I report it only here.

## 4. Runtime and failures

- The run took about 38 minutes (22:27 to 23:05 UTC). The notebook takes about 73 s.
- **Pain scores:** they were read by image analysis. A few of about 890 rows are misread by up to 2 points, and the number of answers matches the barostat steps in 93 of 102 visits.
- **Repository tests:** I tried two of the repo's own test files, but `pytest` is not installed, so none of those tests ran.
- **Errors fixed on the way:** a few script errors and one invalid YAML draft. None remain.
