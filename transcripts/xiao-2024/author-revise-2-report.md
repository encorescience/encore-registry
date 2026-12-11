No outcome changed. All 29 claims keep the outcomes the round-2 verifier agreed with, and nothing is written under `proposed`. I re-ran the entry with `python tools/entry.py all entries/xiao-2024` and it passed (44.7 min). `check` reports 0 errors, and the conclusions match the new numbers.

**Added in reply to the report**
- **Re200908 and the clock checks.** A new data-check cell (tag `finding-clock-unestablished`) scans each session where a clock check failed. It shifts the rasters against the behaviour by −10 to +10 s and compares one normal session of each monkey as a reference.
  - 7 of the 11 sessions without an established clock respond to image onsets.
  - Bf210826, Re200908, Ve210413 and Ve210414, plus Re200911 and Re200923, show no clear response at any offset.
  - The paper's code lists no visually selective unit in the three Re sessions.
  - The files cannot show whether those arrays were unresponsive or the rasters run on another clock. I recorded this as new finding 7 (about the data, rated minor, added at the end).
- **The same claims without the 11 sessions.** fig1g, fig3h, fig4a and fig4c now also run without the 11 sessions, as fig3b already did. All give the same outcomes.
- **fig4c.** The notebook now prints the windows that fail reading (a): V1 at 150, 750 and 1,200 ms; V2 at 0 and 1,200 to 1,450 ms; AIT only in the window centred at image onset.
- **Question for a reader.** The verifier found that the claims file measures fig4c's drop from the onset-centred first bin. I added this to the new `questions/xiao-2024.yaml` and left the claim unchanged.

**Corrected**
- **fig4c unit counts.** 17,951 selective units, of which 12,526 have valid values, and 12,506 are judged in the five areas with at least 25 units. The verifier's 12,519 includes the 13 PIT units, which fall under that minimum.
- **fig1g, V1.** Now reads "no significant rise" (0.793 to 0.811, paired CI −0.045 to 0.076).
- **Unit counts.** The Summary and README no longer say units match the paper. They give 66,745 and 63,734 against 66,260 (0.7% above and 3.8% below).
- **README.** The run time is now about 45 minutes, matching `runtime_minutes` in `entry.yaml`. The "most have few return pairs" sentence is replaced with the actual pair counts.
- **ed2bc.** The notes now say the outcome is sensitive to the unit set in both directions (r from 0.25 to 0.68 across the readings run).
- **Round-1 record.** The verifier's Problem 6 (presentation positions carry no unit) was missing from the round-1 reasons. I added it under fig4a, with its response.
- **Round 2 in the record.** Recorded for all 29 claims, each with the verifier's reason and my response. No `findings` block, since no finding is rated critical.

**Not done**
- Latency reading (a) is still not run (the verifier's Problem 3; it does not affect a conclusion).
- The face, latency and fig5hi claims remain blocked for time.

The working tree has files I did not create: changes to `tools/runner/chain.sh` (modified before this run started), and new untracked dotfiles (`.bashrc`, `.profile`, `.vscode` and others) plus a `scripts` directory in the repo root. I left them untouched; they should probably be kept out of the commit.
