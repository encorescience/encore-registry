# Verifier report, round 2: SPARC:537 v1, Zeydabadinezhad et al. (2023)

**Basis**
- I read the three executed notebooks, `egg.py`, `checks.py`, the README, the claims file, the attempt record and the paper. I did not rerun anything.
- Cell indices are those of the current notebooks, counted from 0. NB1 is `reproduce_…`, NB2 is `robustness_selection_and_scores`, NB3 is `robustness_signal_processing`.
- The claims file has 22 claims. The record has 22 outcomes: 15 reproduced, 5 partially reproduced, 2 not reproduced. 18 are marked `assumed`, 4 `seed_sensitive`.
- `docs/protocol.md` is not in my materials. I could not check the rule the author cites for taking the outcome from the claim's own seed.

## 1. Outcomes and assumptions

I agree with 20 of the 22 outcomes and disagree with 2.

| Claim | Stated outcome | Agree | Comment |
|---|---|---|---|
| `sample-counts` | partial | yes | The no-overlap assumption is stated and reasonable, since the total of 223 is exact. The outcome does not rest on it alone: step 40 s with O3b also has 2 of 4 counts in tolerance (cell 18). |
| `discarded-samples` | not | yes | The O3a assumption is reasonable. O3b is shown to be degenerate. |
| `figs7-vns-artifact-removed` | reproduced | yes | For the stated filter only, as the notebook says. |
| `fig1-feature-clusters` | reproduced | yes | |
| `fig1a-removed-pct-amplitude` | reproduced | yes | |
| `fig2-top-features-10hz` | partial | yes | Assumption stated and reasonable. |
| `fig2-selected-set-10hz` | partial | yes | Assumption stated. The outcome fails on the one 80% split in cell 37 (5 of 10), and cell 38 says so. |
| `fig2-amplitude-features-10hz` | not | yes | Not marked `assumed`, although its deviations say "Assumed for O7". That is acceptable, because the 80% set also fails. |
| `fig3-auc-selected-10hz` | reproduced | yes | Assumptions stated. The failure under O7a is not (section 2, item 1). |
| `fig3-selection-improves-10hz` | reproduced | yes, by the criterion only | The note rightly says the claim behind it is not supported. The O7a failure is missing here too. |
| `fig4-top-feature-30hz` | reproduced, seed | yes, fragile | First in 3 of 5 seeds by either importance. |
| `fig4-selected-set-30hz` | partial | yes | |
| `fig4-entropy-frequency-features-30hz` | reproduced | yes | Reading (a) is stated and reasonable. |
| `fig5-auc-selected-30hz` | reproduced, seed | **no: partial** | See below. |
| `fig5-selection-improves-30hz` | reproduced, seed | **no: partial** | See below. |
| `fig3-fig5-features-frequency-specific` | reproduced | yes, by the criterion only | |
| `figs2-other-metrics-10hz` | reproduced | yes | Weighted F is taken from the code, which is reasonable. |
| `figs4-other-metrics-30hz` | reproduced, seed | yes, fragile | |
| `figs1-rms-by-condition` | reproduced | yes | The pooled baseline is well supported by the exact match. |
| `figs3-df-by-condition` | reproduced | yes | As above. |
| `df-alone-not-informative` | reproduced | yes, weak | Reading (b) is stated. The argument for it is selective (section 2, item 7). |
| `figs8-figs9-random-forest-best` | partial | yes | |

**The two 30 Hz claims.** The new checks move the evidence in both directions.
- **For reproduced:**
  - The cross-validated vote passes in 4 of 5 seeds (NB2 cell 7).
  - The tuned forest passes (NB2 cell 22).
  - The ten 80% splits pass when pooled (NB2 cell 16).
  - The 0.5 Hz, overlapping-window features pass in 3 of 3 seeds (NB3 cell 4).
- **For partial:**
  - Three of five seeds of the main analysis miss the 0.666 limit (cell 60).
  - The claims file's first reading of O9 gives 0.642 (NB2 cell 19).
  - Its first reading of O7, at the claim's own seed, gives 0.655 (cell 60) and 0.650 (NB2 cell 16, split 0).
  - All 29 features recomputed in the same band give 0.633 (NB3 cell 7).
- The disagreement is recorded fairly. If the protocol's rule is as the author states it, "reproduced" with `seed_sensitive` follows that rule.

