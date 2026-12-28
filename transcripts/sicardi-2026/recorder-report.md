I wrote the two new files and changed nothing else; nothing is committed. The dataset's entry is in `targets/ebrains.json`, not `targets/dandisets.json`, and its `catalystneuro` field is empty, so the notes don't open with the CatalystNeuro sentence. The working tree also has untracked files I didn't create (dotfiles, `.idea`, `.vscode`, `scripts`), which I left alone.

`docs/pilot-notes/sicardi-2026-01.md`:

# sicardi-2026, Sicardi et al. 2026

No claim was tested on the dataset alone; the ten claims that also use the
paper's HypoAtlas segmentation (EBRAINS:2SN7-JH7) and the DSURQE atlas
(`with_inputs`) are counted apart, with five reproduced, two partially and
three not reproduced, and 22 claims are blocked, all for missing data. The
link claim `fmri-dataset-link` and `atlas-24-nuclei`, on the deposited
segmentation (`data: elsewhere`), are both partially reproduced. Nine
outcomes, all those on the functional connectivity and the ICA, rest on an
assumption, among them the merge of the HypoAtlas into DSURQE, the CSF
regressor and the framewise displacement, which the paper does not give. The
first verification round agreed with 32 of the 34 outcomes; it gave
`figs3-known-networks` as partially reproduced where the record had
reproduced, which the author took, and `atlas-24-nuclei` as reproduced, which
the author kept as partially reproduced with the disagreement recorded. The
second round agreed with all 34, accepting the atlas outcome, and nothing was
proposed after it, so there was no third round. It pins version v1. The paper,
Sicardi, Labouré-Santavicca, Uszynski, Boumezbeur, Poupon, Vernier, Ciofi,
Risold, Prévot and Ciobanu, "A 17.2T MRI atlas and multiparametric exploration
of the mouse hypothalamus reveal sexual dimorphism and lateralization" (Nature
Communications, Article in Press), segments 24 hypothalamic nuclei on a 40 um
ex vivo template and reports sex differences and lateralization in their
volumes and diffusion metrics, their structural connectivity from
tractography, its coupling with resting-state functional connectivity, new
hypothalamic ICA components, and sex differences in hypothalamic metabolites
by 1H-MRS. The claims were written from the version of record and its three
supplements without its figures; the paper links no analysis code. The dataset
holds only the rs-fMRI, so the volume, diffusion, tractography,
structure-function coupling and MRS claims are blocked; the paper says those
data are available on request. With the sexes pooled, 59 of 153 nucleus pairs
(8c) and 120 of 2556 nucleus by region pairs (8d) are significant under the
Mann-Whitney test against zeros, but the Wilcoxon reading finds none in 8d and
a one-sample t test, a variant, 13. ARH-VMH connectivity reproduces (mean z
0.213) on the atlas as deposited but not with the atlas moved by -1 voxel on
z, where the CSF contrast peaks (ratio 1.462 against 1.421 at 0); the
subiculum-MPOA (smallest corrected p 0.026 against 0.01) and LHA-DMH (mean z
0.027) connections do not. The absences of a sex difference in connectivity
(smallest corrected p 0.675) and of functional lateralization reproduce with
little power, on 5 males and 7 females. The ICA claims use a Python substitute
for FSL Melodic and dual regression, which cannot be installed in the
pip-locked environment: the claim's seed finds three of the four known
networks, missing the hypothalamic one, while 10 of 20 seeds find all four;
components meet the one-voxel rule for the LPO and basal forebrain in every
run, close to the chance level; and one component-direction shows a sex
difference within its component (p 0.0025), none across all 60. Round 1 found
that the CSF contrast peaked with the atlas shifted, that the 5 against 7 mice
and the fixed share kept by z > 2 were not carried into the outcomes, that 8d
rested on a reading that is not a valid one-group test, and that the
dual-regression hits were at chance level; in reply a 40 um alignment profile,
a shifted-atlas variant for every connectivity claim, the power floors, a t
test variant and chance levels were added, and two questions went to a reader
in `questions/sicardi-2026.yaml`. Round 2 found that the ICA numbers in the
text did not match the run it read; the author showed that a perturbation of
1e-12 changes 18 to 21 of the 30 components, so the same seed gives other
components on other machines, withdrew the statement that float64 on one BLAS
thread fixed this, and reported the spread over 20 seeds and three perturbed
runs; the verifier's point that the four midline nuclei cannot have two labels
went to a reader as a third question. The author's session took about 2 h 20
min (18:48 to 21:08 UTC), and the notebook ran in 37 minutes at first, with
peak memory 7.2 GB, and 37.5 min at the end. Nothing failed beyond an early
fetch of DSURQE from wrong paths.

