I finished steps 1 to 6 of the Author section. The entry is in `entries/wajdan-2025/` and the record in `attempts/wajdan-2025-01.yaml`. `tools/entry.py all` passed all three notebooks, `check` reports 0 errors, and the handover is built. Nothing is committed.

## 1. Outcomes

"Assumed" means the outcome rests on settings the paper leaves open (the network's details, its folds, and the MVC/MVO labelling); see section 2.

| Claim | Outcome | Main numbers (claim's seed) |
|---|---|---|
| dataset-composition (link) | reproduced | 289 files, 46 animals (19 canines, 27 pigs); all 19 rows of Tables 1 and 2 match |
| fig5-micor-validation | blocked, data_missing | no LV volume or LAP in the dataset |
| detection-pooled | reproduced, assumed, seed-sensitive | MVO 86.6%, MVC 87.3%, errors 13.8 and 13.0 ms; one of five seeds partial |
| table1-canine-detection | partially reproduced, assumed | detection rates match; MVC false detections (4.4%) and MVO error (12.4 ms) do not |
| table2-pig-detection | partially reproduced, assumed | only the MVC false-detection rate (13.5%) is outside tolerance |
| poor-detection-few-cases | not reproduced, assumed | 2 of 5 values in tolerance; pig dobutamine MVO (83.7%) is above the pig average |
| fig8-lvp-estimate-agreement | partially reproduced, assumed | limits -18.4 to 16.8 mmHg: upper in tolerance, lower not |
| fig9-pdla-estimated-vs-measured | partially reproduced, assumed | r 0.99 and mean difference in tolerance; 2 SD is 217 to 292 against 156 |
| fig10-indices-track-stroke-work | blocked, data_missing | no cardiac output or arterial pressure |
| table3-ischemia | partially reproduced, assumed | all 4 tests hold with y flipped per animal; 5 of 8 means in tolerance |
| table3-esmolol | partially reproduced, assumed, seed-sensitive | Vpeak mean 4.53 cm/s is outside tolerance |
| table3-loading | not reproduced, assumed | loop area does not rise (p = 0.85) |
| table3-unloading | not reproduced, assumed | only loop area falls, and only under one baseline reading |
| table3-hemodynamics | blocked, data_missing | the LVP-only parts (Pmax, dP/dt max) match Table 3 closely |

## 2. Dataset, assumptions, questions
- **Duplicates (rated critical):** two pairs of files hold the same recording under different interventions: AP105 epinephrine = niprid, and AP109 esmolol = ischemia. Both copies are left out of the scores and of Table 3.
- **Missing signals (major):** LV volume, LAP, aortic flow and arterial pressure are absent.
- **Page count (minor):** the project page gives pig ischemia as 3 animals and 3 recordings; the files hold 24 and 25.
- **Possible clock offset in MK (minor):** in this canine series the valve vibrations come 20 to 30 ms after dP/dt max; the other four series are within 10 ms. The data cannot settle whether this is a clock offset.
- **Unclear unit (minor):** the page says the acceleration was "normalized" without saying how.
- **Network assumptions:** the paper links no code. I took the network's layout, loss and post-processing, the 6-fold animal split and the 15 s scoring window from the code of reference 8 (commit 1b2db42), which the dataset page links. One network predicts all four events, trained up to 100 epochs.
- **Labelling assumption:** MVC and MVO follow MICOR diagonal reading (2a). Reading (2b) puts MVC on the pressure upstroke, so it was not used for training.
- **Recording choice:** "maximum effect" in Table 3 is read as the last recording, because EDV is not in the data.
- **Questions for the paper's authors** are recorded as a `methods_unavailable` finding, eight in all. No question was put to a reader.

## 3. Protocol points
1. Several claims list a blocked claim under `depends_on` but use only its method (the MICOR labels), not its result. I tested them and recorded this as a deviation.
2. The five-seed rule means retraining a network five times. It did not fit one 60-minute notebook, so I split it across two seed notebooks. One shared network is seeded from detection-pooled's seed, not each claim's own.
3. `entry.py run` is all or nothing. A transient PhysioNet 502 in one notebook forced a full 110-minute rerun; I added retries to the file reader.
4. The protocol's precedence covers the paper's own code, not code of a cited reference that the dataset page links. I used reference 8's code as the basis for stated assumptions.
5. fig9's criterion defines no partial outcome; I judged it partial because two of its three parts hold.
6. It is unclear whether a finding's `output` may point to a claim cell; I used `claim:dataset-composition` for the missing-signals finding.

## 4. Runtime and failures
- The final `entry.py all` took about 111 min: 22, 43 and 45 min for the three notebooks.
- The first full run failed on the PhysioNet 502 described above; the rerun with retries passed.
- Several untracked dotfiles (`.bashrc`, `.mcp.json`, `.vscode`, and others) are in the repository root. I don't know where they came from and did not touch them; they should not be committed.
