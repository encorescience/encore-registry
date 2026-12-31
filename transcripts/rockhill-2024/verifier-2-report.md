# Verifier report, round 2: rockhill-2024-01

Cell numbers are those of the present notebook. The claims file and the attempt record both list 28 claims. The recorded outcomes are 14 reproduced, 5 partially reproduced and 9 not reproduced. They match cell 110, as do all the `assumed` flags (17) and `seed_sensitive` flags (6).

**Correction to round 1.** My opening sentence gave 14 / 6 / 8. My own table gave 13 / 5 / 10, and the record carries the table's outcomes correctly.

## 1. Outcomes and assumptions

I agree with all 28 outcomes. Two differ from my round-1 outcomes:

- **fig7b-arabic-top-three-contacts, now partially reproduced: agree.** Lateral occipital, fusiform and superior parietal contacts cover two of the three areas (cell 73). It is weak: seeds 1 and 2, M5 (b), and leaving out sub-72 all give not reproduced.
- **fig7b-arabic-spectral-features, reproduced: agree, given the rule that the claim's own seed decides.** I gave partial in round 1. Seeds 0 and 3 now meet the full criterion; the other three seeds, M5 (b) and M11 (c) give partial (cell 75). `docs/protocol.md` was not supplied, so I take the seed rule from the author's response.

All 17 `assumed: true` outcomes state their assumption, and each assumption is reasonable:

| Assumption | Assessment |
|---|---|
| M5 (a), mirrored inter-trial window | Reasonable. The claims file prefers it, and (b) overlaps the previous stimulus window after 602 of 707 sounds (cell 19). It changes six outcomes. |
| M11 (a), one-sample cluster test | Reasonable from the Methods. The record says that the only script is an older one and that the final code uses (c). It changes six outcomes. |
| M8 (a), best label of an area | Reasonable, as the maps colour single parcels. Its bias towards large areas is stated. |
| M9 (a), lowest of four accuracies | Reasonable. |
| Parietal lobe without postcentral cortex | Reasonable, but it alone decides fig8a-dots-right-parietal-lower. The record says so. |

**Claims file.** Every quote is in the paper's text. I found no misreading that changes a criterion.

## 2. Sentences against the printed outputs

The Summary's and README's outcome tables are correct. These statements are not supported, or only partly:

**Wrong**

1. **Cell 89 and the note of fig8b-dots-spectral-features:** "No single contact shows all three."
   - Cell 88 prints LOLES2 with alpha 465/0.00, beta 24/0.38 and high-frequency 950/1.00.
   - By the claims file's rule (more than half negative is a decrease), LOLES2 shows all three. Its beta part rests on 24 points.
2. **Note of fig6b-spoken-spectral-features:** "It is reproduced too, by 855 of 3,710 choices."
   - Cell 66 prints 4,902 of 11,480.
   - 3,710 is printed nowhere. It looks like a leftover from the incomplete list of tied choices, which was corrected for fig6b-spoken-top-three-contacts only.
3. **Note of fig8b-dots-top-three-contacts:** "The third is 0.934 to 0.957 over the five seeds."
   - Cell 86 gives 0.971 for seed 1, so the range is 0.934 to 0.971.
4. **Note of fig6a-putamen-similar-to-superior-temporal:** "0.763 against 0.922 and 0.932."
   - Cell 53 prints 0.93145, which is 0.931.

**Incomplete or overstated**

5. **Cell 80, the note of fig8a-dots-left-parietal-best and finding 14:** with postcentral cortex "the right parietal lobe is first (0.762)".
   - This holds for the claim's own seed. In seeds 2 and 4 the left lobe stays first and the form gives reproduced (cell 79).
6. **Finding 6:** "The stimulus follows the fixation by 1.09 to 1.12 s in every trial."
   - Cell 13 leaves out sub-84 and all catch trials.
7. **Finding 1 and cell 6:** the first fixation is at about 5.0 s in every file but that of sub-84.
   - No output prints this.
8. **Cell 108:** the onset fractions for beeps and spoken numbers are "much closer" to the paper's.
   - True for beeps (28.3% against 11.2%; paper 30.4%). For spoken numbers the gain is modest (40.4% against 33.0%; paper 37.5%).