The dataset holds 12 mice (24 runs), 7 named female and 5 male, where its
description and data descriptor say 13 mice, 6 male and 7 female, and the
paper's Table S5 lists 12 fMRI mice, 6 female and 6 male, so the paper's sex
comparisons cannot be repeated on the same mice (major); sex is read only from
the file names, and whether the missing male is one of the two mice named
female51 and female52 cannot be checked. The series are RABIES outputs after motion correction and
normalization only, and the RS2-Net brain masks, the CSF mask and the
framewise displacement the paper used are not deposited, so the confound
correction was redone and the ROI time series cannot be rebuilt exactly. The
24 columns of the motion tables have no units, axes or rotation centre stated,
and the data descriptor gives the strain as C57BL/6N where the paper gives
C57BL/6J (all minor). Resampled by nearest neighbour, five of the six nuclei
the paper excludes have fewer than 6 voxels and the ME has 6, but the SO, PMv,
PMd and MnPO, which the paper keeps, also fall below 6. The segmentation the
authors deposited holds a 25th structure, the zona incerta, which Table 1 does
not list, names the labels of Table 1's LA "lateral_amygdlaloid", and the
DSURQE atlas has no label for the ventral tegmental area, substantia nigra or
olfactory peduncle that Table 1 lists. The paper should be listed on
EBRAINS:2SN7-JH7 and BCZD-T18, which its authors deposited for it. Five
questions are put to the paper's authors: how the HypoAtlas was resampled to
the fMRI grid, how its labels were merged with DSURQE, which CSF mask and
framewise displacement were used, what the z values of Figure 8c and 8d were
compared with, and whether dual regression was corrected across the 30
components.

The author's points on the protocol: step 1.4 asks for a DOI or a repository
at a commit for outside data, and DSURQE has neither, so its two files were
pinned by SHA-256; it does not say whether the authors' own atlas deposits go
under `datasets` or `inputs`, and they were put under `inputs`; it gives each
claim its own seed though one group ICA serves three claims, and the seed of
`fig8a-novel-hypothalamic-components` was used; it does not cover required
software that cannot be installed when a substitute is feasible, and the
substitute was used as a deviation; its clock check examples need a task, and
framewise displacement against DVARS was used for resting-state data; its aim
of under ten minutes cannot be met when streaming 3.3 GB takes about 7; and
the partial clause of `fig8b-excluded-nuclei` covers only the excluded half,
which was applied as written.

`summaries/sicardi-2026-01.md`:

Only the resting-state fMRI is deposited, so the paper's main findings on sex differences and lateralization in hypothalamic volume, diffusion, tractography and metabolites could not be tested. In the fMRI, significant pooled hypothalamic connectivity, ARH-VMH functional coupling and new ICA components involving the lateral preoptic area held up, the ARH-VMH result only with the atlas placed as deposited. Subiculum-MPOA and LHA-DMH connectivity were not significant, and dual regression found a sex difference in one component, at about the level expected by chance, on a Python stand-in for FSL. The absence of sex differences in connectivity held, with little power on 5 males and 7 females.
