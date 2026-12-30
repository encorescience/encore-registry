## 1. Outcomes

**The conclusions were not written from the run in this notebook.** The pupil-only and behavioural numbers match the outputs. Almost every EEG conclusion quotes numbers from another run, and two outcomes change as a result.

The claims file and the record both hold the same 75 claims. The record has 52 reproduced (R), 18 partially reproduced (PR) and 5 not reproduced (NR). The printed main analysis gives **50 R, 20 PR and 5 NR**.

**I disagree with two outcomes:**

| Claim | Recorded | Printed main analysis | Why |
|---|---|---|---|
| fig3a-cnv-rt-correlation | R | **PR** under both readings (cell 60) | 14 channels are significant and 7 are left frontocentral, which is half and not "most". Under reading (b), seeds give PR, R, PR, R, PR. |
| fig11a-adjustment-increases-cnv-rt-correlation | R | **PR** (cell 192) | No channel is significant; the largest is CP6, p = 0.053. Seeds give PR, R, R, PR, R. |

**I agree with the other 73 outcomes.** Those that depend on a reading are correctly judged on the reading the record names: errors-total-low, fig2d, fig2f and fig7s1-cnv.

**Assumptions (26 outcomes with `assumed: true`):**
- They are stated and reasonable, with the exceptions below. The Methods text supports removing all nonbrain components (A2) and using correct go trials (B1). The 200 uV limit is openly called an assumption.
- **fig3a:** its recorded outcome rests on region reading (b), but the deviations do not list that reading as an assumption. It also needs `seed_sensitive`.
- **fig10b-pd-coefficients-no-group-difference** and **fig11a-adjusted-cnv-rt-more-electrodes:** every printed variant is R (cells 186, 189), so nothing printed supports the flag.
- **fig12c-single-models-no-difference:** one variant is PR (A1, no epoch left out, p = 0.050, cell 222). By the record's own practice it should be flagged.

## 2. Sentences the outputs do not support

The record's notes repeat the conclusions word for word, apart from added questions to the authors, so each item applies to both.

**The cause**
- Cell 14 says the component step "can differ in the last digits between runs or machines", shifting values "by a small amount". The gap is larger than that: FCz exponent t = 8.34 in the text against 8.06 printed. It changes two outcomes.
- The `agingcue.py` docstring lists the ICA among "Standard choices that cannot change a result". That is not supported either.
- Several printed values equal those in my round-1 report (exponent 8.06, offset 6.53, 55 of 59 channels). The text therefore comes from a run with a different decomposition.

**Statements that are wrong in substance**

| Cell | Quoted text | Printed |
|---|---|---|
| 61 | "Of 13 significant channels (… FT7 … FC4 …) 7 are left frontocentral under reading (b), a narrow majority"; "each reading gives the same outcome" | 14 channels, 7 of them, no majority; seeds disagree under (b), with 12 to 15 channels |
| 61 | 100 uV: "0.089 with A2", "28 channels" | 0.084, 27 |
| 193 | "one channel, C6, is significantly so (t = 3.18, corrected p = 0.048)"; "one seed gives partially reproduced" | None significant; CP6, t = 3.12, p = 0.053; two of five seeds give PR |
| 193 | A1: "six or seven channels", F4 p = 0.008, C1 p = 0.044 | 8, 7 and 9 channels; 0.015 and 0.024 |
| 55 | "all 59 channels differ (58 under the other four seeds)" | 58 under every seed |
| 88 | "at POz, PO4 and Oz and in no other channel"; under (a) "partially reproduced"; "One of the other four seeds adds CB1" | O1 is also significant (p = 0.048), so (a) is R. Two seeds lose O1 and give PR under (a) |
| 94 | "52 of 59 channels"; seeds "52 to 53" | 55; 54 to 55 |
| 118 | "not reproduced in two variants", one being A2 with 100 uV because C5 in the young has p = 0.056 | C5 p = 0.045. Both 100 uV variants are PR under (a) and NR under (b). Only A1 with no epoch left out is NR under both |
| 121 | Channels include P2 and PO5 | Six channels, without P2 and PO5 |
| 160 | "In 5 of the 24 combinations, 4 of them with … B2" | 8, 6 of them B2 |
| 163 | Both significant with B2 under A1 "or when the EEG limit is 100 uV, in 8 of the 24" | 6 of 24, A1 only; A2 with 100 uV has p = 0.051 and 0.056 |
| 187 | "smallest p = 0.15, alpha power"; one combination has p = 0.049 | 0.325; all 24 are R (lowest alpha p = 0.054) |
| 190 | "48 channels … against 13"; F2 "among the new ones"; seeds "47 to 48"; "one exception under reading (a)" | 49 against 12; F2 was already significant; 49 under every seed; no exception |
| 208 | "(5, 46 and 38)"; PO5, P4, "frontocentral in the third (FC6 …)"; seeds "3 to 5" | 2, 45 and 36; Oz, O2 and C6 (central); 2 under every seed |
| 223 | "All variants agree" | One variant is PR |

