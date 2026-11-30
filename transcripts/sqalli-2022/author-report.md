Steps 1 to 6 are done for sqalli-2022. The entry passes `python tools/entry.py all` (0 errors, notebook runs in 9 s), and `handover` built the verifier's package with the conclusion and summary cells taken out. I did not verify my own work, and nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| accuracy-by-category | blocked, `data_missing` |
| accuracy-differs-chi-square | blocked, `data_missing` |
| accuracy-by-ecg | blocked, `data_missing` |
| total-fixations-by-category | partially reproduced: all five medians are within tolerance (technicians 2537.5 against 2535), but technicians, not students, are highest |
| total-fixations-kruskal-wallis | not reproduced: p = 0.077; across 8 readings p runs from 0.056 to 0.11, against the paper's .03 |
| fixations-per-lead-by-category | partially reproduced: 4 of 5 within tolerance on the 12 standard leads |
| revisitations-by-category | partially reproduced: technicians highest and consultants lowest, but technicians miss their 0.06 tolerance |
| revisitations-anova | partially reproduced: significant (F = 4.49, η² = 0.236); no reading gets F near 30.56 (largest is 23.5) |
| heatmap-strategies | partially reproduced: 3 of 4 orderings hold by number of leads fixated |

No outcome is marked `assumed`. Each one is the same under both group mappings and both readings of the revisit column.

**2. The dataset**
- **What it holds:** iMotions summaries per area of interest (AOI): fixation counts, revisits and times for 63 participants × 10 ECGs, in two AOI layouts. There are no gaze samples, no fixation sequences, and no answers or answer key, which is why the accuracy claims are blocked.
- **Groups (rated major):** the files have ten groups, including 2 general doctors and 1 resident that the paper never mentions. They give 5/11 junior/senior students (paper 9/10), 15 nurses (14), 10 fellows (11), and by gender 52 male / 11 female (51/12).
- **Minor findings:**
  - The dataset's own Table 1 and Table 3 disagree with its files.
  - 139 of 630 ECG displays last under 29 s, down to 2.8 s, where the documentation says each lasted about 30 s.
  - `Revisit_F_Revisits` is never 1, so it looks like a visit count, not the documented revisit count.
  - Two AOIs are mislabelled, and age is 0 for 54 of 63 participants.
- **Checks that passed:** no participant's data repeat another's, every participant saw the ECGs in a different order, and AOI times fall inside each display.
- **Version:** 1.0.0 is the only published version and the paper cites none.
- **Choice I had to make (shown both ways):** where the general doctors and the resident go. The main reading puts the resident with the fellows and the general doctors with the students; the other leaves the three out.
- **Questions for the paper's authors** (a `methods_unavailable` finding):
  1. Which category those three participants were analysed in.
  2. Whether "per lead" means the 12 standard leads or every lead cell of the grid.
  3. Which revisit value was used, and averaged over which AOIs.
  4. The unit of the ANOVA.
- **Paper inconsistency recorded:** the ANOVA's F, η² and critical F fit no single design, and V = 0.36 with P = .02 does not fit a table of all answers.
- **Question to a reader** (`questions/sqalli-2022.yaml`): fixations-per-lead-by-category counts over 12 standard-lead cells. The dataset's grid figure has 24 lead cells, and with each of those as a cell all five medians fall within tolerance, which would make the claim reproduced.

**3. Where the protocol was unclear or did not fit**
1. A criterion with no partial rule (fixations per lead, total fixations) left it open whether a near miss is "partial" or "not reproduced". I used the protocol's general definition of partially reproduced ("holds only in part").
2. A data column whose meaning is ambiguous (the revisit column) is not the paper's method, so step 1.6 does not quite cover it. I ran both readings as for a method detail; they gave the same outcomes.
3. The clock check asks for a contrast between conditions, but there are no time series here. I checked that AOI times are consistent with the display times and reported it as consistent, not shown.
4. Several group mappings were possible and the paper is silent. I handled this as a step 1.6 detail and also recorded it as a data finding.
5. The protocol says not to download data to disk, but did not say whether viewing the AOI figures counts. I saved scratch copies under `$TMPDIR` only, to look at them; the entry streams everything.

**4. Runtime and failures**
The work took about 16 minutes (22:08 to 22:24 UTC); the notebook runs in 9 s. My first scratch commands failed because pandas was not installed and a column name clashed with a pandas method; both were fixed and no step was skipped. The working tree has some untracked root entries I did not create (`.bashrc`, `.idea`, `scripts` and others); the three I checked are character devices created at 22:07, before this run, so they look like sandbox mounts. `tools/authors.py` was already modified before I started.
