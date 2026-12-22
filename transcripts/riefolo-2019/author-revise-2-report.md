The round 2 report is fully answered. The verifier agreed with all 40 outcomes, so none changed and nothing is under `proposed`. The entry was re-run from a clean environment: both notebooks pass, the checks give 0 errors, and the conclusions match the new outputs. Nothing is committed.

**A correction beyond the report**
- **What was wrong:** the verifier couldn't check my statement that the receptor's hydrogens landed differently on every run. Testing it showed that my claim that iperoxo "does not redock in either model" was too strong. The verifier had cited that claim as part of its reason for agreeing with the two docking blocks.
- **What the new control shows:** the result depends on where the added hydrogens and missing side-chain atoms are placed. In `m-85/t80/m-85`, iperoxo returns to within 2 Å in all runs under 3 of 5 other placements. In `m-30/t80/m-85` it does so under none.
- **Effect on outcomes:** both docking claims stay blocked, because the paper still does not give the rotamers.

**Added or corrected**
- **`fig3a-ipx-light-no-effect`:** I added the bar's colour, its early end and the match with the Fig. S4.1A times. The slow rise in the published figure is also given, about 0.05 by eye.
- **`fig3bc-blue-restores`:** the text now says the 30 pM signal was already recovering under UV, with minute-by-minute values.
- **`fig3c-diverse-time-courses`:** the step type now rests on cell18 alone, which is a step under 460 nm in all 36 threshold sets. The cell33 label is called doubtful.
- **`figs5-1-docking-pose`:** the two cis runs with the iperoxo end in the site are reported. The alternative atom match the verifier raised is printed and changes no assignment.
- **Data descriptor:** its full validation section is printed. It supports four of the five control notes; the 3 pM note was wrong and is corrected.
- **Finding 1:** it stays `critical`, as the verifier agreed. It now mentions the 20 empty frames and says what is inferred. Findings 2, 4 and 10 are also reworded.

**Not done**
- PAI was docked under one placement only, one where the iperoxo control fails. Docking it under the others is a new analysis, so it is left for a later attempt.
- The step rule in `classify` is unchanged; the doubtful cell33 label is disclosed instead.
- There is no question for a reader, since the verifier found no misreading in the claims file.
