I wrote `claims/glassburn-2026.yaml`, and the quote checker reports 0 problems. A second reader still has to check it against the paper. I did not commit anything or look at the dataset's files.

**Text read**
- I read the version of record (PMC13577689 full text): main text, legends, Methods, and the appendix (Tables A1 and A2, legends of Figures A1 to A5).
- The only supplement is the peer review history. I read it, and it adds no methods.
- The paper links no code, so nothing outside the paper settles its open details.
- On the archive I read only the dataset's title and description.

**Claims**

| | Count |
|---|---|
| Claims | 46 |
| With a quote | 45 (the other is read from Table A2 and marked `inferred`) |
| With statistics | 26 |
| With expected values | 17 |
| With a criterion | 46 |

**Details the paper leaves open, with the readings named**
- **Light-evoked response:** identified by eye, on at least five sweeps, with no threshold given. Readings are the authors' call per cell, or a call from the traces.
- **Failed release:** the authors' values, or no deflection beyond baseline noise.
- **Burst-wave firing:** no interval or afterhyperpolarization threshold. Readings are the authors' call, or a call from the traces.
- **Rebound firing:** after any hyperpolarizing step, after the −100 pA step, or the authors' call; each from rest or from −60 mV.
- **Puncta counts:** denoising and pixel thresholds are not given. Readings are the authors' counts, or a recount from the stacks.
- **Puncta ANOVA:**
  - How the ten regions of interest per mouse enter the model: as repeated measures, or averaged.
  - Which NOS-Cre counts (manual or automated) enter the within-mouse rows.
  - Which model the Tukey-Kramer tests come from: the repeated-measures model, or a one-way ANOVA.
- **PV+ maximum firing rate:** spike count per step, or the inverse of the shortest interval.
- **Evoked-rate ANOVA:** all shared current steps, or positive steps only.
- **Smaller points:** the anterior/posterior border for patched cells, when gabazine counts as having eliminated a response, and whether amplitude is signed or absolute in Figure A5D.

**What my arithmetic on the printed numbers showed**
- The printed chi-square P values match only without continuity correction. With correction, the two main targeting results give P = 0.061 (cells projecting to the hippocampus) and P = 0.053 (burst-wave cells). Both are listed as variants.
- The between-mouse rows of Table A1 fit the automated counts, not the manual ones.

**Missing or inconsistent in the paper**
- No PDF of the article was supplied, so I did not see the figures. I read the panels from their legends and the text that cites them.
- The paper reports 290 patched cells, 65 mice and 22 burst-wave cells, but the groups it names sum to 263, 60 and 20.
- It does not explain several small exclusions: 183 against 184 cells, 31 against 32 responses, 21 against 23 inward responses, and the subsets used for firing rates.
- The paper does not list the tracing and immunohistochemistry data (Figures 1, A1 and A3) among its deposited data. Those claims are included, but may turn out to be blocked.
