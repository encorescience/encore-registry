**Verifier report, round 2: doi:10.1038/s41598-024-63727-z on OpenNeuro ds005048 v1.0.1**

Counted from the claims file and the attempt record, there are 27 claims and 27 outcomes: 18 reproduced, 7 partially reproduced and 2 not reproduced. Bracketed numbers are notebook cell indices, counted from 0.

## 1. Outcomes and assumptions

**I agree with all 27 stated outcomes.** Each matches the printed main reading and the claims file's rule. The outcome and assumption flags also agree across the attempt record, the summary [120] and the README table.

**Outcomes without `assumed` (10).** This is right for all ten. Every claims-file reading that was run gives the same outcome in [18], [21], [24], [27], [37], [40], [46], [55], [69] and [100].

**Outcomes with `assumed: true` (17).** Each assumption is stated under `deviations`, and each is reasonable:

| Assumption | Comment |
|---|---|
| Passband ±0.5 Hz, order 2, one pass | Follows the claims file. The narrower band fits most printed statistics better [117], and the summary says so. |
| Deposited signals, no dipole rejection | Follows the last sentence of O1. See the note below. |
| ES per trial, 20 s segments | Supported by the Methods wording. |
| IC selection, kernel, atlas, network map | Choices of the claims file, stated as such. |
| Trials in Figure 4b, window stamp, AD grouping | Supported by the legend and the figure layout. |
| Slope test | A choice of the claims file, stated. |

**The signals assumption is described too favourably.**
- O1 says the paper's wording favours rejecting sources. It then says to use already preprocessed recordings as deposited.
- Cell [13] says the main settings "are the readings the claims file names as main, favoured or first". For O1 that is not accurate: the favoured reading is (a), rejection.
- With the main filter, moving to `rejected` changes 7 of the 20 phase locking outcomes [117]:
  - Partial to not reproduced: fig2c-only-40hz, fig4b-f2f-separates-ad, fig4b-group-order.
  - Reproduced to partial: fig2c-theta-alpha-peaks, fig2d-er-f2p-correlation, fig2d-er-p2p-correlation, fig4a-stimulus-above-rest-each-trial.

**Claims file.** I found no place where it misreads the paper.

## 2. Sentences against the printed outputs

The attempt record's notes repeat the notebook's conclusions word for word, apart from the added questions to the authors. The numbers in the "Result" conclusions, the summary and the README are supported, with the exceptions below.

**Not supported, or incomplete**

1. **`findings` 6 (units), cell [10].** "sub-02 is several times smaller than the others (median SD 0.77 against 4 to 9 in those shown)". The cell also shows sub-01 at 2.15, so the range shown is 2.15 to 9.42.
2. **`findings` 6, cell [10].** "channels.tsv gives n/a for the units and type of every channel". The cell prints only the units, and only for sub-01. The type column and the other 34 files are not shown.
3. **`findings` 3 (low-pass), cell [11].** "The eeg.json files list only a 1 Hz high-pass and a 50 Hz notch". The cell reads three of the 35 files. The low-pass itself is shown for all 35.
4. **Summary, cell [120].** "It would make the P2P rise, the 40 Hz peak of Figure 2c, the faster P2P sites and the group order reproduced, and F2P highest throughout partial." This omits fig4b-onset-latency, which moves from not reproduced to partial under the same filter ([97], [117]). It is one of only two failures, so it belongs in the list.
5. **fig4b-f2f-separates-ad, cell [109] and its note.** "The readings differ widely" hides the pattern.
   - Under reading (a) with 17 AD, all 20 deposited rows give partial and all 20 `rejected` rows give not reproduced [108].
   - The cleaning therefore decides the outcome, and the filter does not. The note's question to the authors asks about trials and filter but not about the signals.
6. **fig4a-no-cumulative-effect, cell [91] and its note.** "No reading finds a rise" should read "no significant rise". Some F2P slopes are slightly positive after rejection (0.0002 to 0.0004, p ≥ 0.79) [90].

**Supported, but the evidence is in another cell**
- `findings` 1 cites t = 1.97 and 0.81, which are in [33] and [43], not in the cell it names.
- `findings` 2 cites p = 0.58 and "none of the main measures goes with them". Both come from [119], for six measures in 33 participants.

**My round-1 reasons.** All 27 are in my own words, with only the cell numbers removed, and all 27 outcomes are recorded correctly. One of them was loosely worded by me: "No positive slope in any reading" (fig4a-no-cumulative-effect) should have been "no significant positive slope".

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 filter decides outcomes | Resolved by [117] and the new wording, except for the onset-latency omission (section 2, item 4). |
| B2 cleaning decides outcomes, rank | Mostly resolved. The rank table and random removal [35] show that rank loss alone raises PLV. The P2P t runs from -1.34 to 2.37 under random removal. Section 2, item 5 remains. |
| B3 undershoot test | Resolved. An undershoot appears in both sets in every one of 5,000 chance draws [100], and the conclusion says so. |
| B4 latency uncertainty | Resolved by the bootstrap and chance levels in [97], [100] and [103]. |
| B5 missing spectrum readings | Resolved. All ten readings were run ([52], [55], [58]). |
| B6 reading counts | Resolved. dB rows are counted apart for every claim. |
| B7 forced partials | Resolved [30]. |
| B8 unequal resolution | Resolved. Stated in [13] and [28]. |
| B9 superior frontal region | Resolved. The wide variant gives 1.25 and the same outcome [76]. |
| B10 source baseline | Resolved for the main definition ([74], [76], [79]). |
| B11 dataset inconsistencies | Resolved as far as the data allow ([6], [119]). |

Of the checks I could not make in round 1, these are now settled:
- There are no placeholder dipoles, and all 60 pairs are mirror pairs [6].
- All 35 recordings have rank equal to their IC count, with a reconstruction error of at most 2.3e-7 of the SD [6].

**What remains that bears on a conclusion**
- The dependence of fig4b-f2f-separates-ad on the cleaning is not stated in its conclusion or note.
- The summary does not say that the narrower band turns the onset-latency failure into a partial.
- Cell [13] does not say that O1 names rejection as the reading favoured by the paper's wording.

None of these changes an outcome.

**Smaller remarks, with no effect on an outcome**
- The chance curves in [95] rotate each participant's whole time course, so they still contain misaligned stimulus responses. This can deepen the chance dips, so "at least as deep in 83 to 86%" [101] is not a pure noise level. The main point stands, since my round-1 test on pure smoothed noise also gave undershoots in over 99% of runs.
- "The named regions hold more of the responsive sources than that placement explains" [77] is tested only with the narrow superior frontal region. No chance level is given for the wide variant's 1.25.
- The order in which the main reading was chosen still cannot be shown. The notebook now says this [13].

## 4. Critical findings

**No finding is rated `critical`.** The six data findings are one `major` and five `minor`. The other six carry no severity.

I would not raise any of them to `critical`:
- **Finding 1 (dipoles not rejected), `major`:** right.
  - Cell [6] shows 152 of 619 ICs at 15% residual variance or more, no subtraction step in any history, and full reconstruction in all 35 files.
  - The files themselves reveal the problem through the stored ICs and residual variances, so it does not meet the definition of `critical`.
  - Its last sentences should add that the drop from t = 1.97 to 0.81 may partly reflect rank loss, as [44] says.
- **Findings 2 to 6, `minor`:** right. The wording of findings 3 and 6 needs the corrections in section 2.
- **Versions:** all six list 1.0.0 and 1.0.1. The finding cells read 1.0.1 only. Cell [12] shows that the two versions differ only in `CHANGES` and `dataset_description.json`, which supports both. No `fixed_in` is given.
