# curic-2024 · claims · run 52054824794

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -40; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "Reader",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
15:  it against the paper. Readers never see the dataset's data.
28:Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
43:## Reader
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 36,
 "limit": 165
}
```

```
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
[... 145 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-51399-2.txt",
 "limit": 520
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; head -40 paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-51399-2.txt",
 "offset": 515
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/curic-2024.yaml; grep -rl "19013351\|curic" --include=* . 2>/dev/null | grep -v '^./.git/' | head; mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone https://github.com/davorcuricGit/anestheticsAnalysis.git 2>&1 | tail -3; cd anestheticsAnalysis && git log -3 --format='%H %ad %s' ; find . -path ./.git -prune -o -type f -size -3000k -print | head -150; du -sh .
```

**Agent calls Bash**

```bash
curl -sL -m 60 https://zenodo.org/api/records/19013351 | python3 -I -c "
import json,sys
d=json.load(sys.stdin);m=d['metadata'];print(m['title'],m.get('publication_date'),m.get('version'));print(m.get('description'));print(m.get('related_identifiers'))"
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41467-024-51399-2
title: Existence of multiple transitions of the critical state due to anesthetics
datasets:
- archive: zenodo
  id: '19013351'
  relation: primary
./paper/10.1038-s41467-024-51399-2.txt
./targets/zenodo.json
./papers/manifest.yaml
./papers/match/zenodo-19013351.yaml
./papers/datasets/curic-2024.yaml
./papers/keys.yaml
./transcripts/match/zenodo-19013351/paper-match.md
Cloning into 'anestheticsAnalysis'...
127ec911f14348eef7351c390b6c3f62815a33da Thu Jul 11 12:43:37 2024 -0600 Update generateAvalanches.m
412916e64ac4da163e3f54fc095749cb5b3c9216 Thu Jul 11 12:39:41 2024 -0600 Update README.md
72d0e19f8968a95d140ea00eab0b06b5fbc3a080 Fri Jun 30 13:15:11 2023 -0600 Update README.md
./samplerecording_avalanches.mat
[... 23 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/anestheticsAnalysis; cat README.md; for f in generateAvalanches.m generatePhaseSpaceRep.m loadAvalanches.m plotAvalancheProfile.m functions/*.m; do echo "=== $f"; cat $f; echo; done
```

```
# anestheticsAnalysis
repository for the code used in the analysis of the manuscript titled "Existence of multiple transitions of the critical state due to anesthetics"


This is documentation for the code provided along with the manuscript:Existence of multiple transitions of the critical state due to anesthetics
Link to article will go here
Corresponding Author: Davor Curic, [removed: an e-mail address]

Contents:
1. System requirements
2. Installation guide
3. Demo
4. Instructions for use

1. System requirements
This code is run on MATLAB R2022a, Windows 10. Code should work on linux but file path delimiters might need to be changed.
Demo code should run on earlier versions of MATLAB (tested on 2020a), but allignment to Allan atlas may require R2022a (the sample data is already aligned)

IMPORTANT
This demo also requires the NCCtoolbox (in particular plmle and pvcalc)
[... 898 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/zenodo-19013351.yaml; grep -n -A15 "curic" papers/manifest.yaml | head -40; head -90 claims/bech-2026.yaml
```

```
# Whether each paper Zenodo:19013351 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: zenodo
  id: '19013351'
date: '2026-12-27'
papers:
- doi: 10.1038/s41467-024-51399-2
  relation: isSupplementTo
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others:
    - Zenodo:12690412
    - Zenodo:12690413
  verdict: partial
  by: agent
  reason: >-
    The dataset, deposited by the paper's first author, holds the deconvolved form of the paper's wide-field calcium
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
for id in 12690412 12690413; do curl -sL -m 60 https://zenodo.org/api/records/$id | python3 -I -c "
import json,sys
d=json.load(sys.stdin);m=d.get('metadata',{});print(d.get('id'),m.get('title'),m.get('publication_date'),m.get('version'));print(m.get('description'))"; done; python3 -c "import fitz" ; which pdftoppm
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-51399-2.supp-41467_2024_51399_MOESM1_ESM.pdf",
 "pages": "5-7"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods, supplement and code are all here. Next I'm checking two details that affect the criteria: the code's pixel grid and the figures the text extraction garbles.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/py $TMPDIR/pages; pip install -q --target $TMPDIR/py pymupdf scipy numpy 2>&1 | tail -2
cd $TMPDIR/pages; PYTHONPATH=$TMPDIR/py python3 - <<E
import fitz
d=fitz.open("paper/10.1038-s41467-024-51399-2.supp-41467_2024_51399_MOESM1_ESM.pdf")
for i in (1,2,3,4,5,6): d[i].get_pixmap(dpi=130).save(f"p{i+1}.png")
import scipy.io as s, os
m=s.loadmat(os.environ["TMPDIR"]+"/code/anestheticsAnalysis/mask.mat")["mask"]
print(m.shape,(m==1).sum(),(m[:,:64]==1).sum(),(m[:64]==1).sum())
E
ls; for id in 12725849 12725850; do curl -sL -m 60 https://zenodo.org/api/records/$id | python3 -I -c "
import json,sys
d=json.load(sys.stdin);m=d.get('metadata',{});print(d.get('id'),m.get('title'),m.get('publication_date'));print(m.get('description'))"; done
curl -sL -m 60 https://api.github.com/repos/nctoolbox/nctoolbox | head -c 300
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
curl -sL -m 60 https://api.github.com/repos/nctoolbox/nctoolbox | grep -m3 '"description"\|homepage'; curl -sL -m 60 "https://api.github.com/search/repositories?q=NCC+toolbox+neural+complexity+criticality" | grep '"full_name"\|"description"'; ls .github/workflows | head; grep -n "S1[0-3]\|r = 14\|Fig. S7\|0.274" paper/*.txt | cut -c1-200 | head
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p7.png"
}
```

Result: no output.

**Agent**

The text is complete, and the code has several details that need flagging. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/curic-2024.yaml <<'EOF'
# Claims for Curic, Ashby, McGirr & Davidsen, "Existence of multiple transitions of the critical
# state due to anesthetics", Nature Communications 2024, doi:10.1038/s41467-024-51399-2. Its data
# are in ZENODO:19013351.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The reader did not look at the
# dataset's data or files, only at its title and description on the archive.
#
# Text read: the version of record, open access JATS from Europe PMC (PMC11327335), main text and
# Methods, and the Supplementary Information (MOESM1, dated August 1, 2024, sections S1 to S10),
# both in paper/10.1038-s41467-024-51399-2.txt. The supplement's PDF was opened for Figures S2 to
# S13 (values printed inside the figures) and Table SII. No PDF or image of the main text was
# supplied, so the main figures were not seen; values printed only inside them (the Gini
# coefficients of Figure 4 other than quiet wakefulness, the heart rates of Figure 5) are not
# used. The Source Data files, the Peer Review File and the Reporting Summary were not supplied.
#
# Code read: github.com/davorcuricGit/anestheticsAnalysis at
# 127ec911f14348eef7351c390b6c3f62815a33da (2024-07-11), the repository of the Code availability
# statement (10.5281/zenodo.12690413). It is a demonstration on one recording: clustering
# (generateAvalanches.m, functions/), exponents and scaling relation (loadAvalanches.m), phase
# space (generatePhaseSpaceRep.m), initiation points (plotAvalancheProfile.m), mask.mat (128 x 128,
# 9471 cortical pixels). It holds no code for the partial correlation, KS distances, rank-sum
# tests, bootstrap and AIC, atlas regions, heart rate, E/I balance, deconvolution or box scaling.
# For plmle and pvcalc it relies on the "NCC toolbox", whose address in the README is that of an
# unrelated toolbox (nctoolbox); that toolbox was not read.
#
# The data the paper used. Adult male and female Thy1-jRGECO1a mice (GP8.58, 8 to 12 weeks),
# chronic window over dorsal cortex, head-fixed, wide-field calcium imaging at 50 Hz, 256 x 256
# pixels, 22,500 frames (7.5 min) per recording. Recordings per condition: quiet wakefulness (QW)
# 12; isoflurane 1% 6; isoflurane 2% 10 (7 predominant, 3 awake-like); ketamine 10 mg/kg 8;
# ketamine 100 mg/kg with xylazine 20 mg/kg 7 (6 predominant, 1 awake-like); pentobarbital
# 12.5 mg/kg 6; pentobarbital 80 mg/kg 4. Three more isoflurane and three more ketamine surgical
# recordings (the wording "additional three" could also mean three in all) of twice the length are
# used only in S6. Low dose means the first dose of each drug, surgical plane the second. Measured:
# pixel fluorescence as dF/F0, filtered 0.1 to 15 Hz, movement frames removed, aligned to the Allen
# atlas; heart rate comes from the raw fluorescence.
#
# Where the paper's data are. The Data availability statement gives the avalanche sizes and
# durations of all recordings and one sample recording at 10.5281/zenodo.12690412; that DOI now
# opens the code deposit, and the README gives 10.5281/zenodo.12725849 (record 12725850), whose
# description matches. ZENODO:19013351 is described on the archive as the deconvolved wide-field
# calcium data "featured in supplementary material". The main results use the filtered signal
# without deconvolution. The paper deconvolved only one hemisphere of the QW recordings (S7) and
# reports that this leaves the avalanche statistics unchanged. A test of a main result on
# deconvolved data therefore uses an input the paper used only for S7, and rests on an assumption.
# `data` below is left at the default for every claim, as each uses recordings the paper describes.
#
# Methods common to many criteria, cited there as M1 to M10.
#
# M1 Avalanches. Threshold each pixel at 1 SD above its mean; a pixel is active in every frame above
#   it (Methods, Definition of avalanches). Two active pixels join the same avalanche when they are
#   within one frame and within r = 8 pixels of each other; avalanches that meet are merged (Methods;
#   S10; code functions/calculateAvalanches.m, which also joins pixels active in the same frame).
#   The midline is removed so that avalanches do not cross hemispheres. Size S is the number of
#   active pixels, repeats included, over the number of cortical pixels per hemisphere (code, half
#   the mask's pixels). Duration T is the last frame minus the earliest start plus one (S10).
#   Pixel grid. The Methods give 256 x 256 pixels and do not mention downsampling; the README says
#   128 x 128 "is size used in the manuscript". r = 8 is taken on the 128 x 128 grid.
#   Movement frames. The code replaces them by zeros, takes the z-score over the whole recording
#   with the zeros in it, and clusters each uninterrupted segment separately. Readings of the mean
#   and SD; (a) over retained frames only, as the Methods' "removed" suggests, (b) with the zeros in.
#   Variants from the code, not the main result. (i) generateAvalanches.m converts indices of the
#   128 x 128 mask with ind2sub([256 256]), which distorts the distances between pixels, so its
#   neighbourhoods are not discs of radius 8; (ii) on a merge, updateLabels.m keeps the start time
#   of the avalanche with the smallest label, where S10 takes the earliest start.
# M2 Size exponent. Maximum likelihood with the density of Equation 5, bounded by Smin and Smax,
#   for each recording; the pair is the largest domain in which a one-sample KS test against the
#   fitted power law gives p > 0.1 (Methods, Analysis of avalanche statistics). Condition values
#   are means over recordings, and the uncertainty in brackets is one SD (Table 1).
#   Open; what "largest" means. Readings; (a) the largest ratio Smax/Smin, the paper's measure of
#   dynamic range, (b) the most avalanches. Open; how the KS p-value is obtained. Readings; (a) the
#   code's call to pvcalc, a Monte Carlo p-value of the toolbox, following Clauset et al. as the
#   Methods cite, (b) the analytic one-sample KS p-value. The grid of candidate bounds and the
#   number of surrogates are not given; use standard choices and say so.
# M3 Duration exponent. As M2, for durations in frames, with the discrete estimator of Equation S1
#   (truncated zeta) and the same rule for Tmin and Tmax (S2).
# M4 Scaling relation. gamma is the slope of a robust linear fit (MATLAB robustfit) of log mean
#   duration against log size, in logarithmic size bins (S2; code, factor 1.2, avalanches inside
#   both fitting domains). gamma(alpha, tau) = (tau - 1)/(alpha - 1), Equation 2; a recording is
#   testable only when tau > 1 (Table 1 legend).
#   Uncertainty of gamma(alpha, tau). Equation S2 as printed is the error of the inverse ratio,
#   (alpha - 1)/(tau - 1). The code (getdgamma) has the propagation of Equation 2 itself, and only
#   that gives the 0.27(7) printed in Figure S2b. S2 says "standard error-propagation", so readings
#   are (a) the code's formula, best supported, and (b) Equation S2 as printed. The errors of tau
#   and alpha are the SD of the exponent across the recordings of the condition (comment in
#   loadAvalanches.m; the demonstration itself uses 5%). The error of gamma is open; readings (a)
#   stats.s of robustfit, as the code, (b) the standard error of the slope.
#   "Within k sigma" is open; readings (a) the two k-sigma intervals overlap (the code plots the
#   error bars to "see if they overlap"), (b) the difference is at most k times the two errors
#   added in quadrature.
# M5 KS distance. Two-sample KS statistic between a recording's avalanche sizes and the
#   concatenated sizes of all QW recordings; for a QW recording, of all the other QW recordings
#   (Methods, Equation 7). "Calculated over a common domain" is not defined. Readings; (a) sizes
#   between the largest of the samples' minima and the smallest of their maxima, (b) sizes inside
#   the QW fitting domain of M2, applied to every recording.
# M6 Group tests. Two-sample two-sided Wilcoxon rank-sum test (MATLAB ranksum) on one value per
#   recording, with Bonferroni-Holm correction, at 0.05 (Results, Low-dose anesthesia). The family
#   corrected over is open; readings (a) the three low-dose comparisons of one measure, (b) the six
#   of both measures. Whether printed p-values are corrected is not said.
# M7 Partial correlation function (PCF). Partial correlation of each pair of pixels given all the
#   other pixels, averaged over pairs at distance r (Equation 4), per recording, then averaged over
#   recordings. How the covariance is inverted or regularised is not given; readings (a) the inverse
#   of the sample covariance, (b) its pseudo-inverse where it is singular. Distance bins of
#   2 pixels are read off Figure S6b approximately, and are a standard choice.
# M8 Awake-like (AL) recordings. The paper separates them by eye, from the phase-space density plots
#   of S3 (three of ten at isoflurane 2%, one of seven at ketamine 100 mg/kg), and gives no
#   numerical rule. Readings; (a) labels supplied with the data, (b) the visual rule of S3 on the
#   plots made by generatePhaseSpaceRep.m. "Predominant" means the remaining recordings.
# M9 Initiation maps. For avalanches with S > Smin, the pixels of each cluster that has no active
#   pixel within r* = 8 in the previous frame, counted per pixel and recording (Methods, Spatial
#   analysis). The weights of the mean over recordings are open; readings (a) the number of
#   initiating points per recording (Methods), (b) the number of avalanches (Figure 4 legend). Smin
#   is that of M2. Variant; plotAvalancheProfile.m compares sizes in pixels, not normalised, with
#   Smin = 0.002, which excludes nothing. Regions; candidate pixels are the top 10%, clusters under
#   100 pixels dropped, atlas regions under 100 pixels dropped, regions overlapping a cluster by
#   less than 10% dropped except the secondary somatomotor area (Methods, Spatial analysis).
#   Gini coefficient by Equation 3 over cortical pixels.
# M10 Heart rate. Mean over pixels of the raw fluorescence, filtered 4 to 15 Hz, peaks detected, rate
#   from the intervals between them; checked with a continuous wavelet transform (S4). Peak
#   detection settings are not given; run both methods. It needs the raw signal, not dF/F0
#   deconvolved in time.
#
# Inconsistencies inside the paper, handled in the criteria concerned.
#   The QW rate (13 per second) does not fit the total of 7(2) x 10^2 avalanches per recording,
#   as 7.5 min at 13 per second gives about 5.9 x 10^3.
#   The QW scaling relation holds in ten of twelve recordings within one sigma in the text; Table 1
#   gives the same 10/12 for two sigma.
#   The AL ketamine tau is 1.05(5) in the text and 1.05(2) in Table 1.
#   The isoflurane 2% PCF is "heavily reduced" in the Results and "significantly broader" in the
#   Discussion.
schema_version: 2
paper: doi:10.1038/s41467-024-51399-2
claims:
- id: fig1c-qw-pcf-zero-crossing
  statement: In quiet wakefulness the mean partial correlation between pixels falls to zero at a
    distance of 8 ± 2 pixels, which sets the clustering radius for avalanches.
  source: Results, Scale-free avalanches in quiet wakefulness, paragraph 2; Figure 1c
  quote: The radius r is estimated from the first zero crossing of the partial correlation function
    (PCF, see also methods), occurring at r * = 8 ± 2
  expected:
    quantity: first zero crossing of the QW partial correlation function
    value: 8
    tolerance: 2
    unit: pixels
  criterion: PCF as in M7 over the 12 QW recordings, on the 128 x 128 grid (M1). The text does not say
    whether 8 ± 2 is the crossing of the mean curve or the mean of the recordings' crossings; both
    are readings. Reproduced when the crossing is within tolerance under one of them. The tolerance
    is the paper's stated spread.
- id: qw-avalanche-rate
  statement: Quiet wakefulness recordings show 13 ± 6 avalanches per second at a threshold of one
    standard deviation.
  source: Results, Scale-free avalanches in quiet wakefulness, paragraph 3
  quote: For ϕ = 1, the avalanche rate across recordings was 13 ± 6 avalanches/second, and a total of
    7(2) × 10 2 avalanches/recording
  expected:
    quantity: mean avalanche rate over QW recordings
    value: 13
    tolerance: 6
    unit: avalanches/s
  criterion: Avalanches as in M1, counted per recording and divided by its duration. Whether removed
    movement frames count in the duration is open; readings (a) retained time only, (b) the full
    7.5 min. Judged on the rate. The total per recording is reported beside the paper's 7(2) x 10^2
    but not judged, as the two printed numbers do not agree for a 7.5 min recording.
- id: fig1d-qw-size-exponent
  statement: Avalanche sizes in quiet wakefulness follow a power law with a mean exponent of 1.2(1)
    over a dynamic range of about four orders of magnitude.
  source: Results, Scale-free avalanches in quiet wakefulness, paragraph 3; Figure 1d; Table 1
  quote: QW avalanche size distributions followed scale-free statistics with an estimated mean
    exponent, averaged across recordings, τ = 1.2(1), and a typical dynamic range of
  expected:
    quantity: mean size exponent tau, QW
    value: 1.2
    tolerance: 0.1
  criterion: Avalanches as in M1, exponents and domains as in M2, one per recording (N = 12).
    Reproduced when the mean exponent is within tolerance and the typical Smax/Smin is of order
    10^4, taken as 10^3.5 to 10^4.5 (rounding of the exponent of ten). "Typical" is read as (a) the
    median or (b) the geometric mean over recordings. Partially reproduced when only the exponent
    agrees.
- id: s2-qw-duration-exponent
  statement: Avalanche durations in quiet wakefulness follow a power law over about one order of
    magnitude with a mean exponent of 1.7(2).
  source: Results, Scale-free avalanches in quiet wakefulness, paragraph 5; Table 1; Figure S2a
  quote: their distributions, p ( T ), also followed power-law statistics typically over one order of
    magnitude with an exponent α = 1.7(2)
  expected:
    quantity: mean duration exponent alpha, QW
    value: 1.7
    tolerance: 0.2
  criterion: Exponents as in M3 on the avalanches of M1, one per recording, averaged over the 12 QW
    recordings. The range Tmax/Tmin is reported. Reproduced when the mean exponent is within
    tolerance.
- id: qw-scaling-relation
  statement: In quiet wakefulness the directly fitted exponent gamma (0.31) agrees with the value
    predicted from the size and duration exponents (0.34), in ten of twelve recordings within one
    standard error, as expected at criticality.
  source: Results, Scale-free avalanches in quiet wakefulness, paragraph 5; Table 1; Figure S2b
  quote: We found that in ten out of twelve recordings, the equivalence between γ and γ ( α , τ ) held
    within statistical uncertainties of one σ ... Averaged over the twelve recordings we found γ =
    0.31(4), and γ ( α , τ ) = 0.34(9)
  depends_on:
  - fig1d-qw-size-exponent
  - s2-qw-duration-exponent
  expected:
  - quantity: mean fitted gamma, QW
    value: 0.31
    tolerance: 0.04
  - quantity: mean gamma(alpha, tau), QW
    value: 0.34
    tolerance: 0.09
  - quantity: QW recordings in which the scaling relation holds, of 12
    value: 10
    tolerance: 1
    unit: recordings
  criterion: As in M4, under each of its readings of the errors and of agreement. The count is read
    (a) at one sigma, as the text, or (b) at two sigma, as the Table 1 legend. The tolerance of the
    count is 10% of the value. Reproduced when both means and the count are within tolerance under
    one combination of readings; partially reproduced when only the means or only the count agree.
- id: fig1d-space-shuffle
  statement: Shuffling pixels in space keeps the tail of the quiet wakefulness size distribution but
    changes its head.
  source: Results, Scale-free avalanches in quiet wakefulness, paragraph 4; Figure 1d
  quote: The former, shown as the dashed curve in Fig. 1 d, preserves the tail (due to finite size
    effects) but changes the head of the distribution
  criterion: One random permutation of the cortical pixels' positions per QW recording, the same for
    all frames (the paper says "random shuffling of pixels in space"; whether it is redrawn in each
    frame is open and is the second reading). Avalanches as in M1, sizes concatenated over
    recordings, logarithmic bins of factor 1.2 (code, loadAvalanches.m). The paper judges by eye and
    sets no boundary between head and tail; Smin and Smax of the concatenated QW fit (M2) are used,
    as an assumption. Reproduced when the shuffled density departs from the QW density more, in mean
    absolute log10 ratio, below Smin or inside the domain than above Smax, and the plotted curves
    show the tails together.
- id: temporal-shuffle-system-sized
  statement: Cyclically shifting each pixel's signal by a random time yields never-ending, system-sized
    avalanches with almost no small events.
  source: Results, Scale-free avalanches in quiet wakefulness, paragraph 4 (not shown in a figure)
  quote: The latter consistently generated never-ending, system-sized avalanches, with smaller events
    being almost entirely non-existent
  criterion: Each pixel's signal of each QW recording is shifted cyclically by an independent random
    lag, then clustered as in M1. Reproduced when, in every QW recording, a single avalanche spans
    the uninterrupted segment and holds nearly all active pixels. No threshold is given; the share of
    active pixels in the largest avalanche and the number of other avalanches are reported against
    the unshuffled recording, and "nearly all" is taken as over 90%, an assumption.
- id: fig2b-lowdose-pcf-unchanged
  statement: Low-dose isoflurane, ketamine and pentobarbital do not change the partial correlation
    function noticeably from quiet wakefulness.
  source: Results, Low-dose anesthesia, paragraph 1; Figure 2b
  quote: Figure 2 b shows no significant changes to the PCF in any case
  criterion: A claim of absence for which the paper names no test. PCF as in M7, averaged over the 6,
    8 and 6 recordings, compared with the QW mean and the band of one SD across QW recordings that
    Figure 2b shades, the only yardstick the paper offers. Readings; (a) each low-dose mean curve
    lies inside the band at the distances up to the QW zero crossing, (b) each low-dose zero crossing
    is within 8 ± 2 pixels. Reproduced when both hold for the three drugs. The largest deviation in
    QW SDs is reported.
- id: fig2c-lowdose-size-exponents
  statement: Avalanche sizes under low-dose anesthesia still follow power laws, with mean exponents of
    1.24(4) for isoflurane, 1.08(7) for ketamine and 1.0(1) for pentobarbital, over a domain reduced to
    about three orders of magnitude.
  source: Results, Low-dose anesthesia, paragraph 1; Figure 2c; Table 1
  quote: At ϕ = 1, avalanche size distributions follow a power-law distribution (Fig. 2 c). The average
    exponents for isoflurane and ketamine were estimated to be τ = 1.24(4) and τ = 1.08(7),
    respectively. Pentobarbital recordings had a lower average exponent ( τ = 1.0(1)), and in three
    recordings τ < 1. For all three anesthetics, the fitting domain was reduced
  expected:
  - quantity: mean tau, isoflurane 1%
    value: 1.24
    tolerance: 0.04
  - quantity: mean tau, ketamine 10 mg/kg
    value: 1.08
    tolerance: 0.07
  - quantity: mean tau, pentobarbital 12.5 mg/kg
    value: 1.0
    tolerance: 0.1
  criterion: As in M1 and M2, per recording (N = 6, 8 and 6). Reproduced when the three means are within
    tolerance and the typical Smax/Smin (median or geometric mean) of each drug is below that of QW
    and of order 10^3 (10^2.5 to 10^3.5). Partially reproduced when at least two means agree. The
    number of pentobarbital recordings with tau below 1 (three in the paper) is reported.
- id: lowdose-duration-exponents
  statement: Mean avalanche duration exponents under low-dose anesthesia are 1.5(2) for isoflurane,
    1.9(3) for ketamine and 1.7(2) for pentobarbital.
  source: Results, Low-dose anesthesia, paragraph 2; Table 1
  quote: Per recording, avalanche durations had an average exponent of α = 1.5(2) for isoflurane, α =
    1.9(3) for ketamine, and α = 1.7(2) for pentobarbital
  expected:
  - quantity: mean alpha, isoflurane 1%
    value: 1.5
    tolerance: 0.2
  - quantity: mean alpha, ketamine 10 mg/kg
    value: 1.9
    tolerance: 0.3
  - quantity: mean alpha, pentobarbital 12.5 mg/kg
    value: 1.7
    tolerance: 0.2
  criterion: As in M3 on the avalanches of M1, averaged over recordings. Reproduced when the three means
    are within tolerance, partially when two are.
- id: lowdose-scaling-relation
  statement: Under low-dose anesthesia the scaling relation holds within two standard errors in every
    testable isoflurane and pentobarbital recording and in five of seven testable ketamine recordings.
  source: Results, Low-dose anesthesia, paragraph 2; Table 1
  quote: The scaling relation given by Eq. ( 2 ) held for all testable (i.e., τ > 1) isoflurane and
    pentobarbital recordings within two σ , while it held in five out of seven ketamine recordings
  depends_on:
  - fig2c-lowdose-size-exponents
  - lowdose-duration-exponents
  expected:
  - quantity: mean fitted gamma, isoflurane 1%
    value: 0.41
    tolerance: 0.04
  - quantity: mean fitted gamma, ketamine 10 mg/kg
    value: 0.28
    tolerance: 0.05
  - quantity: mean fitted gamma, pentobarbital 12.5 mg/kg
    value: 0.28
    tolerance: 0.05
  - quantity: mean gamma(alpha, tau) of testable recordings, isoflurane 1%
    value: 0.51
    tolerance: 0.02
  - quantity: mean gamma(alpha, tau) of testable recordings, ketamine 10 mg/kg
    value: 0.10
    tolerance: 0.08
  - quantity: mean gamma(alpha, tau) of testable recordings, pentobarbital 12.5 mg/kg
    value: 0.31
    tolerance: 0.06
  criterion: As in M4 at two sigma, under each of its readings. The sentence is judged on the counts,
    6/6, 5/7 and 3/3 in Table 1; reproduced when every testable isoflurane and pentobarbital recording
    satisfies the relation and most, but not all, testable ketamine recordings do, under one reading.
    The Table 1 means are compared as well; when the counts hold and any mean is outside its tolerance
    (one SD), partially reproduced.
- id: fig2d-lowdose-ks-distance
  statement: The mean KS distance of avalanche sizes from quiet wakefulness is 0.07(4) for quiet
    wakefulness recordings themselves, 0.09(3) for low-dose isoflurane, 0.15(5) for low-dose ketamine
    and 0.2(1) for low-dose pentobarbital.
  source: Results, Low-dose anesthesia, paragraph 3; Figure 2d
  quote: Per-recording QW recordings were tested for consistency and had a mean value of 0.07(4).
    Isoflurane exhibited similar behavior (〈 D KS 〉 = 0.09(3)), whereas ketamine recordings showed
    larger deviations (〈 D KS 〉 = 0.15(5)), which is consistent with what is observed in Fig. 2 c.
    Pentobarbital recordings had a KS distance of 〈 D KS 〉 = 0.2(1)
  expected:
  - quantity: mean KS distance, QW against the other QW recordings
    value: 0.07
    tolerance: 0.04
  - quantity: mean KS distance, isoflurane 1%
    value: 0.09
    tolerance: 0.03
  - quantity: mean KS distance, ketamine 10 mg/kg
    value: 0.15
    tolerance: 0.05
  - quantity: mean KS distance, pentobarbital 12.5 mg/kg
    value: 0.2
    tolerance: 0.1
  criterion: As in M5 on the sizes of M1. Reproduced when all four means are within tolerance and the
    order QW, isoflurane, ketamine, pentobarbital holds, under one reading of the common domain.
    Partially reproduced when three means are within tolerance.
- id: lowdose-size-exponent-not-different
  statement: The size exponents under each low-dose anesthetic are not statistically different from
    those in quiet wakefulness.
  source: Results, Low-dose anesthesia, paragraph 4
  quote: for the critical exponents τ , we found that all low-dose cases were not statistically
    different from QW at the 95% significance level
  depends_on:
  - fig1d-qw-size-exponent
  - fig2c-lowdose-size-exponents
  criterion: A claim of absence, judged on the paper's test (M6) of the per-recording tau of M2, QW (N =
    12) against isoflurane 1% (6), ketamine 10 mg/kg (8) and pentobarbital 12.5 mg/kg (6). Reproduced
    when no comparison has a Bonferroni-Holm corrected p below 0.05, over the three comparisons of
    this measure; not reproduced when any does. The six-comparison family is shown as a variant, and
    the differences of medians are reported.
- id: lowdose-ks-only-pentobarbital-differs
  statement: Among the low-dose anesthetics only pentobarbital has KS distances statistically different
    from those of quiet wakefulness.
  source: Results, Low-dose anesthesia, paragraph 4
  quote: The rank-sum test between the distributions of D KS values suggested that only the low-dose
    pentobarbital is statistically different ( p = 0.002)
  statistics:
  - about: KS distances, pentobarbital 12.5 mg/kg against QW
    test: two-sample Wilcoxon rank-sum test
    p: 0.002
    corrected: Bonferroni-Holm (whether the printed p is corrected is not said)
    n: 6 pentobarbital and 12 QW recordings
  depends_on:
  - fig2d-lowdose-ks-distance
  criterion: The test of M6 on the per-recording distances of M5. Reproduced when, after correction,
    pentobarbital differs from QW at 0.05 and isoflurane and ketamine do not, under one family reading.
    Partially reproduced when pentobarbital differs and one of the others does too.
- id: surgical-two-dynamical-modes
  statement: Surgical-plane isoflurane mostly gives small fluctuations broken by cortex-wide bursts (7
    of 10 recordings) and surgical-plane ketamine mostly gives wave-like oscillations (6 of 7),
    distinguishable from quiet wakefulness in phase space; the remaining recordings are not.
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 1; Figure 3a; Figures S4
    and S5
  quote: Isoflurane 2% predominantly produced smallscale fluctuations interrupted by aperiodic
    cortex-wide bursts (7 recordings out of N = 10 total), whereas ketamine 100 mg/kg was typically (6
    out of N = 7) associated with wave-like activity
  expected:
  - quantity: isoflurane 2% recordings with burst dynamics, of 10
    value: 7
    tolerance: 0
    unit: recordings
  - quantity: ketamine 100 mg/kg recordings with wave-like dynamics, of 7
    value: 6
    tolerance: 0
    unit: recordings
  criterion: The paper classifies by eye (S3). Phase-space density plots as in generatePhaseSpaceRep.m;
    each pixel z-scored, Hilbert transform, the longest movement-free segment, histogram of real
    against imaginary part from -2.5 to 2.5 in steps of 0.1, normalised as a density. By S3, wave-like
    means a clear ring, that is a density maximum away from the origin with a hollow centre; burst
    dynamics means a sharp peak, higher than in QW, or a ring from the bursts; awake-like means a
    broad Gaussian shape as in QW. All plots are shown on one colour scale. Tolerance 0, as 10% of
    either count is under one recording. Reproduced when both counts match, partially when each drug
    has a majority of altered recordings and at least one QW-like recording.
- id: s3-lowdose-phase-space-like-qw
  statement: All low-dose recordings and the pentobarbital 80 mg/kg recordings have roughly Gaussian
    phase-space densities like quiet wakefulness, without characteristic oscillations.
  source: Supplementary Information, S3, paragraph 3; Figure S3
  quote: These were found to be roughly Gaussian shaped, reflecting the lack of characteristic
    oscillations. Likewise, all recordings of low-dose anesthetics, and ... 80 mg/kg, also had similar
    Hilbert transform profiles
  criterion: The plots and visual rule of surgical-two-dynamical-modes, for every recording of the four
    conditions and QW. Reproduced when none shows a ring with a hollow centre and each has its density
    maximum near the origin; partially reproduced when at most one recording per condition fails.
- id: fig3b-surgical-pcf
  statement: Isoflurane 2% strongly changes the partial correlation function, reducing it, while
    ketamine 100 mg/kg and pentobarbital 80 mg/kg reduce it only slightly.
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 2; Figure 3b
  quote: We found that isoflurane heavily reduced the PCF while ketamine and pentobarbital appeared to
    produce a minor suppression of the PCF
  depends_on:
  - surgical-two-dynamical-modes
  criterion: PCF as in M7, averaged over predominant recordings (M8; N = 7, 6 and 4). Judged against the
    QW mean and its one-SD band (Figure 3b). Reproduced when the isoflurane curve is below the QW band
    at short distances (below the QW zero crossing) and the ketamine and pentobarbital curves are
    lowered by less than the isoflurane curve. The paper offers no test and calls the two minor
    changes tentative. The zero crossing is reported too, since the Discussion calls the isoflurane
    curve "significantly broader".
- id: fig3c-ketamine-characteristic-size
  statement: The wave-like dynamics under surgical-plane ketamine give the avalanche size distribution a
    large peak near S of 1, an excess of cortex-wide avalanches.
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 2; Figure 3c
  quote: The wave-like dynamics under ketamine produce a characteristic size which manifest as a large
    peak near S ≈1, indicating excessive cortex-wide avalanches consistent with wave-like dynamics
  depends_on:
  - surgical-two-dynamical-modes
  criterion: Sizes as in M1, concatenated over the six predominant ketamine recordings (M8), in
    logarithmic bins of factor 1.2 (code). Reproduced when the density has a local maximum at large
    sizes that rises above the QW density at the same size. "Near 1" is taken by order of magnitude,
    0.3 to 10, since the curve of Figure S9 (the same as Figure 3c) peaks at a few units; the location
    is reported. Partially reproduced when the density exceeds QW there without a local maximum.
- id: fig3c-isoflurane-fewer-large
  statement: Surgical-plane isoflurane reduces large avalanches relative to quiet wakefulness.
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 2; Figure 3c
  quote: Conversely, isoflurane produced a reduction in large avalanche sizes
  depends_on:
  - surgical-two-dynamical-modes
  criterion: Sizes as in M1, concatenated over the seven predominant isoflurane 2% recordings (M8), in
    logarithmic bins of factor 1.2 (code), against concatenated QW. The size that counts as large is
    not given; readings (a) S above 0.1, where the two curves of Figure S9 part, (b) S above 1, a
    cortex-wide avalanche in the paper's units. Reproduced when the isoflurane density is below the QW
    density in most bins and the fraction of avalanches above the bound is smaller, under both
    readings; partially reproduced under one.
- id: isoflurane-larger-radius-no-change
  statement: Raising the clustering radius to 14 pixels for surgical-plane isoflurane does not change its
    avalanche size distribution noticeably.
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 2
  quote: We also tested increasing the neighborhood radius to r = 14 for the isoflurane analysis due to
    the elongated PCF in 3 b, but found no significant differences
  depends_on:
  - fig3c-isoflurane-fewer-large
  criterion: A claim of absence for which the paper names no test and no quantity. Avalanches as in M1
    with r = 14 and r = 8 for the seven predominant isoflurane 2% recordings. Readings, both with the
    paper's own measures; (a) the per-recording KS distances from QW (M5) at the two radii do not
    differ by the rank-sum test of M6 at 0.05, (b) the reduction of large sizes of
    fig3c-isoflurane-fewer-large is still present. Reproduced when both hold. The KS distance between
    the two distributions is reported.
- id: pentobarbital-high-dose-exponents
  statement: Pentobarbital at 80 mg/kg gives nearly the same exponents as at 12.5 mg/kg, a size exponent
    of about 1.0 and a duration exponent of 1.8(5).
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 2; Table 1
  quote: the higher dose of pentobarbital (80 mg/kg) produced a similar result to the lower dose (12.5
    mg/kg)—a shift in the exponent to τ = 1.0(1), and a duration exponent of α = 1.8(5)
  expected:
  - quantity: mean tau, pentobarbital 80 mg/kg
    value: 1.04
    tolerance: 0.08
  - quantity: mean alpha, pentobarbital 80 mg/kg
    value: 1.8
    tolerance: 0.5
  criterion: As in M2 and M3 over the four recordings. The size exponent is 1.04(8) in Table 1 and 1.0(1)
    in the text; the table's value, which has one more digit, is the expected one, and the text's
    range (0.9 to 1.1) is the second reading. Reproduced when both means are within tolerance.
- id: pentobarbital-exponent-differs-from-qw
  statement: The size exponents under pentobarbital are statistically different from those in quiet
    wakefulness.
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 2
  quote: A two-sample Wilcoxon rank-sum test with Bonferroni–Holm correction between QW and
    pentobarbital for τ indicated that the estimated critical exponents were statistically different (
    p = 0.004)
  statistics:
  - about: size exponent tau, pentobarbital against QW
    test: two-sample Wilcoxon rank-sum test
    p: 0.004
    corrected: Bonferroni-Holm (whether the printed p is corrected is not said)
  depends_on:
  - fig1d-qw-size-exponent
  - pentobarbital-high-dose-exponents
  criterion: Rank-sum test on per-recording tau (M2). The sentence does not name the dose. Readings; (a)
    80 mg/kg (N = 4) against QW (N = 12), the paragraph's subject, (b) both doses pooled (N = 10)
    against QW. The family of the correction is not given for this test; with a single comparison
    the p is unchanged, and the correction over the two pentobarbital doses is the second reading.
    Reproduced when p < 0.05 with the pentobarbital exponent lower, under one reading of the dose.
- id: pentobarbital-high-dose-scaling
  statement: Under pentobarbital 80 mg/kg the scaling relation holds within two standard errors in two of
    the three testable recordings.
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 2; Table 1
  quote: The scaling relation (Eq. ( 2 )) held within two σ in two of the three testable recordings
  depends_on:
  - pentobarbital-high-dose-exponents
  expected:
  - quantity: mean fitted gamma, pentobarbital 80 mg/kg
    value: 0.25
    tolerance: 0.05
  - quantity: mean gamma(alpha, tau) of testable recordings, pentobarbital 80 mg/kg
    value: 0.1
    tolerance: 0.1
  - quantity: testable recordings in which the relation holds, of 3
    value: 2
    tolerance: 0
    unit: recordings
  criterion: As in M4 at two sigma, under each of its readings. Tolerance 0 on the count, as 10% of it is
    under one recording. Reproduced when the count is 2 of 3 and both means are within tolerance;
    partially reproduced when the relation holds in most testable recordings but the numbers differ.
- id: fig3d-surgical-ks-distance
  statement: Surgical-plane isoflurane and ketamine move avalanche sizes far from quiet wakefulness (mean
    KS distance 0.4(1) and 0.6(2)), while pentobarbital 80 mg/kg stays at its low-dose level (0.2(1)).
  source: Results, Surgical plane anesthesia, predominant dynamics, paragraph 2; Figure 3d
  quote: surgical plane levels of ketamine and isoflurane both showed substantially increased deviations
    away from QW (〈 D KS 〉 = 0.4(1) for isoflurane and 〈 D KS 〉 = 0.6(2) for ketamine). Conversely,
    pentobarbital was consistent with sub-anesthetic results in Fig. 2 d (〈 D KS 〉 = 0.2(1))
  depends_on:
  - fig2d-lowdose-ks-distance
  - surgical-two-dynamical-modes
  expected:
  - quantity: mean KS distance, isoflurane 2%
    value: 0.4
    tolerance: 0.1
  - quantity: mean KS distance, ketamine 100 mg/kg
    value: 0.6
    tolerance: 0.2
  - quantity: mean KS distance, pentobarbital 80 mg/kg
    value: 0.2
    tolerance: 0.1
  criterion: As in M5. The text does not say whether the means include awake-like recordings, which
    Figure 3d plots with them; readings (a) predominant recordings only (N = 7, 6), as the paragraph's
    subject, (b) all surgical-plane recordings (N = 10, 7). Reproduced when the three means are within
    tolerance and those of isoflurane and ketamine exceed their low-dose means, under one reading;
    partially reproduced when the increases hold but a mean is out of tolerance.
- id: awake-like-ketamine-rate
  statement: The awake-like ketamine recording has 15 avalanches per second, as in quiet wakefulness,
    against 4 ± 1 per second in the other surgical-plane ketamine recordings.
  source: Results, Surgical plane anesthesia, awake-like dynamics, paragraph 1
  quote: the avalanche rate of the AL ketamine recording was 15 Hz (consistent with QW), as opposed to 4
    ± 1 Hz for the other ketamine recordings
  depends_on:
  - surgical-two-dynamical-modes
  expected:
  - quantity: avalanche rate, awake-like ketamine 100 mg/kg recording
    value: 15
    tolerance: 1.5
    unit: avalanches/s
  - quantity: mean avalanche rate, other ketamine 100 mg/kg recordings
    value: 4
    tolerance: 1
    unit: avalanches/s
  criterion: Rate as in qw-avalanche-rate, with its two readings of the duration, and the awake-like
    recording as in M8. Reproduced when both rates are within tolerance; partially reproduced when the
    awake-like rate is inside the QW range (13 ± 6) and above every other ketamine recording.
- id: awake-like-exponents
  statement: Awake-like recordings have size exponents consistent with quiet wakefulness, 1.17(4) for
    isoflurane 2% (three recordings) and 1.05 for ketamine 100 mg/kg (one recording).
  source: Results, Surgical plane anesthesia, awake-like dynamics, paragraph 1; Table 1; Figure S6c
  quote: The estimated exponents were also consistent with QW; τ = 1.17(4) for isoflurane, and τ =
    1.05(5) for ketamine (uncertainty here is from MLE as there is only one recording), and had
    comparable dynamical ranges
  depends_on:
  - surgical-two-dynamical-modes
  expected:
  - quantity: mean tau, awake-like isoflurane 2%
    value: 1.17
    tolerance: 0.04
  - quantity: tau, awake-like ketamine 100 mg/kg
    value: 1.05
    tolerance: 0.05
  - quantity: mean alpha, awake-like isoflurane 2%
    value: 1.5
    tolerance: 0.1
  - quantity: alpha, awake-like ketamine 100 mg/kg
    value: 1.8
    tolerance: 0.3
  criterion: As in M2 and M3 on the recordings of M8. The ketamine size exponent's tolerance is the text's
    (Table 1 prints 1.05(2)). Duration exponents are from Table 1. The paper makes no test, as the
    groups are too small. Reproduced when both size exponents are within tolerance; the duration
    exponents and the domains (about 10^3) are reported, and a duration exponent out of tolerance
    makes it partially reproduced.
- id: awake-like-scaling-relation
  statement: The scaling relation holds within two standard errors in all three awake-like isoflurane
    recordings and fails in the awake-like ketamine recording.
  source: Results, Surgical plane anesthesia, awake-like dynamics, paragraph 1; Table 1
  quote: in all awake-like isoflurane recordings, the scaling relation (Eq. ( 2 )) held within two σ ,
    while it was not in the single ketamine recording because τ was very close to unity
  depends_on:
  - awake-like-exponents
  expected:
  - quantity: mean fitted gamma, awake-like isoflurane 2%
    value: 0.37
    tolerance: 0.03
  - quantity: mean gamma(alpha, tau), awake-like isoflurane 2%
    value: 0.33
    tolerance: 0.06
  - quantity: fitted gamma, awake-like ketamine 100 mg/kg
    value: 0.27
    tolerance: 0.03
  - quantity: gamma(alpha, tau), awake-like ketamine 100 mg/kg
    value: 0.06
    tolerance: 0.02
  criterion: As in M4 at two sigma, under each of its readings. For the single ketamine recording the
    errors of tau and alpha are the 95th percentile of the maximum likelihood estimate (Table 1
    legend). Reproduced when the relation holds in 3 of 3 isoflurane recordings, fails in the
    ketamine one, and the four values are within tolerance; partially reproduced when only the
    pattern holds.
- id: awake-like-lowest-ks-distance
  statement: Awake-like recordings have the lowest KS distances from quiet wakefulness of all
    surgical-plane recordings of their drug.
  source: Results, Surgical plane anesthesia, awake-like dynamics, paragraph 1; Figure 3d; Figure S6c
    inset
  quote: AL recordings also had the lowest KS distance of surgical plane anesthesia recordings (Fig. 3
    d), emphasizing the similarity with QW further
  depends_on:
  - surgical-two-dynamical-modes
  - fig3d-surgical-ks-distance
  criterion: Distances as in M5 and recordings as in M8, never identified by their KS distance, which
    would make the test circular. Readings of the comparison; (a) within each drug, (b) across all
    surgical-plane recordings, pentobarbital included, as the sentence literally says. Reproduced
    when every awake-like distance is below every predominant one, under one reading.
- id: figs6b-awake-like-pcf
  statement: The partial correlation functions of awake-like recordings resemble that of quiet
    wakefulness.
  source: Results, Surgical plane anesthesia, awake-like dynamics, paragraph 1; Figure S6b
  quote: In both AL ketamine and isoflurane, both the PCF and avalanche statistics resembled QW
  depends_on:
  - surgical-two-dynamical-modes
  criterion: As in fig2b-lowdose-pcf-unchanged, for the mean curve of the three awake-like isoflurane
    recordings and the curve of the ketamine one, against the QW mean and its one-SD band (Figure
    S6b). Reproduced when both zero crossings are within 8 ± 2 pixels and both curves are closer to QW
    than the predominant isoflurane curve is; no test is given in the paper.
- id: fig4-qw-initiation-regions
  statement: In quiet wakefulness avalanches start mostly in the primary somatosensory area (mouth and
    nose), the retrosplenial area and the secondary somatomotor area, with a Gini coefficient of 0.437.
  source: Results, Spatial analysis, paragraph 1; Figure 4
  quote: Three regions generated the most avalanches in QW—the primary Somatosensory (SSp) area,
    particularly areas associated with both the mouth and nose, the retrosplenial (RSP) area, and the
    secondary somatomotor (MOs) area ... For QW, we found G = 0.437
  expected:
    quantity: Gini coefficient of the QW initiation map
    value: 0.437
    tolerance: 0.044
  criterion: Map, regions and Gini coefficient as in M9, under both weightings. Reproduced when the regions
    that pass the Methods' selection include SSp (mouth or nose), RSP and MOs and the coefficient is
    within tolerance (10%); partially reproduced when only one of the two parts holds.
- id: fig4-pentobarbital-maps
  statement: Initiation maps under both pentobarbital doses resemble quiet wakefulness; the Gini
    coefficient falls at the low dose and rises at the high dose, which recruits further
    somatosensory and somatomotor sub-regions.
  source: Results, Spatial analysis, Pentobarbital; Figure 4
  quote: Spatial maps of for both 12.5 mg/kg and 80 mg/kg pentobarbital resembled QW. However, the heavier
    doses also showed recruitment of additional sub-regions, which is reflected in G initially
    decreasing (relative to QW) under low doses, but then increasing in high doses
  depends_on:
  - fig4-qw-initiation-regions
  criterion: As in M9. Reproduced when G at 12.5 mg/kg is below QW and G at 80 mg/kg is above G at 12.5
    mg/kg, and the regions selected at 80 mg/kg include upper limb, lower limb or trunk parts of SSp
    that QW lacks. "Increasing" is read as (a) above the low dose or (b) above QW; the comparison with
    QW is reported. "Resembled" has no measure in the paper; the regions shared with QW are listed.
    Partially reproduced when only the Gini pattern or only the recruitment holds.
- id: fig4-isoflurane-maps
  statement: Under isoflurane 1% avalanches start in the somatosensory area as in quiet wakefulness but
    less in the retrosplenial and somatomotor areas; at 2% they are confined to the hind-limb region;
    all isoflurane maps are more homogeneous than in quiet wakefulness.
  source: Results, Spatial analysis, Isoflurane; Figure 4
  quote: Isoflurane 1% was associated with SSp avalanche initiation similar to QW, but reduced initiation
    in RSP and MOs. At a surgical plane of anesthesia (2% isoflurane), we observed initiations confined
    to the hind-limb region of SSp, and a reduction of initiations in facial SSp regions ... all
    isoflurane-associated maps are overall more homogeneous, which is reflected by the Gini coefficient
  depends_on:
  - fig4-qw-initiation-regions
  - surgical-two-dynamical-modes
  criterion: As in M9, isoflurane 2% without awake-like recordings (Figure 4 legend). Three parts; (1) at
    1%, SSp is selected and the share of initiations in RSP and MOs is below QW, (2) at 2%, the
    lower-limb part of SSp is the main selected SSp region and the share in mouth and nose is below QW,
    (3) G is below QW at 1%, 2% and in the awake-like maps. Shares of the map's sum are used as the
    paper compares maps of different scale by eye, which is an assumption. Reproduced when all three
    hold, partially when one or two do.
- id: fig4-ketamine-maps
  statement: Ketamine 10 mg/kg keeps initiation in the somatosensory area with less in the retrosplenial
    and somatomotor areas; ketamine 100 mg/kg starts waves mostly in the secondary somatomotor area
    and has the highest Gini coefficient of all conditions.
  source: Results, Spatial analysis, Ketamine; Figure 4
  quote: Ketamine 100 mg/kg recordings exhibited wave-like dynamics, predominately initiating in the MOs,
    the result of which leads to the highest observed G among all cases
  depends_on:
  - fig4-qw-initiation-regions
  - surgical-two-dynamical-modes
  criterion: As in M9, ketamine 100 mg/kg without its awake-like recording. Reproduced when MOs holds the
    largest share of initiations of any atlas region at 100 mg/kg, and G there is the highest of all
    conditions, awake-like maps included. The low-dose part (shares in RSP and MOs below QW) is
    reported. Partially reproduced when only one of the two parts holds.
- id: figs7-awake-like-maps
  statement: Awake-like recordings have initiation maps like the low dose of their drug, with Gini
    coefficients of 0.274 for isoflurane 2% and 0.481 for ketamine 100 mg/kg.
  source: Results, Spatial analysis, Isoflurane and Ketamine; Figure S7
  quote: Spatial maps of AL recordings resembled those of isoflurane 1% ... The single AL recording did not
    show significant activation in the MOs and instead resembled the 10 mg/kg ketamine map
  depends_on:
  - surgical-two-dynamical-modes
  - fig4-isoflurane-maps
  - fig4-ketamine-maps
  expected:
  - quantity: Gini coefficient, awake-like isoflurane 2%
    value: 0.274
    tolerance: 0.027
  - quantity: Gini coefficient, awake-like ketamine 100 mg/kg
    value: 0.481
    tolerance: 0.048
  criterion: As in M9 on the recordings of M8. No similarity measure is given; the spatial correlation of
    each awake-like map with its low-dose and its predominant high-dose map is used, as an assumption.
    Reproduced when both correlate more with the low-dose map and both coefficients are within
    tolerance (10%); partially reproduced when only one part holds.
- id: table1-lognormal-comparison
  statement: Against a log-normal, the power law of avalanche sizes is favoured at the median in every
    condition with scale-free statistics except ketamine 10 mg/kg, but the tenth percentile is negative
    in several, so the preference is not uniform.
  source: Table 1, column ΔAIC Log N; Methods, Analysis of avalanche statistics, paragraph 2
  inferred: Read from the numbers of Table 1 with the Methods' rule that a positive ΔAIC favours the power
    law; no sentence of the paper states the result.
  depends_on:
  - fig1d-qw-size-exponent
  - fig2c-lowdose-size-exponents
  - awake-like-exponents
  criterion: >-
    Bootstrap as in the Methods. A trial draws half of the condition's recordings with replacement, fits
    both models by maximum likelihood within (Smin, Smax), and takes AIC of the log-normal (2 parameters)
    minus AIC of the power law (Equation 6). The number of trials is not given (use 1000, a standard
    choice). Open; the domain, readings (a) that of the concatenated condition, (b) each recording's own.
    Open; the log-normal's likelihood, readings (a) normalised on the same domain as Equation 5, (b) not
    truncated, as MATLAB's mle, which S8 names, does by default. Table 1 gives (10th percentile, median,
    90th percentile) QW -28.99, 2.14, 3.41; isoflurane 1% 0.34, 1.79, 2.02; awake-like isoflurane 2%
    -1.15, 1.54, 2.30; ketamine 10 mg/kg -24.44, -2.08, 2.10; pentobarbital 12.5 mg/kg -2.04, 0.49, 2.26;
    pentobarbital 80 mg/kg 1.29, 1.96, 2.08. Awake-like ketamine has a single value, 1.35. Reproduced
    when, under one combination of readings, the sign of the median matches in all seven conditions and
    each median lies between the paper's 10th and 90th percentiles (the paper's own spread); partially
    reproduced when at least five signs match.
- id: tables2-exponential-alternatives-worse
  statement: Exponential and stretched-exponential distributions describe avalanche sizes much worse than a
    power law in all conditions where a power law is plausible.
  source: Methods, Analysis of avalanche statistics, paragraph 2; Table SII
  quote: In all cases, exponential and stretched-exponentials performed significantly worse than power-law
  depends_on:
  - fig1d-qw-size-exponent
  - fig2c-lowdose-size-exponents
  criterion: >-
    The bootstrap and readings of table1-lognormal-comparison, with an exponential (1 parameter) and a
    stretched exponential (2 parameters). Table SII gives medians of 1919, 654, 2658, 757, 2628, 283 and
    271 for the exponential and 81, 92, 206, 16, 54, 18 and infinity for the stretched exponential (QW,
    isoflurane 1%, isoflurane 2%, ketamine 10 mg/kg, ketamine 100 mg/kg, pentobarbital 12.5 and 80
    mg/kg). The surgical rows for isoflurane and ketamine are the awake-like recordings, as only
    recordings with a plausible power law enter (Table SII legend). Reproduced when every median is
    positive and the exponential's median exceeds the stretched exponential's wherever the latter is
    finite; partially reproduced when all exponential medians and most stretched-exponential ones are
    positive. The magnitudes grow with the number of avalanches and are reported beside the paper's.
    A fit that does not converge is reported as such.
- id: tables1-concatenated-exponents
  statement: Size exponents of the concatenated data agree fairly well with the per-recording means, and a
    fitting domain fixed to that of quiet wakefulness gives similar values.
  source: Supplementary Information, S1, paragraphs 2 and 3; Table SI
  quote: Table SI shows the avalanche size exponents obtained for the concatenated data and agrees fairly
    well with ... in the main text ... Table SI shows that the two methods give similar results
  expected:
  - quantity: concatenated tau, QW, p-value constrained
    value: 1.14
    tolerance: 0.04
  - quantity: concatenated tau, isoflurane 1%, p-value constrained
    value: 1.16
    tolerance: 0.06
  - quantity: concatenated tau, isoflurane 2%, p-value constrained
    value: 1.14
    tolerance: 0.04
  - quantity: concatenated tau, ketamine 10 mg/kg, p-value constrained
    value: 1.06
    tolerance: 0.04
  - quantity: concatenated tau, ketamine 100 mg/kg, p-value constrained
    value: 1.08
    tolerance: 0.05
  - quantity: concatenated tau, pentobarbital 12.5 mg/kg, p-value constrained
    value: 0.93
    tolerance: 0.05
  - quantity: concatenated tau, pentobarbital 80 mg/kg, p-value constrained
    value: 0.89
    tolerance: 0.05
  - quantity: concatenated tau, isoflurane 1%, range constrained
    value: 1.23
    tolerance: 0.04
  - quantity: concatenated tau, isoflurane 2%, range constrained
    value: 1.13
    tolerance: 0.05
  - quantity: concatenated tau, ketamine 10 mg/kg, range constrained
    value: 1.10
    tolerance: 0.04
  - quantity: concatenated tau, ketamine 100 mg/kg, range constrained
    value: 1.04
    tolerance: 0.05
  - quantity: concatenated tau, pentobarbital 12.5 mg/kg, range constrained
    value: 0.95
    tolerance: 0.03
  - quantity: concatenated tau, pentobarbital 80 mg/kg, range constrained
    value: 0.94
    tolerance: 0.04
  criterion: M2 on sizes concatenated over a condition's recordings; "range constrained" uses the Smin and
    Smax of the concatenated QW fit for every condition (S1). Table SI does not say which surgical-plane
    recordings enter; readings (a) awake-like only, the ones for which Table 1 reports exponents, (b)
    all. Reproduced when at least 11 of the 13 values are within tolerance under one reading (the
    tolerances are single standard errors, so a few misses are expected); partially reproduced when at
    least 7 are.
- id: heart-rate-differs-by-dose
  statement: For each drug, average heart rates in quiet wakefulness, at the low dose and at the high dose
    differ from each other.
  source: Supplementary Information, S4, paragraph 1; Methods, Imaging protocol, paragraph 2; Figure 5b
  quote: For each drug we compared the distribution of average heart rate values between QW, low dose, and
    high dose, and in each comparison the three were found to be statistically different from each other
  statistics:
  - about: isoflurane, QW against 1% against 2%
    test: one-sided ANOVA
    statistic: F(2,22) = 110
    p: 1.0e-12
  - about: ketamine, QW against 10 mg/kg against 100 mg/kg
    test: one-sided ANOVA
    statistic: F(2, 24) = 146
    p: 1.0e-14
  - about: pentobarbital, QW against 12.5 mg/kg against 80 mg/kg
    test: one-sided ANOVA
    statistic: F(2, 19) = 44
    p: 1.0e-8
  criterion: Heart rate as in M10, averaged per recording; a one-way ANOVA per drug over QW, low and high
    dose. The degrees of freedom fit 25 isoflurane recordings, which is 12, 6 and 7 without the
    awake-like ones, but 27 ketamine recordings, which is 12, 8 and 7 with it; both choices are run for
    both drugs. The paper's phrase "different from each other" goes beyond an ANOVA and no post hoc
    test is named; the three pairwise differences are reported. Reproduced when each ANOVA has p <
    0.001, the bound the Methods give; partially reproduced when two of three do.
- id: fig5-heart-rate-variability
  statement: Heart rate is steady within recordings under high-dose anesthesia and more variable under low
    doses.
  source: Methods, Imaging protocol, paragraph 2; Figure 5
  quote: Continuous measurements of heart rate during imaging showed minimal variability in this
    physiological indicator of anesthetic depth in animals with high-dose anesthesia and greater
    variability in low-dose anesthesia
  criterion: Heart rate as in M10; variability is the SD of the rate over a recording (Figure 5b legend).
    The paper names no test. Reproduced when, for each of the three drugs, the mean SD over recordings
    is lower at the high dose than at the low dose; partially reproduced for two drugs. The length of
    the window for the rate over time is not given and is stated as a choice.
- id: awake-like-heart-rate
  statement: Awake-like recordings have heart rates consistent with the other surgical-plane recordings of
    the same drug.
  source: Supplementary Information, S4, paragraph 1; Figure 5b
  quote: awake-like recording heart rates were consistent with other in-group recordings
  depends_on:
  - surgical-two-dynamical-modes
  criterion: A claim of absence; the paper says it "tested" this but names no test. Heart rate as in M10,
    recordings as in M8. Readings, from what Figure 5b shows; (a) each awake-like average lies inside
    the range of the predominant recordings of its drug, (b) its error bar (SD over the recording)
    overlaps that range. Reproduced when all four awake-like recordings meet (b) at least; the readings
    and the distance from the group mean are reported.
- id: figs8-qw-ei-balance
  statement: The estimated excitation-inhibition ratio in quiet wakefulness averages 0.90(6), close to the
    value of one expected at criticality, and is spread homogeneously over the cortex.
  source: Supplementary Information, S5, paragraph 2; Figure S8
  quote: as Fig. S8 shows for QW, the mean EI, averaged across pixels, is 0.90(6), which is close to the
    value of one expected in criticality
  expected:
  - quantity: mean EI over pixels, QW
    value: 0.90
    tolerance: 0.06
  - quantity: Gini coefficient of the QW EI map
    value: 0.038
    tolerance: 0.0038
  criterion: The functional E/I method of Bruining et al. 2020 (supplement reference 12) with the default
    settings of its public code, per pixel, averaged over recordings to a map, then over pixels (S5).
    The frequency band given to that method for a calcium signal is not stated; readings (a) the
    code's default band, (b) the paper's filter band of 0.1 to 15 Hz. The Gini coefficient is taken on
    the ratio, not its logarithm, by Equation 3; the paper does not say which. Reproduced when the mean
    is within tolerance and the coefficient too; partially reproduced when only the mean is. The paper
    calls this analysis preliminary.
- id: figs8-anesthetic-ei-balance
  statement: Low-dose isoflurane and ketamine and high-dose ketamine largely keep the global
    excitation-inhibition ratio, high-dose isoflurane lowers it strongly (0.28(4)), and awake-like
    recordings have values nearly identical to quiet wakefulness.
  source: Supplementary Information, S5, paragraph 2; Figure S8
  quote: In high doses, ketamine preserves global EI balance but the ... of EI is extremely heterogeneous,
    while ... has an extremely low global EI. We also observe the awake-like recordings have a global EI
    nearly identical to QW
  depends_on:
  - figs8-qw-ei-balance
  - surgical-two-dynamical-modes
  expected:
  - quantity: mean EI, isoflurane 1%
    value: 0.8
    tolerance: 0.1
  - quantity: mean EI, ketamine 10 mg/kg
    value: 0.8
    tolerance: 0.1
  - quantity: mean EI, pentobarbital 12.5 mg/kg
    value: 0.78
    tolerance: 0.07
  - quantity: mean EI, isoflurane 2%
    value: 0.28
    tolerance: 0.04
  - quantity: mean EI, ketamine 100 mg/kg
    value: 0.8
    tolerance: 0.2
  - quantity: mean EI, pentobarbital 80 mg/kg
    value: 0.9
    tolerance: 0.1
  - quantity: mean EI, awake-like isoflurane 2%
    value: 0.9
    tolerance: 0.1
  - quantity: mean EI, awake-like ketamine 100 mg/kg
    value: 0.90
    tolerance: 0.03
  criterion: As in figs8-qw-ei-balance, per condition, awake-like recordings apart (M8). Values and their
    SDs over pixels are printed in Figure S8. Reproduced when isoflurane 2% has the lowest mean of all
    conditions and at least seven of the eight means are within tolerance; partially reproduced when
    isoflurane 2% is lowest and at least four are.
- id: figs9-early-late-stable
  statement: In surgical-plane isoflurane and ketamine recordings of twice the usual length, avalanche
    statistics of the first and second halves agree with those of the main recordings.
  source: Supplementary Information, S6; Figure S9
  quote: We find that avalanche statistics between the early and late epochs are consistent with those
    reported in Fig. 3
  depends_on:
  - fig3c-ketamine-characteristic-size
  - fig3c-isoflurane-fewer-large
  criterion: Needs the double-length recordings, which the paper did not use elsewhere. Each is cut in half
    and avalanches found as in M1. The paper compares by eye. Reproduced when both halves show the
    pattern of Figure 3c for their drug (the large-size peak for ketamine, fewer large avalanches for
    isoflurane), judged as in the two claims this depends on. The KS distance (M5) between halves and
    of each half from QW is reported.
- id: figs10-point-process
  statement: Avalanches from a point-processed signal, using only upward threshold crossings, follow the
    same size distributions as in the main analysis, with a different cutoff.
  source: Supplementary Information, S7, paragraph 1; Figure S10
  quote: generated from point-processed signals follow the same distribution as those in the main text,
    albeit with a different cutoff
  criterion: As in M1, but a pixel is active only in the frame where it first crosses the threshold from
    below, r = 8 pixels and 1 SD (S7). No measure of sameness is given. Readings; (a) the QW exponent of
    the point-processed sizes (M2, concatenated) agrees within the summed errors with that of the main
    analysis, (b) the densities, in bins of factor 1.2, agree within the QW fitting domain below the
    point-processed cutoff, by eye as in Figure S10. Reproduced when (a) and (b) hold for QW and (b)
    for the drug conditions, and the largest point-processed sizes are smaller; partially reproduced
    when they hold for QW alone.
- id: figs11-nearest-neighbour
  statement: Clustering only adjacent pixels gives a power law in quiet wakefulness with an exponent of
    1.20(4), or 1.41(6) when the signal is also point-processed, values the paper calls similar to the
    main analysis.
  source: Supplementary Information, S7, paragraph 1; Figure S11a
  quote: Fig. S11 shows this approach with both the non-point-processed and point-processed method, and we
    observe similar critical exponents
  depends_on:
  - fig1d-qw-size-exponent
  expected:
  - quantity: tau, QW, nearest neighbours, not point-processed
    value: 1.20
    tolerance: 0.04
  - quantity: tau, QW, nearest neighbours, point-processed
    value: 1.41
    tolerance: 0.06
  criterion: As in M1 with only adjacent pixels as neighbours, and M2 on sizes concatenated over the QW
    recordings, as Figure S11 plots; the mean of per-recording exponents is the second reading. Adjacent
    is not defined; readings (a) four neighbours, (b) eight. The expected values are printed in the
    legend of Figure S11a. Reproduced when both exponents are within tolerance under one combination;
    partially reproduced when one is.
- id: figs12d-deconvolved-sizes
  statement: In quiet wakefulness, avalanches of calcium transients taken from the deconvolved signal have
    nearly the same size distribution, and a statistically indistinguishable decay exponent, as those of
    the original signal.
  source: Supplementary Information, S7, paragraph 2; Figure S12d
  quote: the decay exponent (which is the relevant aspect for criticality) is statistically
    indistinguishable between the two cases
  depends_on:
  - fig1d-qw-size-exponent
  criterion: >-
    A claim of absence. The deconvolution code of Pnevmatikakis et al. 2016 (supplement reference 15) with
    default parameters, on a single hemisphere of the QW recordings; transients are taken from the
    deconvolved signal, and avalanches then found as in M1 (S7). Open; which hemisphere (S9 excludes the
    right one, so the left is the first reading, the right the second). Open; how transients are taken
    from the deconvolved signal, readings (a) every frame with a nonzero inferred spike, as the triangles
    of Figure S12a mark onsets, (b) frames where the inferred spike signal exceeds the pixel's mean by
    1 SD, "in the same manner as in the main manuscript". Open; the test, which is not named, and no
    exponent is printed. Readings; (a) the two exponents (M2, concatenated sizes) agree within their
    bootstrap errors (Methods, half of the recordings drawn with replacement), (b) the rank-sum test of
    M6 on per-recording exponents gives p of 0.05 or more. Judged on (a), the paper's way of giving errors
    on concatenated exponents, with (b) as a variant. Where the original signal is not available, the
    comparison is with the paper's QW values, 1.14(4) concatenated (Table SI) and 1.2(1) per recording
    (Table 1), which is an assumption. Both exponents and the KS distance between the size
    distributions are reported.
- id: figs12e-deconvolved-durations
  statement: In quiet wakefulness, durations of avalanches from the deconvolved signal follow a similar
    distribution to the original once each is divided by its mean, and their mean is shifted.
  source: Supplementary Information, S7, paragraph 2; Figure S12e
  quote: Avalanche durations also follow similar statistics as the original (Fig. S12e), albeit with a shift
    in the mean due to the calcium decay
  depends_on:
  - figs12d-deconvolved-sizes
  criterion: Avalanches and readings as in figs12d-deconvolved-sizes; durations concatenated over QW
    recordings and divided by their mean (Figure S12e legend). No measure is given. The exponent of the
    durations (M3) is the paper's own measure of their statistics; reproduced when the two agree within
    their bootstrap errors and the two mean durations differ. S1 says that no meaningful fitting region
    was found for concatenated durations, so the mean per-recording exponent, against 1.7(2) in Table
    1, is the second reading. The direction of the shift is not stated; it is reported.
- id: figs13a-box-scaling-qw
  statement: In quiet wakefulness the first zero crossing of the connected correlation function grows
    linearly with the size of the window, with a slope of 0.41(3), up to about 100 pixels.
  source: Supplementary Information, S9, paragraph 1; Figure S13a
  quote: We do indeed observe linear scaling up to a window length close to 100 pixels (Fig. S13(a)), which
    is consistent with our system size
  expected:
    quantity: slope of characteristic length against window length, QW
    value: 0.41
    tolerance: 0.03
  criterion: Connected correlation function (correlation of fluctuations about the window's instantaneous
    mean, Martin et al. 2021, supplement reference 16) in square windows inside one hemisphere, masked
    pixels left out, its first zero crossing against window length, averaged over QW recordings, then a
    straight-line fit. The slope is printed in Figure S13a. S9 describes a box of around 200 x 100
    pixels, which is one hemisphere on the 256 x 256 grid, not on the 128 x 128 grid of the README, so
    the 256 grid is the first reading and the 128 grid the second (the slope has no unit). Placement of
    the windows and the fit's range are not given; windows of about 10 to 100 pixels are read off the
    figure. Reproduced when the slope is within tolerance.
- id: figs13b-box-scaling-conditions
  statement: The scaling of correlation length with window size does not differ between quiet wakefulness
    and any anesthetic condition, so it does not separate critical from other states here.
  source: Supplementary Information, S9, paragraph 2; Figure S13b
  quote: we find similar results for all conditions, i.e., there are neither significant differences between
    QW and the different drug conditions nor deviations
  depends_on:
  - figs13a-box-scaling-qw
  - surgical-two-dynamical-modes
  criterion: A claim of absence; no test is named. Slopes as in figs13a-box-scaling-qw per condition,
    high-dose conditions without awake-like recordings (Figure S13b legend). Judged on the figure's
    display, slopes with error bars; reproduced when the error bar (SD over recordings) of every
    condition overlaps that of QW, not reproduced when any does not. What the error bars are is not
    said; the SD over recordings follows Table 1. The rank-sum test of M6 is shown as a variant.
- id: pentobarbital-dose-independent
  statement: Pentobarbital gives similar partial correlation functions, avalanche distributions and
    initiation maps at 12.5 and 80 mg/kg, unlike isoflurane and ketamine, whose effects depend on dose.
  source: Discussion, paragraph 7
  quote: both pentobarbital 12.5 and 80 mg/kg produced similar PCFs, avalanche distributions, and spatial
    initiation maps, where the latter are similar to QW. The fact that both high and low doses resulted in
    similar avalanche statistics is very different from what is observed in ketamine and isoflurane
  depends_on:
  - fig2d-lowdose-ks-distance
  - fig3d-surgical-ks-distance
  - pentobarbital-high-dose-exponents
  criterion: The paper names no test between doses. Judged with its own measure, the KS distance from QW
    (M5), and the test it applies between groups (M6, one comparison of low against high dose per drug,
    Holm-corrected over the three drugs). Reproduced when the doses do not differ for pentobarbital and
    do for isoflurane and ketamine (predominant recordings, M8). Partially reproduced when
    pentobarbital does not differ and only one of the others does. The PCFs and maps of the two
    pentobarbital doses are shown side by side.
EOF
python tools/claims_check.py claims/curic-2024.yaml paper/10.1038-s41467-024-51399-2.txt; grep -n "—\|rather" claims/curic-2024.yaml
python - <<E
import yaml
c=yaml.safe_load(open("claims/curic-2024.yaml"))["claims"];ids=[x["id"] for x in c]
print(len(c),sum("quote" in x for x in c),sum("statistics" in x for x in c),sum("criterion" in x for x in c),sum("expected" in x for x in c),len(set(ids)))
print([ (x["id"],d) for x in c for d in x.get("depends_on",[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p="claims/curic-2024.yaml"; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""pixels (Fig. S13(a)), which
    is consistent with our system size
""","""pixels (Fig. S13(a))
""")
r("""  quote: In high doses, ketamine preserves global EI balance but the ... of EI is extremely heterogeneous,
    while ... has an extremely low global EI. We also observe the awake-like recordings have a global EI
    nearly identical to QW
""","""  quote: both low-dose isoflurane and ketamine largely preserve EI globally ... In high doses, ketamine
    preserves global EI balance ... has an extremely low global EI. We also observe the awake-like
    recordings have a global EI nearly identical to QW
""")
r("source: Discussion, paragraph 7","source: Discussion, paragraph 8")
r("S1, paragraphs 2 and 3; Table SI","S1, paragraph 2; Table SI")
open(p,"w").write(s)
E
python tools/claims_check.py claims/curic-2024.yaml paper/10.1038-s41467-024-51399-2.txt; ls -la scripts | head -3; git status --short claims papers paper
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/curic-2024.yaml` is written with 50 claims, and the checker reports 0 problems. I did not commit it or look at the dataset's files.

## Text read
- **Paper:** the version of record (Europe PMC JATS, PMC11327335), main text and Methods.
- **Supplement:** Supplementary Information S1 to S10. I opened its PDF for values printed inside figures.
- **Code:** `davorcuricGit/anestheticsAnalysis` at `127ec91`, a one-recording demonstration. It has no code for the partial correlation, KS distances, group tests, AIC, heart rate, E/I balance or deconvolution.

## Counts

| Item | Claims |
|---|---|
| Total | 50 |
| With a quote | 49 (the log-normal comparison is `inferred` from Table 1) |
| With statistics | 3 (5 p-values) |
| With expected values | 23 |
| With a criterion | 50 |

## Main risk for the author
The archive describes this dataset as deconvolved calcium data. The paper's main results use the signal without deconvolution. It deconvolved only one hemisphere of the quiet wakefulness (QW) recordings (S7, Figure S12). Testing any other claim on deconvolved data rests on an assumption, and the file says so.

## Details left open, with the readings named
- **Fit domain:** "largest" is by Smax/Smin ratio or by number of avalanches. The KS p-value is Monte Carlo or analytic.
- **Threshold:** the mean and SD are taken with or without the zeroed movement frames.
- **Scaling relation:**
  - The error formula is the code's or Equation S2 as printed. S2 is the error of the inverse ratio, and only the code's formula fits the value in Figure S2b.
  - The error of the fitted gamma and the meaning of "within k sigma" also have two readings each.
- **KS distance:** the "common domain" is the samples' overlap or the QW fitting domain.
- **Holm correction:** the family is three or six comparisons.
- **Pentobarbital test (p = 0.004):** 80 mg/kg alone or both doses pooled.
- **Awake-like recordings:** classified by supplied labels or by the paper's visual rule; it gives no numerical one.
- **Initiation maps:** weighted by initiating points or by avalanches.
- **Deconvolution:** the hemisphere, how transients are extracted and the test used are all open.
- **Claims of similarity or absence:** several name no test. Their criteria use the paper's own measures, and any added threshold is marked as an assumption.

## Inconsistencies recorded
- The QW avalanche rate (13/s) does not fit the stated total per recording (7 × 10²).
- The 10/12 scaling count is given at one sigma in the text and two sigma in Table 1.
- The awake-like ketamine exponent has two different errors, 1.05(5) and 1.05(2).
- The Methods give a 256 × 256 grid and the README 128 × 128.
- The code computes pixel distances on the wrong grid size. When avalanches merge, it also does not take the earliest start time. Both are named as variants.

## Missing from the paper as supplied
- **Main-text figures:** no PDF or images, so the Figure 4 Gini values other than QW and the Figure 5 heart rates are not used as expected values.
- **Source Data files:** not supplied.
- **Avalanche data:** the cited DOI opens the code deposit. The README points to 10.5281/zenodo.12725849, whose description matches.

None of these stopped a claim from being written.

## End of run

25 turns, 6 minutes, $2.14 at API prices, result: success.
