I've written the reconciliation and `python tools/entry.py check entries/jones-2021` passes with 0 errors. One problem: in my run of the entry, the blind attempt's main notebook `reproduce_jones_2021.ipynb` ran to the end but took 61 minutes (3639 s), over the 60-minute limit, so the run marked it FAIL. I didn't change that notebook, since it belongs to the blind attempt. The new `earlier_findings.ipynb` passed (741 s). After that run I added one markdown-only section (for earlier finding 13), which doesn't change any output. Nothing is committed.

**1. Blind:** yes (`blind: true`). The audit printed five lines. Three point to the protocol's pilot-notes link, one is the clone of the paper's own code repository, and one is the runner URL in the record the author wrote. None shows any earlier attempt's results.

**2. Earlier findings** (both attempts read the same version, 0.211118.1526, so nothing could have been fixed):

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | MUA spike times on a different clock from the LFP | still_present | 1 |
| 2 | Four mice have only CNO sessions | still_present | 3 |
| 3 | Cohort 3 has all vehicle sessions before CNO | still_present | 4 |
| 4 | LFP scale unclear | still_present (checked here, added with `found: on_prompt`) | 12 |
| 5 | Track session start times | still_present | 4 |
| 6 | Chakotay01 deposited twice | still_present | 2 |
| 7 | Session lengths and counts differ from the paper | still_present | 8 |
| 8 | A spike at exactly 0.0 s in every unit | still_present (checked here, added with `found: on_prompt`) | 13 |
| 9 | Undocumented electrode label tokens and session description | still_present | 7 (finding 5 covers the description) |
| 10 | Question on dentate spike amplitude units | not_checked: a question the data can't answer | |
| 11 | Question on which features were logged | still_present | 10 |
| 12 | Question on clock alignment | still_present | 1 |
| 13 | A check that passed (rated none) | not_checked: not a problem | |
| 14 | Question on tapers and z-scoring | not_checked: a question the data can't answer | |

What the new checks showed:
- **Finding 4:** every one of the 572 files says microvolts with conversion 1.0. The LFP hits the int16 limits in 135 of 402 home cage files. The ripple-band envelope is 60.9 file units in the home cage but 11.6 on the track. I rated it major.
- **Finding 8:** every unit with spikes, in all 572 files, has a spike at exactly 0.0 s. I rated it minor.

**3. New findings of jones-2021-02:** 6, 9 and 11.

**4. Outcomes that changed** (27 claims):
- **Different mice, `data_used`** (fig3d, fig3e, figs2a, fig4d): jones-2021-02 judged the rest claims on cohort 2 only. Its own all-mice numbers give the earlier outcome in each case.
- **Same numbers, criterion applied differently, `label`:**
  - fig3g: same pattern in both, but the later notebook's rule turns any significant PV-Cre increase into a partial result, though the criterion names no partial outcome.
  - tables2-rest-sg-pv: the earlier attempt called the same all-mice pattern partial; the later one allows only reproduced or not reproduced.
  - The 19 run and figs6/sex claims: both attempts saw the same cohort 3 confound. jones-2021-01 tested on the labels; jones-2021-02 blocked them, though its notebook gives the earlier outcomes on the labels. For 15 of them I set `supports: blocked`.
- **Different defensible method choice, `reading`:**
  - fig2ef-csd-sr: the CSD window starts at the SWR's start boundary in one attempt and at the threshold crossing in the other. Medium confidence, because the filters also differ.
  - tables4-genotype-baseline: SG frequency from peaks pooled over a region's sites versus one site per region. Medium confidence.
- No errors found in either attempt's code.

**5. What didn't fit the protocol:**
- `docs/pilot-notes.md` has no headings after pilot-14, so I described pilot-15 to pilot-20 from `docs/protocol.md` and `tools/entry.py`. None of those changes explains a changed outcome.
- The main notebook's 61-minute run is over the 60-minute author limit, though under the 80 minutes the pull request's checks allow.
- Within jones-2021-02, the partial-outcome rule isn't applied consistently: fig3g gets a partial result although its criterion names none, while tables2 is refused one for that same reason.
