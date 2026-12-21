I've checked the claims file against the paper, corrected six things and marked it ready for an attempt. Nothing is committed.

**Checker result:** `claims/sedlinska-2023.yaml: 17 claims, 16 quotes, 93 statistical values, 0 problems`. I ran it before and after my edits and got the same line both times. Note that the paper text is `paper/10.3389-fpsyt.2023.1164208.txt`, not `sedlinska-2023.txt`.

**Changes, by claim:**
- **ppi-stimulation-block2:** The criterion said the two-factor PPI model gives "the same effects with a different error term". PPI is the mean of RBI and PBS. So for the effects that don't involve Index, the two-factor and three-factor models give the same F and p. I corrected the text.
- **accuracy-other-effects:** The statement said accuracy was "higher on congruent than incongruent cards". Neither the text nor Supplementary Table 3 prints that direction. It now says accuracy differed by congruence, and the direction is reported, not required.
- **eeg-theta-null:**
  - The criterion also required no significant two-way interactions, which the statement and the paper's text do not claim. It now tests the three main effects and the three-way tendency, and reports the two-way interactions.
  - I added a third reading for d = 0.317 (block 3, congruent trials), because Figure 6 shows d for every block and congruence, and the text doesn't say which one gives 0.317.
- **model-pi:** The Methods list "Manipulation of controllability" as a group-level regressor, and the criterion had left it out. It now says this term coincides with block 2 and is read as the block 2 term.
- **model-temperature:** The block 2 stimulation effect is printed with a negative evidence ratio (ER ⊖ = 49.4) beside a positive MC and interval. I noted this as a misprint of the sign.

The other claims check out against the paper: statements, sources, statistics, and tolerances (the distance to the farther interval bound, or 10%). Every main finding has a claim, and none comes from outside the paper.

**Still open** (recorded in `checks`):
- The RL model's equations were lost when the paper was converted to text, and no PDF was supplied. So the model's form, the reward used in updates, the softmax form, the priors and the scale of the reported changes stay as named readings. An analysis script in OSF:73huk, if there is one, may settle them.
- The success and control ANOVAs have df (1,54), which means 56 participants, one fewer than the 57 analysed for behaviour. The paper doesn't say who is missing.
- The block 3 control effect (d = −0.933, CI [−1.240, 0.652]) looks misprinted, and the Index by Stimulation row of Supplementary Table 2 is inconsistent (F = 0.011 with p = 0.170). Neither is used as an expected value.

**Ready:** yes, `ready: true`.
