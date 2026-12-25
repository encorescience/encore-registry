I wrote `claims/liu-2026-synchrony.yaml` with 37 claims. The quote checker reports 0 problems.

## Text and code read
- **Paper:** the version of record from PubMed Central (PMC13626730). It includes the Methods, all figure legends and the appendix of mixed-model (LME) and ANOVA tables. The text refers to no other supplement.
- **Figures:** no PDF is stored, so I did not see any figure panels.
- **Code:** `EmanuelLab/Liu_Worthy_Emanuel_2026` at commit `441def4`, plus deleted notebooks in its history. I read source cells only, because `data/` and the notebook outputs are derived from the dataset. I did see the file names there and the header rows of two CSV files.
- **Archive:** only the title and description of DANDI:001788.

## Claims
| | Count |
|---|---|
| Claims | 37 |
| With quotes | 37 |
| With statistics | 23 (80 checked p-values and interval bounds) |
| With expected values | 18 |
| With criteria | 37 |

## Details the paper leaves open
| Detail | Readings named |
|---|---|
| Responsive unit (ZETA test) | Any condition at p < 0.05, or one test on all trials; window of 0.5 s, or the toolbox default |
| Responsive pad | ZETA test per pad and pattern; the paired t-test named in a code comment is a variant |
| Baseline for z-scores | Per trial, pooled over the unit's trials, or from the trial average |
| Pad with the "largest response" (spikes) | Mean z over 0.5 s, mean z over 0 to 60 ms, or largest absolute mean z |
| Fig. 6A post hoc correction | Two or four comparisons |
| Levene's test | z-scored or baseline-subtracted rates; centred on the mean or the median |
| LFP magnitude, and pad choice | Window mean or peak deflection; pad chosen on the onset window or the full 0.5 s |
| Fig. 7A window | Onset or sustained |
| Layer IV depth | The dataset's own layers, or the current sink at skin indentation or first laser pulse; the paper describes no indentation in these sessions |
| DRG pulse scoring and latency | Spikes per pulse, or share of pulses followed by a spike; three possible sets of pulses for latency |

Standard choices are stated for the LFP baseline window and filter direction. Where the paper gives no rule, I set my own and said so for Fig. 1B "reliably" and the Fig. 2 response to each 5 Hz pulse. The Fig. 7B hindpaw and forepaw comparison has no test in the paper, so its criterion compares means.

## Missing from the paper or code
- **Analysis code:** the repository has no code for the ZETA tests, z-scoring, pad choice, LFP extraction, LME fits, ANOVAs, Levene's tests or t-tests.
- **Post hoc p-values:** none are printed for Fig. 6A.
- **Recording sites:** no distance or test supports "tightly clustered" (Figs. 3E and 4E), so those claims can only be judged descriptively. Fig. 1A needs the histology images.
- **"Rarely produced sustained responses":** this abstract statement has no count or test in the Results, so it is not a claim.

## Inconsistencies in the paper
These are also recorded in the file's opening comment.
- **Fig. 2 percentages:** 26.0% and 25.6% appear swapped against their counts (70 and 71 of 273).
- **Forepaw t-test:** the printed t(13) = 1.80 gives p = 0.095. The printed p = 0.0867 fits about 21 degrees of freedom, which suggests a test on sessions, not animals. The criterion uses animals and shows the session test beside it.
- **Appendix formulas:** those printed for Figs. 6G and 6H contain slips.
- **Fig. 2D code:** the 40 Hz mean is computed from the 20 Hz array.
