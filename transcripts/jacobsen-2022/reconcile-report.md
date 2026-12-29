I've written the reconciliation block for `attempts/jacobsen-2022-02.yaml`. `python tools/entry.py check entries/jacobsen-2022` reports 0 errors, and both notebooks pass `run`: `reproduce_jacobsen_2022.ipynb` in 464 s and the new `earlier_findings.ipynb` in 28 s. Nothing is committed.

**1. Blind.** Yes, `blind: true`. The audit printed three lines, and none points at an earlier attempt. Two are the protocol text's link to the pilot notes, quoted in the author's prompt. The third is the author writing its own record, which matched only because the run URL contains `encorescience/encore`.

**2. Earlier findings (jacobsen-2022-01, 13 findings)**

| # | Earlier finding | Status | now |
|---|---|---|---|
| 1 | Curated subset; histology and imaging missing | still_present | 1 |
| 2 | No open-field epoch | still_present | 2 |
| 3 | Day-17 laser epochs labelled N/A | still_present | 6 |
| 4 | First TTL event of each epoch lasts 45 ms to 1.9 s | still_present | 5 |
| 5 | Pulses come in trains of six every 2.6 s, not "continuously" | still_present (checked in the new notebook, added on prompt) | 12 |
| 6 | LFP timestamps run backwards | still_present | 4 |
| 7 | waveform_mean is labelled volts but holds values of 30.6 to 243.3 | still_present (checked in the new notebook, added on prompt) | 13 |
| 8 | Day 14 session 2: printed values match the first 1800 s and first 275 pulses | still_present | 10 |
| 9 | Version 0.220426.0814 holds every asset twice | fixed: 0.220506.1516 holds 9 assets, 9 distinct sessions | — |
| 10 | Day-17 positions span about 75 cm | still_present | 3 |
| 11 | Question on the head direction score | still_present | 8 |
| 12 | Question on which day-17 laser epoch was used | still_present | 6 |
| 13 | Question on the shuffle shift | still_present | 9 |

Three of these matched findings carry different numbers in the two attempts:
- **LFP timestamps (6).** One attempt says they end at 120 to 180 s and the other that they run to about 1800 s. Both are right: the last timestamp is 119.996 to 179.996 s and the largest is about 1800 s.
- **Border score of T4 C50 (13).** The earlier attempt has 0.656 against thresholds of 0.663 and 0.555; this one has 0.482 against 0.495 and 0.223. The conclusion is the same in both.
- **Wrong unit (7).** I rated the added finding minor, following the protocol's rule for a wrong unit. The earlier review had rated it major.

**3. New findings.** None. Every finding the blind attempt recorded (1 to 11) is pointed at by an earlier one. Findings 12 and 13 are the two added on prompt.

**4. Outcomes that changed.** One: `figs3-stable-input-cell` went from partially_reproduced to reproduced.
- **Cause:** `reading`, with high confidence.
- **What differs:** both attempts compute the same numbers. The only difference is the open-field rate of sub-70375 day 14 session 2, whose tracking runs 2722 s. Over the whole tracked period it is 0.899 Hz; over the first 1800 s it is 1.064 Hz, against an expected 1.06 ± 0.106.
- **Which reading each took:** the earlier attempt rejected the 1800 s reading because it had been found from the expected values. This attempt adopted it after its first verification round, citing the Methods' "approximately 30 min".
- **Supports:** I set `supports: reproduced`, because the Methods' wording backs the 1800 s reading independently of the expected values.

`fig2b-inconclusive-similar-trend` exists only in the new claims file (blocked), so it is not compared.

**5. What did not fit the protocol**
- **Pilot notes.** `docs/pilot-notes.md` has no sections after pilot-14, and its pilot-14 section ends mid-sentence. I took the pilot-18, 19 and 20 changes from the notes in `docs/protocol.md`. All three change how findings are recorded and rated, and none affects the one outcome that differs. The `protocol` note says this.
- **Shallow history.** The repository has one commit, so `git show $c:entries/...` returns the new entry. The `earlier-entry/` copy was the only source for the earlier notebooks.
- **Claims file history.** For the same reason I could not see the earlier claims file. I relied on its `checks` log, which lists no change to the `figs3-stable-input-cell` criterion. That log does not record adding `fig2b-inconclusive-similar-trend`, though the earlier record has 28 claims and the new one 29.
- **Two earlier findings, one new finding.** Earlier findings 3 and 12 both point to new finding 6. Finding 6 states the fact but does not put the question to the paper's authors.
