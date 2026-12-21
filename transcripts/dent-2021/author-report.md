All 11 claims were tested and none was blocked. One was reproduced, seven partially reproduced and three not reproduced. The entry passes `python tools/entry.py all entries/dent-2021` (0 errors, notebook runs in 79 s), and the handover package is built in `executed/dent-2021/handover/`.

**1. Outcomes**

The main analysis uses the 26 subjects that have all 12 trials. A variant that fills the two missing trials and uses all 28 subjects is shown beside it.

| Claim | Outcome | Paper | Here |
|---|---|---|---|
| visual-ap-rms | partially reproduced | F 42.55 | F 21.15 (11.74 under the other RMS reading); significant, translation highest |
| visual-ap-velocity | partially reproduced | F 89.26 | F 37.48 |
| visual-ml-velocity | partially reproduced | F 3.91 | F 3.20, p 0.049; translation is not above the static scene in post hoc tests |
| visual-ap-coherence | partially reproduced | F 59.35 | F 72.1 to 143.5 depending on how coherence is computed; none within tolerance |
| music-ap-rms | partially reproduced | F 5.08 | F 7.55 |
| music-ap-velocity | partially reproduced | F 5.64 | F 8.10 |
| music-ml-velocity | partially reproduced | F 2.79 | F 4.23; not significant in the 28-subject variant (p 0.068) |
| no-other-ml-or-area-effects | not reproduced | | ML coherence at 0.1 Hz rises with translation under every way of computing it (F 8.5 to 17.4) |
| no-matching-enhancement | not reproduced | | AP velocity interaction p = 0.0499, with 0.1 Hz music highest under translation; p = 0.056 in the 28-subject variant |
| music-025-no-effect | reproduced | | every Bonferroni p = 1.0 |
| music-no-coherence-effect | not reproduced, rests on an assumption | | music effect p = 0.001 with the coherence estimator I adopted; p = 0.32 with the other estimator |

Every effect goes in the paper's direction. The F values do not match: the visual effects are about half the paper's and the music effects about 1.4 times.

**2. Dataset, assumptions and questions**

- **Missing trials (major):** S19 has no ECR trial (only an empty `ECRNOTCOLLECTED.txt`), and `S7/WL1.csv` holds 1.47 s of a 60 s trial. Only 26 subjects have every trial, but the paper's degrees of freedom imply 28.
- **Possible mislabelled trial (major):** `S19/WR.csv` is labelled as a translation trial but shows no 0.1 Hz sway (coherence 0.012). S19's other three translation trials have coherence 0.96 to 0.98. The data cannot settle whether the label is wrong.
- **README (minor):** it gives 13 male and 18 female subjects (31) for 28 folders, and no units. The pressure-centre columns are in metres (CoPy equals Mx/Fz).
- **File name (minor):** S26's file is `ecr.csv` in lower case.
- **Checks that passed:** every SHA-256 matches, no trial was deposited twice, and the labels and AP axis are consistent with the 0.1 Hz response (rotating the labels removes the contrast).
- **Assumption:** for music-no-coherence-effect I adopted Matlab's mscohere defaults with no mean removal. The paper says it used a custom Matlab program, and this reading gives the visual F nearest the paper's (72.1 against 59.35). Both estimators are shown in the notebook.
- **Questions for the paper's authors** (two `methods_unavailable` findings): how was coherence computed (reference signal and estimator)? How were average velocity and RMS computed, and how were S7 and S19 handled in the ANOVA?
- **Questions to a reader:** none.

**3. Where the protocol was unclear**

1. The dataset holds no stimulus or event channel, so step 2's check that the data streams share the stimulus clock could only be done from the response. I used the 0.1 Hz coherence contrast, a label rotation, and the phase of the 0.1 Hz sway across subjects, and reported it as consistent with the labels, not shown.
2. Neither the paper nor the claims file says whether the mean is removed in each coherence segment, and it changes results. I ran both, as protocol step 1.6 says.
3. The no-matching-enhancement criterion does not say whether "raising sway above" needs a significant test. I read it from the cell means as written, without marking it as an assumption, and the post hoc variant is in the notes.
4. The protocol does not say how to treat missing cells in a repeated-measures design. I used the complete cases as the main test and a filled 28-subject variant beside it.
5. Rating `S19/WR.csv`: an unproven mislabel can be at most major under the rules, so I rated it major.
6. The protocol wants the SHA-256 of each file in the notebook header. With 336 files I printed them in the cell after the header instead.

**4. Runtime and failures**

The whole run took about 20 minutes, and the notebook runs in 79 s with 0.3 GB peak memory. One PhysioNet request returned a 502 during development, so `fetch` now retries. A harness directory, `entries/dent-2021/.claude/.cc-writes`, appeared in the entry. I could not delete it because that edit needs approval this session cannot give, so I left it in place.
