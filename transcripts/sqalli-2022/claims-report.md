I wrote `claims/sqalli-2022.yaml`. The quote checker passes with 0 problems.

**What I read:** the published version, open access, from Europe PMC (PMC8867292): main text, Methods, Results and tables. No PDF was supplied, so I did not see Figures 1 to 3 (per-ECG accuracy bars and heat maps), only their captions and the sentences that cite them. The paper links no code.

**Missing:** the four Multimedia Appendices were not supplied:
- 1: the answer options for each ECG
- 2: the grid of areas of interest (AOIs) used to assign fixations to leads
- 3: the definitions of the 10 ECGs
- 4: the heat maps

I still wrote claims because every tested number is in the main text or tables. The accuracy claims need the answer key (Appendices 1 and 3) and the per-lead claims need the AOI grid (Appendix 2), so the criteria use the dataset's own correctness and lead labels instead. The heat-map claim has no figures to check against.

**Claims:** 9, all with quotes. Two have a `statistics` entry: the chi-square test on accuracy (P = .02) and the Kruskal-Wallis test on total fixations (P = .03). The ANOVA on revisitations prints only F = 30.56 against a critical F of 2.36, with no P value, so F and eta squared are recorded as expected values instead. All 9 claims have criteria, covering:
- accuracy by category
- the chi-square test and Cramér V
- which ECGs were easy or hard
- median total fixations by category
- the Kruskal-Wallis test
- fixations per lead
- lead revisitations by category
- the revisitation ANOVA
- reading strategies seen in the heat maps

Tolerances are the spread each table prints, or 10% where none is given.

**Details the paper leaves open, and the readings named:**
- **Student group:** 52.2% does not fit 190 answers from 19 students. Readings: all 19, junior only, senior only, or 19 less any participant the dataset marks missing.
- **Chi-square unit:** V = 0.36 with P = .02 does not fit a test on all 630 answers. Readings: all answers; one majority-correct outcome per participant; a table of correct counts by category and ECG.
- **Fixation detection:** the filter and its settings are not given. The criteria use the dataset's fixations; if they must be computed, iMotions defaults are an assumption the outcome rests on.
- **"SD from the IQR":** IQR divided by 1.349, or the IQR itself.
- **Fixation count per lead:** it is not the total divided by 120 lead-and-ECG cells (2829/120 = 23.6, not 9.93). Readings: median over cells, mean over cells, or total in lead AOIs divided by 120, each then taking the median over participants.
- **Counting revisits:** visits minus one per lead, averaged over all leads or over visited leads only.
- **ANOVA unit:** F and eta squared imply about 217 error degrees of freedom, so it is not one value per participant. Readings: per participant, per participant and ECG, or per participant and lead.
- **Heat-map claim:** the paper gives no measure. Readings: number of leads fixated, or entropy of fixations over leads. The parts about the ST segment, wide QRS complexes and students' "random" fixation cannot be tested with lead AOIs and are not judged.

**Inconsistencies in the paper:** the Results cite the fixation table as both Table 2 and Table 3. The paper analyses five categories while the dataset lists six (the paper pools junior and senior medical students).
