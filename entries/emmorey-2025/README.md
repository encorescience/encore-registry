# Emmorey et al. (2025) from OpenNeuro ds005296

Tests the findings of [Emmorey, Akers, Martinez, Midgley and Holcomb (2025)](https://doi.org/10.1016/j.neuropsychologia.2025.109171)
on [OpenNeuro ds005296](https://openneuro.org/datasets/ds005296/versions/1.0.1), snapshot 1.0.1: EEG,
responses and reading scores of 31 deaf signers and 31 hearing readers who judged sentences with
semantic, verb agreement, double and word order violations.

| Claim | Outcome |
|---|---|
| The deaf and hearing groups did not differ significantly in English vocabulary, passage comprehension or reading fluency. | Reproduced |
| Mean accuracy in the acceptability judgment task was 79 to 92% for control, semantic, double and word order sentences in both groups, and much lower for agreement violations (37% in deaf and 46% in hearing readers). | Reproduced |
| Hearing readers were more sensitive (higher d') than deaf readers to semantic, double and word order violations, and to violations overall. | Reproduced (assumption) |
| Deaf and hearing readers did not differ in sensitivity (d') to verb agreement violations, which both groups detected poorly. | Not reproduced (assumption) |
| In both groups d' was lower for agreement violations than for semantic, double or word order violations. | Reproduced |
| In neither group did d' differ between semantic and double violations, and in deaf readers word order violations did not differ from semantic or double violations. | Not reproduced (assumption) |
| Hearing readers were more sensitive to word order violations than to semantic or double violations. | Reproduced (assumption) |
| In both groups better reading comprehension went with higher sensitivity (d') to semantic violations, to double violations and to violations overall. | Reproduced |
| Reading comprehension did not correlate with sensitivity (d') to agreement violations in either group. | Not reproduced |
| Sensitivity (d') to word order violations was correlated with reading comprehension in the deaf readers only. | Reproduced (assumption) |
| Across groups, semantic violations produced a larger negativity than control sentences in the N400 window at the critical word. | Reproduced |
| The N400 effect of semantic violations was larger in deaf than in hearing readers. | Reproduced |
| Deaf readers showed an N400 effect to semantic violations, largest over central-posterior sites. | Partially reproduced (assumption) |
| Hearing readers showed no significant N400 effect to semantic violations, only a trend in its interaction with Anteriority. | Not reproduced (assumption) |
| The N400 response to the correct target words did not differ between deaf and hearing readers. | Reproduced (assumption) |
| In the P600 window semantic violations had no main effect, but hearing readers showed a greater positivity to them over right hemisphere sites, and the groups differed in this. | Reproduced (assumption) |
| Deaf readers showed no effect of semantic violations in the P600 window. | Reproduced (assumption) |
| The final word of sentences with a semantic violation elicited a larger negativity than the final word of control sentences. | Reproduced |
| Verb agreement violations had no effect in the N400 window at the critical word, and no interaction with group or scalp site. | Reproduced |
| The P600 effect of verb agreement violations differed between the groups, being larger in hearing than in deaf readers. | Not reproduced (assumption) |
| Hearing readers showed a P600 to verb agreement violations, a larger positivity than to control sentences. | Reproduced |
| Deaf readers showed no P600 effect to verb agreement violations. | Reproduced |
| The final word of sentences with a verb agreement violation elicited a larger negativity than the final word of control sentences. | Reproduced (assumption) |
| Across groups, double violations produced a larger negativity than control sentences in the N400 window at the critical word. | Reproduced |
| Deaf readers showed an N400 effect to double violations, largest over central-posterior sites. | Reproduced |
| Hearing readers showed larger negativities to double violations towards central-posterior sites in the N400 window. | Reproduced |
| The effect of double violations in the P600 window differed between the groups, being more positive in hearing than in deaf readers, with no main effect across groups. | Reproduced |
| In the P600 window deaf readers showed no P600 to double violations but a stronger negativity towards the right side of the head. | Not reproduced |
| Hearing readers showed a P600 to double violations when only the nine central-posterior sites were analysed (an exploratory test), and no significant effect over all 15 sites. | Reproduced (assumption) |
| The final word of sentences with a double violation elicited a larger negativity than the final word of control sentences. | Reproduced |
| Deaf readers showed a right-lateralized negativity to word order violations in the N400 window at the critical word. | Reproduced |
| In hearing readers the effect of word order violations in the N400 window did not interact with scalp site, so the right-lateralized negativity of the deaf readers was absent. | Reproduced |
| Word order violations produced a larger positivity (P600) than control sentences across groups, with no significant difference between the groups. | Reproduced (assumption) |
| Deaf readers showed a P600 to word order violations. | Reproduced |
| Hearing readers showed a P600 to word order violations, larger at posterior sites. | Partially reproduced (assumption) |
| The final word of sentences with a word order violation elicited a larger negativity than the final word of control sentences. | Reproduced |
| The sentence-final N400 effects did not differ between deaf and hearing readers for any of the four violation types. | Reproduced |
| In deaf readers no ERP effect at the critical word correlated with reading comprehension. | Reproduced |
| In hearing readers the semantic N400 magnitude correlated positively with reading comprehension, so that better readers had a smaller N400 effect. | Not reproduced |
| In hearing readers better reading comprehension went with a larger P600 to double violations and, marginally, to verb agreement violations. | Partially reproduced (assumption) |
| In neither group did the N400 effect at the final word correlate with reading comprehension, for any violation type. | Not reproduced (assumption) |
| In a multiple regression, the P600 to verb agreement violations marginally predicted higher reading comprehension in hearing readers, and not in deaf readers. | Blocked: data missing |
| In the multiple regressions years of education did not predict reading comprehension in either group, the N400 did not predict it in deaf readers, and the N400 and P600 to double violations did not predict it in either group. | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper leaves some methods open: how artifacts were found, the d' formula, whether the data were
re-referenced, the final-word window and the error term of its Tukey tests. The notebook runs every
reading the claims file names. Where they disagree, the outcome is that of one adopted reading and
is marked as resting on an assumption.

Nine ERP outcomes change when artifacts are sought on the eye channels alone, which comes nearer to
the paper's rejection rates than the adopted eye and scalp channels. Five change when F7 and F8 are
taken as the outer frontal sites in place of F3 and F4. Requiring 15 or 20 trials per condition
changes nine outcomes at the critical word and none at the final word. The notebook's summary lists
them. Nothing dated shows that the adopted readings were chosen before the results were seen.

Checks made on the data: group sizes, ages, sex and handedness against the paper; no recording
deposited twice; the order of the event codes against the stimulus lists; the condition codes against
the sentences; the event times against the EEG response to each word, through each session and after
its pauses; and the ANOVA code against statsmodels.

- `reproduce_emmorey_2025.ipynb`: the analysis, about two minutes, most of it streaming 9 GB of EEG.
- `deafread.py`: loading, trials, filtering, artifact rejection, averages, ANOVA, d' and Tukey tests.
  Other notebooks on this dataset can import it.
- `criteria.py`: the criteria of the claims file as code.

The attempt record is [`attempts/emmorey-2025-01.yaml`](../../attempts/emmorey-2025-01.yaml).
