The reconciliation block is written into `attempts/kaku-2025-02.yaml`, and `python tools/entry.py check entries/kaku-2025` reports 0 errors. I added `entries/kaku-2025/earlier_findings.ipynb` and listed it in `entry.yaml`. `entry.py all` then passed on both notebooks: the analysis notebook in 2859 s and the new one in 610 s. Re-locking changed nothing. Nothing is committed.

**1. Blind: yes (`blind: true`).** The audit printed 8 lines and none of them points at the earlier attempt's results. They are the README's link to the pilot notes, the repository README, the clone of the paper's own code (NuoLiLabBCM/KakuEtAl2025) and the runner URL in the provenance.

**2. Earlier findings.** All 15 are still present, which is expected since both attempts read version 0.251027.1953. Seven of them were not among kaku-2025-02's findings. I checked those in the new notebook, and the numbers came out as the earlier attempt recorded them, so I added each to kaku-2025-02 with `found: on_prompt`, as findings 14 to 20.

| Earlier | Topic | Status | Now |
|---|---|---|---|
| 1 | spike_times_index holds start offsets | still_present | 1 |
| 2 | histology longer than units in 19 files | still_present | 2 |
| 3 | age P210W to P303W, stimulus 'photostim' | still_present (checked) | 14 |
| 4 | hemisphere text opposite to ccf_x (99.5% of units) | still_present (checked) | 15 |
| 5 | 3D idx is trial minus one in 19 sessions | still_present (checked) | 16 |
| 6 | 3D axes and units not described, no target per trial | still_present | 5 |
| 7 | all trials start at 0 | still_present | 3 |
| 8 | two-probe behaviour deposited twice, row counts | still_present (checked) | 17 |
| 9 | later airflow-tongue lag in DL029 to DL034 | still_present (checked) | 18 |
| 10 | cued task, photostimulation, rats and videos missing | still_present | 4 |
| 11 | drift metric and filter order: code against Methods | still_present | 9 |
| 12 | which MI significance test | still_present | 9 |
| 13 | swallow MI normalisation | still_present (checked) | 19 |
| 14 | how the preBötC and IRN/PARN regions were drawn, 43 recordings | still_present | 7 |
| 15 | unequal peak windows (random split) | still_present (checked) | 20 |

Earlier finding 11 has two parts. kaku-2025-02's finding 9 covers only the filter order. The drift-metric part appears only in that attempt's notes on the `units-count` claim.

**3. New findings in kaku-2025-02:** 6, 8, 10, 11, 12 and 13.

**4. Outcomes that changed:**

| Claim | Earlier → now | Cause | Confidence |
|---|---|---|---|
| units-count | not_reproduced → partially_reproduced | label (same counts; the earlier attempt read "no partial outcome in the criterion" as not reproduced); supports partially_reproduced | high |
| region-spike-rates | not_reproduced → partially_reproduced | label (21.26/27.24/10.91 against 21.3/27.3/10.9); supports partially_reproduced | high |
| ed1-unidirectional-models-fail | reproduced → blocked | reading: what the Methods' "empirically observed range" of breath intervals is. The earlier attempt used only the 95% range; this one also ran four others, two of which give +17.6 and +19.4 ms. | medium |
| fig2f-breathing-units-location | blocked → reproduced | reading: the AMB extent is taken over the whole nucleus or per 100 µm step. The earlier attempt ran both and they disagreed; this one ran only the whole nucleus. | high |
| ed8bc-prebotc-inspiration-phase | blocked → reproduced | reading: the same AMB-extent choice | high |
| fig2h-swallow-units-location | blocked → partially_reproduced | error in this attempt: its fig2h cell runs only reading (a) of the swallow MI normalisation, but the claims file needs both. Under (a) it finds 3 of 5 regions. | medium |

**5. What did not fit:**
- `docs/pilot-notes.md` has no section after pilot-14, so I could not read the changes to pilot-20 there. I took the `protocol` text from `docs/protocol.md` instead, which names three changes: severities from pilot-18, the finding's code and versions from pilot-19, and no passed checks recorded as findings from pilot-20. Nothing records what pilot-15 to pilot-17 changed.
- Finding 16 (earlier finding 5, the 3D idx offset) is rated `critical`, following the earlier attempt's later review. Under the protocol a verifier checks critical ratings in round 2, but a finding added `on_prompt` has no verification round, so no verifier has seen this rating.
- I did not recheck earlier finding 15 on Fig 4e, nor finding 9's count of inspirations inside a tongue protrusion. The notes say so.
- Untracked dotfiles and folders I did not create (`.bashrc`, `.gitconfig`, `.vscode`, `scripts` and others) appeared at the repository root during the run. They should stay out of the commit.
