# Round 2 verification: Medina-Aguinaga 2023, SPARC:338 v1

I checked the printed outputs, the figures, the helper code, the paper with its supplement, the claims file and the attempt record. I did not re-run anything. `docs/protocol.md` is again not in my directory. The claims file and the record both hold 28 claims: 17 partially reproduced, 7 reproduced and 4 blocked.

## 1. Outcomes and assumptions

**Agree without reservation (22):**
- **Reproduced:** baseline-sham-phasic-eus, discussion-ici-parameter-dependent, fig4-sham-burst-disruption, fig4-sham-bladder-oscillations, and fig8a-partial-burst-void-volume-trend (weak, a 5% fall).
- **Partially reproduced:** fig2ef, sci-three-patterns, sci-filling-phase, baseline-partial-burst-values, baseline-overflow-values, supptable2-sham, both fig5 claims, supptable2-partial-burst, fig6-dsd, fig6b-8b, supptable2-dsd, both fig7 claims and fig8c.
- **Blocked:** fig3a and fig3d.

**Outcomes marked `assumed: true` (4).** All four assumptions are stated.

| Claim | Agree? | Is the assumption reasonable? |
|---|---|---|
| baseline-sham-cystometry | Yes, weakly | Acceptable, because it is disclosed as made after round 1 with the values known. It serves this claim only: 2.82 s is used everywhere else. The six qualifying settings split three and three, so the median decides the outcome. |
| baseline-dsd-values | Yes | Reasonable. 13 of the 15 choices of four rats still give a partial result; two would not (cell 41). |
| fig3b-sham-ici | Yes, only on the assumption | Defensible, but fragile; see below. |
| fig3c-sham-burst-duration-ns | Yes, weakly | Reasonable, since a void without bursts has no duration. The 0 s alternative is shown. |

**fig3b in detail**
- The claims file lists two readings for cycles without a void: time to overflow, or left out. Neither gives significance (p 0.55 over 25 tests, 0.15 over 5; overall p 0.19; cell 49).
- "Reproduced" therefore rests on a third reading that the claims file does not list. The record gives the numbers but should say this outright.
- In its favour, the lowest possible ICI (end of stimulation) is still significant in the family of five, which the criterion allows (p 0.025).
- The "next void" of IF19 looks like a single drop at 10.0 mmHg, about 171 s after onset, during a run of contractions (cell 49 figure and table). That rat's baseline opening pressure is 20.14 mmHg, with 9.2 drops per void (cell 21). The notebook does not mention this.
- The same rule accepts an IF19 "void" at -2.8 mmHg at 10 Hz. A stricter void rule would probably lengthen these ICIs, so the direction is not threatened, but the p-value is.

**Blocked by dependency (2): fig3cd-sham-high-parameters-reduce and discussion-frequency-dependent-increase**
- I agree if the protocol says what the record quotes (a claim depending on a blocked claim is blocked). I cannot check that quotation.
- The claims file does list fig3d under `depends_on` for both.
- On their criteria alone, both would be partially reproduced, as I said in round 1.

**Claims file.** I found no misreading. The expected values match both supplementary tables and the Results.

## 2. Sentences the outputs do not support

**Bearing on how a result is read**

1. **Record, sci-filling-phase:** "The overflow rats are at 1.5 uV before their first drop, below the shams, and exceed them only while dripping, in STxF24."
   - Cell 34 gives STxF24 2.46 uV over the last 400 s before its first drop, above the sham mean of 2.21.
   - Cell 36 itself says the EUS rises in STxF24 "as capacity nears". The outcome stands, because STxF14 stays at 1.5.
2. **Cell 58 and record, fig3cd:** "The burst half … agrees with the claim … at 30 Hz 2.43 s."
   - Cell 55 shows that 2.43 s is one rat, IF14, whose own baseline is 2.01 s. It rose, and the model difference is +0.16 s. At 45 Hz the same holds (2.85 s, +0.57).
   - IF14 is also the rat whose EUS does not respond at 300 uA (cell 62).
   - With fully stimulated cycles, 60 Hz and 300 uA is 3.27 s, above the 2.82 s baseline (cell 60).
   - The support comes from 60 Hz in the first-void reading, and from counting absent bursts as 0 s.
3. **Cell 59 and record, discussion-frequency:** "For endogenous bursts it is higher at 60 than at 5 Hz at all five intensities."
   - This is true only for the first-void cycle. With full cycles it fails at 50 uA (2.73 to 2.58) and 75 uA (3.74 to 3.59) (cell 60).
   - The fall "at 150 and 300 uA" for all phasic activity is also first-void only. With full cycles, 150 uA goes from 3.05 to 3.45.

