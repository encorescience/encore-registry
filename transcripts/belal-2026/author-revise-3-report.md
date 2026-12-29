Round 3 is applied, and both notebooks passed on the re-run with `entry.py check` reporting 0 errors. Nothing is committed.

**Outcome changed**
- `figs3-gaba-synapse-threshold` went from blocked (`too_large`) to `not_reproduced`, and its `proposed` block is removed. The verifier agreed: with glutamate alone the control model fires 3 spikes, and it first fires fewer at 24 GABA synapses, outside 20 ± 2. With M1 the count stays at 3 at every N, and the GABA PSP rises at every step. The impedance part is still not run.

**Proposals still standing:** none. That was the only one, and no other outcome changed.

**Other changes in this revision**
- **Counts:** the README and the main notebook now give 35 of 44 claims tested: 30 reproduced, one partially reproduced, four not reproduced, and 9 blocked. The simulation notebook's conclusion and summary show the new outcome.
- **Spike timing:** the conclusion now says the last spike is already later at 16 and 20 synapses (243.0 and 251.5 ms, against 231.0 ms with glutamate alone).
- **PSP baseline:** the record and cell 16 now describe the paper's measurement the same way. I checked this against the paper's notebook on GitHub: it uses a 40 ms baseline with the window starting at 40 ms.
- **Reader question:** the verifier's points on how "about 20 synapses" should be read are added to the existing figs3 question in `questions/belal-2026.yaml`.
- **Verifications:** round 3 is recorded with the verifier's agreement, its reasons and my response.

**Run-time figures differ from run to run.** One impedance computation took about 75 s in the reviewed run and about 49 s in this one, so the total estimate went from 66 h to 42 h. The record's notes now quote this run's values (49 s and 42 h), and the estimates for the seven claims blocked as too large are also updated to this run's printed values. The notebook's conclusion no longer gives a figure of its own ("tens of seconds", "more than a day"). I re-ran the entry a second time after making that wording fix.

**Two things to check**
- I ran `python tools/entry.py all entries/belal-2026 --max-minutes 80`, not the default limit of 60 minutes. The previous run's main notebook took 65 minutes, so the default could have failed it. This time the main notebook took 54 minutes and the simulation notebook 47.
- The working tree shows untracked entries at the repository root (`.bashrc`, `.gitconfig`, `.idea`, `scripts` and others). They are sandbox device mounts, not files I created. I left them alone, but they should not be committed.
