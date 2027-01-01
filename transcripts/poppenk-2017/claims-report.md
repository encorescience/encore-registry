I wrote `claims/poppenk-2017.yaml` with 31 claims. The quote checker finds no problems, and nothing was committed.

**Text read**
- I read the full text as served by PubMed Central (PMC5502712): Methods, Results, legends and Table 1. It cites no supplement.
- There was no PDF, so I read no figure images and took no values from figures.
- The paper links only the Princeton MVPA Toolbox, a general library. I read it at commit `214b50d`.
- The paper says its classifier follows Poppenk & Norman (2014). That paper was not supplied and I did not read it.
- For the dataset, I meant to read only the title and description. The registry record I printed also showed file counts and a few top-level file names; I opened no data files.

**Counts**

| Claims | Quotes | Statistics | Criteria | Expected values |
|---|---|---|---|---|
| 31 | 31 | 27 | 31 | 19 |

Null results printed "P = n.s." are recorded as p > 0.05, the paper's threshold. Claims of absence are judged on the paper's test alone, with one main reading and the others as variants.

**Details the paper leaves open, with the readings named**
- **Trials with no response:** counted as not correct, or left out.
- **5-target trials:** cues and lures pooled, or cues only. For Phase 5 accuracy against 85%, the mean of the two conditions is also a variant.
- **Response times:** for the dot probe, all answered trials or correct ones only. For the memory test, the median or the mean.
- **Visualization ratings:** pooled, or averaged per trial first. The variance denominator, the slope fit and missing ratings also have named readings.
- **Train-to-criterion scores:** every pass, or only the pass with the correct choice. For Phase 5, all 30 items or only those in the condition.
- **Classifier:**
  - scored per volume or per trial
  - voxels z-scored or not
  - Desikan-Killiany or Destrieux labels for the mask
  - fold assignment not given, so presentation order is used and the spread over random assignments shown
- **Classifier time windows:** onset at the word cue or at trial start (Phase 5), and whether the last volume is included. For the lure test in the localizer, held-out volumes are the main reading and the 4 to 18 s window is a variant.
- **Weakening:** Phase 6 between conditions, as the Results test it. Change from Phase 4 is a variant.

**Missing from the paper or inconsistent**
- It gives no analysis code, condition means for most tests, or p-values for null results.
- Classifier accuracy has BSR 3.11 in the Methods and 3.18 in the Results.
- Ratings every 5 s over 18 s would give three prompts, but the Results analyse four.
- The Phase 5 baseline starts at TR -2, before the stated timecourse start of TR -1.
- The Discussion describes weakening relative to the pre-reactivation test, but the Results report no such test.

The staircase and train-to-criterion claims, and those comparing with train-to-criterion scores, need behavioural data from outside the four scanned tasks. The author will have to check whether the dataset holds them.
