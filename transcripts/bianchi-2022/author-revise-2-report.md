No outcomes changed. In round 2 the verifier agreed with all 16, and I found no reason to propose a change.

**What I corrected.** The verifier found four imprecise sentences, and I fixed each one:
- **Resting range (lab2-recordings).** The text said the recorded resting range is "about 1.5 mV wider at each end" than the paper's -74 to -62 mV. It now says 1.5 mV past the low end and 1.8 mV past the high end per recording, and 1.2 mV past each end for the cell means. Fixed in reproduce cell 13 and in the record's notes.
- **qt readings in the model Summary.** The two readings of the undefined `qt` value in `can2.mod` were said to agree "within 0.1 mV". It now says 0.11 mV, which matches the DBL differences (2.45 against 2.56).
- **The 500 ms step setting.** No output showed it before. The ModelDB file list cell in the model notebook now prints line 25 of `fig5_Lab1_main.hoc.hoc` (`stim2.dur=500`), its line 632, which loads `ttt.ses` last, and line 59 of `ttt.ses` (`stim2.dur = 400`). The fig5 deviation now points to that cell.
- **Finding 7 (fig8 concentrations).** It gave only the values at the step's maximum. It now gives the step-end values too: 4.2 to 8.0 mM for Na+ and 10.9 to 14.2 mM for K+.

**Re-run and record.**
- `python tools/entry.py all entries/bianchi-2022` passed: 0 check errors, and both notebooks ran (75 s and 109 s). Every number the conclusions cite is unchanged.
- Round 2 is recorded under `verifications` in `attempts/bianchi-2022-01.yaml`. Each claim has the verifier's reason in its own words and my `response`. The entry check passes afterwards.
- No finding is rated `critical`, so the round has no `findings` list. `reviewed` notes that the verifier would rate none critical and agreed with the ratings of findings 1 to 4.

**What I did not do.**
- **Open points the verifier listed.** These were already in place from round 1, so I added nothing:
  - whether the fig8 expected values belong to cell 170518_4e;
  - the claims file's 500 ms comment;
  - which currents the fig6 range comparison uses.

  The first two are questions in `questions/bianchi-2022.yaml`. The third is finding 9, a question for the authors.
- **Comparison with the paper's Figures 5 and 6.** This run could not render the figures, so it is still not done. It bears on `fig6-cells-differ-dbl-range`.

Nothing is committed, as instructed. The untracked dotfiles, `.idea`, `.vscode` and `scripts` in the working tree come from the environment, not from me.
