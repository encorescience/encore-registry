**Checker:** `claims/crandall-2007.yaml: 23 claims, 23 quotes, 14 statistical values, 0 problems`. I also read the garbled symbols, Table 1 and Figures 1 to 4 and 6 from the PDF.

**The file is ready for an attempt (`ready: true`).** No claim id changed, and nothing was committed. The `checks` entry is in the file.

**Changes, by claim**
- **Opening comment:**
  - It now states one rule for open method details: the outcome is the one all readings give; otherwise it is an assumption or a block.
  - "Under one reading" is removed from the criteria of `fig1`, `implant-day6` (and so `implant-day7`), `table1-pre-and-postmotor-neurons` and `prepostmotor-neurons-auditory`.
  - The movement-noise removal step, which was missing, is added as open point O8.
- **`fig1-activity-outlasts-vocalization`:** the statement now says activity "can begin" early, as the paper does. Averaging over vocalizations is marked as the file's own measure.
- **`near-vocalization-rms`:** the tolerances are now the printed SEs (2.25 and 1.72 uV) in place of 10%. How silence is detected and how the 5 s limit applies are named as open.
- **`implant-day6-comparison`:** Figure 3 shows the printed Bu70 values at 74 days of age, so that is most likely the day used.
- **`fig3de-transition-and-plateau`:**
  - By my reading of the plotted points, the split falls at 78/79 days for duration, the edge of the accepted range, and at 80/81 for rate.
  - The plateau test now needs one definition of rate for Blue-70 and the adults.
- **`fig4a-entropy-variance-falls`:** the late values read from the figure reach about 2.4, not 2.3.
- **`supfig4-similarity-correlation`:** the abstract is now cited for the sign. Either bird may still decide, and the reason is given.
- **`table1-pre-and-postmotor-neurons`:** "singing" is now "vocalizing". The spike filter, spike threshold and noise-overlap rule from the Methods are added.
- **`table1-interneurons-premotor-projection-not`:** it now states that all pre/postmotor neurons are putative interneurons, which no claim stated before.
- **`prepostmotor-neurons-auditory`:** the Figure 6J test results are added. The Methods and the Table 1 legend define "auditory" differently, and this is now noted.
- **`prepostmotor-phasic-all-stimuli`:** the later comparison window is now given (250 to 700 ms).
- **`fig6j` claims (both):** the 250 to 700 ms window from the Results decides, and 250 to 750 ms is a variant.

**Still open**
- The supplement was not supplied, so four claims cannot be checked against their figures.
- The canonical motifs and the correlation cut are not given, and every burst claim rests on them.
- The rates in Figure 2D do not agree with those in the text and Figure 3E, and the paper does not explain why.
- Several thresholds are the reader's own, because the paper gives no measure:
  - the 200 ms floor
  - the split and its 2-day margin
  - the before-80 and after-85-days comparison
  - the entropy variance trend test
- The three spike-width subtypes have no claim, because the paper prints no cutoffs for them.
