The claims file for `peyrache-2015` is ready for an attempt. I made five small fixes and left four problems open, all recorded under `checks`.

**Checker result:** `claims/peyrache-2015.yaml: 35 claims, 34 quotes, 33 statistical values, 0 problems`. I got the same line before and after my edits. The paper text is `paper/10.1038-nn.3968.txt`, not `peyrache-2015.txt`.

I also checked every statement, quote, p-value and n against the Results, the figure legends, Supplementary Table 1 and the reporting checklist. They match. I recomputed several numbers from the table and they agree: 242 of 720 and 111 of 357 cells, 50 sessions with 21 recorded in both structures, and a 49% mean of the per-animal fractions. The binomial note in `fig7-adn-pos-connections` is also right: 14 of 20 against one half gives a two-sided p of about 0.12, not 0.014. Every main finding has a claim, and nothing comes from outside the paper apart from the estimator noted below.

**Changes, by claim:**
- **`recording-sample`:** the second way to pass ("or the total matches the table's 50") said nothing about the other three values. It now requires those three within tolerance and the total within 10% of 50.
- **`ensemble-sizes`:** the statement now says the units are HD neurons, as the quote and the criterion do.
- **`adn-pos-peak-rate`:** the lower bound of 2.5 for "almost three times" is now marked as set by the file, not the paper.
- **`fig6a-fast-oscillation`:** the criterion looked for the peak "above 80 Hz", a band the paper never gives for Fig. 6. It is now listed as open (o-e) and set to 80 to 250 Hz, the high-frequency band named in the Fig. 7c legend.
- **`fig5e-adn-predicts-pos`:** the measure used to judge "especially during SWS" is now marked as set by the file.

**Still open:**
- **Optimal linear estimator:** `fig4d-ole-near-bayesian` and `fig4e-ole-covariance` use an estimator the Results refer to the Methods for, but the Methods never define. The form used (Salinas and Abbott) comes from outside the paper, and both criteria say so.
- **Values printed only in figures:** the r values in the Fig. 2a,b insets, the Fig. 4d errors and the Fig. 6c band cannot be read, because there is no article PDF under `paper/`. The thresholds of 0.7 and 0.5 for "strongly" and "robustly similar" are therefore the file's choice.
- **Session count and HD fraction:** the text says 42 sessions while Supplementary Table 1 adds up to 50. The "41% on average" thalamic HD fraction matches neither the pooled fraction (34%) nor the per-animal mean (49%). Both are listed as readings; the paper cannot settle them.
- **Paragraph numbers in sources:** these cannot be checked, because the extracted text has no paragraph breaks. Each source also names its figure panel, so the place can still be found.

Only `claims/peyrache-2015.yaml` was changed. Nothing was committed or pushed.
