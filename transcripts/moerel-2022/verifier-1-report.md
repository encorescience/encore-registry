**A. Outcomes**

The claims file has 16 claims, all tested and none blocked. My outcomes are 15 reproduced and 1 not reproduced. No attempt record was supplied, so I could not compare its counts.

| Claim | Outcome | Reason |
|---|---|---|
| behaviour-hit-rate | reproduced | 60.33% constant and 57.01% varied (cell 18), inside 54.86–67.06 and 52.25–63.87. The stimulus-time measure also passes (59.91, 56.90). |
| behaviour-foil-false-alarms | **not_reproduced** | 9.22% and 8.33% (cell 20), both below 10.01–12.23 and 8.90–10.88. Readings (a) and (b) coincide because events are at least 5.28 s apart (cell 16). |
| behaviour-nontarget-false-alarms | reproduced | Reading (a) gives 0.338% in both conditions, with SDs and ranges matching the paper's (cell 22). Reading (b) fails (0.265, 0.264), but one reading is enough. |
| behaviour-discriminate-colours | reproduced | Hits exceed foil responses in both conditions and in 20 of 20 participants (cell 24). |
| fig2a-cued-onset | reproduced | 84 ms under S1 and S2; the paper gives 84 (cell 28). |
| fig2a-uncued-onset | reproduced | 80 ms under S1 and S2; the paper gives 80 (cell 30). |
| fig2b-attention-onset | reproduced | 232 ms under S1 and S2; the paper gives 232 (cell 32). |
| fig2-initially-equal | reproduced | Decoding onsets are 84 and 80 ms. From 80 to 208 ms only one isolated point (132 ms) has BF > 10, and 22 of 33 points have BF < 1/10 (cell 34). |
| fig2a-cued-maintained-uncued-decreases | reproduced | Both readings hold (cell 36): (a) 99 against 53 points; (b) −1.13 cued against −1.43 uncued. The support is weak; see B3. |
| fig3a-constant-varied-onsets | reproduced | 88 and 84 ms, equal to the paper's values (cell 38). |
| fig3b-no-expectation-effect | reproduced | 110 of 124 points after 300 ms have BF ≤ 10 (cell 40). See B4. |
| fig3b-few-points-constant-stronger | reproduced | 14 of 124 points have BF > 10, within the accepted 2–61 (cell 42). |
| fig4a-attention-onset-constant | reproduced | 248 ms; the paper gives 248 (cell 44). |
| fig4b-attention-onset-varied | reproduced | 240 ms from the raw EEG, inside 208.8–255.2. The authors' preprocessed data give exactly 232 (cell 46). |
| fig4c-no-interaction | reproduced | BF > 10 only at 176 and 336 ms, which are not consecutive. BF < 1/10 at 179 of 225 points, or 159 of 200 from 0 ms (cell 48). |
| fig4c-few-points-varied-larger | reproduced | Reading (a) gives 2 points, the minimum accepted. Reading (b) gives 5 (cell 50). |

The paper's chance level is 50%. The notebook uses 50%, and the group mean before onset is 50.04% (cell 8).

**B. Problems**

1. **[affects a conclusion] The foil shortfall is unexplained, and a relevant source was not opened (cells 16–20).**
   - The non-target rates match the paper almost exactly, but foil rates are 1.6 to 1.9 points low and hit rates 0.6 to 1.1 points low.
   - The paper's scoring therefore seems to credit some targets and foils differently from `correct` in `events.tsv`.
   - Snapshot 1.1.0 has `sourcedata/sub-XX_task-tempex_events.csv` for all 20 participants. Cell 4 lists the folder, but the notebook neither uses these files nor says they were left out.
   - The outcome stands for the data tested. The cause (data version, scoring or paper error) is open and should not be attributed to the paper.

2. **[does not affect a conclusion] The longer-window variant could mislead (cell 20).**
   - A 4 s window puts both foil means in tolerance (11.22, 9.75).
   - The paper states 2000 ms, so this is not an allowed reading. The 4 s maxima (34.78, 30.61) also exceed the paper's (28.26, 25.00).

