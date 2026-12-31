# Verifier report, round 2: doi:10.1093/scan/nsab123, OPENNEURO:ds003702 v1.0.2

Cell numbers are the present notebook's, counted from 0. The claims file has 30 claims and the attempt record has 30 outcomes with matching ids: 24 reproduced, 4 partially reproduced, 2 not reproduced. All 43 code cells ran in order without error.

## 1. Outcomes and assumptions

**I agree with all 30 outcomes.**

| Claims | Outcome | Basis |
|---|---|---|
| Location accuracy (5) | reproduced | Cell 24 |
| Status accuracy (3) | reproduced | Cell 27 |
| `supp-location-rt-no-effects`, `supp-status-rt-no-effects` | partially reproduced | Cells 30 and 31: no effects, but the means are outside tolerance under reading (a), which decides |
| Experiment 2 (2) | reproduced | Cell 34 |
| `table1-avatars-humanlike` | reproduced | Cell 37 |
| `fig3-encoding-theta-up-alpha-down` | partially reproduced | Cell 45: anterior theta is -0.03 and -0.06 dB |
| `fig4a-cue-shift-theta-lower-social` | reproduced | Cell 48: P = .0206 and .0222 |
| `cue-shift-alpha-no-difference`, `eye-contact-no-difference` | reproduced | Cells 52 and 53: smallest P .068 and .078 |
| `fig4b-encoding-theta-social-lower-valid` | reproduced | Cell 56: P = .0122 |
| `fig4b-encoding-theta-nonsocial-higher-valid` | reproduced, assumed | Cell 57: P = .0432 |
| `encoding-theta-topography` | reproduced, assumed | Cell 61 |
| `encoding-theta-interaction-all-electrodes` | reproduced | Cell 64: P = .1186. The criterion is the paper's test on all 47 participants. |
| `encoding-theta-interaction-occipital` | reproduced | Cell 66: P = .030, .023 and .006 |
| Encoding alpha (3) | reproduced | Cells 69 to 71 |
| `probe-no-validity-effect` | reproduced | Cell 74: smallest P .114 |
| `supp-edan-absent` | partially reproduced | Cell 81: only cue type is significant |
| `supp-adan-cue-type`, `supp-adan-laterality-reversed` | not reproduced | Cell 82: both have the opposite sign |
| `supp-adan-no-interaction` | reproduced | Cell 82: p = .46 and .49 |

**Assumption (`assumed: true` on two claims).** The P of one tail is held against 0.05.
- It is stated in cells 0, 59, 62 and 86, the README, the helper module and both records.
- It is reasonable as the paper's reading, because the paper calls P = .044 significant.
- Its cost is now stated: about a 10% test (cell 58).
- No other outcome needs it. The occipital interaction passes .025 under readings (b) and (c).

**Claims file.** I found no misreading of the paper. One statement in its opening comment conflicts with the attempt record (section 3, point 1).

## 2. Sentences against the outputs

The numbers in the "Result" conclusions, the Summary, the README and the notes match the outputs, except for the following.

**Not supported, or overstated**
1. **Cell 85:** "In either case the lateral frontal signal in this window also holds eye position and the filter's leak of signal from after the items appear, shown in the data check".
   - Cell 18 shows the leak from about 3.1 s and tests it at 3.3 to 3.5 s. That covers the window for time zero at 3.0 s.
   - With time zero at 2.5 s the window is 2.8 to 3.0 s, which cell 18 uses as its baseline. Nothing is shown there, so "in either case" should go.
2. **Cell 86:** "It is complete enough to repeat nearly every test, with P values close to the printed ones."
   - This is not true of the ERP tests. For example, EDAN cue type has p = 4e-10 against the printed .162 (cell 81).
   - The alpha interaction is also only .141 to .199 against the printed P > .20 (cell 71).
3. **Finding 7:** "The files' processing history lists trials rejected by eye only for those three, 10 each for sub-02 and sub-07".
   - The number is right, but it reads as if main trials were removed.
   - Cell 13 shows 94 + 122 and 122 + 74 raw cue onsets, 10 practice trials included in each count. That leaves 196 and 176 main trials, and all of them are kept.
   - The 10 rejected trials are therefore not main trials. Only sub-36 lost main trials by eye.
4. **Cell 86:** "two because the recording stops early". Cell 13 shows only that the raw files hold no more trials of that block, which is how finding 3 puts it.

**Incomplete in a way that matters**