**Minor**

4. **Cell 69 and record, supptable2-sham:** the ICI and opening pressure are "within tolerance in 7 shams". Opening pressure and bursts come from 6, as IF19 has no void (cell 68).
5. **Cell 104, Summary:** "5 to 7 shams at 300 uA, one or two injured rats of each type". The partial burst rat had no 300 uA (cell 4). At baseline and up to 150 uA there are six DSD-type rats.
6. **Cell 89 and record, fig6b-8b:** "The mean falls with intensity, from 0.39 ml at baseline". It is 0.402 ml at 50 uA and 0.395 at 75, and falls only from 100 uA (cell 88). The 300 uA mean is one rat.
7. **Cell 104 and finding 8:** the strain RRIDs, the `IF114.smrx` log name and the private protocols.io link are printed by no cell. The finding names no cell.
8. **Cell 26 and record, baseline-sham-phasic-eus:** "IF16 and IF19 are the weak cases." IF14 is also marginal. Its void/fill EUS is 4.5 against 3.5 uV (cell 24), and its raw rhythm share is 0.03 to 0.06 in five of six voids (cell 25). Its envelope trace does show separate bouts, so the outcome stands.

**Relevant results left out of the text**
- STxF24, classed as overflow without bursting, has 35 "bursts" in its last void, and 25 to 49 under every other setting (cell 28).
- Sham IF19 has 2.4 non-voiding contractions per cycle, more than the partial burst rat's 1.2 (cell 34).
- The paper says the three rats missing from its 15 had no data collected, because of overdose or a catheter problem. The dataset holds full recordings of all nine transected rats. Finding 2 and the question to the authors should state this conflict.

**README.** Its outcome table matches the record, and its other factual statements agree with the outputs. The run time beyond the 97 s read and the 8 GB memory figure cannot be checked from the outputs.

**My round-1 reasons.** The record gives them faithfully and close to my wording, with the four disagreements correctly marked. Two points are missing from the reasons:
- supptable2-sham-5hz-300ua was treated as tested although it also lacks volume (problem 3).
- The burst rule fires in filling (problem 6). The baseline-sham-phasic-eus notes do cover this.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. ICI of cycles without a void | Resolved as analysis. Five readings are run and the blocks are listed. The dependence remains. |
| 2. Voids without bursts dropped | Resolved. 0 s variants and a per-rat table are added. |
| 3. Blocked although partial is possible | Resolved for baseline-sham-cystometry. For the other two it rests on the quoted protocol rule. |
| 4. Reading (a) not run | Resolved, apart from the first-void wording above. |
| 5. Filling phase | Resolved; outcome changed. One wrong sentence remains. |
| 6. Circular tuning of the burst rule | Resolved. The choice with all nine rats is shown, and the ambiguity of STxF26 is stated. |
| 7. False void at 45 Hz and 150 uA | Resolved. |
| 8, 9. 12 Hz detection; mean against median silence | Resolved; both are stated. |
| 10. Sign of the pressure change | Resolved. |
| 11, 12, 13. Burst count, corrected p-values, 5 Hz length test and few drops | Resolved. |
| 14. `LABEL_FIX` | Resolved by cell 5. |
| STxF24: fluid or movement | Resolved by cell 96. |

**What remains that bears on a conclusion**
- **fig3b:** significance depends on a reading outside the claims file, and on IF19's single-drop "void".
- **fig3c:** absence of an effect depends on leaving out abolished bursting and on the family of 25. With 0 s, 30 and 45 Hz are significant in the family of five (p 0.027).
- **baseline-sham-cystometry:** the third value depends on a median chosen after the fact.
- **fig3cd and discussion-frequency:** the burst-half wording needs correcting, and the protocol rule needs confirming.
- **sci-three-patterns and baseline-dsd-values:** the identity of the two extra transected rats can only come from the authors.

## 4. Critical findings

No finding is rated `critical`. Of the 14 findings, five are `major`, three are `minor` and six have no severity (questions to the authors and paper inconsistencies).

I would not raise any to `critical`. The two closest are the label errors in IF16 (finding 3, cell 9) and IF23 (finding 4, cell 10). Both outputs show what is stated, and the deposited stimulus channel reveals the wrong frequency, so `major` is right. No finding gives `versions` or `fixed_in`.
