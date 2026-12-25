The attempt on liu-2026-synchrony is finished. The notebook ran from a clean environment, `entry.py all` gave 0 errors, and the handover is in `executed/liu-2026-synchrony/handover/`. Nothing is committed or pushed.

Of the 39 claims, 28 were reproduced, 3 partially reproduced, 1 not reproduced and 7 blocked. Of the outcomes, 13 rest on a stated assumption and 2 change with the random seed.

## 1. Outcomes

"Assumed" means the outcome rests on a choice the paper leaves open.

| Claim | Outcome | Key result (paper's value in brackets) |
|---|---|---|
| fig1a, fig1b, fig1cd, fig1e, drg-response-latency | blocked, data missing | no recordings from dorsal root ganglia (DRG), no skin images |
| fig2-centre-stimulation-drives-s1 | partial, assumed | 332 units (273); the 5 Hz part holds |
| fig2-sustained-fraction | partial | 20 Hz 11.7%, 40 Hz 8.1%, physiological 24.7% (32.2, 26.0, 25.6) |
| fig3b-forepaw-responsive-sai | reproduced | 47.8%, 696 of 1,455 (47.3%, 695 of 1,469) |
| fig3c-forepaw-responsive-rai-similar | reproduced, assumed | 59.4%, 777 of 1,309 (60.3%, 773 of 1,282) |
| fig3d-sync-recruits-more-pads-forepaw | reproduced | +0.479 pads (0.493) |
| fig3d-sai-recruits-fewer-pads-forepaw | reproduced | -0.605 (-0.623) |
| fig3d-no-interaction-forepaw | reproduced, assumed | p = 0.32 (0.36) |
| fig3e, fig4e | blocked, data missing | no recording sites from histology |
| fig4b-hindpaw-responsive-sai | reproduced | 39.6%, 180 of 455 (38.2%, 174 of 456) |
| fig4c-hindpaw-responsive-rai-similar | reproduced | 58.0%, 283 of 488 (56.3%, 284 of 504) |
| fig4d-sync-recruits-more-pads-hindpaw | reproduced, seed-sensitive | +0.566, p = 0.034; one of three readings (0.658) |
| fig4d-sai-recruits-fewer-pads-hindpaw | reproduced | -0.694, p = 0.043 (-0.782) |
| fig6a-onset-interaction | reproduced | +0.284 (0.303) |
| fig6a-sync-larger-onset-sai-only | reproduced | all 18 readings agree |
| fig6b-sync-larger-sustained-forepaw | reproduced | +0.291 (0.286) |
| fig6b-rai-larger-sustained-forepaw | reproduced | -0.111 (-0.113) |
| fig6cd-no-layer-effect-forepaw | **not reproduced**, assumed | layer effect at onset, p = 0.005 (0.216) |
| fig6c-genotype-onset-difference | reproduced, assumed | p = 0.018 (0.0021) |
| fig6ef, fig6kl: no cell type effect | reproduced, assumed | no term below 0.05 |
| fig6g-no-onset-effect-hindpaw | reproduced, assumed | p = 0.078 and 0.14 (0.085, 0.127) |
| fig6h-sync-larger-sustained-hindpaw | reproduced | +0.210 (0.202) |
| fig6h-sai-smaller-sustained-hindpaw | reproduced | -0.125 (-0.130) |
| fig6ij-no-layer-effect-hindpaw | reproduced, assumed | smallest p = 0.283 |
| rai-larger-variability, forepaw and hindpaw | reproduced | 13 and 27 of 36 readings |
| async-sai-rarely-sustained | reproduced | 9.8% of units, against a 10% limit |
| rai-stronger-especially-async | reproduced, assumed, seed-sensitive | -0.315, p = 0.042; one of nine readings (-0.295) |
| fig7a-lfp-largest-in-layer-iv | reproduced | every reading agrees |
| fig7b-lfp-onset-no-difference | reproduced, assumed | fails if the magnitude is the largest deflection |
| fig7b-sync-larger-sustained-lfp-forepaw | reproduced | F = 29.5 (29.4) |
| fig7b-hindpaw-sustained-lfp-genotype-only | reproduced, assumed | genotype p = 0.0039, condition p = 0.18 |
| fig7b-hindpaw-lfp-smaller-than-forepaw | partial, assumed | smaller on average, but in 6 of 8 comparisons |

The one failure depends on where layer IV is placed. With the authors' own depths on the same spikes, the layer effect disappears (p = 0.146).

## 2. What was found

**The dataset**
- **Trial times (critical):** all six ALC files carry one trial table, which fits only ALC6_day2. I recovered the times of three others from their spikes. The authors' published rates match units there at the recovered times and none at the stated ones. ALC4_day3 and ALC4_day4 could not be recovered.
- **Raw clock (critical):** in all 32 files with raw data, the raw streams run about 95 ppm slow against the spikes and trials. The error reaches about 115 ms by the end of a session.
- **LFP start (critical):** in eight files the LFP stream starts 4 to 16 ms after the AP stream, though both are stated to start at 0 s.
- **Major:**
  - Two files use condition codes 0 to 3 for two different things.
  - Unit depths, layers, cell types, the stimulated paw and the light onset are not given.
  - The DRG recordings and the histology are missing.
- **Minor:** the raw voltage scale is wrong, and some raw data are absent.

**Main assumptions**
- The recovered trial times.
- Only units at 0 to 1,200 µm of depth are counted.
- The ZETA test uses the toolbox's default window.
- The z-score baseline pools all of a unit's trials.
- How the earliest current sink is found. I tuned that search to the authors' published depths before running any layer test with it.
- The LFP magnitude is the mean in the window.

**Questions for the paper's authors** (six, recorded as findings)
1. How did the ZETA test combine conditions, and with what window?
2. What made a pad responsive?
3. How were the z-score baseline and the "largest response" defined?
4. How was the current sink found, and what are the unit depths?
5. How were the LFP magnitude and its pad chosen?
6. What are the true ALC trial times, and which units are the 273?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Tuning on the authors' results.** It does not say whether an unspecified method may be tuned on the authors' published intermediate results. I did so for the layer IV search, disclosed it, and kept the authors' depths as a variant.
2. **Authors' results as checks.** It does not say whether such results may be used to check the attempt. I used them for checks and variants, listed them under `inputs`, and took no outcome value from them.
3. **Shared selections and seeds.** Each claim has its own seed, but many claims use one selection of units. They share the seeds of fig3b and fig4b, noted as a deviation.
4. **Claims passing under different readings.** "Any reading may match" lets linked claims pass under readings that conflict. The two hindpaw pad claims do. I applied the criteria as written and said so in the notes.
5. **Meaning of `assumed`.** It is unclear whether it applies when a criterion accepts any reading. I set it only where another plausible choice would change the outcome.
6. **Mixed criteria.** Some criteria combine an effect with an absence, such as the hindpaw sustained LFP claim. I adopted one reading and marked it assumed.
7. **Recovering metadata from responses.** There is no rule for repairing trial times using the response being tested. I required agreement between two halves of the units and a clear margin over the next best shift.
8. **No partial rule.** The criterion for fig2-sustained-fraction does not define a partial outcome. I used the general definition, as one of three values is in tolerance.
9. **Standalone finding cells.** Cells should load only what they need, but some checks need every session. The raw-clock cell starts with a one-file version; most of the others reuse data already loaded.

## 4. Runtime and failures

- The final run took 28 minutes, and its numbers match the previous full run.
- The first full run ran out of memory while loading raw data. I now keep less per session and use three workers.
- R cannot be locked in this environment, so the mixed models are written in Python. They match the paper's printed estimates for Figures 6A, 6B and 6G to three decimals.
- No claim was blocked for time.
