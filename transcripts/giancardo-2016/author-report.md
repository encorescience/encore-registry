Steps 1 to 5 of the Author section are done and the handover is built. `tools/entry.py all` passes with 0 errors, and the notebook runs from a clean environment in 747 s with a peak of 0.36 GB. I committed nothing.

The entry is in `entries/giancardo-2016/`, the record is `attempts/giancardo-2016-01.yaml`, and the verifier's package is in `executed/giancardo-2016/handover/`.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig2a-nqi-pd-vs-controls | blocked: data_missing |
| table1-nqi-means | partially_reproduced |
| table1-nqi-covariates-not-significant | blocked: data_missing |
| fig2b-denovo-vs-controls | blocked: data_missing |
| fig2b-early-pd-vs-controls | blocked: data_missing |
| fig3-nqi-auc | reproduced (0.777; 0.735 to 0.802 across all readings) |
| table4-early-pd-auc | reproduced (198 of 288 reading combinations) |
| table4-denovo-auc | reproduced |
| window-level-auc | reproduced (0.783) |
| fig3-aft-auc | blocked: data_missing (AUC 0.833 is within tolerance; the adjusted p cannot be computed) |
| fig3-skt-auc | reproduced (0.609) |
| fig3-nqi-vs-aft-delong | blocked: depends on fig3-aft-auc (when run, nQi is lower in every reading, p 0.18 to 0.47) |
| fig3-nqi-vs-skt-delong | partially_reproduced (p 0.009 to 0.099, never below 0.001) |
| fig3-aft-vs-skt-delong | blocked: depends on fig3-aft-auc (when run, p = 0.002) |
| table1-aft-means, table1-skt-means, table1-updrs-means | reproduced |
| table2 cut-offs (3 claims) | reproduced |
| table3 (3 claims) | blocked: data_missing (the typing speed part holds) |
| typing-duration | reproduced (14.10 min) |

No outcome is marked `assumed` and none is seed-sensitive.

**2. Dataset, assumptions and questions**
- **Version:** 1.0.0 is the only published version and the paper cites none, so I pinned it.
- **Missing covariates:** the two subject tables have no sex, age, years of education or disease duration (finding rated major). This blocks every adjusted test and Table 3.
- **Deposited scores:** the tables include the paper's own nQi (`nqScore`). It reproduces the paper's Tables 1, 2 and 4 exactly. I show it as a variant beside each nQi claim; the outcomes come from nQi recomputed from the keystrokes, because that is what the criteria specify.
- **Recomputed nQi:** across the 288 combinations of the claims file's readings O1 to O6, its Spearman correlation with `nqScore` is 0.68 to 0.85. The AUCs come close to the paper's, but the control mean is too high (0.067 to 0.082 against 0.060).
- **Smaller data findings (all minor):**
  - 819 keystroke rows in 78 files have no press time.
  - The keystroke files have no header; only the loader's code gives the column order.
  - For 8 of 31 Early-PD subjects, the file-name times put the two tests outside the Methods' 7 to 30 days.
  - The deposited alternating tapping scores give AUC 0.833 against the paper's 0.75, and control mean 128.99 against 128.37.
- **Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
  - How is v_de summarised over a window?
  - How is the histogram normalised?
  - Are the features scaled before the SVR?
  - What is the normalised UPDRS-III target?
  - How are the two Early-PD sessions combined, and which keys and cleaning rules were used?
- **Paper inconsistencies** (one finding): the paper gives n = 42/43 for alternating tapping although 9 subjects lack the test, and prints single key tapping's adjusted p as 0.35 in the Results but 0.035 in Table 1.
- **Method details I took myself:** keystroke cleaning follows `nqDataLoader.py`, the loader deposited with the data, because the paper describes none; each is cited in the helper and listed as a deviation.
- **Questions to a reader:** none.

**3. Protocol points**
1. Step 1.5 says a claim depending on a blocked claim is blocked for the same reason. The two DeLong claims involving alternating tapping need only data the dataset has, but fig3-aft-auc is blocked for covariates they don't use. I blocked them anyway and put the computed results in the notes. As a result, the record does not show that the data reverse the paper's "nQi beats alternating tapping".
2. Some criteria pass if "any one combination" of readings matches. With 288 combinations this is a weak test. I followed the criteria and reported how many combinations match.
3. When a claim's criterion can be decided only in part (here the AUC can be checked but not the adjusted p), the protocol has no outcome for that. I blocked these claims and put the testable part in the notes.
4. The rule of one random generator per claim doesn't fit scores that several claims share. I computed nQi once with the seed of fig3-nqi-auc and recorded that as a deviation.
5. The protocol doesn't say whether outputs a dataset already contains (here `nqScore`) count as a reading. I treated them as a variant.
6. The protocol says the notebook header should list which claims are tested and which blocked, but a header that also shows outcomes would pass them to the round-1 verifier, because the handover tool removes only the "**Result" cells and the summary. I limited the header to tested or blocked.
7. The clock check between data streams and trial tables doesn't apply here, since each file holds a single stream. I checked that hold time equals release minus press and that the file-name times match the visit spacing.

**4. Runtime and failures**
The run took from 18:30 to about 19:31 UTC. Each full notebook run takes about 12.5 minutes (720 cross-validated ensembles on 4 CPUs). Nothing failed. My first header showed outcomes, so I rewrote it and re-ran the notebook; the outputs were identical.
