The reproduction attempt is finished and handed over for verification. Of the paper's 33 claims, 18 are reproduced, 5 partially reproduced, 6 not reproduced and 4 blocked. The entry passes the registry's check with 0 errors, and I have not verified, committed or pushed anything.

## 1. Outcome per claim

"Assumed" means the outcome rests on a choice between readings the paper leaves open.

| Claim | Outcome | Main result |
|---|---|---|
| `event-code-link` (registry check) | reproduced | 200 of 205 sessions agree |
| `channel-site-link` (registry check) | partial | supports the grouping of frontal channels, not any single name |
| `fig1b-delay-effect` | reproduced | F(5,137) = 25.4 |
| `fig1b-choice-percentages` | reproduced | 83.4% and 23.7% (paper 86.5% and 22.0%) |
| `fig1b-subject-effect` | reproduced | F(11,137) = 10.8 |
| `fig1b-no-delay-subject-interaction` | reproduced | p = 0.98 |
| `fig2a-exemplar-beta-reward` | reproduced | 8 of 20 sessions show the pattern |
| `fig2b-trial-type-effect` | not reproduced, assumed | p = 0.0534; the other three readings give 0.019 to 0.042 |
| `fig2b-frequency-effect` | reproduced | band p = 0.003, interaction p = 0.13 |
| `fig2b-beta-large-greater` | partial | beta is the only band that differs, by 2.11 (paper 5.19) |
| `fig2b-gamma-generic-increase` | reproduced, assumed | partial with the gamma bands given in the Results |
| `fig2c-delay-by-trial-type` | reproduced | interaction p = 1e-62; delay only p = 0.0488 |
| `fig2c-lofc-large-decays` | reproduced | 4.18 at short delays, 0.97 at long |
| `fig2c-lofc-small-stable` | reproduced | change is 0.11 of the large-reward change |
| `fig2c-lofc-crossover` | partial, assumed | directions match; significant at 0.5 and 10 s only |
| `fig2d-no-electrode-difference` | partial | electrode p = 0.0014, three-way interaction p = 1 |
| `fig2d-all-electrodes-crossover` | reproduced | 12 of 12 electrodes |
| `fig3a-wpli-positive-short-delay` | reproduced | 66 of 66 pairs at 0.5 s, none at 20 s |
| `fig3b-wpli-choice-positive` | not reproduced | 3 positive and 3 negative pairs |
| `table2-significant-pairs` | not reproduced | 6 pairs (paper 25) |
| `fig3b-network-hubs` | not reproduced | no significant pair includes nucleus accumbens (NAcS or NAcC) |
| `exponential-model-best` | not reproduced | the linear model has the lowest AIC |
| `fig4a-parameter-recovery` | not reproduced | R² 0.667 for the discount rate, 0.981 for inverse temperature |
| `fig4b-posterior-predictive` | reproduced, seed-sensitive | p = 0.103 |
| `fig4c-subjective-value-crossover` | reproduced | crosses 10 between 5 and 10 s |
| `fig4d-discount-rate-simulation` | reproduced | holds at every delay |
| `fig5a-beta-tracks-value` | reproduced | r = 0.90 |
| `fig5b-lofc-beta-subjective-value` | reproduced | slope 0.106 (paper 0.11) |
| `fig5b-every-subject-positive` | reproduced, assumed | 9 of 11 rats positive if slopes may vary |
| `fig5c-all-electrodes-but-alm` | partial | 10 of 11 significant, but ALM is too |
| `subjective-value-model-beats-delay` | partial | value model is best; 17% to 39% of variance (paper 94%) |
| Four Figure 6 stimulation claims | blocked, `data_missing` | not in the dandiset, the paper's repository, or my DANDI and Zenodo searches |

Two results sit on the 0.05 threshold. My fix to the clock check, made before I saw its effect on these results, moved both p-values slightly:
- **`fig2c-delay-by-trial-type`:** the delay effect went from 0.055 to 0.049, so the outcome changed from partial to reproduced.
- **`fig2b-trial-type-effect`:** p went from 0.075 to 0.053, and the outcome stayed the same.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **LFP clock (critical):** some recordings lost samples, and the files have no timestamps to show it. 18 recordings have a tracked shift of 9 to 1418 s between events and LFP. In 13 more no clock could be established, so I left them out.
- **Missing descriptions:** the files have no channel names, sites or event code meanings. All of these come from the paper's code.
- **Wrong labels:** all 216 files are described as a reversal learning task. Two sessions, `sub-222_ses-20201203` and `sub-226_ses-20201216`, appear to be from another task.
- **Subject ids:** 12 rats have 61 different `subject_id` values.
- **Missing LFP:** R136 has none, and R142 has it in 6 of 20 files.
- **Session counts:** 209 usable sessions (155 with LFP) against the paper's 148 (124), with no selection rule given.
- **Frozen signal:** some recordings contain stretches of it, up to 79% of one session.

**Assumptions**
- The gamma bands are those in the Methods.
- The first mixed model has no separate subject intercept.
- Bonferroni correction is taken within each delay.
- The Figure 5B model has a random intercept only.
- Four sessions with no rewarded large choice take the delay the other rats had that day.

**Questions for the paper's authors**
- Which gamma bands and random effects did the first model use?
- Over which comparisons was the Bonferroni correction taken?
- Did slopes vary by rat in Figure 5B, and was an observation a session or a rat and delay?
- How was the AIC combined over rats, were the discount rate or the linear value bounded, and which values were used in the recovery?
- Over what period was power z-scored?
- What is the 93.69% of variance? This one is only in the claim's notes, not in a finding.

I have no questions for a reader.

## 3. Protocol points

1. **Links for existing claims.** It does not say plainly whether the author may add `data` and `depends_on` to existing claims. I did, following the fouke-2025 example, and changed no statement, expected value or criterion.
2. **Link claims written late.** It does not say when link criteria must be fixed. Mine were written after I had seen the data, and each criterion says so.
3. **Links that cannot be confirmed.** There is no guidance for a name map the data can only partly support. I capped `channel-site-link` at partial.
4. **Broken clocks.** There is no rule for repairing a clock before testing. I used the repaired clock and show the file's own clock as a variant.
5. **Results against Methods.** The author section only points to the reader's order of sources when they disagree. I followed the Methods and marked the outcomes as assumed.
6. **Threshold cases.** Nothing covers an outcome that three of four readings would reverse. I kept the reading I had already adopted and report all four.
7. **Seed sensitivity with several readings.** It is unclear whether the flag applies when only a secondary reading changes. In `fig4b-posterior-predictive` one seed gives p = 0.049 for all sessions, so I set it.
8. **`inferred` on link claims.** The schema rejects this field on link claims, which the protocol does not mention. I moved the text into the criterion.

## 4. Runtime and failures

- The clean run took 11.4 minutes, of which 8.5 were streaming LFP. The whole job ended at about 09:50 UTC, well before the 12:28 cutoff.
- No claim was blocked for time, and no notebook cell failed. Earlier script errors were fixed before the clean run.
- **Left behind:** `entries/koloski-2024/.claude` is an empty folder that appeared during the session. My command to remove it was denied. Git ignores empty folders, so it should not be committed.
- **Before committing:** the sandbox shows placeholder files such as `.bashrc`, `.mcp.json` and `scripts` in the repository root. The workflow should stage only these:
  - `claims/koloski-2024.yaml`
  - `attempts/koloski-2024-01.yaml`
  - `entries/koloski-2024/`