**Claims file against the paper.** I found no misreading that changes a criterion. P1 cites only the S5 and S6 captions for the 0.01–0.5 Hz band, but the main Methods text gives it too.

## 2. Sentences the numbers do not support

**Bearing on a conclusion**

1. **O7a at 10 Hz is reported only where it passes.**
   - Cell 58 says "It also holds … over ten splits of the 80 % training set taken together". The record's `fig3-auc` note says the same.
   - Cell 57 prints that the O7a run at the claim's own seed fails: selected 0.635, KS p 0.594, "both tests hold: False".
   - Cell 63 shows the order reversed (0.635 against 0.640). Cell 69 shows the other scenario's set higher (0.659). Cell 72 shows the selected set not highest.
   - In NB2 cell 16, the AUC claim is met in only 2 of 10 single splits at 10 Hz and 3 of 10 at 30 Hz. Each split has 10 resamples.
   - Cells 58, 64, 70 and 73, and the matching notes, mention none of these failures.
   - The main outcomes follow the claim's own seed, but O7a is judged on the pool. The two rules should not be mixed without saying so.

2. **Cell 61:** "the readings closest to the text meet the criterion".
   - The claims file describes O9c as the Methods as written, and neither test holds there (cell 60).
   - O9a, its first reading, gives 0.642, which is partial.
   - Cell 61 reports both failures itself, so the sentence contradicts its own paragraph.

3. **Record, `fig3-fig5` note:** "With the Methods as written it is not lower at 30 Hz under two of three seeds."
   - NB3 cell 4 prints "other set lower" as False for one seed only (+0). It is True for +1000 (0.672 against 0.672 as printed) and +2000.
   - NB3 cell 5 says "does as well as … under two of three", which is defensible.

4. **Cell 89:** "gains as large as those of Figs 3 and 5".
   - Permuted labels give 0.047 and 0.045 on average (NB2 cell 10). The paper's gains are 0.08 and 0.07.
   - The statement holds for this attempt's gains, not the paper's.
   - The README ("a gain of the same size") has the same ambiguity.
   - NB2 cell 14 goes too far for the paper: "The advantages of selected features in Figs 3 and 5 … therefore come from selecting on the scored samples".

5. **Cell 89:** "The pulses are not what the classifier reads, as far as could be tested: with the stimulation line and its multiples taken out the AUC does not fall". The `fig3-auc` note says "Without the stimulation line the AUC does not fall".
   - NB3 cell 7 shows the line was not removed in several sessions. In minute 16 it rises from 7.6 to 28 uV (85-21, 10 Hz), 3 to 44 (87-21, 10 Hz), 3.4 to 5.5 (86-21, 30 Hz) and 2.8 to 6 (87-21, 30 Hz). In 59-21 it falls only from 140 to 99.
   - With a 9 Hz limit the 10 Hz AUC does fall, from 0.685 to 0.657.
   - At 10 Hz, sessions with visible pulses score 0.798 against 0.621 (NB3 cell 10).
   - NB3 cell 11 says a contribution at 10 Hz cannot be excluded. The Summary and the note should say that too.

6. **Cell 89, table "Under the Methods as written".**
   - Only the band and the windows follow the Methods. Selection on all samples, five methods fitted once, and scores from reordered samples still follow the code.
   - The "reproduced" entry for the two `fig5` claims depends on those choices.

7. **Cell 85 and the `df-alone` note:** the means "have p = 0.31 and 0.06" among single label shuffles, offered as support for reading (b).
   - Cell 84 gives p = 0.049, 0.049 and 0.024 at 30 Hz for three of the four further seeds.

**Not bearing on a conclusion**

8. **Cell 79:** "With the 0.5 Hz band the five values are not matched", and the same in the record. Cell 78 prints 3 of 5 in tolerance with pooled baselines in every 0.5 Hz version. The three means match and the two differences do not.
9. **Record, `sample-counts` response:** "the readings the text supports give 0 of 4". This is true with O3a only. Step 40 s with O3b gives 2 of 4 (cell 18).
10. **Cell 44 and the `fig2-amplitude` note** omit the one variant that would meet the criterion: the code's 19 methods with its filter, 54% under reading (b) (cell 43).
11. **Cell 76 and the `figs4` note** say another set scores higher under two seeds. They do not say that seed +3000 also has only 1 of 3 means in tolerance (cell 75), which would be not reproduced.
12. **Cell 54:** "O8b, a forest tuned with Optuna, is not run". This is out of date, since NB2 cell 22 runs a tuned forest by random search.
13. **README:** "The one trace present in both archives". Cell 5 shows only that one trace was compared, not that only one is shared.
14. **README and cell 9:** the summary "lists what each claim would be" under the Methods as written. Cell 89 says some claims "were not judged"; there are four.
15. **README:** "Several outcomes rest on an assumption". The record marks 18 of 22.

