All 11 claims of Kim et al. (2010) were tested on version 1.0.0: 5 reproduced, 5 partially reproduced, 1 not reproduced, none blocked. The entry passes its checks and a clean run, and the handover is built. Nothing was committed.

The dataset holds 910 men and 3,174 women. The paper used 214 and 902, and the file does not mark which, so every claim runs on a sample 3.7 times the paper's.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| `threshold-age-correlation` | reproduced | All 12 correlations have p < 0.001 (Pearson and Spearman) |
| `fig2-thresholds-rise-by-decade` | reproduced | The mean rises at all 54 steps |
| `table1-men-reference-levels` | partially reproduced | 23 of 24 means within tolerance |
| `table1-women-reference-levels` | partially reproduced | 21 of 30 means within tolerance |
| `table2-sex-effect-high-frequencies` | partially reproduced | 4 kHz: -7.31 dB, within 10%; 8 kHz: -5.88 against -4.903, outside |
| `table2-no-sex-effect-low-frequencies` | not reproduced (assumed) | Significant at 0.25, 0.5 and 1 kHz; all effects under 1 dB |
| `table2-age-effect-all-frequencies` | reproduced (assumed) | All six coefficients within 10% |
| `fig3-rates-of-change` | partially reproduced | One of four slopes within 10% |
| `fig3-faster-change-at-high-frequencies` | reproduced | Holds in both sexes |
| `fig3-men-faster-high-frequencies` | reproduced | p < 0.05 at 4 and 8 kHz under both tests |
| `fig3-no-slope-difference-low-frequencies` | partially reproduced | Slopes differ at 0.5 and 1 kHz |

I also drew subsamples of the paper's size and age mix; they decide no outcome. In about half of them, the two "no difference" claims would hold as the paper reports.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Major:** nothing marks the paper's subjects (no test date, flag or original row order).
- **Major:** 140 subjects have more than 15 dB between the ears at 0.5, 1 or 2 kHz, though the README says such subjects were excluded.
- **Minor:** the CSV has no header row, so a default read loses the first subject.
- **Minor:** the README still has unfilled template text (threshold range, file name, DOI).

**Problems in the paper**
- The data support the claims file's reading that the men's 1 and 8 kHz rows in Table 1 are printed one row too high.
- Table 2 calls its values correlations, but they behave like model coefficients.
- The Abstract says slopes were estimated for each ear, while the Methods average both ears.

**Assumptions**
- **Significance level:** p < 0.05 decides the low-frequency sex effect, as the criterion directs. At p < 0.001 it would be partially reproduced.
- **Sample:** all deposited rows count as included. I set this before running the version without the 140 subjects. Without them, the age-effect claim would be partially reproduced; no other outcome changes.

**Questions for the paper's authors**
1. Which significance level does Table 2 use?
2. Which test compared the slopes?
3. Did the 2010 sample include subjects with more than 15 dB between the ears?

I asked the reader no questions.

## 3. Protocol points

1. **Larger sample:** the protocol does not say how to judge a claim when the dataset is a larger, unmarked superset of the paper's sample. I tested all rows, recorded the deviation and added the subsamples.
2. **Broken exclusion rule:** it does not say what to do when the data break an exclusion rule that both the paper and README state. I ran both versions and recorded an assumption where they differ.
3. **Seeds:** the five-seed rule covers results that depend on random draws, not supporting analyses. I reported all five seeds anyway.
4. **Severity:** the ratings do not clearly fit a wrong description that can be checked from the values. I rated the 140 subjects major because they change an outcome.
5. **Missing header:** no finding kind clearly fits a table without column names. I used `metadata_insufficient`.
6. **Reference values:** "no embedded numbers" does not mention the paper's own values. I copied them from the claims file, labelled as such, for comparison only.

## 4. Runtime and failures

The notebook takes 61 s in the clean run. The first draft took about 3 minutes, so I sped up the subsampling; the results were identical. No command failed.

The files are `entries/kim-2010/`, `attempts/kim-2010-01.yaml` and `executed/kim-2010/handover/`. `tools/runner/chain.sh` was already modified when I started, and I left it alone.
