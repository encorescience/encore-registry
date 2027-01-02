The reproduction attempt is finished and handed over: of 35 claims, 14 are reproduced, 6 partially reproduced, 15 not reproduced and none blocked. The entry passes its checks with 0 errors. The attempt record is `attempts/karimi-rouzbahani-2025-01.yaml`. I have not verified my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig3a-sink-five-measures (A) | not reproduced |
| fig3a-seven-insufficient | not reproduced |
| fig3a-cds-opposite | reproduced |
| fig3b-source-anm-sgc (A) | partially reproduced |
| fig3b-eleven-insufficient | not reproduced |
| fig3-anm-supports-both | partially reproduced |
| figs1 | reproduced |
| figs2-in-strength-stable (A) | not reproduced |
| figs2-out-strength-stable (A) | not reproduced |
| figs3-ictal-in-strength | reproduced |
| figs3-interictal-out-strength (A) | not reproduced |
| fig4a | partially reproduced |
| fig4b-within-patient-correlation (A) | reproduced |
| fig4b-negative-frequency-domain | not reproduced |
| fig5a-first-passage | not reproduced |
| fig5a-clustering | reproduced |
| fig5a-eccentricity (A) | not reproduced |
| fig5a-betweenness (S) | not reproduced |
| fig5b-passage-clustering | partially reproduced |
| fig5b-eccentricity | not reproduced |
| fig5b-betweenness (A) | partially reproduced |
| fig6a-interictal-above-chance | reproduced |
| fig6a-ictal-above-chance | reproduced |
| fig6a-patient-range | reproduced |
| fig6a-interictal-as-good-as-ictal | reproduced |
| figs4-no-demographic-effects (A) | reproduced |
| figs5-epochs-above (A) | reproduced |
| figs5-interictal-epochs-equal | reproduced |
| figs5-ictal-early-higher | not reproduced |
| fig6-separate-windows-better (A) | reproduced |
| fig6b-eccentricity-highest | not reproduced |
| fig6b-betweenness-lowest | reproduced |
| fig6b-measures-di-anm | not reproduced |
| fig6c-metrics-ictal | partially reproduced |
| fig6c-measures-ictal | not reproduced |

- **(A)** The outcome rests on a stated assumption.
- **(S)** The outcome changes with the random seed. For fig5a-betweenness, two of the five seeds reproduce it, one partially reproduces it and two do not.

The localisation results hold: median AUC is 0.685 interictal and 0.667 ictal, against about 0.50 for shuffled labels. Most of the failures are claims that name specific measures or metrics. A failure here may be a failure of this attempt, not of the paper.

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Critical:** HUP111 ictal run-02 and run-04 are the same seizure. I left run-04 out.
- **Major:** LB1 and LB2 of HUP133 (ictal) and RA9 and RA10 of HUP144 (all recordings) carry the same signal.
- **Major:** HUP180 interictal run-02 marks 2 seizure onset contacts, while its other recordings mark 8. I used the 8.
- **Minor:**
  - HUP138 RF04 and HUP160 RL1 are constant but marked good.
  - HUP157's Engel class differs from the paper's Table S1.
  - HUP132 is listed but has no files.
  - The coordinate-system files name the wrong space and units.
  - HUP151's identifier has a trailing space.
  - HUP089 and HUP116 have coordinates for only some contacts.

**Assumptions**
- In strength is what a contact receives, as the Methods define it.
- Shortest-path lengths are 1/weight.
- AUC is computed from predicted classes, as in the paper's code.
- The sign of a measure in Figure 4B is read from the mean correlation over patients.

**Questions for the authors**
1. Were the DTF, DCOH, PDCOH and SGC matrices transposed before the node metrics? If not, those four measures point in the opposite direction.
2. Were weights or their inverses passed as path lengths? With untransposed matrices and weights as lengths, the interictal eccentricity panel matches for all 13 measures.
3. Which PySpi release and which Gaussian estimator were used?
4. How did first passage times become one value per contact?
5. How was the patient with 38 onset contacts handled?
6. Was the reported AUC from predicted classes or from class scores? With class scores, the region of resection affects ictal localisation (BF 390).
7. Was the median or the mean correlation used for the signs in Figure 4B?

I had no questions for a reader.

## 3. Points where the protocol was unclear or missing something

1. **Several open details at once.** It says to run every reading, but not whether to run all combinations. I varied one at a time, plus the combinations that matter for the match.
2. **Readings versus variants.** It does not say how a variant outside the named readings counts. I kept the main outcome and described disagreements in the notes, as for figs4.
3. **Seed-sensitive outcomes.** The claim's own seed decides, even when the seeds split evenly. I followed that and described the split.
4. **Rounding.** It says nothing about processor or linear-algebra settings. Changing one OpenBLAS setting altered some values, and in one seed the result for fig4b-within. I fixed the setting in the notebook and noted it in the README.
5. **Costly repeats.** The paper's 1,000 repeats were not practical, and there is no rule for reducing them. I used 10 repeats and 10 label shuffles, and stated it.
6. **Duplicated or faulty recordings.** It does not say whether to keep the paper's likely input or correct it. I corrected it and recorded the change as a difference from the paper.
7. **Runtime target.** It asks for under ten minutes. This took about 31, within its 60-minute limit.

## 4. Runtime and failures

- The final notebook run took 1,881 s with no errors. Apart from timings, its printed results and all 39 plots are identical to the first full run. I viewed every plot in that first run.
- I ran the entry twice because several conclusion texts quoted numbers from a development run. They now match the executed copy, and no outcome changed.
- I did not run PySpi's "kernel" estimator, which I estimated at about 13 hours.
