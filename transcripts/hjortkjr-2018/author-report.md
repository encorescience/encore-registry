The attempt on `hjortkjr-2018` is recorded and the handover is built. Of 28 claims, 19 are reproduced (7 of them on an assumption), 1 partially reproduced, 1 not reproduced and 7 blocked. The entry passes its checks and a clean run. I did not verify, commit or push anything.

## 1. Outcomes

F values are for 19 subjects after automatic cleaning. "Assumed" means another reading of the paper's methods gives a different outcome, or the paper names no test.

| Claim | Outcome | Result |
|---|---|---|
| alpha-oz-decreases-2back | Reproduced | F = 11.11, p = 0.0037 |
| alpha-nback-cluster | Reproduced | 39 electrodes, P = 0.0016 |
| alpha-no-noise-effect | Reproduced | p = 0.42 |
| theta-afz-increases-2back | Reproduced | F = 10.88, p = 0.0040 |
| theta-rises-at-trial-start | Reproduced, assumed | 0.86 and 0.87, rising to 0.98 |
| theta-no-clusters | Reproduced, assumed | smallest P = 0.023 |
| theta-no-noise-effect | Reproduced, assumed | p = 0.96; without cleaning p = 0.0013 |
| no-2back-specific-decline-in-power-or-pupil | Reproduced, assumed | EEG part only; smallest p = 0.137 |
| trf-late-positive-peak | Reproduced | 156 or 169 ms, by reading |
| trf-peak-latency-noise | Reproduced | +18.3 ms, p = 0.015 |
| trf-peak-amplitude-noise | Reproduced | p = 0.0004 |
| trf-peak-no-nback-effect | Reproduced, assumed | p = 0.27 (amplitude), 0.59 (latency) |
| entrainment-topography | Reproduced | r = 0.073 against 0.049, 19 of 19 subjects |
| broadband-entrainment-decreases-nback | Reproduced | p = 0.0008 |
| broadband-entrainment-decreases-noise | Reproduced | p = 0.0025 |
| broadband-entrainment-interaction | **Not reproduced** | F = 0.23, p = 0.64; 0 of 16 readings |
| band-entrainment-above-noise-floor | **Partially reproduced**, assumed | delta and theta are above the floor, but so is alpha |
| delta-entrainment-decreases-noise | Reproduced | p = 0.0012 |
| delta-entrainment-decreases-nback | Reproduced, assumed | p = 0.039; 4 of 16 readings |
| theta-entrainment-decreases-noise | Reproduced, assumed | p = 0.044; 10 of 16 readings |
| theta-entrainment-decreases-nback | Reproduced | p = 0.016 |
| Behaviour (3), pupil (3), clean against noisy envelope (1) | Blocked | `data_missing` |

## 2. The dataset, assumptions and questions

**Dataset**
- It holds what its description lists: 22 subjects with 40 trials each, 10 per condition. The MD5 matches, and the EEG follows each trial's own envelope in every subject.
- Button presses, pupil sizes, noise and noisy speech are missing (major).
- The EEG is raw, with no list of what the paper rejected (major).
- Time 0 is the noise onset, not the speech onset, and this is not documented. Speech starts at 1.51 s (minor).
- P2 is flagged as bad in 12 of 22 subjects, and in subject 7 it shares the same fast noise with four neighbours (minor).
- Each speech list was heard at only one noise level, which the paper does not say. Noise effects are therefore also differences between lists.

**Main assumptions**
- Automatic cleaning replaces cleaning by eye. I set its thresholds on the paper's counts before testing any claim.
- The noise floor is taken at the level of the group mean.
- The TRF settings follow the linked toolbox's defaults and the plain reading of the Methods.

**Questions for the paper's authors**
- What was removed in cleaning?
- Which penalty was used, and how were trials joined and r averaged?
- How was the noise floor computed?
- What comparison lies behind the "no similar pattern" statement?

I asked a reader no questions.

## 3. Where the protocol was unclear

1. **MD5 of a zip opened in place.** Reading members in place gives no whole-file checksum. I streamed the whole zip in order, hashed it, and checked each member's CRC.
2. **When agreement removes an assumption.** The claims file says an outcome resting on an open detail is assumed; the protocol says the outcome is the one all readings give. I set `assumed` only where readings differ or the paper names no test.
3. **Claims only partly testable.** There is no rule for a claim with one of its measures missing (here, pupil size). I tested the EEG part and recorded the gap as a deviation.
4. **Calibrating on the paper's counts.** The protocol does not cover this. I followed the claims file (O1) and show 80 and 100 µV variants.
5. **Findings cells that "load only what they need".** Each file is about 147 MB. These cells stream one subject and share it through a cache; the speech-list and missing-audio findings use tables already loaded.
6. **Development on streamed data.** The protocol does not say whether derived intermediates may be kept on disk. I kept filtered and reduced arrays in the temporary folder and deleted them; the entry itself writes no data to disk.
7. **40 mm neighbourhood.** On the standard template this gives 3.8 neighbours, not the paper's 7.6. I ran 40 and 60 mm on the first power reading, with and without cleaning, and the outcomes match.

## 4. Runtime and failures

- The notebook takes 11.4 minutes, about 9 of them streaming and cleaning. The whole session took under an hour.
- Nothing failed in the final run. Two script errors on the way, in the notebook builder and the record's YAML, were fixed.
- `tests/test_build_site.py` was not run, because pytest is not installed here.
- The variant using the files' own time 0 was not run for five claims (both cluster claims, the theta rise, the 2-back decline and the noise floor). The record says so.
