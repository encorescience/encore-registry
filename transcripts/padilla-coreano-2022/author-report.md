I finished steps 1 to 6 for `padilla-coreano-2022` on DANDI:001749 version 0.260311.1727. Of the 46 claims, 5 were tested and 41 are blocked. Three of the tested claims reproduced, one partly reproduced and one did not. Every neural claim is blocked because the neural data and the task events are on different clocks, and the files don't give the mapping between them. The entry passes `python tools/entry.py all` (0 errors, notebook runs in about 2.6 min, peak about 1.1 GB). The verifier's package is built under `executed/padilla-coreano-2022/handover/`.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| ed5b-rank1-wins-most | partially reproduced: rank 1 won the most competitions (83% / 91% under the two tie readings), but the competition counts per rank are 12, 9, 11, 8 against the paper's 12, 12, 15, 14 |
| ed5d-subordinates-slower-latency | not reproduced: subordinates are slower (median 1.41 s vs 0.99 s), but the rank-sum p is 0.062 (KS p = 0.006) |
| ed5e, ed5f, ed5g | reproduced (port occupancy p = 0.63; pushing success p = 0.003 for both windows; time displaced p = 0.36) |
| ed5c | blocked, `data_missing`: no body weights. The rewards part holds (p = 0.88) |
| fig1i, ed5j, ed5k (HMM-GLM) | blocked, `metadata_insufficient`: the raw voltage is on the neural clock. The input itself matches the paper exactly: 965 labelled trials, 487 dom / 478 sub |
| 19 trajectory, SVM, responsive-cell and cluster claims, plus ed7b–ed7f | blocked, `metadata_insufficient` (neural clock; for the distance claims, also no port location and pose tracks not tied to the subject) |
| unimplanted cohort, AlphaTracker evaluation frames, alone sessions, phototagging, ex vivo, optogenetics (16 claims) | blocked, `data_missing` |

**2. What I found about the dataset**

There are 12 findings in the record:
- **Clock (rated critical).** At the stored tone times the neural data show no tone response. They do respond at a file-specific offset: in BLA1-3-1v3 the raw voltage responds on 19 of 32 channels 27.6 s before the stored tones and on 0 at them; in BLA1-3-2v3, 14 channels at 1.8 s before and 0 at them. A third file read (chrimson2-2-2v3) is unclear (5 of 32 channels at the stored times, 4 at the offset).
- **Spike scale (major).** In all 53 files the spike times end at the raw recording's length divided by 1.500, so tones continue after the last spike.
- **Major:**
  - All 5,879 units are labelled "unsorted"; the paper reports 998 curated cells.
  - The 10 "ephys" files hold no behaviour, though their description says they do.
  - 18 of 34 labelled files have fewer label columns than tones, without saying which tones.
  - The pose tracks are not tied to the subject, there is no port location, and the pose timestamps ignore the stated video offset.
  - The alone, phototagging, weight and optogenetic data are absent.
- **Minor:**
  - Reward delivery is stored 0.49 s after tone onset; the paper says 2 s.
  - Every file says "pair_in_dataset: not included", though 20 pairs are present.
  - One file has another session's start time.
  - One description names the wrong mouse.
  - Electrode locations are "unknown".

On the positive side, the dataset has 20 mice with units (matching the paper), the labels agree with the port entries, and the two files of each pair hold mirror-image labels.

Assumptions:
- Where a file has fewer label columns than tones, I chose which tones they belong to by agreement with the port entries. It only affects ed5d, and the outcome is the same on the files whose labels cover every tone.
- For ed5f, "whole competition" is read as the labelled −2 to 12 s window, and each mouse's pushing success is read from its competitor's labels.

Neither changes an outcome, so nothing is marked `assumed`. There are no questions for the paper's authors and none for a reader.

**3. Where the protocol was unclear**
1. When the neural clock cannot be established in any session, the protocol only says to name the session; it doesn't say whether to test on the stored clock or block. I blocked as `metadata_insufficient` and showed the evidence.
2. The severity rules conflict: "different clocks" is listed as critical, but "a clock that could not be established" is capped at major. I rated the offset critical, because it is shown in two files, and the ×1.5 scale major.
3. There is no outcome for a claim with one testable part and one part whose data are missing (ed5c, ed8fgh). I blocked them and gave the tested part in the notes.
4. It isn't clear whether expected counts that miss only because the dataset holds fewer sessions make a claim partial (ed5b). I chose `partially_reproduced`.
5. It isn't clear whether a blocked claim may point at a claim-tagged or finding cell. I did so for the HMM-GLM counts and the clock evidence.

**4. Runtime and failures**

The run took about 55 minutes (10:35 to 11:30 UTC). The notebook takes about 2.6 minutes. Two quick attempts to match spike times to the raw voltage directly were inconclusive and were not used for any outcome. I came across no earlier attempt's results.

Files are in `entries/padilla-coreano-2022/`:
- reproduce_padilla_coreano_2022.ipynb
- padilla.py
- README.md
- entry.yaml
- requirements.in
- requirements.lock.txt

The record is `attempts/padilla-coreano-2022-02.yaml`.
