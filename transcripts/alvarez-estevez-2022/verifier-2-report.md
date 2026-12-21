**Verifier report, round 2: alvarez-estevez-2022-01**

The counts below come from the claims file and the attempt record. The claims file has 21 claims, and the attempt record has 21 outcomes: 10 reproduced, 2 partially reproduced, 2 not reproduced and 7 blocked (data_missing). My round-1 header said "7 reproduced". That was my counting error; my own round-1 table lists 10 reproduced claims.

**1. Outcomes**

I agree with all 21 stated outcomes.

- **table1-sample, the kappa claims, icc-leg-movement-indices, icc-arousal-index: agree.**
  - The printed values in cells 20, 25, 28, 31, 34, 37, 40, 43, 52 and 58 support them.
- **The 7 time claims: agree.** Blocked, data_missing (cells 15 and 16, and my own round-1 check of the archive).
- **icc-trend and icc-sleep-indices: agree with not_reproduced.**
  - These two changed from partially reproduced to not reproduced, which matches my round 1.
  - icc-trend: the criterion allows "partial" only when the ranking holds. Under WASO readings (a) and (b) it fails: the three highest ICCs are AI, SE and AHI (cell 61).
  - icc-sleep-indices: the criterion allows "partial" only when all six ICCs hold. The WASO ICCs are 0.914 to 0.920, outside the printed 0.98 to 1.00 (cell 49).
- **icc-respiratory-indices: agree with partially reproduced.**
  - Under reading (b), all six computable ICCs and three tests match (cell 55), and ODI cannot be computed.
- **table4-index-distributions: agree with partially reproduced.** 16 of 20 medians are within tolerance (cell 64), and the criterion gives partial for 12 to 17.

Assumptions behind outcomes (`assumed: true`):

- **kappa-apneas-hypopneas: stated and reasonable.** Central hypopneas are counted as hypopneas.
  - This is consistent with AASM 2012 scoring, and it gives the paper's hypopnea D to four decimals (−0.9570 against −0.9569).
  - The outcome does depend on it. Without central hypopneas, D (a) is −0.699, outside tolerance, which gives partial (cell 37).
- **icc-respiratory-indices: stated and reasonable.** Events are counted only during sleep (reading b).
  - The outcome does not actually depend on it. Under reading (a) the ICCs still hold and only AI's test differs (p = 0.083, cell 55). Together with the untestable ODI, the criterion again gives partial.
  - The deviation text "give different outcomes for AI" is true of the AI test, not of the claim's outcome.

**2. Sentences the printed numbers do not support**

- **PLMI variant, cell 53, repeated in the record's icc-leg-movement-indices notes and its round-1 response.** The text says "medians 15.37 and 19.77 (the second outside tolerance)". Both are outside: the manual median 15.37 is 1.46 above 13.91, and the tolerance is 1.391. This is a variant only, so the outcome is unaffected.
- **Cell 38, and the record's kappa-apneas-hypopneas notes.** The text says "Recording SN4 has one apnea over all 12 manual scorings and none semi-automatic, so 55 manual and 76 semi-automatic pair kappas are undefined". Cell 37 shows the 76 semi-automatic undefined kappas are 66 from SN4 and 10 from SN2.
- **Summary, cell 67.** "the ICC test … whose p-values agree with the paper's to two or three decimals" is not true under the main readings:
  - AHI: 0.169 against 0.1901
  - HI: 0.102 against 0.1160
  - ArI: 0.207 (a) or 0.193 (b) against 0.2290
  - WASO under the claims file's readings: 0.39 against 0.0481 (cells 46 and 55)
- **Summary, cell 67.** The .txt onsets are "rounded to 0.01 s". After 10000 s they are rounded to 0.1 s; cell 7 shows differences up to 0.050 s. The record's deviation states this correctly.
- **README.** "the ICCs and p-values of Table 4 for SE, SOL, LMI, PLMI, AHI, AI, HI and ArI within a few thousandths too" does not hold:
  - HI manual ICC: 0.5790 against 0.6010 under the main reading.
  - p-values for AHI, HI and ArI: off by 0.014 to 0.036 (cell 46).
- **Record finding 11.** It says reading (a) of Cohen's D reproduces "every row of Table 3 to three or four decimals". Three rows differ in the second decimal (cells 28 and 31):
  - leg movements: −2.0355 against −2.0223
  - wake: −1.7257 against −1.7121
  - sleep: −1.6803 against −1.6704

The numbers support every other "**Result:**" sentence, the rest of the Summary, the README and the record's notes. The counts I checked:

- 24 and 3 off-leg leg movements (cell 17)
- "1 to 6.5 more minutes of sleep" (cell 13)
- edge-epoch p-values 0.0504, 0.0512 and 0.0498 (cell 49)
- "SOL + WASO (a) within half a minute" of TIB − TST, largest difference 0.4 min (cell 49)
- 51350 LMs, 9946 bilateral, 442 too long; 14356 short-interval CLMs; 28538 and 33959 PLMs (cell 52)
- the per-recording ranges (cells 25, 28, 40)

The record's `verifications` entry states my round-1 reasons accurately and in my own words. Problems 1 to 8 and my section C items are attached to the right claims.

**3. Round-1 points**

Resolved:

- **Problem 2 (WASO test sensitive to edge epochs):** now disclosed in cell 50 and the notes.
- **Problem 3 (AI significance depends on the event reading):** stated in the notes. As noted in section 1, the outcome holds under either reading.
- **Problem 4 (central hypopneas):** the inconsistency is now stated in cells 38 and 45, and finding 9 asks the authors.
- **Problem 5 (interval widening):** now half a unit of the printed digit.
- **Problem 6 (single-leg kappas):** 0 such pairs in every context (cells 28 and 31).
- **Problem 7 (epoch alignment):** epoch onsets are asserted equal, and leaving out the '?' epochs gives 0.7568 and 0.8004 (cell 25).
- **Problem 8 (cell 0 marked icc-trend as fully tested):** corrected.
- **C, WASM2016 short intervals:** the counts under both conventions are printed (cell 52). I cannot check the Ferri et al. 2016 quotation, as the source is not among my materials.

Remaining, and bearing on a conclusion:

- **Problem 1 (WASO definition).** The claims file is unchanged. Cell 49 now shows per recording that TIB − TST equals SOL + WASO (a) to within 0.4 min. It reproduces the paper's medians (86.26 and 79.26 against 86.20 and 79.18) and its ICCs. This strengthens my view that the claims file's two WASO readings misread the paper.
  - It decides the outcomes of icc-sleep-indices, icc-trend and table4-index-distributions.
  - Even under TIB − TST, ODI caps icc-trend at partial, and the WASO test sits at p ≈ 0.05.
  - The reader's answer and the repeated question (`questions/alvarez-estevez-2022.yaml`) are still not among my materials.

**4. Critical findings**

No finding in the attempt record is rated `critical`.

- The three `major` findings (1 no scoring times, 2 no desaturations, 3 different pre-filled arousal hypnograms) are shown in cells 16, 15 and 13.
- Finding 3 is not critical: a comparison of the files shows it, and its effect on the ArI ICC is below 0.002 (cell 58).
