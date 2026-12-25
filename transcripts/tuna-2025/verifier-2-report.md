## 1. Outcomes and assumptions

The claims file and the attempt record both hold 56 claims: 23 reproduced, 10 partially reproduced, 7 not reproduced and 16 blocked. I agree with 55 outcomes and disagree with one.

**Disagreement: `fig3ei-extinction-retrieval-same-size` (blocked).**
- On its criterion it is reproduced (cell 68). Extinction against retrieval gives p = 0.49 and 0.53, and p ≥ 0.098 in every variant. Without habituation, p ≥ 0.054.
- The record says a protocol rule blocks a claim that depends on a blocked one. I did not have the protocol, so I could not check the rule. If it reads as quoted, "blocked" follows from the claims file's `depends_on`.
- The record, cell 69 and the README all disclose this fairly.

**Agreed, but the outcome is fragile**

| Claim | Why |
|---|---|
| `fig2mn-retrieval-low`, `fig2jk-stimulus-by-trials` | Both rest on the claims file's [PCS] choice, which I still think is misjudged (section 3). |
| `fig3n-activity-leads-termination` | The criterion is met, but the test is uninformative. |
| `figs4b-extinction-firing-lower-in-freezing` | Reproduced only with peak reading (a). |
| `fig4c-units-extinction-freezing` | The partial outcome rests on an uncorrected interaction, p = 0.0067. I derived the Geisser-Greenhouse value from the printed statistics: about 0.04 in the main reading and 0.02 to 0.08 across variants. The paper's test is uncorrected, so the outcome stands. The corrected value should be shown. |
| `figs4a-extinction-transitions` | Termination is significant in 2 of 5 freezing signals (own baseline). This is stated. |
| `fig4g-all-units-offset` | Without RErec, one of the two peak orders gives p = 0.053. This is stated. |
| `fig4h-unit-freezing-correlation` | Blocking is reasonable. A partial outcome was still reachable, because only full reproduction is ruled out by the power argument. |

**Assumptions**
- Every outcome with `assumed: true` states its assumption, and each is reasonable. The unit z-score order is now openly described as calibrated to the paper's counts.
- The flags agree between the record, the README and the Summary.
- Unflagged claims with several readings give the same outcome under all of them.
- One flag is missing. `fig2k-us-evoked` rests on taking the US at CS offset, with no marker and no alternative shown. This appears only as a deviation. I would set `assumed: true`.

## 2. Sentences against outputs

The notes match the "Result" cells word for word, and the findings match the Summary. The numbers agree with the outputs except for the sentences below.

**Not supported, or overstated**

1. **Cell 10:** "the load cell and the units respond 1 s before the marker". The same wording, with "on average" for the units, is in finding 1 and the Summary (cell 166).
   - Cell 9 does not show this for the load cell. In all six RErec files with a load cell, the value is higher at the marker than 1 s before (for example 88.17 against 30.44 in RErec5).
   - No earlier reference value is printed.
   - For units, 8 of 9 files are higher 1 s before. RErec6 is not (1.03 against 1.27).
2. **README:** "`fig3n-activity-leads-termination` meets its criterion, and so do freezing bouts put at random times." Cell 166 says the same.
   - Cell 62 gives 76 and 74 of 100 within tolerance, per session. The criterion needs both sessions together, and that count is not printed.
   - "Often do" would be supported.
3. **Cell 66 and its note:** "The lead itself does not differ from that at random times".
   - This is true at 150 ms smoothing.
   - At 75 ms the real leads (0.28 and 0.26 s) are shorter than random ones in 100 and 99 of 100 cases (cell 62).
   - Unsmoothed retrieval is shorter in 97 of 100.
4. **README:** "It takes about 4 minutes, most of it streaming the files." Cell 165 prints 5.9 min, and cell 1 prints 112 s of loading.
5. **Cell 130 and its note:** pooled-error labels "change none of this".
   - The outcome is unchanged, but the preceding detail is not. Cell 129 then shows an offset-change cluster in late extinction with the paper's clustering.
   - That contradicts "in two clusters only, both in early extinction".
6. **Cell 12:** "the units respond 10 s before the marker and not at it".
   - This holds on average (1.11 against 0.12), as finding 2 says. It does not hold in RErec10, and RErec3 and RErec6 show no response at either time (cell 11).
   - "Of 2024" is not printed anywhere.
   - "10 s later than elsewhere" holds only against the MT files.

