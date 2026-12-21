I've done steps 1 to 5 and run the handover. All 36 claims were tested and none is blocked: 35 reproduce and one partially reproduces. The entry check gives 0 errors and the notebook runs from a clean environment in 7.6 minutes. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| sample-exp1, sample-exp2 | reproduced |
| ratings-likeability, -fear, -anger, -attractiveness-behavior, -fear-spai, -fear-interaction-exp2, -other-effects-ns | reproduced |
| acq-hr-exp1 | reproduced, `seed_sensitive` (2, 1, 1, 2, 1 significant clusters under the five seeds) |
| acq-hr-exp2, acq-pupil, acq-scr-none, acq-physio-no-spai | reproduced |
| physio-data-quality | partially reproduced (pupil usable data 96.91 and 95.85%, paper 89.81 and 88.23%) |
| acq-dwell-roi, acq-dwell-condition, acq-dwell-spai-exp2, acq-shifts-condition, acq-shifts-roi-exp1 | reproduced |
| test-dwell-exp1, test-shifts-exp1, test-shifts-roi, test-gaze-exp2-ns | reproduced |
| dist-exp1-phase, dist-exp1-three-way, dist-exp1-phase-condition-ns | reproduced |
| dist-exp2-condition | reproduced, `assumed: true` |
| dist-exp2-visible, dist-exp2-spai-ns, room-time-ns, fov-time-exp2, clicks-exp1 | reproduced |
| supp-hr-phase, supp-scl-phase, supp-pupil-phase | reproduced |

**2. The dataset, assumptions and questions**
- **Pinning:** every file read is at its current version, as in the target list. The API listing gave the same versions and SHA-256 for all 54 files. The paper cites no version, and the data versions date from 2024, before publication.
- **Statistics:** R is not available, so the LMMs (REML fit, Satterthwaite type III tests) are reimplemented in Python in `vsc.py`. They give the paper's F values and df to two decimals, including the df of 91 and 92 where the participant variance is zero.
- **Findings about the data:**
  - Minor: `pupil.csv`'s `Proportion` column does not give the paper's usable-data percentages, though the paper's own printed code output gives 88.23%. Earlier versions of the file have no such column.
  - Major: `eda_interaction.csv` has both skin conductance traces for only 17 and 18 participants, against N = 37 and 41 in the Figure 3 legend. `pupil_interaction.csv` covers 47 and 48 participants, against 48 each.
  - Minor: there is no codebook; for example, the heart-rate column is named `ECG`.
- **Findings about the paper:**
  - Code mismatch: the code's per-time-point "rmANCOVA" is OLS with the participant number as a numeric regressor, not a repeated-measures model. The outcomes are the same here.
- **Assumption:** for dist-exp2-condition I used the code's sample selection, which gives F = 4.44 as reported. With every test-phase sample the effect is F = 0.51, p = .478. This is recorded as a question for the authors (`methods_unavailable`).
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. Counting participants missing from a file as excluded: I counted them (`hr.csv` lacks 5 and 4 participants), and recorded it as a deviation.
2. Several claims share one permutation test (acq-physio-no-spai uses the SPAI clusters of the heart-rate and pupil tests). I re-ran those tests under that claim's own seed.
3. Five seeds for slow variants: I ran five seeds for the judged tests only. The per-time-point LMM variant for skin conductance ran once, with 200 permutations, which I stated in the record.
4. The rule "the outcome is the one all readings give" against "reproduced under any reading": for dist-exp2-condition I followed author step 1.6 and adopted the best-supported reading as an assumption.
5. The protocol asks for a dataset version, but OSF projects have none. I recorded `published_version` and pinned each file by version and hash, as `docs/archives/osf.md` says.
6. The claims file says the OSF project holds no code, but its GitHub add-on links the code. This is not a misreading of the paper, so I did not ask a reader.

**4. Runtime and failures**
The session took about 55 minutes, and nothing failed in the final run. The notebook uses about 400 MB at peak.

`git status` shows untracked dotfiles and folders (such as `.bashrc` and `.idea`) that I did not create. I left them alone.

The new files are `entries/gado-2025/` (the notebook, `vsc.py`, `README.md` and `entry.yaml`) and `attempts/gado-2025-01.yaml`.
