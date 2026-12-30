## 1. Outcomes

The claims file has 30 claims and the attempt record has 30 outcomes, in the same order: 16 reproduced, 10 partially reproduced, 3 not reproduced, 1 blocked. The notebook's summary and the README table match the record. **I agree with all 30.**

These need comment:

| Claim | Stated | My view |
|---|---|---|
| gpm-terrain-cluster | reproduced, seed_sensitive | Agree, which changes my round-1 answer. d = 1.332 is inside 1.098–1.342 by 0.01, and three of five seeds exceed it (cell 52). I accept the first-seed rule because the sensitivity is flagged and stated. The protocol was not among my files. |
| gpm-terrain-effect | reproduced | Agree, fragile (cell 49). |
| gpm-no-task-effect | reproduced | Agree, fragile: significant in 4 of 12 variants (cell 55). |
| gpm-no-interaction | reproduced | Agree, fragile (cell 58). See section 2, item 2. |
| supp-pipeline-comparison | not_reproduced (I had partial) | Agree. D exceeds E on both readings (3.09 against 2.54, and 5.45 against 4.14; cell 103). Three of five clustering seeds say the same. |
| supp-dipolar-clustering-similar | partially_reproduced (I had reproduced) | Agree. The windows are −0.035 and +0.111 dB (cell 106). |
| gait-detection-accuracy | blocked | Agree, data missing. |

**Assumptions (`assumed: true`).** There are five. All are stated in the deviations and are reasonable.
- terrain-cluster-topography (unsigned difference): the signed reading reverses the outcome, and this is stated.
- terrain-cluster-sources (sensorimotor mean above the whole-cortex mean).
- ersp-beta-sources (parietal lobe highest after attenuation). This is a strict reading of "persisted".
- gpm-cz-spectra-high-frequency-reduction (10% limit).
- gpm-beta-topography (neck mean above the median channel). This part holds, so the partial outcome comes from Oz instead.

**Seeds not described exactly**
- Pipeline D's clustering in supp-pipeline-comparison uses the seed of supp-dipolar-clustering-similar (`seeds_`, cell 101), not the claim's own. The response to my round-1 point says "under the claim's seed".
- For D, seeds +0 and +4000 give identical results, so there are four distinct results, not five.
- In gpm-terrain-cluster, d varies with the channel-rejection seed, which belongs to gpm-cz-pattern-all-conditions. Cell 53's "the claim's own seed" is therefore loose, though the deviations state it correctly.

**Claims file against the paper**
- All quotes are in the paper's text.
- One error remains from round 1 (B5). The gpm-terrain-effect criterion gives the authors' defaults as "a two-sided test at 0.05 overall". Their code thresholds a one-tail p at 0.05. No main outcome depends on it.

## 2. Sentences the outputs do not support

**Bearing on a conclusion**

1. **Cell 50, and the same note in the record:** "With both clocks corrected, no cluster is significant in the 15 recordings".
   - This holds only for the test on participant means. In the same row of cell 49, the 38-pair test gives p = 0.014 at 20–28 Hz, 3–15%, which is the beta cluster.
   - The omission also affects the Summary ("Once their clocks are corrected it is no longer significant in the 15 recordings", cell 108), the README ("the terrain effect on beta power is no longer significant") and finding 2.
   - Each should name the test and give the 38-pair result.

2. **Cell 59 and its note:** "The usual interaction finds none either (p = 0.173)".
   - This is true of the main sample only. Cell 58 shows the usual interaction significant on the paper's 19 folders (p = 0.04), and with the released code's settings there (p = 0.001). Neither is mentioned.

3. **Cell 108:** "the absence of an interaction does not hold with 19 different people".
   - Cell 59 itself says a significant result in this contrast "is no interaction". The usual interaction in that sample has p = 0.512 (cell 58). The sentence should say that the test as written becomes significant.

4. **Cell 108:** "With the lost recordings restored from 1.0.0 … `terrain-cluster-topography` would be [reproduced]". Also cell 65: "With 19 people and the deposited events … Cz comes first on both readings".
   - This holds only with the Methods' settings. With the released code's settings I1 comes first, and with corrected clocks I2 does (cell 64).

5. **Cell 107 and its note:** "At Cz in the main analysis both windows are above 0 … where the supplement says the increase is not visible".
   - This misreads the supplement. Section 3 says the pattern of pipeline D is not visible when D is projected back to Cz. For pipeline E, section 2.6 says beta "increased during single support". The positive values at Cz agree with the supplement.

**Not bearing on a conclusion**

6. **Cell 37 and its note:** "With the four restored recordings the ranges are exactly those of the paper".
   - Three are restored for behaviour. The events of sub-019 come from 1.0.2 (cell 13). Cell 12 has the same slip.
   - "the 19 folders of 1.0.2 do not reach the lowest counts" is true only of the two dual-task conditions (212 against 206, and 168 against 160; cell 36).
7. **Cell 104, its note and the C/D code finding:** "C and D stay close to the data without attenuation (distances 0.40 and 0.98)".
   - This is fair for C. D's 0.98 equals pipeline A's 0.99 (cell 103).
