# Report: blind repeat attempt `su-2026-02`

Of the 51 claims, 34 are reproduced, 14 partially reproduced, 2 not reproduced and 1 blocked. The entry passes its checks, all three notebooks run in a clean environment, and the handover package is built. Nothing is committed, and I did not verify my own work.

- **Entry:** `entries/su-2026/`
- **Record:** `attempts/su-2026-02.yaml`
- **Question for a reader:** `questions/su-2026.yaml`

## 1. Outcomes

An asterisk marks an outcome that rests on an assumption about an open method (17 claims).

**Patch-seq, dandiset 001893**

| Claim | Outcome | Main numbers |
|---|---|---|
| patchseq-sample | reproduced | 96 cells, 28 mice, all counts exact |
| patchseq-ap-waveform-spinal-vs-cortex | reproduced | p = 0.00018 |
| patchseq-ap-waveform-spinal-vs-cerebellum | reproduced | p = 0.040 |
| patchseq-tau-cortex-vs-spinal | partial | p = 0.0027, paper < 0.001 |
| patchseq-tau-cortex-vs-cerebellum | partial | p = 0.014, paper < 0.001 |
| patchseq-ne-identity* | partial | Dbh in 60 of 64 sequenced cells |

**Task recordings, dandiset 001950**

| Claim | Outcome | Main numbers |
|---|---|---|
| figs12-trials-per-session* | reproduced | mean 338, range 94 to 558 |
| iti-mean* | partial | mean 4.73 s fits, range does not |
| fig4c-choice-history* | reproduced | R2 0.573, 0.881 predicted, tau 1.52 |
| fig5a-engagement-reward-history | reproduced | 1.58 +- 0.22 |
| fig5e-switch-history | reproduced | 1.76 +- 0.17 |
| ed9h-spontaneous-lick-preference* | reproduced | r = 0.364 |
| fig6c-choice-change-rpe | partial | 0.677, paper 0.84 |
| fig4g-go-cue-excitation | reproduced | 206 of 207 |
| fig4h-tonic-phasic-anticorrelation | reproduced | r = -0.362 |
| figs15f-tonic-modulation-vs-engagement | partial | r = -0.371, paper -0.59 |
| fig5b-baseline-predicts-ignore* | reproduced | 46.9% |
| fig5c-ignore-ventral | partial | R2 0.110, paper 0.152 |
| fig5d-ignore-on-anatomy-axes | partial | r = 0.316 and 0.300, paper 0.36 |
| fig5g-switch-dorsal* | partial | R2 0.092, paper 0.168 |
| fig5h-switch-on-anatomy-axes* | not reproduced | r = 0.197 and 0.178, not significant |
| fig5k-cortical-input-switch* | reproduced | 84% against 68%, p = 0.011 |
| figs17i-baseline-axons-vs-spiking | reproduced | p = 0.019 |
| fig6-outcome-responsive-fraction | reproduced | 79.7% |
| fig6a-outcome-space* | not reproduced | nonuniform and anterior, but not dorsal |
| figs18d-outcome-not-on-anatomy-axes | reproduced | r = 0.01 and -0.05 |
| fig6f-outcome-angles-nonuniform* | reproduced | z = 19.46 |
| fig6f-cortex-projecting-rpe-biased* | reproduced | p = 0.013, 8 neurons |
| fig6g-rpe-vs-no-reward-populations | reproduced | all window choices agree |
| fig6h-opposing-behavior | reproduced | slopes +0.166 and -0.120 |
| fig6i-axons-rpe | reproduced | outcome +0.186, value -0.274 |
| fig6j-cortical-input-more-positive* | reproduced | 86% against 55% |
| figs14-waveform-space | partial | spatial, but dorsal spikes are less symmetric |
| ed15c-waveform-axis-vs-gene-and-projection | partial | dorsal-ventral, difference p = 0.075 |
| figs15q-spontaneous-vs-task-licks* | reproduced | r = 0.533 |
| figs15t-crosscorrelogram-outcome-axis* | reproduced | outcome axis p = 0.0005, absences fragile |
| figs16-pupil-spiking | partial | time constant fits; pupil follows spikes by 1 s |

**Anatomy and gene expression, public data elsewhere**

