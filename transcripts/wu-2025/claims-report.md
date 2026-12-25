I stopped before writing any claims: the paper's SI Appendix is missing, and the results rest on it. `claims/wu-2025.yaml` does not exist and I changed nothing in the repository.

**Text read**
- `paper/10.1073-pnas.2410768122.txt` is the only file under `paper/`. It is the version of record (PMC11912477, flattened JATS XML), read in full.
- It has the main text, figure legends and a two-paragraph "Summary Methods".
- There is no PDF, and the supplement appears only as the label "Appendix 01 (PDF)".

**What is missing**

1. **SI Appendix (PDF), the blocking item.** The Summary Methods send the reader there for the behavioral acquisition, the edge-tile stimuli, and model architecture, training and testing. The main text cites it for:
   - **Response measure:** the full definition of the fly response (half the clockwise turning minus half the counterclockwise turning). The main text says turning is averaged over the presentation period, but gives no further processing details, such as any baseline or fly exclusions.
   - **Stimuli:** how the edge-tile stimuli are made, the definitions of the symmetry operators, and the phase shifts used to check them. The main text describes only some features of a few patterns, such as S2, S14 and S20, and does not define all 24.
   - **Figs. S1 to S4:** other sawtooth versions, further stimuli that break the symmetry, per-stimulus mean responses, and the full ranking of symmetry metrics. Main Fig. 5 shows only the five strongest and five weakest stimuli.
   - **Figs. S5 and S6, Appendices 1 and 2:** model performance, parameter dependence and the analytical results.
2. **Main article PDF or figures.** The text has only the legends. The symmetry table (Fig. 3), the net edge counts, the per-panel significance marks in Figs. 1, 4 and 5, and the fitted weights in Fig. 5 cannot be read from it.
3. **Movie S1.** It shows the 24 edge-tile stimuli. It would help, but the SI Appendix matters more.

The paper's availability statement names no analysis code. It lists only the behavioral data in DANDI:001063, so code cannot fill these gaps.

**Counts:** 0 claims, 0 quotes, 0 statistics and 0 criteria. I did not run the quote checker because there is no claims file. I name no open details or readings, since the SI Appendix may settle them.

**To proceed:** put the SI Appendix, as text or PDF, and the main article PDF under `paper/`, then rerun the `claims` role.

I did not look at the dataset's data or files.