5. **`supp-edan-absent` note:** "Under the variant with time zero at 2.5 s ... the cue type effect shrinks to F = 6.2 and 3.6 (printed 2.0)."
   - It omits that the cue type by laterality interaction becomes significant there (F = 6.43, p = .015; F = 8.71, p = .005; cell 81).
   - Under the criterion that would be "not reproduced". The note gives only the part of the variant that moves toward the paper. Cell 85 omits it too.
6. **`fig4a-cue-shift-theta-lower-social` note:** "It passes both 0.05 and 0.025."
   - This is true of the main test only. P is .036 and .031 without trials over 100 and 50 uV, and .029 without sub-20 (cell 78). These are not in the note.
   - It is also .032 with no minimum of neighbours, which the note does give.

**Trivial**
- **Cell 67 and the interaction note:** "at 0.089 or more". The value is .0886 (cell 65).
- **Cell 8:** "0.05 appears only in the calls that plot clusters". This holds for `cfg.alpha`; `cfg.clusteralpha = 0.05` is in all 13 tests (cell 7).
- **"One cluster" in several notes:** this means one significant cluster. Cells 48, 56, 57, 69 and 70 print others.

**My round-1 reasons.**
- They are in my own words. Every table reason is verbatim, and the added "Problem" text is excerpted from my report.
- One excerpt lost its premise. For the non-social theta claim, "The deposited file is therefore probably not the one used" follows the P = .068 sentence. My reason was that `neighbours.mat` gives PO5 and PO6 no neighbours although the paper's cluster lists both. That sentence should be restored.
- The excerpt of problem 4 leaves out my main point, that the paper's ERP windows very probably fell 500 ms too early. It is attached to the cue type claim only.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Tail of the cluster P | Resolved. The script lines are printed (cell 7) and the null rates are 10.0% and 4.0% (cell 58). |
| 2. Neighbour settings | Resolved. The variant and the likely different file are stated (cells 57 and 59). |
| 3. Reaction-time summary | Resolved. Cell 32 and both notes say it. |
| 4. ERP time zero | Resolved as far as the dataset allows. No deposited script has ERP code (cell 7), and the variant decides nothing. See points 1 and 2 below. |
| 5. Filter leakage | Resolved for the 3.0 s window. The wording for 2.5 s is wrong (section 2, item 1). |
| 6. Wavelet smear | Resolved (cells 49 and 50). |
| 7. Wrong condition codes | Resolved. Recoding changes P by less than .01 (cell 78). |
| 8. Truncated blocks and noisy trials | Resolved. The reruns revealed the dependence on sub-02, which is reported prominently. |
| 9. Cue direction | Resolved. 10,395 of 10,399 trials agree, and the other four are among the miscoded ones (cell 10). |
| Unseen: script text, ratings read-me | Resolved (cells 7 and 37). |
| Unseen: agreement with FieldTrip | Partly resolved. MNE-Python agrees within .15 dB for one participant and finds the same clusters in four tests (cell 42). The common threshold and the minimum of neighbours remain unchecked, and this is stated. |

**What remains that bears on a conclusion**
1. **ERP data on OSF (EDAN and ADAN claims).**
   - Finding 8 says the ERP data "are not in its file list". The claims file's opening comment says the OSF project "holds ... ERP data" and that its file list was read. The supplement also says the data are there.
   - No notebook output settles this, and I did not check OSF. If the file exists, it could settle the time zero. The author should print the file list and correct whichever statement is wrong.
2. **The EDAN note** should give the significant interaction at 2.5 s (section 2, item 5).
3. **Other claims of absence.** One participant carried the absent theta interaction. The cue-shift alpha, eye contact, alpha interaction and probe tests were not rerun without sub-02 or the noisy trials. Their outcomes stand on the paper's test, but their robustness is unknown.

None of these changes an outcome on the present evidence.

## 4. Critical findings

**No finding is rated `critical`, and I would not raise any to it.** No finding gives `versions` or `fixed_in`.

The two that come closest are:
- **Finding 1, filter leak (`major`, output `finding-filter-leak`, cell 18).**
  - The cell shows what is stated: 0.23 against 4.19 uV, p = 7.3e-07. The raw signals are alike until 3.5 s, and the filter creates the difference in all eight participants.
  - `major` is right. It can change an analysis of the cue period, but it is a processing effect, the band-pass is documented in the deposited script (cell 7), and the raw recordings are available.
  - "Two-pass" is the FieldTrip default. The printed script lines do not state it.
- **Finding 2, first stick trial (`minor`, output `finding-first-stick-trial`, cell 12).**
  - The cell shows the seven trials and the three with wrong validity. The count of 10,392 of 10,399 is in cell 10.
  - These are wrong labels. However, they affect one trial in each of seven participants, the behaviour table exposes them, and they change no result (cell 78). `minor` is right.
