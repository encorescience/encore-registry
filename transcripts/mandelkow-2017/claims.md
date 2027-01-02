# mandelkow-2017 · claims · run 53322773302

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -50; wc paper/*; cat docs/protocol.md; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py; cat paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc docs/protocol.md claims/fouke-2025.yaml; grep -n "^#" docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "schemas/claims.schema.json"
}
```

```
1	{
2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
3	  "title": "Claims proposed for one target (a dataset and one of its papers)",
4	  "description": "Draft. To be revised after the pilot.",
5	  "type": "object",
6	  "additionalProperties": false,
7	  "required": [
8	    "schema_version",
9	    "paper",
10	    "claims"
11	  ],
12	  "properties": {
13	    "schema_version": {
14	      "const": 2
15	    },
16	    "dataset": {
17	      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
18	      "type": "object",
19	      "additionalProperties": false,
20	      "required": [
[... 334 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2017.08.053.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers | head; cat papers/datasets/mandelkow-2017.yaml; grep -n -A12 "mandelkow-2017" papers/*.yaml | head -40; cat tools/claims_check.py | sed -n 50,200p
```

```
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neuroimage.2017.08.053
title: Effects of spatial fMRI resolution on the classification of naturalistic movies
datasets:
- archive: openneuro
  id: ds006654
  relation: primary
papers/keys.yaml:101:  10.1016/j.neuroimage.2017.08.053: mandelkow-2017
papers/keys.yaml-102-  10.1016/j.neuroimage.2020.116560: mather-2020
papers/keys.yaml-103-  10.1016/j.neuroimage.2020.116705: fedele-2020
[... 73 more lines not kept]
```

**Agent**

The main text and Methods are here, but the supplement isn't, and several results cite supplementary figures. I'll check how the registry has handled this before deciding whether that means stopping.

**Agent calls Bash**

```bash
grep -n -o -i "sup\. \?fig\. [0-9]*\|supplemental materials" paper/*.txt | sort -t: -k3 | uniq -c; grep -il "supplement[a-z ]*\(was\|is\|were\|are\)\? \?\(not \(available\|read\|supplied\|under\|there\|provided\|in\)\|missing\)" claims/*.yaml | wc -l; grep -i -h "supplement[a-z ]*\(was\|is\|were\|are\)\? \?\(not \(available\|read\|supplied\|under\|there\|provided\|in\)\|missing\)" claims/*.yaml | head -40; grep -rn -i "supplement" docs/*.md docs/agents/*.md .github/workflows/papers.yml tools/*.py | grep -v "^docs/protocol.md" | cut -c1-300 | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' --data '{"query":"{dataset(id:\"ds006654\"){id name latestSnapshot{tag description{Name DatasetDOI ReferencesAndLinks HowToAcknowledge} readme}}}"}'; echo; grep -rn "ds006654" papers docs targets 2>/dev/null | cut -c1-600 | head; grep -n "6654" -A25 papers/triage.yaml | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
head -60 claims/aksenov-2026.yaml; grep -l "openneuro" papers/datasets/*.yaml | head
```

```
# Claims for Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky & Linsenmeier,
# "Assessing chance in neuro-vascular interactions", NeuroImage (2026), 121676, on DANDI:001689.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC12863138, JATS
# flattened to paper/10.1016-j.neuroimage.2025.121676.txt). Main text, Methods, Table 1 and
# the legends of Figures 1 to 5. No PDF was supplied, so the figures were not seen. The
# supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso
# regression) is not under paper/ and was not read. Only one finding rests on it (Figure
# S4, claim figs4-no-total-synchronization), and the main text states that finding; its
# statistics are not in the main text.
#
# Code read: github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit
# cb6269caf76e87c9f0467ba35426e028364d6bb4 (2025-09-18), linked in the Data and code
# availability statement. It holds PaperCode/NeuronVasomotionFunc.py (lag matrix, rolling
# windows, AAFT surrogates through pyunicorn, the surrogate p-value, the CMA synchronization
# index and participation index), "Bootstrap Testing Final.ipynb" (the rolling window
# correlation and Lasso analysis for recorded and surrogate experiments, single units and
# LFP bands) and "Output_Bootstrap_Data_fin.ipynb" (counts of Bonferroni-correlated
[... 50 more lines not kept]
```

**Agent**

Nothing I need for the main claims is missing. The paper links no code, so I'll write the file from the text, naming the shared open details once.

**Agent calls Bash**

```bash
cat > claims/mandelkow-2017.yaml <<'EOF'
# Claims for Mandelkow, de Zwart & Duyn, "Effects of spatial fMRI resolution on the
# classification of naturalistic movies", NeuroImage (2017), on OpenNeuro ds006654.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-02, protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC9881349, JATS flattened to
# paper/10.1016-j.neuroimage.2017.08.053.txt): main text, Methods, the legends of Figures 1 to
# 8 and Table 1. No PDF was supplied, so no figure was seen; values shown only in a figure are
# not known. The supplement (Sup. Figs. 9 to 15 are cited) was not supplied. The main findings
# rest on Figures 1 to 8 and the Methods. The claims whose evidence is in the supplement rest
# here on the sentence of the main text that states the finding, and their criteria say so.
# They are supfig10-*, supfig11-*, supfig14-*, supfig15-*, and in part lda-above-nearest-
# neighbour-classifiers, pca-makes-gnb-robust and the small fROI claims.
# Code read: none. The paper links no repository ("implemented in house using Matlab"). It
# calls Mandelkow et al. (2016) the more detailed description of its classification method;
# that paper was not supplied and not read, and may settle details named open below.
# The dataset's title and description (README) on OpenNeuro were read, and none of its files.
#
# Typography lost in the text, and how it is read here: "216" and "214" voxels are 2^16 (65536)
# and 2^14 (16384), since the text gives the best fROI as 4 k to 16 k voxels; "73 voxels" is 7^3;
# "p(t1122)<<1010" is t with 112 - 2 degrees of freedom and p far below 10^-10; "p(t82)<1%" is t
# with 8 - 2 degrees of freedom; "(HR LR)" is the difference HR - LR, and "(8.4 mm)3" is a cube.
#
# Data the paper used: four subjects (age 24 +- 1.2 years, 2 male), 7 T, 5 to 6 sessions over six
# months. Each run showed one of two 5 min action movie scenes without sound, with a 30 s
# sequence of 9 fixation dots before and after. 16 viewings per subject, 8 at high resolution
# (HR, 1.2 mm isotropic, 24 slices) and 8 at low resolution (LR, 2 mm isotropic, 35 slices), TR
# 2 s, so 150 volumes per movie. Also a 1 mm T2*-weighted whole-brain anatomical scan, eye
# tracking at 30 Hz, and cardiac and respiratory signals. The archive's description says the
# dataset has 7 subjects, 4 of them with more than 16 movie repetitions, and three movie clips.
#
# SHARED PIPELINE, from the Methods; criteria call it "the shared pipeline".
#   - Preprocessing (fMRI data pre-processing): slice timing; realignment within and between
#     runs and alignment to the subject's anatomical scan in one interpolation (7-point sinc);
#     resampling to 1.2 mm isotropic for both HR and LR; cropping to the field of view shared by
#     the subject's runs; Gaussian smoothing (none, or 2 to 12 mm FWHM) after alignment;
#     regression of motion parameters, their derivatives and linear and quadratic trends; z-score
#     of each voxel over time. No transformation to a standard space.
#   - Voxels (Feature selection): posterior half of the field of view only. Voxels are ranked by
#     the F-statistic of a one-way ANOVA with the movie time points (T = 150) as groups and the
#     runs (R) as repetitions, (T-1) and T(R-1) degrees of freedom. The fROI is the top N voxels,
#     N from 16 to 2^16. F maps and fROIs come from unsmoothed data and are kept for smoothed data.
#   - Classes (Classification accuracy): 150 classes, one per volume of the movie. CA is the
#     percentage of validation volumes assigned to their own time point. Chance is 1/150.
#   - Cross-validation: one whole run is the validation set; the training set is all other runs
#     of the same subject, resolution and movie, except runs of the validation run's session.
#   - Classifiers (Table 1, Classification algorithm): LDA64 is nearest class mean by Mahalanobis
#     distance (inverse noise covariance) after PCA to 64 components; NMC is nearest class mean
#     by correlation distance; NNC is nearest neighbour by correlation distance.
#   - Searchlight (Searchlight analysis): the CA of a cube centred on each voxel, (8.4 mm)^3 = 7^3
#     voxels unless stated, with an error of +-1 TR counted as correct.
#
# OPEN DETAILS the paper does not fix, with the readings its text allows. Criteria cite them by
# letter.
#   [A] Runs and movie. "One of two 5-min scenes" and "16 viewings of the same video stimuli".
#       (a) per subject, the one movie with 8 runs at each resolution; (b) where a subject has
#       two such movies, each analysed alone and the CAs averaged. If a subject has more than 8
#       runs of a movie at a resolution, (i) all runs or (ii) the first 8 in time.
#   [B] Runs in the F-statistic. (a) all R runs of that subject and resolution, as "experimental
#       runs (1...R)" suggests, which includes the validation run; (b) the training runs only,
#       recomputed for each fold.
#   [C] PCA. (a) fitted on the training runs; (b) fitted on all runs of the subject and
#       resolution. With fewer than 64 voxels or dimensions, all available are kept.
#   [D] Z-score and nuisance regression span. (a) the 150 movie volumes; (b) the whole run with
#       the fixation periods.
#   [E] Smoothing levels. Named are none, 3, 9 and 12 mm, and the range 2 to 12 mm. The grid must
#       include none, 2, 3, 9 and 12 mm; levels between 3 and 9 mm are a free choice and are needed
#       only to locate a peak.
#   [F] fROI sizes. "Note the log-scale": powers of two from 2^4 to 2^16 are used.
#   [G] Averaging and the bootstrap. CA is averaged over validation runs and then subjects. What
#       the 100-fold bootstrap of Figure 3 resamples is not said: (a) validation runs of all
#       subjects; (b) subjects.
# The slice-timing tool and the software of each alignment step are not said either (AFNI and FSL,
# with mcflirt for motion, are named as tools); any standard tool is a standard choice.
# Not made into a claim: that there was "rarely more than one focus of attention" in a scene. The
# paper names a cluster analysis of gaze for it and gives no method and no number.
schema_version: 2
paper: doi:10.1016/j.neuroimage.2017.08.053
claims:
- id: tsnr-lr-twice-hr
  statement: The low-resolution scans had about twice the temporal SNR of the high-resolution
    scans, with a maximum tSNR of 100 to 150 against 50 to 80.
  source: Methods, fMRI data acquisition, paragraph 1
  quote: The low-resolution (LR) scans had about twice as much temporal SNR and spatial coverage
    (max. tSNR ... 100–150, 35 slices) as the high-resolution (HR) scans (max. tSNR ... 50–80, 24
    slices)
  criterion: tSNR is the voxel's mean over time divided by its standard deviation over time, the
    usual meaning; the paper gives no formula. Open are the data (a) as acquired, after
    motion correction only, or (b) after removal of motion parameters and trends with the mean
    kept, and the meaning of "max.", (i) the largest value in the brain of a scan, or (ii) the
    99th percentile, as a maximum robust to single voxels. Each scan is taken at its own
    acquired resolution without smoothing. Reproduced when, under one reading, the median over
    scans lies in 90 to 165 for LR and in 45 to 88 for HR (the reported ranges widened by 10% of each
    bound). Partially reproduced when LR exceeds HR but a range is missed.
- id: hr-stronger-phase-encoding-drift
  statement: The high-resolution runs showed a much stronger linear drift in the phase encoding
    direction than the low-resolution runs.
  source: Methods, fMRI data pre-processing, paragraph 2
  quote: HR fMRI data exhibited a much stronger linear drift in the phase encoding direction than LR
    data
  criterion: From the motion correction parameters of each run (FSL mcflirt, named in the
    Methods), the absolute slope of a line fitted to the translation along the phase encoding
    axis over the run. The paper gives no test and no number. Reproduced when the median slope
    over runs is larger for HR than for LR in every subject, partially reproduced when it is
    larger over all runs pooled but not in every subject. The ratio of the medians is reported,
    as "much stronger" has no stated size.
- id: fig1-reproducible-responses-visual-cortex
  statement: The movies evoked reproducible fMRI responses, mapped by the F-statistic over repeated
    runs, in corresponding regions of the occipital and ventral temporal cortices in each subject,
    in HR and in LR data.
  source: Results, Functional activation maps, paragraph 1; Figure 1
  quote: The F-statistic (reproducibility) maps computed from HR and LR data in each subject clearly
    delineated corresponding regions in the occipital and ventral temporal cortices
  criterion: F-statistic maps as in the shared pipeline, unsmoothed, over the whole shared field
    of view, cut at p < 1% uncorrected (Figure 1 legend), per subject and resolution. The paper
    judges the location by eye. Open is how the regions are delimited, (a) the occipital lobe and
    the lingual, parahippocampal and fusiform gyri (named in the Results) of a standard atlas
    brought to each subject's space, or (b) by eye on the anatomical scan. Reproduced when, in all
    four subjects and both resolutions, the share of significant voxels is higher inside these
    regions than in the rest of the brain in the field of view and far above the 1% expected by
    chance inside them. Partially reproduced when this holds in some subjects or one resolution.
    The eyeballs are left out, as the paper calls their signal an artefact.
- id: fig2ab-lr-larger-significant-area
  statement: The area with significant stimulus-evoked responses (F-statistic, p < 1%
    uncorrected) was more confined for HR than for LR data.
  source: Results, Functional activation maps, paragraph 1; Figure 2A and 2B
  quote: The comparison of F-statistic maps cut off at a common statistical threshold of (p<1%,
    uncorrected) showed significant effects in an area that was more confined for HR than for LR data
  criterion: F-statistic maps as in the shared pipeline, unsmoothed, posterior half of the field
    of view, both resolutions on the common 1.2 mm grid, same number of runs for HR and LR. The
    count of voxels with p < 1% is compared. The figure shows one subject, who is not
    identified. Reproduced when LR has more significant voxels than HR in all four subjects,
    partially reproduced in one to three, not reproduced in none.
- id: fig2c-cnr-ratio-below-one
  statement: LR data gave a higher voxel-wise contrast-to-noise ratio than HR data almost everywhere
    in the brain.
  source: Results, Functional activation maps, paragraph 1; Figure 2C
  quote: a CNR ratio (HR/LR) of less than one (blue) indicates that LR data yielded a higher CNR
    almost everywhere in the brain
  criterion: The voxel-wise ratio of the HR to the LR effect size from the F-statistics of the
    shared pipeline, unsmoothed, posterior half of the field of view. The text calls the CNR
    proportional to F in one place and F proportional to CNR squared in another; whether the
    ratio is below one is the same for both. Open are the voxels counted, (a) all brain voxels, or
    (b) those significant at p < 1% in HR or LR data, and the share that "almost everywhere"
    means. That share is set here at 90%, which is not from the paper. Reproduced when,
    under one reading, at least 90% of voxels, averaged over subjects, have a ratio below one.
    Partially reproduced when more than half do. Each subject's share is reported.
- id: fig3-maximum-ca-90-percent
  statement: The highest global classification accuracy, about 90%, was reached by the LDA
    classifier.
  source: Results, Classification accuracy, paragraph 2; Figure 3
  quote: The highest CA of about 90% was achieved by the LDA classifier, nota bene, applied to LR data
    (2 mm, blue-yellow bars) with 3 mm FWHM of additional smoothing and a large fROI comprising 4
    k–16 k of the most strongly modulated voxels
  expected:
    quantity: Highest mean CA of LDA64, LR data, 3 mm smoothing, fROI of 2^12 to 2^14 voxels
    value: 90
    tolerance: 9
    unit: "%"
  criterion: The shared pipeline with LDA64 on LR data smoothed to 3 mm FWHM, mean over validation
    runs and subjects, the highest of the fROI sizes 2^12, 2^13 and 2^14. Exact matches only; the
    allowance of 1 TR is for the searchlight. Readings [A], [B], [C] and [D] are run. Reproduced when
    the value is within tolerance under one reading. Reading [B](a) selects voxels with the
    validation run included, so the difference between [B](a) and [B](b) is reported.
- id: fig3-peak-lr-3mm-large-froi
  statement: Over resolutions, smoothing levels and fROI sizes, the CA of the LDA classifier peaked
    for LR data smoothed to 3 mm FWHM with a large fROI of 4 k to 16 k voxels, a smoothness well
    above the 1.2 mm voxel size of the HR acquisition.
  source: Figure 3 legend; Results, Classification accuracy, paragraph 2; Discussion, paragraph 2
  quote: The LDA classifier reached a maximum in CA for LR data smoothed to 3 mm FWHM and a large fROI
    size of 214 voxels.
  criterion: The shared pipeline with LDA64 for HR and LR data, smoothing levels [E] and fROI
    sizes [F], CA averaged over runs and subjects. Reproduced when the largest mean CA of the whole
    grid is for LR data, at 3 mm and at 2^12 to 2^14 voxels. Partially reproduced when the peak is
    for LR data at a smoothing above 0 and at most 4 mm (the Conclusions give 3 to 4 mm as
    optimal) with another fROI size, or when LR at 3 mm lies within the 95% bootstrap interval [G]
    of a peak found elsewhere. Readings [A], [B], [C] and [D] are run.
- id: fig3-maximum-broad-in-all-subjects
  statement: In all subjects the maximum in CA was broad, so that CA depended little on the exact
    number of voxels in the fROI, between 5% and 50% of the significantly activated voxels.
  source: Results, Classification accuracy, paragraph 2; Figure 3
  quote: In all subjects this maximum was broad, meaning its position was not very sensitive to the
    exact number of voxel features in the fROI covering between 5% and 50% of all significantly
    activated voxels within the analyzed posterior-half FOV
  criterion: Per subject, LDA64 on LR data at 3 mm by the shared pipeline, at the fROI sizes [F]
    between 5% and 50% of the subject's voxels with F-statistic p < 1% uncorrected in the posterior
    half of the field of view. The paper gives no measure of "broad". The rule set here, not from
    the paper, is that the lowest CA in that range is at least 90% of the subject's highest CA over
    all sizes. Reproduced when this holds in all four subjects, partially reproduced in two or
    three.
- id: fig3-lr-higher-than-hr-overall
  statement: Raising the fMRI resolution from 2 mm to 1.2 mm did not generally increase CA; LR data
    gave higher classification rates than HR data on average and under most conditions.
  source: Results, Variability across experiments, paragraph 1; Conclusions, paragraph 1; Figure 3
  quote: According to the above results LR data supported higher classification rates than HR data on
    average and under most experimental conditions.
  criterion: The shared pipeline with LDA64, mean CA over runs and subjects for HR and LR at each
    smoothing level [E] and fROI size [F]. The paper gives no test of this. Open is what the
    "conditions" are, (a) all cells of the grid of smoothing and fROI size, or (b) the large fROIs
    (2^10 voxels and more), as the paper says HR is better below 1000 voxels. Reproduced when,
    under one reading, the CA averaged over the cells is higher for LR and LR is higher in more
    than half of them. Partially reproduced when only one of the two holds. The unsmoothed
    comparison with its 95% bootstrap intervals [G] (Figure 3, right) is reported.
- id: fig3-hr-higher-small-froi
  statement: Only for small fROIs, well below 1000 voxels, did HR data give consistently higher CA
    than LR data, though well below the global maximum.
  source: Results, Classification accuracy, paragraph 3; Figure 3A
  quote: Only for small fROI sizes well below 1000 voxels did HR data (1.2 mm, red bars) yield
    consistently higher CA than LR, albeit well below the global maximum
  criterion: The shared pipeline with LDA64, mean CA over runs and subjects, HR against LR at equal
    smoothing and fROI size. Open are the sizes meant, (a) 2^4 to 2^9 voxels ("well below
    1000"), or (b) 2^6 to 2^9, as 64 is the smallest size the text discusses, and the smoothing,
    (i) none, or (ii) each level of 3 mm and more, as the Figure 3 legend ties the effect to "higher
    levels of smoothing". Reproduced when, under one reading, HR exceeds LR at every small size,
    HR does not exceed LR at 2^12 voxels and more, and the small-fROI CAs are below the global
    maximum. Partially reproduced when HR exceeds LR at more than half of the small sizes. NMC is
    shown as a variant (Sup. Fig. 13, not supplied).
- id: fig3-hr-advantage-largest-at-3mm
  statement: The advantage of HR over LR data at small fROI sizes was amplified by smoothing, and was
    largest after both were smoothed to 3 mm FWHM.
  source: Results, Classification accuracy, paragraph 3; Figure 3A
  quote: this positive effect of higher resolution was not reduced but amplified by smoothing. In
    fact, the largest difference in CA was observed between HR and LR data after smoothing both to 3
    mm FWHM.
  criterion: From the grid of fig3-hr-higher-small-froi, the difference HR - LR in mean CA at each
    smoothing level, at the small fROI sizes of that claim's readings. Open is how sizes are
    combined, (a) the largest difference at any small size, or (b) the mean over the small sizes.
    Reproduced when, under one reading, the difference is positive and largest at 3 mm. Partially
    reproduced when it is larger with some smoothing than with none but peaks at another level.
  depends_on:
  - fig3-hr-higher-small-froi
- id: ca-above-chance
  statement: All observed classification accuracies were well above the theoretical chance level of
    1/150 (0.7%).
  source: Results, Classification accuracy, paragraph 4
  quote: Note that all observed classification accuracies were well above the theoretical chance level
    of 1/150 (0.7%).
  criterion: Every cell of the LDA64 grid of Figure 3 (HR and LR, smoothing levels [E], fROI sizes
    [F]) by the shared pipeline. The paper names no test. Reproduced when in every cell the lower
    bound of the 95% bootstrap interval of the mean CA (100-fold bootstrap, Figure 3 legend, [G]) is
    above 1/150. Partially reproduced when this fails only for fROIs under 64 voxels. The lowest CA
    is reported as a multiple of chance, as "well above" has no stated size.
- id: supfig14-cross-movie-at-chance
  statement: Classifying runs of one movie with a classifier trained on runs of the other movie gave
    rates within 1% of the chance level.
  source: Results, Classification accuracy, paragraph 4; Supplementary Figure 14
  quote: cross-classification between quasi-identical experiments differing only in the stimulus
    movie presented yielded classification rates within 1% of the chance level
  criterion: Judged on the sentence of the main text, as the supplementary figure was not
    supplied. Within a subject and resolution, the classifier is trained on the runs of one movie
    and tested on runs of another, by time point, otherwise as in the shared pipeline, in both
    directions where possible. Chance is 1/150, and "within 1%" is read as one percentage point.
    Open are the settings, (a) LDA64 at the best condition of Figure 3 (3 mm, 2^14 voxels), or (b)
    the same without smoothing; the subjects, which are those with runs of two movies; and whether
    runs of the same session are left out of training (i) as in the cross-validation, or (ii) not.
    Reproduced when the mean rate over subjects is at most 1.67% for both HR and LR under one
    reading. Partially reproduced when this holds for one resolution.
- id: fig3a-optimal-smoothing-shifts-with-froi
  statement: For the LDA classifier the smoothing that gave the highest CA shifted from 3 mm to 9 mm
    FWHM as the fROI shrank to a small number of voxels such as 64.
  source: Results, Classification accuracy, paragraph 5; Figure 3A
  quote: The peak in CA as a function of smoothing shifted from 3 mm to 9 mm FWHM as the fROI size was
    decreased to a small number of voxels (e.g. 64) far below the maximum.
  expected:
  - quantity: Smoothing with the highest CA at the large fROI
    value: 3
    tolerance: 0.3
    unit: mm
  - quantity: Smoothing with the highest CA at 64 voxels
    value: 9
    tolerance: 0.9
    unit: mm
  criterion: The shared pipeline with LDA64, mean CA over runs and subjects as a function of
    smoothing [E], at 64 voxels and at the large fROI. Open are the large size, (a) 2^14 voxels
    (Figure 3 legend), or (b) 2^16, which the same paragraph calls the maximum, and the data, (i) LR,
    (ii) HR, or (iii) both averaged. Reproduced when under one reading the peaks are at 3 mm and 9
    mm. Partially reproduced when the peak at 64 voxels is at a higher smoothing than at the large
    fROI but not at these values.
- id: lda-robust-to-12mm-smoothing
  statement: Smoothing up to 12 mm FWHM reduced the performance of the PCA-regularized LDA classifier by
    less than 20%.
  source: Results, Classification accuracy, paragraph 5
  quote: extensive smoothing up to 12 mm FWHM degraded stimulus classification performance by less than
    20% for the PCA-regularized LDA classifier
  criterion: The shared pipeline with LDA64 at 2^14 voxels, the fROI size of the maximum, mean CA
    over runs and subjects. Open are the reference, (a) the highest CA over smoothing levels, or (b)
    the CA without smoothing; the unit of the loss, (i) percentage points of CA, or (ii) percent of
    the reference; and the data, LR or HR. Reproduced when the loss at 12 mm is under 20% for
    both LR and HR under one reading, partially reproduced when for one of them only.
- id: pca-makes-gnb-robust
  statement: The Gaussian Naive Bayes classifier was similarly robust to smoothing only with the same
    PCA regularization; without PCA it lost more than 50% in CA.
  source: Results, Classification accuracy, paragraph 5
  quote: The GNB classifier was similarly robust against smoothing, but only with the same
    regularization. Without PCA it lost more than 50% in CA.
  criterion: The shared pipeline with a Gaussian Naive Bayes classifier at 2^14 voxels, with and
    without PCA to 64 components ("the same regularization"), none to 12 mm of smoothing. The loss at
    12 mm is measured under the readings of lda-robust-to-12mm-smoothing. Also open is the variance of
    the classifier, (a) one per feature shared by all classes, or (b) one per feature and class, as
    the paper does not say and has at most 7 training samples per class. Reproduced when, under one
    reading, the loss is under 20% with PCA and over 50% without. Partially reproduced when the loss
    is larger without PCA but a bound is missed.
- id: pca-mediates-smoothing-shift
  statement: The shift of the best smoothing to higher levels at small fROI sizes was reproduced by the
    GNB classifier only when PCA was applied first.
  source: Results, Classification accuracy, paragraph 5
  quote: This effect appeared to be mediated by the PCA regularization of the LDA classifier, since it
    was reproduced in the related GNB classifier, but only in conjunction with dimensionality
    reduction by PCA.
  criterion: The comparison of fig3a-optimal-smoothing-shifts-with-froi, with its readings, for the GNB
    classifier with and without PCA to 64 components, under both variance readings of
    pca-makes-gnb-robust. At 64 voxels the PCA keeps all components and is then a rotation to
    uncorrelated features. Reproduced when, under one reading, the smoothing with the highest CA is
    larger at 64 voxels than at the large fROI with PCA and is not larger without it. Not reproduced
    when the shift is present in both or in neither.
- id: temporal-pcs-similar-after-smoothing
  statement: The temporal principal components of highest variance stayed similar with and without
    smoothing.
  source: Results, Classification accuracy, paragraph 5
  quote: one may point to the fact that the temporal PCs of highest variance remained similar with or
    without smoothing
  criterion: The paper gives no measure or number. PCA of the fROI data (2^14 voxels) of each subject
    and resolution, without and with 12 mm smoothing (the level discussed in the same paragraph). Open
    are the number of components, (a) 8, the number shown in Figure 6, or (b) 64, the number the
    classifier uses, and the comparison, (i) the absolute Pearson correlation of each unsmoothed
    component's time course with its best match after smoothing, or (ii) the share of the variance of
    the unsmoothed components' time courses that lies in the span of the smoothed ones. Reproduced
    when the mean correlation is at least 0.7, or the share at least 0.5, under one reading. These
    bounds (half of the variance shared) are set here and are not from the paper.
- id: lda-above-nearest-neighbour-classifiers
  statement: LDA gave a higher CA than the nearest-neighbour classifiers based on correlation distance,
    which peaked well below 100% and were less robust to excessive smoothing.
  source: Methods, Classification algorithm; Results, PCA, paragraph 1; Figure 5; Supplementary Figures 9
    and 13
  quote: nearest-neighbour classifiers based on the simpler correlation distance metric, which unlike LDA
    had a maximum CA well below 100% “saturation” and were less “robust” to (excessive) smoothing of the
    data
  criterion: The supplementary figures were not supplied, so the sentence is judged. The shared
    pipeline with LDA64, NMC and NNC, mean CA over runs and subjects, over the smoothing levels [E] and
    fROI sizes [F]. Reproduced when the highest CA of LDA64 exceeds those of NMC and NNC for both HR and
    LR data, and the loss at 12 mm of smoothing from each classifier's own peak over smoothing, at the
    fROI size of its maximum, as percent of the peak, is larger for NMC and NNC than for LDA64.
    Partially reproduced when one of the two parts holds.
- id: fig4-hr-higher-in-early-visual-cortex
  statement: With a local searchlight of (8.4 mm)^3, some brain regions, mostly in early visual cortex,
    gave higher classification rates with HR than with LR data.
  source: Results, Searchlight analysis, paragraph 1; Figure 4
  quote: a searchlight analysis using a moving cubic ROI of (8.4 mm)3 revealed that some brain regions,
    mostly in early visual cortex, did support higher classification rates with HR data
  criterion: Searchlight maps of CA (shared pipeline, NMC as in the Figure 4 legend, 7^3 voxels, +-1 TR
    counted as correct) for HR and LR in each subject. Smoothing is not stated for Figure 4, (a)
    none, or (b) 3 mm. The paper judges the region by eye. Open is how early visual cortex is
    delimited, (i) V1 to V3, or (ii) V1 to V4, as the Discussion has it, from a probabilistic or
    anatomical atlas brought to each subject's space. Reproduced when, under one reading, there are
    locations with HR - LR above zero and their share of locations is higher inside early visual
    cortex than outside it, in at least three of four subjects. Partially reproduced in one or two. As
    noise alone gives some positive differences, locations with a mean CA near chance (3/150) are
    also left out as a variant.
- id: supfig10-searchlight-lr-higher
  statement: Searchlight CA was almost everywhere higher for LR than for HR data, with exceptions only for
    small searchlights.
  source: Results, Searchlight analysis, paragraph 1; Supplementary Figure 10
  quote: SL CA increased with SL volume and was almost ubiquitously higher for LR than for HR data, with
    exceptions only for small searchlight ROIs
  criterion: Judged on the sentence of the main text, as the supplementary figure was not supplied.
    Searchlight maps (shared pipeline, +-1 TR counted as correct, no smoothing) for cubes from (6 mm)^3
    to (18 mm)^3, that is 5^3 to 15^3 voxels, with (8.4 mm)^3 among them. The classifier is open, (a)
    NMC, as in Figure 4, or (b) LDA64. Open also are the locations counted, (i) all in the posterior
    half, or (ii) those with a mean CA of HR and LR above chance (3/150 with the 1 TR allowance), and
    the share that "almost ubiquitously" means, set here at 90% and not from the paper. Reproduced
    when, under one reading, LR is higher at 90% of locations or more at (18 mm)^3, averaged over
    subjects, and the share of locations with HR higher is larger for the smaller cubes. Partially
    reproduced when LR is higher at more than half of the locations.
- id: supfig10-searchlight-ca-increases-with-volume
  statement: Searchlight CA increased with the searchlight volume.
  source: Results, Searchlight analysis, paragraph 1; Supplementary Figure 10
  quote: SL CA increased with SL volume and was almost ubiquitously higher for LR than for HR data
  criterion: From the maps of supfig10-searchlight-lr-higher, with its readings of classifier and
    locations, the mean CA over locations and subjects for each cube from (6 mm)^3 to (18 mm)^3, at least
    (6 mm)^3, (8.4 mm)^3 and (18 mm)^3. Reproduced when it rises at every step for both HR and LR data,
    partially reproduced when it does for one of them or only between the smallest and the largest
    cube.
- id: small-searchlights-near-chance
  statement: For very small searchlights, under (6 mm)^3, classification accuracies dropped close to chance.
  source: Results, Searchlight analysis, paragraph 1
  quote: For very small searchlight ROIs (<6 mm)3 classification accuracies dropped close to chance level
    making their interpretation questionable.
  criterion: The maps of supfig10-searchlight-lr-higher for the cube of 3^3 voxels, (3.6 mm)^3, the only odd
    cube under 5^3 that has neighbours. Chance is 3/150 (2%) when an error of 1 TR counts as correct. The
    paper gives no number for "close to chance". Two readings of the CA meant are allowed, (a) the
    median over locations, or (b) the 95th percentile of locations. The bound set here, not from the
    paper, is twice chance (4%). Reproduced when both HR and LR are at or under it under one reading,
    partially reproduced when one of them is.
- id: fig5-nmc-3mm-most-high-ca-locations
  statement: With the NMC classifier and a searchlight of (8.4 mm)^3, smoothing to 3 mm gave the most
    searchlight locations with CA above 20%, while higher and lower smoothing dominated below 20%.
  source: Results, Searchlight analysis, paragraph 2; Figure 5, left
  quote: 3 mm smoothing yielded the most SL locations with CA>20%. Higher (and lower) smoothing factors
    dominated for CA<20%.
  criterion: Searchlight maps (shared pipeline, NMC, 7^3 voxels, +-1 TR counted as correct) for each
    smoothing level [E], for HR and for LR. Histograms of CA are pooled over locations and subjects, as in
    Figure 5. Open is how the locations above 20% are compared, (a) the total count above 20% at each
    level, or (b) the level with the highest histogram curve in most CA bins above 20%, as the color bar
    of the figure shows. The bin width is a plotting choice; 1 percentage point is used. Reproduced when,
    under one reading, 3 mm is the top level above 20% for both HR and LR, and in most bins below 20% the
    top level is another one. Partially reproduced when this holds for one resolution or for the part
    above 20% only.
- id: fig5-lda-searchlight-improves-to-12mm
  statement: With the PCA-regularized LDA classifier, searchlight CA kept increasing strongly with smoothing up
    to 12 mm FWHM.
  source: Results, Searchlight analysis, paragraph 2; Figure 5, right
  quote: the PCA-regularized LDA classifier engendered a divergent smoothing response showing continually
    strong increases in CA up to 12 mm of smoothing
  criterion: As fig5-nmc-3mm-most-high-ca-locations, with LDA64 in place of NMC. Open are the measure, (a)
    the mean CA over locations and subjects, or (b) the count of locations with CA above 20%, and the data,
    (i) HR, (ii) LR, as the legend does not say which are on the right. Reproduced when, under one reading,
    the measure rises at every step from no smoothing to 12 mm. Partially reproduced when it is highest at
    12 mm but does not rise at every step.
- id: fig6-hr-only-granular-low-reproducibility-pcs
  statement: Among the eight leading spatial principal components, smooth ones were reproducible across runs
    and shared by HR and LR data, while granular ones of high spatial frequency were prominent only in HR
    data and had low reproducibility.
  source: Results, PCA, paragraph 1; Figure 6
  quote: The former were highly reproducible across experiments of both resolutions (HR/LR) and similar
    between subjects. The latter, by contrast, were prominent only in HR data and exhibited relatively low
    inter-experimental reproducibility
  criterion: PCA of each subject's HR data and LR data, unsmoothed, runs concatenated in time, and the 8
    components of highest variance. Reproducibility is the F-statistic of the component's time course over
    runs (shared pipeline). Smoothness is the fraction of spatial power in the lower half of the spatial
    spectrum (Results, PCA; Figure 7 legend), here of the component's spatial map. The voxels are open, (a)
    all brain voxels of the posterior half, or (b) the fROI of 2^14 voxels with the others set to zero.
    The paper sorts smooth from granular by eye. Reproduced when, under one reading and in at least three
    of four subjects, the least smooth of the 8 HR components is less smooth than every LR component, and
    smoothness and F are positively correlated (Spearman, sign only) over the 8 HR components. Partially
    reproduced when one part holds. The similarity between subjects is not tested, as the paper shows it
    by eye and uses no common space.
- id: fig7-granular-pcs-where-lr-is-better
  statement: In searchlights where LR gave higher CA than HR, fewer of the leading HR components were smooth
    and reproducible than in searchlights where HR gave higher CA.
  source: Figure 7 legend; Results, PCA, paragraph 1
  quote: Fewer of the leading PCs (1–4) are smooth and agree between HR and LR data, others are less
    reproducible (red bars) and smooth (blue bars).
  criterion: The figure shows two searchlights chosen as representative, one with CA 29.5% for HR and 20.4%
    for LR, one with 12.7% for HR and 23.1% for LR. Their subject and location are not given, so the
    numbers are not targets and the contrast is tested over locations. From the maps of
    fig4-hr-higher-in-early-visual-cortex, two sets of locations per subject are taken, (a) those with HR -
    LR of at least 9.1 points and those with at most -10.4 points, the differences of the two examples, or
    (b) the 100 most positive and the 100 most negative. In each, PCA of the HR data of the searchlight, with
    smoothness (low-frequency over total spatial power) and F of each component as in the legend. Open is
    the number of leading components, (i) 5, or (ii) 8. Reproduced when, under one reading, mean
    smoothness and mean F, both weighted by the variance of the component, are higher where HR is better,
    averaged over subjects. Partially reproduced when one of the two is.
  depends_on:
  - fig4-hr-higher-in-early-visual-cortex
- id: supfig11-searchlight-ca-correlates-with-smoothness
  statement: Across searchlight locations, CA was significantly correlated with the local smoothness of the
    fMRI signal.
  source: Results, PCA, paragraph 1; Supplementary Figure 11
  quote: This hypothesis was supported by a significant correlation between search-light CA and local fMRI
    signal smoothness quantified simply as the fraction of power in the lower half of the spatial spectrum
  criterion: The supplementary figure was not supplied and the main text gives no coefficient or p-value.
    Searchlight CA (shared pipeline, NMC, 7^3 voxels, +-1 TR counted as correct, no smoothing) against
    smoothness, the fraction of spatial power in the lower half of the spatial spectrum of the
    searchlight's data. Open are the data, (a) HR, the data the blue bars of Figure 7 describe, or (b)
    LR; the signal, (i) the spectrum of each volume averaged over time, or (ii) that of the leading
    components weighted by variance; and the CA, (x) the CA itself, as the sentence says, or (y) the
    difference HR - LR, which the hypothesis is about. The test is the paper's Pearson correlation with the
    t transform (Methods, Eye tracking), over locations within each subject. Its level is taken as 1%, which
    the paper uses elsewhere. Reproduced when, under one reading, the correlation is positive with p < 1%
    in all four subjects, partially reproduced in some. As overlapping searchlights are not independent,
    the correlation over non-overlapping ones is shown as a variant, and r is reported.
- id: supfig15-motion-weakly-related-to-ca
  statement: Correlations between subject motion (average voxel displacement) and CA were weak and
    inconsistent, so motion was unlikely to explain much of the differences in CA.
  source: Results, Variability across experiments, paragraph 2; Supplementary Figure 15
  quote: correlations between the average voxel displacement metric (FSL, mcflirt) and CA were inconsistent
    and weak across experiments, therefore not likely to explain much of the observed differences in CA
  criterion: A claim of absence. The supplementary figure was not supplied. Per run, the root-mean-square voxel
    displacement averaged over voxels and volumes from FSL mcflirt (Methods, fMRI data pre-processing), and
    the run's CA as validation run with LDA64 (shared pipeline, 3 mm, 2^14 voxels; the paper does not name the
    condition). The test is the paper's Pearson correlation with the t transform (Methods, Eye tracking),
    over all runs of the four subjects (64 in the paper). The level is not stated for this test and is taken
    as 1%, which the paper uses for its other correlations. Reproduced when the correlation is not
    significant, not reproduced when it is. The correlations within each subject and resolution are
    reported as a variant, as "inconsistent" suggests more than one was computed, with r in each case.
- id: fig8b-gaze-reproducible
  statement: Gaze trajectories were similar across repeated viewings, with median correlations between runs of
    40 to 60% in each subject.
  source: Methods, Eye tracking; Results, Variability across experiments, paragraph 3; Figure 8B
  quote: Median correlation coefficients of 40–60% attested to high reproducibility in each subject’s
    free-viewing behavior
  criterion: Pearson correlation between the corrected gaze trajectories of each pair of runs of a subject with
    the same movie, and the median over pairs. Gaze is corrected by removing samples of extreme amplitude or
    slope and by a linear baseline from the calibrations directly before and after the movie (Methods, Eye
    tracking). The cut-offs for extreme samples are not given; a standard choice is made and its effect
    shown. Open are the pairs, (a) runs of the same resolution, as in Figure 8, or (b) all 16 runs, and the
    two gaze axes, (i) r of x and r of y averaged, or (ii) one r over x and y joined. Reproduced when,
    under one reading, the median lies in 0.36 to 0.66 (the range widened by 10% of each bound) for all
    four subjects. Partially reproduced when it does for some, or when only the average over subjects is
    above 0.4, which the Results state.
- id: fig8b-gaze-similarity-correlates-with-pairwise-ca
  statement: Pairs of runs with more similar gaze trajectories had higher global CA when one run was classified
    from the other (pairwise NNC).
  source: Results, Variability across experiments, paragraph 3; Figure 8B
  quote: pairwise Pearson correlations between gaze trajectories from different experimental runs in each
    subject revealed markedly higher gaze pattern similarity i.e. behavioral consistency in those
    experiments and subjects that also accounted for the highest global CA by pairwise NNC
  statistics:
  - test: t-test of the Pearson correlation, 110 degrees of freedom
    p: 1.0e-10
    p_relation: "<"
    n: 112 pairs of runs, a conservative count (28 pairs of 8 runs in each of 4 subjects)
  criterion: For each pair of runs of a subject with the same movie and resolution, gaze similarity as in
    fig8b-gaze-reproducible, with its readings, and the CA of NNC trained on one run and tested on the other.
    The direction within a pair is not stated; both are averaged, which is a standard choice. HR and LR
    pairs are pooled, as in the figure. Open are the smoothing and fROI size of the NNC, (a) 3 mm and 2^14
    voxels, the best condition of LDA, or (b) no smoothing and 2^14 voxels, and whether pairs from one
    session are (i) kept, as the 28 pairs per subject imply, or (ii) left out, as in the cross-validation.
    The test is Pearson's r with t on 112 - 2 degrees of freedom, as the paper estimates them. Reproduced when r
    is positive with p < 1e-10 under one reading, partially reproduced when r is positive with p < 1% only.
    The correlation within each subject is reported, as pooling mixes differences between subjects with
    those between runs.
- id: fig8c-mean-gaze-similarity-correlates-with-mean-ca
  statement: Across subjects and resolutions, median gaze similarity correlated with mean CA, so that subjects
    with more consistent viewing had higher classification rates.
  source: Figure 8 legend; Results, Variability across experiments, paragraph 3
  quote: The median inter-experimental gaze correlations for each of the four subjects also correlated with the
    mean CA on the left
  statistics:
  - test: t-test of the Pearson correlation, 6 degrees of freedom
    p: 0.01
    p_relation: "<"
    n: 8 values (4 subjects at 2 resolutions)
  criterion: For each subject and resolution, the median over pairs of runs of the gaze correlation (as in
    fig8b-gaze-reproducible, with its readings, pairs of the same resolution) and the mean CA of LDA
    (Figure 8A). Open is the condition of that CA, (a) LDA64 at 3 mm and 2^14 voxels, or (b) LDA64 averaged over
    all smoothing levels and fROI sizes of Figure 3. Pearson's r over the 8 values, t with 8 - 2 degrees of
    freedom. Reproduced when r is positive with p < 1% under one reading, partially reproduced when r is
    positive with p between 1% and 5%.
- id: fig8a-systematic-subject-differences
  statement: The four subjects differed systematically in global CA by LDA, in both LR and HR data.
  source: Figure 8A legend; Results, Variability across experiments, paragraph 1
  quote: The 4 subjects (Su1–4) showed systematic differences in average global CA by LDA both for LR and HR data
  criterion: Mean CA per subject and resolution with LDA64 under the readings of
    fig8c-mean-gaze-similarity-correlates-with-mean-ca. The paper names no test. The one measure of
    uncertainty it gives for CA is the 95% interval of a 100-fold bootstrap (Figure 3 legend), used here over
    each subject's validation runs. Reproduced when, under one reading, the subjects with the highest and the
    lowest mean CA have intervals that do not overlap, in LR and in HR data, and the order of the subjects is
    positively correlated between LR and HR. Partially reproduced when this holds in one resolution.
- id: fig8c-gaze-difference-follows-resolution-effect
  statement: The subject with the most positive effect of resolution on CA (HR above LR) also had more consistent
    gaze in its HR runs than in its LR runs, and the subject with the most negative effect the reverse.
  source: Results, Variability across experiments, paragraph 3; Discussion, Experimental variability, paragraph 4;
    Figures 4, 8A and 8C
  quote: the spurious group differences in gaze correlations between HR and LR experiments (in the same subject)
    ... might account for stronger positive/negative resolution effects
  criterion: Per subject, the difference HR - LR in median gaze correlation (fig8b-gaze-reproducible, with its
    readings) and the difference HR - LR in CA. The CA is (a) the mean global CA of Figure 8A, or (b) the mean
    searchlight CA of Figure 4, as the text cites both. The paper names subject 1 as the most positive and
    subject 4 as the most negative. The dataset's numbering may differ, so subjects are ordered by their
    measured effect. Reproduced when, under one reading, the subject with the most positive effect has a
    positive gaze difference and the one with the most negative effect a negative one. Partially reproduced
    when one of the two holds. The paper offers this as a possible account from four subjects and gives no
    test.
  depends_on:
  - fig8b-gaze-reproducible
- id: gaze-similarity-and-hr-searchlight-ca
  statement: Subjects with more similar gaze across runs tended to have higher searchlight CA in the HR data.
  source: Discussion, Experimental variability, paragraph 4; Figures 4 and 8C
  quote: Subjects with higher gaze similarity tended to have higher SL CA in the HR data.
  criterion: Per subject, the median gaze correlation (fig8b-gaze-reproducible, with its readings) over (a) HR
    runs, or (b) all runs, and the mean searchlight CA of the HR data over locations of the posterior half (NMC,
    7^3 voxels, as in Figure 4). The paper compares them by eye and gives no test. Reproduced when Spearman's
    correlation over the four subjects is at least 0.8 under one reading, which allows one swap of
    neighbours and is set here, not by the paper. Partially reproduced when it is positive but lower.
  depends_on:
  - fig8b-gaze-reproducible
EOF
python tools/claims_check.py claims/mandelkow-2017.yaml paper/10.1016-j.neuroimage.2017.08.053.txt
grep -n "—\|rather" claims/mandelkow-2017.yaml
python - <<'EOF'
import yaml
d=yaml.safe_load(open('claims/mandelkow-2017.yaml'));c=d['claims']
print(len(c),*(sum(k in x for x in c) for k in('quote','statistics','criterion','expected')))
ids={x['id'] for x in c};print(len(ids),[y for x in c for y in x.get('depends_on',[]) if y not in ids])
EOF
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mandelkow-2017.yaml` with 35 claims. Every quote was found word for word, and the file passes the schema.

**Text read**
- I read the PubMed Central full text (PMC9881349): main text, Methods, the legends of Figures 1 to 8 and Table 1.
- No PDF was supplied, so I saw no figures.
- The paper links no code. I read only the dataset's title and README on OpenNeuro.

**Counts:** all 35 claims have a quote and a criterion, 2 have statistics, and 2 have expected values (3 numbers in total).

**Checker:** it exits non-zero on two p-values, which I confirmed by reading:
- **p < 0.01** is printed as "<1%".
- **p < 1e-10** is printed as "≪1010". I read this as 10^-10 with the minus sign lost; the PDF should confirm it.

**Missing from the paper**
- **Supplement:** Sup. Figs. 9 to 15 were not supplied. I went ahead because the main findings rest on Figures 1 to 8 and the Methods.
    - Five claims rest on the main-text sentence alone: the two `supfig10-*` claims, `supfig11-*`, `supfig14-*` and `supfig15-*`.
    - The classifier comparison, the Gaussian Naive Bayes (GNB) claim and the small functional ROI (fROI) claims rest on it in part.
- **Mandelkow et al. (2016):** the paper cites this for the fuller classification method. It was not supplied and could settle several open details.

**Open details shared by many claims**

| Detail | Readings named |
|---|---|
| Runs and movie | one movie per subject, or each movie analysed alone and averaged; all runs, or the first 8 |
| Runs in the F-statistic that selects voxels | all runs, or training runs only |
| PCA fit | training runs, or all runs |
| Z-score and regression span | movie volumes, or whole run |
| Bootstrap unit | runs, or subjects |
| Smoothing levels and fROI sizes | the levels the text names; powers of two |

**Open details in single claims** (readings are in each criterion)
- **Measures:** maximum tSNR, the reference and unit of smoothing loss, the GNB variance, the similarity of temporal components, and how gaze axes are combined.
- **Conditions:** smoothing in Figure 4, the classifier in Sup. Fig. 10, and the classifier settings behind the gaze, motion and cross-movie claims.
- **Regions:** the borders of visual cortex.
- **Motion claim:** this is a claim of absence, so it has one test. The 1% level is taken from the paper's other tests.

**Bounds I set:** the paper gives no number for "almost everywhere", "broad", "remained similar", "close to chance" or "tended to". Those criteria use a bound I chose and say so, so the second reader should look at them first.

**Left out:** "rarely more than one focus of attention" has no claim, because the paper gives neither a method nor a number for it.

## End of run

13 turns, 4 minutes, $1.44 at API prices, result: success.
