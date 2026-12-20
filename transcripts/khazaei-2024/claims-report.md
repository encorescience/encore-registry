I wrote `claims/khazaei-2024.yaml` with 14 claims. The checker passes every quote, but it reports one problem: it can't find participant 4's p-value 0.00039597 (`hpi-1back-music`, Table 2) in the text. The table prints it as `3.9597e-04`, a form the checker doesn't recognise, and I confirmed it by reading the table. Nothing was committed.

**Text read:** the published version, open access, from Europe PMC (PMC11220373). That includes the main text, Methods, Tables 1 and 2, the figure legends, and the supplement (Data_Sheet_1.pdf, read as text: the decoder equations, the per-participant correlation summary and the Supplementary Discussion). The paper links no code; its data statement only says the data "will be made available by the authors".

**Claims:**
- 14 claims, all with quotes, none inferred.
- 6 claims carry statistics: 40 p-values from Tables 1 and 2, each recorded as a two-sided sign test on 176 trial pairs.
- All 14 have criteria.
- No `expected` values. The paper reports no effect sizes, so the claims are judged on p < 0.01 and on which condition or region comes out highest.
- What they cover:
  - **Arousal index:** the music effect for all participants, the absence of a task-difficulty effect in the calming session, the exciting-session exceptions (participants 3 and 4), the medians lying outside the other session's boxes, and lower arousal with exciting music for participants 4 and 5.
  - **Performance index:** 1-back above 3-back, 3-back higher with exciting music, the 1-back music effect, and the "except participant 2" result.
  - **HbO and performance correlation:** highest in 3-back blocks, the region named for each participant, and the left-hemisphere and prefrontal trends.
  - **HbT energy** peaking in the exciting session for all but participant 3.
  - **Two supplement trends:** an inverted U across 1-back trials with a minimum at the third 3-back trial, and an earlier performance drop with calming music.

**Details the paper leaves open, with the readings named:**
- **Which test:** the Methods say sign test, the table captions say signrank. The table's smallest value, 9.8706e-40, is exactly the sign test's normal-approximation p-value for 176 pairs that all go one way. The signed-rank test can't go below about 1.2e-30 with 176 pairs, so the sign test is expected to match.
- **How the 176 trials are paired:** in order of occurrence, or by block and position in the block.
- **Arousal events and time step:** the events could come from deconvolving the skin conductance or from detecting response peaks. The decoder's time step is not given; I use 0.25 s as a standard choice and mark it as an assumption.
- **The median used as threshold for both indices:** taken over the whole experiment or within each session.
- **Performance decoder span:** one decoder over all 704 trials or one per session. Missed responses are counted as incorrect (an assumption).
- **fNIRS settings:** nirsLAB's band-pass cut-offs and Beer-Lambert parameters are not given (defaults assumed).
- **Matching HbO to performance:** the HbO epoch could be averaged per trial into 22 points, or performance could be held constant over each trial and correlated with the HbO samples.
- **HbT "energy":** read as the squared smoothed signal, with or without removing each channel's mean.
- **Measure for the supplement trends:** the paper judges these by eye, so I set one and said so.

**Missing for claims:**
- **Figure 4B channel map:** the HbO claims need which four channels surround each of the 16 regions, and that map is drawn only in Figure 4B. No PDF of the main text was supplied, so the author has to read it from the published figure.
- **Correlation values:** the r values printed in Figure 7 and Figures S1 to S5 were not read, because the supplement's PDF pages couldn't be rendered here (pdftoppm is missing). No claim depends on those values.