I found no other unsupported sentence in the "**Result:" cells, the Summary, the README or the record's notes. The outcome tables in cells 0 and 89 match the record.

**My round-1 reasons in the record.** All 22 are there and they are faithful. They are verbatim apart from short additions marked "(Problem n)", which condense my section B without changing the meaning. Both disagreements are recorded as such.

## 3. Round-1 points

| # | Point | Status |
|---|---|---|
| 1 | Input is not the stated pipeline | Resolved by disclosure and by NB3. The "as written" label is too broad (item 6). |
| 2 | Selection and scoring on the same samples | Resolved. Permuted labels and nested selection (NB2 cells 10, 13) confirm it, and the conclusions say so. |
| 3 | Stimulation artifact in the 40 Hz band | Partly resolved. The removal test is incomplete (item 5). |
| 4 | O7 reversed | Partly resolved. The mismatched split is fixed and ten splits were run, but the own-seed failure at 10 Hz is not reported (item 1). |
| 5 | Seed dependence at 30 Hz | Disclosed. The disagreement on two outcomes stands. |
| 6 | Methods not cross-validated | Resolved (NB2 cell 7). No set outcome changes. |
| 7 | Partial rule near chance | Resolved. Both probabilities are printed and quoted. |
| 8 | KS verdicts depend on the number of resamples | Resolved (cells 54 and 57, NB2 cell 19). |
| 9 | O3b degenerate | Resolved (cells 18, 22). |
| 10 | "26 of 29 recovered" | Resolved. It is now 25, with `Mean` reported separately (cell 8). |
| 11 | Readings not carried through | Mostly resolved. O1b was not classified, and O4a leaves ApEn and SmEn at 1 kHz, which is stated. |
| 12 | Factor of 2 for visible pulses | Resolved (cell 24). |
| 13 | 59-21 sessions | Disclosed. |
| 14 | Windows not independent | Disclosed. |

**What remains that bears on a conclusion**
- State the O7a failures at 10 Hz at the claim's own seed (item 1).
- Correct the "closest to the text" argument for `fig5-auc-selected-30hz` (item 2).
- Correct the seed count in the `fig3-fig5` note (item 3).
- Limit the claim about gains to this attempt's own figures (item 4).
- Weaken the statement that the classifier does not read the pulses (item 5).
- Say which parts of "Methods as written" still follow the code (item 6).
- Report the further-seed p values for DF alone (item 7).

## 4. Critical findings

One finding is rated `critical`: **number 1**, that the features were computed from 0.01 to 40 Hz and not 0.01 to 0.5 Hz. It names NB1, output `finding-band`, which is cell 7.

**What cell 7 shows**
- The overall median RMS error is 0.00116% at 40 Hz and 8.2% at 0.5 Hz.
- The error is lowest at 40 Hz among the nine limits tried.
- The session medians at 40 Hz are at most 0.049% in all 14 sessions. The central statement is supported.

**What cell 7 does not show**
- The factors of 17 for line length and 11 for sample entropy come from cell 27. They are correct there (1.6e5 against 9.41e3, and 0.0253 against 0.00234). The finding should cite that cell.
- No output prints the README's sentence about the band. It appears only in a code comment in cell 11.
- "inside the band of every feature" is too strong. `egg.psd` keeps only 3 to 15 cpm, so DF, DP, PMMP, BP1 to BP3, CFP, MF and MPF do not cover 10 or 30 Hz. Their medians barely change in cell 27. The statement holds for the time-domain and entropy features.

**Rating: I agree with `critical`.**
- The values do not reveal the band, and a user who trusts the documentation would not notice.
- Results change with the band alone: AUC goes from 0.692 to 0.614 at 10 Hz (cell 57) and from 0.684 to 0.563 at 30 Hz (cell 60).
- One condition is not shown. The outputs do not say whether the deposited code states the 40 Hz limit. If it does, "nothing in the files shows it" fails and I would rate the finding `major`. The author should print that check.

**Versions.** The finding gives no `versions` or `fixed_in`. The notebook states that version 1 is the only published version, so there is nothing further to compare.
