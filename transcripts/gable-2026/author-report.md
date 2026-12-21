I tested the four claims the dataset can test and blocked the other 30. The entry is at `entries/gable-2026`, the record at `attempts/gable-2026-02.yaml`, and the handover package is in `executed/gable-2026/handover/`. I did not come across any earlier attempt's results.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| `figs4-session-selection` | not reproduced |
| `figs4-lowest-couplers-correlated` | reproduced, resting on an assumption (0.0547, Holm p 0.0007; tolerance starts at 0.054) |
| `figs4-high-couplers-correlated` | not reproduced, resting on an assumption (lowest of the three bins 0.0046, p 0.54) |
| `figs4-middle-couplers-not-correlated` | reproduced, resting on an assumption |
| 30 claims on the paper's own imaging | blocked, `data_missing` (not in DANDI:000010 or any public archive; the code repo holds no data) |

No outcome changed across the five seeds. All 34 claims and 8 findings are recorded.

**2. Dataset, assumptions and questions**

- **Version:** 0.220126.1905, the only published version.
- **Duplicated units (critical):** all 72 phototagged units (45 PT, 27 IT, in 50 of 99 files) appear a second time, labelled "Pyr", with identical spike times. Kept in, they double the top coupling bin's difference (0.130 against 0.055 without them).
- **Missing photostimulation records (major):** 10 files declare stimulation sites but hold no photostimulation record, so the paper's exclusion of those trials cannot be applied there.
- **Minor findings:**
  - Every trial is labelled "audio delay", but the files' own description says the task is tactile.
  - Photostimulation events do not name the site that was lit, and their codes are undefined.
  - Spikes exist only in the first 5.5 s of each trial, so the response epoch of early-lick trials is missing.
- **Checks that passed:** spikes and trial events share a clock, except in one session (210862_20130626) where it could not be established. No file is deposited twice.
- **Selection:** none of 64 combinations of open details rebuilds the paper's 8 + 3 mice in 20 sessions; the closest is 7 + 3 mice in 17 or 18 sessions, and only with the duplicates kept.
- **Adopted reading:** because the readings give different outcomes, I adopted the one best supported:
  - each unit counted once (the protocol's rule for duplicates);
  - only units above 0.5 Hz, since the paper's code prints 18 to 25 neurons per session;
  - the firing rate measured in the analysed windows, which the paper calls "session-wide" in the same paragraph;
  - CL/CR/IL/IR trials only;
  - the Ai32 crosses counted as the two Cre lines;
  - sessions without a photostimulation record used.
- **Question for the paper's authors** (recorded as a `methods_unavailable` finding): how they handled each of these six details.
- **Questions to a reader:** none.

**3. Protocol points**

1. The protocol has no rule for *units* deposited twice; step 1.2 covers recordings. I applied "count each once" to units and showed the as-deposited result as a variant.
2. The claims criterion says to "carry the readings that match", but none matched, and the protocol does not say how to choose among dozens of combinations. I ran all 64 and adopted one under step 1.6.
3. The claims file says the code's printed output was not used for expected values, but nothing says whether it may help choose a reading. I used it for that only and listed it under `inputs`.
4. `methods_unavailable` findings take no `about` field, so I left it out.

**4. Runtime and failures**

About 1 h 16 min of the 5 h allowed (finished 04:51 UTC). The notebook takes 561 s with 0.7 GB peak memory; most of it is streaming the metadata of 99 files. One development run failed on a function used before it was defined; I fixed it. The final `entry.py all` passed with 0 errors.
