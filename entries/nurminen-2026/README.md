# Nurminen, Bijanzadeh & Angelucci (2026) from Dryad hqbzkh1x4

Tests the findings of [Nurminen et al. (2026)](https://doi.org/10.7554/elife.86334) on
[Dryad hqbzkh1x4](https://doi.org/10.5061/dryad.hqbzkh1x4) (version id 427265), spike rasters of
multi-units (MUs) and single units (SUs) in supragranular (SG), granular (G) and infragranular (IG)
layers of macaque V1. Of 53 claims, 22 are reproduced, 24 partially reproduced and 7 not
reproduced. An outcome marked (a) rests on an assumption about a method the paper leaves open, and
one marked (s) changes with the random seed.

| Claim | Outcome |
|---|---|
| Three example MUs: Fano-factor (FF) falls to the RF, then rises (SG), stays (G) or dips (IG) | Reproduced |
| FF falls and rate rises at every step up to the RF, all layers | Partially reproduced |
| Rate falls beyond the RF, most in SG | Reproduced |
| SG: FF higher at 2, 4, 8 times the RF and 26 degrees | Partially reproduced |
| IG: FF lowest at twice the RF | Reproduced (a) (s) |
| G: FF does not change beyond the RF | Reproduced (a) |
| RF-sized grating lowers FF below baseline, all layers | Reproduced (a) |
| The reduction is larger in SG than IG | Reproduced (a) |
| Twice the RF lowers the median FF in IG only | Not reproduced (s) |
| Per-neuron surround changes FF in IG only | Partially reproduced (a) |
| 26 degrees raises FF in SG (17.4%) | Reproduced (a) (s) |
| 26 degrees does not change FF in G and IG | Partially reproduced |
| MUs of every layer vary; most increases in SG | Reproduced |
| Diameter at the lowest FF | Reproduced |
| Diameter at the highest FF beyond the RF | Reproduced |
| Increases beyond the RF in all penetrations | Reproduced |
| Twice the RF: FF change and suppression do not correlate | Reproduced |
| Per-neuron surround: they correlate in SG | Not reproduced |
| 26 degrees: they correlate in SG and IG | Partially reproduced |
| Suppression is stronger in MUs whose FF rises | Partially reproduced |
| Significant increases are larger than decreases | Partially reproduced |
| Mean-matched FF: smallest grating above RF | Partially reproduced |
| Mean-matched FF: SG rises beyond the RF | Partially reproduced |
| Mean-matched FF: G and IG fall beyond the RF | Partially reproduced |
| SUs: FF falls to the RF in most | Partially reproduced (s) |
| SUs vary in both layers | Reproduced |
| SUs: twice the RF lowers FF in SG and IG | Partially reproduced (a) (s) |
| SUs: FF returns in SG at 26 degrees, stays low in IG | Reproduced (a) |
| SUs: diameter at the lowest FF | Reproduced (a) |
| SUs: diameter at the highest FF beyond the RF | Reproduced (a) |
| Three example MUs amplify FF for small gratings | Partially reproduced |
| 0.1 degrees raises mean FF in G and IG, not SG | Partially reproduced |
| 67% of MUs show both increases and decreases | Not reproduced |
| The largest increase lies below the RF | Reproduced |
| Largest increase smaller than largest decrease, SG and IG | Partially reproduced |
| Amplifiers have a lower baseline FF | Partially reproduced |
| Amplifiers have a lower baseline rate (4.1 against 6.0 Hz) | Partially reproduced (s) |
| 12 amplifying MUs in MK374 P2, no drops across depth | Not reproduced |
| One latent dimension is enough | Partially reproduced |
| Example penetration: shared variance (SV) higher at 0.1 than 0.5 degrees | Reproduced |
| Example penetration: SV at 26 degrees | Reproduced |
| SV falls at every step up to the RF | Partially reproduced (a) |
| RF-sized grating lowers SV below baseline, all layers | Partially reproduced (a) (s) |
| Twice the RF lowers SV in IG only | Reproduced (a) |
| Per-neuron surround does not change SV | Not reproduced (a) (s) |
| 26 degrees lowers SV in IG | Not reproduced (a) |
| 26 degrees does not change SV in SG and G | Partially reproduced (s) |
| Diameter at the lowest SV | Partially reproduced (a) (s) |
| Diameter at the highest SV beyond the RF | Reproduced (a) |
| Mean-matched SV: 0.1 degrees above RF | Partially reproduced (a) |
| Mean-matched SV: twice the RF has no effect | Reproduced (a) (s) |
| Mean-matched SV: 26 degrees raises it in SG and G | Not reproduced (a) |
| Mean-matched SV: far surround has no effect in IG | Partially reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The Methods place the analysis 50 to 450 ms after stimulus onset, and this entry follows them. The
paper's code analyses 0 to 400 ms, and with that window many of the printed values return; each
result is also given for it. The size-tuning fits start once, from the seed of the paper's code. With
the lowest-error fit of five starts four outcomes change: FF in IG at twice the RF (to not
reproduced), and SV at 26 degrees in IG, in SG and G, and the diameter at the lowest SV (to
reproduced). The attempt record, with the reasons and the differences from the
paper's method, is [`attempts/nurminen-2026-01.yaml`](../../attempts/nurminen-2026-01.yaml).

- `fano_factor.ipynb`: Figures 1 to 3 with their supplements, 10 to 13 minutes.
- `shared_variance.ipynb`: Figures 4 and 5 with the supplement, 8 to 10 minutes.
- `varsize.py`: loading the files, unit selection, Fano-factors, the size-tuning fits, mean matching
  and Factor Analysis. Other notebooks on this dataset can import it.
