# taylor-2026 · claims · run 53307552112

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt; cat tools/claims_check.py
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
sed -n 1,198p docs/protocol.md; ls -la paper; cat schemas/claims.schema.json
```

**Agent calls Bash**

```bash
sed -n 1,190p paper/10.1162-nol.a.248.txt
```

```
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 536 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 191,376p paper/10.1162-nol.a.248.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,190p paper/10.1162-nol.a.248.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext; pdftotext -layout paper/*.pdf - | head -400
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 30 "https://api.osf.io/v2/nodes/nujm3/?format=json" | head -c 3000; echo; curl -sS -m 30 "https://api.osf.io/v2/nodes/nujm3/children/" | head -c 3000; echo; curl -sS -m 30 "https://api.osf.io/v2/nodes/nujm3/files/osfstorage/?page[size]=100" -g | python3 -c "
import json,sys
for d in json.load(sys.stdin)['data']: print(d['attributes']['kind'],d['attributes']['materialized_path'],d['attributes'].get('size'),d['links'].get('download'),d['relationships'].get('files',{}).get('links',{}).get('related',{}).get('href'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 24,110p paper/10.1162-nol.a.248.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 111,190p paper/10.1162-nol.a.248.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1162-nol.a.248.supp-nol-07-248-s001.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
def ls(u,d=0):
    while u:
        r=json.load(urllib.request.urlopen(u,timeout=30))
        for x in r['data']:
            a=x['attributes']; print(a['kind'],a['materialized_path'],a.get('size'),x['links'].get('download'),a.get('date_modified'))
            if a['kind']=='folder': ls(x['relationships']['files']['links']['related']['href'],d+1)
        u=r['links'].get('next')
ls("https://api.osf.io/v2/nodes/nujm3/files/osfstorage/")
E
python3 -I $TMPDIR/ls.py; curl -sSL -m 30 https://osf.io/download/f5eu9/
```

Result: the fetched text is not kept.

**Agent**

The paper text and supplement are complete. I'm reading the OSF analysis script and the pipeline diagram next, but not the behavioural data files.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf; cd $TMPDIR/osf; for i in "eg6ua main.Rmd" "mb3fe prov.png" "f5eu9 readme.txt"; do set -- $i; curl -sSL --retry 3 -m 90 -o $2 https://osf.io/download/$1/; done; ls -la; cat readme.txt; sha256sum *; echo $TMPDIR; grep -n '^#' main.Rmd
```

Result: the fetched text is not kept.

**Agent**

The `osf.io/download` links return a 500, so I'm trying OSF's direct file host.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat > $TMPDIR/meta.py <<'E'
import json,urllib.request
def g(u): return json.load(urllib.request.urlopen(u,timeout=20))
for name in ["/","BehaviouralDataAnalysis","NeuroimagingAnalysis"]:
    ids={"/":"","BehaviouralDataAnalysis":"65ccf78fb74cac00da837207/","NeuroimagingAnalysis":"67bddf0c157b85b574556fe3/"}
    for x in g("https://api.osf.io/v2/nodes/nujm3/files/osfstorage/"+ids[name])['data']:
        a=x['attributes']
        if a['name'].endswith(('.Rmd','.png','.txt')): print(a['name'],a['path'],a['extra']['hashes'].get('sha256'),a.get('current_version'))
E
python3 -I $TMPDIR/meta.py | tee $TMPDIR/meta.txt
while read n p h v; do curl -sSL -m 40 -o "$n" "https://files.osf.io/v1/resources/nujm3/providers/osfstorage$p" & done < $TMPDIR/meta.txt; wait
ls -la; sha256sum *; head -c 1100 readme_NOL_OSF.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; curl -sSv -m 30 "https://files.osf.io/v1/resources/nujm3/providers/osfstorage/69610e611b14a639a7eb0380" 2>&1 | grep -iE '^(<|\*.*(err|refus)|curl)|http' | cut -c1-400; echo ----; curl -sSIL -m 30 https://osf.io/download/eg6ua/ | cut -c1-300; echo ----; curl -sSIL -m 30 https://osf.io/eg6ua/download | cut -c1-300
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -liE 'SPM12' claims/*.yaml | head -8; grep -lE 'OPENNEURO|openneuro' claims/*.yaml | wc -l; cat papers/datasets/taylor-2026.yaml; f=$(grep -liE 'MarsBaR' claims/*.yaml | head -1); echo $f; head -90 $f
```

```
claims/bezmaternykh-2021.yaml
claims/decramer-2019.yaml
claims/feng-2021.yaml
claims/hermes-2022.yaml
claims/kobayashi-2022.yaml
claims/maffei-2020.yaml
claims/martinez-saito-2019.yaml
claims/mazor-2020.yaml
67
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1162/nol.a.248
title: The Nature of a Writing System Shapes the Cognitive and Neural Mechanisms for Reading Acquisition
datasets:
- archive: openneuro
  id: ds006021
  relation: primary
claims/aminoff-2015.yaml
# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; for k in 1 2 3; do curl -sSL -m 15 -o main.Rmd -w '%{http_code}\n' https://osf.io/download/eg6ua/; sleep 4; done; curl -sS -m 20 "https://api.openneuro.org/crn/graphql" -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds006021\"){latestSnapshot{tag description{Name} readme}}}"}' | head -c 3500
```

Result: the fetched text is not kept.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; for k in 1 2 3 4; do curl -sSL -m 15 -o main.Rmd -w '%{http_code} ' https://osf.io/download/eg6ua/; curl -sS -m 15 -o main2.Rmd -w '%{http_code}\n' "https://files.osf.io/v1/resources/nujm3/providers/osfstorage/69610e7c1a0f1adf676b9ae2?direct="; sleep 8; done; python3 -c "
from math import *
import importlib.util as u
print(u.find_spec('scipy'))
if u.find_spec('scipy'):
  from scipy.stats import t
  for x in (12.46,4.75,3.66,2.83,3.82): print(x,t.sf(x,23),2*t.sf(x,23),4*t.sf(x,23),8*t.sf(x,23))"
```

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://osf.io/download/eg6ua/",
 "prompt": "Return verbatim the R code for: d-prime computation, RT outlier removal, filtering of runs or participants, day centering, and every glmer/lmer call."
}
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -I -c "
from math import *
def sf(x,v,n=40000,hi=80):
  c=gamma((v+1)/2)/sqrt(v*pi)/gamma(v/2); h=(hi-x)/n
  f=lambda t:c*(1+t*t/v)**(-(v+1)/2)
  return h/3*sum((1 if i in(0,n) else 4 if i%2 else 2)*f(x+i*h) for i in range(n+1))
for x in (12.46,4.75,3.66,2.83,3.82):
  p=sf(x,23); print(x,'one',p,'two',2*p,'bonf one',4*p,'bonf two',8*p)
print(log(1747/1326),log(1190/1136))"
```

```
12.46 one 5.19722645599951e-12 two 1.039445291199902e-11 bonf one 2.078890582399804e-11 bonf two 4.157781164799608e-11
4.75 one 4.3403750460870094e-05 two 8.680750092174019e-05 bonf one 0.00017361500184348038 bonf two 0.00034723000368696075
3.66 one 0.0006516846755915345 two 0.001303369351183069 bonf one 0.002606738702366138 bonf two 0.005213477404732276
2.83 one 0.004745761408663353 two 0.009491522817326707 bonf one 0.018983045634653414 bonf two 0.03796609126930683
3.82 one 0.0004393494895575518 two 0.0008786989791151036 bonf one 0.0017573979582302072 bonf two 0.0035147959164604143
0.2757331393882487 0.04643998682447851
```

**Agent**

OSF still returns a 500 on every route, so the linked code can't be read. I'll write the file from the paper and supplement, and list what the code might have settled as open.

**Agent calls Bash**

```bash
cat > claims/taylor-2026.yaml <<'E'
# Claims for Taylor, Jowett, Auer, Hsieh, Lingnau & Rastle (2026), "The Nature of a Writing System
# Shapes the Cognitive and Neural Mechanisms for Reading Acquisition", Neurobiology of Language,
# doi:10.1162/nol.a.248, on OpenNeuro dataset ds006021.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC13200069, JATS XML flattened to text), with
# the main text, Methods, figure legends and Table 1, and the supplement (PDF, 12 pages: Supplemental
# Figures 1 and 2, Supplemental Tables 1 to 4). Not supplied: the images of Figures 1 to 4. The
# findings they show are stated in the Results, from which the claims are written.
# Code: the paper links OSF project nujm3 (https://osf.io/nujm3/overview). Its file list was read on
# 2027-01-02. The files could not be downloaded that day, as OSF's file server answered HTTP 500 to
# every request, so NO CODE WAS READ. The files that could settle details left open below are
#   /BehaviouralDataAnalysis/BehAnalysis_combined_Jan2026_JT.Rmd (version 1, modified 2026-01-09,
#     sha256 24d463ef67f5b4e97f1178977b5ef02ca50f65af65e3a0a0fe62000258e875fa)
#   /BehaviouralDataAnalysis/SupplementalTrainingTaskanalyses.Rmd (version 1, modified 2026-01-09,
#     sha256 3bcc5f585c07d31a542ad88ef90f5f17ba6b7b8a2b1c688412243a0fd6794a4f)
#   /NeuroimagingAnalysis/aap_prov.png, a picture of the imaging pipeline (version 1, modified
#     2025-03-14, sha256 0dff07e6c988aa95eeb6c34401419eb34eef14401bfa8157280d05cce93cc079).
# By protocol, where the code settles a detail named as open here, the code is followed. No script of
# the imaging analysis is listed on OSF.
# Seen of the data: nothing. No file of the dataset or of the OSF behavioural data was opened.
#
# Data the paper used (Methods).
# - 24 right-handed monolingual English speakers (16 female, 19 to 35 years), within-subject design. Each
#   learned 24 pseudowords in an Alphabetic system (one symbol per phoneme) and 24 in a Logographic
#   system (arbitrary symbols). Korean Hangul and Phoenician symbols and the two pseudoword sets
#   were counterbalanced over the systems, so a file's symbol set does not itself give the system.
# - Behaviour outside the scanner. Training on Days 1 to 9, tests on Day 10. Picture naming on Days 1
#   (three blocks of 24 trials per set), 3, 5, 7 and 9 (one block). Reading aloud on Days 2 to 9 and
#   reading comprehension on Days 3 to 9 (three blocks per set). Trial variables: participant,
#   script, day, item meaning, accuracy, response time (RT).
# - fMRI on Days 11 and 13, two visual semantic go/no-go runs per day (four in all), alternating with
#   auditory runs that the paper does not report. A visual run has 12 blocks of 16 trials, the two
#   systems in alternating blocks, each block opened by a semantic category cue and closed by 12 s of
#   rest (after every third block, a feedback screen). A trial is a 2,500 ms word and a 500 ms
#   fixation cross. Participants press for words of the cued category within 3 s.
# - 3T Siemens Trio, TR 2,000 ms, TE 30 ms, 32 slices, 3 mm in-plane, 382 images per visual run, and a 1
#   mm T1-weighted image. The auditory runs have TR 3,000 ms and 258 images. The printed interslice
#   gap "75 mm (25%)" must be 0.75 mm, as 25% of 3 mm.
# - The raw imaging data are on OpenNeuro (doi:10.18112/openneuro.ds006021.v1.0.1). The behavioural data
#   and the region of interest masks are on OSF (nujm3).
#
# Shared methods, cited in the criteria by letter.
# M1 Preprocessing (Methods, Pre-processing pipeline). aa 5.0.0 with SPM12. First six volumes removed;
#    rigid-body realignment to the middle image; slice timing to the middle slice; coregistration to
#    the structural image; DARTEL normalisation to MNI; 3 mm voxels; 5 mm FWHM smoothing; a grey
#    matter mask per participant at probability above 0.1.
# M2 Exclusions (Methods, Data exclusions). Three runs from two participants with scan-to-scan movement
#    above 2 mm; one block of one run of one participant who fell asleep, modelled by its own
#    covariate that is not convolved.
# M3 First level (Methods, First and second level analyses). SPM12 general linear model, one box-car
#    regressor per writing system per run convolved with the canonical HRF; the category targets at
#    block starts as a convolved regressor of no interest; motion correction parameters as covariates;
#    rest as implicit baseline; 128 s high-pass filter.
# M4 Contrasts (same section). Alphabetic > baseline, logographic > baseline, alphabetic > logographic,
#    logographic > alphabetic.
# M5 Group level (same section). One-sample t-tests over participants; voxels outside MNI space removed;
#    voxel-wise p < .001 uncorrected with cluster-extent FWE p < .05. The supplement's tables of the
#    direct contrasts list clusters of more than 10 voxels at p < .001 uncorrected, with their cluster p.
# M6 Region labels (Supplemental Table 1, note). Automated anatomical labelling template of Rolls et al.
#    (2015), as implemented in bspmview.
# M7 ROIs (same section; Table 1). MarsBaR, the contrast of alphabetic versus logographic items in four
#    left hemisphere ROIs, the full extent of clusters in the meta-analysis of Taylor et al. (2013).
#    The masks are on OSF under /NeuroimagingAnalysis/ROIs/ as nonwords_words_clust1_IFG.nii,
#    nonwords_words_clust6_IPC.nii, words_nonwords_clust2_aFG.nii and words_nonwords_clust5_MTG.nii.
# M8 Mixed models (Methods, Behavioural Data Analyses). R, lme4 and lmerTest. Training accuracy
#    glmer(Acc ~ Script * cDay + (1|Subject) + (1|Sem), binomial); training RT lmer(logRT ~ the same);
#    test models with Script alone. Script is coded alphabetic 0.5, logographic -0.5, so a positive
#    b means a larger value for the alphabetic system. Day is mean-centred. RT is log transformed and
#    from correct responses only. All trials enter the accuracy models.
# M9 Outliers (same section). None removed from training data. Removed from test RTs: picture naming
#    above 3,999 ms, reading aloud above 6,999 ms, reading comprehension above 7,999 ms, in-scanner
#    semantic go/no-go below 500 ms (and there only correct Go trials).
#
# Details the paper leaves open, with the readings its text allows. The notebook runs each reading that
# can change an outcome.
# O1 Box-car duration. "Box-car functions representing events associated with each writing system".
#    Readings: (a) one box-car per trial for the 2.5 s the word is shown; (b) one box-car per block,
#    the 16 trials of 3 s. The duration given to the category target is not stated either; its
#    displayed duration is the standard choice.
# O2 Which runs were excluded is not stated, nor whether rotation counts as movement. The rule in M2 is
#    applied to the realignment parameters. Readings: (a) any translation axis changes by more than 2
#    mm between scans; (b) the Euclidean length of the translation does. The reading that gives
#    three runs in two participants is the paper's. The participant who slept is not named; if the
#    dataset does not say, the block stays in and that is a deviation.
# O3 Combining runs when some are missing. Readings: (a) contrast weights averaged over a participant's
#    runs; (b) weights summed over runs, so that participants with fewer runs weigh less. This also sets
#    the scale of the contrast estimates in Table 1, which are therefore not in `expected`.
# O4 Motion covariates. "Motion correction parameters estimated during the spatial realignment" is read
#    as the six realignment parameters. No expansion is mentioned.
# O5 Serial correlation model, and the use of the grey matter masks at first and group level, are not
#    stated. SPM12's default AR(1) model is the standard choice. Masks, readings: (a) each
#    participant's mask limits that participant's model and the group test covers voxels present in all;
#    (b) the masks are not applied to the group test, which uses SPM's implicit mask.
# O6 ROI value. Readings: (a) the mean over the ROI of each participant's contrast image, tested over
#    participants; (b) the model refitted by MarsBaR to the ROI's mean time course, and the resulting
#    contrast tested over participants. The mean is MarsBaR's default summary; none is named.
# O7 ROI p-values. The note to Table 1 calls them Bonferroni corrected for four comparisons. With 24
#    participants (23 degrees of freedom) the printed t of -2.83 gives one-sided p = .0047 uncorrected
#    and .019 corrected, and -3.66 gives .0007 and .0026, so the printed .005 and < .001 are the
#    uncorrected one-sided values. The corrected test is the one the paper names, and it is the one
#    judged; the four printed t values pass it, one-sided or two-sided.
# O8 d-prime. Not stated: the correction for hit or false alarm rates of 1 or 0, and whether rates are
#    pooled over runs. Readings: (a) rates pooled over a participant's runs; (b) d-prime per run,
#    averaged. Each with (i) the log-linear correction, or (ii) rates of 0 and 1 replaced by 1/(2N)
#    and 1 - 1/(2N). These are the two standard corrections, and naming them is not a statement of
#    the paper.
# O9 Whether the in-scanner behaviour leaves out the runs and the block excluded for imaging. Readings:
#    (a) all runs; (b) the runs in the imaging analysis only. "Following pre-processing, three runs
#    ... were excluded from analyses" allows both.
# O10 Mean-centring of Day. Readings: (a) the mean over trials; (b) the mean over the days of the task.
#    They differ for picture naming, whose Day 1 has three blocks. Only the main effect of Script
#    and its interaction-free terms depend on it. The unit is taken as one calendar day.
# O11 Reported condition means. Readings: (a) the mean over participants of each participant's mean, as
#    the figure legends say; (b) the mean over all trials.
# O12 Test of the mixed models. lmerTest's default (Satterthwaite) for RT, Wald Z for accuracy as
#    reported. The optimiser is not stated and is a standard choice.
#
# Inconsistencies in the paper, kept as printed.
# - Three sentences say that accuracy improved more slowly for the logographic system in reading aloud
#   (b = -0.34) and reading comprehension (b = -0.11). With the coding in M8 a negative interaction
#   in accuracy means a steeper logit slope for the logographic system. The RT interaction in reading
#   aloud (b = -0.02) agrees with the words. See reading-aloud-training-interaction and
#   comprehension-training-interaction.
# - The Results report greater activity for the alphabetic system in bilateral parietal gyri. The
#   labelled peaks of Supplemental Table 3 in the significant clusters are all left parietal; the one
#   right parietal peak (24, -51, 54; 19 voxels) has cluster p = .489. The table lists only the top 20
#   peaks of a cluster, so it does not exclude right parietal voxels in them.
#
# How region claims are judged. A region counts as found when a cluster that passes M5 in the stated
# contrast has at least one voxel with the region's label (M6). The paper gives no rule for naming
# regions, so this one is a choice made here, before any analysis. The distance from each printed peak to
# the nearest suprathreshold voxel is shown.
schema_version: 2
paper: doi:10.1162/nol.a.248
claims:
- id: both-systems-reading-network
  statement: Relative to rest, the alphabetic and the logographic system both activate bilateral
    occipitotemporal and parietal cortices, left inferior frontal and precentral gyri, and bilateral
    supplementary motor areas.
  source: Results, Reading both writing systems engages dorsal and ventral reading pathways, paragraph 1;
    Figure 3A; Supplemental Tables 1 and 2
  quote: Relative to the implicit resting baseline, alphabetic and logographic systems both activated
    bilateral occipitotemporal and parietal cortices, left inferior frontal and precentral gyri, and
    bilateral supplementary motor areas
  statistics:
  - about: alphabetic > baseline, all six clusters of Supplemental Table 1
    test: group one-sample t-test, cluster extent
    statistic: peak t = 20.329, 15.119, 12.272, 11.994, 8.418 and 6.205
    p: 0.001
    p_relation: "<"
    corrected: FWE, cluster extent
    n: 24 participants
  - about: logographic > baseline, the clusters of Supplemental Table 2 with the occipital, parietal,
      precentral and supplementary motor peaks
    test: group one-sample t-test, cluster extent
    statistic: peak t = 22.894, 17.060, 8.955, 8.392 and 8.225
    p: 0.001
    p_relation: "<"
    corrected: FWE, cluster extent
    n: 24 participants
  criterion: Methods M1 to M6. The regions are occipitotemporal cortex (occipital, fusiform or inferior
    temporal labels), parietal cortex (superior or inferior parietal labels) and supplementary motor
    area, each left and right, and left inferior frontal and left precentral gyrus. Reproduced when all
    eight are found in both contrasts with baseline at voxel p < .001 and cluster FWE p < .05. Partially
    reproduced when at least six are found in both. The readings are those of O1, O2, O3 and O5. The
    overlap of the two maps (Figure 3A, pink) is shown.
- id: alphabetic-greater-dorsal-clusters
  statement: Activity is greater for the alphabetic than the logographic system in bilateral inferior and
    superior parietal gyri extending to supramarginal gyrus, left inferior frontal and precentral gyri,
    left posterior occipitotemporal cortex, and the cerebellum.
  source: Results, Alphabetic and logographic systems preferentially engage dorsal versus ventral reading
    pathways, paragraph 1; Figure 3B; Supplemental Table 3
  quote: Activity was greater for the alphabetic than the logographic system in bilateral inferior and
    superior parietal gyri extending to supramarginal gyrus, left inferior frontal and precentral gyri,
    left posterior occipitotemporal cortex, and the cerebellum.
  statistics:
  - about: cluster with cerebellar and left parietal peaks, 1903 voxels
    test: group one-sample t-test, cluster extent
    statistic: peak t = 12.349 at 30, -63, -24
    p: 0.001
    p_relation: "<"
    corrected: FWE, cluster extent
    n: 24 participants
  - about: cluster with left inferior frontal and precentral peaks, 3886 voxels
    test: group one-sample t-test, cluster extent
    statistic: peak t = 11.110 at -48, 9, 21
    p: 0.001
    p_relation: "<"
    corrected: FWE, cluster extent
    n: 24 participants
  criterion: Methods M1 to M6, contrast alphabetic > logographic, voxel p < .001 and cluster FWE p < .05.
    The regions are inferior parietal, superior parietal and supramarginal gyrus, left inferior frontal
    gyrus, left precentral gyrus, left posterior occipitotemporal cortex (left inferior temporal,
    fusiform or inferior occipital labels) and cerebellum. "Bilateral" can be read as (a) both
    hemispheres for the inferior and the superior parietal gyrus, or (b) for the parietal cortex as a
    whole, at least one of these labels in each hemisphere. Reproduced when every region is found in the
    left hemisphere (the cerebellum in either) and the right parietal cortex is found under one of these
    readings. Partially reproduced when left inferior parietal and left inferior frontal gyrus are
    found and another region, or the right parietal cortex, is not. The readings of O1, O2, O3 and O5
    also apply.
- id: alphabetic-greater-vwfa
  statement: A cluster in left posterior occipitotemporal cortex, overlapping with the visual word form
    area, is more active for the alphabetic than the logographic system.
  source: Discussion, paragraph 4; Supplemental Table 3 (Temporal_Inf_L, 53 voxels)
  quote: A cluster in left posterior occipitotemporal cortex, overlapping with the canonical visual word
    form area (VWFA), was more active for the alphabetic than the logographic system.
  statistics:
  - test: group one-sample t-test, cluster extent
    statistic: peak t = 4.570 at -48, -57, -15, 53 voxels, printed cluster p = .047
    p: 0.05
    p_relation: "<"
    corrected: FWE, cluster extent
    n: 24 participants
  criterion: Methods M1 to M6, contrast alphabetic > logographic. The paper gives no coordinates for the
    canonical area, so the place is that of its own cluster, whose peaks are -48, -57, -15; -48, -48, -15;
    and -42, -48, -6. Reproduced when a cluster with voxel p < .001 and cluster FWE p < .05 has a voxel
    within 8 mm of one of these peaks (the spacing of peaks in the supplement's tables). Partially
    reproduced when such a cluster passes voxel p < .001 and has more than 10 voxels but misses the FWE
    threshold. The readings of O1, O2, O3 and O5 apply.
- id: alphabetic-greater-cerebellum
  statement: Right and left cerebellum, mainly lobule 6, are more active for the alphabetic than the
    logographic system.
  source: Discussion, paragraph 4; Supplemental Table 3 (Cerebellum_6_R and Cerebellum_6_L)
  quote: Both right and left cerebellum (primarily lobule 6) were also more active for the alphabetic than
    the logographic script.
  statistics:
  - about: cluster that peaks in right lobule 6
    test: group one-sample t-test, cluster extent
    statistic: peak t = 12.349 at 30, -63, -24, 1903 voxels
    p: 0.001
    p_relation: "<"
    corrected: FWE, cluster extent
    n: 24 participants
  - about: cluster that peaks in left lobule 6
    test: group one-sample t-test, cluster extent
    statistic: peak t = 5.190 at -27, -60, -21, 119 voxels
    p: 0.001
    corrected: FWE, cluster extent
    n: 24 participants
  criterion: Methods M1 to M6, contrast alphabetic > logographic, voxel p < .001 and cluster FWE p < .05.
    Reproduced when both right and left cerebellar lobule 6 (labels Cerebellum_6_R and Cerebellum_6_L) are
    found. Partially reproduced when one is. The readings of O1, O2, O3 and O5 apply.
- id: logographic-greater-clusters
  statement: Activity is greater for the logographic than the alphabetic system in bilateral angular gyri
    extending to middle occipital and middle temporal gyrus, precuneus, left middle frontal gyrus, and
    right parahippocampal gyrus.
  source: Results, Alphabetic and logographic systems preferentially engage dorsal versus ventral reading
    pathways, paragraph 1; Figure 3B; Supplemental Table 4
  quote: In contrast, activity was greater for the logographic than the alphabetic system in bilateral
    angular gyri extending to middle occipital and middle temporal gyrus, precuneus, left middle frontal
    gyrus, and right parahippocampal gyrus.
  statistics:
  - about: left angular and middle occipital (444 voxels), right middle occipital (231), precuneus (310)
      and left middle frontal (138) clusters
    test: group one-sample t-test, cluster extent
    statistic: peak t = 9.206, 6.643, 6.205 and 5.813
    p: 0.001
    p_relation: "<"
    corrected: FWE, cluster extent
    n: 24 participants
  - about: right parahippocampal cluster
    test: group one-sample t-test, cluster extent
    statistic: peak t = 5.128 at 33, -39, -12, 60 voxels, printed cluster p = .030
    p: 0.05
    p_relation: "<"
    corrected: FWE, cluster extent
    n: 24 participants
  criterion: Methods M1 to M6, contrast logographic > alphabetic, voxel p < .001 and cluster FWE p < .05.
    The regions are left angular gyrus with left middle occipital gyrus, right angular gyrus with right
    middle occipital gyrus, precuneus, left middle frontal gyrus and right parahippocampal gyrus. For
    the right angular gyrus the supplement labels the peaks of its cluster (45, -72, 24) as middle
    occipital, so either label counts. Reproduced when all five are found. Partially reproduced when
    three or four are. Whether the clusters reach the middle temporal gyrus is shown. The readings of
    O1, O2, O3 and O5 apply.
- id: logographic-greater-left-ventral-uncorrected
  statement: At p < .001 uncorrected, a 30-voxel cluster in left anterior fusiform/parahippocampal gyrus
    and a 24-voxel cluster in left anterior middle temporal gyrus are more active for the logographic
    than the alphabetic system. Neither passes the cluster-corrected threshold.
  source: Results, Alphabetic and logographic systems preferentially engage dorsal versus ventral reading
    pathways, paragraph 1; Figure 3B; Supplemental Table 4
  quote: When the statistical threshold was lowered from the original p < .05 FWE cluster extent corrected
    to p < .001 uncorrected, a 30-voxel cluster in left anterior fusiform/parahippocampal gyrus and a
    24-voxel cluster in left anterior middle temporal gyrus also showed greater activity for the
    logographic than the alphabetic system
  statistics:
  - about: left anterior fusiform/parahippocampal gyrus
    test: group one-sample t-test, voxel-wise
    statistic: peak t = 6.217 at -30, -42, -9, 30 voxels, printed FWE cluster p = .228
    p: 0.001
    p_relation: "<"
    corrected: none
    n: 24 participants
  - about: left anterior middle temporal gyrus
    test: group one-sample t-test, voxel-wise
    statistic: peak t = 5.347 at -66, -24, -12, 24 voxels, printed FWE cluster p = .347
    p: 0.001
    p_relation: "<"
    corrected: none
    n: 24 participants
  criterion: Methods M1 to M6, contrast logographic > alphabetic at voxel p < .001 uncorrected, clusters of
    more than 10 voxels as in Supplemental Table 4. Reproduced when such a cluster has a voxel within 8
    mm of each printed peak (the spacing of peaks in the supplement's tables). Partially reproduced when
    one of the two is found. Cluster sizes and FWE cluster p-values are shown beside the printed ones
    and do not decide. The readings of O1, O2, O3 and O5 apply.
- id: angular-gyri-deactivated
  statement: The clusters in bilateral angular gyri that are more active for the logographic than the
    alphabetic system are deactivated relative to rest for both systems.
  source: Discussion, paragraph 4
  quote: Clusters in bilateral angular gyri were more active for the logographic than the alphabetic script
    but, similar to the ventral pathway regions, were deactivated relative to rest for both writing
    systems.
  criterion: Methods M1 to M5. The clusters are those of logographic > alphabetic at cluster FWE p < .05
    that hold the printed peaks -42, -72, 33 and 45, -72, 24, or the nearest such clusters. The mean
    contrast estimate against baseline over each cluster is taken per participant and system. The
    paper reports no test of the deactivation. Readings are (a) the group mean is below zero; (b) it is
    below zero by a one-sample t-test over participants at p < .05. Reproduced when all four values (two
    clusters, two systems) are below zero under (a), with (b) shown. Partially reproduced when both
    systems are below zero in one cluster only. The readings of O1, O2, O3 and O5 apply.
  depends_on:
  - logographic-greater-clusters
- id: roi-inferior-frontal
  statement: The left inferior frontal/precentral ROI of the dorsal pathway is more active for the
    alphabetic than the logographic system.
  source: Table 1, row 1; Figure 3C; Results, Alphabetic and logographic systems preferentially engage dorsal
    versus ventral reading pathways, paragraph 2
  quote: Inferior frontal gyrus and inferior parietal gyrus ROIs showed greater activity for the alphabetic
    than the logographic system.
  statistics:
  - test: MarsBaR ROI contrast, alphabetic versus logographic
    statistic: t = 12.46, contrast estimate 18.86
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, four comparisons, as the note to Table 1 says
    n: 24 participants
  data: with_inputs
  expected:
    quantity: t statistic, alphabetic minus logographic, inferior frontal/precentral ROI
    value: 12.46
    tolerance: 1.246
  criterion: Methods M1 to M4 and M7, with the OSF mask nonwords_words_clust1_IFG.nii. Reproduced when t is
    within tolerance, positive, and significant at p < .05 after Bonferroni correction for four
    comparisons. Partially reproduced when it is positive and significant but outside the tolerance. The
    readings are those of O1, O2, O3, O6 and O7. The contrast estimate (printed as an effect size under
    the heading eta squared) is shown beside the printed one and does not decide, as its scale is open.
- id: roi-inferior-parietal
  statement: The left inferior parietal ROI of the dorsal pathway is more active for the alphabetic than the
    logographic system.
  source: Table 1, row 2; Figure 3C; Results, Alphabetic and logographic systems preferentially engage dorsal
    versus ventral reading pathways, paragraph 2
  quote: Inferior frontal gyrus and inferior parietal gyrus ROIs showed greater activity for the alphabetic
    than the logographic system.
  statistics:
  - test: MarsBaR ROI contrast, alphabetic versus logographic
    statistic: t = 4.75, contrast estimate 10.29
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, four comparisons, as the note to Table 1 says
    n: 24 participants
  data: with_inputs
  expected:
    quantity: t statistic, alphabetic minus logographic, inferior parietal ROI
    value: 4.75
    tolerance: 0.475
  criterion: As for roi-inferior-frontal, with the OSF mask nonwords_words_clust6_IPC.nii. Reproduced when t
    is within tolerance, positive, and significant at p < .05 after Bonferroni correction for four
    comparisons. Partially reproduced when it is positive and significant but outside the tolerance. The
    Methods say that coverage missed the top of the parietal lobe in some participants, so the share of
    the ROI covered is shown.
- id: roi-anterior-fusiform
  statement: The left parahippocampal/anterior fusiform ROI of the ventral pathway is more active for the
    logographic than the alphabetic system.
  source: Table 1, row 3; Figure 3C; Results, Alphabetic and logographic systems preferentially engage dorsal
    versus ventral reading pathways, paragraph 2
  quote: In contrast, anterior fusiform gyrus and middle temporal gyrus ROIs showed the reverse pattern
  statistics:
  - test: MarsBaR ROI contrast, alphabetic versus logographic
    statistic: t = -3.66, contrast estimate -3.54
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, four comparisons, as the note to Table 1 says
    n: 24 participants
  data: with_inputs
  expected:
    quantity: t statistic, alphabetic minus logographic, anterior fusiform ROI
    value: -3.66
    tolerance: 0.366
  criterion: As for roi-inferior-frontal, with the OSF mask words_nonwords_clust2_aFG.nii. Reproduced when t
    is within tolerance, negative, and significant at p < .05 after Bonferroni correction for four
    comparisons. Partially reproduced when it is negative and significant but outside the tolerance.
- id: roi-middle-temporal
  statement: The left middle temporal ROI of the ventral pathway is more active for the logographic than the
    alphabetic system.
  source: Table 1, row 4; Figure 3C; Results, Alphabetic and logographic systems preferentially engage dorsal
    versus ventral reading pathways, paragraph 2
  quote: In contrast, anterior fusiform gyrus and middle temporal gyrus ROIs showed the reverse pattern
  statistics:
  - test: MarsBaR ROI contrast, alphabetic versus logographic
    statistic: t = -2.83, contrast estimate -4.70
    p: 0.005
    corrected: Bonferroni, four comparisons, as the note to Table 1 says
    n: 24 participants
  data: with_inputs
  expected:
    quantity: t statistic, alphabetic minus logographic, middle temporal ROI
    value: -2.83
    tolerance: 0.283
  criterion: As for roi-inferior-frontal, with the OSF mask words_nonwords_clust5_MTG.nii. Reproduced when t
    is within tolerance, negative, and significant at p < .05 after Bonferroni correction for four
    comparisons. Partially reproduced when it is negative and significant but outside the tolerance. The
    test's sidedness is not stated. A one-sided and a two-sided p are both shown, and when they
    disagree the one-sided decides, as it gives the printed p (O7).
- id: ventral-rois-deactivated
  statement: The left anterior fusiform and middle temporal ROIs are deactivated relative to rest for both
    writing systems, to a lesser extent for the logographic system.
  source: Discussion, paragraph 3; Results, Alphabetic and logographic systems preferentially engage dorsal
    versus ventral reading pathways, paragraph 2; Figure 3C
  quote: both left middle temporal and anterior fusiform gyri were deactivated relative to rest for both
    writing systems, though to a lesser extent for the logographic system
  data: with_inputs
  criterion: Methods M1 to M4 and M7, contrasts alphabetic > baseline and logographic > baseline in the two
    ventral ROIs. The paper reports no test of the deactivation. Readings are (a) the group mean contrast
    estimate is below zero; (b) it is below zero by a one-sample t-test over participants at p < .05.
    Reproduced when all four values are below zero under (a) and the logographic mean is nearer zero in
    both ROIs, with (b) shown. Partially reproduced when this holds in one ROI. The readings of O1, O2,
    O3 and O6 apply.
- id: scanner-dprime
  statement: Accuracy in the in-scanner reading comprehension task is very high for both systems and higher
    for the logographic (d-prime 3.50) than the alphabetic system (3.06).
  source: Results, Reading both writing systems engages dorsal and ventral reading pathways, paragraph 1;
    Supplemental Figure 1A
  quote: Accuracy on the in-scanner reading comprehension task ( Supplementary Material Figure 1 ) was
    extremely high for both the alphabetic (d-prime = 3.06, SE = .06) and the logographic (d-prime = 3.50,
    SE = .06) script, though higher for the latter
  statistics:
  - test: paired samples t-test on d-prime
    statistic: t(23) = -3.82
    p: 0.001
    p_relation: "<"
    n: 24 participants
  expected:
  - quantity: mean d-prime, alphabetic
    value: 3.06
    tolerance: 0.306
  - quantity: mean d-prime, logographic
    value: 3.50
    tolerance: 0.35
  criterion: d-prime per participant and system from hits on Go trials and false alarms on No-Go trials, a
    response being a press within 3 s (Methods, In-scanner task), and a paired t-test over participants
    (Methods, Behavioural Data Analyses, last paragraph). Reproduced when both means are within tolerance
    and the logographic mean is higher at two-sided p < .05, under one of the readings of O8 and O9.
    Partially reproduced when the test holds and a mean is outside the tolerance. The test's data are the
    responses recorded in the scanner, which the paper also shares on OSF as
    /BehaviouralDataAnalysis/scanning/SemanticMonitoring_Vis_Jo.xlsx.
- id: scanner-rt
  statement: Correct Go responses in the scanner are faster for the logographic (1,326 ms) than the
    alphabetic system (1,747 ms).
  source: Results, Reading both writing systems engages dorsal and ventral reading pathways, paragraph 1;
    Supplemental Figure 1B
  quote: RTs on Go trials were also faster for the logographic ( M = 1,326 ms, SE = 13.9) than the
    alphabetic ( M = 1,747 ms, SE = 13.9) script
  statistics:
  - test: linear mixed-effects model on log RT, effect of Script
    statistic: b = 0.29, SE = 0.02, t = 13.00
    p: 0.001
    p_relation: "<"
    n: 24 participants
  expected:
  - quantity: mean RT, alphabetic
    value: 1747
    tolerance: 174.7
    unit: ms
  - quantity: mean RT, logographic
    value: 1326
    tolerance: 132.6
    unit: ms
  - quantity: b of Script on log RT
    value: 0.29
    tolerance: 0.029
  criterion: Test RT model of M8 on correct Go trials with RTs below 500 ms removed (M9). Reproduced when the
    three values are within tolerance and the effect of Script is positive at p < .05, under one of the
    readings of O9 and O11. Partially reproduced when the effect holds and a value is outside the
    tolerance. The model needs each word's meaning (Sem). The responses are also on OSF, as for
    scanner-dprime.
- id: picture-naming-training-learning
  statement: Over training, picture naming accuracy increases and response time decreases.
  source: Results, Sound-to-meaning mapping is equivalent for the two systems, paragraph 1; Supplemental
    Figure 2A and 2B
  quote: Training data analyses showed that accuracy increased ( b = 0.32, SE = 0.01, Z = 26.63, p < .001,
    OR = 1.38) and response time (RT) decreased ( b = −0.06, SE < 0.01, t = −28.44, p < .001) across
    training sessions.
  statistics:
  - about: accuracy, effect of session
    test: logistic mixed-effects model
    statistic: b = 0.32, SE = 0.01, Z = 26.63, OR = 1.38
    p: 0.001
    p_relation: "<"
    n: 24 participants
  - about: log RT, effect of session
    test: linear mixed-effects model
    statistic: b = -0.06, SE < 0.01, t = -28.44
    p: 0.001
    p_relation: "<"
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/PictureNaming.xlsx (modified 2024-09-30)
  expected:
  - quantity: b of Day on accuracy
    value: 0.32
    tolerance: 0.032
    unit: logit per day
  - quantity: b of Day on log RT
    value: -0.06
    tolerance: 0.006
    unit: log ms per day
  criterion: Training models of M8 on Days 1, 3, 5, 7 and 9. Reproduced when both coefficients are within
    tolerance and significant at p < .05. Partially reproduced when both have the printed sign and are
    significant but one or both are outside the tolerance.
- id: picture-naming-training-no-script-effect
  statement: Picture naming during training shows no main effect of script in accuracy or response time.
  source: Results, Sound-to-meaning mapping is equivalent for the two systems, paragraph 1; Supplemental
    Figure 2A and 2B
  quote: "There was no main effect of script (Accuracy: b = 0.12, SE = 0.26, Z = 0.45, p = .655, OR = 1.13;
    RT: b = −0.04, SE = 0.04, t = −0.93, p = .354)"
  statistics:
  - about: accuracy, effect of Script
    test: logistic mixed-effects model
    statistic: b = 0.12, SE = 0.26, Z = 0.45, OR = 1.13
    p: 0.655
    n: 24 participants
  - about: log RT, effect of Script
    test: linear mixed-effects model
    statistic: b = -0.04, SE = 0.04, t = -0.93
    p: 0.354
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/PictureNaming.xlsx (modified 2024-09-30)
  criterion: A claim of absence, judged on the paper's tests, the effect of Script in the training models of
    M8. The paper states no alpha for these models; .05 is the standard choice and fits every effect it
    calls present or absent. Reproduced when neither effect has p < .05, not reproduced when either does.
    Both coefficients are given. Day is centred on the mean over trials, which is how a mean-centred
    column is usually made; the other reading of O10 is shown as a variant.
- id: picture-naming-training-interaction
  statement: Session and script interact in picture naming accuracy, reflecting somewhat greater accuracy
    for the alphabetic script on Days 5 and 7, but not in response time.
  source: Results, Sound-to-meaning mapping is equivalent for the two systems, paragraph 1; Supplemental
    Figure 2A and 2B
  quote: there was an interaction between session and script in accuracy ( b = 0.06, SE = 0.02, Z = 2.37,
    p = .018, OR = 1.06), but not RT ( b = −0.01, SE < 0.01, t = −1.33, p = .182), reflecting somewhat
    greater accuracy for the alphabetic script on Days 5 and 7
  statistics:
  - about: accuracy, session by script
    test: logistic mixed-effects model
    statistic: b = 0.06, SE = 0.02, Z = 2.37, OR = 1.06
    p: 0.018
    n: 24 participants
  - about: log RT, session by script
    test: linear mixed-effects model
    statistic: b = -0.01, SE < 0.01, t = -1.33
    p: 0.182
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/PictureNaming.xlsx (modified 2024-09-30)
  expected:
    quantity: b of Script by Day on accuracy
    value: 0.06
    tolerance: 0.006
    unit: logit per day
  criterion: Training models of M8. Reproduced when the accuracy interaction is within tolerance with
    p < .05, the RT interaction has p of .05 or more, and mean accuracy is higher for the alphabetic system
    on Days 5 and 7. Partially reproduced when the accuracy interaction is positive with p < .05 and one
    of the other conditions fails.
- id: picture-naming-test-equivalent
  statement: At test, picture naming accuracy is very high (0.98 for both systems) and neither accuracy nor
    response time differs between the systems.
  source: Results, Sound-to-meaning mapping is equivalent for the two systems, paragraph 1; Supplemental
    Figure 2C and 2D
  quote: At test, picture naming accuracy was extremely high (Alphabetic mean proportion correct = 0.98, SE
    = .01; Logographic mean proportion correct = 0.98, SE = .01) and did not differ between the two scripts
    ... RTs were also equivalent for the two scripts
  statistics:
  - about: accuracy, effect of Script
    test: logistic mixed-effects model
    statistic: b = -0.01, SE = 0.52, Z = -0.01, OR = 0.99
    p: 0.991
    n: 24 participants
  - about: log RT, effect of Script
    test: linear mixed-effects model
    statistic: b = 0.03, SE = 0.04, t = 0.93
    p: 0.355
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/testing/PictureNamingTest.xlsx (modified 2024-10-02)
  expected:
  - quantity: mean proportion correct, alphabetic
    value: 0.98
    tolerance: 0.01
  - quantity: mean proportion correct, logographic
    value: 0.98
    tolerance: 0.01
  - quantity: mean RT, alphabetic
    value: 1190
    tolerance: 119
    unit: ms
  - quantity: mean RT, logographic
    value: 1136
    tolerance: 113.6
    unit: ms
  criterion: A claim of absence, judged on the effect of Script in the test models of M8, with RTs above
    3,999 ms removed (M9). Reproduced when neither effect has p < .05 and the four means are within
    tolerance (for the proportions, the printed SE). Not reproduced when either effect has p < .05.
    Partially reproduced when the tests hold and a mean is outside the tolerance. The means can be taken
    in the two ways of O11.
- id: picture-search-similar
  statement: The picture search task shows a pattern very similar to picture naming during training, with
    learning over sessions and no overall difference between the systems.
  source: Results, Sound-to-meaning mapping is equivalent for the two systems, paragraph 1
  quote: A very similar pattern was observed in the picture search task (results reported on the OSF).
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/PictureSearch.xlsx (modified 2026-01-08)
  criterion: The paper gives no numbers and refers to its OSF results, which were not read. Training models
    of M8 on the task's days (1, 4, 6 and 8). Reproduced when accuracy increases and RT decreases over
    days at p < .05 and neither model has an effect of Script at p < .05. Partially reproduced when the
    learning effects hold and one model has an effect of Script. "Very similar" can be read (a) as these
    main effects, or (b) as including an interaction in accuracy and none in RT. The outcome rests on
    (a), and (b) is shown.
- id: reading-aloud-training-script
  statement: During training, reading aloud is more accurate and faster for the alphabetic than the
    logographic system.
  source: Results, Print-to-sound mapping is more accurate and faster for the alphabetic than the logographic
    system, paragraph 1; Figure 4A and 4B
  quote: Accuracy was higher ( b = 2.23, SE = 0.22, Z = 10.02, p < .001, OR = 9.26) and RTs were faster ( b
    = −0.11, SE = 0.03, t = −3.96, p < .001) for the alphabetic than the logographic system.
  statistics:
  - about: accuracy, effect of Script
    test: logistic mixed-effects model
    statistic: b = 2.23, SE = 0.22, Z = 10.02, OR = 9.26
    p: 0.001
    p_relation: "<"
    n: 24 participants
  - about: log RT, effect of Script
    test: linear mixed-effects model
    statistic: b = -0.11, SE = 0.03, t = -3.96
    p: 0.001
    p_relation: "<"
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/ReadingAloud.xlsx (modified 2024-09-30)
  expected:
  - quantity: b of Script on accuracy
    value: 2.23
    tolerance: 0.223
    unit: logit
  - quantity: b of Script on log RT
    value: -0.11
    tolerance: 0.011
  criterion: Training models of M8 on Days 2 to 9. Reproduced when both coefficients are within tolerance and
    significant at p < .05, under one of the readings of O10. Partially reproduced when both have the
    printed sign and are significant but one or both are outside the tolerance.
- id: reading-aloud-training-learning
  statement: Reading aloud accuracy increases and response time decreases across training sessions.
  source: Results, Print-to-sound mapping is more accurate and faster for the alphabetic than the logographic
    system, paragraph 1; Figure 4A and 4B
  quote: Accuracy increased ( b = 0.56, SE = 0.03, Z = 20.89, p < .001, OR = 1.74) and RTs decreased ( b =
    −0.11, SE < 0.01, t = −53.13, p < .001) across training sessions
  statistics:
  - about: accuracy, effect of session
    test: logistic mixed-effects model
    statistic: b = 0.56, SE = 0.03, Z = 20.89, OR = 1.74
    p: 0.001
    p_relation: "<"
    n: 24 participants
  - about: log RT, effect of session
    test: linear mixed-effects model
    statistic: b = -0.11, SE < 0.01, t = -53.13
    p: 0.001
    p_relation: "<"
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/ReadingAloud.xlsx (modified 2024-09-30)
  expected:
  - quantity: b of Day on accuracy
    value: 0.56
    tolerance: 0.056
    unit: logit per day
  - quantity: b of Day on log RT
    value: -0.11
    tolerance: 0.011
    unit: log ms per day
  criterion: Training models of M8 on Days 2 to 9. Reproduced when both coefficients are within tolerance and
    significant at p < .05. Partially reproduced when both have the printed sign and are significant but
    one or both are outside the tolerance.
- id: reading-aloud-training-interaction
  statement: In reading aloud, session and script interact in accuracy and response time, which the paper
    describes as much slower improvement for the logographic than the alphabetic system.
  source: Results, Print-to-sound mapping is more accurate and faster for the alphabetic than the logographic
    system, paragraph 1; Figure 4A and 4B
  quote: "improvement was much slower for the logographic than the alphabetic system (session x script
    interaction; Accuracy: b = −0.34, SE = 0.05, Z = −6.37, p < .001, OR = 0.71, RT: b = −0.02, SE < 0.01,
    t = −3.77, p < .001)"
  statistics:
  - about: accuracy, session by script
    test: logistic mixed-effects model
    statistic: b = -0.34, SE = 0.05, Z = -6.37, OR = 0.71
    p: 0.001
    p_relation: "<"
    n: 24 participants
  - about: log RT, session by script
    test: linear mixed-effects model
    statistic: b = -0.02, SE < 0.01, t = -3.77
    p: 0.001
    p_relation: "<"
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/ReadingAloud.xlsx (modified 2024-09-30)
  expected:
  - quantity: b of Script by Day on accuracy
    value: -0.34
    tolerance: 0.034
    unit: logit per day
  - quantity: b of Script by Day on log RT
    value: -0.02
    tolerance: 0.005
    unit: log ms per day
  criterion: Training models of M8 on Days 2 to 9. The RT tolerance is the rounding of the printed value, as
    10% of it is finer than its two decimals. Reproduced when both interactions are within tolerance and
    significant at p < .05. Partially reproduced when both have the printed sign and are significant but
    one is outside the tolerance. With the coding of M8 the printed accuracy coefficient means a steeper
    logit slope for the logographic system, against the sentence. The claim is judged on the printed
    coefficients; the notebook also gives each system's slope in logits and its change in proportion
    correct from Day 2 to Day 9, and the notes say whether the sentence holds on either scale.
- id: auditory-orthographic-search-similar
  statement: The auditory orthographic search task shows the same pattern as reading aloud, with better
    performance for the alphabetic system.
  source: Results, Print-to-sound mapping is more accurate and faster for the alphabetic than the logographic
    system, paragraph 1
  quote: The same pattern of performance was also observed on the auditory orthographic search task (results
    reported on the OSF).
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/OrthSearch_Aud.xlsx (modified 2026-01-08)
  criterion: The paper gives no numbers and refers to its OSF results, which were not read. Training models
    of M8 on Days 2 to 9. Reproduced when accuracy is higher and RT shorter for the alphabetic system, and
    accuracy increases and RT decreases over days, all at p < .05. Partially reproduced when the effect of
    Script holds in one of the two measures. "The same pattern" can also be read as including the
    interactions of reading aloud, which are shown and do not decide.
- id: reading-aloud-test
  statement: At test, reading aloud remains more accurate and faster for the alphabetic than the logographic
    system.
  source: Results, Print-to-sound mapping is more accurate and faster for the alphabetic than the logographic
    system, paragraph 1; Figure 4E and 4F
  quote: "Reading aloud performance remained superior for the alphabetic system at test (Accuracy: b = 1.14,
    SE = 0.33, Z = 3.41, p = .001, OR = 3.13; RT: b = −0.24, SE = 0.03, t = −7.98, p < .001)."
  statistics:
  - about: accuracy, effect of Script
    test: logistic mixed-effects model
    statistic: b = 1.14, SE = 0.33, Z = 3.41, OR = 3.13
    p: 0.001
    n: 24 participants
  - about: log RT, effect of Script
    test: linear mixed-effects model
    statistic: b = -0.24, SE = 0.03, t = -7.98
    p: 0.001
    p_relation: "<"
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/testing/ReadingAloudTest.xlsx (modified 2024-10-02)
  expected:
  - quantity: b of Script on accuracy
    value: 1.14
    tolerance: 0.114
    unit: logit
  - quantity: b of Script on log RT
    value: -0.24
    tolerance: 0.024
  criterion: Test models of M8 on the first of the three Day 10 blocks only (Methods, Reading aloud test), with
    RTs above 6,999 ms removed (M9). Reproduced when both coefficients are within tolerance and
    significant at p < .05. Partially reproduced when both have the printed sign and are significant but
    one or both are outside the tolerance.
- id: comprehension-training-accuracy-script
  statement: During training, reading comprehension accuracy is higher for the alphabetic than the
    logographic system.
  source: Results, Print-to-meaning mapping is faster for the logographic than the alphabetic system,
    paragraph 1; Figure 4C
  quote: Accuracy was higher for the alphabetic than the logographic system ( b = 0.65, SE = 0.22, Z = 2.98,
    p = .003, OR = 1.91)
  statistics:
  - test: logistic mixed-effects model, effect of Script
    statistic: b = 0.65, SE = 0.22, Z = 2.98, OR = 1.91
    p: 0.003
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/ReadingComprehension.xlsx (modified 2024-09-30)
  expected:
    quantity: b of Script on accuracy
    value: 0.65
    tolerance: 0.065
    unit: logit
  criterion: Training accuracy model of M8 on Days 3 to 9. Reproduced when b is within tolerance and
    significant at p < .05, under one of the readings of O10. Partially reproduced when it is positive and
    significant but outside the tolerance.
- id: comprehension-training-rt-script
  statement: Throughout training, reading comprehension responses are faster for the logographic than the
    alphabetic system.
  source: Results, Print-to-meaning mapping is faster for the logographic than the alphabetic system,
    paragraph 1; Figure 4D
  quote: In contrast, RTs were faster for the logographic system throughout training ( b = 0.34, SE = 0.04,
    t = 9.50, p < .001).
  statistics:
  - test: linear mixed-effects model on log RT, effect of Script
    statistic: b = 0.34, SE = 0.04, t = 9.50
    p: 0.001
    p_relation: "<"
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/ReadingComprehension.xlsx (modified 2024-09-30)
  expected:
    quantity: b of Script on log RT
    value: 0.34
    tolerance: 0.034
  criterion: Training RT model of M8 on Days 3 to 9. Reproduced when b is within tolerance and significant at
    p < .05, under one of the readings of O10, and the mean RT is shorter for the logographic system on
    every day ("throughout training"). Partially reproduced when b is positive and significant and one of
    the other conditions fails.
- id: comprehension-training-learning
  statement: Reading comprehension accuracy increases and response time decreases over training.
  source: Results, Print-to-meaning mapping is faster for the logographic than the alphabetic system,
    paragraph 1; Figure 4C and 4D
  quote: "increased over training ( b = 0.68, SE = 0.03, Z = 24.42, p < .001, OR = 1.98) ... They also
    decreased over training for both systems (main effect of session: b = −0.10, SE < 0.01, t = −41.45, p <
    .001"
  statistics:
  - about: accuracy, effect of session
    test: logistic mixed-effects model
    statistic: b = 0.68, SE = 0.03, Z = 24.42, OR = 1.98
    p: 0.001
    p_relation: "<"
    n: 24 participants
  - about: log RT, effect of session
    test: linear mixed-effects model
    statistic: b = -0.10, SE < 0.01, t = -41.45
    p: 0.001
    p_relation: "<"
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/ReadingComprehension.xlsx (modified 2024-09-30)
  expected:
  - quantity: b of Day on accuracy
    value: 0.68
    tolerance: 0.068
    unit: logit per day
  - quantity: b of Day on log RT
    value: -0.10
    tolerance: 0.01
    unit: log ms per day
  criterion: Training models of M8 on Days 3 to 9. Reproduced when both coefficients are within tolerance and
    significant at p < .05. Partially reproduced when both have the printed sign and are significant but
    one or both are outside the tolerance.
- id: comprehension-training-interaction
  statement: In reading comprehension accuracy, session and system interact, which the paper describes as
    somewhat slower improvement for the logographic than the alphabetic system.
  source: Results, Print-to-meaning mapping is faster for the logographic than the alphabetic system,
    paragraph 1; Figure 4C
  quote: "this improvement was somewhat slower for the logographic than the alphabetic system (session ×
    system interaction: b = −0.11, SE = 0.05, Z = −1.98, p = .048, OR = .90)"
  statistics:
  - test: logistic mixed-effects model, session by script
    statistic: b = -0.11, SE = 0.05, Z = -1.98, OR = .90
    p: 0.048
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/ReadingComprehension.xlsx (modified 2024-09-30)
  expected:
    quantity: b of Script by Day on accuracy
    value: -0.11
    tolerance: 0.011
    unit: logit per day
  criterion: Training accuracy model of M8 on Days 3 to 9. Reproduced when the interaction is within tolerance
    with p < .05. Partially reproduced when it is negative with p < .05 but outside the tolerance. With
    the coding of M8 the printed coefficient means a steeper logit slope for the logographic system,
    against the sentence. The claim is judged on the printed coefficient; the notebook also gives each
    system's slope in logits and its change in proportion correct from Day 3 to Day 9, and the notes
    say whether the sentence holds on either scale.
- id: comprehension-training-rt-no-interaction
  statement: The decrease of reading comprehension response time over training does not differ between the
    systems.
  source: Results, Print-to-meaning mapping is faster for the logographic than the alphabetic system,
    paragraph 1; Figure 4D
  quote: "no session × system interaction: b < 0.01, SE < 0.01, t = 0.49, p = .623"
  statistics:
  - test: linear mixed-effects model on log RT, session by script
    statistic: b < 0.01, SE < 0.01, t = 0.49
    p: 0.623
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/ReadingComprehension.xlsx (modified 2024-09-30)
  criterion: A claim of absence, judged on the interaction in the training RT model of M8 on Days 3 to 9, at
    the standard alpha of .05 (the paper states none for these models). Reproduced when it has p of .05 or
    more, not reproduced when p < .05. The coefficient is given.
- id: semantic-orthographic-search-similar
  statement: The semantic orthographic search task shows higher accuracy for the alphabetic system early in
    training and faster responses for the logographic system throughout training.
  source: Results, Print-to-meaning mapping is faster for the logographic than the alphabetic system,
    paragraph 1
  quote: A similar pattern of performance was observed on the semantic orthographic search task, with higher
    accuracy for the alphabetic system early in training but faster RTs for the logographic system
    throughout training (results reported on the OSF).
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/training/OrthSearch_Sem.xlsx (modified 2026-01-08)
  criterion: The paper gives no numbers and refers to its OSF results, which were not read. Training models
    of M8 on Days 3 to 9. Reproduced when RT is shorter for the logographic system at p < .05 and on every
    day, and accuracy is higher for the alphabetic system early in training. "Early" is not defined.
    Readings are (a) a higher mean on Day 3, the first day, with a Script by Day interaction at p < .05;
    (b) a higher mean on each of the first three days. Partially reproduced when one of the two parts
    holds.
- id: comprehension-test-accuracy-no-difference
  statement: At test, reading comprehension accuracy does not differ between the systems.
  source: Results, Print-to-meaning mapping is faster for the logographic than the alphabetic system,
    paragraph 1; Figure 4G
  quote: At test, reading comprehension accuracy did not differ for the two systems ( b = 0.29, SE = 0.48, Z
    = 0.61, p = .541, OR = 1.34)
  statistics:
  - test: logistic mixed-effects model, effect of Script
    statistic: b = 0.29, SE = 0.48, Z = 0.61, OR = 1.34
    p: 0.541
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/testing/ReadingComprehensionTest.xlsx (modified 2024-10-02)
  criterion: A claim of absence, judged on the effect of Script in the test accuracy model of M8, at the
    standard alpha of .05 (the paper states none for these models). Reproduced when it has p of .05 or
    more, not reproduced when p < .05. The coefficient and both means are given.
- id: comprehension-test-rt
  statement: At test, reading comprehension responses are faster for the logographic than the alphabetic
    system.
  source: Results, Print-to-meaning mapping is faster for the logographic than the alphabetic system,
    paragraph 1; Figure 4H
  quote: RTs were faster for the logographic than the alphabetic system ( b = 0.26, SE = 0.04, t = 6.80, p <
    .001)
  statistics:
  - test: linear mixed-effects model on log RT, effect of Script
    statistic: b = 0.26, SE = 0.04, t = 6.80
    p: 0.001
    p_relation: "<"
    n: 24 participants
  data: elsewhere
  where: OSF nujm3, /BehaviouralDataAnalysis/testing/ReadingComprehensionTest.xlsx (modified 2024-10-02)
  expected:
    quantity: b of Script on log RT
    value: 0.26
    tolerance: 0.026
  criterion: Test RT model of M8 with RTs above 7,999 ms removed (M9). Reproduced when b is within tolerance
    and significant at p < .05. Partially reproduced when it is positive and significant but outside the
    tolerance.
E
python tools/claims_check.py claims/taylor-2026.yaml paper/10.1162-nol.a.248.txt
grep -nE '—|\brather\b' claims/taylor-2026.yaml
python3 -c "
import yaml;c=yaml.safe_load(open('claims/taylor-2026.yaml'))['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')]);import collections;print(collections.Counter(x.get('data','dataset') for x in c))"
git status --short | head
for u in eg6ua mb3fe; do curl -sSL -m 15 -o $TMPDIR/osf/$u -w '%{http_code}\n' https://osf.io/download/$u/; done
```

Result: the fetched text is not kept.

**Agent**

All quotes check out, and OSF has just recovered, so I can read the code now and settle the open details it covers.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; sha256sum eg6ua mb3fe; curl -sSL -m 20 -o supp.Rmd https://osf.io/download/69610eb11a0f1adf676b9b2a/; curl -sSL -m 20 https://osf.io/download/f5eu9/; sha256sum supp.Rmd; wc -l eg6ua supp.Rmd; cp mb3fe prov.png
grep -vE '^\s*$' eg6ua | grep -vE 'theme|element_|geom_|scale_|ylab|xlab|ggsave' | cut -c1-260 | head -420
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/osf/mb3fe"
}
```

Result: the fetched text is not kept.

Result: no output.

## Prompt

[Image: original 7153x1428, displayed at 2000x399. Multiply coordinates by 3.58 to map to original image.]

**Agent**

The code is readable now. It already settles day centring and how `Sem` is built. Next, the in-scanner section and the supplemental script.

**Agent calls Bash**

```bash
cd $TMPDIR/osf; n=$(grep -niE 'go/no-go|SemanticMonitoring' eg6ua | tail -n +2 | head -1 | cut -d: -f1); echo start $n; sed -n "$n,\$p" eg6ua | grep -vE '^\s*$|theme|element_|geom_|scale_|ylab|xlab|ggsave|annotate' | cut -c1-500
echo =======COMP; grep -nE 'read_excel|outlier|Trial <|results\[|correct *(<-|=)|cDay|lmer\(|filter' eg6ua
```

````
start 845
# Semantic Go/No-Go D Prime and RT
```{r data import and preprocessing - sem monitoring}
# Load dataset
# Dataset with outliers already removed - any RTs < 500ms
results = read_excel("scanning/SemanticMonitoring_Vis_Jo.xlsx",sheet=3)
# Select only stimulus rows (not rest or category setting rows)
results <- results[results$Procedure=="StimuliProc",]
# Make new column containing just auditory form (not A_aud, L_aud)
results$Aud2 <- str_sub(results$Aud,-3,-1)
# Select variables
results <- data.frame(results$Subject, 
                     results$Language, 
                     results$Block, 
                     results$Aud2, 
                     results$Stimuli.RT, 
                     results$Respond, 
                     results$Correct) %>%
  setNames(c("Subject", "Language", "Trial", "Phon", "RT", "correctresp", "Acc"))
# Code semantic form for trained items
[... 203 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR/osf; grep -nE 'read_excel|outlier|Day|Sem\b|results\[|correct|lmer|filter|^#|Handcoded' supp.Rmd | grep -vE 'data\$Sem\[|plot|aes\(|tab_model' | cut -c1-400
```

```
11:**lmerTest Version:** `r packageVersion('lmerTest')` <br>
18:# Clear workspace
20:# Disable scientific notation (p-values)
23:# Load packages
26:library(lmerTest)
36:### Auditory Orthographic Search: Accuracy & RT *During Training*
38:# Load dataset
39:results <- read_excel("training/OrthSearch_Aud.xlsx")
40:# Preprocessing function
42:# Select variables
46:    Day = data$Session,
52:  setNames(c("Subject", "Language", "Day", "Trial", "Phon", "Acc", "RT"))
54:# Code semantic form 
104:# Format variables
105:  var_factor = c("Subject", "Language", "Phon", "Sem")
106:  var_numeric = c("Day", "Trial", "RT")
111:# Mean centre continuous fixed factor
112:  data$cDay = data$Day-mean(data$Day) 
114:# Add column describing language type
123:# Create new dataset for RT analyses - just correct trials
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
import re
p='claims/taylor-2026.yaml'; s=open(p).read()
def sub(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
def block(start,end,new):
    global s
    i=s.index(start); j=s.index(end,i); s=s[:i]+new+s[j:]
block("# Code: the paper links OSF","# Seen of the data:","""# Code read: OSF project nujm3 (https://osf.io/nujm3/overview), downloaded 2027-01-02. OSF has no commits;
# the files are version 1 of each, pinned by sha256.
#   /BehaviouralDataAnalysis/BehAnalysis_combined_Jan2026_JT.Rmd (modified 2026-01-09,
#     24d463ef67f5b4e97f1178977b5ef02ca50f65af65e3a0a0fe62000258e875fa), all reported behaviour.
#   /BehaviouralDataAnalysis/SupplementalTrainingTaskanalyses.Rmd (modified 2026-01-09,
#     3bcc5f585c07d31a542ad88ef90f5f17ba6b7b8a2b1c688412243a0fd6794a4f), the three search tasks.
#   /NeuroimagingAnalysis/aap_prov.png (modified 2025-03-14,
#     0dff07e6c988aa95eeb6c34401419eb34eef14401bfa8157280d05cce93cc079), a diagram of the aa modules.
#   /readme_NOL_OSF.txt.
# The rendered .html reports, which print results from the data, were not opened. There is no script of
# the first-level, group or ROI imaging analysis on OSF, so those details stay open.
""")
sub("""#   were counterbalanced over the systems, so a file's symbol set does not itself give the system.
""","""#   were counterbalanced over the systems (Methods, Written forms). The OSF readme instead calls the
#   Korean forms the logographic condition and the Phoenician forms the alphabetic one. The Methods
#   come first, so the system is to be taken from the system label and not from the symbols.
""")
sub("""#    b means a larger value for the alphabetic system. Day is mean-centred. RT is log transformed and
#    from correct responses only. All trials enter the accuracy models.
""","""#    b means a larger value for the alphabetic system. RT is log transformed and from correct
#    responses only. The code adds: natural log; lmer with REML = FALSE; Day is the session number,
#    centred on its mean over all trials, correct or not, and not centred again for the RT model;
#    the printed tables are made by sjPlot's tab_model. Sem in the code has 48 levels, one per system
#    and pseudoword frame (the pair of pseudowords, one per set, that share consonants), although
#    the Methods call it semantic form and say that meanings were assigned to pseudowords in two
#    ways. The code's variable is the Sem of the printed model equations and is used for the main
#    result; the word's actual meaning as the random factor is shown as a variant.
""")
sub("""#    semantic go/no-go below 500 ms (and there only correct Go trials).
""","""#    semantic go/no-go below 500 ms (and there only correct Go trials). See O8 for accuracy.
""")
sub("""#    (b) the masks are not applied to the group test, which uses SPM's implicit mask.
""","""#    (b) the masks are not applied, and SPM's implicit mask is used. In the diagram aap_prov.png no
#    arrow leads from the mask module to a first-level model, which favours (b).
""")
block("# O8 d-prime.","#\n# Inconsistencies","""# O8 Outlier trials and test accuracy. The Methods say that "All data points were included in accuracy
#    analyses" and also that outliers were removed from the test data. The code reads a sheet with
#    the outlier trials already removed for both accuracy (d-prime in the scanner) and RT. Readings:
#    (a) all trials enter accuracy; (b) outlier trials are left out of accuracy too, as in the code.
# O9 Whether the in-scanner behaviour leaves out the runs and the block excluded for imaging. The code
#    drops no run, and does not say whether its sheet had runs removed. Readings: (a) all runs; (b)
#    only the runs in the imaging analysis ("three runs ... were excluded from analyses").
# O10 The optimiser of the mixed models is lme4's default, as the code sets none.
# Settled by the code: d-prime is computed from counts pooled over all of a participant's trials in a
#    system, with psycho::dprime(adjusted = TRUE), the log-linear correction for extreme rates; the
#    printed means are means over participants of each participant's mean.
#
""".rstrip("#\n")+"\n")
sub("# - Three sentences say that","# - Two sentences say that")
sub("""#   in accuracy means a steeper logit slope for the logographic system. The RT""","""#   in accuracy means a steeper logit slope for the logographic system (the code has the same
#   coding, 0.5 for the alphabetic system). The RT""")
# criteria
sub("""    (Methods, Behavioural Data Analyses, last paragraph). Reproduced when both means are within tolerance
    and the logographic mean is higher at two-sided p < .05, under one of the readings of O8 and O9.""","""    (Methods, Behavioural Data Analyses, last paragraph). From the code, counts are pooled over all of a
    participant's trials in a system, with the log-linear correction of psycho::dprime (0.5 added to
    hits and false alarms, 1 to the numbers of Go and No-Go trials). Reproduced when both means are
    within tolerance and the logographic mean is higher at two-sided p < .05, under one of the readings
    of O8 and O9.""")
sub("""alphabetic is""","""alphabetic is""",0)
sub("""    three values are within tolerance and the effect of Script is positive at p < .05, under one of the
    readings of O9 and O11. Partially reproduced when the effect holds and a value is outside the
    tolerance. The model needs each word's meaning (Sem).""","""    three values are within tolerance and the effect of Script is positive at p < .05, under one of the
    readings of O9. The means are over participants' means, as in the code. Partially reproduced when
    the effect holds and a value is outside the tolerance.""")
sub("""    Both coefficients are given. Day is centred on the mean over trials, which is how a mean-centred
    column is usually made; the other reading of O10 is shown as a variant.""","""    Both coefficients are given.""")
sub("""    tolerance. The means can be taken
    in the two ways of O11.""" if 0 else """The means can be taken
    in the two ways of O11.""","""The means
    are over participants' means, as in the code. Accuracy is judged with all trials, and reading (b) of
    O8 is shown as a variant.""")
s=re.sub(r",\s+under\s+one\s+of\s+the\s+readings\s+of\s+O10","",s)
sub("""    RTs above 6,999 ms removed (M9). Reproduced when both coefficients are within tolerance and
    significant at p < .05.""","""    RTs above 6,999 ms removed (M9). Reproduced when both coefficients are within tolerance and
    significant at p < .05, under one of the readings of O8.""")
sub("""more, not reproduced when p < .05. The coefficient and both means are given.""","""more, not reproduced when p < .05. The coefficient and both means are given. It is judged with all
    trials, and reading (b) of O8 is shown as a variant.""")
s=s.replace("refers to its OSF results, which were not read.","refers to its OSF results, whose report was not read; the script fits the models of M8.")
open(p,'w').write(s)
E
python3 $TMPDIR/ed.py && python tools/claims_check.py claims/taylor-2026.yaml paper/10.1162-nol.a.248.txt
grep -nE '—|\brather\b|O11|O12|O10' claims/taylor-2026.yaml; sed -n 12,150p claims/taylor-2026.yaml
python3 -c "
import yaml
for x in yaml.safe_load(open('claims/taylor-2026.yaml'))['claims']:
  if 'scanner' in x['id'] or 'test' in x['id'] or 'search' in x['id']: print(x['id'],'|',x['criterion'])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/taylor-2026.yaml`. It has 32 claims, and the quote checker reports 0 problems.

**Text read**
- **Paper:** the PubMed Central full text (PMC13200069), with Methods, legends and Table 1.
- **Supplement:** the 12-page PDF, with Supplemental Figures 1 and 2 and Tables 1 to 4.
- **Code:** two R scripts, the imaging pipeline diagram and the readme from OSF `nujm3`, pinned by sha256. I did not open the dataset, the behavioural data or the rendered HTML reports.

**Claims**

| | Count |
|---|---|
| Claims with a quote | 32 |
| Claims with a criterion | 32 |
| Claims with statistics | 27 |
| Claims with expected values | 18 |

- **By data source:** 9 claims use the dataset alone, and 5 also need the region of interest (ROI) masks on OSF. The other 18 rest on behavioural data that the paper places on OSF.

**Details left open, with the readings named**
- **Box-car duration:** one per trial or one per block.
- **Excluded runs:** they are not identified, so movement over 2 mm is read per axis or as Euclidean length. The participant who slept is not named either.
- **Combining runs:** contrasts averaged or summed when runs are missing.
- **Grey matter masks:** applied or not. The pipeline diagram favours not.
- **ROI value:** the mean of the contrast images, or a model refitted to the ROI time course.
- **Test accuracy and d-prime:** outlier trials kept or dropped. The Methods and the code differ.
- **In-scanner behaviour:** all runs, or only those used for imaging.
- **Wording:** "bilateral", "deactivated", "early in training" and "very similar" each have readings in their claims.

**Inconsistencies for the second reader**
- **Accuracy interactions:** the paper says the logographic system improved more slowly in reading aloud and comprehension. The printed coefficients (-0.34 and -0.11) mean the opposite on the logit scale. Those claims are judged on the coefficients.
- **Table 1 p-values:** they are labelled Bonferroni corrected, but .005 and the anterior fusiform < .001 match uncorrected one-sided values.
- **`Sem` in the code:** it indexes system and pseudoword frame, not the word's meaning. The criteria follow the code, with meaning as a variant.
- **Symbol sets:** the OSF readme ties each symbol set to one system, while the Methods say they were counterbalanced.

**Missing from the paper**
- There is no script for the first-level, group or ROI imaging analysis.
- The images of Figures 1 to 4 were not supplied; no claim needed a value from them.
- The three search tasks have no numbers in the paper, so their claims are judged on direction and significance.

## End of run

31 turns, 7 minutes, $2.25 at API prices, result: success.
