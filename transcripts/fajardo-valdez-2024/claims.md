# fajardo-valdez-2024 · claims · run 53161873777

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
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
grep -n "^#" docs/protocol.md; awk '/^## .*[Rr]eader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la paper claims | head -40; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 28500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/fajardo-valdez-2024.yaml; ls papers | head; grep -rl "ds004469" --include=*.yaml . | head; head -60 claims/alatorre-cruz-2022.yaml
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0295142
title: 'Functional correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights
  from task-based and resting-state fMRI'
datasets:
- archive: openneuro
  id: ds004469
  relation: primary
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
./papers/manifest.yaml
./papers/match/openneuro-ds004469.yaml
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; pdfinfo *s006.pdf | head -20; pdftotext -layout *s006.pdf - | head -150; unzip -p *s007.docx word/document.xml | sed 's/<\/w:p>/\n/g;s/<[^>]*>//g' | head -150; unzip -l *s007.docx
```

```
/bin/bash: line 1: pdfinfo: command not found
/bin/bash: line 1: pdftotext: command not found

Functional Correlates of cognitive performance and working memory in temporal lobe epilepsy: Insights from task-based and resting-state fMRI.

Response to Reviewers

We thank the two Reviewers for their overall positive feedback and appreciation of our work.

Reviewer #1 suggested the additon of information to the public data set, namely medication used by patients, and age of epilepsy onset. The new version of the data set now includes this information.

Reviewer #2 provided us with the following suggestions, which we have addressed in this version:

1.) The additional analyses investigating whether clinical factors like age at onset of seizures, age at time of study, birth sex and presence of HS impact the observed effects should be elaborated on in the Discussion.
We have included this in our Discussion (page 23), reproduced here:
When accounting for demographic and clinical variables, the majority of findings were reproduced with a similar magnitude and direction (S3 fig). A reduction in the effect was observed when adjusting for duration of illness and structural integrity of hippocampi (volume and presence of hippocampal sclerosis). Thus, these variables are an important source of variance that account for the observed  FC alterations in TLE patients. This effect was particularly noticeable in edges that involved ipsilateral hippocampus and ipsilateral medial temporal lobe nodes. Interestingly, adjusting for these covariates also revealed alterations in contralateral hippocampus-TPN edges. These alterations, as well as decreases of DMN-TPN anticorrelations may account for the cognitive deficits observed in the TLE group. 


