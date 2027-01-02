# reddy-2024 · claims · run 53229969228

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 1 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; grep -rl reddy . --include=* 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 400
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
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls tools; grep -l ds005009 -r --include=*.yaml --include=*.json --include=*.md . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhae273.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/reddy-2024.yaml papers/match/openneuro-ds005009.yaml; grep -n -A12 ds005009 targets/openneuro.json papers/manifest.yaml | head -60; cat tools/claims_check.py | head -80; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt && wc $TMPDIR/supp.txt; pdfinfo paper/*.pdf | grep Pages
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement exists only as a PDF, so I'll read it there. I'll also fetch the two linked code repositories.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-cercor-bhae273.supp-reddy_brainstemsensory_cerebralcortex_supplementary_revisioncercor_bhae273.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/BrightLab-ANVIL/PreProc_BRAIN; git clone -q https://github.com/BrightLab-ANVIL/Reddy_SensoryWholeBrain; for r in *; do echo "== $r"; git -C $r log -1 --format='%H %ad'; git -C $r ls-files | xargs -I{} wc -c "$r/{}"; done
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; python3 -c "import fitz" ; python3 -c "import pypdf"; which mutool gs
```

```
== PreProc_BRAIN
4cbe1dc3b704b6532ba6435cc17a8406333581f0 Wed Oct 8 12:26:52 2025 -0500
11300095 PreProc_BRAIN/DistortCorrect_singleTE_GE-bold.mov
2856 PreProc_BRAIN/README.md
722 PreProc_BRAIN/topup_datain_example.txt
3066 PreProc_BRAIN/x.PreProc_BET-3D
2500 PreProc_BRAIN/x.PreProc_BET-4D
4951 PreProc_BRAIN/x.PreProc_DistortCorrect
2819 PreProc_BRAIN/x.PreProc_DistortCorrect_FUGUE_ME.sh
5468 PreProc_BRAIN/x.PreProc_DistortCorrect_ME.sh
2506 PreProc_BRAIN/x.PreProc_MEANTS-4D
5598 PreProc_BRAIN/x.PreProc_ME_Conservative_Model.sh
1973 PreProc_BRAIN/x.PreProc_Mask-4D
2128 PreProc_BRAIN/x.PreProc_RUN_Template
2901 PreProc_BRAIN/x.PreProc_SEG-anat
7045 PreProc_BRAIN/x.PreProc_TissueReg_anat2stand.sh
3468 PreProc_BRAIN/x.PreProc_TissueReg_func2anat.sh
5906 PreProc_BRAIN/x.PreProc_TissueReg_func2anat_fmap.sh
6212 PreProc_BRAIN/x.PreProc_TissueReg_func2stand.sh
4834 PreProc_BRAIN/x.PreProc_TissueReg_func2standConcat.sh
[... 13 more lines not kept]
```

```
Exit code 1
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
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && cat Reddy_SensoryWholeBrain/README.md Reddy_SensoryWholeBrain/x.*; cat PreProc_BRAIN/README.md
```

```
## Simultaneous cortical, subcortical, and brainstem mapping of sensory activation
This analysis code is shared alongside the manuscript found here: https://doi.org/10.1101/2024.04.11.589099

Relevant data files can be found on OpenNeuro: https://doi.org/10.18112/openneuro.ds005009.v1.0.0

## Code
### MRI pre-processing and registration
All anatomical and functional MRI pre-processing and registration scripts can be found at https://github.com/BrightLab-ANVIL/PreProc_BRAIN

Detailed information on tedana and multi-echo fMRI analysis can be found at https://tedana.readthedocs.io

### Subject-level fMRI analysis
x.GLM_REML_ICA.sh: Subject-level modeling

### Group-level fMRI analysis
x.GLM_Group_WholeBrain.sh: Group-level modeling for whole-brain analyses

x.GLM_Group_Brainstem.sh: Group-level modeling for brainstem-specific analyses
#!/bin/bash
#This script uses subject-level beta coefficient maps to create a group-level general linear model using FSl randomise.
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PreProc_BRAIN && git log --format='%h %ad %s' --date=short | head -20; for f in x.PreProc_VolReg-4D_ME.sh x.PreProc_BET-3D x.PreProc_DistortCorrect_FUGUE_ME.sh x.PreProc_ME_Conservative_Model.sh x.PreProc_TissueReg_func2anat_fmap.sh x.PreProc_TissueReg_anat2stand.sh x.PreProc_TissueReg_func2standConcat.sh x.PreProc_fmapPrep.sh; do echo "##### $f"; grep -vE '^\s*$' $f; done
```

```
<persisted-output>
Output too large (39.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2873c19d-899e-49a4-aa11-5ed113d144e2/tool-results/b2s0cdmrd.txt

Preview (first 2KB):
4cbe1dc 2025-10-08 Merge pull request #32 from BrightLab-ANVIL/revert-31-beccaclements99-patch-2
308b081 2025-08-20 Update x.PreProc_ME_Conservative_Model.sh
1ee8589 2025-08-20 Revert "Delete x.PreProc_ME_Conservative_Model.sh"
c3c8397 2025-01-30 Merge pull request #31 from BrightLab-ANVIL/beccaclements99-patch-2
17bcb9d 2025-01-30 Delete x.PreProc_ME_Conservative_Model.sh
557d3e2 2024-11-22 Merge pull request #30 from beccaclements99/master
0cb44de 2024-11-21 accepted column number
9f57b7c 2024-11-21 Update x.PreProc_ME_Conservative_Model.sh
395b3a2 2024-02-25 Merge pull request #29 from n-reddy/reg_fmap
c4caa51 2024-02-19 Add registration and distortion correction code
709fae2 2023-12-13 Merge pull request #28 from beccaclements99/columnerror
aa8fdbd 2023-12-13 Searches for the column called classification in the manual_classification.tsv file and uses that column, rather than always using the 17th column (accounts for Rica update)
3d2c1ac 2023-11-14 Merge pull request #27 from kristinazvolanek/master
b67f6a6 2023-11-13 Add comments and remove hard coding
b44d8b8 2023-11-13 Automatically extract rejected and accepted components. Account for extra TRs in CO2 regressor
e729462 2023-08-31 Merge pull request #26 from n-reddy/fmap
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
ls -t claims | head -3; grep -ln "RANDOMISE\|3dMEMA\|randomise" claims/*.yaml | head; git diff --stat; sed -n 80,140p tools/claims_check.py; grep -n -A25 '"data": {' schemas/claims.schema.json
```

```
zhuang-2025.yaml
zynudheen-2026.yaml
zhong-2026.yaml
claims/bierlich-2024.yaml
claims/dabbagh-2024.yaml
claims/fajardo-valdez-2024.yaml
claims/hemmerling-2023.yaml
claims/kobayashi-2022.yaml
claims/matran-fernandez-2017.yaml
claims/mcguire-2014.yaml
claims/sedlinska-2023.yaml
claims/sicardi-2026.yaml
claims/stevenson-2020.yaml
    texts = [t for p in paper_paths for t in flattenings(p.read_text(encoding="utf-8", errors="replace"))]
    problems = 0
    for err in schema("claims").iter_errors(_plain(doc)):
        print("SCHEMA", "/".join(str(x) for x in err.path) or "(top level)", err.message)
        problems += 1
    quotes = values = 0
    for c in doc.get("claims", []):
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PreProc_BRAIN && for f in x.PreProc_VolReg-4D_ME.sh x.PreProc_BET-3D x.PreProc_DistortCorrect_FUGUE_ME.sh x.PreProc_fmapPrep.sh x.PreProc_TissueReg_func2anat_fmap.sh; do echo "##### $f"; grep -vE '^\s*$' $f | grep -vE 'echo "(Input|\*|Insuff)'; done
```

```
##### x.PreProc_VolReg-4D_ME.sh
#!/bin/sh
# x.PreProc_VolReg-4D_ME
# For use with multi-echo data
# Uses 3dvolreg to register the first echo to a reference image, saves motion parameters,
# and applies the same motion parameters to the rest of the echoes using 3dAllineate
# Your input files must be named ${input_prefix}_${echonum}.nii.gz
if [ $# -ne 7 ]
then
    echo
    echo "Example usage: ./x.PreProc_VolReg-4D_ME.sh '~/func/BHAUD' 'pilot-01_BHAUD' 5 '~/func/BHAUD/pilot-01_BHAUD_1' 0 ~/func 0"
    exit
fi
#define inputs
input_folder=${1}
input_prefix=${2}
num_echoes=${3}
ref_file=${4}
ref_vol=${5}
output_dir=${6}
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/PreProc_BRAIN && for f in x.PreProc_TissueReg_anat2stand.sh x.PreProc_TissueReg_func2standConcat.sh x.PreProc_Transform_nonlin.sh x.PreProc_ME_Conservative_Model.sh; do echo "##### $f"; grep -vE '^\s*$' $f | grep -vE 'echo "(Input|\*|Insuff)'; done
```

```
##### x.PreProc_TissueReg_anat2stand.sh
#!/bin/sh
# x.PreProc_TissueReg_anat2stand.sh
# Registers an image in anatomical space to standard space
# Outputs are transformation matrices for anat2stand and stand2anat
# Uses FNIRT in FSL (nonlinear)
# Currently works only for 2mm MNI space. To use with a different standard, will have to find a different --config file to use with FNIRT
if [ $# -ne 8 ]
then
    exit
fi
#define inputs
input_file_anat_brain=${1}
input_file_anat=${2}
input_file_stand_brain=${3}
input_file_stand=${4}
input_file_stand_mask=${5}
output_dir=${6}
subject=${7}
lesion_mask="${8}"
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
head -150 claims/hemmerling-2023.yaml; grep -n "atlas" claims/stevenson-2020.yaml claims/kobayashi-2022.yaml claims/hemmerling-2023.yaml | head -30; grep -n "data: " claims/{hemmerling-2023,stevenson-2020,kobayashi-2022,sedlinska-2023,sicardi-2026}.yaml | sort | uniq -c | head -40; grep -rhoiE "atlas[^.]{0,120}(with_inputs|outside|data: dataset)[^.]*" claims/*.yaml | head -15
```

```
# Claims for Hemmerling, Hoggarth, Sandhu, Parrish & Bright (2023), Human Brain Mapping, "Spatial
# distribution of hand-grasp motor task activity in spinal cord functional magnetic resonance
# imaging", doi:10.1002/hbm.26458, with data in OPENNEURO:ds004616.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader), version pilot-21.
#
# Text read: the article as served by PubMed Central (PMC10619382, JATS XML flattened to text), in
# paper/10.1002-hbm.26458.txt (main text, Methods, main figure legends), and the supplement as a PDF
# (Tables S1 and S2, Figures S1 to S11), in paper/10.1002-hbm.26458.supp-HBM-44-5567-s001.pdf. The
# supplement's figures were read as images. The main figures were not supplied, so values printed
# only in Figures 2 to 7 (such as the percentages on the bars of Figure 4) are not recorded here.
#
# Code: the paper links none. Its physiological and task scripts are called bespoke or custom MATLAB
# and are not given. The Data Availability Statement cites the dataset's version 1.0.0
# (doi:10.18112/openneuro.ds004616.v1.0.0). The archive gives the dataset this paper's title, and a
# later snapshot, 1.1.1, existed when this file was written. Nothing else about the dataset was read.
#
# Data the paper used, as it reports them.
# - 30 healthy adults scanned, 4 excluded (image artifacts, an incidental finding, technical issues
#   with force recordings), 26 analysed (25.8 +/- 4.5 years, 9 M). Two sessions each, S1 before and
[... 176 more lines not kept]
```

**Agent**

The main figures weren't supplied, and the text contradicts itself on where the thalamic foot activity lies. I'll try to get the paper's own open-access figures to settle that.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs && cd $TMPDIR/figs && curl -sSL -m 120 -o f.zip -w '%{http_code} %{content_type} %{size_download}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11212354/supplementaryFiles?includeInlineImage=true"; python3 -I -m zipfile -l f.zip
```

Result: the fetched text is not kept.

**Agent**

That download was streaming slowly. I'll try a few sources in parallel with short limits, and check what the partial zip already holds.

**Agent calls Bash**

```bash
cd $TMPDIR/figs && python3 -I - f.zip <<'E'
import re,sys
d=open(sys.argv[1],'rb').read()
for m in re.finditer(b'PK\x03\x04',d):
    i=m.start(); n=int.from_bytes(d[i+26:i+28],'little'); print(i,d[i+30:i+30+n])
E
(curl -sSL -m 50 -o g.zip -w 'zip %{http_code} %{size_download}\n' "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11212354/supplementaryFiles?includeInlineImage=true" 2>&1) &
(curl -sSL -m 50 -o pmc.html -w 'pmc %{http_code} %{size_download}\n' "https://pmc.ncbi.nlm.nih.gov/articles/PMC11212354/" 2>&1; grep -oE 'https://cdn[^"]*\.jpg' pmc.html | sort -u) &
(curl -sSL -m 50 -o bx.html -w 'biorxiv %{http_code} %{size_download}\n' "https://www.biorxiv.org/content/10.1101/2024.04.11.589099v1.full" 2>&1; grep -oE 'https://[^"]*F[0-9]\.large\.jpg' bx.html | sort -u) &
wait; ls -la
```

Result: the fetched text is not kept.

**Agent**

Figures 2 and 3 are complete in the partial zip, so I'll extract them.

**Agent calls Bash**

```bash
cd $TMPDIR/figs && python3 -I - f.zip . <<'E'
import re,sys,zlib
d=open(sys.argv[1],'rb').read()
for m in re.finditer(b'PK\x03\x04',d):
    i=m.start(); n=int.from_bytes(d[i+26:i+28],'little'); e=int.from_bytes(d[i+28:i+30],'little')
    name=d[i+30:i+30+n].decode(); meth=int.from_bytes(d[i+8:i+10],'little'); b=d[i+30+n+e:]
    if name in('bhae273f4.gif','bhae273f3.jpg','bhae273f2.jpg'):
        o=zlib.decompressobj(-15); r=o.decompress(b) if meth==8 else b
        open(sys.argv[2]+'/'+name,'wb').write(r); print(name,meth,len(r),o.eof)
E
echo $TMPDIR
```

```
bhae273f4.gif 8 5623 True
bhae273f3.jpg 8 38096 True
bhae273f2.jpg 8 138857 True
/tmp/claude-1001
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/bhae273f3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/bhae273f2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/bhae273f4.gif"
}
```

Result: no output.

**Agent**

Figure 3 settles it: foot activity in the thalamus lies lateral to hand activity. That agrees with the Discussion, so the Results' "medial" is a slip. Writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/reddy-2024.yaml <<'E'
# Claims for Reddy, Clements, Brooks & Bright (2024), Cerebral Cortex, "Simultaneous cortical,
# subcortical, and brainstem mapping of sensory activation", doi:10.1093/cercor/bhae273, with data
# in OPENNEURO:ds005009.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (Reader), version pilot-21.
#
# Text read: the article as served by PubMed Central (PMC11212354, JATS XML flattened to text), in
# paper/10.1093-cercor-bhae273.txt (main text, Methods, figure legends), and the supplement as a PDF
# (Supplementary Table 1, Figures 1 to 5, the tSNR methods), read in full. The main figures were not
# supplied. Figures 2 and 3 were read as images from the same PMC deposit, through Europe PMC.
# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results.
#
# Code read.
# - BrightLab-ANVIL/Reddy_SensoryWholeBrain at b4f5aac35459b076f20a72baab2b8d0aebf1c84a (2024-04-15):
#   the subject-level model (x.GLM_REML_ICA.sh), 3dMEMA (x.GLM_Group_WholeBrain.sh) and randomise
#   (x.GLM_Group_Brainstem.sh). It has no script for clustering, the paired tests, tSNR, the
#   regressor or the medulla mask, and no component labels.
# - BrightLab-ANVIL/PreProc_BRAIN at 4cbe1dc3b704b6532ba6435cc17a8406333581f0 (2025-10-08): a shared
#   preprocessing library. It holds no script for the tedana call or the percent signal change.
# - Both group scripts loop over "subject" but build file names from "sub_ID", which is never set in
#   them. As published they would not find the subjects' files. One map per subject is meant.
#
# Dataset version: the paper cites 1.0.0 (doi:10.18112/openneuro.ds005009.v1.0.0). Nothing of the
# dataset but its title, version and count of subjects (15) was read.
#
# Data the paper used, as it reports them.
# - 16 right-handed healthy adults scanned, 1 excluded (incidental finding), 15 analysed (6 M, 26 +/-
#   3 years). Supplementary Table 1: sub-01 to sub-10 have two right-hand (RH) and two left-hand (LH)
#   runs, run 1 on day 1 and run 2 on day 2. sub-06 to sub-10 also have two right-foot (RF) runs on
#   those two days. sub-11 to sub-15 have two RF runs only, on one day. So n = 10 per stimulus and 60
#   functional scans.
# - Siemens 3T Prisma, 32-channel coil (64-channel for the MPRAGE of sub-11 to sub-14). Multi-echo
#   MPRAGE, 1 mm, three echoes combined by root mean square. Gradient-echo field map, TEs 4.92/7.38 ms.
# - Functional scans: multiband 2, GRAPPA 2, TR 2.2 s, TEs 13.4/39.5/65.6 ms, 1.731 x 1.731 x 4 mm,
#   44 slices, 235 volumes, with a Single Band reference (SBRef) image.
# - Stimulus: brushing by hand at 1 Hz, 12 repeats of 20 s brush and 20 s rest.
#
# Outside data: none of measurement. The paper uses these public templates and atlases, which only
# name places in the brain, so the claims keep the default "data: dataset". They are to be pinned.
# MNI152 1 mm template; Harvard-Oxford cortical (pre- and postcentral gyrus at 25%, insula at 50%)
# and subcortical (putamen and brainstem at 50%) atlases; Julich histological atlas (S2 at 50%);
# Saranathan et al. (2021) thalamic atlas (pulvinar, ventral posterolateral nucleus, VPL); SUIT
# probabilistic cerebellum atlas; for the medullary nuclei, Paxinos et al. (2012) and Adil et al.
# (2021). Sources: legends of Figure 2 and Supplementary Figure 1; Results, Brainstem activation,
# paragraph 2.
#
# SHARED METHODS, cited by name in the criteria.
# - M1, preprocessing (Structural and Functional MRI preprocessing). fsl_anat on the T1 image. FSL
#   6.0.7.2, AFNI 23.2.12. First 10 volumes removed (225 left). 3dvolreg of echo 1 to the SBRef, its
#   transform applied to all echoes with 3dAllineate. bet, then FUGUE. tedana 23.0.1 for the optimal
#   combination (ME-OC) and the ICA. Components accepted or rejected by hand (O1). ME-OC to percent
#   signal change. No smoothing. From the code: bet with -R; field map by fsl_prepare_fieldmap with
#   a TE difference of 2.46 ms; fugue with its default direction.
# - M2, subject model (Subject-level model; x.GLM_REML_ICA.sh). One model per subject and stimulus over
#   both runs, 3dREMLfit: Legendre polynomials to order 4 per run (-polort 4), six motion parameters
#   demeaned per run and stacked over runs, each run's rejected components as they are, padded with
#   zeros in the other run, and the demeaned task regressor, which is the brushing blocks convolved
#   with the canonical double-gamma HRF (O2). It gives one beta and one t map.
# - M3, standard space (Whole-brain group analysis; the PreProc_BRAIN scripts). epi_reg with the field
#   map, flirt (12 parameters) and fnirt (T1_2_MNI152_2mm), the transforms concatenated, beta and t
#   maps resampled to the 1 mm MNI template by applywarp at its default interpolation.
# - M4, whole-brain group (same section; x.GLM_Group_WholeBrain.sh). 3dMEMA on beta and t maps, one
#   sample, 10 subjects per stimulus, -max_zeros 0.25 -model_outliers -unequal_variance. Right-sided,
#   p < 0.001, cluster-level alpha < 0.05 with 3dFWHMx, 3dClustSim and 3dClusterize (O4). "Significant
#   voxels" of a whole-brain map are those in the clusters that pass.
# - M5, brainstem group (Brainstem-specific group analysis; x.GLM_Group_Brainstem.sh). FSL randomise
#   on the beta maps inside the medulla mask, one sample (-1), TFCE (-T), 1024 permutations,
#   right-sided, family-wise corrected p < 0.05 (TFCE_corrp).
# - M6, medulla mask (same section). Harvard-Oxford brainstem at 50%, slices above the cuneate and
#   gracile nuclei removed by hand, and the mask extended down to the lower limit of the MNI
#   template (O5).
# - M7, "activity in a region". The paper judges it by eye, against atlas outlines (Figures 2 and 3).
#   Here a stimulus is active in a region when at least one significant voxel lies inside the atlas
#   region on the named side (left and right split at MNI x = 0). The paper sets no minimum extent,
#   and it counts overlap by single voxels (Results, Brainstem activation, paragraph 2). The number
#   of significant voxels on both sides is always reported.
#
# DETAILS LEFT OPEN by the paper, with the readings its text allows. A criterion that uses the method
# concerned rests on them, every reading is run, and the outcome is the one they all give.
# - O1, the manual classification of components. The criteria are in Reddy et al. (2024b), which is
#   cited and not supplied; the component lists are not in the paper or its code. (a) the authors'
#   own labels, if the dataset holds them, which then decide; (b) the criteria of Reddy et al. (2024b)
#   applied by hand; (c) the automatic classification of tedana 23.0.1, which the authors started
#   from and revised (Discussion, Limitations, paragraph 3).
# - O2, the double-gamma HRF, no function or parameters named. (a) the SPM form (peaks 6 and 16 s, ratio
#   1/6); (b) FSL's double gamma.
# - O3, how the two runs of a stimulus, mostly from different days, come to share one space, as the
#   two-run model needs. (a) both runs realigned to the SBRef of run 1; (b) each run realigned to
#   its own SBRef ("taken at the start of the scan"), then run 2 registered to run 1.
# - O4, cluster settings. Neighbours touching by (a) faces, (b) faces or edges, (c) faces, edges or
#   corners (3dClusterize needs one and the paper names none). Smoothness from 3dFWHMx on the subject
#   residuals, averaged, as (i) the ACF parameters or (ii) a Gaussian FWHM. The cluster test is
#   one-sided, as the t-tests are. The group mask is not named; the MNI152 1 mm brain mask is the
#   standard choice.
# - O5, the top of the medulla mask, cut by hand at a level not given, and the shape of its downward
#   extension. Used as it is if the dataset holds the mask. If not, the top is the highest slice
#   holding cuneate or gracile nucleus in (a) the atlas of Adil et al. (2021) or (b) the plates of
#   Paxinos et al. (2012), and the extension is the MNI brain mask below the atlas brainstem. A top
#   4 mm (one acquired slice) higher or lower is shown as a variant that does not decide.
# - O6, the threshold of the SUIT lobules, not given. (a) the maximum-probability label map; (b) each
#   lobule at 50%, the threshold the paper uses for its other volumetric atlases.
# - O7, the position of activity when two stimuli are compared, judged by eye in the paper. (a) the
#   center of mass of the significant voxels concerned; (b) the voxel with the highest t.
# - Block onsets. The text gives the order (brush, then rest) but no time for the first block. They
#   are taken from the dataset's event timing, shifted by the 10 removed volumes (22 s).
# Less likely to matter, to be recorded as deviations: tedana's other settings (defaults), the ICA
# seed, the echo spacing and unwarping direction given to epi_reg (from the scan's metadata).
#
# Inconsistencies inside the paper that bear on claims.
# - Thalamus: the Results put foot activity "medial to the hand stimuli". The Discussion puts hand
#   activity medial to foot activity, and Figure 3 shows the same (foot voxels on the lateral side).
#   The claim follows the Discussion and the figure. See thalamus-hand-medial-to-foot.
# - Subject level, foot: the main text says no subject had significant right-foot clusters in the
#   brainstem. Supplementary Figure 5 shows some for sub-10, "noise" in the voxels around. See
#   subject-level-no-foot-brainstem.
# - Right hand and right foot in the medulla: one shared voxel in the Results, none "in the depicted
#   slices" in the legend of Figure 4. These agree if the voxel is in a slice not shown.
#
# Not made into claims: that the brainstem tSNR lies within the range of Mohamed et al. (2024), as
# the paper prints neither number, and the interpretations of the Discussion.
schema_version: 2
paper: doi:10.1093/cercor/bhae273
claims:
- id: s1-contralateral
  statement: Brushing of the right hand, left hand and right foot each gives significant group-level
    activation in the contralateral primary somatosensory cortex (S1).
  source: Results, Cortical activation, paragraph 1; Figure 2
  quote: significant group-level cortical activation was found in the contralateral S1 for all sensory
    stimuli
  statistics:
  - test: right-sided one-sample t-test (3dMEMA), per stimulus
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants per stimulus
  criterion: Maps by M1 to M4, region test by M7 in the postcentral gyrus of the Harvard-Oxford cortical
    atlas at 25% (legend of Figure 2). Reproduced when all three stimuli have significant voxels in the
    contralateral gyrus. Partially reproduced when one or two have. Open details O1 to O4.
- id: s1-somatotopy
  statement: In S1, right-foot activity lies next to the inter-hemispheric fissure and right-hand
    activity lies lateral to it, as in the sensory homunculus.
  source: Results, Cortical activation, paragraph 1; Figure 3
  quote: Right-foot activity was located next to the inter-hemispheric fissure, with right-hand activity
    found laterally, aligning with the respective regions of the sensory homunculus
  criterion: Significant voxels (M1 to M4) inside the left postcentral gyrus (Harvard-Oxford, 25%).
    Reproduced when the right-foot position is closer to the midline (smaller absolute MNI x) than the
    right-hand position under both readings of O7. For the right hand the small separate cluster
    at the fissure, which the paper reports apart (right-hand-fissure-cluster), is left out, and the
    result with it is shown. Distances from the midline are reported. Open details O1 to O4 and O7.
  depends_on:
  - s1-contralateral
- id: s2-activation
  statement: All three stimuli activate the secondary somatosensory cortex (S2), bilaterally for either
    hand and only contralaterally for the right foot.
  source: Results, Cortical activation, paragraph 1; Figure 2
  quote: Secondary somatosensory cortex (S2) activity was also seen for all stimuli; hand stimuli
    demonstrated bilateral activity, and the foot stimulus demonstrated only contralateral activity
  statistics:
  - test: right-sided one-sample t-test (3dMEMA), per stimulus
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants per stimulus
  criterion: Maps by M1 to M4, region test by M7 in S2 of the Julich histological atlas at 50% (legend of
    Figure 2), which is the atlas's parietal operculum areas OP1 to OP4 together. Reproduced when each
    hand has significant voxels in S2 on both sides and the right foot has them on the left and none
    on the right. Partially reproduced when all three stimuli are active in contralateral S2 but
    another part fails. Open details O1 to O4.
- id: s2-somatotopy
  statement: In the contralateral S2, right-foot activation is medial to right-hand activation.
  source: Results, Cortical activation, paragraph 1; Figure 3
  quote: Foot activation was observed medial to hand activation in S2
  criterion: Significant voxels (M1 to M4) inside left S2 (Julich, 50%). Reproduced when the right-foot
    position has a smaller absolute MNI x than the right-hand position under both readings of O7. Open
    details O1 to O4 and O7.
  depends_on:
  - s2-activation
- id: right-hand-fissure-cluster
  statement: The right-hand stimulus also activates a small region next to the inter-hemispheric
    fissure, in the leg and foot part of S1.
  source: Results, Cortical activation, paragraph 1; Discussion, Whole-brain sensory activation,
    paragraph 3; Supplementary Figure 1
  quote: For the right-hand task, a small region of activation was also seen next to the inter-hemispheric
    fissure
  statistics:
  - test: right-sided one-sample t-test (3dMEMA)
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants
  criterion: Right-hand map by M1 to M4. The paper does not bound the region. The readings are (a) a
    significant right-hand cluster, separate from the lateral hand cluster, that shares at least one
    voxel with the significant right-foot cluster in S1; (b) such a cluster inside the left pre- or
    postcentral gyrus (Harvard-Oxford, 25%) whose nearest voxel is within 10 mm of the midline.
    Supplementary Figure 1 labels it "Primary somatosensory cortex (foot)". Reproduced when both hold.
    Partially reproduced when one does. Open details O1 to O4.
- id: m1-contralateral
  statement: All three stimuli give significant activation in the contralateral primary motor cortex
    (M1), in the precentral gyrus.
  source: Results, Cortical activation, paragraph 2; Figure 2; Supplementary Figure 1
  quote: all stimuli had significant activation in the contralateral primary motor cortex (M1) in the
    precentral gyrus
  statistics:
  - test: right-sided one-sample t-test (3dMEMA), per stimulus
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants per stimulus
  criterion: As s1-contralateral, in the precentral gyrus (Harvard-Oxford, 25%). At 25% this region
    meets the postcentral one, and a voxel in both counts for the gyrus with the higher probability.
    Reproduced when all three stimuli have significant voxels in the contralateral gyrus.
    Partially reproduced when one or two have. Open details O1 to O4.
- id: m1-somatotopy
  statement: M1 activity lies just anterior to the S1 activity of the same stimulus and follows the motor
    homunculus.
  source: Results, Cortical activation, paragraph 2; Figure 2; Supplementary Figure 1
  quote: Similar to somatosensory cortex activity, locations of M1 activity aligned with regions of the
    motor homunculus, just anterior to S1 activity
  criterion: Significant voxels (M1 to M4) in the contralateral precentral and postcentral gyri, assigned
    as in m1-contralateral. Reproduced when, for each stimulus, the M1 position is anterior (larger
    MNI y) to the S1 position, and the right-foot M1 position is closer to the midline than the
    right-hand one, under both readings of O7. Partially reproduced when one of these two parts holds.
    The right-hand cluster at the fissure is treated as in s1-somatotopy. Open details O1 to O4 and O7.
  depends_on:
  - m1-contralateral
  - s1-contralateral
- id: thalamus-hands
  statement: Both hand stimuli give significant activation in the contralateral thalamus, in a region
    roughly matching the pulvinar.
  source: Results, Subcortical activation, paragraph 1; Figure 2
  quote: Both hand stimuli demonstrated significant activation in the contralateral thalamus, in a region
    roughly aligning with the pulvinar nucleus
  statistics:
  - test: right-sided one-sample t-test (3dMEMA), per stimulus
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants per stimulus
  criterion: Maps by M1 to M4, region test by M7 in the pulvinar of the Saranathan atlas (legend of Figure
    2). Reproduced when each hand has significant voxels in the contralateral pulvinar, and more there
    than in the contralateral VPL, since the Discussion (Whole-brain sensory activation, paragraph 4)
    says hand activity aligned "more closely with the pulvinar region". Partially reproduced when both
    hands, or one, have significant voxels in the contralateral thalamus without meeting this. The
    threshold of this atlas is not given; its label map is used as distributed, a standard choice.
    Open details O1 to O4.
- id: thalamus-foot-subthreshold
  statement: The right-foot stimulus gives no thalamic cluster that passes the cluster threshold, but at
    p < 0.005 without clustering it shows activity in the contralateral thalamus that matches the
    ventral posterolateral nucleus (VPL).
  source: Results, Subcortical activation, paragraph 1; Figure 3
  quote: While it did not pass the clustering threshold, the foot stimulus also showed activity in the
    contralateral thalamus, medial to the hand stimuli and aligning with the ventral posterolateral
    nucleus
  statistics:
  - test: right-sided one-sample t-test (3dMEMA), voxelwise
    p: 0.005
    p_relation: "<"
    n: 10 participants
  criterion: Right-foot map by M1 to M4, and the same map at right-sided p < 0.005 without clustering
    (Whole-brain sensory activation group analysis). Reproduced when no significant cluster (M4) has
    voxels in the left thalamus (Saranathan atlas, all nuclei) and voxels at p < 0.005 lie in the left
    VPL. Partially reproduced when only the second part holds. At p < 0.005 some voxels are expected by
    chance, so the share of VPL voxels that pass is reported with the share over the whole brain
    and in the right VPL. The position against the hand is judged in
    thalamus-hand-medial-to-foot. Open details O1 to O4.
- id: thalamus-hand-medial-to-foot
  statement: In the contralateral thalamus, hand activity is medial to foot activity.
  source: Discussion, Whole-brain sensory activation, paragraph 4; Figure 3
  quote: While right-foot activity aligned with the VPL when compared to the Saranathan thalamic atlas
    ... right-hand and left-hand activity were medial to the VPL ... Errante et al. (2023) also saw that
    hand activity was medial to foot activity and had more pulvinar involvement, consistent with our
    results
  criterion: In the left thalamus (Saranathan atlas, all nuclei), the significant right-hand voxels (M4)
    against the right-foot voxels at p < 0.005 without clustering, the maps of Figure 3. Reproduced when
    the right-hand position has a smaller absolute MNI x than the right-foot position under both
    readings of O7. The Results (Subcortical activation, paragraph 1) state the opposite, foot activity
    "medial to the hand stimuli". Figure 3 shows the foot voxels on the lateral side, so the
    Discussion is followed, and a result in the other direction is not reproduced and is reported as
    matching the sentence in the Results. Open details O1 to O4 and O7.
  depends_on:
  - thalamus-hands
  - thalamus-foot-subthreshold
- id: cerebellum-hands
  statement: Both hand stimuli activate the ipsilateral cerebellum, in lobules V/VI and VIIIa/b.
  source: Results, Subcortical activation, paragraph 2; Figure 2
  quote: Both hand stimuli demonstrated activity in the ipsilateral cerebellum, in lobules V/VI and VIIIa/b
  statistics:
  - test: right-sided one-sample t-test (3dMEMA), per stimulus
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants per stimulus
  criterion: Maps by M1 to M4, region test by M7 in the SUIT lobules (legend of Figure 2). Reproduced when
    each hand has significant ipsilateral voxels in lobules V or VI and in lobules VIIIa or VIIIb.
    Partially reproduced when at least one of these four combinations of hand and lobule pair holds.
    Counts per lobule are reported. Open details O1 to O4 and O6.
- id: cerebellum-foot
  statement: The right-foot stimulus activates the ipsilateral cerebellum, in lobules I to IV and VIIIb.
  source: Results, Subcortical activation, paragraph 2; Figure 2
  quote: The foot stimulus demonstrated ipsilateral activity in lobules I to IV and VIIIb
  statistics:
  - test: right-sided one-sample t-test (3dMEMA)
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants
  criterion: As cerebellum-hands, for the right foot. Reproduced when there are significant voxels in right
    lobules I to IV and in right lobule VIIIb. Partially reproduced when in one of them. Open details
    O1 to O4 and O6.
- id: cerebellum-right-hand-contralateral
  statement: The right-hand stimulus, and no other, also activates the contralateral cerebellar lobules
    VIIIa/b.
  source: Results, Subcortical activation, paragraph 2; Discussion, Whole-brain sensory activation,
    paragraph 5
  quote: The right-hand stimulus additional demonstrated activity in contralateral lobules VIIIa/b
  statistics:
  - test: right-sided one-sample t-test (3dMEMA)
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants
  criterion: As cerebellum-hands. Reproduced when the right hand has significant voxels in left lobules
    VIIIa or VIIIb and the left hand and the right foot have none in the contralateral VIIIa or VIIIb
    (the Discussion says "during the right-hand stimulus only"). Partially reproduced when the right
    hand has them and another stimulus does too. Open details O1 to O4 and O6.
- id: putamen-contralateral
  statement: All three stimuli activate the contralateral putamen.
  source: Results, Subcortical activation, paragraph 3; Figure 2
  quote: activity was also detected in the contralateral putamen for all stimuli
  statistics:
  - test: right-sided one-sample t-test (3dMEMA), per stimulus
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants per stimulus
  criterion: Maps by M1 to M4, region test by M7 in the putamen of the Harvard-Oxford subcortical atlas at
    50% (legend of Figure 2). Reproduced when all three stimuli have significant voxels in the
    contralateral putamen. Partially reproduced when one or two have. Open details O1 to O4.
- id: putamen-somatotopy
  statement: In the contralateral putamen, foot activity is superior to hand activity.
  source: Results, Subcortical activation, paragraph 3; Figure 3
  quote: Foot putamen activity was located superior to hand putamen activity
  criterion: Significant voxels (M1 to M4) of the right hand and the right foot, the stimuli of Figure 3,
    inside the left putamen (Harvard-Oxford, 50%). Reproduced when the right-foot position has a larger
    MNI z than the right-hand position under both readings of O7. In Figure 3 the foot cluster
    runs above the outline of the putamen, so the result for the whole clusters that touch the
    putamen is shown as a variant. Open details O1 to O4 and O7.
  depends_on:
  - putamen-contralateral
- id: insula-foot-only
  statement: The foot stimulus, and neither hand stimulus, activates the left posterior insular cortex, in
    a region close to but distinct from S2.
  source: Results, Subcortical activation, paragraph 3; Supplementary Figure 1
  quote: For the foot stimulus only, activity was additionally detected in the left posterior insular
    cortex ( Supplementary Fig. 1 ) in a region close to, but distinct from, the secondary somatosensory
    cortex
  statistics:
  - test: right-sided one-sample t-test (3dMEMA)
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants
  criterion: Maps by M1 to M4, region test by M7 in the insular cortex of the Harvard-Oxford cortical atlas
    at 50% (legend of Supplementary Figure 1). Reproduced when the right foot has significant voxels in
    the left insula, their center of mass lies in the posterior half of that region (split at the
    middle of its MNI y extent, as the paper gives no border), and neither hand has significant
    voxels in the contralateral insula. Partially reproduced when the foot part holds and a hand is
    active there too. Whether the foot voxels form a cluster apart from the one in S2 is reported.
    Open details O1 to O4.
- id: whole-brain-medulla-hands
  statement: In the whole-brain analysis both hand stimuli activate the ipsilateral medulla, over a large
    region that is not specific to the cuneate nuclei.
  source: Results, Brainstem activation, paragraph 1; Figure 2
  quote: In the whole-brain group analysis, brainstem activation was detected in the ipsilateral medulla
    for right- and left-hand stimuli ... However, areas of significant activation encompassed a large
    region, not specific to the cuneate nuclei associated with hand sensation
  statistics:
  - test: right-sided one-sample t-test (3dMEMA), per stimulus
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants per stimulus
  criterion: Maps by M1 to M4. The medulla is taken as the mask M6, the only bound of it the paper gives.
    Reproduced when each hand has significant voxels in the ipsilateral half of the mask and, for
    each hand, significant voxels of the brainstem (Harvard-Oxford, 50%, extended as in M6) also lie
    outside the cuneate nuclei. Partially reproduced when one hand meets this, or when the ipsilateral
    part alone holds. The paper gives no size for "large", so the volumes inside and outside the
    nuclei are reported. The nuclei are those of Adil et al. (2021) or Paxinos et al. (2012), the
    atlases the paper cites for them. Open details O1 to O5.
- id: whole-brain-no-foot-brainstem
  statement: In the whole-brain analysis the right-foot stimulus gives no significant cluster in the
    brainstem.
  source: Results, Brainstem activation, paragraph 1
  quote: At the whole-brain level, no significant cluster of activation related to stimulation of the
    right foot was detected in the brainstem
  criterion: A claim of absence, judged on the paper's test, M4, for the right foot (p < 0.001, cluster
    alpha < 0.05). Reproduced when no significant voxel lies in the brainstem (Harvard-Oxford
    subcortical atlas at 50%, extended down as in M6); not reproduced when any does. Clusters centered in
    the cerebellum that touch the mask's edge are reported apart, as Figure 2 shows cerebellar clusters
    beside the medulla. The highest t in the right medulla is given either way, since the Discussion
    says activity was "similarly seen in the ipsilateral medulla". Open details O1 to O4.
- id: brainstem-ipsilateral-clusters
  statement: The brainstem-specific analysis finds significant activation in the medulla for the right
    hand, the left hand and the right foot, each on the side of the stimulus.
  source: Results, Brainstem activation, paragraph 2; Figure 4
  quote: Significant clusters of activation related to the right-hand, left-hand, and right-foot stimuli
    were detected in the medulla ( Fig. 4 ). For all stimuli, significant activation was found
    ipsilateral to the stimulus
  statistics:
  - test: right-sided one-sample t-test with permutation (RANDOMISE, TFCE), per stimulus
    p: 0.05
    p_relation: "<"
    corrected: family-wise error (TFCE_corrp)
    n: 10 participants per stimulus
  criterion: Maps by M1 to M3, M5 and M6. Reproduced when each stimulus has significant voxels and their
    position is in the ipsilateral half of the medulla under both readings of O7. Partially reproduced
    when one or two stimuli meet this. The share of significant voxels on the ipsilateral side is
    reported. Open details O1 to O3, O5 and O7.
- id: brainstem-nuclei
  statement: Hand activation in the medulla lies in the ipsilateral cuneate nuclei, and foot activation in
    the ipsilateral gracile nucleus.
  source: Legend of Figure 4; Results, Brainstem activation, paragraph 2
  quote: Left- and right-hand stimuli demonstrated significant positive clusters in the ipsilateral cuneate
    nuclei. The right-foot stimulus demonstrated a significant positive cluster in the ipsilateral gracile
    nucleus
  statistics:
  - test: right-sided one-sample t-test with permutation (RANDOMISE, TFCE), per stimulus
    p: 0.05
    p_relation: "<"
    corrected: family-wise error (TFCE_corrp)
    n: 10 participants per stimulus
  criterion: Significant voxels of brainstem-ipsilateral-clusters, region test by M7. The paper compares
    them by eye with "brainstem atlases of these nuclei (Paxinos et al. 2012; Adil et al. 2021)" and does
    not say how. The readings are the nuclei of (a) Adil et al. (2021) and (b) Paxinos et al. (2012), as
    far as each can be had in MNI space. Reproduced when each hand has significant voxels in the
    ipsilateral cuneate nucleus and the right foot has them in the right gracile nucleus. Partially
    reproduced when one or two stimuli do. The voxels in the other nucleus of the same side are reported
    for each stimulus. Open details O1 to O3 and O5.
  depends_on:
  - brainstem-ipsilateral-clusters
- id: brainstem-clusters-distinct
  statement: The significant medullary clusters of the three stimuli are distinct, except for one voxel
    shared by the right hand and the right foot.
  source: Results, Brainstem activation, paragraph 2; Figure 4B
  quote: There was one voxel of overlap between significant activation clusters found for right-hand and
    right-foot stimuli. Otherwise, significant activation clusters were distinct between stimuli
  expected:
  - quantity: voxels significant for both right hand and right foot
    value: 1
    tolerance: 1
    unit: voxels (1 mm MNI)
  criterion: Count of 1 mm voxels significant (M5) for each pair of stimuli. The tolerance is one voxel, as
    10% of a count of 1 has no meaning. Reproduced when the right hand and right foot share 0 to 2
    voxels and the other two pairs share none. Partially reproduced when a pair shares more, but fewer
    than half of the voxels of its smaller cluster. The sizes of all clusters are reported. Open
    details O1 to O3 and O5.
  depends_on:
  - brainstem-ipsilateral-clusters
- id: brainstem-hand-foot-position
  statement: In the medulla, right-hand activation is lateral and inferior to right-foot activation.
  source: Results, Brainstem activation, paragraph 2; Figure 4B
  quote: Right-hand activation in the cuneate nucleus was lateral and inferior to right-foot activation in
    the gracile nucleus, aligning with brainstem atlases of these nuclei
  criterion: Significant voxels (M5) of the right hand and the right foot. Reproduced when the right-hand
    position has the larger absolute MNI x and the smaller MNI z under both readings of O7, where the
    highest value is taken from the t map of randomise. Partially reproduced when one of the two
    directions holds under both readings. Open details O1 to O3, O5 and O7.
  depends_on:
  - brainstem-ipsilateral-clusters
- id: paired-hands-whole-brain
  statement: Paired whole-brain tests of right against left hand, in both directions, give results similar
    to the tests of each hand against rest.
  source: Discussion, Whole-brain sensory activation, paragraph 1; Supplementary Figure 2A
  quote: we additionally performed paired t -tests for the right- versus left-hand stimuli, which yielded
    similar results to those described below
  statistics:
  - test: paired right-sided t-test (3dttest++), each direction
    p: 0.001
    p_relation: "<"
    corrected: cluster level, alpha < 0.05
    n: 10 participants
  criterion: Paired right-sided t-tests with 3dttest++ on the beta maps of M1 to M3 for sub-01 to sub-10,
    left minus right and right minus left, p < 0.001 and cluster alpha < 0.05 (legend of Supplementary
    Figure 2). "Similar" is not defined. It is read from the regions outlined for both contrasts in
    Supplementary Figure 2A, which are, for the hand that is favoured, contralateral S1, thalamus and
    putamen and ipsilateral cerebellar lobules V/VI and VIIIa/b, by M7. Reproduced when all five are
    active in both contrasts. Partially reproduced when at least three are in each. M1 and S2 are
    reported. Open details O1 to O4 and O6.
- id: paired-hands-brainstem
  statement: In the brainstem-specific paired tests, right hand over left hand gives significant activation
    and left hand over right hand does not.
  source: Discussion, Sensitivity and specificity to activation in the brainstem, paragraph 3;
    Supplementary Figure 2B
  quote: we performed brainstem-specific paired t -tests for the right- versus left-hand stimuli; these
    analyses yielded significant activation for the right-hand stimulus, but subthreshold activation for
    the left-hand stimulus
  statistics:
  - about: right hand minus left hand
    test: paired right-sided t-test with permutation (RANDOMISE, TFCE)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error (TFCE_corrp)
    n: 10 participants
  criterion: The difference of the two beta maps of each of sub-01 to sub-10, tested as in M5 (corrected p <
    0.05, right-sided), in each direction. Reproduced when right minus left has significant voxels, with
    their position in the right half of the medulla, and left minus right has none. Partially
    reproduced when one part holds. The second part is a claim of absence judged on this test, and its
    lowest corrected p is reported. The number of permutations is not given for this test; all 1024 sign
    flips of ten inputs are used, as in M5. Open details O1 to O3, O5 and O7.
- id: tsnr-improvement
  statement: Temporal signal to noise (tSNR) rises from a simulated single-echo (SE) analysis to the
    optimal combination (ME-OC), and again with ME-ICA denoising, in the whole brain and in the brainstem.
  source: Discussion, Limitations and considerations for future studies, paragraph 2; Supplementary
    Figure 3A
  quote: both multi-echo acquisition and ME-ICA denoising provided significant and distinct improvements in
    tSNR compared to a simulated single-echo approach
  statistics:
  - about: each pair of SE, ME-OC and ME-ICA, in whole brain and in brainstem
    test: linear mixed model, tSNR ~ Model + (1|Subject)
    p: 0.0001
    p_relation: "<"
    corrected: Bonferroni
    n: 60 scans per model, 15 participants
  criterion: Method from the supplement, Temporal signal-to-noise ratio (tSNR) calculation. For each of the
    60 scans, SE is the second echo and ME-OC the combination, each modeled alone (3dREMLfit with motion,
    polynomials to order 4 and the task regressor), and ME-ICA adds the rejected components. The
    residuals, returned to signal units with the voxel's mean added, give mean over standard deviation
    per voxel, and the median is taken in the whole brain and in a brainstem mask (Harvard-Oxford at
    50%, extended to the lower border of the MNI brain, moved to functional space). That each scan is
    modeled alone follows from the 225 time points of Supplementary Figure 4. Pairs are compared with
    the mixed model per region. Reproduced when ME-OC > SE, ME-ICA > ME-OC and ME-ICA > SE hold in both
    regions at Bonferroni-corrected p < 0.0001. Partially reproduced when all six differences have this
    direction but some miss that threshold. The Bonferroni count is open, either (a) three pairs per
    region or (b) six in all. The medians are printed only as lines in the figure (by eye about 59, 87
    and 113 in the brain and 33, 53 and 69 in the brainstem), so they are reported and do not decide. Open
    detail O1 as well, and O2.
- id: me-ica-degrees-of-freedom
  statement: Adding the rejected components lowers the degrees of freedom of the single-scan models from 213
    to a median of 181 (quartiles 171 and 191).
  source: Discussion, Limitations and considerations for future studies, paragraph 3; Supplementary
    Figure 4
  quote: A limitation in ME-ICA analysis is that the increase in subject-level model regressors decreases
    the degrees of freedom ( Supplementary Fig. 4 )
  expected:
  - quantity: degrees of freedom of the SE and ME-OC models
    value: 213
    tolerance: 0
  - quantity: median degrees of freedom of the ME-ICA models over 60 scans
    value: 181
    tolerance: 18.1
  - quantity: lower quartile, ME-ICA models
    value: 171
    tolerance: 17.1
  - quantity: upper quartile, ME-ICA models
    value: 191
    tolerance: 19.1
  criterion: The numbers are those printed in Supplementary Figure 4. Per scan, 225 time points less 12
    regressors (five polynomial terms, six motion parameters and the task) less the number of rejected
    components. The first value has no tolerance because it is a count fixed by the design. Reproduced
    when all four are within tolerance. Partially reproduced when the median is and a quartile is not.
    The tolerance of the median is more than half of the 32 components it stands for, so the median
    number of rejected components is reported beside 32. The result rests on O1. Under O1 (c) alone it
    tests the automatic classification and not the authors' labels.
- id: optimal-echo-time
  statement: The optimal echo time (the T2* value) of the relevant regions ranges from about 50 to 60 ms.
  source: Discussion, Limitations and considerations for future studies, paragraph 3; Supplementary
    Figure 3C
  quote: In our data, the optimal echo time for the relevant regions ranged from ~50 to 60 ms
  criterion: The group T2* map of Supplementary Figure 3C, which is tedana's T2* map of one scan per subject
    moved to MNI space and averaged over the 15 subjects. The paper names neither the scan nor the
    regions. The scan is (a) the first run of each subject in the dataset's order, with (b) the mean of
    all of a subject's scans as the other reading, since the legend also says "averaged across all
    subjects and scans". The regions are those of the other claims, S1, S2, thalamus, putamen,
    cerebellum (lobules I to VI and VIIIa/b) and the medulla mask M6, each by the median of its voxels on
    both sides. Reproduced when all six medians lie in the reported range widened by 10% of each bound
    (45 to 66 ms). Partially reproduced when at least four do. Open details O5 and O6 as well.
- id: subject-level-hand-lateralization
  statement: In single subjects the cuneate activity of the right and the left hand can be told apart by
    side, as shown for sub-06 and sub-10.
  source: Discussion, Limitations and considerations for future studies, last paragraph; Supplementary
    Figure 5
  quote: We found that lateralization of cuneate nucleus activity from right-hand and left-hand stimulation
    was possible
  criterion: Subject t maps of M1 and M2 for sub-06 and sub-10, the subjects the legend of Supplementary
    Figure 5 names, in functional space, thresholded at FDR-corrected p < 0.001 (same legend), positive
    effects only. The left-hand map and the medulla mask M6 are moved to the right-hand functional space
    (same legend). Reproduced when, in both subjects, each hand has significant voxels in the medulla and
    more of them on the ipsilateral than on the contralateral side. Partially reproduced in one subject.
    The set of voxels over which the FDR is controlled is not given, either (a) the brain mask of the
    model or (b) the medulla mask. sub-07, sub-08 and sub-09 are reported. Open details O1 to O3 and O5.
- id: subject-level-no-foot-brainstem
  statement: Right-foot stimulation gives no significant cluster in the brainstem nuclei of any single
    subject.
  source: Discussion, Limitations and considerations for future studies, last paragraph; Supplementary
    Figure 5
  quote: right-foot stimulation did not yield significant clusters in any individual subject
  criterion: A claim of absence, judged on the paper's subject-level test (M2, FDR-corrected p < 0.001,
    positive effects, legend of Supplementary Figure 5) in the five subjects with all three stimuli,
    sub-06 to sub-10. Reproduced when none has a significant right-foot cluster in the right half of the
    medulla mask; not reproduced when any has. No cluster size is given, and Supplementary Figure 5 shows
    right-foot voxels for sub-10 with "noise" around them, so single voxels cannot be what the sentence
    excludes. A cluster is read as two or more voxels that touch by (a) faces or (b) faces, edges or
    corners. Every significant voxel is listed either way. The FDR readings are those of
    subject-level-hand-lateralization. Open details O1 to O3 and O5.
- id: subject-level-overlap
  statement: Subject-level maps resemble the group maps but vary between subjects and show more overlap
    between the regions of different stimuli.
  source: Discussion, Limitations and considerations for future studies, last paragraph; Supplementary
    Figure 5
  quote: Though subject-level results were variable and demonstrated increased overlap between stimulus
    activation regions, we observed roughly similar patterns of activation to the group results
  criterion: Right-hand and right-foot subject maps of sub-06 to sub-10, thresholded as in
    subject-level-hand-lateralization, the foot map and the atlas regions moved to right-hand functional
    space (legend of Supplementary Figure 5), against the group maps of M4, within left S1, S2, thalamus
    and putamen and right cerebellum, the views of Figure 3. The paper gives no measure of overlap. The
    readings are the voxels shared by hand and foot as a share of (a) those active for either or (b) the
    smaller of the two sets. Reproduced when the median over the five subjects exceeds the group value
    under both. Partially reproduced under one. As the legend's example of variation, whether sub-10
    lacks significant activation in the thalamus and the putamen is reported and does not decide. Open
    details O1 to O4 and O6.
E
python tools/claims_check.py claims/reddy-2024.yaml paper/10.1093-cercor-bhae273.txt
grep -nE '—|\brather\b' claims/reddy-2024.yaml; git status --short
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/reddy-2024.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])
ids={x['id'] for x in c}; print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/reddy-2024.yaml` with 30 claims, and nothing is committed. The quote checker finds every quote. It raises one problem: p < 0.0001 for the tSNR claim isn't in the main text. That value is in the legend of Supplementary Figure 3, where I confirmed it by reading.

**Text read**
- **Article:** the version served by PubMed Central (PMC11212354), including Methods and legends, plus the full supplement PDF (Table 1, Figures 1 to 5, tSNR methods).
- **Main figures:** these weren't supplied. I read Figures 2 and 3 from the PMC deposit through Europe PMC. Figure 4 was only available as a thumbnail, so claims on it rest on its legend and the Results.
- **Code:** both linked repositories, with commits recorded in the file. They have no script for clustering, paired tests, tSNR, the task regressor or the medulla mask. Both group scripts use a subject variable that is never set.
- **Dataset:** the paper cites version 1.0.0. I didn't look at its data or files.

**Counts:** all 30 claims have quotes and criteria, 17 have statistics, and 2 have expected values.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Manual ICA component labels | authors' labels if deposited; criteria of Reddy et al. 2024b; tedana's automatic labels |
| Double-gamma response function | SPM form; FSL form |
| How the two runs share a space | both realigned to run 1's reference; each to its own, then registered |
| Cluster settings | three neighbour rules; ACF or Gaussian smoothness |
| Top of the medulla mask | deposited mask if present; Adil 2021 atlas; Paxinos 2012 plates |
| Cerebellar lobule threshold | maximum-probability map; 50% |
| Position of activity | center of mass; peak voxel |
| First block onset | not in the paper; taken from the dataset's event timing |

Details that affect only one claim or a few are named in those criteria. They are the Bonferroni count, FDR voxel set, subject-level cluster definition, overlap measure, T2* scan, fissure region and which nuclei atlas. Where the paper gives no cut-off ("similar", "large", "posterior"), the criterion says how I read it.

**Contradictions in the paper**
- **Thalamus:** the Results put foot activity medial to hand activity, while the Discussion and Figure 3 show the opposite. The claim follows the Discussion and Figure 3.
- **Foot, single subjects:** the main text reports no significant brainstem clusters in any subject, but Supplementary Figure 5 shows some foot voxels in sub-10.

**Missing from the paper**
- The component labels, and the text of Reddy et al. 2024b that holds the classification criteria.
- The hand-cut medulla mask.
- Printed tSNR medians. I estimated them by eye from the figure, and they don't decide the outcome.

## End of run

24 turns, 7 minutes, $1.83 at API prices, result: success.
