I wrote `claims/broadway-2018.yaml` with 33 claims, and it is ready for the second reader. All quotes match the text. The checker still exits with 2 "value not found" reports. Both are confidence bounds printed as "−.243" and "−.382", a form it doesn't recognise. I confirmed both in the paper.

**Text read**
- I read the full text as served by PubMed Central (PMC6686845): Method, Results, legends and Tables 1 to 4.
- The paper cites no supplement of its own and links no code or data.
- The figure images and the reference list were not supplied. No claim needed them, because every number used is printed in the text, legends or tables.

**Claims**

| | Count |
|---|---|
| Total | 33 |
| With a quote | 31 |
| Marked `inferred` (numbers found only in tables) | 2 |
| With statistics | 24 |
| With expected values | 13 |
| With a criterion | 33 |

**Details the paper leaves open, with the readings named**
- **Unanswered trials:** they are kept as "not yes", kept as errors, or dropped. The means in Table 1 point to a denominator of 25, so one of the first two, unless there were no omissions.
- **Ospan (working memory span) covariate:** it is raw or z-scored.
    - The paper says z-scored, but its drug effect on the capacity decrement (F = 9.358) fits only raw scores. With z-scores I get about 0.2.
    - The paper also prints F < 1 for what is mathematically the same test. The drug main effect therefore rests on an assumption, and its criterion says so.
- **Rate of false alarms at distractor locations:** the denominator is the actual number of such probes, 13, or 25.
- **d′ when a rate is 0 or 1:** two standard corrections are named.
- **Meng tests comparing correlations:** the open points are mean or median intercorrelation, and N = 20 or 25. The printed Z of −3.224 is closer to N = 25.
- **"Across conditions" in the Figure 2A t tests:** this means six tests, or one per group.

**Printing slips noted in the file**
- r = −.535 is given p = .019 in the Results and .015 in the Figure 5 legend; .015 is correct.
- The two standard errors for the low-span group (.0218 and .406) cannot both be right. I used 10% tolerances there instead.
- "No other effect was significant (p > .802)" cannot include the main effect of Ospan, which is near p = .28.
- The display duration of the visual array is missing from the Method.

**Dataset exposure:** a registry lookup printed a summary of the dataset's file names. I opened none of its files, changed no criterion because of it, and disclosed it in the opening comment.
