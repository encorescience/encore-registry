# Reproduction attempt `sable-meyer-2026-01` (protocol pilot-21)

The entry ran cleanly from its lock file, the checks give 0 errors, and the handover is written. Of 55 claims, 25 are reproduced, 15 partially reproduced, 11 not reproduced and 4 blocked. Nothing is committed or pushed.

**Errors left in the entry text.** I found these after the final run. Fixing them would have needed another 84-minute run, and there was no time.
- **`meg-decoding-separate-training`:** the notebook says peak r 0.12 and AUC 0.508, but the run printed 0.096 and 0.509. The outcome is the same and the record has the right values.
- **`loc-adults-left-aips-subthreshold`:** the notebook gives the wrong reason. The claim fails because no cluster lies close enough to the reference places, not because the cluster survives correction. The record has the right reason.
- **README table:** Experiment 1 has 7 claims, not 8. The number, word, face, tool and house row has wrong counts, and some fMRI claims have no row.

## 1. Outcomes

A = rests on an assumption. S = changes with the random seed.

| Claim | Outcome |
|---|---|
| `exp1-mds-geometric-regularity`, `exp1-models-uncorrelated`, `exp1-geometric-model-dominates`, `exp1-other-cnns`, `exp1-unnamed-shapes`, `exp1-dino-behavior` | Reproduced |
| `exp1-skeleton-models` | Reproduced (A) |
| `int-behavior-link`, `int-above-chance`, `int-response-times`, `int-shape-effect`, `int-regularity-correlation`, `int-hard-version-two-shapes`, `meg-participants-intruder-task` | Reproduced |
| `loc-ventral-reduction`, `loc-cross-age-rois`, `loc-including-chinese`, `loc-three-shapes-over-words-numbers`, `loc-ppa-no-shape-preference` | Reproduced |
| `loc-children-aips` | Reproduced (A) |
| `int-regularity-network-adults`, `rsa-fmri-geometric-adults` | Reproduced |
| `meg-oddball-decoding`, `meg-decoding-regularity`, `meg-rsa-geometric-later` | Reproduced |
| `loc-adults-aips-pitg`, `loc-cluster-table`, `loc-number-shape-pattern-similarity` | Partially reproduced (A) |
| `loc-published-math-rois`, `loc-three-shapes-over-words`, `loc-vwfa`, `int-localizer-rois-difficulty` | Partially reproduced |
| `rsa-fmri-children`, `rsa-fmri-dino` | Partially reproduced |
| `meg-rsa-cnn-early`, `meg-erp-reference-oddball` | Partially reproduced |
| `meg-rsa-skeleton`, `meg-rsa-dino` | Partially reproduced (source part not tested) |
| `meg-rsa-unnamed-shapes`, `meg-erp-regularity` | Partially reproduced (A) |
| `loc-adults-left-aips-subthreshold` | Not reproduced (A) |
| `loc-number-rois-respond-to-shapes` | Not reproduced (A, S: p 0.047 to 0.059) |
| `loc-ffa-tool-no-shape-preference` | Not reproduced (shapes give less activation, never more) |
| `int-regularity-children-vmpfc`, `int-adult-rois-in-children` | Not reproduced |
| `rsa-fmri-cnn-adults`, `rsa-fmri-overlap`, `rsa-fmri-cluster-table`, `rsa-fmri-skeleton` | Not reproduced (A) |
| `meg-outlier-latency`, `meg-decoding-separate-training` | Not reproduced |
| `loc-stimuli-matched` | Blocked: `data_missing` |
| `meg-source-cnn`, `meg-source-geometric` | Blocked: `not_runnable` (they need FreeSurfer surfaces) |
| `meg-rsa-vit-convnext` | Blocked: `methods_underspecified` |

With the confounds the Methods describe, two of the four fMRI similarity claims marked not reproduced become partial (`rsa-fmri-overlap`, `rsa-fmri-cluster-table`). `rsa-fmri-skeleton` becomes reproduced, and `rsa-fmri-cnn-adults` matches on the right side.

## 2. Findings, assumptions and questions

**ds006010, major**
- The harder intruder task is missing.
- The events files do not give the intruder's side or whether answers were correct.
- All 141 unanswered trials are missing from the events, and 31 runs are short.
- Three BOLD runs have no events file.

The authors' table on GitHub supplies the behavior, and all 4599 trials found in both sources match.

**ds006010, minor**
- sub-325 has no key presses.
- The files name a Prisma scanner, and the paper a Tim Trio.
- Head motion reaches 17 mm in sub-313.

**ds006012, minor**
- No MEG sensor is marked bad, although 6 to 11 are flat or noisy in every run of each participant.

**Paper**
- The "t" values in Appendix 1, table 1 behave like z scores.
- The text calls the face area's response to shapes both the lowest and not different from other categories.

**Main assumptions**
- The fMRI confounds are those in the code, not those in the Methods.
- Crossnobis distances use no noise normalization.
- A printed cluster counts as found when a significant cluster here covers its peak.
- My own fMRI and MEG preprocessing replaces fMRIPrep and the authors' MEG pipeline.

**Questions for the authors**
1. Which confounds entered the fMRI models?
2. Which noise covariance was used for crossnobis, in fMRI and in MEG?
3. Were the skeleton models tested alone or together with the geometric model?
4. Was the evoked-response predictor the feature count (text) or the online error rate (code)?
5. Which ViT and ConvNeXT models, layer and distance were used?

I asked no reader any questions.

## 3. Protocol points

1. **Link claims:** dependents should list a new link claim, but existing claims may not be changed. I added `int-behavior-link` and left the others alone, so the dependency is not recorded.
2. **Fixed conclusions:** they are written before the final run, and any edit makes that run stale. There is no rule for a number that shifts, so I corrected the record and left the notebook.
3. **Empty `measured` values:** there is no way to say "no matching cluster". I gave the value at the printed peak and said so.
4. **`measured` under several readings:** it is unclear which reading it should use. For `rsa-fmri-cluster-table` the values come from a variant, while the outcome uses the main reading.
5. **Partly tested claims:** there is no state for a claim whose sensor part was tested and source part was not. I used "partially reproduced" and said so.
6. **Near misses:** some criteria turn on a p close to 0.05. I applied them as written and reported the range over five seeds.

## 4. Runtime and failures

- **Final run:** 84 minutes (behavior 67 s, fMRI 47 min, MEG 35 min), with no cell errors.
- **MEG sources:** a substitute source analysis worked on a few participants but was dropped because it would have added about an hour.
- **Plots:** I looked at every plot in the executed copies, as contact sheets and not one by one. None is broken, but a few MEG legends overlap curves or bars, and two fMRI panel titles touch.
- **Not done:** I did not read `docs/design.md`.
