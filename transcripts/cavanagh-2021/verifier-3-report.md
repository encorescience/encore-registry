# Round 3 verification report: cavanagh-2021-01

The claims file has 41 claims and the attempt record has 41 outcomes: 33 reproduced, 1 partially reproduced, 4 not reproduced and 3 blocked. One outcome carries a `proposed` change.

Cells marked "M" are in `reproduce_cavanagh_2021.ipynb`, and cells marked "RS" are in `regression_solutions.ipynb`. Both are counted from 0.

| Claim | Proposed outcome | Agree? | My outcome | Reason |
|---|---|---|---|---|
| `prbt-human-regression-breakpoint-not-time` | partially_reproduced | **No** | **reproduced** (unchanged), kept as `seed_sensitive` and on assumptions | The re-executed notebooks do not show what the proposal says. The main analysis passes both readings: step 1 p 0.1369, (a) p 0.0499, (b) p 0.0480 (M cell 74, RS cell 9). Three of the five seeded starts reproduce the claim and two are partial, the reverse of the proposal's count. By the criterion as written this is reproduced, with almost no margin. |

## Why I disagree

**1. The stated reason is contradicted by the outputs.** The proposal rests on "in the new run it fails under both readings (p = 0.0518 and 0.0515)". No output in either notebook shows those values. M cell 74 prints "by the criterion, on the first line: reproduced".

| Analysis (seconds from first to last event) | Proposal or RS cell 10: (a), (b) | Re-executed, RS cell 9: (a), (b) | Re-executed outcome |
|---|---|---|---|
| Main, identity start | 0.0518, 0.0515 | 0.0499, 0.0480 | reproduced |
| Start 1 (the claim's own seed) | 0.0626, 0.0581 | 0.0581, 0.0569 | partial |
| Start 2 | 0.0444, 0.0466 | 0.0440, 0.0458 | reproduced |
| Start 3 | 0.0531, 0.0509 | 0.0475, 0.0464 | **reproduced** (was partial) |
| Start 4 | 0.0547, 0.0522 | 0.0578, 0.0592 | partial |
| Start 5 | 0.0471, 0.0407 | 0.0505, 0.0477 | reproduced |
| Most likely solution per person | 0.0532, 0.0492 | 0.0536, 0.0504 | **partial** (was reproduced) |
| Mean of six | (b) 0.0495 | 0.0509, 0.0501 | **partial** (was reproduced) |

The main values equal those I verified in round 2. They also hold at the tighter tolerance of 1e-6 (0.0499 and 0.0480).

**2. The analysis shows instability, not a partial result.**
- I accept the proposal's central point, that the test passes or fails with the solution reached.
- Fixed seeds do not settle it, because the same seed gives different values in the author's run and in this one.
- Taking the identity start and the five seeds over both runs, 6 of 12 pass and 6 fail.
- That is a reason for the `seed_sensitive` flag. It does not favour one outcome over the other.

**3. The criterion fixes the measure of seconds.**
- The number of 1 s markers gives a partial result in the main solution and in all five starts (RS cell 9). It is the strongest argument for the change, because it matches the authors' own column (r 0.9991, M cell 20).
- However, the claims file defines seconds from the start of the session to its end, under `prbt-human-time-breakpoint-no-correlation`. The time from first to last event is the closer measure.
- Changing the deciding measure now would be a choice made after seeing its result.

**4. The other readings are split (M cell 74).**
- These pass: E1 (b), E4 (a), E5 (b), both other blink rules, both other baselines, and markers placed every second (under (b) only).
- These are partial: both clock-based choices, and including ID 38.
- The authors' own values, realigned, fail the second test (p 0.137 and 0.102). That bears on the paper's result and belongs in the notes. It is not the criterion's test.

## Checks of the analysis

- **Derivation from the data:** the regression code is correct. The alpha differences, seconds and breakpoints come from the recordings, except the breakpoint of people without level displays, which comes from the authors' sheet. I recomputed two of the (b) p-values from their F values, and they agree. The classification line applies the criterion as written (RS cell 9).
- **Component analysis:** all 432 solutions converged (RS cell 3). `picard`, started from the helper's solution, leaves it unchanged, but this was checked on one recording only (RS cell 5).
- **Choice of starts:**
  - The five starts were added after the main result was known to sit at 0.05. The notebook says the noise size was fixed before the results were seen, which I cannot check.
  - I see no sign that the starts were chosen to reach a result.
  - No rule was stated for combining the starts into one outcome.
- **"Nearly the same likelihood":** the median range is 0.023 per sample (RS cell 7), over roughly 100,000 samples or more per recording. The total log-likelihoods therefore differ by thousands. The main solution is the most likely of the six in only 6 of 52 people.
- **Claims file:** I found no misreading of the paper that changes this test. The paper reports F < 1 for step 1, and the criterion uses p ≥ 0.05. The observed F is 2.28, so step 1 passes the criterion without matching the paper's F.

## Text that must be corrected

The written text describes a different run from the outputs beside it.

1. **M cell 75, the record's notes and the `proposed` reason:** the main values, the seed values and the "three partial, two reproduced" count are not those printed. "Neither reading passes" is false here.
2. **RS cell 10:**
   - It is headed "partially reproduced (proposed)" above a table whose main row says reproduced.
   - It says neither tolerance changes the main outcome. Stopping at 1e-4 does change it, to partial (0.0525 and 0.0502).
   - It says the most likely solution and the mean of six pass under (b). Both fail.
   - It says the starts move 18 people by more than 0.1 dB. The output says 20.
3. **Tolerance:** the text gives at most 0.11 dB (RS cell 10) or 0.12 dB (record) for stopping at 1e-4. The output gives 0.159 dB (RS cell 7).
4. **1 s markers:** the text says four of five starts are partial. All five are.
5. **M cell 192:** it gives (b) p 0.041 to 0.058 over the five starts. The output gives 0.0458 to 0.0592.
6. **RS cell 13:** the ranges do not match RS cell 12. The output gives t 5.87 to 6.14, a lowest interaction p of 0.63, and rho −0.070 to −0.096. The conclusion there still holds.
7. **`methods_unavailable` finding:** it says the test passes with the two other blink rules "and not with the main rule". In these outputs it passes with all three.
8. **README and M cell 192:** the note that a change is proposed should be removed if the change is dropped. The warning that the result lies at p = 0.05 should stay.

## What would change my view

A rule for combining solutions, fixed before a run and giving the same outcome on different machines, would justify a change. Neither summary tried so far does this: the most likely solution and the mean of six both switched outcome between the author's run and this one.

Until then the record should say:
- The outcome is reproduced by the letter of the criterion.
- It is not robust to the component solution.
- It is partial with the authors' apparent count of seconds.
- It is not supported by the authors' own realigned values.
