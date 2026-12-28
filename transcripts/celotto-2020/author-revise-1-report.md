I've worked through every point in the round-1 report. The entry re-runs cleanly with `python tools/entry.py all entries/celotto-2020` (about 6 minutes, deterministic) and `check` passes. Nothing is committed.

**Outcome changes**
- **fig17-simulated-spectrum** goes from partially reproduced to reproduced, as the verifier proposed. Reading (a) holds in 6 of 8 Keta2 sets. The paper ran one unnamed set, and the other single-set claims (fig5, fig12a) already count a match in one set. The notes now say the agreement is partly built in, since the model is driven by the set's own transition times.
- **fig19b and sim-excitability-map-random** keep their outcomes but are now marked `assumed`, because both rest on the Down firing rate, which the paper doesn't give.
- All other outcomes are unchanged, and the verifier agreed with them.

**A bug the verifier's requested output exposed**
Printing WaveHunt's final lag showed the reduction always stopped at a 5 ms floor in my helper and never reached unicity. 79 (Keta1) and 61 (Keta2) of the main reading's global waves held a pixel twice. The paper has no floor: the lag is reduced "until every identified wave respects the unicity principle". So:
- The reduction now runs until unicity everywhere, ending at lags of 0.09 to 1.8 ms.
- With one lag shared by all waves of a set, a lag that small splits the waves into 0.04 to 0.07 s fragments. The main reading is now the lag reduced only inside the waves that break unicity. Both rules are run, and the 5 ms run is kept as a variant.
- fig10, fig13 and fig14 keep their outcomes, but the numbers moved:
  - **fig14a:** Keta1 is now 28.20 mm/s, and 56 of 72 readings are within tolerance; the 16 outside all use the shared lag.
  - **fig14b:** Keta2 is now 31.07 mm/s, with all 72 readings within tolerance.
  - **fig13:** reading (b) passes in 12 of 12, reading (a) in 6 of 12.

**Outputs added**
- Final lags per set and reading, and how many waves still hold a pixel twice.
- Normalization by the absolute maximum (Section 3.1). Means fall by about a fifth and still match nothing.
- Excess kurtosis in the fig15 table.
- fig19a reading (a) run against every Keta2 distribution, not just one.
- fig18 pixels whose correlation peak sits on the edge of the ±10 frame window: up to 97% in t9, at most 0.9% elsewhere. Leaving them out, no run is within tolerance.
- fig13: the posterior-medial peak relative to the map maximum, the share of origins on the field edge, and a variant without the edge (4 of 12 readings keep reading a).
- A Down-rate sweep up to 100 spikes per neuron per second. At 50 and 100, fig19b passes (18.34 ± 5.90 and 22.45 ± 8.22 mm/s), but at 20 and above every simulated excitability map has spatial structure.
- A discussion of the archive metadata that disagree with the paper, including the 0.46 speed scale a 23 µm pixel would imply.

**Questions for a reader** (`questions/celotto-2020.yaml`)
1. Should the claims file's Down rates (its O9 readings, 1 and 5) go higher? Rates of 50 and above would change fig19b.
2. The fig13 posterior-spot test (any local maximum) is also met in Keta2, so it can't tell the mice apart.
3. Should the Section 3.1 "absolute maximum" be a reading of the normalization step? Under it, one fig15-excitability-skewed reading passes.

The round is recorded under `verifications`, with the verifier's reasons in its own words and my responses. Text was corrected in the notebook conclusions, summary, README, and the methods finding about WaveHunt. Round 1 rated no finding `critical`, so there is no findings review to record.

**Not done**
- I couldn't show the data descriptor's orientation figure in the notebook, because the entry check rejects code that reads image files. The notebook describes it instead. Turned so medial is up, it fits either orientation, so it doesn't settle fig13.
- There are untracked dotfiles in the repo root (`.bashrc`, `.idea`, `scripts`, and others) that I didn't create. I left them alone.
