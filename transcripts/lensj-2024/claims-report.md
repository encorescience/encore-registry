I wrote `claims/lensj-2024.yaml` with 53 claims, and the quote and schema checker reports 0 problems. I have not committed or pushed.

**Text read**
- The supplied file is labelled a preprint, but it is the published version: Science Advances 11, eadu9800, 30 May 2025. It has the main text, the Methods and the supplement (figs. S1 to S8).
- The bioRxiv text was not supplied, so I don't know how the two versions differ.
- I opened nine PDF pages to read figures.

**Counts**

| Item | Claims |
|---|---|
| Quote | 52 (the other, Figure 1D, is marked `inferred`) |
| Statistics | 21 (42 values) |
| Criterion | 53 |
| Expected numbers | 3 |

**Open details and the readings named**
- **Performance (d'):** the Methods call it a "ratio", while Figure 1C fits a difference. Rates of 0 or 1 and Pavlovian trials are also open.
- **"Above 90% correct":** three definitions, each on session 10 or at the best session.
- **Mixed model:** no family or random effects are given. I read it as Gaussian with a random intercept per mouse, and session as categorical or numeric.
- **Learning phase:** the paper does not say which control mice have sessions 5 and 6 and which have 7 and 8. The readings are the larger gain, or all six assignments.
- **Cue preference:** the "highest" response is the largest change or the smallest p-value.
- **Reactivations:** which frames count as cue, the span for the 3 SD threshold, how frames become events, and the time a rate is divided by.
- **Ripples and spindles:** "between 2 and 5 SDs" is either start/end and peak thresholds (as in buzcode) or a range for the peak.
- **LFP measures:** sampling rate, power normalization, ripple and spindle times, and the cross-correlation baseline.
- **Sample units:** often not given (Figures 1E, 4C, 4E, 5E, 5F and fig. S8A).
- **Correlations (Figure 5E, 5F):** all trials or the first 50, and all cells or responsive cells only.

**Missing from the paper**
- **Analysis code:** the authors' own code is deposited only inside the EBRAINS dataset, so I did not read it. It may settle several of the open details. I did read buzcode's ripple detector.
- **Tests:** none is named for many "no difference" claims, including figs. S1D to S1H, Figure 2C and 2D, and most of fig. S8. The criteria say which test was taken and why.
- **Measures:** Figure 3F was "not quantified". The measure there, and the bound for "often improved" (fig. S1C), are mine and marked as assumptions.
- **Inconsistencies:** the file records these:
  - Supplement panel letters cited in the text do not match the figures.
  - Figure 3C asterisks do not fit its P values.
  - The LFP limit is printed as "1000 V".
  - Text and legend disagree on a group effect in fig. S8D.

**For your attention**
- **Dataset file names seen:** looking up the dataset description in `targets/ebrains.json` also printed some of its file names and sizes. I opened no data files, and no claim uses those names. The file's opening comment says so.
- **Cleanup blocked:** deleting my temporary files needed an approval this run could not get. Page images, a small script and a PyMuPDF install remain in `/tmp/claude-1001`, outside the repository.
