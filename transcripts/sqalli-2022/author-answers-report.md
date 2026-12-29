The reader answered one question. Two claims were re-run on the amended claims file, and one outcome changed: fixations-per-lead-by-category went from partially reproduced to reproduced. The entry is locked, its checks pass with 0 errors, the notebook runs in about 10 s, and the handover is built in `executed/sqalli-2022/handover/`. I did not verify my own work, and nothing is committed or pushed.

**Question (fixations-per-lead-by-category, also about revisitations-by-category).** I asked whether the "fixation count per lead" cells should be every lead AOI of the paper's grid, and not only the 12 standard leads.

**What the answer changed.** The reader agreed the claims file had misread the paper. The paper measures both variables on its grid and never says the grid has 12 lead cells. The reader amended both criteria:
- Each now names two cell readings: (i) the 12 standard leads, and (ii) each lead AOI of the grid as its own cell.
- Reading (c) of fixations-per-lead now divides by the number of lead and ECG cells, where it divided by 120.
- Expected values, tolerances and the rules for reproduced and partially reproduced are unchanged.

| Claim | Earlier outcome | Outcome now |
|---|---|---|
| fixations-per-lead-by-category | partially reproduced | reproduced |
| revisitations-by-category | partially reproduced | partially reproduced (unchanged) |

- **fixations-per-lead-by-category.** With each grid lead AOI as a cell (228 per participant), the mean over cells puts all five category medians within tolerance under both group mappings. Under the main mapping they are:
  - students 10.82
  - technicians 11.13
  - nurses 9.53
  - fellows 10.62
  - consultants 5.72

  Reading (c) gives the same numbers. On the 12 standard leads the result is as before: at best four of five within tolerance, with technicians at 12.25 against 10.83 ± 1.27. The outcome is not marked as resting on an assumption, because the amended criterion accepts any pairing of cell and measure reading.
- **revisitations-by-category.** Technicians are highest and consultants lowest under all 16 readings, but no reading puts all five means within tolerance. The technicians' tolerance is only 0.06 (3.55 to 3.67):
  - On the grid cells their mean is 3.00 to 4.35; the closest is 3.53.
  - Under the main grid reading it is 3.70, with the other four categories within tolerance.
  - On the 12 leads it is 3.74 to 4.89.

What I updated:
- **Notebook** (`reproduce_sqalli_2022.ipynb`): the header notes the answer, and the two claim sections now describe the amended criteria. It also prints:
  - which pairings put all five within tolerance;
  - the cells per participant;
  - the per-category spread for the grid reading;
  - the technicians' range under each cell reading.
- **Conclusions and summaries**: rewritten. I corrected one sentence that wrongly called 3.70 the closest technician value.
- **Helper** (`ecg_gaze.py`): the docstring cites the answer, and reading (c) divides by the participant's own cell count.
- **README**: the fixations-per-lead row now says reproduced.
- **Attempt record** (`attempts/sqalli-2022-01.yaml`): each claim's notes say what the answer changed and the outcome before it. The finding that asks the paper's authors questions now describes question (2) under the amended criterion.

revisitations-anova lists revisitations-by-category as a dependency, but its own criterion was not amended. Its runs already covered both cell sets, so I left it unchanged as partially reproduced.

`tools/authors.py` already had uncommitted changes when this run started. They are not part of this work, and I left the file alone.
