# Attempt mes-2020-01: report

All 27 claims the deposited workbook can test are reproduced. The other 9 are blocked because the RNA-seq data are not deposited. The entry, record and handover package are written, and `entry.py all` gives 0 errors. The work has not been verified, and nothing is committed.

## 1. Outcomes

† marks an outcome resting on an assumption (`assumed: true`).

| Claim | Outcome | Main result (paper's value) |
|---|---|---|
| initial-mass-no-difference † | reproduced | t(215) = 1.17, p = 0.24 (t(221) = 0.97, p = 0.33) |
| body-mass-time-effect | reproduced | F = 68.6 (68.6) |
| body-mass-no-treatment-main-effect † | reproduced | F = 2.54, p = 0.11 (same); type II gives p = 0.004 |
| body-mass-higher-eight-weeks | reproduced | interaction p = 0.031 (0.03), post hoc p = 0.0021 (0.002) |
| body-mass-no-difference-three-weeks | reproduced | p = 0.99 (0.99) |
| sgr-higher-with-exercise | reproduced, see section 2 | F = 8.16 (8.16), post hoc p = 0.0071 (0.007) |
| sgr-no-difference-three-weeks | reproduced, see section 2 | p = 0.53 (0.53) |
| sgr-time-effect | reproduced, see section 2 | F = 334 (334) |
| sgr-no-interaction | reproduced, see section 2 | p = 0.59 (0.59) |
| syt-dl-control-three-weeks-highest | reproduced | F = 7.70 and 7.81 (7.7, 7.81); post hoc p = 0.004 to 0.025 |
| syt-dl-no-time-effect † | reproduced | p = 0.079 (0.08) |
| syt-dm-no-effects | reproduced | p = 0.34 and 0.74 (same) |
| syt-vv-higher-with-exercise | reproduced | F = 6.06, p = 0.020 (6.06, 0.02) |
| syt-vv-no-time-effect | reproduced | p = 0.61 (0.61) |
| bdnf-dl-no-effects | reproduced | p = 0.74 and 0.43 (same) |
| bdnf-dm-no-effects | reproduced | p = 0.19 and 0.83 (same) |
| bdnf-vv-higher-with-exercise † | reproduced, marginal | F = 4.22, p = 0.049 (4.22, 0.05) |
| bdnf-vv-no-time-effect † | reproduced | p = 0.52 (0.52) |
| pcna-dl-higher-with-exercise | reproduced | F = 5.15, p = 0.032 (5.15, 0.03) |
| pcna-dl-higher-at-both-times | reproduced | overall effect as above, mean higher at both times; neither time significant alone (p = 0.17, 0.63) |
| pcna-dl-no-time-effect | reproduced | p = 0.90 (0.9) |
| pcna-dm-no-effects | reproduced | p = 0.44 and 0.66 (same) |
| pcna-vv-no-effects † | reproduced | p = 0.60 and 0.47 (same) |
| neurod-dm-decreases-over-time | reproduced | F = 4.75, p = 0.037 (4.75, 0.04) |
| neurod-dm-no-treatment-effect | reproduced | p = 0.17 (0.17) |
| neurod-dl-no-effects | reproduced | p = 0.70 and 0.106 (0.7, 0.12) |
| neurod-vv-no-effects † | reproduced | p = 0.15 and 0.16 (same) |
| rnaseq-mds-separates-treatments, rnaseq-1772-genes-differ, rnaseq-plasticity-pathway-genes-up, rnaseq-glutamate-up-gaba-mixed | blocked | data_missing |
| go-categories-overrepresented, go-up-plasticity-proliferation-cognition, go-down-plasticity-proliferation, go-down-apoptosis | blocked | data_missing |
| heatmap-clusters-by-treatment | blocked | data_missing |

## 2. The dataset, assumptions and questions

**Problems in the data** (versions 1 and 2 hold the same file):
- **SGR column (major).** It uses 21 days for every fish, including those sampled at eight weeks, so "reproduced" confirms only the paper's computation.
  - By the paper's own definition, with 21 and 56 days, the time effect disappears (p = 0.69).
  - The treatments then differ at three weeks (p = 0.034) and not at eight (p = 0.068). The overall treatment effect stays.
  - The time, three-week and eight-week p values cross 0.05 if the sampling days move by up to two days.
- **Summary rows (major).** Seven mean, SD and SEM rows sit among the start masses, labelled like fish. The paper's t and p come back only when they are counted as fish.
- **Column names (major).** The columns named ∆Cp hold relative expression. Read literally, every effect would reverse.
- **RNA-seq (major).** No reads or counts are in the item, and searches of GEO, SRA, BioProject, ENA and ArrayExpress found none.
- **Fish identifiers (minor).** The two sheets share no fish identifier.
- **Start masses (minor).** Ten start masses match no fish with an end record.

**Problems in the paper:** besides the start-mass test and SGR, several printed df and two p-values do not match the data. No conclusion at 0.05 changes.

**Assumptions:**
- Type III sums of squares decide.
- The deposited values decide where no outlier reading gives the paper's df (start mass, and bdnf in the Vv).
- The correct df are 26 for pcna and 28 for neurod in the Vv.

**Outlier sensitivity:** the syt result in the Dl, syt and bdnf in the Vv, and the neurod decrease in the Dm each lose significance, wholly or in part, under at least one other outlier reading.

**Questions for the paper's authors:**
1. Was the eight-week SGR meant to use 56 days, and what were the exact sampling days?
2. Were the summary rows part of the start-mass test?
3. Was type III used?
4. How was the outlier test applied, and why is each expression value missing?

**Questions to a reader:** none.

**Another item by the same authors:** figshare 11447808 holds supplement 1 (tables of significant genes and GO categories). I did not use it, because those tables are the results under test. You may want to list the paper on it.

## 3. Points in the protocol

1. **Deposited column that contradicts its definition.** The criterion says to use SGR "as deposited", and the protocol does not cover a column that is wrong. I kept the criterion and showed the corrected version in the notes, summary and README.
2. **When to set `assumed`.** It is unclear whether to set it when every reading agrees. I set it wherever the criterion itself calls the deciding choice an assumption.
3. **Severity of the SGR error.** It fits both "critical" (wrong values) and "major" (a scale that differs within a series). I chose major, because the formula is visible in the cells.
4. **No finding kind for summary rows mixed into data.** I used `other`, about the data.
5. **Paper text missing its SGR equation.** I confirmed the equation in the published PDF at edepot.wur.nl and cited it. The protocol does not say whether an author may fetch the paper elsewhere.
6. **Supplementary items holding only results.** The protocol says to use other deposits by the authors, but not what to do when they hold only the results being tested. I left it out and reported it.
7. **Example entry uses an older format.** `fouke-2025` follows pilot-5 and lacks `severity`, `assumed` and finding tags. I followed the schema.

## 4. Runtime and failures

The notebook runs in 33 s from a clean environment, and the work ended at 04:22 UTC. No entry run failed. One exploratory script crashed on a group left with a single fish, and the helper now handles that case. Some NCBI searches hit a rate limit, and I ran a broader search in their place. The notebook has no figures; every result is printed as numbers.