**Minor wording**
- **Cell 118:** the slope "falls to between 0.002 and 0.035". The upper value is above the full slope of 0.027.
- **Cell 124:** "The order of the means is as in fig4f". This is not so for the peak of the mean trace (1.27, 0.64, 0.65).
- **Cell 37:** the interaction "is significant" with either 5 s baseline. For the mean this holds only uncorrected (corrected p = 0.083 and 0.087, cell 36).
- **README:** "The unit claims rest on z-scoring the trial average". The outcomes for habituation units, `fig5` and `fig4i` do not depend on it.
- **Cell 166:** "Two event markers were corrected". The added first habituation tone in eight RErec files should be listed too.

**My round-1 reasons**
- They are stated faithfully, with my wording joined or shortened in places, and all 56 outcomes are recorded correctly.
- The cell numbers in them refer to the round-1 notebook and no longer match. For example, old cell 85 is now 111. A note should say so.
- One correction to my own text: "five of the six" session-fit variants in `fig2j` counted uncorrected p-values. The author's "four of the six" is right for the corrected test.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. [PCS] reading | Open. Disclosed and referred to a reader. |
| 2. `fig3ei` blocked | Open. Disagreement recorded. |
| 3. Lead uninformative | Resolved by the random-time control, apart from the wording in section 2, items 2 and 3. |
| 4. [PEAK] (a) | Resolved. Initiation and termination are now separate. |
| 5. Unit z-score order | Resolved. |
| 6. Reading (c) with order (ii) | Resolved. It was run, and it changes `fig4e` to not reproduced under that reading, as stated. |
| 7. RErec retrieval timing | Resolved as far as the data allow. Results without the rat are shown. |
| 8. Blocking consistency | Resolved. |
| 9. Load-cell resting level | Resolved: -1.77 to 1.03% of full scale (cell 13). Channel identity and scale remain assumptions. |
| 10. Sham rates | Resolved. |
| Part C: photometry labels, pooled Tukey | Resolved (cells 14, 129). |

**What still bears on a conclusion**
- **Claims file, [PCS].** It calls the 2 s baseline with the maximum "best supported". The axes of Figures 2J and 2M fit a 5 s baseline with the mean better. The file itself notes that values below zero in Figure 2N speak against a maximum.
  - `fig2mn` would become reproduced.
  - `fig2jk` would become reproduced only with each stimulus's own maximum and uncorrected p.
- **Claims file, `fig3ei`.** The dependence on `fig3d` is not needed by the criterion, which compares only extinction and retrieval.
- **Source data.** The paper's Supplementary Data file is still unread. It could settle [PCS], [PEAK] and the unit z-score.

I found no other misreading in the claims file that changes an outcome.

## 4. Critical findings

Two findings are rated `critical`, numbers 1 and 2. Neither gives `versions` or `fixed_in`, so there is nothing to check there.

**Finding 1, `shock_onset_selected` in nine RErec conditioning files. Cell named: `finding-shock-marker` (cell 9).**
- **Shown there:** the marker follows the tone by 11.00 to 11.11 s, against 10.0 to 10.1 s in the other files. `EVT02` is 1.0 s earlier in all nine. Unit firing is higher 1 s before the marker in 8 of 9.
- **Not shown there:** the load-cell part of the statement (section 2, item 1). It should be removed or supported with a time course.
- **Shown elsewhere:** the fall from 50 to 30 US-only units is in cell 95.
- **Rating:** `critical` is right. The timing evidence carries the finding without the load cell. The label is wrong, no file says so, and a main count changes.

**Finding 2, `tone_onset_selected` in eight RErec retrieval files. Cell named: `finding-retrieval-tone-marker` (cell 11).**
- **Shown there:** the marker coincides with `EVT04` (0.02 s) in all eight. `EVT04` follows the tone marker by 10.01 s in both BUZ32 files. First markers are at 192.4 to 193.9 s, against 182.6 to 183.9 s in the MT files. The average unit response is 1.11 at 10 s before the marker and 0.12 at it.
- **Shown elsewhere:** 39 of 72 units can be counted from cell 4. The 2 against 12 responsive units are in cell 114.
- **Rating:** `critical` is right. Taken as given, the marker removes most retrieval responses, and nothing in the files flags it.

Both findings should also name cells 95 and 114 for their counts. I would not raise any other finding to `critical`. RErec retrieval (finding 7) is correctly `major`, because its markers visibly run past the end of the recording.
