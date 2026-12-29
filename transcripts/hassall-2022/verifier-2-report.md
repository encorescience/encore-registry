## 1. Outcomes and assumptions

The claims file has 35 claims and the attempt record has one outcome for each: 20 reproduced, 6 partially reproduced, 1 not reproduced and 8 blocked. **I agree with all 35.** My round-1 opening count (19 and 7) was wrong. My round-1 table gave 20 and 6, and the record notes this correctly.

- **fig3b:** both P1 and P2 give partial under the claim's own seed, so no assumption is needed. `seed_sensitive` is right.
- **fig4d-original-is-mixture-decision and fig5e:** the criteria define no partial outcome. Partial is acceptable because the notes say that a strict reading gives not reproduced.
- **The two joint fig3cd claims:** the reason given for keeping them blocked is adequate. They depend on a blocked claim, and the prediction half is unknown.

**Outcomes with `assumed: true`**

| Claim | Assumption | Stated | Reasonable |
|---|---|---|---|
| fig3ab-scaled-negative-central, fig3ab-topographies-distinct, fig3-preprobe-fixed-vs-scaled, fig4-original-is-mixture | P2 | Yes, with the P1 outcome shown | Yes |
| sifig4-pc2-shifts-latency | The SI Fig. 4 legend describes the plot | Yes, with the code's choice shown | Yes |

- **P2:** cell 32 supports it. The cue peak is 6.48, the probe is flat at 1.08 or less, and the steps are at 32 and 49%, as in SI Fig. 9. The second reason given, that the FC1 cluster "appears at alpha 0.01 only with it", picks the reading that matches the paper's result. It should carry no weight, and the VIF argument is enough without it.
- **SI legend:** running both row choices, as the criterion asks, also gives partial under seed 1 (cell 78).

**Claims file:** one misreading remains. In fig4d-scaling-index-decision, "at C1 (the code)" is wrong for the fixed-only and scaled-only EEG, where the code reads a row that is almost entirely F2 (weight 0.985, decision notebook cell 18). The outcome holds at both channels.

## 2. Text against printed outputs

The numbers in the "Result" conclusions match the outputs. These sentences are not fully supported. None changes an outcome.

1. **Record, finding 1:** "A further 122 production trials have an fbCondition of 1 or 2". Cell 10 supports **120** (64 + 56).
   - The other two are the trials ending in code 34. The cell files them under production because it sorts trials by their last code.
   - They are perception trials. Only 3,538 of the 3,540 perception trials are listed, and 2,688 of the 2,690 perception x7 codes are the last code of their trial.
   - So there are also two stray 34 codes in perception trials that no finding reports. Finding 7 covers only the stray 36 in sub-12.
2. **README:** "the beep evokes a response at the same delay in both halves of every session". Cell 5 gives 110 and 50 ms for sub-05 in production. Cell 8 states this exception and the README does not. Several others differ by 5 to 10 ms.
3. **README:** the SI Table 5 variances "come out within tolerance when the regression has no penalty". **Cell 86** has the same: "come out when the regression has no penalty". Cell 75 shows this only with all 32 channels. Readings (a) and (b) have 2 and 3 of 6 values within tolerance. Cell 76 and the record include the condition.
4. **Cell 76:** "The penalty of the regression does explain it." This is stated too firmly.
   - Cell 75 also prints PC1 amplitudes. Without a penalty, reading (c), which matches SI Table 5, gives −4.8, −5.0 and −6.0 uV, against about −8, −9 and −10 in SI Fig. 4.
   - Reading (b) is closer to the figure (−7.2, −7.7, −9.4) but fails the table.
   - The text does not mention this. The later wording, "This suggests", is right.
5. **Record, finding 8:** P1 and P2 "give different results for … the scaling index of the original EEG". That index is the same under both (−0.406 and 0.289, cell 64). What differs is whether it lies between the other two.
6. **Record, finding 14:** "The code lists the first 18 by number". No output lists the 22 participants with EEG, so this cannot be checked. Cell 3 of the decision notebook shows only the counts 22 and 18.
7. **Cell 39 and the fig3b notes:** "18 of 32 other spatial clusters". Cell 38 prints 18 of 32 in total. FC1 is one of the 32, so it is 18 of 31 others.
8. **Cell 51, and cell 16 of the decision notebook:** "as the check below shows". The check is above, in cells 48–50 and 13–15.

The rest of the README, both Summary sections and the outcome notes agree with the outputs. I could not check statements about `docs/protocol.md`, `questions/hassall-2022.yaml` or the paper's code, which were not among my files.

**My round-1 reasons:** the record states them faithfully, mostly in my own words, with problem numbers attached to the right claims. Problem 6 concerns no single claim, so it is not under a claim. It is answered in cell 8 and finding 18.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Model-fit test can hardly fail | Resolved. Surrogates and held-out errors were added (cells 49–50; decision cells 14–15). The text says the outcomes are not evidence for a scaled component. |
| 2. Joint claims left blocked | Resolved. The reason is given. |
| 3. Choice of P1 or P2 | Resolved (cells 32–33). |
| 4. Different alphas in the pre-probe contrast | Resolved (cells 56–57). |
| 5. Formula (a) favours scaled-only EEG | Resolved (cell 61; decision cell 18). |
| 6. Intervals of samples removed | Resolved. The perception mismatch is stated (cell 8). |
| 7. PCA variance and production VIF | Largely resolved. The VIF gap is traced to long response times (cell 81). The penalty is a plausible cause of the variance gap, not a proven one. |
| 8. ICA of sub-11 and sub-12 | Resolved (cells 7 and 84–85). |
| 9. Seed sensitivity | Resolved. Both claims are called borderline. |
| 10. C1 or F2 | Resolved in the analysis. The claims file is unchanged, and the record says a question has been filed. |
| 11. NFPz | Resolved (decision cell 29). |

**What remains that bears on a conclusion** (none of it changes an outcome):

- **Dependence on sub-11 and sub-12:** without them fig3a would be partial, fig3ab-topographies-distinct would be not reproduced, and fig4b would miss its criterion. This is disclosed.
- **Dependence on P2:** four outcomes rest on it, and only the paper's authors can confirm it.
- **Decision-making scaling index:** surrogates without a scaled component also show the difference, in 5 of 5 with formula (a) and 4 of 5 with (b). The reproduced outcome is weak evidence for scaling. This is disclosed.
- **Unpenalised regression:** it was not run for fig5-pc1-pc2-shapes or sifig4. If SI Table 5 came from such a fit, those two partial outcomes might differ under it. The notebook should show this or say it was not tested.
- **Not checked:** the ICA and ICLabel steps against EEGLAB, and the main figures, which were not supplied.

## 4. Critical findings

**No finding is rated `critical`.** The seven findings about the data are one `major` and six `minor`. The other twelve concern the paper and have no severity.

I would not raise any to `critical`. Finding 1 (event labels) is the nearest, since taking code 43 as a participant response would give a wrong analysis. The files themselves reveal the problem: "correct" and "early" feedback both occur in every perception trial, and the second beep matches `computerRT` (cells 5 and 10). `major` is right, but its count of 122 should be corrected to 120 and the two stray 34 codes added.
