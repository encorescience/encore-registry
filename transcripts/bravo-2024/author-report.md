The attempt on `bravo-2024` is finished, locked, run and handed over. The final clean run passes, `entry.py check` reports 0 errors, and I looked at all 30 plots in the executed copy. Nothing is committed.

## 1. Outcomes

20 claims are reproduced, 1 partially reproduced and 7 not reproduced. None is blocked.

| Claim | Outcome | Main number |
|---|---|---|
| link-figshare-subjects (added by me) | reproduced | 38 of 38 subjects match |
| link-ratings-subjects (added by me) | reproduced | condition order agrees for 38 of 38 |
| table1-valence-condition-effect | reproduced | lambda 0.523 (paper 0.509) |
| table1-mean-ratings | reproduced | 3.054, 2.703, 2.189 |
| valence-dissonant-vs-consonant | reproduced | 0.865 (paper 0.895) |
| valence-dissonant-vs-visual-alone | reproduced | 0.351 (paper 0.368) |
| valence-consonant-vs-visual-alone | reproduced | 0.514 (paper 0.526) |
| valence-linear-trend | reproduced | p = 1.6e-06 |
| fig1c-dissonance-visual-cortex | **not reproduced** | largest cluster 29 voxels, p = 0.19 |
| fig1c-dissonance-primary-visual-cortex | **not reproduced** | no calcarine voxel in a significant cluster |
| consonance-over-dissonance-none | reproduced | largest cluster p = 0.99 |
| fig1a-consonance-auditory-cortex | reproduced | all four regions |
| fig1b-dissonance-auditory-cortex | reproduced | all four regions |
| fig1b-dissonance-over-visual-occipital | reproduced | reading (a) only |
| consonance-visual-cortex-none | reproduced | no voxels; fails with all 43 subjects |
| table2a-dissonance-attention-salience | reproduced | 8 of 8 regions, some with 2 or 3 voxels |
| table2a-dissonance-precentral | reproduced | both regions, but not as one cluster |
| attention-salience-absent-for-consonance | **not reproduced** | insula 23 voxels right, 4 left |
| fig1d-tom-over-control | reproduced | all four regions |
| tables6-control-dissonance-auditory-only | reproduced | two clusters, both auditory |
| tables6-control-consonance-auditory | reproduced | all four regions |
| control-dissonance-vs-consonance-none | reproduced | largest cluster p = 0.49 |
| fig2-ppi-calcarine-right-temporal | **not reproduced** | t -0.98 and 0.48 (paper 7.86) |
| fig2-ppi-occipital-right-temporal | **not reproduced** | t 0.64 and -0.03 (paper 6.33) |
| table2b-ppi-middle-occipital | **not reproduced** | no significant cluster |
| table2b-ppi-left-temporal | **not reproduced** | no significant cluster |
| table2c-dcm-feedback-model-wins | partially reproduced, assumed | exceedance 0.5003 against 0.4997, in effect a tie |
| dcm-modulation-negative | **not reproduced**, assumed | +0.0035 (paper -0.0002) |

- **Dissonance over consonance:** none of the seven variants gives a significant cluster. The effect is clear in the 22 subjects who saw the dissonant film second and absent in the 16 who saw it first. The second film gives a larger visual response whatever its music.
- **DCM:** the winner depends on the reading. Model 1 is never first when the film drives the model. In simulations my stochastic scheme favoured model 3 whichever model was true, so this is the weakest result.

## 2. Findings, assumptions and questions

**Dataset findings**
- Major: there are no events, condition labels or condition order.
- Major: there are no ratings or participants table. The README links to an online sheet that can change, and sub-28 has no ratings there.
- Major: the BOLD images are normalized and smoothed but labelled raw.
- Major: sub-12 runs about two volumes late and sub-42 about two early. The released onsets do not correct for it.
- Minor: the dataset has 43 subjects and the paper 38. Subjects 8, 14, 23, 30 and 38 are the extra ones, and the dataset does not say so.

**Paper findings:** the order of the films is unbalanced (22 against 16), and the printed linear trend F(1, 5.263) = 15.289 does not fit the ratings. If sub-28 rated 3, 2, 1, the paper's means, SDs, lambda and F come out exactly.

**Assumptions (both DCM claims):** no driving input, so a stochastic DCM; each model has only the connections it names; regions sit at each subject's own peak. All other readings are shown.

**Questions for the paper's authors**
- Did the first level include realignment parameters, a correction for sub-12, or an order term?
- What were the DCM's driving input, model structure, regions and options?
- Which contrast, interaction form and regressors did the PPI use?
- Which mask gave the ToM over control table?
- Which test compared the two control films?

**Questions to a reader:** none.

## 3. Protocol points that were unclear

1. **Event timing from outside:** `with_labels` covers names only, and the timing is more than names. I marked every claim `with_inputs`.
2. **Figshare archive:** the protocol counts it as one of the paper's own datasets, but it is not listed. I used it as an input. **The paper should also be listed on figshare 21345240.**
3. **Unversioned input:** inputs must be pinned, but the ratings sheet has no version. I recorded a hash of the columns used.
4. **Preprocessing in the criteria (M1):** the dataset holds only processed images. I recorded this as a deviation.
5. **Missing realignment parameters (O2 b):** every reading should be run, but this one cannot be. I said so in each affected claim.
6. **Software that cannot run here:** SPM12 needs MATLAB, and the protocol does not say whether a port is acceptable. I ported it to Python and tested the PPI and DCM code on simulated data. I did not compare it with SPM12's own output.
7. **Near ties:** the criterion asks only which model is highest. I applied it literally and called the result a tie.
8. **Clock errors against outside timing:** the severity table assumes the events are in the dataset. I rated this major, not critical.
9. **Claims file edits:** authors add link claims, but the protocol does not say whether they may set `data` and `depends_on` on existing claims. I did, and changed no statement, expected value or criterion.

## 4. Runtime and failures

- The notebook takes 24 minutes, more than half of it the stochastic DCM. That is over the ten-minute aim and under the limit of 60. I ran it twice with identical results, and finished at about 19:30 UTC.
- No model fit failed in the final run.
- One of my file reads was denied for lack of permission. It was not needed.
- `git status` showed empty placeholder files in the repository root (`.bashrc`, `.mcp.json`, `scripts` and others), probably from the sandbox. The workflow should stage only `claims/bravo-2024.yaml`, `attempts/bravo-2024-01.yaml` and `entries/bravo-2024/`.
- The public ratings sheet also holds health notes on coded subjects. I did not use or repeat them, but the authors may want to know.
