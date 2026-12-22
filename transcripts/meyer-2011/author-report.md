The attempt on Meyer et al. (2011) is finished. The entry passes its checks, the notebook runs from a clean environment in 70 s, and the handover package is built. Of 52 claims, 17 are reproduced, 10 partially reproduced, 1 not reproduced and 24 blocked.

## 1. Outcomes

† marks an outcome that rests on an assumption: it holds under some of the readings the claims file names and not under others.

| Claim | Outcome |
|---|---|
| fig3a-visual-incidence-pre | Partial |
| spatial-incidence-pre | Reproduced † |
| fig5a-spatial-si-pre | Reproduced † (2 of 24 readings, weak) |
| shape-incidence-no-difference-pre | **Not reproduced** |
| fig5a-shape-si-pre | Reproduced † |
| shape-si-pre-spatially-selective, shape-si-pre-fovea | Partial † |
| fig4-example-neuron | Reproduced (the neuron is ELV073_1668) |
| integrative-neurons-all-monkeys | Reproduced |
| fig3a-delay-incidence-pre, delay-spatial-si-pre | Partial † |
| delay-spatial-incidence-pre, delay-shape-incidence-pre | Partial |
| fig3c-visual-incidence-post, fig8-stimulus-rate-post, fig8-baseline-erodes-contrast | Reproduced † |
| fig9-selective-proportions-decline, spatial-incidence-post, fig9a-both-selective-dorsal-decrease | Reproduced † |
| fig5c-si-decrease-post, fig5c-spatial-si-region-post | Reproduced † |
| fig5c-shape-si-no-difference-post | Reproduced |
| delay-incidence-post | Partial † |
| fig8-delay-rate-post | Reproduced † (2 of 48, weak) |
| delay-spatial-selectivity-post, delay-both-selective-pre-post | Partial |
| delay-shape-incidence-post | Reproduced † |
| recruitment-ventral-delay | Reproduced † (7 of 96, weak) |
| fig3b-visual-incidence-spatial-training, fig6-stimulus-rate-spatial-training, spatial-incidence-spatial-training, fig5ab-spatial-si-spatial-training, fig5ab-shape-si-spatial-training, si-decrease-multiunit-snr, fig7-generalized-increase, fig3b-delay-incidence-spatial-training, fig6-delay-rate-spatial-training, fig6-delay-rate-feature-spatial-training, delay-spatial-incidence-spatial-training, delay-shape-incidence-spatial-training, shape-no-region-difference-trained | Blocked: data missing |
| behavioral-performance, response-bias | Blocked: data missing |
| hemisphere-control, selective-proportions-multiunit-snr, fig10a-conjunction-spatial-contrast, fig10b-conjunction-shape-contrast, principal-superior-incidence-pre, principal-superior-si-pre, fig11-rate-principal-superior-post, superior-lateral-selectivity-unchanged | Blocked: metadata insufficient |
| latency-no-difference-pre | Blocked: methods underspecified |

**The not-reproduced claim is not evidence against the paper.** The data set's `TaskResponses` sheet appears to hold the authors' own lists of responsive neurons. With those lists as the selection, the absence of a difference holds (p = 0.13). Under the main reading, which alone decides, p = 0.0014.

## 2. The data set, assumptions and questions

**Findings about the data**
- **Missing recordings:** monkey BE's recordings after spatial training are absent. The files hold 73 of the paper's 339 neurons for that stage. The authors' lists name 60 visually responsive neurons with no file, which with the 20 listed for AD make the paper's 80.
- **Authors' lists:** with them, the 18 percentages I compared differ from the paper's by 1.4 points on average, against 9.9 with the main reading. No named reading gives the same neurons.
- **Missing labels and signals:** there is no position within dorsal cortex, hemisphere, electrode, waveform or error trial, and the conjunction sets have no locations or shapes.
- **Duplicates and conflicts:** 186 pairs of files hold the same spikes under two numbers, and 18 neurons are listed as both dorsal and ventral. 2,164 files belong to neurons with no area.
- **AD after spatial training:** these files have the format of passive viewing, with no choice-target times.

**Assumptions**
- To cut unstable recordings, a block is as many successive correct trials as the set has stimuli.
- Each † outcome adopts one matching reading, named in its record.
- Neurons listed in both areas are left out; counting them either way changes no outcome.

**Questions for the authors**
1. How exactly were responsive neurons selected?
2. How were trials grouped and cut for stability?
3. What are the percentages and the 25% and 31% differences taken over, and which monkeys form each pretraining group?
4. How was latency measured?

I asked a reader no questions.

## 3. Protocol points

1. **Authors' lists as a selection.** The protocol doesn't cover a data set that holds the authors' own selection when the criterion names other readings. I showed it as a variant beside each claim and let it decide nothing.
2. **"Under one combination" against "the outcome they all give".** The criteria accept a match under any one reading, while the protocol asks for agreement or an assumption. I followed the criteria and marked mixed results as assumed.
3. **Many readings make a match easier.** With up to 96 combinations, a lone match is weak evidence, and no rule says so. I give the number of matching combinations in the notes.
4. **Partly missing samples.** It is unclear whether a claim about two pooled monkeys should be tested on one. I blocked these claims and show AD's values without deciding on them.
5. **Several blocking reasons.** `blocked_by` takes one value, so I gave the main one and put the others in the notes.
6. **Severity of duplicates.** One recording deposited as two is a `critical` example, but here the summary sheets never list both files of a pair. I rated it `major`.
7. **Ties in an ordering.** The Figure 4 criterion doesn't say what to do with equal rates. Two shapes tie at 8.80 spikes/s, and I accepted either order.

## 4. Runtime and failures

- The work took about 20 minutes of the five hours, and no claim was blocked for time.
- My first parser stopped on files with an empty `MatData`, and one development script had a variable clash. Both were fixed before the final runs.
- Nothing is committed. The record is `attempts/meyer-2011-01.yaml` and the entry is `entries/meyer-2011/`.
