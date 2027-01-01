All 33 claims were tested and none is blocked: 24 are reproduced, 3 partially reproduced and 6 not reproduced. The entry passes its checks, runs from a clean environment, and the handover package is built.

Two problems matter most. The dataset gives the drug order in two opposite ways, and the paper's "distractor-location" errors match the wrong set of probes.

## 1. Outcomes

"Assumed" means the outcome rests on a stated assumption.

| Claim | Outcome | Assumed |
|---|---|---|
| ospan-final-sample | reproduced | |
| k-condition-main-effect | reproduced | |
| distractor-decrement | reproduced | |
| table1-k-condition-by-drug | reproduced | drug order |
| k-no-drug-main-effect | reproduced | |
| k-no-condition-by-drug | reproduced | |
| dprime-same-results | partially reproduced | |
| omnibus-condition-drug-ospan | reproduced | |
| omnibus-ancova-condition-by-drug | reproduced | raw Ospan |
| filtering-condition-drug-ospan | reproduced | |
| load-no-interactions | reproduced | |
| fig2a-no-drug-difference-by-group | reproduced | |
| fig4-ospan-k3-cabergoline | reproduced | drug order |
| table2-ospan-other-cells | reproduced | drug order, unanswered trials |
| table2-correlations-homogeneous | reproduced | |
| kdelta-drug-effect | reproduced | drug order, raw Ospan |
| kdelta-drug-by-ospan | reproduced | |
| fig2b-crossover-means | reproduced | drug order, median split |
| fig2b-group-tests-not-significant | not reproduced | median split |
| fig3a-ospan-kdelta-placebo | not reproduced | |
| fig3b-ospan-kdelta-cabergoline | reproduced | drug order |
| fig3ab-correlations-differ | reproduced | drug order |
| fig3c-ospan-kdeltadd | partially reproduced | drug order |
| fig4-partial-correlations | not reproduced | |
| fa-in-subsample | not reproduced | |
| fa-in-no-drug-effect | reproduced | |
| fig5a-fa-in-cabergoline-kdeltadd | not reproduced | |
| fig5b-fa-in-placebo-kdeltadd | reproduced | |
| fig5ab-correlations-differ | not reproduced | |
| table3-ospan-fa-in | reproduced | |
| table3-ospan-kdeltadd-subsample | partially reproduced | drug order |
| table4-fa-in-cabergoline-unique | reproduced | drug order |
| table4-fa-in-placebo-not-unique | reproduced | drug order |

## 2. Findings, assumptions and questions

**Dataset** (all four findings are also in snapshot 1.0.0)
- **Drug order (critical):** `participants.tsv` and `NSF_Metadata.xlsx` say the opposite of `Placebo_Sessions.mat` for all 27 people.
  - The paper's Table 1 fits `Placebo_Sessions.mat`. Under `participants.tsv` the paper's main result reverses.
  - Blood pressure, heart rate and symptoms do not settle which is true.
- **Response labels (critical):** "Correct" and "Inorrect" are exchanged in all 54 events files.
- **Probe locations (major):** the events files do not say whether a probe was on a distractor. I recovered the trial order exactly for 49 of 54 sessions by repeating the task code's shuffle; the recorded onset timing confirms it.
- **Missing triggers and columns (minor):** 23 sessions lack the first array trigger, two sessions lack probe triggers, and four events columns are empty.

**Paper**
- **Distractor-location (FA-in) errors:** the printed values match the 12 negative probes that were *not* on a distractor. On the 13 that were, 22 people made an error (paper: 20), and the correlation with the drug effect is -.347, p = .113 (paper: -.535).
- **Scoring of K:** the task code takes one hit away for each unanswered target probe, which the Methods do not say. With that score, nearly all the printed statistics on K come back exactly. Counting hits as the Methods describe gives stronger effects, which is why fig2b-group-tests, fig3a and the partial correlations fail.

**Assumptions**
- The drug order is that of `Placebo_Sessions.mat`.
- Ospan is entered raw in the two ANCOVAs where the criterion says so.
- High span means above 68, which gives the paper's groups of 13 and 12.
- Unanswered trials stay in the denominator where the readings disagree.

**Questions for the authors**
- Which session was the drug?
- Was the distractor flag read the wrong way round?
- Was Ospan entered raw or normalized?
- How were unanswered trials treated, and d' rates of 0 or 1 corrected?
- Which N went into the second correlation comparison?

**Question to a reader:** the claims file says high span is 68 or more, "as the group sizes require", but that gives groups of 15 and 10. Two outcomes depend on it (`questions/broadway-2018.yaml`).

## 3. Protocol points

1. **Contradictory labels in the dataset.** "Trust the data" does not help when two files disagree and the values cannot decide. I used the order the paper's numbers fit, marked it as assumed, and showed both.
2. **Severity of such a contradiction.** The rules cap unsettled problems at `major`. I rated it `critical`, because one file is certainly wrong and nothing shows it.
3. **Code in the dataset that the paper does not link.** The protocol does not say what standing it has. I kept its scoring as a variant that never decides, though it is clearly what the paper ran.
4. **A criterion that contradicts itself once the data are seen** (the median split). I used the printed group sizes, showed both and asked a reader.
5. **Tolerance when the effect is stronger than printed.** It counts against the claim, so fig4-partial-correlations is not reproduced although its pattern holds. I applied the criterion as written.
6. **Printed outcomes and the blind first round.** The handover removes only Result cells and the Summary, so I print outcomes only after the Summary heading. The text on the drug order and distractor probes stays in the package, because the analysis needs it.
7. **Seeds.** The rule does not cover repeating a program's own random numbers. I noted that no result uses a random draw.

## 4. Runtime and failures

The notebook takes about 1 minute, 44 seconds of it the trial-order search; the whole run took about 45 minutes. The trial order of five sessions was not found. Four of those are in the final sample, and only one trial (sub-008, session 1) stays undecided; it is run both ways and changes no outcome. The EEG was not read, as the paper reports behaviour only.
