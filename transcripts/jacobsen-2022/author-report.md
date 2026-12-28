Seven claims were tested and twenty blocked. All nine NWB files are byte-identical on DANDI:000230 (0.220506.1516, the version the paper cites and the newest published) and EBRAINS:PH62-JRD (v1), so every result holds for both. The entry passes `check` with no errors and runs in 302 s. The handover is in `executed/jacobsen-2022/handover/`. Nothing was committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig5c-functional-cell-types | reproduced, assumed (shuffle shift) |
| fig5c-responsive-grid-cell | reproduced |
| fig5c-example-cells | reproduced (all 9 values match to the printed precision) |
| figs3-stable-input-cell | partially reproduced, assumed (17 of 18 values; 18 of 18 if the open field is the first 30 min) |
| figs4-nonresponsive-cells | partially reproduced (head direction score and tuning peak miss) |
| responsive-cells-at-19-days | reproduced |
| mec-inputs-from-two-weeks | reproduced, assumed (pulse time is the TTL onset) |
| 20 histology and imaging claims (Fig. 2–4, 6, 7, S1, S2) | blocked, data_missing |

No outcome depends on the random seed.

**2. Dataset, assumptions and questions**

What the data hold:
- Seven curated cells, which are the example cells of Figures 5C, S3 and S4. There is no histology or imaging.
- Unit ids encode tetrode × 1000 + cell (1089 is T1 C89), which no field says.
- With the first TTL event of each laser epoch left out, latency and fidelity measured from the TTL onset reproduce the printed values exactly.

Findings about the data:
- **Major:**
  - The datasets hold only that curated subset.
  - No file marks the open-field part. In sub-70375 day 14 session 2 the tracking runs 2722 s: the rate over the first 1800 s is 1.064 Hz (paper 1.06), over the whole tracking 0.899 Hz.
  - The day-17 positions span about 75 cm, against about 93 cm in every other session.
  - LFP timestamps restart at 0 two to four times within each file (format error).
- **Minor:**
  - The first TTL event of each laser epoch is not a 1 ms pulse.
  - The unit-id encoding is undocumented, and the two day-17 laser epochs are described only as "N/A".
  - The Figure S3 cell has a different id in each of its six sessions, and nothing in the files links them.

Assumptions:
- The shuffle shift is at least 20 s. Taken literally, Rowland et al.'s "± 20 s" finds no border cell.
- The open-field rate is taken over the whole tracked period.
- The pulse time is the TTL onset.

Methods came from Rowland et al. (2018) and the code it links (davidcrowland/archdata at commit 9452263).

Questions for the paper's authors, each recorded as a `methods_unavailable` finding:
- What is the head direction score? The paper prints 0.81, and the mean vector length is 0.90; Rowland et al. call these the same thing.
- What was the shuffle shift?
- Were open-field rates computed over the first 30 min?
- What made a cell responsive, and is the TTL onset the pulse time?

I asked no reader anything. I came across no earlier attempt.

**3. Where the protocol was unclear or missing something**
1. "Each of the day's sessions is tried" did not cover two laser epochs in one session (day 17). I tried each epoch and the two pooled. The paper's two day-17 cells each match a different epoch.
2. The claim's criterion for the Figure S3 cell needs a four-channel waveform match, but the files hold one waveform channel per unit. I relied on there being one unit per session and on the EBRAINS description, and showed the waveform correlations (0.918 to 0.998).
3. `tools/entry.py` needs pyyaml, jsonschema and nbformat, which were not installed. I ran it with `uv run --with ...`.
4. The protocol does not say whether a dataset should be read from one deposit or both when two deposits hold the same files. I read both, compared hashes and arrays, and analysed the DANDI copy.

**4. Runtime and failures**
The session ran from about 01:25 to 01:53 UTC. The notebook takes 5 min, 4 of them for the shuffles, with a peak memory of 395 MB. Nothing failed.

One thing to clean up: the harness left an empty `entries/jacobsen-2022/.claude/.cc-writes/` directory. Removing it needed approval this session cannot give, so it is still there. Git does not track empty directories, so it will not be committed.
