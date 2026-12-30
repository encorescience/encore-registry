**Result line:** `claims/stephan-otto-2017.yaml: 30 claims, 26 quotes, 40 statistical values, 0 problems`

It was 42 values with 0 problems before my edits. The two fewer are F tests I moved into a criterion.

**Changes**
- **Header, how readings decide:** an fMRI finding of presence held if any one of up to 48 combinations of open method details gave it. The protocol asks for the outcome all readings give, or else the best supported one as an assumption. The rule now says that, and the (a) readings decide, with (b) of O4 for the lateral occipital complex.
- **Header, encoding run:** it said response times were recorded at encoding. The Methods name only responses and misses there.
- **Eight claims of absence, statements:** "did not differ" and "no more activation" now read "no significant activation", as the paper reports. The claims are:
  - `table1-false-memory-none-over-ww`
  - `table2-imagery-correct-none`
  - `encoding-hallucination-none`
  - `encoding-delusion-none`
  - `table3-recall-ww-none`
  - `table4-imagery-correct-none`
  - `recall-hallucination-none`
  - `recall-delusion-none`
- **`scores-not-associated-with-imagery`:** the criterion said Table 5 calls p = .051 a trend, which it does not. The 0.10 bound is now marked as this file's choice, and the deciding auditory score reading is named.
- **`table5-other-response-times`:** the whole-model F tests do not test the imagery coefficient, so they moved from `statistics` to the criterion.

The remaining statistics, expected values, sources and sample sizes match the paper. Every main finding has a claim, and none comes from outside the paper. No ids changed.

**Still open (recorded under `checks`)**
- The paper does not give the event duration, or how the auditory hallucination score is formed.
- It gives no rule for matching a new map to its named regions. The 8 mm distance and three listed maxima are the file's own.
- 270 volumes take 540 s, but 90 trials at the stated mean spacing take about 601 s.
- The text calls the lateral occipital activation bilateral, but the right cluster has FWE p = 0.107 in Table 1.
- The paper does not say whether low > high was tested in the subgroup comparisons.
- The comparison in `imagery-lower-than-norm` rests on a personal communication, so the paper's own data cannot test it.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
