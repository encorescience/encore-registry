The round 2 revision is finished. No outcome changed and I proposed no changes, so a third verification round isn't needed. The totals are still 13 reproduced, 7 partially reproduced and 9 not reproduced.

I re-ran the entry with `tools/entry.py all`; it passed in 2,793 s. The outcomes in the notebook and the record agree, the conclusions match the new outputs, and the entry check reports 0 errors.

**The one conditional agreement (`table2-knowledge-class`)**
- The verifier accepted "reproduced" only if the averaging choice was listed as a deviation. It now is.
- The conclusion, notes, summary and README all say that this choice decides the outcome. With Fisher's z, which the Methods ask for, the claim would be partially reproduced (0.152 against a bound of 0.153).

**Sentences corrected**
- **`fig2d-lectures-searchlight`:** I removed "The effect is where the paper has it". Before correction, 37% of the whole map is below p = 0.05, and only some of the paper's regions exceed that share.
- **`suppfig2ab-same-question-length-control`:** the real overlap shares (96% and 43% for the class map, 60% and 65% for the experts map) replace the misread Dice values.
- **Exam timing shift:** the text no longer says all exam claims depend on it. It names the claims that don't, and the four map outcomes that need exactly 10 TRs.
- **README:** it now explains the two "not reproduced" results that concern the test as the Methods write it, and the changed s.d. criterion.
- **Smaller points:** the verifier's remaining wording points are fixed. I also corrected a wrong label in the `fig5c-knowledge-class-searchlight` output.

**Outputs added**
- The authors' run lengths (446 and 642 TRs) are now read from their own notebook.
- All 689 JSON sidecars were searched, and none mentions the 12 s cut.
- All 123 T1 sidecars were checked, and 113 wrongly carry slice times.
- The notebook now prints its total run time.

**Record:** round 2 is entered for all 29 claims and for critical finding 1, which the verifier agreed with. The sentences missing from five of its round 1 reasons are restored.

**Not done**
- The verifier wanted the s.d. criterion change listed in the claims file's `checks`. That file isn't mine to edit, so its owner would need to add it.
- I added no reader question, because the verifier found no misreading of the paper.
- No run was compared with FSL, which can't be installed in the locked environment.
- After the run I corrected the stated runtime in `README.md` and `entry.yaml`. The notebook and helpers are unchanged, but the next `run` will execute again instead of reusing this copy.
