All 34 claims are blocked. None of them can be tested on DANDI:001363 (version 0.260826.1943). The entry is written, locked, checked (0 errors) and run from a clean environment (pass, 623 s), and the verifier's package is built in `executed/ramachandran-2026/handover/`. Nothing is committed.

**1. Outcome per claim**

| Claims | Outcome |
|---|---|
| Rigid vs. flexible electrode artifact, 3 claims (fig1-flexible-no-artifact, fig1m, fig1n) | blocked, data_missing: there is no raw recording from a rigid electrode. For fig1-flexible-no-artifact the notebook reports the flexible half, as the criterion asks. |
| Signal quality over six weeks (figs1c-snr-over-weeks) | blocked, data_missing: no animal has weekly recordings |
| Simulations, 4 claims (fig2i, fig2jl, fig2m, fig2no) | blocked, data_missing: the simulation output is not deposited |
| RSU/FSU sorting (fig7a-cell-type-sorting) | blocked, data_missing: no file holds a waveform |
| figs2-arf-spike-rate-correlation and the 22 claims on RSU and FSU responses | blocked, data_missing: they all depend on fig7a |
| Temperature, 2 claims (figs5-temperature, figs5d) | blocked, data_missing |

The notes of the blocked claims give the responses with all units pooled. These are context only, not the paper's test, and decide no outcome.

**2. What was found about the dataset**
- **No waveforms anywhere.** The units tables hold only `spike_times`. The raw files (5 rats, 181 GB) hold no sorted units. Every neural result in the paper rests on waveform-based RSU/FSU typing. (major)
- **No trial times in 84 files** from 6 subject ids (BH677, BH678, BH694 to BH703). (major)
- **Recordings deposited more than once (critical).** Thirteen of BH674's files are BH678's, re-sorted, and all 14 of BH677's files are BH675's. Two sham files appear again under another subject. BH680's `3000_150_10V` is the same recording as BH703's `1500_600_10v`, two different conditions. Four pairs of files with trials each hold one recording under two subjects or two voltages. The files don't say which label is right.
- **One raw recording deposited twice** (BH643 `4500_67_50V`): traces and trial tables are byte-identical. (major)
- **Condition codes are ambiguous.** Stimulation parameters exist only in the identifier string. The middle number is a burst length in microseconds in some files and a count of 1.5 MHz cycles in others, so `1500_600` means 90% duty cycle at 50 V and 60% at 10 V. One code (BH677 `300_15000`) gives no possible duty cycle. Pressure is given only as voltage. (major)
- **Device mismatch.** The units files name a rigid NeuroNexus probe (A1x32-Poly3) with a three-column layout; the paper says every recording used a NET electrode. (major)
- **Minor:** 500 trials per file (346 to 495 in BH672's recordings of 12 May 2025) where the Methods give 505; 18 subject ids where the paper has 10 rats; subjects without trials have sex "U".
- **Paper inconsistency:** the Methods give a 300 µs burst for the 30 Hz, 0.6% condition, which is 0.9%. The files' `30_300` code reads as 300 cycles (200 µs = 0.6%).
- **Assumption, used only in the pooled context analyses:** 10 to 50 V correspond to 100 to 1300 kPa in order. No outcome rests on it, so there are no questions for the paper's authors. I asked a reader nothing; the claims file does not misread the paper.
- **Dataset to list:** none found beyond DANDI:001363.

**3. Where the protocol was unclear or missing something**
1. It doesn't say what to do with blocked claims when the data still allow related analyses. I kept every outcome blocked and put the pooled numbers, labelled as not judged, in the notes.
2. It doesn't say how to count a recording deposited twice when only one copy has trial times. I kept the copy with trials when the condition codes match, and dropped both copies when both have trials or the codes differ.
3. The `claim:<id>` tag is described only for tested claims. I tagged the flexible-half cell `claim:fig1-flexible-no-artifact` even though the claim is blocked.
4. The protocol asks for a seed sensitivity check but this attempt has no random draws, so it doesn't apply. No seeds were used.
5. The `finding-<name>` cells are to "load only what it needs", but the scan that finds duplicate recordings needs every units file. I kept the full scan in a sanity cell and wrote a short finding cell that loads only five example pairs.

**4. Runtime and failures**
- About 1 h 15 min of the 5 h run (17:50 to about 19:05 UTC).
- The notebook takes about 10 minutes; streaming the raw windows is about 6 of that.
- An early development run that read raw files in parallel reached 11.5 GB of memory. Fixed by capping remfile's cache and reading the files serially; peak is about 1.5 GB per file.
- `tools/entry.py` fails if run from the development venv (it has no `yaml`); I ran it with the system Python.
- Untracked files I didn't create (`.bashrc`, `.mcp.json`, `scripts`, and others at the repo root, plus `entries/ramachandran-2026/.claude/.cc-writes`) are left untouched.
