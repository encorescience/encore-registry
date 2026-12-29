I wrote `claims/alagapan-2016.yaml`, and it passes the schema and quote checker with 0 problems.

**Text read**
- I read the version of record (PMC4811434): main text, Methods, tables, and the figure and S1 to S5 Fig legends.
- The supplied text drops the displayed equations, and there was no PDF. I read the equations from the Europe PMC version, and viewed Figs 1, 2 and 4 and S1, S3, S4 and S5 on the publisher's site.
- The paper links no code. On Zenodo I read only the title and description, which lists the deposited variables.

**Claims**
- There are 26 claims. All 26 have quotes and criteria, 14 have statistics and 13 have expected values.
- They cover the static model (4), the network model (5), artifact removal (1), P001 (7), P005 (4), P008 (4) and distance (1).

**Details the paper leaves open, with the readings named**

| Open detail | Readings |
|---|---|
| Unit of the t tests (no n given) | trial and electrode pairs; electrodes; trials |
| Endogenous peak | one per participant; one per state; centres of the Fig 4A shading; the printed 7.1 Hz for P001 |
| 3 Hz and 2 Hz bands | total width; half width; the narrower Fig 4A shading |
| P001 peak-frequency search | 5.6 to 11 Hz or 4 to 20 Hz; 7.1 Hz as the median of peaks or the peak of the mean spectrum |
| Static model | fixed strengths, normalisation, strengths of the three states, response function |
| Network model | band for the modulation index; 200 µs pulses at a 1 ms step; number of units (no value given) |
| Artifact removal | segment width read as 10 ms; no detection threshold given |
| S5 Fig | both states pooled or eyes-closed only; no test named, so the paper's one-sample t test is used |

Claims of absence are judged on the first reading only. Where the paper gives no threshold for the models, I turned its wording into comparisons, and the criteria say so.

**Inconsistencies in the paper, recorded in the file**
- **P005 error:** the eyes-open value after stimulation at 10 Hz is printed as 0.010 ± 0.001 with p = 0.280, which cannot both be right. I used a tolerance of 0.010, with the reason given.
- **Test type:** the Fig 4B legend says paired t test, while the text says one- and two-sample tests. The paired test is a variant.
- **P008:** Fig 4B marks an endogenous difference between states after stimulation that the text does not mention.
- **Response function:** the printed formula peaks at 100 ms, but Fig 1B peaks at about 5 ms.
- **P005 trial count:** Table 1 gives 18 stimulations, but its own design implies 16.

**Missing from the paper**
- There are no printed values for P008's endogenous modulation after stimulation.
- The archive description names no raw ECoG, which the artifact claim needs.
- It also does not mention the reduced-model simulations behind S1 Fig, so those two claims need a new simulation.
