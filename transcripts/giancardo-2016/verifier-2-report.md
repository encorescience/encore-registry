**Verifier report, round 2: giancardo-2016-01 (doi:10.1038/srep34468, PhysioNet nqmitcsxpd 1.0.0)**

Cell indices below are positions in the re-executed notebook (0 to 85). The notebook has been renumbered since round 1.

**1. Outcomes**

The claims file lists 24 claims, and the attempt record has 24 outcomes: 13 reproduced, 3 partially reproduced, 1 not reproduced and 7 blocked (data_missing). I agree with all 24.

- **The three changes since round 1 are justified.**
  - fig3-aft-auc is now partially_reproduced. Its criterion is "AUC within tolerance and adjusted p < 0.05". The AUC half is met (0.833, cell 26). The adjusted p cannot be computed because the covariates are missing. "Partial" is a reasonable label even though the criterion defines no partial outcome.
  - fig3-nqi-vs-aft-delong is now not_reproduced: nQi is below AFT in 0/288 combinations and in the deposited score (cell 69).
  - fig3-aft-vs-skt-delong is now reproduced: p = 0.0020 with AFT higher (cell 29).
- **The other 21 are unchanged from round 1**, and the outputs still support them (cells 14, 17, 20, 23, 41, 44, 47, 50, 53, 57, 60, 63, 66, 72, 75, 77, 79, 82).
- **No outcome rests on an `assumed: true` entry.** Neither the attempt record nor the claims file contains one. The open readings O1 to O9 are stated in the claims file, and the attempt's own choices (seeding, LibSVM through scikit-learn, cleaning, key set, v_de across dropped keys, cut-off placement) are stated as deviations. All are reasonable.

**2. Statements against the printed outputs**

Every number in the "Result:" cells, the Summary (cell 85), the README and the attempt record notes matches the outputs, apart from the following:

- **Cell 24 (fig3-skt-auc) is wrong:** "unadjusted, the logistic regression gives p = 0.083, nearer the Results' 0.35 than Table 1's 0.035". 0.083 is 0.048 from 0.035 and 0.267 from 0.35, so it is nearer Table 1's 0.035, on a log scale as well. The attempt record's note ("neither matches either printed value") is correct, so the notebook and the record disagree. The claims file asks for the matching printed value to be named, so this sentence should be corrected. The outcome does not change.
- **Cell 85 (Summary) is unclear:** "its control mean is higher (0.067 to 0.082 where the paper and the deposited score give 0.060 with the target divided by 108 or 132)". The figures are right (cell 41: 0.067 to 0.0715 for /132, 0.0762 to 0.082 for /108). However, the sentence reads as if the paper's 0.060 depended on the target scale. It should say that 0.067 to 0.082 is the recomputed control mean under the /108 and /132 targets.
- **Attempt record, table2-equal-cost-cutoff: "pooled sessions"** stands for O5 = pooled (cell 57). The wording is loose but not wrong.
- **Attempt record verifications.** My round-1 reasons are stated faithfully, mostly close to my wording, and the fig3-nqi-auc, fig3-aft-auc and table2-equal entries include the relevant problems and requests. My problems B4, B5 and B7 are not in the verifications block, but they appear as the Summary note, a deviation and a finding. None of them bore on a conclusion.

**3. Round-1 points**

- **Resolved:**
  - B2: the blocked labels on the DeLong tests and fig3-aft-auc are fixed.
  - B3: the AFT discrepancy is now flagged in cell 27, the notes and a finding, with imputation variants (0.811 to 0.815) and per-cohort AUCs.
  - B5: in the deviations.
  - B6: the notes for the first matching table2-equal combination now say it fails under two seeds.
  - B7: added as a finding.
  - All requests in my section C: typing-speed coefficient and p (cell 82), CIs over all combinations (cell 44), AFT handling and per-cohort values (cell 26), Table 2 matches by O4 reading (cells 57, 60, 63), and the full combination table (cells 34 to 36).
- **Remaining, and bearing on a conclusion:**
  - B1, a claims-file misreading: fig3-nqi-auc is "reproduced" on its AUC criterion alone. The statement's "best of the three motor measures" fails against AFT in 288/288 combinations and with the deposited nqScore (cells 44 and 37). The attempt has referred this to a reader, which is the right step, but the outcome overstates the claim until the claims file is fixed.
  - The AFT discrepancy itself (0.833 against the paper's 0.75, CI 0.64 to 0.83, cell 26) is unexplained. It alone decides fig3-nqi-vs-aft-delong as not_reproduced. Whether it lies in the deposited scores or in the paper cannot be told from these files.
  - table1-nqi-means remains partial because recomputed nQi differs from the deposited score (Spearman 0.68 to 0.85). This is a method gap, not a data problem.
  - New: the cell 24 sentence in section 2.

**4. Critical findings**

No finding in the attempt record is rated `critical`. I would not raise any to critical: none shows a data error that is hidden in the files.
