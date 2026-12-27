I wrote `claims/collomb-clerc-2023.yaml`. It passes the schema and the quote checker with 0 problems, but **the supplement is missing, and I went ahead without it**.

## Decision for you
- **What's missing:** Table S1 and Figures S1 to S6 are cited but not under `paper/`. I tried to download them from Springer (503 error) and Europe PMC (no archive), without success.
- **Why I didn't stop:** the numbers and tests behind Figures 1 to 4, and the full Methods, are all in the main text. Earlier claims files in the registry did the same and said so.
- **What it affects:** four claims rest only on main-text sentences, and their tests are not known:
  - `figs2-s3-no-nucleus-side`
  - `figs4-cortex-similar`
  - `figs5-outcome-against-neutral`
  - `figs6-seven-of-eight`
- **If you read the stop rule strictly:** discard the file until the supplement is supplied. Either way, `figs2-s3-no-nucleus-side` should not be judged without it, because a claim of absence is judged on the paper's own test.

## Text read
- I read the version of record (PMC10582006): main text, legends and Methods. No PDF was supplied, so I saw no figures.
- The supplied text drops the equations, so I took equations 1 to 14 from the Europe PMC XML.
- The paper links no code; it is available from the authors on request.
- I opened no dataset file, but I did see the file names and sizes in the registry's listing.

## Counts
There are 27 claims: 27 have quotes, 18 have statistics (25 entries), 27 have criteria and 16 have expected values.

## Details left open, with the readings named
- **Q-value in the regression:** the chosen option's value (better supported), or the sum of both options.
- **Sign of punishment regressors:** signed (-1 or 0), or magnitude (a loss counted as +1). This decides the sign of every punishment result.
- **LFO series:** mean multitaper power over 4 to 12 Hz, or the band-passed envelope.
- **Z-scoring:** across all of a patient's trials, or within each condition.
- **Time step:** not given, so the summed t-values are recorded but not matched.
- **Time-frequency maps:** conditions pooled or separate, and clusters formed over time and frequency or over time only.
- **Single claims:**
  - how reaction times are averaged
  - which trials count as the "last four"
  - the window for the missing punishment-expectation effect after the outcome
  - the model-evidence approximation
  - the tests behind Figures S2, S3, S5 and S6
- **Standard or assumed choices:** the AIC formula and the baseline for choice-locked epochs.

## Inconsistencies in the paper
- **AIC:** the text says the Q-learning model has the lower AIC, but prints 732 for it against 642 for random. I read the labels as swapped.
- **Reward-expectation window before the choice:** printed as "−2.03 to 1.32 s", possibly missing a minus sign. Both readings are named.
- **Equation 12:** prints R + Q where the text describes a difference; I used R − Q.
- **Reward accuracy:** printed as "65 ± 0.04", read as 0.65.
- **Discussion:** one sentence reverses the signs given in the Results; I followed the Results.

## Data not located
The cortical comparison (`figs4-cortex-similar`) uses the data of the paper's reference 13. The paper gives no archive for it, so the claim is marked `elsewhere` with that noted.
