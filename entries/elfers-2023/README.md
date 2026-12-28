# Elfers et al. (2023) from SPARC dataset 330

Tests the findings of [Elfers et al. (2023)](https://doi.org/10.1371/journal.pone.0282732) on
[SPARC:330, version 1](https://doi.org/10.26275/pa9i-likc), which holds Ussing chamber recordings of 433 human colon
samples from 95 patients. The paper's porcine recordings, distension volumes and filter experiments are not in it.

| Claim | Outcome |
|---|---|
| Isc keeps rising after the pressure is released (`human-response-outlasts-pressure`) | Reproduced |
| Serosal response peaks at 105, 110, 102 and 108 s (`human-pser-peak-time`) | Reproduced |
| Mucosal response peaks at 143.5, 147, 139 and 150 s (`human-pmuc-peak-time`) | Reproduced, on an assumption |
| Serosal response lasts 769, 973, 585 and 680 s (`human-pser-duration`) | Reproduced, on an assumption |
| Mucosal response lasts 789, 707, 538 and 624 s (`human-pmuc-duration`) | Reproduced, on an assumption |
| Serosal pressure evokes more than mucosal in ascending, transverse and sigma/rectum (`fig2a-pser-larger-than-pmuc`) | Reproduced, on an assumption |
| No difference between the sides in descending colon (`fig2a-descending-no-difference`) | Reproduced |
| The response is largest in transverse colon (`fig2a-transverse-largest`) | Partially reproduced, on an assumption |
| Response grows over 10, 20 and 60 mmHg (4.9, 18.8, 69.9 uA/cm2) (`fig3a-pressure-dependence`) | Not reproduced, on an assumption |
| Response correlates with pressure (r = 0.99), from 2 mmHg up (`human-pressure-correlation`) | Partially reproduced |
| Three distensions 30 min apart do not differ (`fig4a-human-reproducible`) | Reproduced |
| Cl-free buffer reduces the response by 71% (`fig5a-human-cl-free`) | Reproduced |
| Removing HCO3 as well reduces it more (`fig5a-human-cl-hco3-free`) | Reproduced |
| TTX reduces the response by about 27% in ascending colon (`fig6a-ttx-ascending`) | Partially reproduced, on an assumption |
| TTX has no significant effect in the other regions (`fig6a-ttx-other-regions`) | Reproduced |
| The response to mucosal pressure is not changed by TTX (`human-pmuc-ttx-insensitive`) | Reproduced |
| Piroxicam reduces the response by 42% (`fig7a-piroxicam-human`) | Partially reproduced, on an assumption |
| After piroxicam, TTX reduces the response by a further 18.6% (`fig7a-piroxicam-ttx-human`) | Not reproduced |
| TTX has no effect on PGE2 induced secretion (`human-pge2-ttx`) | Reproduced |
| Omega-conotoxin GVIA reduces the response by 15% (`human-conotoxin`) | Not reproduced, on an assumption |
| Neostigmine enhances the response (15.4 to 21.9 uA/cm2) (`human-neostigmine`) | Reproduced, on an assumption |
| TTX does not affect the neostigmine-enhanced response (`human-neostigmine-ttx`) | Not reproduced, on an assumption |
| Distension volume in human colon (`human-volume-correlation`, `human-volume-at-20-mmhg`) | Blocked: data missing |
| Filter in human colon (`fig8a-filter-human`) | Blocked: data missing |
| Porcine colon, 14 claims | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

"On an assumption" marks an outcome that would change under another reading of a detail that the paper and the claim's criterion leave
open, or without the depositors' marks. A reading that the criterion fixes is exempt. The two that matter most are
whether the amplitude is corrected for drift, as the dataset's Legend sheets describe and the Methods do not, and whether a drug is
compared with the same tissue or with another tissue of the same patient. Figure 3A and the correlation with pressure rest on one or two
tissues at each pressure other than 20 mmHg. For Figure 3A with one value per tissue, 20
against 10 mmHg has p = 0.12, so the criterion gives not reproduced. With two tissues at 10 mmHg that test could hardly have
passed (smallest possible p = 0.042), so the outcome is not evidence against the paper's finding. Counting every distension
would give reproduced. The durations rest on the depositors' own marks for the end of a response. The notebook shows every reading. The attempt record,
with the reasons and the questions for the paper's authors, is [`attempts/elfers-2023-01.yaml`](../../attempts/elfers-2023-01.yaml).

Data checks made in the notebook:

- counts of samples, patients, regions and sexes against the paper;
- the sampling step, and the pressure channel against the labelled pressure and duration;
- the clock of the comments against the pressure steps, with the comments shifted as a control;
- the depositors' "max" marks against a maximum found without them;
- every comment that is not a stimulus, mark or drug, and tissues with a response near zero, for filter recordings without a label;
- drug concentrations, and the channel each comment names;
- the deciding tests without the distensions of low pressure, without the viability rule, and with one value per patient;
- electrical stimulation responses (viability), the interval between distensions, and recordings deposited twice (none found);
- every file's SHA-256 against the manifest.

Files:

- `reproduce_elfers_2023.ipynb`: the analysis. It takes two to three minutes, most of it streaming the files.
- `ussing.py`: loads the recordings, turns their comments into stimuli and treatments, and measures the responses. Other notebooks
  on this dataset can import it.
- `prismstats.py`: Dunn's test after Kruskal-Wallis and Friedman tests, the repeated measures ANOVA with Holm-Sidak, and the paired
  tests, as the paper's software computes them.
