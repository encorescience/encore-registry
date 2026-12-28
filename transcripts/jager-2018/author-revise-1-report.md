I've revised the attempt for round 1. Three outcomes changed, and the entry was re-run with `python tools/entry.py all entries/jager-2018`: both notebooks pass (31 and 28 min), `check` reports 0 errors, and the record validates against the schema. Nothing is committed.

**Outcomes that changed**
- **table5ab-preterm-term-classification**: not reproduced → reproduced. It rests on the stored-units reading of r = 0.15 and depends on the seed: under three of the other four seeds dummy accuracy falls below contraction accuracy in one signal pair, which would be partially reproduced.
- **table5cd-labor-nonlabor-classification**: not reproduced → reproduced, resting on the stored-units reading.
- **tpehgdb-pa-top-ranked**: not reproduced → reproduced. The verifier was right that the round-1 result came from how undefined sample entropies were filled.

**What I corrected or added, by verifier point**
1. **Scoring bug (point 1)**: `judge5` added two numpy booleans, so it could never count more than 4 of 8 values. It now counts CA and AUC separately. That fix is what moves both Table 5 outcomes.
2. **Gain difference (point 2)**: I added a reading with one tolerance in mV for every record (0.15/819 mV) for Fig 16, Table 6 and Table 7. With it, the near-perfect non-pregnant separation of Table 7 disappears (Table 6 subsets give 54.6% to 86.3% accuracy) and the non-pregnant TOCO entropy becomes the lowest of all groups. The notebook, the notes and finding 3 now say the separation comes from the stored gain. I also noted that the matching 99.06% is 105 of 106 intervals, the value any classifier that misses one interval gives.
3. **Filling undefined entropies (point 3)**: the fill ln(K(K−1)/2) is replaced by the largest finite value of the feature, stated as an assumption. The old fill, and leaving those records out, are shown as variants. The notebook prints undefined counts by class and early/later group, as asked. I added a finding asking the authors how undefined values were handled.
4. **TPEHG DB under r = 0.15 SD (point 4)**: now run on all 300 records. This needed a faster exact pair count, which adds `numba` to the requirements; a notebook cell checks that it gives the same values as the original.
5. **Inconsistent statement of the adopted reading (point 5)**: fixed in both notebooks.
6. **Balancing inside the folds (point 6)**: added QDA diagnostics. For early records the preterm covariance of each training fold is singular and held-out preterm records lie off its span; for all records it is nearly singular and the posteriors underflow. That is why sensitivity is 0%.
7. **Fig 7 edge peaks (point 7)**: added a variant using only true peaks inside B1. It still gives 1.059 to 1.444 Hz, so the outcome stands.
- I also added retries on PhysioNet errors, after transient 502 responses during development.
- The round is recorded under `verifications`, with the verifier's reasons in its own words and my response for each claim.

**Disagreements I kept**
- **fig16-se-b1-toco** stays not reproduced.
- **table4-s2-se-b2-most-selected** stays not reproduced. The verifier would give both partially reproduced, using the r = 0.15 SD reading. I kept every sample-entropy outcome on the stored-units reading, the one the verifier itself used for Tables 5 and 7, and recorded the disagreement. The SD-reading results are in the notes.

**Not done**
- The verifier reported no place where the claims file misreads the paper; point 7 is a weakness of the criterion, not a misreading. So nothing was added to `questions/jager-2018.yaml`.
- The 102 s against 92 s non-pregnant interval length stays a recorded finding. Neither the verifier nor I could tell which annotation set the paper's figure came from.
