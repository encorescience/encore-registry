I've tested 5 of the paper's 30 claims and blocked the other 25. The entry is in `entries/locatelli-2021/` and the record is `attempts/locatelli-2021-01.yaml`. `tools/entry.py all` passed with 0 errors and the notebook ran in 126 s. I ran the handover (package in `executed/locatelli-2021/handover/`), did not verify my own work, and committed nothing.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| golgi-passive-properties | not_reproduced: no combination of readings within tolerance (0 of 20). Rin 228–252 MOhm against 176.7 ± 10.8; tau_vc 326–867 us against 246.4 ± 11.8. Only 6 cells. |
| sepsc-frequency-poisson | blocked, methods_underspecified: the rate runs from 2.05 to 94.2 Hz depending on the threshold. Under the readings the claims file names, about as many events are found on the inverted trace, so they count noise. |
| fig1c-isolated-mepsc-latency | blocked, other: none of the 3 eligible cells has an isolated m-EPSC. At the paper's 26 of 119 that is expected about half the time (p = 0.48). |
| fig1c-multimodal-latency | not_reproduced: first peak at 1.85 ms against 2.04 ± 0.05. The mean spans 1.83–2.82 ms over 32 readings and none is within tolerance; per file it is within tolerance in 0 of 16. |
| fig1c-isolated-depsc-latency | blocked, other: no eligible cell has isolated d-EPSCs. The only such cell (Subject06) breaks the paper's basal-current exclusion rule; as a variant that does not count, it matches by peak latency. |
| Firing, morphology and 23 plasticity, Ca²⁺ imaging and Table 1 claims | blocked, data_missing |

## 2. The dataset, assumptions and questions

**Version.** EBRAINS JNFA-HDP v1 (doi:10.25493/JNFA-HDP). It is the only published version, and the paper cites none. The data proxy returned an occasional HTTP 500, so the helper retries.

**What it holds.** 17 ABF files covering 10 cells from 7 folders: voltage-clamp IV (test-step) and EPSC recordings only. Six findings about the data:
- **Missing data (major):** there is no current clamp, TBS, drug, imaging or morphology data.
- **Wrong protocol description:** the description says the EPSC protocol is "5 pulses at 50 Hz", but every sweep holds one stimulus at 0.1 Hz.
- **Cells the paper would have discarded:** two cells have basal currents of -250 to -405 pA, beyond the -150 pA limit at which the paper discarded recordings.
- **Dates disagree:** folder dates and file headers differ for 5 of 7 folders, by 1 to 27 days. Subject05's cells C and D were recorded a day after A and B, so that folder may mix two animals.
- **Missing labels:** the "leak1" channel is undocumented and the IV files do not store their holding potential.
- **Sampling rate:** the IV files are at 20 kHz, where the paper says 50 kHz.

**Assumption.** I treated the EPSC files in one subject folder as one cell. The per-file results give the same outcomes, so no outcome rests on it.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings): how sEPSCs were detected; how tau_vc and Rin were measured; and how latency was defined (onset or peak) and how a cell's peaks were classed.

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Blocking dependent claims.** The protocol says a claim that depends on a blocked claim is blocked for the same reason. fig1c-multimodal depends on fig1c-isolated-mepsc, which is blocked only because no cell of its class exists; the shared method ran. I tested the dependent claim and recorded why as a deviation. The protocol should say whether "blocked for no units of a class" propagates.
2. **Readings that measure noise.** The protocol has no rule for this case. I added the inverted-trace null, judged that none of the readings had a basis in the paper, and blocked the claim as methods_underspecified with every result shown.
3. **Reading the files in memory.** The EBRAINS guide does not cover ABF files, and pyabf only opens paths. I wrote a small in-memory reader in the helper.
4. **No outcome for "no units of the class".** There is no outcome category for this, so I used `blocked_by: other`.
5. **`measured` with a missing value.** One expected value (the fourth peak) has no measurement, and `measured` takes numbers only. I gave 3 values and explained in the notes; the check did not flag it.

## 4. Runtime and failures

The work took about 40 minutes, from 10:38 to 11:18 UTC; the notebook runs in about 2 minutes. Besides the occasional proxy 500, there were two early errors, both fixed: pyabf's `headerText` and `np.fromfile` need a file on disk. Nothing failed in the final run.
