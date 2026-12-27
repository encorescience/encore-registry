The round 2 revision of `bardsley-2018-01` is finished. The verifier agreed with all 29 outcomes, and none changed: 25 reproduced, 1 partially reproduced, 3 blocked. I proposed no changes, so no third round is needed. The final `all` run passed with 0 errors in 59 s, and the notes of all 26 tested claims match the notebook's conclusions.

**Wording corrected (notebook, record and summary)**
- **go-other-mf-groups:** with the tested genes as background, none of the four groups passes for the 768-gene list. Glutamate receptor activity passes for the 776-gene list (0.0093).
- **phosphatases-most-affected:** the majority holds when either set of weak members is left out (18 of 33 each). Leaving out both gives 16 of 33, which the notebook now prints and the conclusion states.
- **kegg-pathways:** the conclusion now also gives the 776-gene result, four pathways with ids from symbols. The complex I genes are described as chosen by symbol; GO places 42 of the 45 in complex I, but not Ndufa4l2.
- **geo-counts-link:** the authors' gene table "seems to be newer".

**Output added**
- **Readme:** the passages behind findings 1 and 2 are printed. They are in `readme.md`, not `files/README`.
- **Later KEGG data:** EGSEAdata 1.8.0 and 1.14.0 hold the same rat pathways as 1.4.0. I replaced the unsupported "KEGG keeps no old releases online" with a statement that none was found there.
- **Authors' data descriptor:** the notebook now reads it. It does report rat qRT-PCR, which the notes had not said, but only as a figure. It names no deposits beyond SRA and GEO, so the three claims stay blocked.
- **Running time:** the notebook prints it at the end.

**Record:** round 2 is entered for every claim. Round 1 now notes that its cell numbers belong to the stripped copy, and I corrected my round 1 phosphatase reply to say "either set". No finding is rated critical, so that part is empty. The verifier found no misreading of the paper that changes an outcome, so I added no reader question.

**Not done**
- `rlog` and `vst` were not compared with R, which is not available in the entry's environment.
- The raw reads were not quantified again.
- The authors' KEGG release is still unidentified, so kegg-pathways stays partial. It is recorded as a question for the authors.
