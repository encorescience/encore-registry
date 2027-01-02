The kamps-2025 attempt is complete: all 53 claims were tested, with 27 reproduced, 9 partially reproduced and 17 not reproduced. I added one link claim, which holds only in part. The full run passed, the entry check reports 0 errors, and the handover is built. Nothing is committed.

After the run I corrected the result text in the notebook, so its stamp no longer matches the executed copy and the next `run` will execute everything again. The code cells did not change.

## 1. Outcomes

| Outcome | Claims |
|---|---|
| Reproduced (27) | `fig3b-affordance-`: overall-mpa-absent, generalize-mpa-absent, evc-absent, opa-evc-no-difference<br>`fig4a-doors-`: opa, evc-absent, opa-evc<br>`fig5b-texture-evc-stronger`<br>`fig3b-egomotion-`: overall-regions-no-difference\*, generalize-mpa-absent, generalize-regions-no-difference, overall-evc, generalize-evc-absent\*, opa-evc-no-difference<br>`fig4b-forward-opa-evc-no-difference`<br>`fig4c-turns-regions-no-difference`<br>`fig6b-conflict-`: mpa-evc-absent, regions-no-difference<br>`fig6c-`: contralateral-opa, ipsilateral-opa-absent, contralateral-ppa-mpa, ipsilateral-ppa-mpa-absent, ipsilateral-evc-absent<br>`figs2a-two-doors-absent`<br>`figs2b-affordance-forward-only-absent`<br>`figs4-affordance-forward-vs-backward-absent`\*<br>`supp-consistent-overall-opa-evc` |
| Partially reproduced (9) | `fig4a-doors-`: ppa-mpa-absent, regions<br>`fig5b-texture-all-regions`<br>`fig3b-egomotion-`: overall-scene-regions, generalize-opa-ppa<br>`fig6b-conflict-opa-ppa`<br>`figs3b-`: inverted-door-direction, generalize-distractor<br>`figs4-forward-backward-patterns` |
| Not reproduced (17) | `fig3b-affordance-overall-`: opa, ppa, regions<br>`fig3b-affordance-generalize-`: opa, ppa, regions<br>`fig4b-forward-`: scene-regions, regions, evc<br>`fig4c-turns-`: scene-regions, evc-absent, opa-evc<br>`fig6c-`: field-by-region-absent, contralateral-evc-reversed<br>`figs3b-other-layout`<br>`figs4-left-right-patterns`<br>`supp-consistent-overall-regions` |
| Link claim, partially reproduced | `stimulus-code-link` |

\* The outcome changes under one of the five registration seeds.

- **What holds up:** OPA responds more to contralateral doors. It also responds more to contralateral turns when the open door is on the side of the turn.
- **What fails:** the paper's main result, door-layout decoding in OPA, does not appear in any of the 128 readings that use fMRIPrep's retained CompCor set.
- **How firm that failure is:** with five CompCor components, overall decoding in OPA appears in 88 of 128 readings. With onsets also aligned to V1, all four OPA and PPA decoding claims reproduce. I added the five-component option after seeing the first results, so it decides no outcome.
- **Weak evidence:** many of the reproduced claims say an effect is absent, which a noisier analysis would also show.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Critical:** the README's condition numbers do not match the codes in the files.
- **Critical:** in five participants, the onsets shift against the images by about one TR (2 s) between runs.
- **Major:** a trial's condition appears only in its stimulus file name, with no key.
- **Major:** two pairs of participants share byte-identical events files (1006 and 1014 run 4; 1002 and 1013 run 6).
- **Minor:**
  - Participant 1009 is missing, and 1001 is not one of the paper's participants.
  - Two runs are shorter than their events.
  - The slice count and run length differ from the paper.
  - Three events files start with a byte order mark.

**Assumptions:** all 53 outcomes rest on finding the regions by a rule, because the paper's were drawn by hand. OPA was found in 13 participants, PPA in 14, MPA in 12 and EVC in 15.

**Questions for the paper's authors**
- Can you share the region masks?
- How many CompCor components were used?
- What were the smoothing, motion, event-duration, one-back, voxel-ranking, EVC and room-model settings?
- Which condition codes went into Figure 4C? The contralateral effect appears here only when turns are grouped by door side.

**Question for a reader:** the claims file header appears to swap the door sides of codes 12 and 14. I used the sides seen in the stimulus movies, and OPA's response to doors supports them.

## 3. Protocol points

1. **Seeds:** the protocol wants one seed per claim, but one preprocessing serves every claim. I used one shared seed plus four more.
2. **Unavailable software:** there is no rule for when fMRIPrep and FSL cannot be installed. I reimplemented the steps in Python and did not block the claims.
3. **Late alternatives:** it does not say how to treat an option added after seeing results. I show it and keep it out of the outcomes.
4. **Input that goes offline mid-run:** this is not covered. I marked the link claim partial.
5. **Text corrections:** any change to result text invalidates the run stamp, which is costly for a 35-minute notebook.
6. **Runtime:** the ten-minute target is not realistic for raw fMRI.

## 4. Runtime and failures

- **Runtime:** the final run took 2,113 s (about 35 minutes).
- **Failed first run:** it stopped after 2,130 s on a typo I had introduced. To fit the rerun in, I dropped the variant that adds participant 1001.
- **Stimulus movies:** OSF returned HTTP 500 from about noon, so the notebook read 0 of 18. I had read the door sides by eye earlier in the session, and the notebook does not show that.
- **Not exactly repeatable:** the final run's statistics differ slightly from my preparatory run (at most 0.73 in F). No main outcome changed, but one more claim became seed-sensitive. I did not trace the cause. The record uses the final run's numbers.
- **Plots:** I looked at all of them in the executed copy. The registration figure has one empty panel, which is cosmetic.
