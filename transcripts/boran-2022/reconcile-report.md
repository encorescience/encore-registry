I've written the `reconciliation` block at the end of `attempts/boran-2022-02.yaml` (119 added lines, nothing else changed), and `python tools/entry.py check entries/boran-2022` reports 0 errors. No `earlier_findings.ipynb` was needed: boran-2022-02 reports all eight earlier findings itself, so none was checked again on the data and none was added with `found: on_prompt`.

**(1) Blind: yes.** `tools/blind.sh audit` printed four lines. Three are the generic link to docs/pilot-notes.md in the author prompts. The fourth is the author writing its own boran-2022-02 record. In the transcripts, the author knew this was a blind repeat attempt but never mentions boran-2022-01 or its results.

**(2) Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Spikes may be misaligned with the trial table; workload signal at chance | still_present | 4 |
| 2 | Unit location is the label of the macro contact numbered like the microwire | still_present | 2 |
| 3 | No unit region or microwire location in the files | still_present | 5 |
| 4 | Participant 12's sessions deposited twice, same start time | still_present | 1 |
| 5 | Response timestamps fall before test onset | still_present | 3 |
| 6 | 174 to 192 trials per session, gaps not documented | still_present | 6 |
| 7 | Spikes stored only inside trial windows | still_present | 9 |
| 8 | F = 48.47 comes from medians; 118 ms matches the slope on the set-size step | still_present | 11 |

Some parts of earlier findings are not repeated in 02, and the notes say so:
- **Finding 1:** the evidence for a shift of three trials. Finding 4 of 02 found that no circular shift brings the signal back.
- **Finding 3:** the five units on bundles PCL, HL and HR that the subject descriptions do not list.
- **Finding 7:** the fixation period being a fixed 0.9 s where the task description says it is jittered.

**(3) New findings in boran-2022-02:** 8 (ECL and LR shafts labelled in the wrong hemisphere), 10, 12, 13, 14 and 15. Finding 7 is the part of earlier finding 4 about the shared start time.

**(4) Outcomes that changed.** All three are `reading` with high confidence:
- **neurons-recorded** (reproduced, now partially_reproduced): 133 units have no MTL label on their shaft's deepest contact. 01 placed them by the nearest contact with an MTL label, giving 467, 196 and 146. 02 left them without a region, giving 362, 168 and 146. Putting them by shaft name gives 495 or 493, 168 and 146, so the entorhinal count is outside tolerance either way. 01 chose its rule after seeing the counts, as its own record says. Supports partially_reproduced.
- **fig2c-maintenance-neurons** (reproduced, now partially_reproduced): it inherits that region choice. With the 133 units placed by name, both attempts get 59, 20 and 15; leaving them out gives 46 in hippocampus. I gave no supported outcome here.
- **fig4c-distance-largest-in-maintenance** (partially_reproduced, now reproduced): on the same whole-trial analysis the numbers agree, with fixation largest (5.777 and 5.78). 02 judged the claim only on time points away from the trial edges. There, maintenance is largest only with the claim's seed, in 47% of runs, and fixation is larger when trials are subsampled. Supports partially_reproduced.

**(5) What did not fit the protocol**
- docs/pilot-notes.md has sections only up to pilot-14, so nothing there describes pilot-15 to pilot-20. I took the pilot-18 to pilot-20 changes from docs/protocol.md instead: findings rated by severity, each finding pointing to its notebook cell, and passed checks no longer recorded as findings. None of these explains an outcome difference.
- The repository has a single commit, so the "entry as of the earlier record" is the current commit. I used the `earlier-entry/` copy for the earlier code.
- `git status` lists some untracked dotfiles plus `scripts`. The ones I looked at (`.bashrc`, `.idea`, `scripts`) are null-device placeholders from the sandbox, dated 10:42, before this run's work began. I didn't create or touch them.
