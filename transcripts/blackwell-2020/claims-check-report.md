**Checker:** `claims/blackwell-2020.yaml: 49 claims, 49 quotes, 60 statistical values, 0 problems`. I ran it before and after the edits.

I compared all 49 claims with the full text. The statements, sources, statistics, expected values and tolerances match the paper. Each main finding has a claim, and none comes from outside this paper. No expected value, statement, quote or claim id was changed.

**Changes**
- **Header, `UNITS`:** it now says the unit selection applies to every claim on the tone recordings. The sparseness, linear fit and best frequency criteria did not name it, but the Methods exclude the other units from the analysis.
- **Header, `ABSENCE`:** it fixed reading (a) of every shared method, while `UNITS` lets the Table 1 counts decide its reading. `UNITS` is now an exception and follows Table 1.
- **`fig3b-archt-tones-no-effect`:** spontaneous rate is now judged at -100 and -20 ms only. At +8 ms the laser starts after the spontaneous window, so that onset is shown only.
- **`fig3s2-ac-example-units`:** the window before the tone was missing. It is now the Methods' 20 ms, and the criterion notes that the legend names no windows.
- **`fig6c-top7-tone-evoked-response`:** it now notes that the paper prints nothing for -20 ms, which is shown only.

**Still open**
- **Code not read:** the paper's code is inside the Dryad record, which readers may not open. It may settle several open readings:
  - the standard deviation used in `UNITS` and `SUBSETS`
  - how the top 7 frequencies are ranked
  - the sparseness details
  - the laser-alone and click windows
  - the STRF (receptive field) settings
- **No PDF:** values drawn only in figures could not be checked.
- **Contradictions in the paper:** the criteria name each of these, but the text does not settle them:
  - the direction of the change in Figure 6C
  - the matched-rate means against Figure 5A
  - the mean change in noise correlation for tones
  - 57 or 85 awake PV-ChR2 units in IC
- **Bounds for "little":** the limits in `fig2d-archt-laser-alone-little-change` and `fig4b-archt-sparseness-little-effect` are inferred from the paper's numbers, not stated by it.

**Ready:** yes. The `checks` entry is recorded with `ready: true`, and nothing was committed or pushed.
