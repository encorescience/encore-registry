**Verifier report, round 2: wang-2025-02**

The claims file has 30 claims. The attempt record has 30 outcomes: 2 reproduced, 1 partially reproduced and 27 blocked. The notebook's cell indices below count from 0.

## 1. Outcomes and assumptions

- **link-authors-deposit: reproduced. I agree.** Cell 13 shows 16 of 16 areas found and 162 of 623 names matched. Cell 14 shows 106 of 106 sessions matched, 106 distinct files, and every one of the 101 days with as many files as named sessions. No assumption is involved.
- **data-scale: reproduced, assumed. I agree, with reservations.** The assumption is stated: `unit_quality` "good" over the paper's 106 sessions gives 90,324 units and 13 major divisions (cell 20). It is plausible, but the support is thin. The authors' export carries the `unit_quality` label (cell 18), but that export also holds the 145 "multi" units, so it does not show that the paper counted only "good" units.
  - Under `classification` "good" over the same sessions the count is 42,259, and the claim fails.
  - The deviation says "the claims file does not name which sessions are meant". It does: "sessions of the dataset with video". Read literally on the newest version, that is reading (iii), which gives 11 divisions and fails. Taking the paper's 106 sessions (all filmed at the time) is a defensible reading, but the record should call it a reinterpretation, not a gap in the claims file.
  - `measured: [90324, 16]` records the 16 nested area groups. The notes say the 13 major divisions "are the count to read", so it should record 13.
- **fig6e-marker-clustering: partially reproduced, assumed, seed-sensitive. I agree with the label; the assumptions are stated but only partly reasonable.**
  - **Trial set D: reasonable.** Cell 15 shows it matches the deposit's left and right trial counts in 97 of 106 sessions, and the trial numbers exactly in SC043_20200925.
  - **Marker reading (c), y of each marker: plausible.** The paper's 15 features of "3 markers times the 5 time points" (Methods) and the jaw-height trace correlating 0.998 with y (cell 15) support it. But both sources describe the activity prediction, not the choice decoder.
  - **Session AUC (f), mean of fold AUCs: plausible.** It is borrowed from the Methods' definition of the per-neuron choice AUC, a different analysis.
  - **Neither (c) nor (f) is among the readings the claims file names.** The claims file names only fig6a's readings, (a) the five-frame window and (b) the single frame, applied to the marker positions. Under those readings, with set D, the claim's seed and the pooled AUC, CH is 13.68 (cell 25), which is inside the tolerance with p = 0 and both kinds of mice. That run meets the whole criterion. Under the per-fold AUC it is 7.80.
  - **The outcome therefore depends on choices made outside the claims file.** Six of 34 runs meet the criterion. The adopted reading is above the tolerance under 3 of 5 seeds and inside under 2. Given that, "partially reproduced" (clustering and both kinds of mice robust, score not) is a fair summary. The record admits the criterion has no partial clause.
- **27 blocked claims, data_missing. I agree.**
  - Cell 4 shows 0 sessions with video in the pinned version.
  - Cell 9 shows 34 of the 106 sessions with video in the newest version, and 72 sessions from 13 mice with none in any version.
  - Cell 10 times streaming one session at 5.0 h.
  - Cell 11 shows the Drive folder is reachable but carries no DOI, and that `session_latents.pkl` is not per-trial embeddings.
  - Refusing the Drive folder rests on "protocol, author step 1.4". I cannot see the protocol, so this stands only if that step forbids unpinned inputs. The claims file calls these embeddings "the named alternative input" while also noting they are "not pinned".

## 2. Sentences the outputs do not support

