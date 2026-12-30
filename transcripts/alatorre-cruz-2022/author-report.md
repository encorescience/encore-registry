The attempt on alatorre-cruz-2022 is finished: 9 claims reproduced, 1 partially, 8 not reproduced and 10 blocked. The entry passes its checks and a clean run, and the handover is built. Nothing is committed.

The dataset is clearly the paper's: groups, BMI and response times match almost exactly. None of the paper's subtraction ERP group effects reached significance.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| `clustering-four-groups` | Reproduced | 14/15/18/15 against 14/15/17/16 |
| `table2-sex-no-difference` | Reproduced | p = 0.91 and 0.30 |
| `accuracy-no-differences` | Reproduced | smallest p 0.053 |
| `rt-no-weight-difference` | Reproduced | p = 0.22 and 0.14 |
| `rt-skill-addition` | Reproduced | F = 98.05 against 98.02 |
| `rt-skill-subtraction` | Reproduced | F = 107.71 against 108.24 |
| `erp-addition-no-differences` | Reproduced* | 0 of 72 tests after FDR |
| `p150-subtraction-no-differences` | Reproduced* | 0 of 12 main effects |
| `source-low-skill-no-differences` | Reproduced* | smallest corrected p 0.11 |
| `accepted-segments` | Partially reproduced* | no group difference; 59.2 and 57.8 segments against 54 and 50 |
| `erp-components-present` | Not reproduced* | none of six averages has the paper's sign |
| `fig4a-p300-latency` | Not reproduced* | p = 0.95 |
| `fig4b-n400-latency-right-central` | Not reproduced* | p = 0.76 |
| `fig4b-n400-latency-central` | Not reproduced* | p = 0.40, in the paper's direction |
| `fig5a-n400-amplitude-left-parietal` | Not reproduced* | interaction p = 0.60 |
| `fig5b-n400-amplitude-centroparietal` | Not reproduced* | the paper's crossover pattern, p = 0.065 |
| `source-p300-left-spl` | Not reproduced* | t = -2.93, p = 0.55, in another region |
| `fig7b-bmi-n400-correlation` | Not reproduced* | R = 0.29, p = 0.14 |
| `fig3a-cas-weight`, `fig3a-cas-skill`, `table2-age-ses-no-difference`, `table2-bmi`, `table4-tm-weight`, `table4-wrat-weight`, `table4-wrat-skill`, `table4-other-tests-no-difference`, `fig7a-bmi-tm-correlation`, `fig7c-tm-n400-correlation` | Blocked | `data_missing` |

\* Rests on a stated assumption.

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Critical:** `sub-01_events.tsv` holds sub-02's responses. I used the events embedded in the EEG files instead.
- **Major:**
  - Event onsets do not match the EEG files' time in any recording.
  - The events files do not label addition and subtraction; the labels are recoverable from the EEG files.
  - 40 of 62 children did a mixed task version, half of it two-operator problems, which the paper does not describe. The versions are uneven across groups.
  - The CAS, socioeconomic, BMI percentile and psychometric scores are missing.
- **Minor:** one missing trial row, one short recording, and a wrong electrode unit.

**Assumptions**
- The paper cleaned the EEG by eye. I used automatic component, channel and segment rules, set on segment counts in four subjects before any group comparison. Five variants are shown.
- Four children fall under the paper's 40% rule, so the main ERP analysis has 58. All 62 are run as a variant.
- The width of the second window reading and the sLORETA regularization are my choices.

**Questions for the paper's authors**
- Which event, reference and baseline were used? The parietal voltage at 300 to 500 ms is positive here and negative in the paper, under every cleaning variant.
- What were the cleaning choices, the window rule, the FDR sets and the sLORETA settings?

I also recorded two likely misprints: Table 3's 1.86, and the chi-squared values for sex. I had no questions for a reader.

## 3. Protocol points

1. **Claims with half their data missing** (age/SES, BMI/percentile): no rule is given. I blocked them and showed the testable half, where BMI matches.
2. **Claims depending on a claim missing one input:** clustering lacks the CAS score. I tested it because, on raw values, no score from 0 to 30 could move a child between clusters.
3. **By-eye steps:** the protocol does not say how to tune an automatic substitute without bias. I used only quality measures.
4. **A rule that conflicts with the paper's reported sample** (40% rule against 62 kept): I followed the rule and showed both.
5. **Seeds:** five seeds would mean five full ICA runs. I started ICA from a fixed identity matrix, so only the clustering and permutation tests use seeds.
6. **"Do not download files to disk":** it is unclear for software templates. MNE fetches its head template to a temporary folder, listed under `inputs`.
7. **Variants that disagree with the main analysis:** no rule beyond the readings. The main analysis decides, and the notes list the exceptions.

## 4. Runtime and failures

- The clean notebook run took 15 minutes, and its numbers match those quoted in the conclusions. The whole attempt took about 75 minutes.
- Nothing failed in the final run. One download stalled briefly during development.
- For four children (sub-37, 39, 41 and 49) I could not confirm event timing from their averages.
- `git status` shows untracked dotfiles in the repository root, such as `.bashrc` and `.mcp.json`. They look like sandbox placeholders and should not be committed. The change to `tools/runner/chain.sh` was there before I started.
