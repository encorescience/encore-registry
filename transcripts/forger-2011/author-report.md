The attempt on forger-2011 is recorded and the entry passes its checks. Of the 24 claims, 7 were reproduced, 4 partially reproduced, 2 not reproduced, and 11 are blocked because the data are missing. The final clean run took 130 s with 0 errors, and the handover package is built. Nothing is committed.

The record is `attempts/forger-2011-01.yaml` and the entry is `entries/forger-2011/`.

## 1. Outcomes

"Assumed" means the outcome rests on my rule for which spikes count (section 2).

| Claim | Outcome | Main numbers |
|---|---|---|
| `fig2b-depolarizing-rms` | not reproduced | 11% less RMS current over the same 20 msec, or 60% with each RMS over its own duration; paper 40% |
| `fig2b-oscillatory-component` | reproduced | current goes positive, negative, positive under both phi values |
| `fig2c-rebound-rms` | not reproduced | 5 to 6%, or 33%; paper 22% |
| `figs1-endogenous-similar` | reproduced | cosine 0.99 and 1.00 with phi 1; not solved with phi 1.5 |
| `fig3d-index-gaussian` | reproduced | holds under every reading |
| `fig3d-spikes-above-2sd` | reproduced, assumed | 6 of 6 spikes, in two axons |
| `fig4-two-phases` | reproduced, assumed | 2 of 2 axons; 7 of 8 with the wider spike selection |
| `fig4-peak-few-msec` | reproduced, assumed | 2.2 and 1.7 msec before the peak |
| `fig4-early-depolarization-varies` | reproduced, assumed | axon 2 has it, axon 6 does not |
| `seven-axons-confirmed` | partially reproduced, assumed | two axons, two of the four parts |
| `fig5a-two-minima-rms` | partially reproduced | 51 to 55% less RMS current; paper 38% |
| `fig5b-model-matches-noise` | partially reproduced, assumed | 1 of 2 axons, with the maxima aligned |
| `fig5c-revised-model-matches` | partially reproduced | cosine up to 0.93, but the early phase stays (0.107 of the maximum; limit 0.1) |
| `fig3b-twenty-one-spikes`, `fig3c-optimal-elicits-spike`, `fig3c-rectangular-pulses-fail`, `results-model-waveforms-fail` | blocked, data missing | no 100 sec trial, no replayed average or model waveform |
| `fig6a-inhibitory-ratio`, `fig4-balanced-ratio`, `fig6b-inhibitory-matches-second-optimum` | blocked, data missing | no trials with inhibitory currents only |
| `fig7a-short-excite-long-inhibit`, `fig7b-correlations`, `fig7c-high-ph-shapes`, `fig7c-difference-more-pronounced` | blocked, data missing | no 20 msec currents, no stated raised pH |

The assumed "reproduced" outcomes are thin: four spikes in axon 2 and two in axon 6. Random times pass the two-phase test in 18 to 33% of repeats. Only axon 2 gives a real test of the 2 SD claim.

## 2. Dataset, assumptions and questions

**Findings about the data**
- The archive names a 2006 paper by the same authors as the source, and most conditions specific to the 2011 paper are absent (major).
- The noise is replayed: two stimuli account for 109 of 160 noise trials, across several axons, and this is not documented (major).
- The voltage channel of trial 1.10 carries no axon signal (major).
- Pulse trials are labelled 25 uA/cm2, but the traces hold 5 or 10 (major).
- `Irms.txt` differs from the traces by more than 3% in seven trials (minor).

**Assumptions**
- Most axons fire on their own, which the paper does not foresee. I used trials with 0.05 to 1 Hz, counting every spike, and kept only spikes that follow 50 msec of silence. Two other rules are shown, and several outcomes would differ under them.
- For `fig4-early-depolarization-varies`, the early phase is judged by its size against the late maximum.
- For `fig5b-model-matches-noise`, the maxima are aligned.

**Questions for the paper's authors**
- Which spikes enter an average when an axon also fires on its own?
- When does an early phase count as apparent, and how were the curves in Figure 5B aligned?
- What do the 40% and 22% measure?
- Was phi 1 used? The printed end state fits phi 1, not the stated 1.5, and the printed h of 0.5954 looks like a misprint.
- Which Poisson rate and trial length are right? The paper gives two of each.

I asked a reader nothing.

## 3. Protocol points

1. **Blocked dependencies.** A claim that depends on a blocked claim must be blocked, but the criterion of `seven-axons-confirmed` allows a partial test. I followed the criterion there and blocked `fig4-balanced-ratio`.
2. **Few spikes.** There is no rule for a test that passes on very few samples. I reported how often random times pass.
3. **Readings that disagree.** For readings listed in a criterion, "matches under any" and "the outcome they all give" conflict. I adopted one reading as an assumption where the criterion did not say.
4. **A guaranteed direction.** The optimized stimulus always uses less current than the pulse, so "weaker effect" means little. I recorded "not reproduced" for `fig2b-depolarizing-rms` and `fig2c-rebound-rms`.
5. **Model-only claims.** The checker requires `inputs` for `data: elsewhere` even when no data are used. I listed the source of the equations.
6. **Substitute conditions.** It is unclear whether a near condition (10 msec for 20 msec) can test a claim. I blocked those claims and showed the substitute without an outcome.
7. **Hashes in the header.** Listing every file's hash there is impractical for over 300 files. The header gives the hash of the checksum list, and a cell prints the first 16 characters for each file.

## 4. Runtime and failures

- The work took from 22:23 to about 22:50 UTC.
- The model solver did not reach the printed end state (h 0.5954); it got 43 to 52% of the way.
- My first search of the revised model at phi 1.5 settled on a poor solution. I replaced it with a stepwise start before the final run.
- The first check of the record failed on the missing `inputs`, now fixed.
