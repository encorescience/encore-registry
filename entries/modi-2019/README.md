# Modi, Pimpinella, Pazienti, Zacchi, Cherubini & Griguoli (2019) from EBRAINS BY0J-9P9 and 9WBS-PK4

Tests the findings of [Modi et al. (2019)](https://doi.org/10.3389/fpsyt.2019.00513) that can be
tested on its two EBRAINS datasets: [BY0J-9P9](https://doi.org/10.25493/BY0J-9P9) (v1), the in vivo
CA2 and CA3 field recordings of anesthetized NLG3 knock-out mice and controls (Figures 2 to 4 and
S3), and [9WBS-PK4](https://doi.org/10.25493/9WBS-PK4) (v1), the three-chamber videos of Figure 1.

| Claim | Outcome |
|---|---|
| The CA2 spike-triggered LFP after a spike is reduced in KO (Figure 2D) | Partially reproduced |
| No difference in the CA3 spike-triggered LFP (Figure 2E) | Reproduced |
| CA2 low and high gamma relative power is reduced in KO (Figure 3B) | Not reproduced |
| CA2 theta relative power does not differ (Figure 3B) | Reproduced |
| CA3 theta, low and high gamma power are reduced in KO (Figure 3D) | Blocked: too large (needs CEEMDAN at 10 kHz) |
| High gamma occurrence is increased in KO (Figure S3) | Not reproduced |
| Theta and low gamma occurrence do not differ (Figure S3) | Blocked: too large (needs CEEMDAN at 10 kHz) |
| CA2 power before spikes is reduced in KO in all bands (Figure 4A) | Partially reproduced |
| CA3 power before spikes is reduced in KO in all bands (Figure 4B) | Partially reproduced |
| Three-chamber sociability and social novelty (Figure 1, five claims) | Blocked: data unreadable |
| Juxtacellular firing of CA2 and CA3 neurons (Figure 5, four claims) | Blocked: data missing |
| Open field, slices, histology, western blot (13 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper's analysis scripts are not public, and its relative power, occurrence and pre-spike power
come out on a different scale from the paper's under every reading of its Methods tried here, so
those outcomes say more about the method than about the data. The bands are extracted at 1 kHz in 5 s
segments, as CEEMDAN on whole 10 kHz files (about 38 CPU hours) does not fit the run; a check on the
first 5 s of every file at 10 kHz shows that the rate changes per-file band occurrence entirely and
high gamma power in part, and the outcomes that depend on it are blocked. The attempt record, with the reasons
and the differences from the paper's method, is
[`attempts/modi-2019-01.yaml`](../../attempts/modi-2019-01.yaml).

Checks made on the data (in the notebook's data check): file counts by region and genotype against
the paper's n; sampling rate, sweeps and duration of every file; channel names, units and ranges;
recording depth notes against region labels; the animals behind the date codes; and duplicate
recordings (none; no two recordings correlate above |r| = 0.11 in the 1 to 100 Hz band, and all 56
ETags differ). Each file holds one trace with no events, so there is no second clock to align.

- `reproduce_modi_2019.ipynb`: the analysis. It takes about 50 minutes, almost all of it the CEEMDAN
  decomposition of 4.5 hours of recordings at 1 kHz and of the first 5 s of each at 10 kHz, on four
  processes.
- `nlg3.py`: streaming the files from the EBRAINS data proxy, reading the .abf files in memory, and
  the measures of the paper's Methods (spike-triggered average, CEEMDAN bands, relative power, band
  occurrence, wave_clus-style spike detection, power around spikes). Other notebooks on these
  datasets can import it.