2.) S2 Fig: The authors state that S2 Fig shows similar/ nearly identical results to Figure 2, however, no statistical results for S2 Fig are presented in the Figure or text/caption.
Statistical results were added to S2 Figure, as suggested.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone --depth 1 https://github.com/alffajardo/TLE2023_fMRI.git 2>&1 | tail -3; cd TLE2023_fMRI && git log -1 --format='%H %cd' && git ls-files | head -150 && du -sh .
```

```
Cloning into 'TLE2023_fMRI'...
d853302c3b186bf72331034d0c998080f443840f Wed Mar 13 19:20:00 2024 -0400
.DS_Store
README.md
zstat_maps/.DS_Store
zstat_maps/.Rhistory
zstat_maps/MNI152_T1_2mm.nii.gz
zstat_maps/RS-colorbars.png
zstat_maps/blue_red_colormap.png
zstat_maps/colorbars.R
zstat_maps/colormaps/1hot.cmap
zstat_maps/colormaps/1hot_iso.cmap
zstat_maps/colormaps/2winter.cmap
zstat_maps/colormaps/2winter_iso.cmap
zstat_maps/colormaps/3warm.cmap
zstat_maps/colormaps/3warm_iso.cmap
zstat_maps/colormaps/4cool.cmap
zstat_maps/colormaps/4cool_iso.cmap
zstat_maps/colormaps/5redyell.cmap
zstat_maps/colormaps/5redyell_iso.cmap
[... 134 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0295142.supp-pone.0295142.s006.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code/TLE2023_fMRI; git ls-files | tail -n +150; cat README.md; for f in zstat_maps/fig*/params.txt zstat_maps/fig6C/RS-sternberg_figures.R zstat_maps/colorbars.R zstat_maps/.Rhistory; do echo "=== $f"; head -c 5000 $f; done; python3 -c "import numpy,nibabel,scipy;print('ok')"; python3 -c "import numpy;print('np')"; python3 -c "import pypdf"; git ls-remote --heads origin
```

```
zstat_maps/figS6_glm/VWMI.html
zstat_maps/figS6_glm/VWMI.nii.gz
zstat_maps/figS6_glm/WMI.html
zstat_maps/rs-analysis_templates/all_array.nii.gz
zstat_maps/rs-analysis_templates/all_rois_4mm_lm.nii.gz
zstat_maps/rs-analysis_templates/example_fc_mat.png
zstat_maps/rs-analysis_templates/fc_matrices.html
zstat_maps/rs-analysis_templates/fc_template_thr.html
zstat_maps/rs-analysis_templates/fc_template_thr.nii.gz
zstat_maps/rs-analysis_templates/negative_fc.nii.gz
zstat_maps/rs-analysis_templates/params.txt
zstat_maps/rs-analysis_templates/params_all_array.txt
zstat_maps/rs-analysis_templates/positive_fc.nii.gz
zstat_maps/rs-analysis_templates/prueba.txt
zstat_maps/winter.csv

<div align="center">

  <img src="https://www.roadtrafficsigns.com/img/lg/K/Under-Construction-Sign-K-7181.gif" width="85" height="85" />
</div>
[... 489 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import gzip,struct,array,sys,os,collections
def load(f):
    b=gzip.open(f).read()
    e='<' if struct.unpack('<i',b[:4])[0]==348 else '>'
    d=struct.unpack(e+'8h',b[40:56]);dt=struct.unpack(e+'h',b[70:72])[0];vo=int(struct.unpack(e+'f',b[108:112])[0])
    sl,it=struct.unpack(e+'2f',b[112:120])
    S=[struct.unpack(e+'4f',b[280+16*i:296+16*i]) for i in range(3)]
    c={2:'B',4:'h',8:'i',16:'f',64:'d'}[dt];a=array.array(c);n=1
    for k in d[1:1+d[0]]: n*=k
    a.frombytes(b[vo:vo+n*a.itemsize])
    if e=='>':a.byteswap()
    if sl not in(0,1) or (sl and it): a=[x*sl+it for x in a]
    return d[1:1+d[0]],S,a
for f in sys.argv[2:]:
    thr=float(sys.argv[1]);d,S,a=load(f);nx,ny,nz=d[:3]
    v={i:x for i,x in enumerate(a[:nx*ny*nz]) if x==x and abs(x)>thr}
    print('##',os.path.basename(f),d,'n>thr',len(v),'range',min(a),max(a), 'sform x',S[0])
    seen=set();cl=[]
    for s in v:
        if s in seen: continue
        q=[s];seen.add(s);m=[]
        while q:
            i=q.pop();m.append(i);x,y,z=i%nx,i//nx%ny,i//nx//ny
            for dx in(-1,0,1):
             for dy in(-1,0,1):
              for dz in(-1,0,1):
                X,Y,Z=x+dx,y+dy,z+dz
                if 0<=X<nx and 0<=Y<ny and 0<=Z<nz:
                    j=X+nx*(Y+ny*Z)
                    if j in v and j not in seen and v[j]*v[s]>0: seen.add(j);q.append(j)
        cl.append(m)
    cl.sort(key=len,reverse=True)
    def mm(i):
        p=(i%nx,i//nx%ny,i//nx//ny,1);return tuple(round(sum(S[r][k]*p[k] for k in range(4))) for r in range(3))
    for m in cl[:12]:
        p=max(m,key=lambda i:abs(v[i]));cs=[mm(i) for i in m];print(len(m),round(v[p],3),mm(p),'cog',[round(sum(c[k] for c in cs)/len(cs)) for k in range(3)])
E
cd $TMPDIR/code/TLE2023_fMRI/zstat_maps
python3 -I $TMPDIR/n.py 0.01 fig5C/zstat.nii.gz fig6A/*.nii.gz fig6B/*.nii.gz
python3 -I $TMPDIR/n.py 0.95 fig6C/group_stats/*.nii.gz fig6C/one_sample_stats/*.nii.gz
python3 -I $TMPDIR/n.py 0.01 figS6_glm/*.nii.gz
python3 -I $TMPDIR/n.py 0.5 rs-analysis_templates/all_rois*.nii.gz rs-analysis_templates/all_array.nii.gz
head -c 1500 rs-analysis_templates/params*.txt rs-analysis_templates/prueba.txt
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig && cd $TMPDIR/fig; for i in 001 002 003 004 005 006; do curl -sSL -m 60 -o g$i.png -w "$i %{http_code} %{content_type} %{size_download}\n" "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0295142.g$i"; done; for s in 001 002 003 004 005; do curl -sSL -m 120 -o s$s -w "s$s %{http_code} %{content_type} %{size_download}\n" "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0295142.s$s"; done; file *
```

```
## zstat.nii.gz (91, 109, 91) n>thr 10565 range 0.0 7.754279613494873 sform x (-2.0, 0.0, 0.0, 90.0)
3589 6.992 (-34, 16, 2) cog [-43, 19, 20]
1651 6.927 (-46, -50, 36) cog [-42, -52, 38]
1453 7.458 (-4, 0, 58) cog [-1, 10, 47]
1108 6.32 (32, 52, 8) cog [37, 44, 16]
859 7.754 (28, -74, 0) cog [29, -56, 5]
749 5.504 (46, -52, 36) cog [48, -51, 40]
499 6.335 (32, 16, 6) cog [38, 15, -1]
494 6.135 (-24, -78, -2) cog [-27, -61, 4]
76 4.217 (0, -50, -6) cog [0, -54, -7]
44 4.06 (-18, -4, 12) cog [-17, -2, 12]
43 4.207 (24, 46, -16) cog [26, 44, -18]
## sum_cors.nii.gz (91, 109, 91) n>thr 1435 range 0.0 7.0 sform x (2.0, 0.0, 0.0, -90.5)
453 7.0 (-42, -46, 52) cog [-44, -48, 45]
262 1.0 (54, -54, 38) cog [51, -45, 46]
254 7.0 (6, 14, 54) cog [4, 9, 53]
223 5.0 (-38, 32, 32) cog [-42, 31, 33]
95 1.0 (38, 44, 22) cog [44, 40, 29]
67 2.0 (-46, 4, 36) cog [-46, 2, 38]
47 1.0 (28, 42, -18) cog [28, 48, -14]
[... 197 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; which convert magick ffmpeg tiffutil node; python3 -c "import PIL;print(PIL.__version__)"; mkdir -p z; cd z; unzip -o -q ../s004; find . -type f | head -50; pip download pillow -d $TMPDIR/p 2>&1 | tail -1
```

**Agent calls Bash**

```bash
echo $TMPDIR
```

```
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL;print(PIL.__version__)
    ^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
./S4C_Fig.tif
./S4E_Fig.tif
./S4D_Fig.tif
Successfully downloaded pillow
Shell cwd was reset to
```

```
/tmp/claude-1001
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -m venv v && v/bin/pip -q install pillow 2>&1|tail -1; cat > c.py <<'E'
import sys,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
d=sys.argv[1]
for f in ['s001','s002','s003','s005','z/S4C_Fig.tif','z/S4D_Fig.tif','z/S4E_Fig.tif','g002.png','g003.png','g004.png','g005.png','g006.png']:
    im=Image.open(d+'/'+f).convert('RGB');print(f,im.size)
    im.save(d+'/full_'+os.path.basename(f).split('.')[0]+'.png')
    im.thumbnail((1900,1900));im.save(d+'/'+os.path.basename(f).split('.')[0]+'_v.png')
E
v/bin/python -I c.py $TMPDIR/fig
```

```
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
s001 (3000, 572)
s002 (1123, 529)
s003 (3000, 2047)
s005 (1123, 794)
z/S4C_Fig.tif (3000, 2331)
z/S4D_Fig.tif (3000, 2331)
z/S4E_Fig.tif (3000, 2121)
g002.png (1622, 1427)
g003.png (2027, 2336)
g004.png (2192, 1349)
g005.png (2155, 1741)
g006.png (1481, 1052)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g002_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g003_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g004_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g005_v.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g006_v.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s001_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s002_v.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s003_v.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/S4C_Fig_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/S4D_Fig_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s005_v.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > z.py <<'E'
from PIL import Image
d='/tmp/claude-1001/fig/'
im=Image.open(d+'full_s001.png');w,h=im.size
a=im.crop((0,120,1600,480));b=im.crop((1400,120,3000,480))
o=Image.new('RGB',(1600,720));o.paste(a,(0,0));o.paste(b,(0,360));o.save(d+'s1z.png')
im=Image.open(d+'full_s003.png');im.crop((0,1050,3000,1760)).resize((1950,462)).save(d+'s3z.png')
im=Image.open(d+'full_g003.png');im.crop((0,0,1130,930)).save(d+'f3z.png')
E
v/bin/python -I z.py
python3 -I - <<'E'
import runpy,sys
sys.argv=['n','99'];m=runpy.run_path('/tmp/claude-1001/n.py')
d,S,a=m['load']('/tmp/claude-1001/code/TLE2023_fMRI/zstat_maps/rs-analysis_templates/all_rois_4mm_lm.nii.gz')
nx,ny,nz=d[:3];g={}
for i,x in enumerate(a):
    if x: g.setdefault(round(x),[]).append((S[0][0]*(i%nx)+S[0][3],S[1][1]*(i//nx%ny)+S[1][3],S[2][2]*(i//nx//ny)+S[2][3]))
for k in sorted(g): print(k,len(g[k]),[round(sum(p[j] for p in g[k])/len(g[k]),1) for j in range(3)])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/S4E_Fig_v.png"
}
```

```
1 33 [-56.0, -62.0, 0.0]
2 33 [60.0, -54.0, -4.0]
3 33 [26.0, -16.0, -16.0]
4 33 [-28.0, -6.0, 52.0]
5 33 [-24.0, -18.0, -16.0]
6 33 [-18.0, -70.0, 50.0]
7 33 [14.0, -34.0, 44.0]
8 33 [18.0, -70.0, 54.0]
9 27 [61.5, -4.2, -15.9]
10 26 [-37.6, 41.6, 33.6]
11 33 [4.0, 12.0, 52.0]
12 30 [37.9, 45.7, 29.9]
13 29 [-61.7, -8.2, -14.0]
14 33 [-32.0, 16.0, 8.0]
15 33 [52.0, -60.0, 32.0]
16 32 [-61.9, -36.0, 38.0]
17 33 [62.0, -32.0, 42.0]
18 33 [-50.0, -66.0, 34.0]
19 33 [34.0, 18.0, 6.0]
20 33 [-8.0, -56.0, 26.0]
[... 2 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s1z.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s3z.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f3z.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls claims | grep -v yaml; grep -ln "elsewhere" claims/*.yaml | head -3; sed -n 60,260p claims/alatorre-cruz-2022.yaml
```

```
churchland-2010
fujimoto-2026
fujisawa-2008
gao-2025
gillon-2023
girardeau-2017
grosmark-2016
kauvar-2025
kim-2023
li-2015
li-2016
liu-2026
pakhomov-2023
scala-2021
semenov-2025
semenov-2026
silkuniene-2025
su-2026
watson-2016
yemini-2021
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/fajardo-valdez-2024.yaml <<'EOF'
# Claims for Fajardo-Valdez, Camacho-Tellez et al. (2024), "Functional correlates of cognitive
# performance and working memory in temporal lobe epilepsy: Insights from task-based and
# resting-state fMRI", PLOS ONE, doi:10.1371/journal.pone.0295142, on OPENNEURO:ds004469.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (version pilot-21).
#
# TEXT READ. The version of record as served by PubMed Central (PMC10936866, JATS), in
# paper/10.1371-journal.pone.0295142.txt: main text, Methods, Results, legends, Table 1. The two
# supplementary files supplied under paper/ (s006, s007) are the responses to reviewers. Figures 1 to 6 and
# the supporting figures S1 to S5 were not supplied; they were read from the journal's public
# site (figures g001 to g006, files s001 to s005). Numbers that are only in a figure are marked so.
#
# CODE READ. https://github.com/alffajardo/TLE2023_fMRI at commit
# d853302c3b186bf72331034d0c998080f443840f. Its README says it is under construction. It holds
# result maps in MNI space (zstat_maps/), the ROI template and two plotting scripts. It holds NO
# preprocessing, first-level, NBS, GLM, ANCOVA or behavioural code, although the paper says code
# for the statistical models is there. So the code settles only what its maps show, cited below.
# zstat_maps/rs-analysis_templates/all_array.nii.gz is a 21 x 21 x 46 array, by its size the
# connectivity matrices of the 46 resting-state subjects. Only its shape and range were seen here. A
# test that uses it uses data from outside the dataset, and its subject order is not given.
# The dataset's files were not looked at.
#
# DATA THE PAPER USED. 66 right-handed participants: 31 TLE patients (19 left, 12 right, 17 with
# mesial temporal sclerosis) and 35 controls. Per subject:
# - nine cognitive indexes from WAIS-IV (VCI, PR, PSI, WMI) and WMS-IV (VMI, VWMI, IMI, DMI, AMI).
#   The text calls them percentiles adjusted for age and education; Figure 2 plots them on a scale
#   of 70 to 103 and the scatter plots run from about 40 to 130, as index scores do;
# - resting-state fMRI, 200 volumes, TR 2 s, TE 30 ms, 34 slices, 2 x 2 x 3 mm, eyes closed;
# - task fMRI, 190 volumes, same parameters, Sternberg task: 12 trials; encoding 4 s (2, 4 or 6
#   digits), retention 10 s, retrieval 4 s, inter-trial period 18 s; correct responses, reaction time;
# - T1-weighted images, 1 mm; age, sex, side of focus, age at onset, MTS, hippocampal volumes.
# The response to reviewers says participants.tsv marks the sub-analyses each participant was in.
#
# SAMPLES. Neuropsychology (Figure 2) n = 53, 28 TLE and 25 controls (response to reviewers, point
# 5). Resting state with neuropsychology n = 46, 21 TLE (12 left, 9 right) and 25 controls. Task
# fMRI n = 62, 29 TLE and 33 controls. Task fMRI with neuropsychology n = 49 (S2 Fig B).
# S1 Fig shows who is in each. Its two legend labels are exchanged: only if teal means
# included do the rows count 53, 46, 62 and 49. Read so, the participants left out are
# - neuropsychology (13): 00373 04001 04004 04005 04009 04015 04018 04027 04028 04169 29073 32907 35232
# - resting state (20): those 13 and 27872 27934 27974 28620 35272 35538 36737
# - task fMRI (4): 04166 04202 27960 36387
# - task fMRI with neuropsychology (17): the 13 and the 4 above.
#
# SHARED RESTING-STATE METHOD, cited as "the shared RS method" (Methods, Resting-state fMRI
# preprocessing; Definition of DMN and TPN regions of interest; Functional connectivity and
# network analysis). C-PAC 1.1.8 with default parameters and minimal adjustments: slice-timing
# correction (interleaved), motion correction, skull stripping, alignment to T1; nuisance
# regression with linear and quadratic trends, mean WM, mean CSF, top 6 aCompCor components of WM
# and CSF, motion parameters and their derivatives, spike regressors for volumes with FD > 0.25,
# and 0.01 to 0.08 Hz band-pass; warp to MNI152 at 2 mm; 6 mm FWHM smoothing; subjects with fewer than
# 120 uncensored volumes dropped. Right-TLE images flipped on x, so left is ipsilateral. Controls
# are not said to be flipped. Mean time series of 21 spheres of 4 mm radius at the Table 1 coordinates
# (the repository's all_rois_4mm_lm.nii.gz has the same centres, 26 to 33 voxels each; its README
# misprints I.MTG z and I.PPL x). Pearson correlation of every pair, 210 edges. DMN is the first 8
# nodes of Table 1, TPN the other 13. 25 controls and 21 TLE.
#
# SHARED SCORE MODELS, cited as "the shared score models" (Methods, Association between
# resting-state functional connectivity and neuropsychological scores). GLM: score = b0 + b1 FC +
# b2 group; the term tested is b1. ANCOVA: the same with b3 FC x group; the term tested is b3. Each
# at p < 0.0055 (0.05 over 9 indexes). Edges are not corrected for. Figure 4 shows F values.
#
# SHARED TASK METHOD, cited as "the shared task method" (Methods, General linear model of fMRI
# during Sternberg's memory task). fMRIPrep 1.5.5, high-pass filtering, no censoring; right-TLE
# images flipped on x. FSL FEAT 6.00 first level: six regressors convolved with a gamma HRF, one for
# each stage (encoding, retention, retrieval) and one for each load (2, 4, 6); covariates are the
# incorrectly answered trials, the rigid motion parameters and the top 10 aCompCor components.
# Only the retention phase is analysed. Group level: FLAME 1, cluster-forming z > 3.1, cluster
# p < 0.05 by random field theory. 33 controls and 29 TLE.
#
# DETAILS THE PAPER LEAVES OPEN, with the readings its text allows.
# 1. Scale of FC. Methods say Pearson correlation; the Figure 4 legend says Fisher's z. Readings:
#    (F1) Fisher z, which the axes of S4 Fig and the values above 1 in Figure 3 support; (F2) r.
# 2. Test of b1 in the GLM. Readings: (G1) F of FC entered first, then group (sequential sums of
#    squares); (G2) F or t of FC adjusted for group. G1 is the one the figures support: the
#    largest F values in Figure 4A, 20.77 and 22.04, are above those of the simple correlations
#    printed beside them (r = 0.54 gives 18.1, r = -0.53 gives 17.2, with 44 df), which entering
#    group as well can only do when FC comes first and keeps its full share. Methods also say
#    "simple linear regressions"; (G3) no group term is a variant, since S4C Fig shows pairs with
#    simple p up to 0.015, above the threshold. For b3, entered last, G1 and G2 agree.
# 3. FDR over edges. The set is not stated. All 210 edges is the plain sense of "FC from each pair
#    of nodes"; Benjamini-Hochberg is a standard choice.
# 4. NBS component size. Extent or intensity is not stated; both are readings. NBS's test is
#    one-sided in each direction, t > 2.1, 5000 permutations (Methods).
# 5. Load regressors. What period each covers is not stated, and it changes the retention estimate,
#    because three loads spanning the whole trial add up to the three stages. Readings:
#    (D1) whole trial, the rank deficiency handled by FEAT's pseudo-inverse; (D2) the retrieval
#    period, as "recalling of 2, 4, or 6 digits" may mean.
# 6. Task smoothing and high-pass cutoff. Not stated. fMRIPrep does not smooth its volumes. The
#    text calls the pipeline similar to the RS one. Readings: (S1) 6 mm, as for RS; (S2) 5 mm, the
#    FEAT default. Cutoff: FEAT's default 100 s is a standard choice; fMRIPrep's 128 s is a variant.
# 7. Coordinates of the task ROIs. Methods say spheres at the local maxima of the retention
#    clusters "(Table 1)", but Table 1 holds the RS ROIs, and has no C.MFG or juxtapositional
#    lobule. Readings: (T1) local maxima of the retention map found here in each region named in
#    Figure 5C; (T2) the same from the repository's map (zstat_maps/fig5C/zstat.nii.gz, which is the
#    map of Figure 5B), an outside input; (T3) Table 1 coordinates for the regions it has. The seed
#    masks of Figure 6C in the repository sit at the Table 1 coordinates.
# 8. Behavioural sample and scoring. See accuracy-no-group-difference and rt-group-effect.
# 9. Atlas for region names. Not stated. "Juxtapositional Lobule cortex" and "frontal operculum"
#    are Harvard-Oxford names, so that atlas, in FSL, is used as a standard choice.
#
# INCONSISTENCIES IN THE PAPER, noted for the author.
# - Patients' age is printed as 10 +- 11 years. 17 of 35 controls are said to be women, but 18 of 25
#   in the RS sample and 26 of 33 in the task sample.
# - Accuracy tests have 67 error df (69 participants) and post hoc df of 32 and 35 (33 and 36
#   participants), more than the 66 recruited and not 35 and 31.
# - Table 1 order and the matrix of Figure 3A differ in labels only. Figure 3A colours 6 DMN, 5 TPN
#   and 14 DMN-TPN edges; Figure 3E plots 15 DMN-TPN edges, with I.HIPP-C.FP where 3A has
#   C.HIPP-C.FP, and I.MTG-C.PrC, which 3A leaves blank. Figure 3D puts the FDR mark on PCG-C.INS; the text
#   and 3A put it on PCG-I.INS.
# - S3 Fig's column labels do not agree with Figure 3A (the strongest column of the plain model is
#   labelled I.HIPP-I.INS, an edge 3A leaves blank).
# - Greater frontal operculum activity in TLE: see contralateral-frontal-operculum-greater.
# - The text has group interactions at middle temporal and insular edges; S4D Fig shows none.
# - The Figure 6B legend speaks of three memory indices; S5 Fig B shows two, AMI and DMI.
# - SCA text describes the contralateral hippocampus; Figure 6C and the repository show the
#   ipsilateral hippocampus as seed.
#
# THE 53 GLM PAIRS of S4C Fig (n = 46), with r; they match the coloured cells of Figure 4A.
# AMI: C.HIPP-I.HIPP 0.46, C.INS-C.FP 0.41, C.MTG-I.MTG 0.41, I.HIPP-C.INS -0.37, I.HIPP-C.SMG -0.41,
#   I.HIPP-I.MTG 0.38, I.HIPP-I.PrG -0.39, I.HIPP-I.SMG -0.48, I.INS-C.FP 0.37, I.INS-I.SMG 0.39,
#   I.MTG-TO-C.PrC 0.39, I.MTG-TO-I.SMG 0.47, PCC-I.INS -0.39, PCG-C.INS 0.47, PCG-I.INS 0.47
# DMI: C.HIPP-I.HIPP 0.45, I.MTG-TO-I.SMG 0.49, PCG-C.INS 0.54, PCG-I.INS 0.49
# IMI: C.INS-C.FP 0.39, I.HIPP-I.PrG -0.40, I.MTG-TO-I.SMG 0.50, PCG-C.INS 0.40, PCG-I.INS 0.42
# PR: I.INS-I.FP 0.39, I.MTG-TO-I.SMG 0.48, PCG-I.INS 0.41
# PS: I.HIPP-C.SMG -0.39, I.INS-C.FP 0.38, I.INS-C.PrC 0.38, I.INS-I.SMG 0.41, I.MTG-C.PrC -0.48
# VCI: I.HIPP-I.PrG -0.46, I.INS-I.FP 0.40, I.MTG-TO-I.SMG 0.44, I.PPL-C.SMG -0.38, I.SMG-C.SMG 0.38,
#   PCC-C.PrC -0.39
# VMI: I.MTG-TO-I.SMG 0.44, PCG-C.INS 0.41
# VWMI: C.MTG-I.MTG 0.41, I.FP-I.SMG 0.40
# WMI: C.INS-C.FP 0.40, C.PPL-I.PPL 0.39, I.HIPP-I.PrG -0.53, I.INS-I.SMG 0.41, I.MTG-C.PrC -0.37,
#   I.MTG-C.SMG -0.39, I.PrG-I.SMG 0.36, PCG-C.FP 0.40, PCG-C.INS 0.36, PCG-C.SMG 0.37, PCG-I.INS 0.46
#
# THE 8 ANCOVA PAIRS of S4D Fig, r (p) in controls, then in TLE.
#   C.HIPP-I.FP with PS    -0.41 (0.044)   0.60 (0.0041)
#   C.HIPP-I.FP with VWMI  -0.043 (0.84)   0.74 (0.00014)
#   C.POS-C.FP with VMI    -0.42 (0.035)   0.42 (0.056)
#   I.PPL-I.SMG with PS     0.16 (0.46)   -0.57 (0.0071)
#   I.PrG-I.FP with PS      0.37 (0.066)  -0.46 (0.034)
#   PCC-C.POS with PS      -0.016 (0.94)  -0.64 (0.0018)
#   PCC-C.POS with VWMI     0.24 (0.26)   -0.52 (0.016)
#   PCG-I.FP with AMI      -0.23 (0.26)    0.59 (0.005)
#
# JUDGING RULES. Where a criterion counts regions, edges or pairs to separate reproduced from
# partially reproduced, the count is this file's rule for judging, fixed before any analysis; the
# method being judged is the paper's.
#
# NOT CLAIMED: the covariate-adjusted score models of S4E Fig (the text states no finding from
# them) and the Discussion's interpretations (compensation, comparison with earlier reports).
schema_version: 2
paper: doi:10.1371/journal.pone.0295142
claims:
- id: fig2-scores-lower-in-tle
  statement: >-
    TLE patients score lower than controls on all nine cognitive indexes, and every difference
    except that of visual working memory (VWMI) stays significant after Bonferroni correction.
  source: Results, Neuropsychological tests, paragraph 1; Figure 2
  quote: >-
    scores of TLE patients reflected mild to moderate cognitive impairment, with significantly lower
    scores in all the cognitive domains as compared with healthy subjects ... After Bonferroni
    correction, all differences remained significant with the exception of VWMI
  statistics:
  - about: TLE against controls, each index except VWMI
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 28 TLE patients and 25 controls
  criterion: >-
    Each of the nine indexes compared between 28 TLE and 25 controls (response to reviewers, point 5;
    S1 Fig), p-values multiplied by 9 (Bonferroni over the nine indexes, Results and Figure 2
    legend). The paper does not name the test. Readings are (a) two-sided Student's t-test, the test
    its Methods name for other group comparisons; (b) Welch's t-test; (c) Mann-Whitney U, which
    Methods name beside the t-test for BOLD. Reproduced when all nine TLE means are lower, all nine
    have uncorrected p < 0.05, the eight other indexes have corrected p < 0.05 and VWMI does not.
    Partially reproduced when all nine are lower and at least five of the eight survive correction.
    The p-values printed in Figure 2 are shown beside the result: AMI 0.0058, WMI 0.00372, VWMI
    0.0502, VMI 0.0167, VCI 0.00782, PS 0.0417, PR 0.0162, IMI 0.0162, DMI 0.00465. That they are
    already corrected is inferred from VWMI, which fails at 0.0502.
- id: fig2-controls-at-norm
  statement: >-
    Controls obtain average scores according to the population norm, while the group means of TLE
    patients lie in the range of mild to moderate impairment.
  source: Results, Neuropsychological tests, paragraph 1; Figure 2
  quote: >-
    control subjects obtained average scores according to the population norm. In contrast, scores of
    TLE patients reflected mild to moderate cognitive impairment
  expected:
  - {quantity: "control mean, AMI (read from Figure 2)", value: 97.6, tolerance: 9.8}
  - {quantity: "control mean, WMI (read from Figure 2)", value: 102.7, tolerance: 10.3}
  - {quantity: "control mean, VWMI (read from Figure 2)", value: 94.4, tolerance: 9.4}
  - {quantity: "control mean, VMI (read from Figure 2)", value: 96.8, tolerance: 9.7}
  - {quantity: "control mean, VCI (read from Figure 2)", value: 99.1, tolerance: 9.9}
  - {quantity: "control mean, PS (read from Figure 2)", value: 101.8, tolerance: 10.2}
  - {quantity: "control mean, PR (read from Figure 2)", value: 101.1, tolerance: 10.1}
  - {quantity: "control mean, IMI (read from Figure 2)", value: 95.2, tolerance: 9.5}
  - {quantity: "control mean, DMI (read from Figure 2)", value: 97.7, tolerance: 9.8}
  - {quantity: "TLE mean, AMI (read from Figure 2)", value: 79.7, tolerance: 8.0}
  - {quantity: "TLE mean, WMI (read from Figure 2)", value: 87.0, tolerance: 8.7}
  - {quantity: "TLE mean, VWMI (read from Figure 2)", value: 83.7, tolerance: 8.4}
  - {quantity: "TLE mean, VMI (read from Figure 2)", value: 81.0, tolerance: 8.1}
  - {quantity: "TLE mean, VCI (read from Figure 2)", value: 87.4, tolerance: 8.7}
  - {quantity: "TLE mean, PS (read from Figure 2)", value: 92.7, tolerance: 9.3}
  - {quantity: "TLE mean, PR (read from Figure 2)", value: 88.6, tolerance: 8.9}
  - {quantity: "TLE mean, IMI (read from Figure 2)", value: 77.9, tolerance: 7.8}
  - {quantity: "TLE mean, DMI (read from Figure 2)", value: 78.4, tolerance: 7.8}
  criterion: >-
    Group means of the nine indexes in the Figure 2 sample (28 TLE, 25 controls). The paper prints no
    means and no cut-offs for "average" or "mild to moderate", so the claim is judged on the means
    plotted in Figure 2, measured from the radar plot to about one point. Reproduced when all 18
    means are within tolerance; partially reproduced when at least 12 are.
- id: fig2-memory-indexes-lowest
  statement: >-
    Within the TLE group the lowest scores are those of the indexes of memory recall and retention.
  source: Results, Neuropsychological tests, paragraph 1; Figure 2
  quote: >-
    Scores of TLE patients were lowest in indexes related to memory recall and/or retention of
    information
  criterion: >-
    The nine TLE group means in the Figure 2 sample, ranked. The paper does not list the indexes it
    means; Figure 2 shows IMI, DMI, AMI and VMI, all from the memory scale, as the four lowest.
    Reproduced when these are the four lowest TLE means. Partially reproduced when three of them are
    among the four lowest. No test is reported.
- id: s2-subsamples-same-differences
  statement: >-
    The lower scores of TLE patients are found in the same way in the sub-samples used for the
    resting-state and for the task fMRI analyses.
  source: Results, Neuropsychological tests, paragraph 1; S2 Fig
  quote: >-
    As sample sizes varied slightly between imaging analyses, we explored the cognitive profiles in
    each sub-sample of participants, showing similar between-group differences
  criterion: >-
    The test of fig2-scores-lower-in-tle, with the same readings, in the resting-state sample (n =
    46) and in the task sample with scores (n = 49), as in S2 Fig. Reproduced when in both samples
    all nine TLE means are lower, the eight indexes other than VWMI have Bonferroni-corrected p <
    0.05 and VWMI does not, as S2 Fig marks them. Partially reproduced when all nine are lower in both
    and at least five of the eight survive correction in each. S2 Fig prints, for n = 46, AMI 0.0027, WMI
    0.0005, VWMI 0.0793, VMI 0.0355, VCI 0.0014, PS 0.0189, PR 0.0110, IMI 0.0062, DMI 0.0022; for n
    = 49, AMI 0.0148, WMI 0.00751, VWMI 0.0626, VMI 0.0152, VCI 0.0162, PS 0.0449, PR 0.0312, IMI
    0.0152, DMI 0.0075.
- id: fig3-nbs-dmn-decrease
  statement: >-
    A sub-network of the DMN that includes both hippocampi, both middle temporal gyri, ventromedial
    prefrontal cortex and posterior cingulate cortex has lower functional connectivity in TLE
    patients than in controls.
  source: Results, Network analysis, paragraph 1; Figure 3A to 3C (Component 1)
  quote: >-
    Component 1 corresponds to a sub-network of the DMN which included both hippocampi, both middle
    temporal gyri, ventromedial prefrontal cortex and posterior cingulate cortex. Compared to healthy
    participants, TLE patients displayed a decrease of FC in this component
  statistics:
  - about: component, controls above TLE
    test: Network-Based Statistic, permutation test
    p: 0.05
    p_relation: "<"
    n: 25 controls and 21 TLE patients
  criterion: >-
    The shared RS method, then NBS for controls > patients over the 21 nodes, initial threshold t >
    2.1, 5000 permutations, component p < 0.05 (Methods, Functional connectivity and network
    analysis). Open details 1 (FC scale) and 4 (component size) give the readings. Whether NBS was
    run on the whole matrix or within each network is not said; the whole matrix is the plain
    reading, and the three blocks run apart is a second. Reproduced when a significant component
    made of DMN nodes contains at least five of the six nodes named. Partially reproduced when a
    significant component contains three or four of them, or when it also joins TPN nodes. The edges
    found are shown beside the six of Figure 3A: C.HIPP-I.HIPP, C.HIPP-I.MTG, C.HIPP-PCC,
    I.HIPP-C.MTG, I.HIPP-VmPFC and C.MTG-I.MTG.
- id: fig3-nbs-tpn-decrease
  statement: >-
    A sub-network of the TPN formed by both anterior insular cortices, the paracingulate gyrus and
    the contralateral supramarginal gyrus has lower functional connectivity in TLE patients.
  source: Results, Network analysis, paragraph 1; Figure 3A, 3B and 3D (Component 2)
  quote: >-
    TLE patients also showed a decrease in FC in Component 2 ... a sub-network of TPN, that involves
    nodes from the salience network (anterior insular cortices and paracingulate gyrus) and the
    contralateral supramarginal gyrus
  statistics:
  - about: component, controls above TLE
    test: Network-Based Statistic, permutation test
    p: 0.05
    p_relation: "<"
    n: 25 controls and 21 TLE patients
  criterion: >-
    As fig3-nbs-dmn-decrease, with the same readings, for the component made of TPN nodes.
    Reproduced when a significant component of TPN nodes contains at least three of the four nodes
    named (I.INS, C.INS, PCG, C.SMG). Partially reproduced when it contains two, or when these nodes
    fall in a significant component that also joins DMN nodes. The edges found are shown beside the
    five of Figure 3A: PCG-I.INS, PCG-C.INS, PCG-C.SMG, I.INS-C.INS and I.INS-C.SMG.
- id: fig3-nbs-dmn-tpn-anticorrelation-lost
  statement: >-
    Controls show the typical anticorrelation between DMN and TPN, and TLE patients do not show it
    to the same degree, in a sub-network that involves the ipsilateral hippocampus and middle
    temporal gyrus.
  source: Results, Network analysis, paragraph 1; Figure 3A, 3B and 3E (third component)
  quote: >-
    while the control group showed the typical anticorrelation between DMN and TPN, patients with TLE
    did not show such divergent activity amongst these two networks, involving structures also seen in
    Component 1, such as the ipsilateral hippocampus and middle temporal gyrus
  statistics:
  - about: component, TLE above controls
    test: Network-Based Statistic, permutation test
    p: 0.05
    p_relation: "<"
    n: 25 controls and 21 TLE patients
  criterion: >-
    As fig3-nbs-dmn-decrease, with the same readings, for controls < patients (Methods test both
    directions). Reproduced when a significant component of DMN-TPN edges includes I.HIPP and I.MTG,
    and over its edges the mean FC of controls is below zero and that of TLE patients is closer to
    zero or above it. Partially reproduced when the component is significant with that pattern but
    lacks one of the two nodes. The edges found are shown beside the 14 of Figure 3A and the 15 of
    Figure 3E.
- id: fig3-edges-fdr
  statement: >-
    At single edges, connectivity between the two hippocampi and between the paracingulate gyrus and
    the ipsilateral insula is lower in TLE patients after FDR correction.
  source: Results, Network analysis, paragraph 1; Figure 3A, 3C and 3D
  quote: >-
    After FDR correction, C.HIPP-I.HIPP and PCG-I.INS were significantly lower in TLE patients
  statistics:
  - about: C.HIPP-I.HIPP and PCG-I.INS, TLE against controls
    test: two-tailed Student's t-test for independent samples
    p: 0.000005
    p_relation: "<"
    corrected: FDR
    n: 25 controls and 21 TLE patients
  criterion: >-
    The shared RS method, then a two-tailed Student's t-test per edge with FDR at p < 0.05 over the 210
    edges (Methods, Functional connectivity and network analysis; open details 1 and 3). Reproduced
    when both edges are lower in TLE with FDR p < 0.05. Partially reproduced when one is. Other edges
    that pass are listed, since Figure 3A marks only these two. The printed bound, 5 x 10^-6, is
    shown beside the p-values but not required. It is hard to square with S3 Fig, whose largest t is
    5.22, which has an uncorrected two-tailed p of about 5 x 10^-6 with 44 df.
- id: s3-covariates
  statement: >-
    With clinical covariates in the model, nine edges differ between groups at the uncorrected level
    in every model explored, but no difference survives FDR or NBS correction.
  source: Results, Network analysis, paragraph 2; S3 Fig
  quote: >-
    nine edges consistently showed between-group differences in all the explored models, involving
    both hippocampi, middle temporal gyri, and contralateral insula and supramarginal gyrus. However,
    these models did not show statistically-significant differences after correction with FDR and NBS
  expected:
  - quantity: edges with uncorrected p < 0.05 for group in all seven models
    value: 9
    tolerance: 0.9
    unit: edges
  criterion: >-
    The shared RS method, then per edge the group term at uncorrected p < 0.05 in the seven linear
    models written out in S3 Fig. They are FC on group alone; with onset years; with age and sex; with
    hippocampal sclerosis; with ipsilateral and contralateral hippocampal volume; with onset years and
    sclerosis; and with onset years and both volumes. Three details are open. (1) The onset value given to controls.
    Readings are (a) zero and (b) the participant's age; leaving controls out would remove the
    group term. (2) Onset means age at onset in Methods and "TLE Onset Years" in S3 Fig. Readings
    are (a) age at onset and (b) years since onset, as the Discussion's "duration of illness"
    allows. (3) How volumes were measured and normalised is not said; values supplied with the
    dataset are used. Reproduced when nine edges, within tolerance, pass in all seven models and, in
    the six with covariates, no edge passes FDR over 210 edges and no NBS component is significant.
    Partially reproduced when only one of these two parts holds. Which edges pass is listed; S3
    Fig's labels cannot be used to name them (see the opening comment).
- id: fig4a-glm-associations
  statement: >-
    Across all participants, functional connectivity of 53 pairs of an edge and a cognitive score
    predicts the score after correction for nine indexes.
  source: Results, Associations between functional connectivity and cognitive scores, paragraph 1; Figure 4A; S4C Fig
  quote: >-
    As depicted in panel A, cognitive scores were significantly predicted from FC of edge pairs
    regardless of subject's groups
  statistics:
  - about: FC term of the GLM, each pair shown in Figure 4A
    test: F-test of the FC term in a linear model with group
    p: 0.0055
    p_relation: "<"
    corrected: Bonferroni over nine cognitive indexes
    n: 25 controls and 21 TLE patients
  expected:
  - quantity: significant edge and score pairs (counted in S4C Fig and Figure 4A)
    value: 53
    tolerance: 5.3
    unit: pairs
  criterion: >-
    The shared RS method and the GLM of the shared score models for 210 edges and nine indexes, FC
    term at p < 0.0055. Open details 1 (F1, F2) and 2 (G1, G2; G3 a variant) give the readings.
    Reproduced when the count is within tolerance and at least half of the 53 pairs listed in the
    opening comment are among those found with the same sign. Partially reproduced when at least half
    are found but the count is not within tolerance. The number expected by chance, 210 x 9 x 0.0055
    or about 10, is given beside the count.
- id: fig4a-sign-within-between
  statement: >-
    Connectivity within the DMN or within the TPN correlates positively with cognitive scores, while
    connectivity between DMN and TPN correlates negatively.
  source: Results, Associations between functional connectivity and cognitive scores, paragraph 1; Figure 4A; S4C Fig
  quote: >-
    intra-network connectivity was positively correlated with cognitive performance while
    inter-network connectivity (DMN-TPN anticorrelations) was negatively correlated with cognitive
    performance
  criterion: >-
    The significant pairs of fig4a-glm-associations, under the same readings, each classed as within
    a network or between DMN and TPN by Table 1, with the sign of the FC slope. In S4C Fig all 39
    within-network pairs are positive and all 14 DMN-TPN pairs negative; the text says "Roughly".
    Reproduced when at least 90% of the pairs in each class have the stated sign and each class has
    at least one pair. Partially reproduced when more than half in each class do.
  depends_on:
  - fig4a-glm-associations
- id: fig4a-example-correlations
  statement: >-
    Connectivity between the paracingulate gyrus and the contralateral insula correlates positively
    with delayed memory, and connectivity between the ipsilateral hippocampus and the ipsilateral
    precentral gyrus correlates negatively with working memory.
  source: Figure 4A, scatter plots; S4C Fig
  inferred: >-
    The two correlations are printed only in the scatter plots of Figure 4A and S4C Fig (r = 0.54, p =
    9.7e-05 and r = -0.53, p = 0.00014); no sentence states them.
  expected:
  - quantity: Pearson r, PCG-C.INS connectivity and DMI, all participants
    value: 0.54
    tolerance: 0.054
  - quantity: Pearson r, I.HIPP-I.PrG connectivity and WMI, all participants
    value: -0.53
    tolerance: 0.053
  criterion: >-
    The shared RS method, then Pearson's correlation over the 46 participants (Figure 4 legend, which
    gives Pearson coefficients and FC as Fisher's z; r is the second reading, open detail 1).
    Reproduced when both coefficients are within tolerance. Partially reproduced when both have the
    stated sign with p < 0.05 but one or both are out of tolerance.
- id: inter-hippocampal-fc-delayed-memory
  statement: Delayed memory is positively associated with the connectivity between the two hippocampi.
  source: Discussion, paragraph 4; Figure 4A; S4C Fig
  quote: >-
    delayed memory index was positively associated with the connectivity between both hippocampi
  expected:
  - quantity: Pearson r, C.HIPP-I.HIPP connectivity and DMI, all participants (S4C Fig)
    value: 0.45
    tolerance: 0.045
  criterion: >-
    The shared RS method and the GLM of the shared score models for C.HIPP-I.HIPP and DMI, FC term at
    p < 0.0055, with the readings of open details 1 and 2, and Pearson's r over the 46 participants
    (S4C Fig prints p = 0.0018). Reproduced when the FC term passes with a positive slope and r is
    within tolerance. Partially reproduced when it passes but r is out of tolerance.
- id: ihipp-iprg-fc-negative
  statement: >-
    Greater connectivity between the ipsilateral hippocampus and the ipsilateral precentral gyrus
    goes with lower auditory, working and immediate memory and lower verbal comprehension.
  source: Discussion, paragraph 4; Figure 4A; S4C Fig
  quote: >-
    increased connectivity between the ipsilateral hippocampus and ipsilateral precentral gyrus
    negatively correlated with auditory, working and immediate memory indexes, as well as verbal
    comprehension index
  expected:
  - quantity: Pearson r, I.HIPP-I.PrG connectivity and AMI (S4C Fig)
    value: -0.39
    tolerance: 0.039
  - quantity: Pearson r, I.HIPP-I.PrG connectivity and WMI (S4C Fig)
    value: -0.53
    tolerance: 0.053
  - quantity: Pearson r, I.HIPP-I.PrG connectivity and IMI (S4C Fig)
    value: -0.4
    tolerance: 0.04
  - quantity: Pearson r, I.HIPP-I.PrG connectivity and VCI (S4C Fig)
    value: -0.46
    tolerance: 0.046
  criterion: >-
    As inter-hippocampal-fc-delayed-memory, for I.HIPP-I.PrG and the four indexes. Reproduced when
    the FC term passes p < 0.0055 with a negative slope for all four and the coefficients are within
    tolerance. Partially reproduced when it passes for at least two of the four.
- id: fig4a-edges-also-differ-between-groups
  statement: >-
    Most node pairs whose connectivity is associated with cognitive scores also differ between the
    groups at the network level.
  source: Results, Associations between functional connectivity and cognitive scores, paragraph 1; Figures 3 and 4A
  quote: >-
    most of the node pairs involved in such associations, also differed between groups at the network
    level as shown in Fig 3
  criterion: >-
    The edges found in fig4a-glm-associations compared with the components of the three NBS claims.
    "Most" is more than half. What is counted is open. Readings are (a) distinct edges that belong to
    a component; (b) edge and score pairs whose edge belongs to a component; (c) distinct edges whose
    two nodes both belong to some significant component, as "at the network level" may mean.
    Reproduced when the share is above half under one reading. By the paper's own figures, (a) gives
    9 of 27 edges with Figure 3A (10 with Figure 3E) and (b) 23 of 53 pairs (25 with Figure 3E), so
    the statement holds there only under (c).
  depends_on:
  - fig3-nbs-dmn-decrease
  - fig3-nbs-tpn-decrease
  - fig3-nbs-dmn-tpn-anticorrelation-lost
  - fig4a-glm-associations
- id: fig4b-ancova-interactions
  statement: >-
    The association between connectivity and cognitive score depends on group for eight pairs of an
    edge and a score, in processing speed, visual working memory, visual memory and auditory memory.
  source: Figure 4B; S4D Fig; Results, Associations between functional connectivity and cognitive scores, paragraph 2
  quote: >-
    B) associations between FC and cognitive scores with significant group interaction (ANCOVA)
  statistics:
  - about: FC by group term, each pair shown in Figure 4B
    test: F-test of the interaction in an ANCOVA
    p: 0.0055
    p_relation: "<"
    corrected: Bonferroni over nine cognitive indexes
    n: 25 controls and 21 TLE patients
  expected:
  - quantity: significant edge and score pairs (counted in Figure 4B and S4D Fig)
    value: 8
    tolerance: 0.8
    unit: pairs
  criterion: >-
    The shared RS method and the ANCOVA of the shared score models for 210 edges and nine indexes,
    interaction at p < 0.0055, with the two FC scales as readings. Reproduced when the count is
    within tolerance and at least four of the eight pairs in the opening comment are found with the
    same difference in slope. Partially reproduced when at least four are found but the count is not
    within tolerance. About 10 pairs are expected by chance (210 x 9 x 0.0055), more than the paper
    found; this is given beside the count.
- id: fig4b-correlated-in-tle-only
  statement: >-
    At the edges with a group interaction, connectivity correlates with cognitive scores in TLE
    patients and not in healthy subjects.
  source: Results, Associations between functional connectivity and cognitive scores, paragraph 2; Figure 4B; S4D Fig
  quote: >-
    TLE patients showed several significant correlations between FC and cognitive scores, while
    healthy subjects did not
  expected:
  - quantity: Pearson r, C.HIPP-I.FP connectivity and VWMI, TLE patients
    value: 0.74
    tolerance: 0.074
  - quantity: Pearson r, PCC-C.POS connectivity and VWMI, TLE patients
    value: -0.52
    tolerance: 0.052
  criterion: >-
    Pearson's correlation within each group at p < 0.05 (Figure 4 legend, "significant group-specific
    correlations") for the eight pairs of S4D Fig, so that the test does not depend on which pairs
    are found here, with the two FC scales as readings. Reproduced when at least five of the eight
    pairs are significant in TLE, at most two are in controls, and the two coefficients printed in
    Figure 4B are within tolerance. Partially reproduced when the counts hold but a coefficient is out of
    tolerance. S4D Fig itself has seven of eight significant in TLE and two in controls
    (C.HIPP-I.FP with PS, C.POS-C.FP with VMI), so "did not" is read as "mostly did not". The same
    counts over the pairs found in fig4b-ancova-interactions are shown as a variant.
- id: pcc-cpos-fc-negative-in-tle
  statement: >-
    In TLE patients, higher connectivity between the posterior cingulate cortex and the contralateral
    parieto-occipital sulcus goes with poorer visual working memory and lower processing speed.
  source: Discussion, paragraph 3; Figure 4B; S4D Fig
  quote: >-
    visual working memory was poorer in TLE patients with higher degree of connectivity between the
    posterior cingulate cortex and the contralateral parieto-occipital sulcus. Increased connectivity
    between these two nodes also had a negative effect on processing speed
  expected:
  - quantity: Pearson r, PCC-C.POS connectivity and VWMI, TLE patients
    value: -0.52
    tolerance: 0.052
  - quantity: Pearson r, PCC-C.POS connectivity and PS, TLE patients (S4D Fig)
    value: -0.64
    tolerance: 0.064
  criterion: >-
    The shared RS method; Pearson's correlation in the 21 TLE patients and the FC by group term of
    the ANCOVA at p < 0.0055, with the two FC scales as readings. Reproduced when both interactions
    pass and both TLE coefficients are within tolerance. Partially reproduced when both TLE
    correlations are negative with p < 0.05 but another part fails.
- id: accuracy-no-group-difference
  statement: Controls and TLE patients do not differ in the number of correct responses in Sternberg's task.
  source: Results, Sternberg's memory task, Behavioral paradigm; Figure 5A
  quote: >-
    Control group and TLE patients did not differ in the number of correct responses
  statistics:
  - about: main effect of group
    test: mixed 2x3 ANOVA
    statistic: F(1,67) = 2.23
    p: 0.139
  criterion: >-
    A claim of absence, on the paper's test, a mixed 2x3 ANOVA of correct responses with group
    between and memory load (2, 4, 6) within subjects, at p < 0.05 (Methods, Sternberg's memory
    task). Reproduced when the group effect has p >= 0.05; not reproduced otherwise. The group means
    and the effect size are given either way. The sample is open, since 67 error df mean 69
    participants and 66 were recruited. Readings are (a) every participant with responses and (b) the 62
    of the task fMRI analysis. As this is a claim of absence, it is judged on (a), the nearest to
    the printed df, with (b) as a variant. A trial with no response is not said to be counted as
    incorrect or dropped; incorrect is the plain sense of a number of correct responses, and dropping is a variant.
- id: accuracy-wmi-correlation
  statement: >-
    Across both groups, the number of correct responses in Sternberg's task correlates with the
    working memory index.
  source: Results, Sternberg's memory task, Behavioral paradigm; Figure 5A
  quote: >-
    Across both groups, the number of correct responses during Sternberg's task correlated with
    working memory index (r = 0.47, p = 0.0008)
  statistics:
  - test: correlation
    statistic: r = 0.47
    p: 0.0008
  expected:
  - quantity: correlation of correct responses (of 12) with WMI
    value: 0.47
    tolerance: 0.047
  criterion: >-
    Correlation over participants of both groups between correct responses over the 12 trials and WMI.
    The coefficient is called r; Pearson is the paper's coefficient elsewhere (Figure 4 legend) and
    is the reading taken, with Spearman a variant. The sample is not given. Readings are (a) all
    participants with both measures and (b) the 49 of the task fMRI sample with scores. Reproduced
    when r is within tolerance with p < 0.05. Partially reproduced when r is positive with p < 0.05 but out
    of tolerance. The coefficients by group in Figure 5A, 0.51 (p = 0.016) in controls and 0.41 (p =
    0.037) in TLE, are shown beside it.
- id: accuracy-load-effect
  statement: >-
    The number of correct responses depends on memory load, and both groups do better with 2 digits
    than with 6.
  source: Results, Sternberg's memory task, Behavioral paradigm; Figure 5A
  quote: >-
    A significant effect of cognitive load (number of digits retained in memory) was found ...
    Post-hoc Bonferroni-corrected tests revealed that both groups performed significantly better when
    they had to memorize 2 vs 6 digits
  statistics:
  - about: main effect of memory load
    test: mixed 2x3 ANOVA
    statistic: F(2,134) = 7.991
    p: 0.001
    p_relation: "<"
  - about: 2 against 6 digits, first group printed (33 participants by its df)
    test: post hoc t-test
    statistic: t(32) = 2.97
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  - about: 2 against 6 digits, second group printed (36 participants by its df)
    test: post hoc t-test
    statistic: t(35) = 3.01
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  criterion: >-
    The ANOVA of accuracy-no-group-difference, then paired t-tests between loads within each group
    (the df are n - 1), Bonferroni-corrected. How many comparisons are corrected for is open.
    Readings are (a) the three load pairs within a group and (b) the six over both groups. The two
    samples and two ways of scoring missed responses of accuracy-no-group-difference are readings
    here. The printed df are uncorrected for sphericity, so none is applied. Reproduced when the load
    effect has p < 0.05 and both groups have more correct responses with 2 than 6 digits at corrected
    p < 0.05. Partially reproduced when the load effect holds but one or both post hoc tests fail.
- id: accuracy-controls-2-vs-4
  statement: Controls also give more correct responses with 2 digits than with 4.
  source: Results, Sternberg's memory task, Behavioral paradigm; Figure 5A
  quote: >-
    the control group also performed significantly better when they had to memorize 2 vs 4 digits
  statistics:
  - about: 2 against 4 digits, controls
    test: post hoc t-test
    statistic: t(32) = 2.97
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
    n: 33 controls by the df
  criterion: >-
    The post hoc test of accuracy-load-effect, with its readings, for 2 against 4 digits in controls.
    Reproduced when controls have more correct responses with 2 digits at corrected p < 0.05. The same
    test in TLE is shown, as the sentence implies that it was not significant. The printed
    statistic is the same as for 2 against 6 digits, which may be a copying error.
- id: accuracy-no-interaction
  statement: Group and memory load do not interact in the number of correct responses.
  source: Results, Sternberg's memory task, Behavioral paradigm
  quote: >-
    No interaction between group×digits was found (F(2,134) = 0.744, p = 0.47)
  statistics:
  - about: group by memory load
    test: mixed 2x3 ANOVA
    statistic: F(2,134) = 0.744
    p: 0.47
  criterion: >-
    A claim of absence, on the ANOVA of accuracy-no-group-difference and the same main sample and
    scoring. Reproduced when the interaction has p >= 0.05; not reproduced otherwise.
- id: rt-group-effect
  statement: >-
    TLE patients respond more slowly than controls on correct trials, significantly so with 2 and
    with 4 digits.
  source: Results, Sternberg's memory task, Behavioral paradigm; Figure 5A
  quote: >-
    in comparison to controls, TLE patients had significantly greater reaction times when they had to
    memorize either 2 digits (t(47) = -3.39, p < 0.01) or 4 digits (t(47) = -2.09, p < 0.05)
  statistics:
  - about: main effect of group
    test: mixed 2x3 ANOVA
    statistic: F(1,47) = 6.44
    p: 0.05
    p_relation: "<"
    n: 49 participants by the df
  - about: controls against TLE, 2 digits
    test: post hoc t-test
    statistic: t(47) = -3.39
    p: 0.01
    p_relation: "<"
  - about: controls against TLE, 4 digits
    test: post hoc t-test
    statistic: t(47) = -2.09
    p: 0.05
    p_relation: "<"
  criterion: >-
    Mean reaction time over correct trials per participant and load, mixed 2x3 ANOVA at p < 0.05
    (Methods, Sternberg's memory task; Results), then t-tests between groups at each load. The df
    give 49 participants, 21 controls (from t(20)) and 28 TLE; the paper does not say who was left
    out. Readings are (a) all participants with at least one correct trial at each load, which the
    within-subject ANOVA needs; (b) those of (a) in the 62 of the task fMRI analysis; (c) those of
    (a) in the 49 of the task fMRI sample with scores. Correction of these post hoc tests is not
    stated. t = -2.09 with 47 df has p = 0.042, which passes only uncorrected, so uncorrected tests
    are the paper's. Reproduced when the group effect and both
    post hoc tests have p < 0.05 with TLE slower. Partially reproduced when the group effect holds
    but a post hoc test fails.
- id: rt-load-effect-controls
  statement: >-
    Reaction time rises with memory load, and only controls respond significantly more slowly with 4
    and 6 digits than with 2.
  source: Results, Sternberg's memory task, Behavioral paradigm; Figure 5A
  quote: >-
    only control subjects significantly increased their reaction time in the 4 (t(20) = -4.37, p <
    0.001) and 6 digits (t(20) = -5.77, p < 0001) conditions in comparison with the 2 digits condition
  statistics:
  - about: main effect of memory load
    test: mixed 2x3 ANOVA
    statistic: F(2,94) = 17.102
    p: 0.0001
    p_relation: "<"
    n: 49 participants by the df
  - about: 2 against 4 digits, controls
    test: post hoc t-test
    statistic: t(20) = -4.37
    p: 0.001
    p_relation: "<"
    n: 21 controls by the df
  - about: 2 against 6 digits, controls (printed "p < 0001", read as 0.0001)
    test: post hoc t-test
    statistic: t(20) = -5.77
    p: 0.0001
    p_relation: "<"
    n: 21 controls by the df
  criterion: >-
    The ANOVA of rt-group-effect, with its three samples as readings, then paired t-tests of 2
    against 4 and 2 against 6 digits within each group. Whether these are corrected is not stated.
    Readings are (a) Bonferroni, as the same section does for accuracy, and (b) uncorrected.
    Reproduced when the load effect has p < 0.05, both tests are significant with longer times at the
    higher load in controls and neither is in TLE. Partially reproduced when the load effect and both
    tests in controls hold but a test in TLE is significant too.
- id: rt-no-interaction
  statement: Group and memory load do not interact significantly in reaction time.
  source: Results, Sternberg's memory task, Behavioral paradigm
  quote: >-
    but no significant interaction between these factors (F(2,94) = 2.942, p = 0.058)
  statistics:
  - about: group by memory load
    test: mixed 2x3 ANOVA
    statistic: F(2,94) = 2.942
    p: 0.058
    n: 49 participants by the df
  criterion: >-
    A claim of absence, on the ANOVA of rt-group-effect. It is judged on the sample of reading (a)
    there, with (b) and (c) as variants. Reproduced when the interaction has p >= 0.05; not
    reproduced otherwise. The paper's own value is close to the threshold, so F is given either way.
- id: fig5b-retention-activation
  statement: >-
    During the retention phase both groups activate the frontal poles, supramarginal gyri, anterior
    insular cortices and middle frontal gyri on both sides, the ipsilateral precentral gyrus and the
    juxtapositional lobule and paracingulate cortex.
  source: Results, Functional correlates of Sternberg memory task, paragraph 1; Figure 5B
  quote: >-
    In both groups, we observed bilateral activation of frontal poles, supramarginal gyri, anterior
    insular cortices and middle frontal gyri ... Furthermore we detected activation in the
    Ipsilateral (left) precentral gyrus, and the Juxtapositional Lobule cortex/Paracingulate gyrus
  statistics:
  - about: clusters of retention activation
    test: FLAME 1 mixed effects, random field theory cluster correction (z > 3.1)
    p: 0.05
    p_relation: "<"
    corrected: cluster-wise random field theory
    n: 33 controls and 29 TLE patients
  criterion: >-
    The shared task method, retention regressor against baseline, group mean. Open details 5 (D1, D2)
    and 6 (S1, S2) give the first-level readings. What "both groups" was tested on is open. Readings
    are (a) the mean over all 62 participants, as the single map of Figure 5B "(Control and TLE)"
    and the repository's single zstat map support; (b) each group apart, as "Single-group average" in
    Methods may mean. The ten regions are frontal pole, supramarginal gyrus, insula and middle
    frontal gyrus on each side, ipsilateral precentral gyrus, and the midline juxtapositional or
    paracingulate cortex, by the Harvard-Oxford atlas (open detail 9). A region counts when it holds
    suprathreshold voxels of a significant cluster (for (b), in both groups). Reproduced when at
    least nine of ten count under one reading; partially reproduced for six to eight. The overlap
    with the repository's map (zstat_maps/fig5C/zstat.nii.gz, maximum z 7.75) is shown as a variant.
- id: fig5c-iprg-iins-lower-in-tle
  statement: >-
    BOLD signal change during retention is lower in TLE patients than in controls in the ipsilateral
    precentral gyrus and, as Figure 5C marks, in the ipsilateral insula.
  source: Results, Functional correlates of Sternberg memory task, paragraph 1; Figure 5C
  quote: >-
    planned contrasts revealed that TLE patients had less BOLD activity than controls in ipsilateral
    precentral gyrus
  statistics:
  - about: regions marked with an asterisk in Figure 5C (I.PrG and I.INS)
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 33 controls and 29 TLE patients
  criterion: >-
    Mean percentage BOLD change of the retention phase in spheres of 4 mm radius at the task ROIs,
    compared between groups by Student's t or Mann-Whitney U test (Methods, Association between BOLD
    activity during retention phase and cognitive abilities), p FDR < 0.05 (Figure 5 legend) over the
    11 ROIs of Figure 5C (JLC, I.PrG, I.SMG, C.SMG, C.MFG, C.FP, I.FP, C.INS, I.INS, I.HIPP, C.HIPP).
    The readings are the ROI coordinates (open detail 7), the first-level model and smoothing (5, 6),
    and the choice between the tests, whose rule is not given; both are run. The hippocampal
    ROIs are at the Table 1 coordinates (Methods). Reproduced when I.PrG and I.INS are both lower in
    TLE at FDR p < 0.05. Partially reproduced when only one is. Values read from Figure 5C are shown
    beside the result but not judged, as the scaling to percent is not described: I.PrG 0.71 in
    controls and 0.22 in TLE, I.INS 0.30 and 0.10. The text names I.PrG only; the legend
    calls panel C voxelwise, its title "ROI-level group differences". The voxelwise contrast of the
    groups at z > 3.1 is a variant.
  depends_on:
  - fig5b-retention-activation
- id: contralateral-frontal-operculum-greater
  statement: >-
    The contralateral frontal operculum is more active during retention in TLE patients than in
    controls.
  source: Results, Functional correlates of Sternberg memory task, paragraph 1
  quote: >-
    Contrarily, contralateral frontal operculum had significantly greater activity in TLE patients
  criterion: >-
    The next sentence of the paper says the opposite ("In all cases, controls display greater BOLD
    signal change as compared to TLE patients"), and Figure 5C has no frontal operculum bar; its
    nearest, C.INS, is higher in controls with no mark. The sentence is tested as written. Readings are (a)
    the voxelwise group contrast, TLE > controls, by the shared task method (z > 3.1, cluster p <
    0.05), with a significant cluster in the contralateral frontal operculum (Harvard-Oxford); (b)
    the ROI test of fig5c-iprg-iins-lower-in-tle for a 4 mm sphere at the retention map's local
    maximum in that region. Reproduced when TLE is significantly greater under one reading. Open
    details 5 and 6 apply.
- id: fig5c-controls-greater-everywhere
  statement: >-
    In the regions active during retention, controls show a greater BOLD signal change than TLE
    patients in every case.
  source: Results, Functional correlates of Sternberg memory task, paragraph 1; Figure 5C
  quote: >-
    In all cases, controls display greater BOLD signal change as compared to TLE patients
  criterion: >-
    Group means of the ROI values of fig5c-iprg-iins-lower-in-tle, with its readings, for the nine
    task regions (JLC, I.PrG, I.SMG, C.SMG, C.MFG, C.FP, I.FP, C.INS, I.INS). The two hippocampal
    ROIs are not active during retention and are reported apart; in Figure 5C the contralateral one
    is lower in controls. Reproduced when the control mean is higher in all nine. Partially
    reproduced when it is in seven or eight. The sentence is about direction and no test is required.
  depends_on:
  - fig5b-retention-activation
- id: fig6a-bold-score-correlation
  statement: >-
    Across all participants, BOLD activity during retention in task regions correlates with
    cognitive scores, as for visual working memory in the ipsilateral parietal cortex (r = 0.43).
  source: Figure 6A; S5 Fig A
  quote: >-
    A: Correlations between BOLD activity and cognitive scores. A scatter plot is shown for
    illustrative purposes for visual working memory index
  expected:
  - quantity: Pearson r, BOLD change at the VWMI cluster (MNI -50.5, -48.5, 43.5) and VWMI (Figure 6A)
    value: 0.43
    tolerance: 0.043
  criterion: >-
    Voxelwise GLM of each of the nine scores on retention BOLD and group (Results, Association between
    BOLD activity during retention phase and cognitive scores; Methods, which give the same models
    as for FC), 49 participants, within the regions active during retention, corrected for
    family-wise error (Figure 6 legend). S5 Fig's colour bar starts at z = 3.1, so clusters are formed there
    as in the shared task method, with cluster p < 0.05. Methods describe the same models on ROI
    means with p FDR < 0.05; that is a second reading. Open details 5 and 6 apply. In S5 Fig every
    index but AMI has a significant cluster. Reproduced when at least six of these eight indexes have a
    significant positive association and r for VWMI is within tolerance. Partially reproduced when
    VWMI has a significant positive association in ipsilateral parietal cortex but another part
    fails. How the scatter plot's BOLD value was taken is not stated. Readings are (a) the mean of
    the significant cluster and (b) a 4 mm sphere at the coordinate shown.
  depends_on:
  - fig5b-retention-activation
- id: fig6b-bold-score-group-interaction
  statement: >-
    The correlation between cognitive indexes and retention BOLD activity differs between groups
    within the supramarginal gyri, intraparietal sulci, ipsilateral precentral gyrus and
    contralateral occipital cortex.
  source: Results, Association between BOLD activity during retention phase and cognitive scores, paragraph 1; Figure 6B; S5 Fig B
  quote: >-
    the correlation between cognitive indexes and BOLD activity within supramarginal gyri,
    intraparietal sulci, ipsilateral precentral gyrus and contralateral occipital cortex significantly
    differed between groups
  statistics:
  - about: BOLD by group term, clusters of Figure 6B
    test: voxelwise ANCOVA
    p: 0.05
    p_relation: "<"
    corrected: family-wise error
    n: 49 participants
  criterion: >-
    As fig6a-bold-score-correlation, for the BOLD by group term of the ANCOVA, with the same readings.
    S5 Fig B shows it for AMI and DMI. The repository's maps of these two (AMI_anc, DMI_anc) have
    clusters in the contralateral supramarginal and angular cortex (48, -41, 50 and 56, -48, 38), the
    ipsilateral intraparietal sulcus (-36, -43, 44), the ipsilateral middle frontal gyrus (-41, 33,
    28) and the paracingulate cortex (6, 8, 45), and none in the precentral gyrus. Reproduced when
    AMI or DMI has a significant interaction, with the steeper slope in TLE, in the supramarginal or
    intraparietal cortex of both sides. Partially reproduced when it has one on one side only. The
    other named regions are reported.
  depends_on:
  - fig5b-retention-activation
- id: fig6b-positive-in-tle-only
  statement: >-
    Where the groups differ, retention BOLD activity correlates positively with memory indexes in TLE
    patients and not in controls, as for delayed memory in the contralateral supramarginal gyrus.
  source: Figure 6B; Results, Association between BOLD activity during retention phase and cognitive scores, paragraph 1
  quote: >-
    B: ANCOVAs showed positive correlations only in TLE patients, and not in controls for three
    different memory indices
  expected:
  - quantity: Pearson r, BOLD change at MNI 45.5, -40.5, 53.5 and DMI, TLE patients (Figure 6B)
    value: 0.5
    tolerance: 0.05
  criterion: >-
    Pearson's correlation within each group at p < 0.05 between DMI and BOLD change at the cluster of
    Figure 6B, with the two readings of fig6a-bold-score-correlation for how the value is taken.
    Figure 6B prints r = 0.5 (p = 0.009) in TLE and -0.26 (p = 0.23) in controls. Reproduced when
    TLE is positive with p < 0.05 and r within tolerance, and controls have p >= 0.05 or a negative
    r. Partially reproduced when only the size of r fails. Using the coordinate of Figure 6B keeps
    the test possible when no cluster is found here. The other memory indexes with an interaction
    are reported in the same way.
- id: fig6c-insula-seeds
  statement: >-
    Resting connectivity of the two insular seeds is lower in TLE patients, a decrease in the
    salience network.
  source: Results, Alterations in RS-FC in retention phase (ROI-analysis), paragraph 1; Figure 6C, Ipsilateral Insula and Contralateral Insula
  quote: >-
    patients had decreased RSFC in salience network (as evidenced by insular SCA)
  statistics:
  - about: controls above TLE, clusters of each insular seed map
    test: FSL randomise, 5000 permutations, threshold-free cluster enhancement
    p: 0.05
    p_relation: "<"
    n: 25 controls and 21 TLE patients
  criterion: >-
    Whole-brain Pearson correlation of each seed's mean time series with every voxel, groups compared
    with FSL randomise, 5000 permutations and TFCE (Methods, Association between BOLD activity during
    retention phase and cognitive abilities), at corrected p < 0.05, the bar of Figure 6C and the cut
    of the repository's corrected maps. Data by the shared RS method. Seeds are 4 mm spheres at (-32,
    16, 8) and (34, 18, 6), the centres of the repository's seed masks. Correlations as r or Fisher z
    are readings. Covariates are not mentioned, so none is used. Reproduced when both seeds have
    voxels with controls > TLE. Partially reproduced when one has. For the ipsilateral seed, whether
    they reach the paracingulate or juxtapositional cortex and insula, as in the repository's map
    (peak 6, 14, 60), is reported. The contralateral map there is small, 26 voxels near (44, -50, 48).
- id: fig6c-ismg-ifp-seeds
  statement: >-
    Resting connectivity of the ipsilateral supramarginal and ipsilateral frontal pole seeds is lower
    in TLE patients, a decrease in the fronto-parietal network.
  source: Results, Alterations in RS-FC in retention phase (ROI-analysis), paragraph 1; Figure 6C, Ipsilateral Supramarginal and Ipsilateral Frontal Pole
  quote: >-
    patients had decreased RSFC in salience network (as evidenced by insular SCA) and ipsilateral
    fronto-parietal network (as evidenced by ipsilateral supramarginal and ipsilateral frontal pole
    SCA)
  statistics:
  - about: controls above TLE, clusters of each seed map
    test: FSL randomise, 5000 permutations, threshold-free cluster enhancement
    p: 0.05
    p_relation: "<"
    n: 25 controls and 21 TLE patients
  criterion: >-
    The method and readings of fig6c-insula-seeds, with seeds at (-62, -36, 38) and (-38, 42, 34), the
    centres of the repository's seed masks. Reproduced when both seeds have voxels with controls >
    TLE. Partially reproduced when one has. Whether the frontal pole seed's difference reaches the
    ipsilateral supramarginal or angular cortex (repository peak -52, -54, 36) and the supramarginal
    seed's the contralateral frontal cortex (46, 6, 42 and 24, 48, 12) is reported.
- id: fig6c-hippocampal-seeds
  statement: >-
    In hippocampal seed maps, TLE patients have lower resting connectivity between the two hippocampi
    and greater connectivity between hippocampus and contralateral fronto-parietal regions.
  source: Results, Alterations in RS-FC in retention phase (ROI-analysis), paragraph 1; Figure 6C, Ipsilateral Hippocampus
  quote: >-
    patients displayed decreased RSFC between C.HIPP and I.HIPP and greater RSFC between C.HIPP and
    Contralateral fronto-parietal network regions
  statistics:
  - about: group differences in both directions, hippocampal seed map
    test: FSL randomise, 5000 permutations, threshold-free cluster enhancement
    p: 0.05
    p_relation: "<"
    n: 25 controls and 21 TLE patients
  criterion: >-
    The method and readings of fig6c-insula-seeds. Which hippocampus is the seed is open. Readings are
    (a) the contralateral one (26, -16, -16), as the sentence says, and (b) the ipsilateral one (-24,
    -18, -16), as Figure 6C and the repository show. Reproduced when, for one seed, controls > TLE has
    significant voxels in the other hippocampus and TLE > controls has significant voxels in
    contralateral frontal and contralateral parietal cortex. Partially reproduced when only one of
    the two directions holds. The repository's map for (b) has 10 voxels near (30, -18, -14) for the
    first and peaks at (46, 38, 32), (48, -52, 54), (32, 0, 68) and (34, -38, 38) for the second.
EOF
python tools/claims_check.py claims/fajardo-valdez-2024.yaml paper/10.1371-journal.pone.0295142.txt
grep -nE "—|\brather\b" claims/fajardo-valdez-2024.yaml; awk 'length>112' claims/fajardo-valdez-2024.yaml | head; git status --short
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/fajardo-valdez-2024.yaml'))['claims'];ids=[c['id'] for c in d]
print(len(d),len(set(ids)),*[(k,sum(k in c for c in d)) for k in('quote','inferred','statistics','expected','criterion')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
# overlap arithmetic
g={'CH-IH':2,'CI-CFP':3,'CMT-IMT':2,'CPPL-IPPL':1,'IFP-ISMG':1,'IH-CI':1,'IH-CSMG':2,'IH-IMT':1,'IH-IPRG':4,'IH-ISMG':1,'II-CFP':2,'II-CPRC':1,'II-IFP':2,'II-ISMG':3,'IMT-CPRC':2,'IMT-CSMG':1,'TO-CPRC':1,'TO-ISMG':6,'IPPL-CSMG':1,'IPRG-ISMG':1,'ISMG-CSMG':1,'PCC-CPRC':1,'PCC-II':1,'PCG-CFP':1,'PCG-CI':5,'PCG-CSMG':1,'PCG-II':5}
a=['CH-IH','CMT-IMT','IH-CI','IH-CSMG','IH-IPRG','IMT-CSMG','PCG-CI','PCG-CSMG','PCG-II']
print(len(g),sum(g.values()),len(a),sum(g[k] for k in a),sum(g[k] for k in a)+2)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/fajardo-valdez-2024.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""#    printed beside them (r = 0.54 gives 18.1, r = -0.53 gives 17.2, with 44 df), which entering
#    group as well can only do when FC comes first and keeps its full share. Methods also say
""","""#    printed beside them (r = 0.54 gives 18.1, r = -0.53 gives 17.2, with 44 df), as happens when
#    FC comes first, keeps its full share, and group then lowers the error. This is an inference from
#    the figure, not a statement of the paper. Methods also say
""")
r("# - Table 1 order and the matrix of Figure 3A differ in labels only. Figure 3A colours","# - Figure 3A colours")
open(p,'w').write(s)
E
python tools/claims_check.py claims/fajardo-valdez-2024.yaml paper/10.1371-journal.pone.0295142.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/fajardo-valdez-2024.yaml` with 36 claims. The quote checker reports 0 problems, and I did not commit anything.

**Text read**
- **Main text:** the PubMed Central full text (PMC10936866), including the Methods, Results, legends and Table 1.
- **Supplement:** the two files supplied under `paper/` are only the responses to reviewers. Figures 1 to 6 and S1 to S5 were not supplied, so I read them from the journal's public site.
- **Code:** `alffajardo/TLE2023_fMRI` at commit `d853302`. It holds result maps, the ROI template and plotting scripts, but no statistical, preprocessing or behavioural code, although the paper says the code for the statistical models is there.
- **Possible subject-level data:** the repository's `all_array.nii.gz` is sized like the 46 subjects' connectivity matrices. I saw only its shape, range and a generic cluster summary, and no claim uses it. I did not open the dataset.

**Counts**

| Field | Claims |
|---|---|
| Quote | 35 (the other one is `inferred`, from scatter plots) |
| Statistics | 21 |
| Expected values | 12 |
| Criterion | 36 |

**Details the paper leaves open, with the readings named**
- **Cognitive score test:** Student's t, Welch's t or Mann-Whitney.
- **Connectivity scale:** Fisher z or Pearson r.
- **Connectivity term in the score models:** tested first in sequence or adjusted for group. The printed F values suggest the first, which is my inference.
- **Network-Based Statistic:** component size by extent or intensity, and run on the whole matrix or by block.
- **Covariate models:** which onset measure is used, and what onset value controls get.
- **Overlap of score-related edges with group differences:** three ways of counting "most".
- **Task model:** the period each load regressor covers, and smoothing of 6 or 5 mm.
- **Task ROIs:** their coordinates, since Table 1 lists only the resting-state ROIs. The choice between t and Mann-Whitney is also open.
- **Behaviour:** the samples and the post hoc corrections. Missed trials count as incorrect, or as dropped.
- **Retention map:** whether "both groups" means pooled or each group separately.
- **Brain-score correlations:** voxelwise or ROI-based, and how the plotted value was taken.
- **Hippocampal seed:** contralateral in the text, ipsilateral in the figure.

**Missing or contradictory in the paper**
- **Cognitive group means:** none are printed, so 18 expected values were measured from Figure 2.
- **S1 Fig:** its "Included" and "Not included" labels appear swapped. Only the swapped reading gives the stated sample sizes.
- **Accuracy tests:** their degrees of freedom imply 69 participants, but 66 were recruited.
- **Frontal operculum:** the text says activity is greater in patients, and the next sentence contradicts it. The claim is tested as written.
- **Edge labels:** they disagree between Figures 3A, 3D, 3E and S3. This and the smaller inconsistencies are listed in the file's opening comment.

## End of run

36 turns, 6 minutes, $2.52 at API prices, result: success.