8. **Cell 43 and its note:** "the rewritten step gives the same shares of windows as a line by line port".
   - This was checked on sub-001 only (cell 40), and the sentence should say so.
9. **Cell 28 and its note:** "as a few long or short strides weigh heavily in this measure".
   - No output tests this explanation.
10. **Cell 34 and its note:** "nor in any other sample (smallest p 0.16)".
    - The 0.16 is from the authors' file. The smallest p computed here is 0.19 (cell 33).
11. **Cell 107 and its note:** "in the first version … it had more components".
    - No output shows this. The text does say that version was not run here.
12. **Cell 108:** "passes it under three of five seeds".
    - This can be read as meeting the tolerance. "Exceeds" would be clear.
13. **README:** "It takes about 45 minutes".
    - Cell 109 prints 35 min.
14. **README:** "Checks made on the data: … amplitudes".
    - The data-check cells print amplitudes for sub-018 only (cell 6).

I found no other unsupported sentence in the conclusions, Summary, README or notes. Statements about the authors' code rest on the source, not on outputs.

**My round-1 reasons in the record.** They are in my words, joined from sections A and B, with short linking phrases such as "It called the outcome fragile". The meaning is kept. Two parts are missing:
- Under terrain-cluster-topography, that the 19 restored people change it to reproduced (B2).
- Under eeg-preprocessing-yield, that the rejection "feeds every EEG result" (B4).

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 gait clocks | Mostly resolved. Leave-one-out, exclusion and per-condition checks were added (cells 9, 49). The 38-pair result is still missing from the text (item 1). |
| B2 sample | Resolved, apart from the wording in items 3 and 4. |
| B3 seed dependence of d | Resolved by the flag and the text. |
| B4 channel rejection | Resolved as far as possible. `clean_artifacts.m` (current master) does pass 0.5, so my round-1 statement that the function followed the defaults was wrong. The mean falls from 4.3 to 3.3, still above 2.5. The rest is unexplained, and this is stated. |
| B5 one-tail p | Resolved in the notebook and record. The claims file is unchanged. |
| B6 pipelines C and D | Resolved. I re-read the script: `pop_subcomp(EEG, find(kpClust), 0)` is as described, and the computed `rmClust` is not passed to that call. |
| B7 signed topography | Resolved. |
| B8 ICA convergence | Resolved. The gradient is below 0.001 in all 19 recordings (cell 40). |
| B9 ERSP code faults | Resolved (cell 77). The "zapline output unused" row also includes the 2 Hz high-pass, as its label says. That filter alone changes little. |
| Section C checks | ASR, channel order, clock correction and the undoubled p are done. IClabel, dipole fits and clustering remain untested, and this is stated. |

**What remains that bears on a conclusion**
- The text changes in items 1 to 5. None changes an outcome.
- The unexplained excess of rejected channels, which feeds every EEG result.
- The untested dipole and clustering steps. The two supplement outcomes rest on clusters of 7 or 8 components, against 14 in the paper.

## 4. Critical findings

Two findings are rated `critical`, numbers 1 and 2.

**Finding 1, three recordings deposited twice: `critical` is right.**
- The cell it names (`finding-duplicate-recordings`, cell 4) shows it. There are 19 EEG files and 16 distinct checksums in 1.0.2, with the three pairs as stated.
- The same cell shows the differing participant entries, and the gender and age matches to sub-07, sub-08 and sub-13 of 1.0.0.
- Version: 1.0.2 is right. The cell prints no repeats in 1.0.0 or 1.0.1. No `fixed_in` is given, which is correct.
- One recording is deposited as two people, and nothing in the files says so.

**Finding 2, gait events of sub-011 and sub-017 off the EEG clock: `critical` is right.**
- The cell it names (`finding-gait-event-clock`, cell 9) shows it for 1.0.2:
  - Overall locking rises from 0.14 to 0.74 in sub-011, and from 0.01 to 0.78 in sub-017.
  - The shifts are −0.60 and −0.92 s in sub-011, and −4.73 and −1.13 s in sub-017, with a drift of 0.36%.
- Its last sentence, on the terrain effect, is shown by cell 49 and not cell 9. It holds for the participant-mean test only (item 1).
- Versions are only partly shown by the outputs:
  - 1.0.0: cell 9 shows that sub-17 has the same right heel strikes as sub-011. It does not show that the EEG is the same.
  - 1.0.1: nothing is printed about this problem.
  - "sub-017 is new in 1.0.2" is not printed either.
- I checked the file listings through the OpenNeuro API. The EEG of sub-011 has the same identifier as sub-17 in 1.0.0 and 1.0.1, sub-17's events file is the same in both, and the EEG of sub-017 is in neither.
- The version list is therefore correct, but 1.0.0 and 1.0.1 have one affected recording, not two. The notebook should print this, and the finding should say it.
- No `fixed_in` is given, which is correct.

I would not raise any other finding to `critical`. The truncated sub-019, the 73 channels of sub-018 and the disordered events of sub-006 and sub-008 are visible on reading or checking the files, so `major` fits.
