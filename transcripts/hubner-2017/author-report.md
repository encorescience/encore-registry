All 25 claims were tested and none is blocked: 21 reproduced, 3 partially reproduced and 1 not reproduced. (I said 26 in an earlier message; 25 is the correct count.) The entry, attempt record and handover package are written, `entry.py all` passes, and nothing is committed.

## 1. Outcomes

"Assumed" means the outcome rests on a stated assumption.

| Claim | Outcome | Main numbers (paper) |
|---|---|---|
| fig2-llp-above-chance | reproduced | lowest AUC about 52% |
| fig2-visual-better-than-auditory | **not reproduced** | auditory P2 65–66% (above 70%); visual P2 94%, P3 85–92% (limit 95%) |
| fig2-naf-ranking | reproduced | 21.8, 38.3, 55.9, 375.3 (22, 38, 56, 375) |
| fig2-llp-needs-more-data | reproduced | supervised above LLP at every point |
| fig2-two-sequences-beat-three | reproduced | P2 above P3 in both tasks |
| fig3-n150 | reproduced, assumed | −7.31 µV, 155 ms (−7.98, 158) |
| fig3-p300 | reproduced, assumed | 1.87 µV, 396 ms (1.91, 402) |
| table1-supervised-auc | reproduced | 97.75% (97.5) |
| optical-markers-improve-auc | **partially** | gain 0.22 points (0.5) |
| homogeneity-bootstrap | **partially**, assumed | S4 and S8 significant (S4 only) |
| fig4-s11-sequences-similar | reproduced, assumed | correlations 0.93–0.98 |
| fig5ab-reconstructed-means | reproduced, assumed | correlations 0.936 and 0.979 |
| fig5c-mean-convergence | reproduced, assumed | holds fully in one sentence of three |
| fig6a-online-accuracy | reproduced | 83.9% (84.5) |
| fig6a-accuracy-after-ramp-up | reproduced | 90.2% (90.2) |
| fig6a-all-but-s11 | reproduced | S11 at 29.6%, the others at 73% or more |
| s4-performs-well-despite-violation | reproduced | 92.1% against a mean of 83.9% |
| s11-low-snr | reproduced, assumed | AUC 89.21% (89.18) |
| fig6b-post-hoc | **partially** | 8 of 13 subjects with at most one error (10) |
| fig6b-resolves-online-errors | reproduced | 82.6% corrected |
| fig7a-llp-steady-improvement | reproduced, assumed | 79.5, 86.2, 90.7% after 5, 20, 63 characters |
| fig7a-em-dichotomous | reproduced, seed sensitive | both groups in 4 of 5 seeds |
| fig7b-after-five-characters | reproduced | LLP 67–92%, EM from below 50% to 100% |
| fig7a-em-beats-llp-at-end | reproduced | EM ahead in 39 of 39 sentences |
| fig7a-llp-and-em-lead-at-different-times | reproduced | EM overtakes at characters 5–7 |

I did not find why P2 is lower than in Figure 2; four sharing readings, five seeds and two preprocessing variants all give the same result.

## 2. The dataset, assumptions and questions

**Dataset**
- **Marker codes:** none are described, including the ones for target and sequence.
- **Online outcomes:** the files mark right or wrong per character for 23 of 39 sentences (S6 in part, S7–S13). I recomputed the rest.
- **S6, Block 2:** it sits in an unmentioned subfolder, and runs 5–8 have no optical markers.
- **Minor:** highlights are 14 or 16 frames apart, not 15, and S8–S13 have undocumented resting recordings.

**The paper's other deposit, ZENODO:192684**
- **S6 timing:** the same four S6 runs are cut 60 ms early. Those epochs give an AUC of about 97.0%, close to Table 1's 97.12%; aligned epochs give 99.5%.
- **Filter:** S6's epochs pass about 0.5–13 Hz, not the stated 0.5–8 Hz.
- **Listing:** the paper should also be listed on this record. I used it for Figure 2.

**Assumptions**
- **Filter:** 0.5–8 Hz is the pass band, applied both ways offline and forward only online. The claims file ranks a different reading first. Under that one the N150 and P300 claims would be not reproduced, and fig5c only partially.
- **Bootstrap test:** paired, over all 31 channels. With 29 channels the claim would be not reproduced.
- **Figure 7 scoring:** on the epochs seen so far.
- **S6 runs without optical markers:** cut at the software marker plus the median delay.

**Questions for the authors**
1. What were the filter's edges, attenuation and direction?
2. Was the t-test paired, and over which channels?
3. Was each character decoded by the classifier trained before it? None of the 23 recorded first characters is correct, which suggests so.
4. Which training set was scored in Figure 7?

I asked no reader any questions.

## 3. Protocol points
1. **Second deposit:** the protocol says to use it, but `papers/datasets` lists only one. I put it under `inputs`.
2. **Problems in that deposit:** there is no clear place or severity for them. I recorded them as findings about the paper.
3. **Claims file's ranking of readings:** it is unclear whether an author may adopt a reading the file doesn't list. I did, with evidence from the authors' data, and gave the outcome under the listed readings wherever it differs.
4. **No partial rule:** fig6b-post-hoc has only a tolerance. I judged 8 against a minimum of 9 as partial.
5. **Claims judged over "most seeds":** this doesn't fit the five-seed rule neatly. I used the five seeds and set `seed_sensitive` where single seeds differ.
6. **Shared computations:** several claims use one simulation or EM run, so they share the seed of the first claim.
7. **Zenodo rate limit:** `zenodo.md` doesn't mention it (133 requests a minute). Small range reads failed, so I read each dataset file with one request.

## 4. Runtime and failures
- **Runtime:** the final clean run took 26 minutes, about 15–20 of them streaming. That is above the ten-minute aim but within the sixty-minute limit.
- **Failures:** early rate-limit errors and a parser crash on one stray S12 marker, both fixed. Three full runs passed, with identical claim numbers.
- **Not run:** EM without the bias term was run only under the adopted filter.
