I checked `claims/lemmik-2025.yaml` against the paper, made six corrections across five claims, and the file is ready for an attempt.

**Checker result** (the same before and after my edits): `claims/lemmik-2025.yaml: 22 claims, 22 quotes, 21 statistical values, 0 problems`

**Changes, by claim**
- **c2-sex-regional-volume**:
  - The statement said Cohort 2 shows sex differences "as Cohort 1 showed in adulthood". The paper never makes that comparison; it only cites Supplemental figure 5 beside the Cohort 1 sentence that many sex differences were gone by adulthood. I reworded it to say that.
  - The criterion said the male-larger clusters were "ventrally and caudally". I looked at the figure itself: they sit near the midline at mid levels and in the most rostral slices. I corrected this. The criterion now also says the directions are read from the image, because the legend gives none.
- **fig1-ko-validation**: the statement had the PCR gels covering both M0-like and M2-like cells. The gels are M2-like only; qPCR covers both. Corrected.
- **fig2efg-volume-variability**:
  - The hippocampal CV values in the statement (3.7 to 3.8% in vivo, 4.2% ex vivo) had no expected entries; I added them with 10% tolerance.
  - The criterion now names the possible readings of "overall" variability (median or mean of the 66 regional CVs) and "hippocampal" variability (dorsal or ventral hippocampus).
  - It also notes that the Methods say 72 regions and the legend 66.
- **fig4-maturation-efficiency-clustering**: the claim that the increase is significant only at 30 to 50% sparsity had no criterion. I added one from the Methods and the Figure 4 legend: one-sample t tests of the change, genotypes combined, BH correction over the ten sparsity levels. The paper doesn't define its Cohen's d, so the criterion uses the standard one and says so.
- **fig5a-edges-nbs-null**: the paper doesn't say whether N = 68, 15 and 1 counts all edges with |t| ≥ 2 or only the edges of the largest component. The criterion now names both readings.

**Still open** (each recorded under `checks`)
- **Cohort 2 design**: the paper, supplement and code don't give the Cohort 2 voxel-wise model (sex as a covariate or not) or any Jacobian smoothing, so the criteria list readings. If the readings disagree, the paper's statement that Cohort 2 was powered "with sexes combined" favours pooling the sexes.
- **c2-fa-null**: it rests on one sentence saying Cohort 2 FA gave null results. Its test is borrowed from the Cohort 1 methods, and the paper's 72-region atlas isn't public, so the white matter regions are approximated from the Allen atlas.
- **fig5c-networks-null**: the figure legend and the Methods name different tests. The file follows the legend and shows the Methods' test as a variant.
- **Minor findings without claims**: Supplemental figures 7, 8 and 12, and the sex result in Table 2. None of them is a main finding or uses ds006670.

All of the paper's main findings have a claim, and every claim comes from this paper.

Only the claims file is changed; nothing is committed. `git status` also lists untracked files I didn't create (`.bashrc`, `.idea`, `scripts` and others); I left them alone. I installed PyMuPDF into `$TMPDIR` to render Supplemental figure 5, since no PDF renderer was available.