| Claim | Outcome | Main numbers |
|---|---|---|
| lc-definition* | partial | volume and core count fit, sub-coeruleus does not |
| axon-density | blocked | methods underspecified |
| axon-length-and-branching* | reproduced | 17.7 against 33.0 branches per cm |
| single-neuron-primary-targets | reproduced | 0.649 and -0.646 |
| markov-renewal-model | reproduced | 0.546 and -0.564 |
| cortical-innervation-by-distance | reproduced | rho = -0.717 |
| mapseq-consistent | reproduced | 0.398 and -0.286 |
| dorsal-ventral-projection-targets | reproduced | 4356 against 4731 um deep |
| retrograde-dorsal-cortex-ventral-spinal | reproduced | -3.75 against -4.36 mm |
| snrnaseq-single-cluster | partial | the score is undefined for one cluster |
| pseudospace-graded-genes | reproduced | 0.799 and 0.459 |
| merfish-pseudospace-dorsal-ventral | reproduced | rho = 0.438 |
| retroseq-projection-gene-space | reproduced | cortex, cerebellum, spinal cord in order |
| projection-and-expression-axes | reproduced | 19.5 degrees, p = 1e-4 |

**Weakest "reproduced" outcomes**
- **fig6f (both claims):** these rest on the code's outcome windows. With the Methods' windows, the first would be partial and the second not significant.
- **fig5k:** not significant if photometry sessions must also pass the behaviour criteria (p = 0.15).
- **figs15q:** needs a baseline subtraction that is in the code but not in the claims file. Without it r is 0.874.
- **figs15t:** the two absences change with the fold split and with how a switch is defined.

I had already seen the results of the alternative readings when I chose among them. Each choice is recorded with its reason and its alternatives.

## 2. Dataset findings, assumptions and questions

**Dandiset 001950**
- No label says which units project to cortex, so four claims need a list from the paper's code.
- It yields 207 units, against 241 in the paper, and 87 with a position, against 103 to 115.
- There are no spike amplitudes, so the drift regressor is left out. Tetrode units have no ISI violation ratio or L-ratio.
- Two sessions the paper's code uses are missing, and two it marks as good recordings are deposited as behaviour only.
- Two files have no trial table.
- 80 files describe right licks as left licks.
- 8 mice are marked female; the paper says 6.

**Dandiset 001893**
- 32 of 96 cells have no sequencing library.
- 78 of 96 cells pass the Methods' own inclusion rule.
- One donor lacks metadata.

**Paper and code**
- The text on spike symmetry runs opposite to the feature it maps.
- One printed p-value does not fit its statistic.
- The code sets the silhouette score to 1 for a single cluster.
- 1,507 neurons is a count per hemisphere, and 34.20 cm is the mean of 80 neurons, not all 132.

**Assumptions and questions**
- **Assumptions:** each is a deviation on its claim in the record.
- **Paper's authors:** 17 claims carry a question, mainly on outcome windows, the definition of a switch, which sessions are counted, the groups behind two Fisher tests, and how cell identity was confirmed.
- **Reader:** one question. The claims file says "per mouse" for the neuron counts in `lc-definition`; the paper gives no unit.

## 3. Protocol points

1. `entry.py lock` writes a `python` field into `entry.yaml` that the entry schema rejects. I removed it; the lock file still records 3.13.
2. Blinding was incomplete: a listing showed `entries/su-2026-001950` and `claims/su-2026/`. I did not open them and saw no earlier results. The claims file header also mentions an "earlier check".
3. The protocol does not say what to do when only the code's variant matches a printed value. I used the variant only where the printed value comes from that code, and marked it as assumed.
4. Some criteria define only "reproduced". I used the general definitions for partial and not reproduced.
5. The `fig6a` criterion allows a partial result only if the dorsal component agrees. Here only the anterior one does, so it is recorded as not reproduced.
6. No blocking reason fits public data that the paper does not identify. I used `methods_underspecified` for `axon-density` and show the closest public brain in the notebook.
7. Public sources without a version (the storage bucket, MouseLight, Ensembl) cannot be pinned. I recorded folder names, or the access date for MouseLight. MouseLight now serves 1,651 neurons, against the paper's 1,549.

## 4. Runtime and failures

- **Final run:** 312, 269 and 278 seconds, about 14 minutes in total. I ran the whole entry three times because I corrected texts in between. Apart from formatting changes and added checks, the printed numbers were identical.
- **Failures fixed on the way:** EBI refused parallel connections, MouseLight returned a 502 and NeMO limited request rates. The readers for MouseLight and NeMO now retry, and all three use fewer connections.
- **Denied command:** one early shell command that read saved tool output was denied. I used the file reader instead.
- **Not run:** mapping the Patch-seq cells to a reference taxonomy, which is reading (c) of `patchseq-ne-identity`.
