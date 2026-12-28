**Checker:** `claims/schoppik-2017.yaml: 32 claims, 32 quotes, 7 statistical values, 0 problems`, both before and after my edits.

**Ready for an attempt: yes.** Statements, quotes, sources, statistics and expected values match the paper, apart from the fixes below. No claim ids changed and nothing was committed.

**Changes, by claim**
- **`fig8d-larger-population-encodes-better`**:
  - The statement said the advantage of larger populations varies with the number of inputs. The paper says performance does, so I corrected it.
  - The time window for the variance explained is not given in the paper, so it is now named as open (`MODEL-WINDOW`, two readings).
  - The coefficient of determination is now defined as the squared linear correlation, because the Results call the measure a correlation.
- **`text-basal-activity-keeps-advantage`**: it credited that window to the Methods, which give one for output strength only. It now follows `MODEL-WINDOW`.
- **Opening comment and `fig7a-activation-eyes-down`**: how a fish's trials become one peak rotation was open but not named. I added `LIGHT-POOL` with two readings.
- **`fig7a-controls-no-response`**: it now says that the paper names no test or flash duration for the siblings. The 100 ms flash is marked as an assumption, with the other durations as variants.
- **`text-panneuronal-smaller`**: the paper does not say which fish are compared, so the Figure 7A fish are added as a second reading.
- **`text-postlesion-up-down-equal`**: I added the missing "not reproduced" outcome.
- **`fig5c-facial-lesion-range`**:
  - The source now notes that the text cites Figure 5C, whose legend names gain only.
  - The criterion notes that the printed p = 0.44 is possible with 5 fish.

**Still open**
- **Facial lesion gain:** p = 0.41 cannot come from an exact signed rank test on 5 fish. The signs of the 38.5% and 31% changes are not stated either.
- **Peak light response:** 45°/s is printed as a velocity, but the Methods and the legend measure a rotation.
- **Model:** the printed time constant (1.5 s) and threshold rule conflict with the Methods' own four-spike example.
- **Figures and movies:** only the text was supplied, so anything shown only in them was not checked.
- **Finding without a claim:** the paper mentions in passing that the somata of the two neuron types are intermingled. I left it out because it has no number or figure.

The first three are covered by readings or notes in the file. All five are recorded in the `checks` entry.
