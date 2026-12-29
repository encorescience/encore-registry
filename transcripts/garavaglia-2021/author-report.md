The attempt is complete. Of the 30 claims, 10 are reproduced (3 of them on a stated assumption), 4 are partially reproduced and 16 are blocked. The entry is locked, passes its checks, runs from a clean environment, and is handed over for verification. I committed nothing.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig1a-rr-monotonic | reproduced | exponent 0.123 up to 12 y (p = 3e-39), 0.072 over 12 (p = 0.27, not required) |
| fig1bcd-change-at-12 | partially reproduced | all three indices rise then fall; over 12, only the rMSSD fall is significant (15 people) |
| eq5-rmssd-below-12 | partially reproduced | 36.7 x^0.236, against 18.6 x^0.34 |
| eq6-pnn50-below-12 | reproduced | 0.0374 x^0.82, against 0.037 x^0.78 |
| gender-independent-below-12 | reproduced | p = 0.85 or more; 0.59 or more without those aged 12 |
| fig2-beta-minimum-near-one-year | reproduced, assumed | minimum at 0.81 y |
| fig3b-alpha1-minimum-near-one-year | reproduced, assumed | 1.75 y with two joined lines; a quadratic gives 3.6 y |
| fig3c-alpha2-minimum-near-one-year | reproduced | 0.72 y; 0.89 y with a quadratic |
| fig23-rise-in-old-age | partially reproduced | from 30 y, beta and alpha2 rise; alpha1 p = 0.095 |
| fig3a-alpha0-dispersed | reproduced | sd 0.191, against 0.125 and 0.079 |
| alpha-beta-gender-independent | reproduced | p = 0.42 (beta) and 0.66 (alpha2) |
| high-frequency-alpha-sensitive-to-m | partially reproduced | the change in spread and slope holds for alpha1, not alpha0 |
| alpha2-correlates-best-with-beta | reproduced | R = 0.84, against 0.60 and 0.34 |
| fig4-q-deviates-at-young-ages | reproduced, assumed | 92% of those over 5 y in the band; mean q 1.18 up to 5 y |
| 16 others | blocked, `data_missing` | they need values the paper took from references 2, 33, 34 or 35 |

**Blocked claims:**
- eq3
- rr-law-unchanged
- rr-gender
- both eq4 claims
- eq5 and eq6 above 12
- sdrr-threshold
- table8
- weaker-fits
- the three table9 claims
- fig1-agreement
- fig23-agreement
- shiogai

The new series alone are shown for 13 of these, but they decide nothing. For example, mean RR over all ages is 508 x^0.121, against the paper's 505 x^0.122.

## 2. Dataset, assumptions and questions

**Findings about the data**
- **Critical:** `403.txt` and `404.txt` are the same recording, listed as ages 13 and 5. I left it out of the age analyses; counting it at either age changes no outcome.
- **Major:** nine series have no age or sex, and nine rows of the table have no series.
- **Major:** the archive says the series hold no artifacts, but 85 of 147 contain intervals under 200 ms. Large beat-to-beat jumps also inflate rMSSD in the young, though removing them does not fully close the gap with the paper.
- **Minor:** the deposit has 147 people where the paper has 154, and `008.txt` ends with a stray `@`.

**Assumptions**
- Beta is fitted from 2e-4 to 5e-2 per beat. If the upper limit is chosen per participant, fig2 and fig4 would be partial.
- The alpha1 minimum is located with two joined lines. A quadratic would make that claim partial.
- In the comparison databases, an interval above 3 s counts as a gap. This does not affect the outcome.

**Questions for the paper's authors** (recorded as findings)
- What rule set the frequency range for beta?
- How was the alpha1 minimum located?
- Were intervals filtered before rMSSD, and which 116 people are in that fit?
- Can the literature values and the list of 41 PhysioNet recordings be shared?

I asked no reader questions.

## 3. Protocol points

1. It does not say what to do with values a paper read off other papers' figures. I treated them as not public and blocked those claims.
2. "Count each recording once" does not cover one recording listed under two ages. I left it out and showed both ages as variants.
3. It gives no place for results on blocked claims. I put them in one cell tagged `variant:new-series-only`.
4. It does not say whether series without an age may be used where no age is needed. I used them for the alpha2 and beta correlation, and show the result without them.
5. The PhysioNet page's `pn_dir` advice is dated: wfdb 7.0.0 deprecates it and needs `wfdb[cloud]`. I installed the extra and kept `pn_dir` with the version.
6. The example entry uses bold in its header, against your instruction. I kept bold for the Result openers only.

## 4. Runtime and failures

- The notebook takes about 2 minutes, and no analysis failed in the final run.
- The first record I wrote was invalid YAML. I fixed it and reran everything.
- The thesis (reference 34) returned HTTP 403, so I could not check it for tabulated values.
- Verification has not been done, as instructed.

The files are `entries/garavaglia-2021/`, `attempts/garavaglia-2021-01.yaml` and the handover package in `executed/garavaglia-2021/handover/`.