**Outcome unaffected, but the EEG numbers are not those printed**

| Cell | Text | Printed |
|---|---|---|
| 43 | t = 2.76; 150 uV: 72.4 ± 9.9; 100 uV: 61.8 | 2.79; 72.3 ± 10.1; 61.9 |
| 46, 49 | FCz -7.32 and -8.31 uV | -7.38 and -8.36 |
| 52 | TP7 t = 3.48, CP5 t = 3.35 | 3.53, 3.38 |
| 58 | P4 t = 7.07, margin 0.25 | 7.16, 0.21 |
| 64 | \|t\| = 2.43, p = 0.17 | 2.60, p = 0.115 |
| 67 | Young -4.46 to -3.59 uV | -4.51 to -3.66 |
| 82, 85 | t = 8.34, 6.79 | 8.06, 6.53 |
| 91 | C6 t = -6.76 | -6.84 |
| 97 | Young r = 0.64 and 0.48 | 0.57 and 0.43 |
| 115 | Older exponent r = 0.42, p = 0.009 | 0.39, p = 0.015 |
| 124 | Smallest p = 0.47 (young) | 0.49 |
| 130 | Young fit r = 0.58, "at most 0.001" | 0.55, p = 0.0016 |
| 136 | F = 69.6, 46.0, 23.4; simple RT residuals 27.7 | 65.0, 42.6, 23.7; 26.3 |
| 139 | Slow power 0.85 uV, p = 0.026 | 0.80 uV, p = 0.037 |
| 142 | Offset p 0.133 to 0.144 over seeds | 0.109 to 0.117 |
| 154 | Young -6.56 and -14.59 uV | -6.98 and -14.49 |
| 157 | EEG 68.3 and 66.0% | 68.2 and 65.9 |
| 166, 169 | 0.0074, p = 0.220; group t = 4.35 | 0.0078, p = 0.203; 4.54 |
| 172, 175 | Cosine -29.2, sine -70.8; run p = 0.862, alpha p = 0.200 | -29.4, -71.0; 0.735, 0.158 |
| 178 | Run t = 2.12, p = 0.038 | 2.29, p = 0.025 |
| 181, 184 | Sine t = -49.4; alpha p = 0.19 | -48.98; 0.081 |
| 202 | t = 5.10; A1 p = 0.098 | 5.00; 0.092 |
| 211 | Interaction F = 4.01, p = 0.020; other variants p = 0.059 to 0.137 | 3.40, p = 0.036 (Greenhouse-Geisser 0.05); 0.051 to 0.134 |
| 214 | p = 0.967, 0.854, 0.526 | 0.948, 0.982, 0.63 |
| 217 | CNV only 2.29 and 3.27%; both 3.96 and 5.63% | 2.31 and 3.28; 3.98 and 5.64 |
| 220 | F = 30.5; adjusted 1.76 against 1.26%, p = 0.12 | 30.15; 1.78 against 1.27, p = 0.11 |
| 223 | p = 0.101; F = 1.07 | 0.099; 1.03 |
| 226 | F = 3.81, p = 0.055; other variants 0.022, 0.034, 0.041, 0.154 | 3.71, p = 0.058; 0.021, 0.033, 0.042, 0.158 |
| 229 | FT7 p = 0.79, T7 p = 0.50 | 0.87, 0.56 |
| 232 | Cosine p = 0.66 | 0.59 |

