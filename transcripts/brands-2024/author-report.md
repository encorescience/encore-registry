The `brands-2024` attempt is finished: all 30 claims were tested, 26 reproduced and 4 partially reproduced, with none blocked. The entry check gives 0 errors, both notebooks pass from a clean environment, and the handover is built. I have not committed or pushed anything.

## 1. Outcomes

"Assumed" means the outcome rests on a method choice the paper leaves open. "Seed" means one of the five seeds gives a different outcome.

| Claim | Outcome | Flags |
|---|---|---|
| electrodes-visually-responsive | reproduced (80 = 17, 15, 48, against 79 = 17, 15, 47) | |
| electrodes-category-selective | **partially** (26, 8, 1 against 26, 12, 6) | assumed |
| fig3c-category-scaling | reproduced | |
| s1a-dn-against-two-channel | **partially** (DN beats L+Q, but not A+S in V1-V3) | |
| fig4a-transient-sustained | reproduced | |
| fig4b-time-to-peak | reproduced | |
| fig4c-fwhm | reproduced | assumed |
| fig4c-fwhm-grows-with-duration | reproduced | |
| fig4c-lotc-more-sustained-than-votc | reproduced | seed |
| fig4-dn-predicts-response-shape | reproduced | |
| s2-single-stimulus-independent-of-preference | reproduced | |
| fig5a-repetition-suppression | reproduced | |
| fig5b-second-response-shape | reproduced | assumed |
| fig6a-recovery-at-longest-isi | reproduced (84.8, 69.8, 71.9%, against 88, 71, 73%) | |
| fig6b-average-recovery | reproduced | assumed, seed |
| fig6c-long-term-recovery | reproduced | |
| fig6-dn-predicts-recovery | reproduced | |
| fig6b-dn-underestimates-suppression | reproduced | |
| s4-s5-area-differences-by-preference | reproduced | |
| fig7ab-slower-normalization | reproduced | |
| fig7c-tau1 | reproduced | |
| fig7c-exponent | **partially** (higher in VOTC only, by 0.01) | assumed |
| fig8-preferred-long-term-recovery | reproduced | |
| fig8c-difference-at-long-isi | reproduced | |
| fig8-dn-predicts-preference-effect | reproduced | |
| fig8c-dn-overestimates-nonpreferred-recovery | reproduced | |
| s7-s8-preference-effect-by-threshold | reproduced | |
| fig9-lingering-normalization-preferred | reproduced | |
| s1bc-two-channel-response-shape | **partially** (width holds, offset response does not) | assumed |
| s1d-two-channel-recovery | reproduced | assumed, seed |

## 2. Dataset, assumptions and questions

**Checks that passed:** trial, run and electrode counts, exclusions, epochs and stimulus timing agree with the paper in all four patients. The trial labels line up with the recording in all 27 runs.

**Problems in the data**
- **Critical:** 33 of 85 rows in the authors' visually responsive electrode list carry another electrode's x, y, z, up to 142 mm off.
- **Major:** the stored model values for Figure 8 and S7 and S8 Figs are not those in the figures (0.54 and 0.55, against about 0.68 and 0.80 in Figure 8D).
- **Minor:**
  - The model input files leave out some valid trials.
  - 13 runs have the TaskName "prf".
  - The electrode lists have rows the README does not describe.
  - One file is all zeros.
  - Three electrodes sit at a placeholder position.

**Problems in the paper or its code**
- The text and Figure 7C disagree on the exponent n.
- The code never fits the shift, and its L+Q model has no quadratic channel. With one, DN's lead over L+Q is no longer significant at 0.01.
- The category-selective counts come from the code's rule, which I recovered exactly, and not from the rule in the Methods.
- Area is partly confounded with patient. In sub-p14, the only patient with many V1-V3 electrodes, LOTC does not peak later or recover less than V1-V3.

**Assumptions**
- The authors' electrode list is the paper's selection. This decides fig4c-fwhm, fig6b-average-recovery and s1d.
- Category-selective electrodes are chosen from within the 79.
- The code's summed residual is used for the exponent.
- Decay of the second response is measured as the area after the peak.
- The A+S offset response is judged at the 533 ms stimulus.

**Questions for the paper's authors**
1. Which residual was intended, was the shift meant to be fitted, and which fits are in Figure 7C?
2. Which rules gave the 79 electrodes and the 26, 12 and 6?
3. Is the running average for the first response intended?
4. How were the decay of the second response and the offset response measured?

**Questions to a reader:** none. I found no place where the claims file misreads the paper.

## 3. Protocol points

1. **Which residual is the main one.** Reader step 2 says to follow the code where the Methods are open, but the claims file lists the code's residual second. I ran both and used the code's only where the outcomes differed.
2. **An incomplete reading.** The protocol does not say how to weigh a reading known to be incomplete, such as the atlas-only set without the six hand-assigned electrodes. I treated it as a full reading and marked the outcome assumed when it differed.
3. **`seed_sensitive` with several readings.** It is not defined which reading it refers to. I applied it to the main reading and put the others in the notes.
4. **Five seeds for slow fits.** Five fold draws under both residuals would have passed 60 minutes. The summed residual has one draw with five bootstrap seeds.
5. **Severity of silent but small errors.** The table does not cover data that are wrong with nothing showing it but little effect. I rated the model input files minor and gave the size of the effect.
6. **Text edits force a full re-run.** Correcting one sentence, even in the README, makes the executed copies stale, which cost 43 minutes here.
7. **Criterion against statement (S1B).** The data also show a small bump after 533 ms, so the criterion fails even though the model's bump in LOTC is about 14 times larger. I applied the criterion as written and said so in the notes.

## 4. Runtime and failures

- The main notebook takes 6.4 minutes and the cross-validation notebook 36 minutes. I split them so each stays under the limit.
- The full entry was run twice. The second run added a stronger check of the trial labels and corrected three sentences; all results were identical.
- No model fit failed, but 79 of 81 DN fits with the code's residual stopped at the 500-evaluation limit.
- During development, a bug in my scoring marked Figure 4A as partial. I fixed it before the full runs.
- The untracked `scripts` and dotfiles in `git status` are sandbox placeholders, not part of the entry, and should not be committed.