3. **[does not affect a conclusion] The "maintained" claim passes on a weak criterion (cell 36; claims file).**
   - Cued accuracy also falls after 200 ms, by 1.13 points, and drops to 50.43% by 504–796 ms.
   - The uncued decline is larger in only 11 of 20 participants, and reading (b) depends on a single 200 ms baseline sample.
   - What is supported is stronger and longer cued coding, not level coding. The conclusion should say so.

4. **[does not affect a conclusion] The "no expectation effect" claim passes on a lenient criterion (cell 40).**
   - After 300 ms the mean difference is 0.34 points, with a 95% interval of 0.16 to 0.52.
   - Three runs of consecutive points have BF > 10 (304–308, 392–400 and 544–548 ms). That would meet the paper's own two-point onset rule.
   - Most points after 300 ms are inconclusive (70), not evidence for no effect (40). This should be reported as "no reliable effect by the paper's majority rule", not as absence.

5. **[does not affect a conclusion] The "few points" interaction claim sits at its lower bound (cell 50).**
   - One fewer point under (a) would leave the claim resting on reading (b).
   - Two of the five points under (b) are before stimulus onset (−84 and −52 ms), so they cannot be effects of attention to that stimulus.

6. **[does not affect a conclusion] Some attention onsets are fragile (cells 32, 44, 46).**
   - Leaving out one participant moves the constant-ISI onset to 260 ms in 10 of 20 cases. The varied-ISI onset ranges from 216 to 240 ms.
   - All these values stay in tolerance. The 16 ms gap between ISI conditions should not be interpreted.

7. **[does not affect a conclusion] Press times are coarse (cells 12, 15).** `rt` follows stimulus onsets, so the 2 s limit is accurate only to about one stimulus. The notebook states this and runs two measures, which agree on every outcome.

8. **[does not affect a conclusion] Two participants show little or no decoding, and one has bad channels (cells 8, 14).** Participants 14 and 6 are the weak decoders; participant 20 has very noisy PO8 and AF8. Keeping them follows the paper, which mentions no exclusion or artefact rejection.

**Code checks that passed**
- `lda_loso` matched a direct leave-one-sequence-out LDA on synthetic data with no mismatches. The left-out sequence does not enter training, so I found no leakage.
- `_bf` matched brute-force integration for directional and two-sided priors.
- `onset` and `runs` behaved as specified, including S1 against S2.
- The filter kernel has the stated cutoffs (gain about 0.5 at 0.05 Hz, 0.25 at 112.5 Hz after both low-pass stages) and no time shift.
- Trial selection, conditions, windows and priors follow the claims file. Reported results derive from the loaded data; the paper's values are typed in only for comparison.

**Claims file against the paper**
- I found no misreading that changes an outcome. Quoted values and passages match the text.
- The bounds for "a few" and the measures of "maintained" and "decreases" are the registry's own, and the file says so.

**C. What I could not check**

1. **Why the foil rate is low.** Needed: the `sourcedata` CSVs compared with `events.tsv` for response, `correct` and `rt`, with hit and foil rates recomputed from them. Raw counts of hits, foils and denominators per participant would also help.
2. **The authors' code.** The OSF scripts are not in my materials, so I relied on the claims file for regularisation, priors and the choice of Bayes factor. Quoting the relevant lines in the notebook would settle this.
3. **Agreement with the authors' decoding results.** The claims file says OSF holds per-participant outputs. A comparison with `acc_theirs` would test the decoder on real data.
4. **Absolute amplitude match of the preprocessing.** `min_r` is a correlation and ignores scale. A maximum absolute difference or regression slope would show it. Decoding from both versions agrees closely, so I expect no effect.
5. **Epoch alignment beyond participant 1.** Cell 7 compares stored epochs for that participant only, at three time points. Marker checks cover all 20.
6. **The curves in the paper's figures.** No figure images were supplied.
7. **The protocol and archive pages.** `docs/` is not in the directory, so I followed the instructions in the request. I queried the OpenNeuro API for the file list and small metadata files only.