- **README:** "It takes about 55 minutes, 38 of them decoding choice from the markers in 106 sessions on four processes." Cell 33 prints "notebook run time 32.2 min" and cell 23 prints "106 sessions decoded in 19.8 min". The `READINGS` comment in `map_video.py` ("about 35 min") does not match either.
- **Cell 0:** "`session_latents.pkl` and `auc_delay_data_new.pickle` are opened only to show what they hold." No cell opens `auc_delay_data_new.pickle`. The record's response that it "holds per-neuron AUCs (34,196 values)" appears in no output.
- **Blocked notes (all 27):** "26.5 ms per frame" and "about 170 h". Cell 10 prints "26.6 ms" and "about 171 h". The difference is trivial.
- **Blocked notes:** "16 arrays of 120 by 112 for each of 106 sessions". Cell 11 prints the shapes for the first session only ("first SC026_080519 -> list 16 arrays of shape [(120, 112)]").
- **Finding 2 and README:** "anno_name … is filled only for units whose classification is good (71,305 of 272,227 …)". Cell 4 shows that 71,305 is 69,453 "good" units plus the 1,852 units whose `classification` is NaN.
- **Summary (cell 32):** "The newest version has … the same `anno_name` coverage (cell `finding-newest-version`)". Cell 31 checks two sessions only. For SC065 it prints 638 of 1,968 annotated units in the newest version, but the pinned version's whole-session count for comparison is printed nowhere.
- **data-scale deviation:** "the claims file does not name which sessions are meant". The claims file says "sessions of the dataset with video" (see section 1).

Everything else I checked matches the outputs. That covers cells 16, 21 and 28 and the notes for link-authors-deposit, data-scale and fig6e:
- the six CH ranges, the 4 of 5 / 0 of 5 / 2 of 5 counts, and "6 of 34";
- 32 sessions from 10 mice, the null of 1.04 ± 0.44, and the 4 nose mice against 6 jaw mice;
- the pre-sample AUCs of 0.506 and 0.501, CH 5.26 without the 0.65 selection, and the response-epoch AUCs of 0.772, 0.742, 0.752 and 0.721;
- 97 of 106, 152 trials, 171 and 144, and the unit counts.

The record's `reason` fields restate my round-1 reasons faithfully, in my words.

## 3. Round-1 points

**Resolved:**
- Point 1: the Drive folder is checked and `session_latents.pkl` is shown (cell 11).
- Point 2: the y-only reading is run.
- Point 3: the authors' trial selection is reconstructed (cell 15).
- Point 4: the seed spread is printed and disclosed.
- Point 5: the decoder is checked against scikit-learn (cell 6).
- Points 7 and 8: the docstrings are corrected.
- Points 10 and 11.
- From section C: the per-division counts, the pre-sample chance check, and the marker half of fig6-marker-vs-embedding-decoding (cell 27).

**Remaining, bearing on a conclusion:**
- **fig6e:** the adopted reading (c, f) is outside the claims file's named readings, and one of the claims file's own readings meets the whole criterion under the claim's seed (13.68). The outcome is decided by the author's choice of reading and by the seed. It is disclosed, but the record should say plainly that one claims-file reading reproduces the claim.
- **fig6e:** the 100 ms time bins (point 9) are still a deviation. With a seed spread of up to 6.7, the coarser bins may add to the variance.
- **data-scale:** the conclusion rests on the `unit_quality` label and on reinterpreting "sessions with video" as the paper's 106. The literal reading (11 divisions) and the `classification` label (42,259 units) both fail.
- **All 27 blocked claims:** their status depends on the protocol excluding the unpinned Drive embeddings, which I cannot check.

**Not bearing on a conclusion:**
- Cell 27 computes the marker half with decoder (a) and the pooled AUC, not the reading adopted for fig6e.
- Its "second half" window runs from 0.75 to 1.35 s, past the code's 1.2 s trim.
- Finding 4 names cell 30, which shows the empty column descriptions. The water-flag handling and the delay durations it describes are shown in cell 15.

## 4. Critical findings

No finding in the attempt record is rated `critical`. I would not rate any of them critical:
- **Finding 1 (major), video missing:** cell 4 shows the problem in 0.230822.0128 and cell 9 in 0.231012.2129.
- **Findings 2 and 3 (minor):** the problems are visible from the values. Cell 4 and cells 18, 30 and 31 show them in both versions.
- **Finding 4 (minor):** I agree with the rating, with the cell-citation caveat above.
