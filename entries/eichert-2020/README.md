# Eichert, Papp, Mars & Watkins (2020) from OpenNeuro ds002634

Tests the findings of [Eichert et al. (2020)](https://doi.org/10.1093/cercor/bhaa182) on [OpenNeuro
ds002634](https://openneuro.org/datasets/ds002634/versions/3.0.0), snapshot 3.0.0. The dataset holds
the BOLD runs of 20 subjects in two vocal tasks and the group maps, individual peaks and
microstructure maps the authors made from them.

| Claim | What it states | Outcome |
|---|---|---|
| audio-compliance | All subjects vocalized in the conditions that called for it and were silent in the others, in both vocal tasks. | Blocked: data missing |
| fig1c-four-breathing-cycles | In every condition of both tasks, four breathing cycles are visible in the 22 s of instructed breathing. | Reproduced |
| fig1c-breathing-shape | Breathing traces were similar in shape and variability across conditions, with some differences. Exhalation was more gradual in vowel production than in the other conditions of the basic localizer, and more gradual in the syllable task than in the basic localizer. | Not reproduced |
| fig2a-vocalization-two-regions | Vocalization, with breathing and articulation controlled, activates two separate regions of the somatomotor strip in both hemispheres, one dorsal in the central sulcus and one more anterior and ventral. | Reproduced |
| tables1-vocalization-peaks | The group maxima for vocalization are at MNI (-40, -16, 36) and (43, -13, 38) dorsally and at (-58, -2, 18) and (60, -2, 16) ventrally. | Reproduced |
| fig2a-vocalization-auditory | Vocalization also activates parts of the superior temporal gyrus, presumed to reflect hearing one's own voice. | Reproduced |
| fig2a-articulation-midportion | Supralaryngeal articulation activates the midportion of the central gyrus, with maxima at MNI (-50, -12, 32) and (54, -2, 32). | Reproduced |
| fig2b-articulation-overlap | Vertices in the midportion of the central sulcus are activated during articulation in 19 of 20 subjects. | Reproduced |
| fig2b-vocalization-count-map | The vocalization count map has separate dorsal and ventral regions, with less overlap between subjects and smaller individual areas than articulation. | Reproduced |
| fig3a-lip-tongue-somatotopy | Lip and tongue movements activate distinct peaks in the midportion of the central sulcus, the tongue more ventral than the lips in both hemispheres. | Reproduced |
| tables1-lip-tongue-peaks | The group maxima are at MNI (-48, -10, 40) and (50, -8, 36) for the lips and at (-52, -11, 28) and (56, -4, 30) for the tongue. | Reproduced |
| tables1-hand-peak | Button presses with the right hand have their left-hemisphere maximum at MNI (-38, -21, 57). | Blocked: data missing |
| fig3a-tongue-overlaps-articulation | Activity during tongue movement in the basic localizer overlaps with the articulation contrast of the syllable task. | Reproduced |
| fig3a-vowel-regions | Vowel production, against breathing only, activates a central dorsal region, a ventral region anterior to the central sulcus and superior temporal cortex in both hemispheres; the dorsal activity is found in the sulcus and on the precentral gyrus. | Reproduced |
| fig3a-vowel-connected | In the group average map for vowel production the dorsal and ventral larynx regions appear connected, with residual activity along the ventral central sulcus. | Reproduced |
| tables1-vowel-peaks | The group maxima for vowel production are at MNI (-42, -16, 40) and (50, -6, 40) dorsally and at (-58, -2, 20) and (58, -4, 18) ventrally. | Partially reproduced |
| fig3b-tongue-lip-overlap | The count maps reach all 20 subjects for tongue movement and 15 for lip movement in the midportion of the central sulcus. | Reproduced |
| fig3b-vowel-count-map | In the vowel production count map the dorsal and ventral clusters are clearly separate, and the highest overlap is 11 subjects, in the right dorsal larynx representation. | Reproduced |
| figs1-breathing-dorsal-gyral | Instructed breathing against rest with normal breathing activates a dorsal gyral region at MNI (55, 0, 43), and covert speech with instructed breathing does so too. | Partially reproduced |
| figs1-vowel-gyral-is-breathing | Vowel production shows the dorsal gyral activity only against rest. Against breathing only, just the sulcal part of the dorsal activity remains, at MNI (43, -13, 38), which suggests that the gyral part is related to breathing and not specific to the larynx. | Not reproduced |
| figs2-sma-larynx | The supplementary motor area has a single larynx representation, seen for vocalization and for vowel production, more anterior and dorsal than those of the lips and tongue. | Partially reproduced |
| figs2-cerebellum-larynx | The cerebellum has two larynx representations, one ventral and one dorsal to those of the lips and tongue, in anterior lobule VI. | Reproduced |
| fig4a-ventral-larynx-variable | Individual activation maxima are about equally variable in location across movement types, except for the ventral larynx, whose maxima are more variable, particularly in the left hemisphere. | Partially reproduced |
| maxima-below-threshold | In some subjects the local maximum did not reach the corrected threshold (left hemisphere, hand 3, dorsal larynx 6, ventral larynx 5; right hemisphere, dorsal larynx 5, ventral larynx 4). | Reproduced |
| reliability-across-tasks | Activation maxima agree between the two tasks within subjects, with a median distance below 10 mm for dorsal larynx, ventral larynx and tongue in both hemispheres. | Partially reproduced |
| fig4c-myelin-maps | The T1w/T2w map and the three MPM maps share a pattern in which the central sulcus and the precentral and postcentral gyri are high in myelin. | Reproduced |
| fig4c-boundary-more-ventral-right | The ventral boundary of somatomotor cortex, seen as a steep gradient in the myelin maps and in cortical thickness, lies more ventrally in the right hemisphere than in the left. | Partially reproduced |
| fig4b-thickness-pattern | Cortex is thin on the posterior bank of the central sulcus and thick on its anterior bank and in the precentral gyrus. | Reproduced |
| fig5a-ventral-larynx-lower-myelin | Myelin-related values differ between ROIs because they are lower at the ventral larynx maxima than at the dorsal larynx, lip and tongue maxima. | Reproduced |
| fig5a-dorsal-larynx-like-articulators | Myelin-related values at the dorsal larynx maxima do not differ from those at the lip and tongue maxima. | Not reproduced |
| fig5a-right-hemisphere-higher | Myelin-related values at the maxima are higher in the right hemisphere than in the left. | Reproduced |
| fig5a-roi-hemisphere-interaction | The difference between the ventral larynx and the other representations is greater in the right hemisphere than in the left. | Reproduced |
| fig5b-thickness-variability | Cortical thickness at the hand, dorsal larynx, lip and tongue maxima varies widely between subjects, and less so in the right hemisphere. | Reproduced |
| fig5b-ventral-larynx-thinner | After sensory maxima are excluded, cortical thickness shows a marginal, not significant effect of ROI, driven by thinner cortex at the ventral larynx maxima. | Reproduced |
| fig5b-thickness-no-hemisphere-effect | After sensory maxima are excluded, cortical thickness at the maxima does not differ between hemispheres. | Reproduced |
| clean-ventral-larynx-lower-myelin | With sensory maxima excluded, the ROI effect on myelin-related values is stronger, and still due to lower values at the ventral larynx. | Reproduced |
| clean-right-hemisphere-higher | With sensory maxima excluded, myelin-related values are still higher in the right hemisphere. | Reproduced |
| clean-no-interaction | With sensory maxima excluded, the interaction of ROI and hemisphere is no longer significant. | Not reproduced |
| fig5c-ventral-larynx-most-dissimilar | In raw myelin-related values, the ventral larynx is the representation most dissimilar from the other motor representations. | Reproduced |
| lda-larynx-accuracy | A linear discriminant on the four myelin-related values tells the ventral from the dorsal larynx representation with a mean accuracy of 0.94, against a chance level of 0.5. | Reproduced |
| lda-larynx-weights | MPM MT and MPM R1 are the most informative measures for telling the two larynx representations apart, with weights of -2.82 and -3.03 against -0.28 for T1w/T2w and -0.47 for R2*. | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Where the authors deposited the map a claim is about, that map decides the outcome, and a
re-analysis from the raw BOLD is shown beside it. Agreement with a deposited map shows that the paper
matches its own files. The notebook has a table of what the raw BOLD alone would give: under the
readings adopted, it is weaker for the two cerebellar larynx representations and for the vowel count map, and with
the double gamma response also for the two vocalization regions (`fig2a-vocalization-two-regions`). The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/eichert-2020-01.yaml`](../../attempts/eichert-2020-01.yaml).

Two outcomes depend on which subject is left out of the microstructure analysis. The files point to sub-16; the
authors' code says 19. With sub-19 left out, `clean-no-interaction` would be reproduced and `lda-larynx-accuracy`
would miss its tolerance.

Checks made on the data: the clock of the events against the BOLD (they start at the 26th volume),
sub-06's own block order, duplicate recordings by checksum (none), the direction of the field map,
the raw breathing recordings against the deposited traces, the registration of every run
(figure), the re-analysis against the authors' group maps and peaks, and the authors' value table against
the deposited maps, where a plain mean in each patch does not give the authors' values exactly and a
Gaussian weighting comes closer.

- `reproduce_eichert_2020.ipynb`: the analysis. It takes about 30 minutes, most of it streaming and modelling the 40 BOLD runs with four processes (its first code cell prints their peak memory).
- `larynx.py`: loading, motion correction, unwarping, registration, first-level and group models, surface measures and the mixed model. Other notebooks on this dataset can import it.
