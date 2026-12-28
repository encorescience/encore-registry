I've answered every point in the round-1 report. No outcome changed: the verifier agreed with all 29, and the new outputs confirm them. The entry re-ran cleanly with `python tools/entry.py all entries/cross-2024`: 0 check errors, notebook passes in 76 s. Nothing is committed.

**Outcomes**
- **No change in result.** All 29 outcomes stand: 25 tested, 4 whole-brain claims blocked as `data_missing`.
- **tom-enjoyment-left-tpj** is still reproduced, but is now marked as resting on an assumption: one Fig. 5 reading (slope or correlation) is enough. A deviation states this, and the meaning of "(both Fig. 5 readings)" is now a question for a reader.

**What I added or corrected**
- **Kenward-Roger p-values (problems 1 and 2).** These are now computed the way emmeans does them. They match the authors' deposited emtrends degrees of freedom to within 1e-4 and reproduce Supplementary Table 2b exactly (63.16 df, Tukey p 0.0020 and 0.0060). The fMRI enjoyment gaze post hoc now gives p = 0.0666, the paper's 0.067. Post hoc tests use this method, and every table shows it alongside the other readings. One new number to note: in the behavioural togetherness model, the age effect has Kenward-Roger p = 0.059. Three of the four p-value readings give p < 0.05, so the claim's "any reading" rule still holds; the notes say so.
- **19-participant runs (problem 3).** Every fMRI claim is now also run leaving out each participant in turn. The two claims whose criteria ask for 19 participants hold, including when participant 3, 8 or 16 is left out (the subsets closest to the reported demographics). Several brain-region claims depend on single participants: aon-gaze, aon-synchrony, tom-synchrony and the 3-way-interaction claims each hold in only 5 to 12 of the 20 subsets of 19. The finding about 20 against 19 participants now names the near matches (age SD 2.47 against the reported 2.50).
- **Fig. 5 post hoc tests (problem 4).** These now run under all four model readings. aon-togetherness-asynchronous also holds with age and dance in the model (5 of 8 regions).
- **Variant (c) (problem 5).** It and the raw correlation are now labelled as not readings of the claims file, so they don't decide the outcome.
- **Condition coding (problem 6).** The data check now prints the raw condition codes of every file and the matching lines of the authors' R script. In the theory-of-mind file, the script maps code 1 to synchronous and "facing" to facing toward. Under that mapping the file's main effects have the signs the paper reports, so the left temporal pole cell is mislabelled in the paper; the paper_inconsistency finding says so.
- **Verification round.** It is recorded under `verifications`, with the verifier's reasons and my response for each claim, and the notebook conclusions, summary, README and helper docstring match the new numbers.

**What I did not do**
- I changed no claim. The two gaps the verifier raised in problem 7 are now questions in `questions/cross-2024.yaml`: what beh-years-similar's outcome is when its readings disagree, and what "(both Fig. 5 readings)" means.
- I asked no question about the residual-df p reading. It is a method detail taken from the paper's tables, and no outcome rests on it alone.
- The verifier reviewed no critical findings this round, as that only happens in round 2, and the record rates none as critical anyway.
