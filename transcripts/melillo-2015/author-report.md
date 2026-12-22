I've finished steps 1 to 5 and run the handover (step 6). The entry passes `check`, and the full run from a clean environment passed in 31.7 minutes. Its numbers are identical to my development run, apart from the timing lines. I did not verify my own work and did not commit anything.

### (1) Outcome per claim

| Claim | Outcome |
|---|---|
| cohort | reproduced |
| table1-values | reproduced (only 10 of the 20 variables are in the dataset) |
| table1-no-difference | reproduced (same 10 variables) |
| chi2-feature-ranking | not reproduced, assumed |
| cfs-subset | not reproduced, assumed, seed-sensitive |
| fig1-rf-importance | not reproduced, assumed |
| table2-best-feature-set | not reproduced, assumed |
| table2-cv-performance | partially reproduced, assumed |
| table3-rf-test | not reproduced, assumed |
| table3-other-classifiers | not reproduced, assumed |
| fig2-svm-highest-auc | not reproduced, assumed |
| table4-echographic | partially reproduced |
| fig2-hrv-above-echo | not reproduced, assumed |
| other-clinical-auc | partially reproduced |
| fig3-tree-rules | not reproduced, assumed |

In short, the clinical table matches the paper and so do the AUCs of the two echographic measures (LVMi 63.5%, IMT 49.2% against the paper's 49.1%). The HRV classifiers are near chance on held-out patients: median test AUC 52 to 59%; RF scores 54.9% against the paper's 88.8%.

Table 2 comes close only when the minority class is oversampled before the cross-validation folds are made, which is what the paper's denominators imply: 20 of 24 values are within tolerance. With oversampling inside each training fold, the AUCs fall to 52 to 60%. The selected features, the RF importance ranking and the AdaBoost tree do not resemble the paper's.

### (2) The dataset, assumptions and questions

**What I found in the dataset (version 1.0.0, the only one published):**
- **Beat annotations (major).** The `.qrs` files mark two or three beats per heartbeat in many records: 37 of 139 records have more than 1.5 marks per beat that the WFDB detector gqrs finds on the ECG, and 40 records average more than 120 marks per minute. Record 02226 shows marks in threes, 0.26 s apart.
- **Missing clinical variables (major).** 10 of the 20 Table 1 variables are not in `info.txt`: family history (two), diabetes, three cholesterol measures and four drug classes.
- **Minor:**
  - The `info.txt` header names the diastolic column SBP.
  - One sex is coded `m`, and missing values are coded both `n/a` and `nan`.
  - Patient 02328 is 46 years old, where the paper says 55 and over.
  - The README describes annotation files ending `.wqrs0`, but the files end `.qrs`.
- **Checks that passed:** checksums, header fields and units, and the annotations share the ECG's clock (they match detected beats within 0.1 s, and the match disappears when shifted).

**Main assumptions** (recorded as deviations; the HRV claims are marked `assumed`):
- RR intervals come from gqrs on the ECG, the claims file's second reading. The dataset's own annotations were run as a variant and give the same outcomes.
- Intervals are kept if they lie between 0.3 and 2.0 s and within 20% of the local median; a segment needs at least 95% kept intervals.
- The stationarity test is a simple version of Borgnat et al. (2010), since the paper's reference [30] is not named.
- Candidate 5-minute segments start every 10 minutes between 08:00 and 20:00.
- DIV is taken as 1/Lmax, with a fixed fitting range for the correlation dimension.
- Weka is replaced by scikit-learn equivalents and my own versions of C4.5 pruning, CFS, MDL discretisation and the Weka-style MLP.
- For 12 records no stationary usable segment exists, so they fall back to the best available segment.

**Questions for the paper's authors** (recorded as a `methods_unavailable` finding): which QRS detector they used and whether it produced the database's `.qrs` files; how artefacts were handled and what settings the stationarity test used; and what software and seeds produced Tables 2 and 3.

**Questions to a reader:** none.

### (3) Where the protocol was unclear or missing something
1. **Shared pipeline, per-claim seeds.** Ten claims share one random pipeline, but the protocol gives each claim its own seed. I used one generator seeded from the first claim that uses the pipeline (chi2-feature-ranking) and recorded it.
2. **Five seeds for slow claims.** The cross-validation claims would take about 20 minutes per seed. I ran 10 repeats under the base seed only and recorded that seed sensitivity is unknown for those two claims.
3. **Partly untestable expected values.** `measured` cannot hold gaps, so for table1-values I left it out and gave the numbers in the notes.
4. **A criterion that breaks on ties.** The cfs-subset criterion judges "the subset most often selected", but no subset was chosen twice. I took the first tied subset; that choice is what makes the outcome seed-sensitive.
5. **Conclusions force a second full run.** Writing the conclusions edits the entry, which forces a real re-run. For a 32-minute notebook that means two full runs. I did a development run through nbconvert first, then the official run.
6. **Stationarity test across seeds.** The test's surrogates are computed once per window, so they do not vary with the four extra seeds. I recorded this.
7. **Hashing wfdb reads.** wfdb reads annotation files itself, so to check SHA-256 I fetch the bytes a second time. Signal files I read whole myself and parse in format 80.
8. **Network errors.** PhysioNet returned transient 502 errors. `docs/archives.md` does not mention retries, so I added them.
9. **Granularity of `assumed`.** It is unclear how many small open choices justify the flag. I set it on every outcome that rests on the HRV pipeline.
10. **Clock check for continuous ECG.** For a continuous ECG with beat annotations, I matched the annotations to detected beats, with time shifts as the control.

### (4) Runtime and failures
- The run took about 2 h 40 min (12:29 to about 15:08 UTC). Each notebook run takes 32 minutes on 4 CPUs, about 13 of them streaming 4.4 GB of ECG and detecting beats.
- One full cross-validation repeat took 26 minutes until I replaced scikit-learn's MLP with a per-instance Weka-style one.
- Nothing failed in the final run.
- The repository root holds untracked dotfiles (`.bashrc`, `.mcp.json` and others). They are sandbox device mounts, not my files, and I left them alone.
