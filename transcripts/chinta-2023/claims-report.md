`claims/chinta-2023.yaml` is written, with 38 claims. Every quote was found in the text and the schema check passes. The checker still exits non-zero on four p-values (0.9, 0.13, 3e-6, 1.2e-6). They are printed only inside Supplementary Figs. 1c, 4e and 4f; I read them by eye from the PDF, and the sources say so.

**Text read**
- I read the version of record (PubMed Central, PMC10542789), including the Methods, Supplementary Figs. 1 to 8, the peer review file, the movie descriptions and the Reporting Summary.
- The paper links no analysis code; it is available on request. I read the Neural Decoding Toolbox it names (commit `bcc081ca`) for decoder defaults; the paper does not give the version used.
- From the archive I read the title, description and version page. That page also shows a summary (14 files, 14 subjects, variable types), which no criterion uses.

**Counts**

| Item | Claims |
|---|---|
| Quote | 37, plus 1 marked `inferred` (Supplementary Fig. 4f) |
| Statistics | 15 (18 tests) |
| Expected values | 9 |
| Criterion | 38 |

**Contradictions in the paper**
- **Fig. 2c:** the Results say the transient response is larger, but the legend gives it the smaller mean (10.4 against 17.7 spikes/s) and prints "p = 526". The size claim has two readings, labels as printed or exchanged. The direction claim follows the Results.
- **Fig. 6a, b:** neuron counts differ between text and legend (76, 30 and 46 against 75, 29 and 34), so they are not judged.

**Details left open, with the readings named**
- **Contact changes:** the paper does not list which movements gained or lost a whisker in each mouse. Dataset labels come first; otherwise only movements to and from the location outside the whisker field are settled.
- **Transient window:** it was marked by eye. The readings are the troughs around the population peak, or 500 ms after movement onset.
- **Responsive neurons:** movements are tested singly or pooled, by ANOVA alone or with the post hoc classes, and the percentage is a mean over mice or a pooled share.
- **Firing rates and preference:** rates are raw or baseline-subtracted, and there are three definitions of the preferred stimulus.
- **Figs. 3 and 4:** open points are baseline window length, how neurons were selected, and touch onset, which has no stated threshold.
- **Habituation:** open points are which contact-gaining movement is used, and which trials the drift test covers.
- **Decoding:** trials are drawn independently or kept simultaneous, accuracy is read from the curve in three ways, and all neurons or only external-selective ones are used.
- **Findings with no reported test:** 13 criteria say so. They borrow the paper's closest test or, for decoding and a few others, use a stated rule of mine. The second reader should check these first.

**Missing**
- The main-paper PDF is not stored, so I did not see main Figs. 1 to 6. The publisher's site returned an error page, and the command for a second source was denied because it included a file deletion.
- The Source Data file is not stored either. It could settle the Fig. 2c labels and the p-values read by eye.