The table gives examples per cell. Every EEG value, and the `measured` fields taken from them, should be regenerated.

**Data check (cell 11, against cells 8 and 9)**
- With A1 it says "2 against 2.5, p = 0.043". The printed medians are 2 and 3, p = 0.028.
- It gives 47% and 66% of variance for A2 (p = 0.13). Printed values are 46.3% and 64.4% (p = 0.121).
- It gives 33% for A1 in the young; 33.6% is printed.
- It gives the A2 component test as p = 0.025; 0.0275 is printed.
- It says the auditory response comes at "120 to 130 ms". Both groups print 120 ms.

**Summary (cell 258)**
- "52 are reproduced, 18 partially reproduced" should be 50 and 20.
- The rows for fig3a and fig11a-adjustment-increases are wrong.
- "(p = 0.055)" should be 0.058.
- The remaining Summary sentences are supported.

**README**
- It has the same wrong count and the same two wrong rows.
- "It takes about 13 minutes" conflicts with the printed 24.1 minutes for reading and analysis alone (cell 2).

**Attempt record**
- My round-1 reasons are stated in my own words. All 75 match my report, with section B and C points added faithfully.
- **Two responses are false for this run:**
  - fig3a: "all five seeds give the same outcome under each reading".
  - fig11a-adjustment-increases: "one channel, C6, is significantly more positive".
- The fig12c-explained-variance response quotes p = 0.055; 0.058 is printed.
- For fig11a-adjustment-increases and fig12c-explained-variance, `agrees: true` refers to round-1 outcomes that have since changed. It should not be read as agreement with the current ones.
- **Finding 7** omits fig11a-adjustment-increases, which is PR in all three A2 variants and R in all three A1 variants. It also omits fig3a.
- **Finding 8** wrongly lists fig11a-adjustment-increases, which does not change with rejection. It omits fig12a (A2, no epoch left out) and fig8-cnv-adjusted-other-channels (A1, 100 uV).
- **Finding 14** quotes 1.76 against 1.26%, p = 0.12. Printed values are 1.78 against 1.27%, p = 0.11.

**Claims file:** every quote is in the paper's text, and I found no misreading that changes a test.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 EEG rejection limit | Resolved: a 100 uV variant and a table of limits were added |
| B2 artefact window | Resolved: now -0.2 to 6 s, and stated |
| B3 blink correction | Resolved: `stublinks.m` was ported and a second rule run; the lower fit quality does not come from this step |
| B4 A2 against A1 | Resolved in the conclusions; finding 7 is incomplete |
| B5 joint model | Resolved |
| B6 permutation limits | **Not resolved.** fig3a and fig11a-adjustment-increases both change with the seed. fig5b-alpha reading (a) does too, but its outcome holds |
| B7 repeated passive run | Resolved (cell 257, finding 15) |
| B8 span of pupil runs | Resolved |
| B9 zero p-values | Resolved |
| B10 claims file | No action was needed |
| C, component selection | Partly resolved: classes and variance are given, but no scalp maps |
| C, pupil timing | Resolved (cell 10) |
| C, "chosen before any outcome was seen" | Resolved: the sentence was removed |

**What remains that bears on a conclusion:**
1. Regenerate all EEG text, `measured` values, the Summary, the README and the affected findings from the run that is delivered.
2. Change fig3a and fig11a-adjustment-increases to partially reproduced and mark both `seed_sensitive`, or make the ICA repeatable and re-execute.
3. State that differences between ICA runs can change outcomes near a limit, and correct cell 14 and the docstring.
4. Correct the variant counts and exceptions in cells 118, 160, 163, 187, 190 and 223, and the two false responses.

## 4. Critical findings

No finding is rated `critical`. The six dataset findings with a printed cell or a rating (1 to 6) and finding 15 are all `minor`; the findings about the paper carry no rating. None gives `versions` or `fixed_in`.

I would not raise any of them to `critical`. The named cells show what findings 1 to 5 and 15 state (cells 247, 249, 251, 253, 255 and 257), with two small gaps:
- **Finding 5:** the "about 5%" is printed in cell 6. Its own cell gives a median of 3.5% per participant, and "blink edges" are not shown.
- **Finding 6:** it names no cell, so the outputs cannot confirm it.