9. **Notes of fig7a-arabic-regions, fig7b-arabic-top-three-contacts and fig7b-arabic-spectral-features:** these omit single-participant effects that other notes give (cell 106).
   - Without sub-91, fig7a becomes partial.
   - Without sub-72, the best contacts become not reproduced.
   - Without sub-72 or sub-91, the spectral features become partial.

None of these changes an outcome. I found no other unsupported sentence in the "Result" conclusions, the Summary, the README or the notes.

**Not checkable here.** Statements about what the reader answered, because `questions/rockhill-2024.yaml` was not supplied.

**My round-1 reasons.** The record states them faithfully, with the table text nearly verbatim and the numbered problems condensed under the right claims. All 28 round-1 outcomes and the one disagreement are correct.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Lobe form for dots | Resolved. Every lobe is pooled in the same way (cell 79). |
| 2. M11 | Resolved as disclosure. It is stated as an assumption and tabulated (cells 105, 106). It now changes six outcomes, not seven. |
| 3. Seed dependence | Resolved. Six claims are flagged. |
| 4. Postcentral cortex | Resolved as disclosure (cell 84, finding 14). |
| 5. Sound onset variant | Resolved. It is shown for the Figure 4 claims too, and would change five outcomes. |
| 6. M8 (a) favours large areas | Resolved as disclosure, with chance probabilities (cells 70, 81). |
| 7. Contacts listed as epileptogenic | Resolved. No outcome changes without them (cell 105). |
| 8. Few high-frequency contacts | Resolved. Stated in cells 96 and 101. |
| 9. Lenient threshold | Resolved (cell 20). |
| 10. M5 (b) overlap | Resolved (cell 19). |
| 11. "Fewer contacts" remark | Resolved (cell 80). |
| Could not check: sub-83, trial rejection, photodiode spread | Resolved (cells 16, 105 to 107). |
| Could not check: protocol, questions file, published figures | Still open; not supplied. |

**What remains that bears on a conclusion**

- The false sentence in cell 89 is the only error inside a "Result" conclusion. It should be corrected there and in the note.
- Notes 2 to 4 in section 2 need their numbers corrected.
- The lobe comparison with postcentral cortex should say that it depends on the seed.
- M5, M11 and the time zero of sounds can be settled only by the paper's authors. The record asks them.

## 4. Findings rated `critical`

Findings 1, 2 and 3 are rated `critical`. Each names a cell that exists. None gives `versions` or `fixed_in`, so there is no version to compare.

**Finding 1, event times not on the recording's clock (`finding-event-clock`, cell 7): shown, `critical` is right.**
- Cell 7 shows sub-73 (10.24 s) and sub-92 (68.03 s). At the filed times the photodiode step and the auditory response are absent; after the shift both appear.
- Cell 16 gives the other participants: shifts of 10.2 to 487.6 s in 11 of 12, and agreement with the behaviour table's samples in sub-85, 86, 90, 91 and 92.
- Cell 24 gives the 1.2% to 4.4% against 8.9% to 33.0%.
- The 5.0 s first fixation is not printed. The cropped-copy origin is an inference, and is worded as one.

**Finding 2, the fixation event is the stimulus in seven participants (`finding-fixation-mark`, cell 9): shown, `critical` is right.**
- Cell 9 shows one participant of each kind. In sub-84 the opposite step comes 1.1 s before the mark (0.86); in sub-79 it comes 1.1 s after (1.04).
- For sub-79 the printed trace is saturated on both sides of the mark, so only the step ratio shows it.
- Cell 16 supports all seven. Their auditory response peaks at -0.84 to -0.91 s with the clock correction only, and at +0.15 to +0.26 s after both corrections. It also supports sub-72 and 73.

**Finding 3, sub-84 one trial out of step (`finding-sub84-trial-order`, cell 11): shown, `critical` is acceptable.**
- Cell 11 prints 0 of 175 events matching the row of the same rank, 174 matching the next row, and 137 of 174 rows changing format.
- That sounds and responses are misassigned too follows from the pairing; it is not printed.
- This is the least clear of the three ratings, because the behaviour table's `pd_parser_sample` column reveals the error and allows the repair. I would keep `critical`: the two tables have equal counts (175 and 175), nothing flags the shift, and pairing them in order silently gives most trials the wrong format.
