# Report: gao-2016 on OPENNEURO:ds000213, snapshot 00002

All 25 claims are blocked. The deposited events file does not match the images, and BMI and the questionnaire scores are not in the dataset. The entry passes its checks with 0 errors and runs from a clean environment. The handover package is built.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `table1-bmi`, `table1-npsf`, `table1-restrained-eating`, `table1-appearance-comparison`, `table1-no-other-differences` | blocked, `data_missing` |
| `stimuli-ratings` | blocked, `data_missing` |
| `wholebrain-perceptive-both-groups`, `wholebrain-affective-both-groups`, `wholebrain-mpfc-by-group` | blocked, `metadata_insufficient` |
| `fig2-average-weight-thin-over-fat`, `fig2-overweight-fat-over-thin` | blocked, `metadata_insufficient` |
| `roi-acc-group-effect`; the six `roi-*-interaction` claims (EBA, FBA, right IPL, DLPFC, left amygdala, left MPFC) | blocked, `metadata_insufficient` |
| `simple-average-weight-thin-over-fat`, `simple-overweight-fat-over-thin`, `overweight-amygdala-dlpfc-trend` | blocked, `metadata_insufficient` |
| `table2-amygdala-mediation`, `table2-dlpfc-no-mediation`, `fig5-npsf-correlations`, `no-other-npsf-correlations` | blocked, `data_missing` |

I still ran the full fMRI analysis on all 26 women under every reading in the claims file. I used both the events file as deposited and the paper's regular 30 s schedule. No criterion was met in full. Only the trend claim was met in part, in 12 of 32 combinations; it asks only for signs and no significant effect, so chance can produce that. These numbers are shown in the notebook, but they are not evidence about the paper.

## 2. What was found

**About the dataset**
1. **Critical: the events file does not describe the images.** All 26 women share a visual response that follows blocks of about 15 s, starting every 20 s. The events file and the paper have 18 blocks of 14 s, about 30 s apart.
   - **Share of the EBA (body-selective visual area) signal explained:** 88% for the 20 s cycle, 30% for the events file and 26% for the paper's schedule. Each block had its own free amplitude.
   - **Raw images of six participants:** the same order holds, at 59%, 33% and 18%.
   - **Shifting or stretching the events file:** never explains more than 21% with its labels.
   - **Block count:** 18 blocks give a strong response, but the paper has only 12 blocks of bodies.
   - The order of conditions in the images is recorded nowhere.
2. **Major:** age, BMI, all questionnaire scores and the picture ratings are missing. Ten claims need them.
3. **Major:** the events file is inconsistent. It has a 40 s step after the block at 230 s, two stretches with no event, and an end at 580 s in a 560 s run.
4. **Minor:** five participants moved more than the paper's 1 mm exclusion limit, by my realignment. The largest is sub-09, at 2.8 mm.
5. **Minor:** slice order is not given.

The images do hold a task response. In an exploratory contrast of strong against weak blocks, both groups activate bilateral EBA and FBA. The EBA part is circular, because I labelled the blocks from the EBA itself.

**About the paper:** the F values printed in Table 1 for BMI (35.84) and NPS-F (771.10) do not follow from the printed means and SDs, which give about 121.9 and 22.9.

**Assumptions:** no outcome rests on one. Standard choices, such as the template, the Talairach conversion, the 128 s filter and the response function, are recorded as deviations.

**Questions for the paper's authors**
- Which run was deposited, and what were the onset and condition of each block?
- Is the 10 mm ROI size a radius or a diameter?
- Were high-pass filtering and motion regressors used?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Labels that are present but wrong.** The protocol does not say whether to block a claim or call it `not_reproduced` when the analysis runs but the labels are shown to be wrong. I blocked with `metadata_insufficient` and showed the results.
2. **fMRI clock check.** Step 2 gives clock checks for spikes and continuous sessions, but none for block-design fMRI. I compared time courses between participants and tested schedules with a free amplitude per block. I suggest adding this.
3. **Two reasons for one block.** The mediation and correlation claims lack scores and also depend on blocked ROI claims. I gave `data_missing` as the main reason and put the other in the notes.
4. **Sections for blocked claims.** The notebook layout covers only tested claims. I grouped the blocked claims that were run and kept their `claim:` tags.
5. **Labels inferred from the data.** The protocol does not say whether these can support a claim. I kept that contrast exploratory.
6. **Repeated loading in finding cells.** Finding cells must run on their own, so the notebook streams some files twice.
7. **Local paths and memory.** Reading into memory was enough. During development I kept derived arrays, not raw images, in the temporary folder, and have deleted them.

## 4. Runtime and failures

- **Runtime:** the notebook takes about 9 minutes, 7.8 of them streaming and preprocessing. The work finished at 20:49 UTC, well before the 23:51 limit.
- **Fixed during development:**
  - The `antspyx` install failed because a package would not compile, so I used SimpleITK and dipy.
  - One image header had a rounding error that stopped the loader.
  - Registration failed for sub-27 until I corrected the shading in its functional image.
- **Remaining:** a harmless progress-bar warning still prints in the executed notebook.

I have not verified my own work, and nothing was committed. The new files are `entries/gao-2016/` and `attempts/gao-2016-01.yaml`.
