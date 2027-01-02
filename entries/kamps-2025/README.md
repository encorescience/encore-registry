# Kamps, Chen, Kanwisher & Saxe (2025) from OpenNeuro ds005783

Tests the findings of [Kamps et al. (2025)](https://doi.org/10.1162/imag_a_00424) on
[ds005783, snapshot 1.0.1](https://doi.org/10.18112/openneuro.ds005783.v1.0.1), the raw fMRI runs of
a scene localizer and of an experiment with movies of walking through rooms. The dataset holds 15 of
the paper's 16 participants. The paper names another dataset (ds005374), which is an unrelated study.

Of the paper's 53 claims, 27 are reproduced, 9 are partially reproduced and 17 are not reproduced under the main reading. OPA responds more to contralateral doors, and more to contralateral turns toward a door than away from it, as the paper reports. The pattern analyses of door layout do not give an effect in OPA or PPA. Many of the reproduced claims state the absence of an effect, which a noisier analysis also gives.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The failures on door-layout patterns depend on two choices. With five CompCor components in place of the retained set, overall decoding in OPA is significant in 88 of 128 readings. With five components and each run's onsets moved to V1's best lag, the claims on decoding in OPA and PPA are all reproduced. Neither choice is stated in the paper, and both were examined after the main reading had been fixed and seen, so they do not decide the outcomes.

**Door sides of two conditions.** The stimulus movies and the paper's Figure 2 disagree on codes 12 and 14. In the movies, code 12 turns right toward an open door and code 14 turns right toward the painting, in all eight rooms, and Figure 2 shows the reverse. A reader confirmed that the claims file gives Figure 2 correctly, so no claim changed. The main reading uses the movies, which are what participants saw, and Figure 2's sides are a variant. They change the outcome of 8 of the 17 claims that use the door side of a turn. OPA's greater response to contralateral turns toward a door appears in 256 of 256 readings with the movies' sides and in 0 with Figure 2's.

**Differences from the paper's method.** Preprocessing is done in Python and not with fMRIPrep and FSL. The regions come from a rule and not from hand-drawn clusters. One of the paper's 16 participants is not in the dataset. Fewer participants have each region than in the paper. The choices the paper leaves open are fixed as described in the header, with all alternatives shown.

**About the dataset.** The README's condition numbers do not fit the files. A trial's condition is only in its stimulus file name. In five participants the onsets and the volumes differ by about one repetition time between runs. Two pairs of participants share an identical events file. Participant 1009 is absent, and 1001 is not one of the paper's. Two runs are shorter than their events.

Every outcome rests on an assumption, because the paper's regions were drawn by hand and are found by
a rule here.

| Claim | Outcome |
|---|---|
| The condition codes in the dataset's stimulus file names can be given their content (which side has the open door, and how the camera moves) through the paper's own stimulus movies. (`stimulus-code-link`) | Reproduced |
| Activity patterns in OPA carry information about navigational affordances. Patterns are more similar between conditions with the same door layout (left, right or both) than between conditions with different layouts. (`fig3b-affordance-overall-opa`) | Not reproduced |
| Navigational affordance decoding over all condition pairs is also significant in PPA, with a smaller effect than in OPA. (`fig3b-affordance-overall-ppa`) | Not reproduced |
| Navigational affordance decoding over all condition pairs is not significant in MPA. (`fig3b-affordance-overall-mpa-absent`) | Reproduced |
| Overall navigational affordance decoding differs between the scene regions and is stronger in OPA than in PPA and in MPA. (`fig3b-affordance-overall-regions`) | Not reproduced |
| Affordance decoding in OPA generalizes over ego-motion. It holds when only pairs that differ in motion direction (forward against backward) are compared. (`fig3b-affordance-generalize-opa`) | Not reproduced |
| Affordance decoding that generalizes over ego-motion is also significant in PPA, with a smaller effect than in OPA. (`fig3b-affordance-generalize-ppa`) | Not reproduced |
| Affordance decoding that generalizes over ego-motion is not significant in MPA. (`fig3b-affordance-generalize-mpa-absent`) | Reproduced |
| Affordance decoding that generalizes over ego-motion differs between the scene regions and is stronger in OPA than in PPA and in MPA. (`fig3b-affordance-generalize-regions`) | Not reproduced |
| OPA responds more when an open doorway, and not a painting, is in the contralateral visual field. (`fig4a-doors-opa`) | Reproduced |
| A greater response to contralateral doors than paintings is not significant in PPA or in MPA. (`fig4a-doors-ppa-mpa-absent`) | Partially reproduced |
| The preference for contralateral doors differs between the scene regions and is stronger in OPA than in PPA and in MPA. (`fig4a-doors-regions`) | Partially reproduced |
| Navigational affordance decoding is not significant in EVC, over all pairs or when generalizing over ego-motion. (`fig3b-affordance-evc-absent`) | Reproduced |
| Affordance decoding in OPA does not differ significantly from that in EVC, over all pairs or when generalizing over ego-motion. (`fig3b-affordance-opa-evc-no-difference`) | Reproduced |
| A greater response to contralateral doors than paintings is not found in EVC. (`fig4a-doors-evc-absent`) | Reproduced |
| The preference for contralateral doors over paintings is stronger in OPA than in EVC. (`fig4a-doors-opa-evc`) | Reproduced |
| Activity patterns carry information about room texture (which of eight room types was shown) in EVC and in all three scene regions. (`fig5b-texture-all-regions`) | Partially reproduced |
| Sensitivity to room texture is stronger in EVC than in OPA, PPA and MPA. (`fig5b-texture-evc-stronger`) | Reproduced |
| Activity patterns carry information about ego-motion direction (forward, backward, left turn, right turn) in OPA, PPA and MPA. (`fig3b-egomotion-overall-scene-regions`) | Partially reproduced |
| Overall ego-motion decoding does not differ significantly between OPA, PPA and MPA. (`fig3b-egomotion-overall-regions-no-difference`) | Reproduced |
| Ego-motion decoding that generalizes over door layout is significant in OPA and in PPA. (`fig3b-egomotion-generalize-opa-ppa`) | Partially reproduced |
| Ego-motion decoding that generalizes over door layout is not significant in MPA. (`fig3b-egomotion-generalize-mpa-absent`) | Reproduced |
| Ego-motion decoding that generalizes over door layout does not differ significantly between OPA, PPA and MPA. (`fig3b-egomotion-generalize-regions-no-difference`) | Reproduced |
| OPA, PPA and MPA each respond more to forward than to backward ego-motion. (`fig4b-forward-scene-regions`) | Not reproduced |
| The preference for forward over backward ego-motion differs between the scene regions and is stronger in OPA than in PPA and in MPA. (`fig4b-forward-regions`) | Not reproduced |
| OPA, PPA and MPA each respond more to turns toward the contralateral than toward the ipsilateral visual field. (`fig4c-turns-scene-regions`) | Not reproduced |
| The preference for contralateral turns does not differ significantly between OPA, PPA and MPA. (`fig4c-turns-regions-no-difference`) | Reproduced |
| Overall ego-motion decoding is significant in EVC. (`fig3b-egomotion-overall-evc`) | Reproduced |
| Ego-motion decoding is not significant in EVC when it must generalize over door layout. (`fig3b-egomotion-generalize-evc-absent`) | Reproduced |
| Ego-motion decoding does not differ significantly between OPA and EVC, overall or when generalizing over door layout. (`fig3b-egomotion-opa-evc-no-difference`) | Reproduced |
| EVC also responds more to forward than to backward ego-motion. (`fig4b-forward-evc`) | Not reproduced |
| The preference for forward motion does not differ significantly between OPA and EVC. (`fig4b-forward-opa-evc-no-difference`) | Reproduced |
| EVC shows no significantly greater response to contralateral than to ipsilateral turns. (`fig4c-turns-evc-absent`) | Not reproduced |
| The preference for contralateral over ipsilateral turns is stronger in OPA than in EVC. (`fig4c-turns-opa-evc`) | Not reproduced |
| Activity patterns in OPA and in PPA distinguish turns toward an open doorway (consistent) from turns away from it (inconsistent). (`fig6b-conflict-opa-ppa`) | Partially reproduced |
| Patterns in MPA and in EVC do not significantly distinguish consistent from inconsistent turns. (`fig6b-conflict-mpa-evc-absent`) | Reproduced |
| Decoding of consistent against inconsistent turns does not differ significantly between the three scene regions, or between OPA and EVC. (`fig6b-conflict-regions-no-difference`) | Reproduced |
| For turns toward the contralateral visual field, OPA responds more to consistent turns (toward a doorway) than to inconsistent turns (toward a painting). (`fig6c-contralateral-opa`) | Reproduced |
| For turns toward the ipsilateral visual field, OPA responds no differently to consistent and inconsistent turns. (`fig6c-ipsilateral-opa-absent`) | Reproduced |
| PPA and MPA also respond more to consistent than to inconsistent contralateral turns. (`fig6c-contralateral-ppa-mpa`) | Reproduced |
| PPA and MPA show no significant preference for consistent over inconsistent ipsilateral turns. (`fig6c-ipsilateral-ppa-mpa-absent`) | Reproduced |
| The difference between consistent and inconsistent turns shows no significant interaction between visual field and scene region. (`fig6c-field-by-region-absent`) | Not reproduced |
| EVC shows the opposite pattern, with a greater response to inconsistent than to consistent turns in the contralateral visual field. (`fig6c-contralateral-evc-reversed`) | Not reproduced |
| EVC shows no significant difference between inconsistent and consistent turns in the ipsilateral visual field. (`fig6c-ipsilateral-evc-absent`) | Reproduced |
| With forward motion only, responses to scenes with two doors and with one door do not differ significantly in OPA, PPA, MPA or EVC. (`figs2a-two-doors-absent`) | Reproduced |
| With forward motion only, navigational affordance decoding is not significant in OPA, PPA, MPA or EVC. (`figs2b-affordance-forward-only-absent`) | Reproduced |
| When the control side is an inverted doorway, patterns distinguish left from right open doors in PPA and EVC but not significantly in OPA or MPA, and the effect is weaker in OPA than in EVC. (`figs3b-inverted-door-direction`) | Partially reproduced |
| Affordance coding that generalizes from scenes with paintings to scenes with inverted doors is not significant in OPA, MPA or EVC and is significant in PPA. (`figs3b-generalize-distractor`) | Partially reproduced |
| In a second room layout with an open and an inverted doorway, patterns distinguish the side of the open door in PPA but not significantly in OPA, MPA or EVC. (`figs3b-other-layout`) | Not reproduced |
| Patterns distinguish forward from backward motion in OPA and EVC but not significantly in PPA or MPA. (`figs4-forward-backward-patterns`) | Partially reproduced |
| Patterns distinguish left from right turns in PPA and MPA but not significantly in OPA or EVC. (`figs4-left-right-patterns`) | Not reproduced |
| Affordance decoding is not significantly stronger during forward than during backward motion in any of the four regions. (`figs4-affordance-forward-vs-backward-absent`) | Reproduced |
| Without regard to visual field, consistent turns evoke a greater response than inconsistent turns in PPA and a weaker one in EVC, with no significant difference in OPA or MPA. (`supp-consistent-overall-regions`) | Not reproduced |
| The difference in response between consistent and inconsistent turns differs between OPA and EVC. (`supp-consistent-overall-opa-evc`) | Reproduced |

Checks that passed: the usable runs equal the preregistration's list, the repetition time is 2 s, every
condition is shown in every participant, and the warped brains fill the MNI mask.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/kamps-2025-01.yaml`](../../attempts/kamps-2025-01.yaml).

- `reproduce_kamps_2025.ipynb`: the analysis. It takes about 40 minutes, nearly all of it preprocessing.
- `affordance.py`: loading, preprocessing, the GLMs, the regions, the distances and the criteria. Each
  choice is marked with where it comes from.
