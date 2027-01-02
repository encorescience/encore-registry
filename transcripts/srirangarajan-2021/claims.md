# srirangarajan-2021 · claims · run 53055377133

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; head -20 paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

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
ls -la paper claims; wc paper/*.txt; for f in paper/*.txt; do echo "== $f"; head -c 1500 "$f"; done; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 488 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; ls papers/datasets | grep -i srir; cat papers/datasets/srir* 2>/dev/null; grep -ril ds003858 --include=*.yaml --include=*.md --include=*.json . | head; ls claims | grep -i srir
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2021.118617.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s && cd $TMPDIR/s && unzip -oq "$OLDPWD/paper/10.1016-j.neuroimage.2021.118617.supp-NIHMS1756243-supplement-1.docx" && ls -la word word/media; cd "$OLDPWD"; python3 -I - "$TMPDIR/s/word/document.xml" "$TMPDIR/supp.txt" <<'E'
import re,sys,html
x=open(sys.argv[1],encoding='utf8').read()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:p>|</w:tr>','\n',x);x=re.sub(r'<w:tab/>','\t',x)
x=html.unescape(re.sub(r'<[^>]+>','',x));open(sys.argv[2],'w').write(x)
E
wc $TMPDIR/supp.txt; cat papers/match/openneuro-ds003858.yaml; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -v '^\s*$' $TMPDIR/supp.txt | cut -c1-1500 | tail -90; which convert ffmpeg; python3 -c "import PIL; print(PIL.__version__)"
```

```
Exit code 1
 | 0.02 (0.09)
 | 
 | 
 | 
 | 
 | 
 | 
Anterior Insula
 | +$5 gain anticipation
 | 0.18 (0.08)
 | 0.20 (0.09)
 | 0.19 (0.07)
 | 
 | +$0 gain anticipation
 | -0.01 (0.06)
 | 0.04 (0.05)
 | 0.03 (0.06)
 | 
 | 
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 60 "https://api.osf.io/v2/nodes/pef8g/files/osfstorage/?view_only=00b685575429453991f2552fb175e8c0" | head -c 6000; echo; curl -sS -m 60 "https://api.osf.io/v2/nodes/pef8g/?view_only=00b685575429453991f2552fb175e8c0" | head -c 2500; echo; curl -sSL -m 60 "https://aspredicted.org/blind.php?x=df4a9f" | sed 's/<[^>]*>//g' | grep -v '^\s*$' | head -80
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,sys,urllib.request
q="view_only=00b685575429453991f2552fb175e8c0"
def ls(u,d=0):
    while u:
        j=json.load(urllib.request.urlopen(u,timeout=60))
        for f in j['data']:
            a=f['attributes'];print(a['materialized_path'],a['size'],a['date_modified'],a['path'],sep='\t')
            if a['kind']=='folder' and d<5: ls(f['relationships']['files']['links']['related']['href'],d+1)
        u=j['links'].get('next')
ls("https://api.osf.io/v2/nodes/pef8g/files/osfstorage/60907a1319183d02f654f278/?page[size]=100&"+q)
E
python3 $TMPDIR/ls.py | tee $TMPDIR/code.tsv
```

```
/code/Figure3B_timecourse_plots.Rmd	8225	2021-05-04T00:11:50.247673	/609091465533b40326e1c89a
/code/Figure5_mediation.Rmd	3208	2021-05-04T00:11:51.148409	/6090914719183d03005505e9
/code/Figure3B_timecourse_stats.Rmd	12303	2021-05-04T00:11:52.123638	/609091485533b40326e1c8aa
/code/Figure3A_effectSize_VOIcomparison.Rmd	5321	2021-10-10T06:45:02.028624	/61628bed92a27001522bf7fc
```

**Agent calls Bash**

```bash
n=$(grep -n 'Table S2' $TMPDIR/supp.txt | cut -d: -f1); echo "$n"; grep -v '^\s*$' $TMPDIR/supp.txt | grep -vE '^ \| $' | cut -c1-700 | head -210
```

```
196
Table S1. Studies excluded from the meta-analysis.
Study
 | Year
 | Reason for exclusion
Dillon et al.
 | 2010
 | No t or z-values
Alves et al. 
 | 2010
 | Only placebo and treatment condition (no true controls)
Andrews et al.
 | 2011
 | Contrast not available: only group differences
Jia et al. 
 | 2011
 | Contrast not available: only group differences
Figee et al.
 | 2011
 | No t or z-values
[... 191 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && while IFS=$'\t' read -r p s d id; do f=code/$(basename "$p"); curl -sSL -m 60 -o "$f" "https://files.osf.io/v1/resources/pef8g/providers/osfstorage$id?view_only=00b685575429453991f2552fb175e8c0"; done < code.tsv; sha256sum code/*; for f in code/*A_eff* code/*stats* code/*med*; do echo "=== $f"; cat "$f"; done
```

**Agent calls Bash**

```bash
sleep 8; cat $TMPDIR/code/*plots*
```

Result: the fetched text is not kept.

````
---
title: "Direct comparison of MB1, MB4, & MB8: Timecourse plots"
author: "Leili Mortazavi"
date: "3/5/2021"
output: html_document
---

This script plots VOI timecourse activity.

```{r packages}
library(readr)
library(tidyverse)
```


```{r included subjects}
SUBJECTS = c("cc210223",
             "db210304", "js210308", 
             "mj210309", "jr210310", "hj210311", "dp210312", "sp210311",
             "sw210315", "mz210315", "ms210317",
[... 205 more lines not kept]
````

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install pillow 2>&1 | tail -2; cat > conv.py <<'E'
import sys
from PIL import Image
for i in range(1,7):
    im=Image.open(f"{sys.argv[1]}/image{i}.tiff").convert("RGB");print(i,im.size);im.thumbnail((1600,1600));im.save(f"{sys.argv[2]}/f{i}.png")
E
v/bin/python -I conv.py s/word/media .; grep -o 'Target="media[^"]*"\|Id="[^"]*" Type="[^"]*image"' s/word/_rels/document.xml.rels | head -20
```

**Agent calls Bash**

```bash
f=$(ls -t claims/*.yaml | head -400 | xargs grep -l 'archive: openneuro\|elsewhere' | head -3); echo $f; grep -h -B1 -A2 'where:' claims/*.yaml | head -40; head -70 claims/aminoff-2015.yaml
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1 (1176, 3000)
2 (1430, 1192)
3 (1602, 903)
4 (1431, 803)
5 (1429, 131)
6 (1431, 803)
Id="rId8" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
Target="media/image5.tiff"
Id="rId7" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
Target="media/image4.tiff"
Id="rId6" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
Target="media/image3.tiff"
Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
Target="media/image2.tiff"
Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
Target="media/image1.tiff"
Id="rId9" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"
Target="media/image6.tiff"
[... 1 more lines not kept]
```

```
claims/zynudheen-2026.yaml claims/zhuang-2025.yaml claims/zhong-2026.yaml
  data: elsewhere
  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)
  expected:
  - quantity: Group B participants
--
  data: elsewhere
  where: The bead widths are in the paper's S1 Data (sheet Figure S2; under paper/ as the .s037.xlsx
    supplement); the paper deposits no bead recordings in CRCNS fly-1.
  expected:
--
  data: elsewhere
  where: Two-photon data of reference 26 (Mann and colleagues); the extracted text gives no
    archive or identifier, and the reference list is missing from it.
  expected:
--
  data: elsewhere
  where: NCBI SRA BioProject PRJNA1204452; NCBI TSA GLBY01000000
  expected:
  - quantity: transcripts in the assembly
[... 91 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f4.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/mk.py <<'E'
import sys, yaml
HEAD = '''# Claims for Srirangarajan, Mortazavi, Bortolini, Moll & Knutson (2021), "Multi-band FMRI compromises
# detection of mesolimbic reward responses", NeuroImage, doi:10.1016/j.neuroimage.2021.118617, tested on
# OpenNeuro dataset ds003858.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC8626533, JATS XML flattened to text), with
# Methods, figure legends and Tables 1 to 3, and the supplement (NIHMS1756243-supplement-1.docx) with
# Tables S1 and S2 and the images of Figures S1 to S5. Not supplied: the images of Figures 1 to 5, so no
# value was read from them. The preregistration (aspredicted.org, x=df4a9f) could not be opened, as the
# site asks for a browser check; the Methods state its power analysis and exclusion criteria.
# Code read: OSF project pef8g, folder code, four R Markdown files. OSF has no commits; the files are
# dated 2021-05-04 (Figure3B_timecourse_plots.Rmd, Figure3B_timecourse_stats.Rmd, Figure5_mediation.Rmd)
# and 2021-10-10 (Figure3A_effectSize_VOIcomparison.Rmd). They plot and test summary tables. The code that
# preprocessed the images, extracted the VOIs, computed the effect sizes, made the whole-brain maps,
# filtered the data or ran the meta-analysis is not there. The project's data folder was not opened.
# Seen of the dataset: no data and no file listing. The registry's record of the match between paper and
# dataset (papers/match/openneuro-ds003858.yaml) was read.
#
# Data the paper used.
# - Direct comparison: 19 people scanned, 3 excluded for motion and 4 for a faulty button box, 12 analysed.
#   Each did three runs of the Monetary Incentive Delay (MID) task in one session, one per protocol, in
#   counterbalanced order. MB1: TR 2 s, flip 77, 41 slices. MB4: TR 0.5 s, flip 42, 32 slices. MB8: TR
#   0.5 s, flip 42, 41 slices. All at 3 T (GE), TE 25 ms, 3.4 mm voxels. One T1-weighted image each.
# - Task run: 72 trials, 12 each of +$5, +$1, +$0, -$5, -$1, -$0. From trial onset: cue 0 to 2 s, fixation
#   2 to 4 s, target between 4 and 4.5 s, outcome 6 to 8 s, then an interval of 2, 4 or 6 s. Hits are held
#   near 66%. 864 s per run.
# - Meta-analysis: 44 samples from published MID studies, 35 single-band and 9 multi-band (Table 2). These
#   are not recordings of the paper; their claims are marked data elsewhere.
#
# Shared methods, cited in the criteria by letter.
# M1 Preprocessing (Methods, Data preprocessing), in AFNI: drop the first 12 s (6 volumes at MB1, 24 at MB4
#    and MB8); slice timing correction; motion correction; 4 mm FWHM smoothing; percent signal change per
#    voxel over the run; high-pass filter at 1 cycle per 90 s (0.011 Hz); affine alignment to the
#    anatomical image and to MNI space (mni_icbm152_t1_tal_nlin_asym_09a), transformations concatenated.
# M2 VOIs (Methods, Data analysis): bilateral NAcc (CIT168 atlas); bilateral AIns (Brainnetome labels 167 and
#    168); bilateral MPFC (8 mm diameter spheres at MNI +/-5, 50, -1); bilateral V1 (HCP MMP 1.0); left M1
#    (AFNI TT_Daemon left precentral gyrus, moved to MNI). The signal is averaged over the VOI.
# M3 Exclusions (Methods, Data analysis): volumes displaced by more than 1 mm from the one before, and values
#    beyond three standard deviations.
# M4 Windows (Methods, Data analysis): anticipation is seconds 0 to 4 after trial onset and outcome seconds
#    6 to 8, each shifted by 6 s of haemodynamic lag, so 6 to 10 s and 12 to 14 s. The plotting code
#    shades 5.5 to 9.5 s and 11.9 to 13.9 s, which holds the samples from 6 s up to but not including 10 s
#    and from 12 s up to but not including 14 s. That sampling is used.
# M5 Contrasts. Anticipation: mean over the window of all +$5 trials minus all +$0 trials (Methods; code,
#    gainant_mean minus nongainant_mean). Outcome: the text says "gain versus nongain outcome", which can be
#    read as +$5 against +$0 trials or as winning against not winning. The code settles it as hits minus
#    misses (gainhit_mean minus gainmiss_mean), and its plot uses +$5 trials only. That is followed; the
#    other readings are in O3.
# M6 Test across protocols (code, Figure3A_effectSize_VOIcomparison.Rmd): per VOI, a linear mixed model of
#    the per-subject contrast, contrast ~ 1 + mb + order + (1|subject), with mb a number (1, 4, 8), 36
#    values from 12 subjects; the p-value of mb is from the likelihood ratio test against the model
#    without mb (R anova, which refits by maximum likelihood).
#    The "std. beta" values of the text are read as the t values of the coefficients: several are far
#    above 1 in size, and Figure S3B prints pairs (-3.07 with 0.002, -2.66 with 0.008) that fit a normal test
#    of a t value. They are recorded under statistics and are compared, not required.
# M7 TSNR (Methods, Data analysis, last paragraph): mean over standard deviation of the unmodeled series
#    (slice timing, motion correction and smoothing only) over the first 100 volumes of each scan.
#    Downsampled TSNR: every four multi-band volumes averaged first, to 2 s; over the entire scan (Figure
#    S4 legend). Maps are moved to MNI space before group tests.
# M8 Task model (Methods, Data analysis): AFNI 3dREMLfit in native space with four contrast regressors (gain
#    against nongain anticipation, gain against nongain outcome, loss against nonloss anticipation,
#    nonloss against loss outcome), two unit regressors for the anticipation and outcome phases, six motion
#    parameters, mean CSF and white matter signals; single gamma haemodynamic response.
# M9 Group maps (Methods, Data analysis): AFNI 3dANOVA2, multi-band factor fixed and subject random, with
#    the contrasts MB4 minus MB1 and MB8 minus MB1 (panels of Figure S4).
#
# Details the paper and its code leave open, with the readings the text allows.
# O1 Group Cohen's d. No formula is given and the code reads d from a table. Readings: (a) difference of
#    the two condition means over the root mean square of their two standard deviations across subjects;
#    (b) mean of the paired differences over their standard deviation. Table S2 supports (a): its
#    rounded means and SDs give about 1.96, 1.83 and 1.24 for the NAcc, where the paper prints 1.98,
#    1.77 and 1.21.
# O2 Per-subject d, the outcome of the mediation (code column gvnant_d). No formula. Readings: difference of
#    the two condition means in a run over the pooled standard deviation of (a) the single samples in the
#    window, over trials and volumes; (b) the trial averages over the window.
# O3 Outcome contrast. Main: +$5 hits minus +$5 misses (M5). Other readings: +$5 hits minus +$0 hits; all
#    +$5 trials minus all +$0 trials.
# O4 Order covariate. The code names a column "order" and does not say how it is coded. Readings: position
#    of the run in the session (1, 2, 3) (a) as a number, (b) as a category.
# O5 Three standard deviation rule. Not said over what. Readings: (a) over each run's VOI time course; (b)
#    over all subjects' values for the VOI and protocol.
# O6 The 1 mm rule. Readings: (a) Euclidean norm of the volume to volume differences of the six motion
#    parameters; (b) any one translation.
# O7 First 100 volumes. Readings: (a) after the 12 s of calibration volumes are dropped; (b) from the first
#    volume. Either way it is 200 s at MB1 and 50 s at MB4 and MB8.
# O8 Detrending before TSNR. The Methods do not mention it; the mediation code uses a column named
#    mean/sd_detrend. So TSNR without detrending for the maps, detrended for the mediation, each with the
#    other as a variant. The order of the trend is not given; a linear trend is used as a standard choice.
# O9 NAcc mask. The CIT168 atlas is probabilistic and no cut is given. Readings: (a) every voxel most likely
#    to be NAcc; (b) probability above 0.5.
# O10 Standard choices that should not change an outcome: the AFNI program and interpolation for each step
#    of M1, the filter implementation, the regridding of VOIs to 3.4 mm, faces-touching clusters.
# For findings that are present, a claim is reproduced when it holds under one combination of these readings
# and every combination run is shown. For claims of absence the first reading of each decides.
'''
WT="Table 2 of the paper prints each study's effect size, standard error and covariates; the paper says all its data are in OSF project pef8g (osf.io/pef8g)."
D="Results, Direct comparison of original data, paragraph "
M="Results, Meta-analysis of historical data, paragraph "
def E(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u: d['unit']=u
    return d
def S(p=None,rel=None,about=None,test=None,stat=None,ci=None,n=None):
    d={}
    if about: d['about']=about
    if test: d['test']=test
    if stat: d['statistic']=stat
    if p is not None: d['p']=p
    if rel: d['p_relation']=rel
    if ci: d['ci']=ci
    if n: d['n']=n
    return d
LM="linear mixed model, effect of multi-band factor"
C=[]
def add(id,statement,source,quote=None,**k):
    d=dict(id=id,statement=statement,source=source)
    if quote: d['quote']=quote
    d.update(k); C.append(d)

add("fig1-nacc-single-vs-multi","Across published MID studies, peak NAcc effect sizes for gain versus nongain anticipation are larger in single-band studies (weighted mean d 2.39) than in multi-band studies (0.64).",
 M+"2; Figure 1, left; Table 2",
 "peak NAcc responses for gain versus nongain anticipation contrasts in single-band studies (weighted mean d = 2.39) were significantly larger than those in multi-band studies (weighted mean d = 0.64; t (42)=4.16, p <0.001)",
 statistics=[S(.001,"<",test="t-test, single-band against multi-band studies",stat="t(42) = 4.16",n="44 samples, 35 single-band and 9 multi-band")],
 expected=[E("weighted mean d, single-band",2.39,.239),E("weighted mean d, multi-band",.64,.064)],
 data="elsewhere",where=WT,
 criterion="From Table 2, the weighted mean of the gain versus nongain anticipation effect sizes in each group. The weights are not stated. Standard errors are 1 over the square root of n (Results, Meta-analysis, paragraph 1) and a fixed effects model is named for the funnel plots (Methods, Meta-analysis), so the readings are (a) inverse variance weights, the same as weighting by n, and (b) random effects weights. The test has 42 degrees of freedom, so it compares 44 values in two groups; readings (a) unweighted t-test with equal variances, (b) regression on band weighted by inverse variance. Reproduced when both means are within tolerance and the test gives p < 0.05 with single-band higher; partially reproduced when only the test holds.")
add("fig1-mpfc-single-vs-multi","Peak MPFC effect sizes for gain versus nongain outcomes are larger in single-band studies (weighted mean d 1.47) than in the one multi-band study that reports them (0.44).",
 M+"2; Figure 1, right; Table 2",
 "peak MPFC responses for gain versus nongain outcomes in single-band studies (weighted mean d = 1.47) were larger than in the multi-band study (single study d = 0.44)",
 expected=[E("weighted mean d, single-band",1.47,.147),E("d of the multi-band study",.44,.044)],
 data="elsewhere",where=WT,
 criterion="From the gain versus nongain outcome columns of Table 2, weighted as in fig1-nacc-single-vs-multi. Table 2 labels some outcome peaks ACC, VMPFC or Ant.Orb.Gyrus. Readings (a) all rows with an outcome effect size, (b) rows labelled MPFC or VMPFC only. Reproduced when both values are within tolerance under one reading. The paper reports no test.")
add("fig2-publication-bias","Effect size is associated with standard error in both groups of studies, more strongly in multi-band than in single-band studies, so publication bias does not explain the smaller multi-band effects.",
 M+"3; Figure 2",
 "although single-band studies showed some evidence of association ( z = 2.64, p = 0.0083), multi-band studies showed even stronger evidence ( z = 5.64, p <0.0001), and that the difference between multi-band and single-band associations was significant ( z = 3.00, p <0.01)",
 statistics=[S(.0083,about="single-band studies",test="Egger regression test",stat="z = 2.64"),S(.0001,"<",about="multi-band studies",test="Egger regression test",stat="z = 5.64"),S(.01,"<",about="multi-band against single-band association",stat="z = 3.00")],
 data="elsewhere",where=WT,
 criterion="Egger regression of effect size on standard error with a fixed effects model in the R package metafor (Methods, Meta-analysis), for each group on the anticipation columns of Table 2. How the two associations are compared is not stated. Readings (a) the difference of the two z values, which the printed 3.00 equals (5.64 minus 2.64), (b) the difference of the two slopes over its standard error. Reproduced when both groups have a positive association at p < 0.05, the multi-band z is the larger, and the difference has p < 0.05 under one reading; partially reproduced when all but the last hold.")
add("meta-brand-field-strength","NAcc effect sizes for gain versus nongain anticipation do not differ with scanner brand or field strength.",
 M+"4",
 "peak NAcc responses to gain versus nongain anticipation did not significantly differ as a function of scanner brand (Siemens d = 2.38±0.18 versus GE d = 2.45±0.24 versus Philips d = 2.34±0.45, F (2,41)=2.15, p = 0.13) or field strength (1.5 T d = 2.46±0.16 versus 3.0 T d = 2.38±0.17, t (42)=0.25, p = 0.80)",
 statistics=[S(.13,about="scanner brand",test="ANOVA",stat="F(2,41) = 2.15"),S(.80,about="field strength",test="t-test",stat="t(42) = 0.25")],
 expected=[E("mean d, Siemens",2.38,.18),E("mean d, GE",2.45,.24),E("mean d, Philips",2.34,.45),E("mean d, 1.5 T",2.46,.16),E("mean d, 3.0 T",2.38,.17)],
 data="elsewhere",where=WT,
 criterion="A claim of absence, judged on the paper's tests over the 44 rows of Table 2, a one-way ANOVA on brand and a t-test on field strength, unweighted as the degrees of freedom suggest. Reproduced when neither has p < 0.05. The group means are compared with the printed ones, with the printed spread as tolerance, and do not decide the claim.")
add("meta-peak-location","Peak coordinates in the ventral striatum do not differ between single-band and multi-band studies in x, y or z.",
 M+"4",
 "peak coordinates for single-band versus multi-band studies did not differ in x ( t (42)=0.67, p = 0. 51), y ( t (42)=−0.22, p = 0. 83), or z ( t (42)=−0.73, p = 0.47) coordinates",
 statistics=[S(.51,about="x",test="t-test",stat="t(42) = 0.67"),S(.83,about="y",test="t-test",stat="t(42) = -0.22"),S(.47,about="z",test="t-test",stat="t(42) = -0.73")],
 data="elsewhere",where="The coordinates are not in Table 2 or the supplement; the paper says all its data are in OSF project pef8g (osf.io/pef8g).",
 criterion="A claim of absence, judged on t-tests with 42 degrees of freedom of each coordinate, single-band against multi-band. Reproduced when none has p < 0.05. Whether x was signed or absolute, and how Talairach and MNI coordinates were brought together, is not stated.")
add("meta-age-trend","Adolescent samples tend towards smaller NAcc effect sizes than adult samples (mean d 1.90 against 2.51), short of significance.",
 M+"5",
 "adolescent versus adult samples trended towards showing reduced NAcc gain versus nongain anticipation contrast peaks (adolescent d = 1.90±0.41 versus adult d = 2.51±0.13, t (42)=1.80; p = 0.08)",
 statistics=[S(.08,test="t-test",stat="t(42) = 1.80")],
 expected=[E("mean d, adolescents",1.90,.41),E("mean d, adults",2.51,.13)],
 data="elsewhere",where=WT,
 criterion="Unweighted t-test with equal variances over the 44 rows of Table 2, by its Subjects column. Tolerances are the printed spreads. Reproduced when both means are within tolerance and the test gives p between 0.05 and 0.10, the usual meaning of a trend and the range the printed value falls in; partially reproduced when the means are within tolerance only.")
add("meta-covariates","Larger effect sizes go with earlier publication, smaller samples and larger flip angles, and not with voxel size.",
 M+"5",
 "increases in publication date (standardized (std.) r =−0.42; t (42)=−2.98, p = 0.005) and number of subjects (std. r =−0.31; t (42)=−2.14, p = 0.038) were associated with decreased effect sizes, but that image acquisition flip angle (std. r = 0.36; t (42)=2.50, p = 0. 016) was associated with increased effect sizes. Voxel size, however, was not significantly associated with effect sizes as expected (std. r =−0.03; t (42)=−1.16, p = 0.252)",
 statistics=[S(.005,about="publication date",test="linear regression",stat="r = -0.42, t(42) = -2.98"),S(.038,about="number of subjects",test="linear regression",stat="r = -0.31, t(42) = -2.14"),S(.016,about="flip angle",test="linear regression",stat="r = 0.36, t(42) = 2.50"),S(.252,about="voxel size",test="linear regression",stat="r = -0.03, t(42) = -1.16")],
 expected=[E("r, publication date",-.42,.042),E("r, number of subjects",-.31,.031),E("r, flip angle",.36,.036)],
 data="elsewhere",where=WT,
 criterion="Separate simple regressions of the anticipation effect size on year, N, flip angle and voxel size (the volume column of Table 2), 44 rows, unweighted, since the printed r and t of the first three agree with an unweighted regression. Reproduced when the three coefficients are within tolerance with p < 0.05 and voxel size has p > 0.05; partially reproduced when the signs and significance hold for at least two of the three. The printed r and t for voxel size do not agree with each other (r = -0.03 at 42 degrees of freedom gives t near -0.2), so its r is not a target.")
add("table3-ancova-band","With age, publication date, sample size and flip angle in one model, only single-band versus multi-band scanning remains associated with the NAcc effect size.",
 M+"5; Table 3",
 "only variation in single-band versus multi-band scanning continued to be associated with NAcc response during gain versus nongain anticipation ( F (1,37)=7.68, p = 0.009; Table 3 )",
 statistics=[S(.009,about="band",test="ANCOVA, type III",stat="F(1,37) = 7.68"),S(.767,about="age",test="ANCOVA, type III",stat="F = 0.089"),S(.346,about="age by band",test="ANCOVA, type III",stat="F = 0.910"),S(.594,about="date",test="ANCOVA, type III",stat="F = 0.289"),S(.217,about="sample size",test="ANCOVA, type III",stat="F = 1.578"),S(.362,about="flip angle",test="ANCOVA, type III",stat="F = 0.851")],
 expected=[E("F for band",7.676,.768)],
 data="elsewhere",where=WT,
 criterion="ANCOVA with the terms of Table 3 (age group, band, age by band, date, sample size, flip angle), type III sums of squares, 37 residual degrees of freedom, on the 44 rows of Table 2. Sum-to-zero contrasts are used for the two factors, the usual choice for type III tests. Reproduced when band has p < 0.05 with F within tolerance and every other term has p > 0.05; partially reproduced when the pattern of significance holds and F is outside tolerance.")
add("meta-mb-factor","Within the nine multi-band studies, effect size falls with multi-band factor, but not significantly (r = -0.40).",
 M+"5",
 "the association of multi-band factor with NAcc gain versus nongain effect size was negative as predicted, but not significant (r(9) =−0.40, p = 0.28)",
 statistics=[S(.28,test="correlation",stat="r(9) = -0.40",n="9 multi-band studies")],
 expected=[E("correlation of multi-band factor with effect size",-.40,.04)],
 data="elsewhere",where=WT,
 criterion="Correlation over the nine multi-band rows of Table 2. The coefficient is not named. Readings (a) Pearson, whose p for r = -0.40 and n = 9 is the printed one, (b) Spearman. Reproduced when r is within tolerance and p > 0.05.")

CM="M1 to M5, "
add("fig3a-nacc-effect-size","In the same subjects, the NAcc effect size for large gain versus nongain anticipation falls from single-band (d 1.98) to MB4 (1.77) and MB8 (1.21).",
 D+"2; Figure 3A",
 "group contrasts revealed large or huge effect sizes for gain versus nongain anticipation contrasts in the NAcc VOI for single-band data, but significantly reduced effect sizes for multi-band scans (single-band: d = 1.98, SEM =0.11; MB4: d = 1.77, SEM =0.08; MB8: d = 1.21, SEM =0.05; std . ß =−3.00, p = 0.004)",
 statistics=[S(.004,test=LM,stat="std. beta = -3.00",n="12 subjects, three runs each")],
 expected=[E("Cohen's d, MB1",1.98,.11),E("Cohen's d, MB4",1.77,.08),E("Cohen's d, MB8",1.21,.05)],
 criterion=CM+"NAcc, anticipation contrast. Group d per protocol by the readings of O1; test of multi-band factor by M6 on the per-subject contrast (percent signal change), as the code does, with O4 to O6 and O9 open. Tolerances are the printed SEMs. Reproduced when multi-band factor has a negative coefficient with p < 0.05 and the three d values are within tolerance under one reading; partially reproduced when the test holds and d falls from MB1 to MB4 to MB8 but not all values are within tolerance; not reproduced when the test fails. The code's pairwise tests (MB1 with MB4, MB1 with MB8) are shown.")
add("fig3a-mpfc-effect-size","The MPFC effect size for gain versus nongain outcome is somewhat higher for single-band (d 1.44) than MB4 (1.09) and MB8 (0.88), but the difference is not significant.",
 D+"2; Figure 3A",
 "The effect size for gain versus nongain outcome contrasts in the MPFC VOI was also slightly higher for single-band than for multi-band scans, but this difference was not significant (single-band: d = 1.44, SEM =0.13, MB4: d = 1.09, SEM =0.15; MB8: d = 0.88, SEM =0.18; std . ß =−0.37, p = 0.70)",
 statistics=[S(.70,test=LM,stat="std. beta = -0.37",n="12 subjects, three runs each")],
 expected=[E("Cohen's d, MB1",1.44,.13),E("Cohen's d, MB4",1.09,.15),E("Cohen's d, MB8",.88,.18)],
 criterion=CM+"MPFC, outcome contrast as the code has it (+$5 hits minus +$5 misses). The absence is judged on the test of M6 with that contrast; the other contrasts of O3 are variants for the test and readings for the d values, computed by O1. Tolerances are the printed SEMs. Reproduced when multi-band factor has p > 0.05 and the three d values are within tolerance under one reading; partially reproduced when p > 0.05 and d is highest at MB1 but not all values are within tolerance; not reproduced when multi-band factor has p < 0.05.")
add("fig3a-control-vois","AIns, V1 and left M1 show large effect sizes (all d above 1.5) for gain versus nongain anticipation that do not differ significantly between single-band and multi-band scans.",
 D+"2; Figure 3A",
 "These control VOIs yielded large effect sizes which did not significantly differ between single-band and multi-band scans ( Fig. 3 ; all ds > 1.5, all std . ß values<1.82, all p -values >0.05)",
 statistics=[S(.05,">",about="each of AIns, V1 and left M1",test=LM,stat="std. beta < 1.82",n="12 subjects, three runs each")],
 criterion=CM+"AIns, V1 and left M1, anticipation contrast; group d by O1 for each VOI and protocol; test of M6 for each VOI, uncorrected as in the code. Reproduced when multi-band factor has p > 0.05 in all three VOIs and all nine d values exceed 1.5 under one reading of O1; partially reproduced when the three tests hold but some d is 1.5 or less, or when the test holds in two of the three VOIs; not reproduced otherwise. The supplement's model with filters finds an effect in V1 (figs3-scan-effect-persists).")
add("order-effects","Scan order has no significant effect on activity in the VOIs except in the AIns.",
 D+"2",
 "revealed no significant effects of order on brain activity, except for the AIns VOI ( std . ß =2.44, p = 0.016, all std . ß values for other VOIs <1.26, all other p -values >0.20)",
 statistics=[S(.016,about="AIns",test="linear mixed model, effect of order",stat="std. beta = 2.44"),S(.20,">",about="NAcc, MPFC, V1 and left M1",test="linear mixed model, effect of order",stat="std. beta < 1.26")],
 criterion="The order term of the models of M6, contrasts as in M5, with order as a number (O4, reading a), which a single coefficient per VOI implies; as a category it is a variant. The code prints t values and no p-value for order; readings for p are (a) a likelihood ratio test like that of multi-band factor, (b) a normal test of the t value. Reproduced when the AIns has p < 0.05 with a positive coefficient and the other four VOIs have p > 0.05; partially reproduced when the four hold and the AIns does not.")
add("fig3b-single-band-responses","In single-band scans, activity rises in NAcc, AIns, V1 and left M1 for gain versus nongain anticipation, and in MPFC for gain versus nongain outcome.",
 D+"3; Figure 3B",
 "visual inspection of the single-band activity time courses revealed the predicted increases in activity in the NAcc and AIns (as well as in primary visual and motor cortices) during gain versus nongain anticipation, and also in MPFC activity in response to gain versus nongain outcomes",
 criterion=CM+"MB1 runs. The paper judges by eye; the code that goes with the figure (Figure3B_timecourse_stats.Rmd) tests it, and that test is used. Per VOI, the mean of each of the two conditions per subject, value ~ condition + order + (1|subject), with a likelihood ratio test of condition. Reproduced when condition has p < 0.05 with gain higher in all five VOIs; partially reproduced in three or four; not reproduced below three or when the NAcc fails. The same tests at MB4 and MB8, also in the code, are shown.")
add("tables2-nacc-activity","NAcc activity during large gain anticipation is 0.19, 0.15 and 0.12 percent signal change at MB1, MB4 and MB8, and stays near zero (-0.01, 0.01, 0.02) during nongain anticipation.",
 "Supplement, Table S2, Nucleus Accumbens rows",
 inferred="Numbers from Table S2 of the supplement; no sentence of the paper states them. The table gives no unit; percent signal change is taken from the preprocessing and from the axis of Figure S2.",
 expected=[E("+$5 anticipation, MB1",.19,.035,"percent signal change"),E("+$5 anticipation, MB4",.15,.026,"percent signal change"),E("+$5 anticipation, MB8",.12,.020,"percent signal change"),E("+$0 anticipation, MB1",-.01,.023,"percent signal change"),E("+$0 anticipation, MB4",.01,.017,"percent signal change"),E("+$0 anticipation, MB8",.02,.026,"percent signal change")],
 criterion=CM+"NAcc, mean over the 12 subjects of each subject's mean in the anticipation window. Tolerances are the standard errors, the printed SD over the square root of 12, as the SD describes subjects and not the mean. Reproduced when all six values are within tolerance under one combination of O5, O6 and O9; partially reproduced when at least four are.")
add("figs1-high-frequency-peak","Mesolimbic time courses show high frequency oscillation, with a peak around 1 Hz in the periodograms.",
 D+"3; Figure S1",
 "high frequency oscillatory activity in the mesolimbic VOIs was also apparent ( Fig. 3B ). Inspection of periodograms of these regions’ activity confirmed a frequency peak around 1 Hz",
 criterion="The paper judges by inspection and gives no rule. Only the MB4 and MB8 runs, sampled at 2 Hz, reach 1 Hz. Periodogram of the NAcc time course of each run after M1. Figure S1 boxes the peaks it calls task-unrelated, all between about 0.7 and 1 Hz, in six subjects at MB4 and three at MB8. Readings (a) in the periodogram averaged over the 12 subjects, the highest power above 0.2 Hz (clear of the task band the figure marks near 0.1 Hz) lies between 0.7 and 1 Hz, (b) the same in single subjects. Reproduced when (a) holds at MB4 and MB8, partially reproduced when it holds at one of them or when (b) holds in at least six subjects at MB4 and three at MB8. This rule is an operational form of the inspection, so the outcome rests on an assumption.")
add("figs3-filtering-no-effect","Low-pass filtering at 0.25, 0.20 or 0.15 Hz does not significantly change the effects in any VOI.",
 D+"3; Figure S3",
 "low-pass filtering had no significant effect on findings in any region (all std . ßs < 0.33, all p -values > 0.70)",
 statistics=[S(.70,">",about="low-pass filter, each of five VOIs",test="linear mixed model, effect of low-pass filter",stat="std. beta < 0.33",n="12 subjects, 144 observations per VOI")],
 criterion="M1 to M5 repeated with a band-pass filter with the same high-pass and a low-pass of 0.25, 0.20 or 0.15 Hz (Methods, Data preprocessing). The model is read from the table in Figure S3B, per VOI, multi-band factor, low-pass filter and their product as fixed effects, subject as random intercept, 144 observations (12 subjects, 3 protocols, 4 filter settings). Its code is not in the OSF project. Open are the coding of the filter, one coefficient so a number, with (a) no filter as 0 and the cutoffs in Hz or (b) ordered levels 0 to 3; and the outcome, (a) the per-subject contrast as in M6 or (b) the per-subject d of O2, as the figure speaks of effect size. A claim of absence, judged with reading (a) of each; reproduced when the filter has p > 0.05 in all five VOIs, not reproduced when it has p < 0.05 in any. The p-value is a normal test of the t value, which the pairs printed in the table fit. The filter by protocol terms are shown (all p > 0.65 in the table).")
add("figs3-scan-effect-persists","With low-pass filtered data included, multi-band factor still lowers the gain versus nongain anticipation effect in NAcc and also in V1.",
 D+"3; Figure S3",
 "scan sequence continued to exert a main effect on NAcc ( std. ß =−3.07, p = 0.002) as well as V1",
 statistics=[S(.002,about="NAcc",test=LM,stat="std. beta = -3.07",n="12 subjects, 144 observations"),S(.008,about="V1",test=LM,stat="std. beta = -2.66",n="12 subjects, 144 observations")],
 criterion="The model of figs3-filtering-no-effect, with its open readings. Reproduced when multi-band factor has a negative coefficient with p < 0.05 in both NAcc and V1; partially reproduced when only in NAcc; not reproduced when not in NAcc. Figure S3B gives p of 0.087, 0.287 and 0.366 for M1, MPFC and AIns, shown beside the results.",
 depends_on=["figs3-filtering-no-effect"])

add("fig4-mean-and-sd-lower","Both the mean and the standard deviation of the raw signal are lower across the whole brain in multi-band than in single-band data.",
 D+"4; Figure 4, rows 1 and 2",
 "both the mean and standard deviation of the raw signal were lower across the whole brain in the multi-band data",
 criterion="Mean and standard deviation maps of the unmodeled data over the first 100 volumes (M7, O7), compared by M9. The paper gives no number, threshold or test statistic for this. Readings (a) the brain-mask average is lower at MB4 and at MB8 than at MB1, by the same mixed model on the averages at p < 0.05; (b) in the voxelwise maps, voxels significantly lower at p < 0.01 (the threshold in the Figure 4 legend) make up more than half of the brain. Only voxels covered by all three protocols count, as MB4 has 32 slices. Reproduced when one reading holds for both measures and both multi-band protocols; partially reproduced when it holds for one measure in both protocols, or for both measures in one protocol.")
add("fig4-tsnr-subcortical","Temporal signal-to-noise ratio is lower in multi-band than in single-band data specifically in subcortical regions that overlap the mesolimbic VOIs.",
 D+"4; Figure 4, row 3",
 "TSNR (calculated as the ratio of the mean over standard deviation over the first 100 vol ... was specifically lower in subcortical regions that overlapped with the mesolimbic VOIs",
 criterion="TSNR maps by M7 (O7, O8) and group contrasts by M9. The paper gives no threshold for this row and no test of specificity. Threshold p < 0.01, from the Figure 4 legend. Two parts. First, TSNR is lower in the NAcc at MB4 and MB8 than at MB1, as (a) significant voxels inside the VOI or (b) the VOI average by the mixed model of M6. Second, it is specific, as the share of voxels significantly lower is greater in the NAcc than in the paper's control VOIs V1 and left M1. Reproduced when both parts hold for MB4 and MB8; partially reproduced when the first holds for both and the second does not, or both hold for one protocol.")
add("figs4-downsampled-tsnr","TSNR per unit time, with multi-band data averaged to 2 s, is also lower in multi-band data in subcortical regions that overlap the mesolimbic VOIs.",
 D+"4; Figure S4",
 "or per unit time (in two second increments; Todd et al., 2016 ; Fig. S4 ) was specifically lower in subcortical regions that overlapped with the mesolimbic VOIs",
 criterion="As fig4-tsnr-subcortical, with the downsampled TSNR of M7 over the entire scan. The colour bars of Figure S4 are marked at Z of 2.58 and 3.29 (two-sided p of 0.01 and 0.001); 2.58 is used and 3.29 shown. Same rule for reproduced and partially reproduced.")
add("fig4-nacc-coefficient-not-lower","Gain versus nongain anticipation coefficients from the task model are not significantly lower in the NAcc in multi-band data.",
 D+"4; Figure 4, row 4",
 "In the modeled multi-band scan data, gain versus nongain anticipation contrast coefficients were not significantly lower in the NAcc",
 criterion="M1, M8 and M9, contrasts MB4 minus MB1 and MB8 minus MB1. A claim of absence, judged on the voxelwise maps at p < 0.01 with a cluster size of 4 (Figure 4 legend). The Methods say that t maps turned to Z scores went into the group analysis, while the figure and the Results speak of coefficients; the coefficient maps decide, as the claim is about them, and Z maps are a variant. Reproduced when no surviving cluster with lower multi-band coefficients overlaps the NAcc VOI in either contrast; not reproduced when one does. The VOI average difference and its test are given either way.")
add("fig4-residual-sd-larger","The standard deviation of the task model residuals is larger in multi-band data, particularly in mesolimbic regions.",
 D+"4; Figure 4, row 5",
 "the standard deviation of task fit residuals was larger, particularly in mesolimbic regions",
 criterion="M1, M8 and M9 on maps of the residual standard deviation. The Results call it the standard deviation of the regression residuals and the Figure 4 legend the standard deviation of the anticipation coefficient. Readings (a) standard deviation of the residuals of the fit, (b) standard error of the coefficient. The paper gives no threshold for this row; p < 0.01 is taken from the legend. Reproduced when, under one reading, the NAcc has a larger value at MB4 and MB8 than at MB1 (significant voxels in the VOI, or VOI average by the mixed model of M6 at p < 0.05), and the share of significantly larger voxels is greater in the NAcc than in V1 and left M1; partially reproduced when the first part holds for both protocols and the second does not, or both parts hold for one protocol.")

MED="Code, Figure5_mediation.Rmd. Per subject and run, NAcc TSNR averaged over the VOI, detrended (O8, O7), divided by 100 and centred; multi-band factor as a centred number; outcome the per-subject d of O2; "
add("fig5-mediation-paths","Multi-band factor lowers both the NAcc anticipation effect size and NAcc TSNR, and higher NAcc TSNR goes with a larger NAcc effect size.",
 D+"5; Figure 5",
 "Multi-band factor was associated with decreased effect size for NAcc gain versus nongain anticipation ( std.ß =−3.25, p <0.007) as well as with decreased NAcc TSNR ( std. ß =−7.48, p <0.00001). Further, NAcc TSNR was positively associated with NAcc gain versus nongain anticipation effect size ( std. ß =4.25, p <0.001)",
 statistics=[S(.007,"<",about="multi-band factor on effect size",test="linear mixed model",stat="std. beta = -3.25",n="12 subjects, three runs each"),S(.00001,"<",about="multi-band factor on TSNR",test="linear mixed model",stat="std. beta = -7.48",n="12 subjects, three runs each"),S(.001,"<",about="TSNR on effect size",test="linear mixed model",stat="std. beta = 4.25",n="12 subjects, three runs each")],
 criterion=MED+"three mixed models with order fixed (O4) and subject as random intercept, namely d on multi-band factor, TSNR on multi-band factor, and d on TSNR without multi-band factor. Each p is a likelihood ratio test against the model without the term. Reproduced when all three have p < 0.05 with signs negative, negative and positive; partially reproduced when two do; not reproduced otherwise.")
add("fig5-direct-effect","With NAcc TSNR controlled for, the association between multi-band factor and NAcc effect size shrinks and is no longer significant.",
 D+"5; Figure 5",
 "After statistically controlling for TSNR, the association between multi-band factor and NAcc gain versus nongain anticipation effect size was significantly diminished ( std. ß =−3.25, p <0.002) and rendered nonsignificant",
 statistics=[S(.002,"<",about="as printed in this sentence; the value is that of the total effect, not of the diminished one",test="linear mixed model",stat="std. beta = -3.25")],
 depends_on=["fig5-mediation-paths"],
 criterion=MED+"model d ~ multi-band factor + TSNR + order + (1|subject), with a likelihood ratio test of multi-band factor. A claim of absence, judged on that test. Reproduced when it has p > 0.05 and the t value is nearer zero than in the model without TSNR; not reproduced when p < 0.05. The sentence repeats the -3.25 of the total effect, so the text gives no value for the direct effect; Figure S5 gives -0.62 for the downsampled TSNR. If multi-band factor has no significant effect without TSNR, there is nothing to diminish and the claim is not reproduced.")
add("fig5-acme","NAcc TSNR fully mediates the association between multi-band factor and the NAcc effect size (average causal mediation effect -0.046, 88.54% of the total effect).",
 D+"5; Figure 5",
 "NAcc TSNR could fully mediate the association between multi-band factor and NAcc gain versus nongain anticipation effect size (average causal mediation effect: ß =−0.046, p = 0.017, 95% quasi-Bayesian Confidence Interval [−0.09, −0.01]), with the mediator accounting for 88.54% of the total effect",
 statistics=[S(.017,about="average causal mediation effect",test="causal mediation model, 3000 simulations",ci=dict(level=.95,low=-.09,high=-.01),n="12 subjects, three runs each")],
 expected=[E("average causal mediation effect per unit of multi-band factor",-.046,.036),E("share of the total effect mediated",88.54,8.854,"percent")],
 depends_on=["fig5-mediation-paths","fig5-direct-effect"],
 criterion=MED+"mediate() of the R package mediation 4.5.0 with 3000 simulations and seed 1371, mediator model TSNR ~ multi-band factor + order + (1|subject), outcome model d ~ multi-band factor + TSNR + order + (1|subject). The default treatment step of one unit of multi-band factor is used, as in the code. The tolerance of the effect keeps it inside the printed interval. Reproduced when the effect is negative with p < 0.05, both values are within tolerance and the direct effect is not significant; partially reproduced when the effect is negative with p < 0.05 but a value is outside tolerance or the direct effect is significant; not reproduced when p is 0.05 or more.")
add("figs5-downsampled-mediation","The mediation also holds when TSNR is computed per unit time from downsampled data.",
 D+"5; Figure S5",
 "Similar mediation results held using a different calculation of TSNR per unit time",
 criterion="As fig5-acme, with the downsampled TSNR of M7 as mediator. The code for this variant is not in the OSF project; that it was detrended and scaled in the same way is assumed, with no detrending as the other reading. Figure S5 prints -8.73 for multi-band factor on TSNR, 4.01 for TSNR on effect size, -3.25 for the total effect, -0.62 for the direct effect, and an average causal mediation effect of -0.04 with a 95% interval from -0.08 to -0.001, marked p < .05. Reproduced when the mediation effect is negative with p < 0.05 and lies inside that interval, and the direct effect has p > 0.05; partially reproduced when only the first of these holds; not reproduced when p is 0.05 or more.",
 statistics=[S(.05,"<",about="average causal mediation effect (Figure S5)",test="causal mediation model",n="12 subjects, three runs each")])

out=HEAD+yaml.safe_dump(dict(schema_version=2,paper="doi:10.1016/j.neuroimage.2021.118617",claims=C),sort_keys=False,allow_unicode=True,width=98)
open(sys.argv[1],"w").write(out)
print(len(C),*(sum(k in c for c in C) for k in("quote","inferred","statistics","expected","criterion")))
E
python3 $TMPDIR/mk.py claims/srirangarajan-2021.yaml && python tools/claims_check.py claims/srirangarajan-2021.yaml paper/10.1016-j.neuroimage.2021.118617.txt; grep -nE '—|\brather\b' claims/srirangarajan-2021.yaml; awk 'length>112' claims/srirangarajan-2021.yaml | head; git status --short; grep -c 'archive: openneuro' claims/aminoff-2015.yaml; for i in Multi-band single-band Single-band; do awk 'NR>225' paper/*.txt | grep -cx "$i"; done
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/srirangarajan-2021.yaml`. The quote checker passes with 0 problems.

**Text read**
- **Main text:** the PubMed Central full text (PMC8626533), with Methods, legends and Tables 1 to 3.
- **Supplement:** NIHMS1756243, Tables S1 and S2 and the images of Figures S1 to S5.
- **Code:** four R Markdown files in OSF project `pef8g`. I did not open that project's data folder or look at the dataset's data.

**Claims**

| | Count |
|---|---|
| Total | 27 |
| With a quote | 26 |
| With an `inferred` note (Table S2 values) | 1 |
| With statistics | 18 |
| With expected values | 11 |
| With a criterion | 27 |

Eighteen claims rest on the 12-subject experiment. Nine are meta-analysis claims, marked `data: elsewhere`.

**Points the code or supplement settled**
- The MPFC "gain versus nongain outcome" is +$5 hits minus +$5 misses.
- Multi-band factor is a numeric predictor, tested by likelihood ratio.
- The mediation uses detrended temporal signal-to-noise ratio (TSNR).
- I read the printed "std. ß" values as t values, so they are recorded but not required to match.

**Details left open, with the readings named**
- **Group Cohen's d:** condition SDs or paired-difference SD. Table S2 supports the first.
- **Per-subject d in the mediation:** SD over single samples or over trial averages.
- **Outcome contrast:** two alternatives to hits minus misses.
- **Run order:** a number or a category.
- **Three-SD rule:** per run or over all subjects.
- **1 mm motion rule:** combined motion or any one translation.
- **First 100 volumes:** before or after the calibration volumes are dropped.
- **Detrending before TSNR:** with or without, for the maps and the mediation.
- **NAcc mask:** most likely label or probability above 0.5.
- **Filter model:** coding of the filter, and contrast or d as the outcome.
- **Meta-analysis:** weighting, form of the band test, which outcome regions count, how the Egger slopes are compared, and type of correlation.
- **Findings judged by eye:** the 1 Hz peak and the Figure 4 maps have no stated rule. My rules for them are operational, so those outcomes rest on an assumption.

**Missing or inconsistent in the paper**
- The images of Figures 1 to 5 were not supplied, so no values were read from them.
- The preregistration page was behind a browser check and was not read.
- There is no code for preprocessing, effect sizes, whole-brain maps, filtering, downsampled mediation or the meta-analysis.
- The peak coordinates behind one meta-analysis claim are not in the paper or supplement.
- The sentence on the direct effect repeats the total effect (−3.25). Only Figure S5 gives a direct effect, −0.62, and that is for downsampled TSNR.
- The printed r and t for voxel size disagree, so that r is not a target.

## End of run

23 turns, 5 minutes, $1.76 at API prices, result: success.
