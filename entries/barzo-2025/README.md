# Barzó, Szöts, Tóth, Csajbók, Molnár & Tamás (2025) from dandiset 001281

Tests the findings of [Barzó et al. (2025)](https://doi.org/10.7554/elife.100390) that can be
tested on [DANDI:001281](https://dandiarchive.org/dandiset/001281/0.251110.1752), which holds the
current-clamp step recordings of 457 layer 2/3 pyramidal cells from 98 patients aged 1 month to
85 years, with each patient's age, sex, surgical procedure and brain region. The morphology,
spine labels and soma depths of the paper are not in it.

| Claim | Outcome |
|---|---|
| Cohort counts of Figure 1B (109 patients, 498 cells) | Blocked: data missing (not all deposited) |
| Patient sex, region and surgery counts | Blocked: data missing (11 patients not deposited) |
| Sample sizes of Table 1 (457 cells), series resistance parts untestable | Reproduced |
| Subthreshold features differ across age groups | Reproduced |
| Resting potential most positive in infants | Partially reproduced |
| Resting potential shifts from -60 to -68 mV before 40 years | Reproduced |
| Input resistance falls most after the first year | Reproduced |
| Tau higher in infants, conserved later (Table 1 values) | Partially reproduced |
| Sag ratio higher in late adulthood than in infants | Reproduced |
| Sag ratio rises consistently with age | Reproduced (assumption) |
| Input resistance and tau rise again after 40 | Reproduced |
| Changes within the first year | Reproduced |
| Action potential features differ across age groups | Reproduced |
| Rheobase lowest in infants, highest in adolescence | Reproduced |
| AP half-width declines with age | Reproduced |
| AP up-stroke slowest in infants | Reproduced |
| AP amplitude lowest in infants, lower in late adulthood | Reproduced |
| Infant cells separate on a UMAP | Partially reproduced |
| F-I slope does not differ across groups | Not reproduced (assumption) |
| First AP latency longest in infants | Partially reproduced (assumption) |
| Adaptation lowest in early childhood | Partially reproduced (assumption) |
| Tumor against hydrocephalus patients, passive features | Partially reproduced (assumption) |
| Tumor against hydrocephalus patients, active features | Not reproduced |
| Sex differences, passive features | Not reproduced |
| Sex differences, active features | Partially reproduced |
| About 10% of cells burst at stimulus onset | Reproduced (assumption) |
| Soma depth, morphology and spines (11 claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The files hold no series resistance, so the 331-cell set of the paper's action potential
analyses could not be formed; those claims run on all 457 cells, which decide their outcomes,
with three variants: the cells whose voltage jump at the step onset (an estimate of the series
resistance) is at most 30 MOhm, the 331 cells with the smallest jump, and the cells recorded with
the protocol of the Methods. The F-I slope, latency and adaptation claims come out differently on
the variants, so letting all cells decide is an assumption for these three. The traces are not
bridge balanced. Input resistance and sag ratio match Table 1 best with the onset jump taken out,
and tau with the onset jump taken out ties with a fit on the -100 pA step (5 of 7 means within
tolerance each). Checks made: counts of cells,
patients and age groups against Table 1; per-patient metadata consistency; patients against
Supplementary file 1; sampling rates, step durations, increments and holding currents; units of
the voltage and current series; the voltage response at the stimulus onset against a false onset
(the shared clock of stimulus and response); duplicate recordings (none found); the free-text
and amplifier fields of every file; fast events that stay below 0 mV, which counting APs at 0 mV
would miss; and the protocol variants by age group. The attempt
record, with the reasons and the differences from the paper's method, is
[`attempts/barzo-2025-02.yaml`](../../attempts/barzo-2025-02.yaml).
