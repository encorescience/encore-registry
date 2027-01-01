The attempt on bezmaternykh-2021 has been through steps 1 to 6. The full run from the archive passes, the entry check gives 0 errors with the attempt record in place, and the handover is in `executed/bezmaternykh-2021/handover/`. I committed and pushed nothing.

## 1. Outcomes
Of 47 claims, 5 are reproduced, 7 partially reproduced, 35 not reproduced and none blocked. `*` marks an outcome that differs between readings of a detail the paper leaves open, so it rests on an assumption (23 claims).

| Outcome | Claims |
|---|---|
| **Reproduced** | `s1-components`, `s1-no-correlation-within-groups`\*, `s2-tr-ic1-ic3`\*, `s2-untreated-mostly-improve`, `s2-symptoms-improve-both-conditions` |
| **Partially reproduced** | `s1-visual-language-ic5-ic17`\*, `s1-zsrds-dmn-lfr-combined`\*, `s2-components`, `s2-cbt-ic1-ic3`\*, `s2-decrease-untreated-increase-treated`\*, `s2-nfb-baseline-correlations`\*, `s2-tr-baseline-correlations`\* |
| **Not reproduced, study 1** | `s1-seven-pairs-five-after-motion`, `s1-dmn-lfr-ic1-ic9`\*, `s1-within-dmn-ic1-ic16`\*, `s1-dmn-lfr-ic9-ic16`, `s1-dmn-ecn-ic11-ic13`\*, `s1-visual-audial-ic5-ic8`, `s1-rfr-cerebellum-ic2-ic20`, `s1-dmn-language-ic11-ic17`\*, `s1-dmn-lfr-most-discriminating` |
| **Not reproduced, no treatment** | `s2-nt-ic3-ic17`, `s2-nt-ic7-ic11`, `s2-nt-ic7-ic17`, `s2-nt-ic10-ic12`\*, `s2-nt-ic10-ic14`, `s2-nt-change-correlations`\*, `s2-nt-baseline-correlations`\* |
| **Not reproduced, combined treatment** | `s2-tr-ic5-ic13`\*, `s2-tr-ic11-ic16`, `s2-tr-ic14-ic16`, `s2-tr-ic15-ic17`, `s2-tr-change-correlations`\*, `s2-dmn-ecn-unrelated-to-outcome`\* |
| **Not reproduced, CBT** | `s2-cbt-ic5-ic11`, `s2-cbt-ic5-ic13`\*, `s2-cbt-ic14-ic16`, `s2-cbt-ic15-ic17`, `s2-cbt-baseline-correlation`\*, `s2-cbt-no-change-correlations` |
| **Not reproduced, neurofeedback** | `s2-nfb-ic1-ic3`, `s2-nfb-ic11-ic16`, `s2-nfb-ic13-ic14`, `s2-nfb-change-correlations`\*, `s2-nfb-smn-unrelated-to-outcome`\* |
| **Not reproduced, both studies** | `two-pairs-shared-between-studies`, `no-result-survives-correction`\* |

Many of the "not reproduced" outcomes are weak evidence against the paper:
- **Different software:** SPM12, GIFT and the FNC toolbox need MATLAB, so I re-implemented their steps in Python.
- **Poor component matches:** by the main route, two of the paper's 11 components in study 1 and four of its 13 in study 2 have no good counterpart. Claims on those say little about the paper.
- **Tiny groups:** `s2-nfb-baseline-correlations` and `s2-dmn-ecn-unrelated-to-outcome` each turn on a perfect correlation over 3 patients (exact p = 0.333). `s2-cbt-no-change-correlations` turns on two tests of 36, where chance gives 1.8.
- **Close to the line:** `no-result-survives-correction` fails on the bound set by our number of pairs. In the readings I checked it against, it would pass on the paper's own bounds.

## 2. Datasets, assumptions, questions

**Dataset problems**
1. **Critical:** ds002748 `sub-51` and ds003007 `sub-28` agree in 15 of 16 participant columns, all but age (29 and 27), but their anatomical images are of different people. Either the scores or the images are filed under the wrong number. Without the `sub-28` scores, one correlation in `s2-tr-baseline-correlations` and one in `s2-nfb-smn-unrelated-to-outcome` are no longer significant.
2. **Major:** 26 first sessions in ds003007 are byte-identical to runs in ds002748, and two more hold the same voxels. The subject numbers differ for all but `sub-06`, and neither README names the other dataset.
3. **Minor:**
   - Two shared recordings have different position headers.
   - The untreated patients have no second anatomical image.
   - Only 3 neurofeedback patients have MADRS at both times (the paper has 4 to 6).
   - The anatomical images are skull-stripped, which the READMEs do not say.
   - Runs last 250 s, not 6 minutes.
   - Two diagnoses differ from the paper.

**Main assumptions, each also a question for the authors**
- **Normalisation:** I went through the anatomical image. The direct route changes some outcomes, such as study 1 pair 11-13 and study 2 pair 5-13.
- **Detrending:** I used GIFT's default. With it the motion rule keeps 84.0 to 92.2% of data units, depending on route and sign of the correlation, and without it 8.1 to 14.4% (paper 85.8%).
- **Time shift:** I searched up to 3 s, GIFT's default.

I also ask the authors about the tissue masks, the ICA settings and the two excluded patients.

**Two choices came after I had seen connectivity results:** the detrending, and dropping a minimum match quality that would have blocked some claims. Both are disclosed in the notebook and the record.

I asked no reader any questions.

## 3. Protocol points
1. **Shared seeds:** the protocol wants one seed per claim, but one ICA serves all claims of a study. I used the component claim's seed plus its four variants.
2. **Registration seed:** image registration belongs to no claim, so I fixed its seed at 1.
3. **Components with no counterpart:** neither the protocol nor the claims file says whether to test or block these. I tested the best match and flagged its quality.
4. **"Any reading" against "main reading":** the component and pair-count claims pass if any reading matches, while other claims use the adopted one. So `s1-components` is reproduced only by the direct route, which is not the main one.
5. **Claims of absence:** readings are not supposed to decide these, yet they still need choices the paper leaves open. I used the main reading and marked an assumption where readings differ.
6. **Perfect correlations at N = 3:** the usual test gives p = 0. I followed the criterion and printed the exact p beside it.
7. **Findings across two datasets:** `versions` allows only one dataset, so I left it out.
8. **Small text edits:** any change to the entry forces a full rerun, which cost 46 minutes for a wording fix and an extra check in two finding cells.

## 4. Runtime and failures
- **Runtime:** the final run took 46 minutes, about 39 of them preprocessing. I ran it twice; the second run followed the edit in point 8, and the outcomes and conclusion texts are the same.
- **Not available:** the FNC toolbox and the Stanford maps could not be downloaded. Study 1's IC11 and IC17 are therefore matched by region only.
- **Could not be run:** the reading with 49 patients, because the patient excluded for artifacts cannot be identified.
