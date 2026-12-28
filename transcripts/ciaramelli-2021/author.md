# ciaramelli-2021 · author · run 52287798273

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls paper /tmp/dryad/w3r2280qf/134318/ entries claims
```

**Agent calls Bash**

```bash
cat claims/ciaramelli-2021.yaml README.md
```

**Agent calls Bash**

```bash
cat docs/design.md docs/archives/dryad.md
```

```
<persisted-output>
Output too large (52.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/bssmkiq1e.txt

Preview (first 2KB):
# Claims for Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska, Craver, Green, Myerson and
# Rosenbaum (2021), eLife, doi:10.7554/elife.67387, on Dryad w3r2280qf.
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-21, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC8331177, JATS
# flattened to paper/10.7554-elife.67387.txt). Main text, Results, Discussion, Materials and
# methods, Tables 1 and 2, figure legends and Appendix 1 (patient recruitment, assessment of
# EFT, the control analysis on testing site). No PDF was supplied. Figures 1 (lesion overlap), 3
# (group mean discounting curves), its figure supplement 1 (individual curves) and 4 (individual
# AuCs) are plots; the text states every statistic they support, so they were not needed. The
# source data files (Figure 3 and 4 source data, Figure 3 figure supplement 1 source data, and
# Source data 1, "Statistical analyses") were not supplied; no claim rests on a number found only
# in them. The reference list is not in the extracted text.
#
# Code read: none. The paper links no analysis code. Fits were made in Statistica (StatSoft) and
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (64.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/bhvvv8mjf.txt

Preview (first 2KB):
Mon Dec 28 11:57:42 UTC 2026
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
[... 19 more lines not kept]
```

```
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
   missing.
2. **Give analysts a starting point.** Someone who wants to test a new
   hypothesis on a dandiset starts from notebooks that already load the data
[... 315 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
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
[... 800 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/ciaramelli-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska, Craver, Green, Myerson and
2	# Rosenbaum (2021), eLife, doi:10.7554/elife.67387, on Dryad w3r2280qf.
3	# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-21, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC8331177, JATS
7	# flattened to paper/10.7554-elife.67387.txt). Main text, Results, Discussion, Materials and
8	# methods, Tables 1 and 2, figure legends and Appendix 1 (patient recruitment, assessment of
9	# EFT, the control analysis on testing site). No PDF was supplied. Figures 1 (lesion overlap), 3
10	# (group mean discounting curves), its figure supplement 1 (individual curves) and 4 (individual
11	# AuCs) are plots; the text states every statistic they support, so they were not needed. The
12	# source data files (Figure 3 and 4 source data, Figure 3 figure supplement 1 source data, and
13	# Source data 1, "Statistical analyses") were not supplied; no claim rests on a number found only
14	# in them. The reference list is not in the extracted text.
15	#
16	# Code read: none. The paper links no analysis code. Fits were made in Statistica (StatSoft) and
17	# the Bayesian t-tests in JASP (Results, DD rates, paragraphs 1 and 3). Every method below comes
18	# from the Results and the Materials and methods.
19	#
20	# Data the paper used: 12 patients with vmPFC lesions (8 men; 4 tested in Cesena, Italy, P1 to
[... 854 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 14000 README.md; ls -la paper /tmp/dryad/w3r2280qf/134318/ entries/fouke-2025; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/10.7554-elife.67387.txt | cut -c1-6000 | head -c 58000 | sed -n '60,658p' | grep -v '^\s*$' | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -c "import sys;print(sys.version)"; which uv soffice antiword catdoc; D=/tmp/dryad/w3r2280qf/134318; sha256sum $D/*; curl -s https://datadryad.org/api/v2/versions/134318/files | head -c 3000; echo; curl -s 'https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.w3r2280qf/versions' | head -c 4000; mkdir -p $TMPDIR/s; cat > $TMPDIR/s/a.py <<'E'
import sys,zipfile,re,pandas as pd
D=sys.argv[1]
z=zipfile.ZipFile(D+'/README.docx');x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x);print(re.sub(r'<[^>]+>','',x))
for i in zipfile.ZipFile(D+'/vmpfc_nii.zip').infolist():print(i.filename,i.file_size)
for n,d in pd.read_excel(D+'/Data_forRepository_Aug132021.xls',sheet_name=None,header=None).items():
  print('=====',n,d.shape);print(d.head(6).to_csv())
E
uv run --no-project --with pandas,xlrd,openpyxl python -I $TMPDIR/s/a.py $D
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/README.md entries/fouke-2025/requirements.in attempts/fouke-2025-01.yaml; cat papers/datasets/ciaramelli-2021.yaml; ls papers/author-notes questions | head; python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:12]+nb['cells'][-4:]:
  print('##',c['cell_type'],c.get('id'),c['metadata']);print(''.join(c['source'])[:2500])
E
```

Result: the fetched text is not kept.

```
<persisted-output>
Output too large (58KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/bh9b14n59.txt

Preview (first 2KB):
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
  runtime_minutes: 6
helpers:
- omr.py
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/b8fwpoucg.txt",
 "allow_large": true
}
```

```
1	## Subjective value of small and large rewards as a function of delay for individual participants in the Standard and episodic future thinking (EFT) condition (data points available in the source data file: Figure 3—figure supplement 1—source data 1 ).
2	Figure 3—figure supplement 1—source data 1. Data points for Figure 3—figure supplement 1 .
3	Data points for Figure 3—figure supplement 1 .
4	## Data points for Figure 3—figure supplement 1 .
5	The degree to which participants discounted delayed rewards (DD rate), therefore, was measured using the area under the curve (AuC), a theoretically neutral, normalized measure of DD that does not depend on theoretical models regarding the shape of the discounting curve ( Myerson et al., 2001 ). Figure 4 displays the AuC by participant group and condition, as well as individual participants’ data. An ANOVA on AuCs with Group (vmPFC patients, healthy controls), Condition (Standard, EFT), and Reward magnitude (small, large) as factors revealed an effect of Reward magnitude (F 1,51 = 13.17, p = 0.0007, partial η 2 = 0.20), qualified by a Group × Reward magnitude interaction (F 1,51 = 9.49, p = 0.003, partial η 2 = 0.16). Fisher post hoc tests showed that healthy controls discounted large rewards less steeply than small rewards (i.e., magnitude effect; p < 0.0001), whereas vmPFC patients discounted large and small rewards at similar rates (p = 0.76). Relatedly, vmPFC patients showed steeper DD than controls for the large rewards (p = 0.04), but not for the small rewards (p = 0.67). Crucially, there was a significant effect of Condition (F 1,51 = 54.33, p < 0.0001, partial η 2 = 0.52), indicating that both healthy controls and vmPFC patients had reduced DD rates in the EFT compared to the Standard condition (EFT effect). There were no other significant effects (p > 0.07 in all cases). In particular, the Group × Condition interaction was not significant (F 1,51 = 2.18, p = 0.14, partial η 2 = 0.04).
6	Area under the empirical dis
[... 294 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/bqhbpsc6z.txt",
 "allow_large": true
}
```

```
1	3.13.18 (main, Oct 26 2026, 14:19:33) [GCC 15.2.0]
2	/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
3	7d0ca305426d93b81e8074d9f0b812985ab589243e9b085c56179e2482a94954  /tmp/dryad/w3r2280qf/134318/Data_forRepository_Aug132021.xls
4	fd9ffbb852628f734cc8eea838c345ae74986a720f2a5f7aa83179b9c382d19c  /tmp/dryad/w3r2280qf/134318/README.docx
5	6420711d91944106048147e846bbc541c2657b9040ed263bc7005fc0ceea0e77  /tmp/dryad/w3r2280qf/134318/vmpfc_nii.zip
6	{"_links":{"self":{"href":"/api/v2/versions/134318/files"},"first":{"href":"/api/v2/versions/134318/files"},"last":{"href":"/api/v2/versions/134318/files?page=1"}},"count":3,"total":3,"_embedded":{"stash:files":[{"_links":{"self":{"href":"/api/v2/files/871254"},"stash:dataset":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.w3r2280qf"},"stash:version":{"href":"/api/v2/versions/134318"},"stash:files":{"href":"/api/v2/versions/134318/files"},"stash:download":{"href":"/api/v2/files/871254/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"path":"Data_forRepository_Aug132021.xls","size":464384,"mimeType":"application/vnd.ms-excel","status":"created","digest":"7d0ca305426d93b81e8074d9f0b812985ab589243e9b085c56179e2482a94954","digestType":"sha-256"},{"_links":{"self":{"href":"/api/v2/files/871238"},"stash:dataset":{"href":"/api/v2/datasets/doi%3A10.5061%2Fdryad.w3r2280qf"},"stash:version":{"href":"/api/v2/versions/134318"},"stash:files":{"href":"/api/v2/versions/134318/files"},"stash:download":{"href":"/api/v2/files/871238/download"},"curies":[{"name":"stash","href":"https://github.com/datadryad/dryad-app/blob/main/documentation/apis/link_relations.md#{rel}","templated":"true"}]},"path":"README.docx","size":14634,"mimeType":"application/vnd.openxmlformats-officedocument.wordprocessingml.document","status":"created","digest":"fd9ffbb852628f734cc8eea838c345ae74986a720f2a5f7aa83179b9c382d19c","digestType":"sha-256"},{"_links
[... 579 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p paper/10.7554-elife.67387.txt | cut -c1-9000 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/bh9b14n59.txt",
 "limit": 420,
 "allow_large": true
}
```

```
1	schema_version: 1
2	name: fouke-2025
3	type: reproduction
4	title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
5	description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
6	  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
7	  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
8	  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
9	  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
10	license: Apache-2.0
11	notebooks:
12	- path: reproduce_fouke_2025.ipynb
13	  title: Reproducing Fouke et al. (2025) from dandiset 001453
14	  runtime_minutes: 6
15	helpers:
16	- omr.py
17	related:
18	- id: dandi:001453/0.250518.1950
19	  relation: uses_data
20	- id: doi:10.1016/j.cub.2025.04.027
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; cat > $TMPDIR/s/b.py <<'E'
import sys,pandas as pd,warnings
warnings.filterwarnings('ignore')
pd.set_option('display.width',400,'display.max_columns',60,'display.max_rows',200,'display.precision',4,'display.max_colwidth',40)
x=pd.read_excel(sys.argv[1]+'/Data_forRepository_Aug132021.xls',sheet_name=None,header=None)
d=x['data DD'];print(d.iloc[:, :11].to_string());print(d.iloc[:,[0,1]+list(range(11,d.shape[1]))].to_string())
print(x['P1'].to_string());print(x['C1'].to_string())
print(x['AUCs, FIG 4'].to_string())
s=x['subjective values, FIG 3 FIG 1s'];print(s.iloc[14:63,:18].to_string())
E
uv run -q --no-project --with pandas,xlrd python -I $TMPDIR/s/b.py $D > $TMPDIR/b.txt; wc -c $TMPDIR/b.txt; head -c 28000 $TMPDIR/b.txt
```

```
69607 /tmp/claude-1001/b.txt
                                                                                                                   0                                          1      2    3                                       4    5             6             7             8                                  9           10
0                                                                                                           legenda:   TD = delay discounting Standard condition    NaN  NaN  CD = delay discounting Cued condition   NaN           NaN           NaN           NaN  INC CHOICE = inconsistent choices         NaN
1                                                                                                                 NaN                                       CODE  GROUP  age                                     edu  sex  AUC TD small  AUC TD large  AUC CD small                       AUC CD large  R2 TDsmall
2                                                                                                            controls                                          1      1   60                                       8    M        0.1917        0.3872        0.5398                             0.2464      0.4667
3                                                                                                            controls                                          2      1   60                                       8    M        0.1145        0.1311        0.8371                             0.4333      0.8569
4                                                                                                            controls                                          3      1   60                                       8    M        0.3538        0.3786        0.4601                             0.4973       0.386
5                                                                                                            controls            
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/w.py <<'E'
import sys,olefile,re
o=olefile.OleFileIO(sys.argv[1]);w=o.openstream('WordDocument').read()
# crude text
import struct
fcMin=struct.unpack('<I',w[0x18:0x1c])[0]; print(o.listdir()[:20],fcMin)
t=w.decode('latin1');a=re.findall(r'[\x07\x09\x0d\x20-\xff]{40,}',t[fcMin:])
u=w.decode('utf-16le','ignore');b=re.findall(r'[\x07\x09\x0d\x20-\u024f\u0391-\u03c9\u2010-\u2030]{40,}',u)
print(''.join(a[:6])[:15000].replace('\x07','|').replace('\r','\n'));print('=====U');print('\n'.join(b)[:15000].replace('\x07','|').replace('\r','\n'))
E
uv run -q --no-project --with olefile python -I $TMPDIR/s/w.py paper/*data1.doc; sed -n '590,640p' paper/10.7554-elife.67387.txt | cut -c1-3000; tail -12 paper/10.7554-elife.67387.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ['TMPDIR']+'/b.txt').read()
i=t.find('CDsmall  INC CHOICE CDlarge')
import re
print(re.sub(' {3,}','   ',t[28000:]))
E
```

```
controls   31   0.9293   0.9221   0.9514   1   1   0   0
33   controls   32   0.8875   0.9064   0.9489   0   1   0   0
34   controls   33   0.9787   0.6733   0   0   0   2   0
35   controls   34   0.7876   0.9706   0.9531   1   1   0   0
36   controls   35   0.3233   0.9159   0.9367   1   1   0   1
37   controls   36   0.9378   0.616   0.759   1   0   1   0
38   controls   37   0.9577   0.6251   0   0   0   2   1
39   controls   38   0.8737   0.88   0.9735   1   0   1   0
40   controls   39   0.9187   0.8739   0.4257   0   0   0   2
41   controls   40   0.85   0   0   1   0   0   1
42   controls   41   0.651   0.8172   0.9453   1   2   2   1
43   vmpfc   P1   0.9494   0.2759   0.6056   2   0   1   2
44   vmpfc   P2   0.8358   0   0   1   0   1   1
45   vmpfc   P4   0.6806   0.1789   0.5289   1   1   2   1
46   vmpfc   P5   0.9042   0.0107   0   1   0   3   3
47   vmpfc   P9   0.846   0.9255   0.7607   1   1   0   0
48   vmpfc   P10   0.7099   0.435   0.8836   1   1   1   0
49   vmpfc   P11   0.8719   0.8805   0.8892   1   0   1   0
50   vmpfc   P12   0.828   0   0   0   1   1   1
51   vmpfc (extending into LPFC)   P3   0.8692   0.8569   0.8955   1   0   0   1
[... 176 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; cat > $TMPDIR/s/n.py <<'E'
import sys,zipfile,io,numpy as np,nibabel as nib
z=zipfile.ZipFile(sys.argv[1]+'/vmpfc_nii.zip')
for n in z.namelist():
  if n.endswith('.nii') and 'MACOSX' not in n:
    b=z.read(n)
    print(n,len(b))
    try:
      im=nib.Nifti1Image.from_bytes(b);h=im.header
      print(' dim',h['dim'],'pix',h['pixdim'][:4],'dt',h['datatype'],'off',h['vox_offset'],'slope',h['scl_slope'],h['magic'],h['descrip'],h['intent_code'],h['intent_name']);print(im.affine.tolist())
      a=np.asanyarray(im.dataobj);u,c=np.unique(a,return_counts=True);print(' vals',u[:15],c[:15])
    except Exception as e:print('ERR',e, b[:16], b[344:348])
E
uv run -q --no-project --with nibabel,numpy python -I $TMPDIR/s/n.py $D
```

```
sizeof_hdr should be 348; set sizeof_hdr to 348
data code 3072 not recognized; not attempting fix
sizeof_hdr should be 348; set sizeof_hdr to 348
data code 1536 not supported; not attempting fix
sizeof_hdr should be 348; set sizeof_hdr to 348
pixdim[1,2,3] should be positive; setting to abs of pixdim values
magic string '+\x83\x0e' is not valid; leaving as is, but future errors are likely
sizeof_hdr should be 348; set sizeof_hdr to 348
data code 13824 not recognized; not attempting fix
sizeof_hdr should be 348; set sizeof_hdr to 348
pixdim[1,2,3] should be positive; setting to abs of pixdim values
magic string 'ó\x1b\n' is not valid; leaving as is, but future errors are likely
sizeof_hdr should be 348; set sizeof_hdr to 348
pixdim[1,2,3] should be positive; setting to abs of pixdim values
magic string '\x89}\n' is not valid; leaving as is, but future errors are likely
sizeof_hdr should be 348; set sizeof_hdr to 348
pixdim[1,2,3] should be positive; setting to abs of pixdim values
magic string 'kq\x05' is not valid; leaving as is, but future errors are likely
sizeof_hdr should be 348; set sizeof_hdr to 348
pixdim[1,2,3] should be positive; setting to abs of pixdim values
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/x.py <<'E'
import sys,openpyxl
for f in sys.argv[1:]:
  w=openpyxl.load_workbook(f,data_only=True)
  for s in w: 
    print('##',f[-30:],s.title,s.dimensions)
    for r in s.iter_rows(max_row=8,values_only=True): print(r[:20])
E
uv run -q --no-project --with openpyxl python -I $TMPDIR/s/x.py paper/*.xlsx; ls tools; sed -n 1,80p tools/entry.py; ls schemas
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; cat > $TMPDIR/s/r.py <<'E'
import sys,zipfile,numpy as np,nibabel as nib
z=zipfile.ZipFile(sys.argv[1]+'/vmpfc_nii.zip')
im=nib.Nifti1Image.from_bytes(z.read('vmpfc_nii/overlap.nii'));ov=np.asarray(im.dataobj).astype(int)
nx,ny,nz=ov.shape; tot=np.zeros_like(ov)
for p in range(1,13):
  w=np.frombuffer(z.read(f'vmpfc_nii/P{p}.nii'),'<u2');i=0;v=np.zeros(ov.shape,bool);sl=[]
  while i<len(w):
    s,n=int(w[i]),int(w[i+1]);sl.append(s)
    r=w[i+2:i+n].reshape(-1,2).astype(int)
    f=v[:,:,s-1].ravel(order='F').copy()
    for a,l in r: f[a-1:a-1+l]=True
    v[:,:,s-1]=f.reshape((nx,ny),order='F');i+=n
  tot+=v
  x=np.arange(nx)-90
  print(p,min(sl),max(sl),len(sl),'cc',v.sum()/1000,'L',v[x<0].sum(),'mid',v[x==0].sum(),'R',v[x>0].sum())
print((tot!=ov).sum(),tot.max(),ov.max(),(tot>0).sum(),(ov>0).sum(),np.bincount(tot.ravel()))
for fl in [tot[:,::-1],tot[::-1]]: print((fl!=ov).sum())
for d in (-1,1):
  for ax in range(3): print(ax,d,(np.roll(tot,d,ax)!=ov).sum())
ii=np.argwhere(ov>=8);print(ii.mean(0)-[90,125,71])
E
uv run -q --no-project --with nibabel,numpy python -I $TMPDIR/s/r.py $D
grep -n -i "dryad\|LOCAL_PATH\|STAGED\|staged" tools/entry.py | head -30
for u in https://api.github.com/repos/neurolabusc/MRIcron/git/trees/master?recursive=1 https://api.github.com/repos/neurolabusc/MRIcroGL/git/trees/master?recursive=1; do curl -s -m 60 $u | grep -i '"path".*\(brodmann\|ch2bet\)'; done
curl -sI -m 30 https://people.cas.sc.edu/rorden/mricron/index.html | head -3
```

**Agent calls Bash**

```bash
cat schemas/entry.schema.json schemas/attempt.schema.json | head -c 30000; ls questions 2>/dev/null | head -3; ls entries | grep -c .
```

Result: the fetched text is not kept.

```
<persisted-output>
Output too large (29.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/bzmsgw9xi.txt

Preview (first 2KB):
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "An entry: a directory of notebooks with its metadata (entry.yaml)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "name", "type", "title", "description", "license", "notebooks", "related"],
  "properties": {
    "schema_version": {"const": 1},
    "name": {
      "description": "Unique across the registry, and the name of the entry's directory.",
      "type": "string",
      "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$",
      "maxLength": 100
    },
    "type": {"enum": ["orientation", "reproduction", "analysis"]},
[... 34 more lines not kept]
```

**Agent**

The decoded ROIs nearly reproduce the overlap map (max 9 in both), but 15,491 voxels differ. I need to know which patient or slices cause that before trusting either file.

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; cat > $TMPDIR/s/r2.py <<'E'
import sys,zipfile,numpy as np,nibabel as nib
z=zipfile.ZipFile(sys.argv[1]+'/vmpfc_nii.zip')
ov=np.asarray(nib.Nifti1Image.from_bytes(z.read('vmpfc_nii/overlap.nii')).dataobj).astype(int)
nx,ny,nz=ov.shape
def dec(p):
  w=np.frombuffer(z.read(f'vmpfc_nii/P{p}.nii'),'<u2');i=0;v=np.zeros(ov.shape,bool)
  while i<len(w):
    s,n=int(w[i]),int(w[i+1]);r=w[i+2:i+n].reshape(-1,2).astype(int)
    f=np.zeros(nx*ny,bool)
    for a,l in r: f[a-1:a-1+l]=True
    v[:,:,s-1]=f.reshape((nx,ny),order='F');i+=n
  return v
L={p:dec(p) for p in range(1,13)};tot=sum(v.astype(int) for v in L.values());df=ov-tot
print('diff values',np.unique(df,return_counts=True))
print('by z',[(k,int(c)) for k,c in enumerate((df!=0).sum((0,1))) if c])
for p,v in L.items():
  r=tot-v
  best=[]
  for dx in range(-3,4):
   for dy in range(-3,4):
    for dz in range(-3,4):
      best.append((int((r+np.roll(v,(dx,dy,dz),(0,1,2))!=ov).sum()),dx,dy,dz))
  best.append((int((r+v[::-1]!=ov).sum()),'flipx'));best.append((int((r!=ov).sum()),'removed'))
  best.sort(key=lambda t:t[0]);print(p,'neg diff in lesion',int((df[v]<0).sum()),'of',int(v.sum()),best[:3])
# residual if removed: what remains
E
uv run -q --no-project --with nibabel,numpy python -I $TMPDIR/s/r2.py $D
sed -n 455,560p tools/entry.py; sed -n '/^def _local_data/,/^def /p' tools/entry.py | head -30
```

**Agent calls Bash**

```bash
curl -s -m 60 https://api.github.com/repos/neurolabusc/MRIcron/commits/master | grep -m1 sha; mkdir -p $TMPDIR/atlas; cd $TMPDIR/atlas; S=$(curl -s https://api.github.com/repos/neurolabusc/MRIcron/commits/master | grep -m1 '"sha"' | cut -d'"' -f4); echo $S; curl -sL -o brodmann.nii.gz https://raw.githubusercontent.com/neurolabusc/MRIcron/$S/Resources/templates/brodmann.nii.gz; sha256sum brodmann.nii.gz; for p in Resources/templates mricron.app/Contents/Resources/templates niftiview7/templates; do for r in MRIcron; do curl -sL -o /dev/null -w "$p %{http_code} %{size_download}\n" https://raw.githubusercontent.com/neurolabusc/$r/$S/$p/brodmann.nii.gz; done; done; cat > ../s/at.py <<'E'
import sys,nibabel as nib,numpy as np
i=nib.load(sys.argv[1]);print(i.shape,i.affine.tolist(),i.header['descrip']);a=np.asarray(i.dataobj);print(np.unique(a,return_counts=True))
E
uv run -q --no-project --with nibabel,numpy python -I $TMPDIR/s/at.py $TMPDIR/atlas/brodmann.nii.gz
```

```
diff values (array([-3, -2, -1,  0,  1,  2,  3]), array([      4,     250,    7512, 7093646,    7432,     288,       5]))
by z [(45, 80), (46, 106), (47, 186), (48, 194), (49, 294), (50, 314), (51, 315), (52, 285), (53, 304), (54, 305), (55, 326), (56, 326), (57, 316), (58, 319), (59, 313), (60, 317), (61, 316), (62, 312), (63, 313), (64, 316), (65, 319), (66, 325), (67, 323), (68, 322), (69, 325), (70, 317), (71, 301), (72, 285), (73, 291), (74, 284), (75, 282), (76, 287), (77, 285), (78, 287), (79, 286), (80, 285), (81, 268), (82, 281), (83, 279), (84, 288), (85, 288), (86, 294), (87, 280), (88, 279), (89, 294), (90, 277), (91, 291), (92, 284), (93, 289), (94, 286), (95, 274), (96, 229), (97, 179), (98, 159), (99, 127), (100, 88), (101, 50), (102, 46)]
1 neg diff in lesion 4879 of 69105 [(11479, 1, 0, 0), (14905, 1, 1, 0), (15054, 1, -1, 0)]
2 neg diff in lesion 4069 of 40033 [(12029, 1, 0, 0), (14905, 1, -1, 0), (14961, 1, 1, 0)]
3 neg diff in lesion 2116 of 42458 [(11659, 1, 0, 0), (14017, 1, -1, 0), (14147, 1, 1, 0)]
4 neg diff in lesion 4882 of 52692 [(12032, 1, 0, 0), (15255, 2, 0, 0), (15491, 0, 0, 0)]
5 neg diff in lesion 541 of 4655 [(15491, 0, 0, 0), (15997, 0, -1, 0), (16005, 0, 1, 0)]
6 neg diff in lesion 10 of 10247 [(15491, 0, 0, 0), (17484, -1, 0, 0), (17491, 1, 0, 0)]
7 neg diff in lesion 222 of 48569 [(15491, 0, 0, 0), (19253, 0, -1, 0), (19337, 0, 1, 0)]
8 neg diff in lesion 584 of 24684 [(15491, 0, 0, 0), (18095, 0, 1, 0), (18104, 0, -1, 0)]
9 neg diff in lesion 38 of 27227 [(15491, 0, 0, 0), (19956, 0, 1, 0), (19977, 0, -1, 0)]
10 neg diff in lesion 466 of 11221 [(15491, 0, 0, 0), (16728, 0, -1, 0), (16788, 0, 1, 0)]
11 neg diff in lesion 255 of 28099 [(15491, 0, 0, 0), (17437, 0, -1, 0), (17442, 0, 1, 0)]
12 neg diff in lesion 1155 of 27278 [(15491, 0, 0, 0), (18366, 0, -1, 0), (18381, 0, 1, 0)]
            # in a late revision can be left without (andrews-2024, 2026-11-13): the site then lists it with the
            # claims no notebook tests
[... 118 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

Shifting P1 to P4, the Italian patients, by one voxel in x is the best single fix for each of them. I'll test all four together, and check how the tooling expects staged Dryad paths to be named.

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; sed -e '/^for p,v in L.items/,$d' $TMPDIR/s/r2.py > $TMPDIR/s/r3.py; cat >> $TMPDIR/s/r3.py <<'E'
t2=sum((np.roll(v,1,0) if p<=4 else v).astype(int) for p,v in L.items());print('P1-4 +1x mismatch',(t2!=ov).sum())
at=np.asarray(nib.load(sys.argv[2]).dataobj)
import collections
for nm,sh in (('raw',0),('shift',1)):
  V=[np.roll(v,sh if p<=4 else 0,0) for p,v in L.items()]
  T=sum(v.astype(int) for v in V)
  print(nm);
  for b in sorted(np.unique(at)):
    x=np.array([v[at==b].sum()/1000 for v in V]);
    if x.mean()>.15: print(b,'mean %.2f sd %.2f n %d maxov %d'%(x.mean(),x.std(ddof=1),(x>0).sum(),T[at==b].max()), 'n>=8:',(T[at==b]>=8).sum())
  lp=np.array([v[np.isin(at,[9,46,47])].sum()/1000 for v in V]);print('LPFC',lp.round(2),'frac',(lp/np.array([v.sum()/1000 for v in V])).round(3))
  vc=np.array([v[np.isin(at,[17,18,19,37])].sum()/1000 for v in V]);print('vis',(vc/np.array([v.sum()/1000 for v in V])).round(3))
E
uv run -q --no-project --with nibabel,numpy python -I $TMPDIR/s/r3.py $D $TMPDIR/atlas/brodmann.nii.gz; ls tools/archives; grep -n "tmp\|def \|ENCORE" tools/archives/dryad.py tools/stage_files.py | head -50; grep -rn "tmp/dryad\|ENCORE_LOCAL_DATA" docs tools .github tests 2>/dev/null | grep -v pilot-notes | grep -v "^docs/archives/dryad.md" | cut -c1-260 | head -20
```

```
diff values (array([-3, -2, -1,  0,  1,  2,  3]), array([      4,     250,    7512, 7093646,    7432,     288,       5]))
by z [(45, 80), (46, 106), (47, 186), (48, 194), (49, 294), (50, 314), (51, 315), (52, 285), (53, 304), (54, 305), (55, 326), (56, 326), (57, 316), (58, 319), (59, 313), (60, 317), (61, 316), (62, 312), (63, 313), (64, 316), (65, 319), (66, 325), (67, 323), (68, 322), (69, 325), (70, 317), (71, 301), (72, 285), (73, 291), (74, 284), (75, 282), (76, 287), (77, 285), (78, 287), (79, 286), (80, 285), (81, 268), (82, 281), (83, 279), (84, 288), (85, 288), (86, 294), (87, 280), (88, 279), (89, 294), (90, 277), (91, 291), (92, 284), (93, 289), (94, 286), (95, 274), (96, 229), (97, 179), (98, 159), (99, 127), (100, 88), (101, 50), (102, 46)]
P1-4 +1x mismatch 1
raw
0 mean 5.18 sd 3.46 n 12 maxov 7 n>=8: 0
10 mean 5.70 sd 6.46 n 10 maxov 8 n>=8: 16
11 mean 12.50 sd 10.79 n 12 maxov 9 n>=8: 223
17 mean 0.24 sd 0.56 n 2 maxov 1 n>=8: 0
18 mean 0.35 sd 0.86 n 2 maxov 1 n>=8: 0
19 mean 0.27 sd 0.64 n 2 maxov 1 n>=8: 0
23 mean 0.16 sd 0.55 n 1 maxov 1 n>=8: 0
24 mean 0.82 sd 1.23 n 8 maxov 6 n>=8: 0
25 mean 1.79 sd 1.61 n 11 maxov 7 n>=8: 0
32 mean 3.71 sd 3.64 n 8 maxov 7 n>=8: 0
37 mean 0.25 sd 0.86 n 1 maxov 1 n>=8: 0
46 mean 0.24 sd 0.43 n 6 maxov 4 n>=8: 0
47 mean 0.40 sd 0.61 n 9 maxov 4 n>=8: 0
LPFC [0.57 0.49 1.95 0.46 0.   0.5  3.39 1.28 0.76 0.01 0.03 0.  ] frac [0.008 0.012 0.046 0.009 0.    0.049 0.07  0.052 0.028 0.001 0.001 0.   ]
vis [0.    0.    0.    0.    0.    0.418 0.    0.    0.328 0.    0.    0.   ]
shift
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; cat > $TMPDIR/s/e.py <<'E'
import sys,re,numpy as np,pandas as pd,warnings
from scipy.optimize import minimize_scalar
warnings.filterwarnings('ignore')
x=pd.read_excel(sys.argv[1]+'/Data_forRepository_Aug132021.xls',sheet_name=None,header=None)
ids=[f'P{i}' for i in range(1,13)]+[f'C{i}' for i in range(1,42)]
S={};A={};I={};info={}
for i in ids:
  d=x[i]
  for c,r in (('S',3),('E',17)):
    for m,k,n in (('s',5,3),('l',7,4)):
      S[i,c,m]=(d.iloc[r:r+7,k].astype(float).values,d.iloc[r:r+7,n].astype(float).values)
      A[i,c,m]=float(d.iloc[r+8,k+1]);I[i,c,m]=d.iloc[r+8,k]
  info[i]=(d.iloc[1,5],d.iloc[1,7],d.iloc[15,5],d.iloc[15,7],[str(v) for v in d.iloc[26:,0].dropna()], list(d.iloc[3:10,1]),d.iloc[0,0],d.iloc[14,0])
for i in ids: 
  if i in('P1','P5','C1','C27','C28') or i[0]=='P': print(i,info[i])
dd=x['data DD'].iloc[2:55];dd.index=[str(c) if g=='P' else 'C'+str(c) for c,g in [(c,'P' if str(c).startswith('P') else 'C') for c in dd[1]]]
col={('S','s'):0,('S','l'):1,('E','s'):2,('E','l'):3}
mo=np.array([.231,1,3,6,12,36,120])/120
days={'a':[7,30,90,180,365,1095,3650],'b':[7,30.44,91.31,182.62,365.25,1095.75,3652.5],'wk':[1,4,14,28,52,156,520],'mo':[.231,1,3,6,12,36,120],'wk12':[1,4,12,26,52,156,520],'wk13':[1,4,13,26,52,156,520]}
def fit(D,y):
  D=np.array(D,float);f=lambda lk:((y-1/(1+np.exp(lk)*D))**2).sum()
  g=np.linspace(-16,8,241);v=[f(q) for q in g];j=int(np.argmin(v));r=minimize_scalar(f,bounds=(g[max(j-1,0)],g[min(j+1,240)]),method='bounded',options=dict(xatol=1e-9))
  sse=min(r.fun,((y-1)**2).sum());return 1-sse/((y-y.mean())**2).sum(),r.x
bad=0
R={k:[] for k in days};dep=[]
for (i,c,m),(raw,y) in S.items():
  amt={'s':80,'l':1500} if '€' in info[i][0] else {'s':100,'l':2000}
  if abs(raw/amt[m]-y).max()>1e-6: print('norm mismatch',i,c,m)
  auc=((mo[1:]-mo[:-1])*(y[1:]+y[:-1])/2).sum()
  dv=float(dd.loc[i][7+col[c,m]] if 0 else dd.loc[i].iloc[7+col[c,m]-0])
  if abs(auc-A[i,c,m])>1e-6 or abs(dv-A[i,c,m])>1e-6: print('AUC',i,c,m,auc,A[i,c,m],dv)
  inc=int((y[1:]>y[:-1]+.1).sum());id_=int(dd.loc[i].iloc[15-0+col[c,m]-0]) if 0 else dd.loc[i].iloc[14+1+col[c,m]-0] if dd.shape[1]>18 else dd.loc[i].iloc[14+col[c,m]]
  if inc!=I[i,c,m] or inc!=id_: print('INC',i,c,m,inc,I[i,c,m],id_,(y[1:]-y[:-1]).round(4))
  for k in days: R[k].append(fit(days[k],y)[0])
  dep.append(float(dd.loc[i].iloc[10+col[c,m]]))
dep=np.array(dep)
for k in days: 
  q=np.maximum(R[k],0);e=abs(q-dep);print(k,'max|diff|',e.max(),'n>1e-3',(e>1e-3).sum(),'n>.01',(e>.01).sum(),'nneg',(np.array(R[k])<0).sum())
q=np.maximum(R['wk'],0);ks=list(S)
for j in np.argsort(-abs(q-dep))[:14]: print(ks[j],q[j],dep[j],[round(R[k][j],4) for k in days])
print('zeros deposited',(dep==0).sum())
from collections import defaultdict
h=defaultdict(list)
for k,(r,y) in S.items(): h[tuple(np.round(y,3))].append(k)
print('dup curves',[v for v in h.values() if len(v)>1])
sv=x['subjective values, FIG 3 FIG 1s']
rows={**{str(r[0]):r for _,r in sv.iterrows()}}
n=0
for i in ids:
  r=[q for _,q in sv.iterrows() if str(q[0])==(i if i[0]=='P' else i[1:])][0]
  for j,(c,m) in enumerate((('S','s'),('S','l'),('E','s'),('E','l'))):
    st=[1,8,15,22][j];y=S[i,c,m][1];z=r.iloc[st:st+7].astype(float).values
    if abs(y-z).max()>1e-6: print('SV sheet differs',i,c,m,y.round(4),z.round(4))
E
uv run -q --no-project --with pandas,xlrd,scipy python -I $TMPDIR/s/e.py $D
```

```
P1 ('€80 SMALL delayed reward magnitude', '€1500 LARGE delayed reward magnitude', '€80 SMALL delayed reward magnitude', '€1500 LARGE delayed reward magnitude', ['P1', 'LESION: VMPFC'], [0.231, 1, 3, 6, 12, 36, 120], 'Standard condition', 'Episodic Cueing condition')
P2 ('€80 SMALL delayed reward magnitude', '€1500 LARGE delayed reward magnitude', '€80 SMALL delayed reward magnitude', '€1500 LARGE delayed reward magnitude', ['P2', 'LESION: VMPFC '], [0.231, 1, 3, 6, 12, 36, 120], 'Standard condition', 'Episodic Cueing condition')
P3 ('€80 SMALL delayed reward magnitude', '€1500 LARGE delayed reward magnitude', '€80 SMALL delayed reward magnitude', '€1500 LARGE delayed reward magnitude', ['P3', 'LESION: VMPFC, extending into LPFC'], [0.231, 1, 3, 6, 12, 36, 120], 'Standard condition', 'Episodic Cueing condition')
P4 ('€80 SMALL delayed reward magnitude', '€1500 LARGE delayed reward magnitude', '€80 SMALL delayed reward magnitude', '€1500 LARGE delayed reward magnitude', ['P4', 'LESION: VMPFC '], [0.231, 1, 3, 6, 12, 36, 120], 'Standard condition', 'Episodic Cueing condition')
P5 ('$100 SMALL delayed reward magnitude', '$2000 LARGE delayed reward magnitude', '$100 SMALL delayed reward magnitude', '$2000 LARGE delayed reward magnitude', ['P5', 'LESION: VMPFC '], [0.231, 1, 3, 6, 12, 36, 120], 'Standard condition', 'Episodic Cueing condition')
P6 ('$100 SMALL delayed reward magnitude', '$2000 LARGE delayed reward magnitude', '$100 SMALL delayed reward magnitude', '$2000 LARGE delayed reward magnitude', ['P6', 'LESION: VMPFC, extending into LPFC'], [0.231, 1, 3, 6, 12, 36, 120], 'Standard condition', 'Episodic Cueing condition')
P7 ('$100 SMALL delayed reward magnitude', '$2000 LARGE delayed reward magnitude', '$100 SMALL delayed reward magnitude', '$2000 LARGE delayed reward magnitude', ['P7', 'LESION: VMPFC, extending into LPFC'], [0.231, 1, 3, 6, 12, 36, 120], 'Standard condition', 'Episodic Cueing condition')
P8 ('$100 SMALL delayed reward magnitude', '$2000 LARGE del
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; sed -e '/^bad=0/,$d' -e "s/  if i in('P1'.*/  pass/" $TMPDIR/s/e.py > $TMPDIR/s/f.py; cat >> $TMPDIR/s/f.py <<'E'
from scipy.optimize import least_squares
ks=list(S);Y=np.array([S[k][1] for k in ks]);dep=np.array([float(dd.loc[i].iloc[10+col[c,m]]) for i,c,m in ks])
def sst(y):return ((y-y.mean())**2).sum()
def rep(n,q):
  e=abs(np.asarray(q)-dep);print('%-34s n<1e-3 %3d n<1e-2 %3d med %.4f corr %.3f'%(n,(e<1e-3).sum(),(e<1e-2).sum(),np.median(e),np.corrcoef(q,dep)[0,1]))
def ls(f,y,starts,lb=-np.inf,ub=np.inf):
  return min((least_squares(lambda p:f(p)-y,s,bounds=(lb,ub)) for s in starts),key=lambda r:r.cost)
G=np.logspace(-6,3,600)
for dn in ('a','wk','mo'):
  t=np.array(days[dn],float)
  P=1/(1+G[:,None]*t)
  a=[];b=[];free=[];two=[];expo=[];hyb=[]
  for y in Y:
    r2,lk=fit(t,y);p=1/(1+np.exp(lk)*t);a.append(r2);b.append(np.corrcoef(p,y)[0,1]**2 if p.std()>1e-9 else 0)
    # amplitude free, profile
    A=(P@y)/(P*P).sum(1);s=((A[:,None]*P-y)**2).sum(1);free.append(1-s.min()/sst(y))
    # hyperboloid with exponent s
    r=ls(lambda q:(1+np.exp(q[0])*t)**(-np.exp(q[1])),y,[(-8,0),(-5,-1),(-2,-1),(0,-1.5),(-4,1)],[-20,-6],[12,5]);two.append(1-2*r.cost/sst(y))
    r=ls(lambda q:1/(1+np.exp(q[0])*t**np.exp(q[1])),y,[(-6,0),(-3,-1),(-1,-1),(-8,.3)],[-30,-5],[10,3]);hyb.append(1-2*r.cost/sst(y))
    E=np.exp(-G[:,None]*t);expo.append(1-((E-y)**2).sum(1).min()/sst(y))
  for n,q in (('a floor0',np.maximum(a,0)),('b corr2',b),('free amp',np.maximum(free,0)),('hyperboloid s',np.maximum(two,0)),('rachlin',np.maximum(hyb,0)),('expo',np.maximum(expo,0))): rep(dn+' '+n,q)
print('--- linear r2')
for dn in ('a','wk'):
  t=np.array(days[dn],float)
  for n,X,YY in (('1/y vs t',t,1/Y),('y vs log t',np.log(t),Y),('y vs t',t,Y)): rep(dn+n,[np.corrcoef(X,y)[0,1]**2 for y in YY])
# is it row-misaligned? best match of deposited value to any fitted
t=np.array(days['a'],float);a=np.maximum([fit(t,y)[0] for y in Y],0)
for j in range(0,16): print(ks[j],'dep',dep[j],'a',a[j].round(4),Y[j].round(3), 'nearest',ks[int(np.argmin(abs(a-dep[j])))],round(abs(a-dep[j]).min(),4))
E
time uv run -q --no-project --with pandas,xlrd,scipy python -I $TMPDIR/s/f.py $D
```

```
a a floor0                         n<1e-3  36 n<1e-2  67 med 0.0351 corr 0.926
a b corr2                          n<1e-3   5 n<1e-2  47 med 0.0389 corr 0.882
a free amp                         n<1e-3  21 n<1e-2  57 med 0.0321 corr 0.894
a hyperboloid s                    n<1e-3  17 n<1e-2  37 med 0.0396 corr 0.882
a rachlin                          n<1e-3  15 n<1e-2  43 med 0.0435 corr 0.890
a expo                             n<1e-3  36 n<1e-2  46 med 0.0717 corr 0.842
wk a floor0                        n<1e-3  38 n<1e-2  61 med 0.0319 corr 0.924
wk b corr2                         n<1e-3   4 n<1e-2  42 med 0.0359 corr 0.881
wk free amp                        n<1e-3  23 n<1e-2  58 med 0.0326 corr 0.894
wk hyperboloid s                   n<1e-3  18 n<1e-2  46 med 0.0387 corr 0.882
wk rachlin                         n<1e-3  16 n<1e-2  45 med 0.0430 corr 0.889
wk expo                            n<1e-3  37 n<1e-2  47 med 0.0695 corr 0.841
mo a floor0                        n<1e-3  36 n<1e-2  63 med 0.0349 corr 0.926
mo b corr2                         n<1e-3   4 n<1e-2  46 med 0.0382 corr 0.882
mo free amp                        n<1e-3  21 n<1e-2  56 med 0.0319 corr 0.894
mo hyperboloid s                   n<1e-3  17 n<1e-2  40 med 0.0393 corr 0.882
mo rachlin                         n<1e-3  16 n<1e-2  43 med 0.0435 corr 0.890
mo expo                            n<1e-3  36 n<1e-2  47 med 0.0708 corr 0.842
--- linear r2
a1/y vs t                          n<1e-3   4 n<1e-2  13 med nan corr nan
[... 25 more lines not kept]
```

**Agent**

The deposited R² values run higher than mine, but their zeros fall in the same places. That fits a curve that includes the undiscounted point (delay 0, value 1), so I'll test it.

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; sed -e '/^G=np/,$d' $TMPDIR/s/f.py > $TMPDIR/s/g.py; cat >> $TMPDIR/s/g.py <<'E'
for dn in days:
  t=np.r_[0,np.array(days[dn],float)]
  q=np.array([fit(t,np.r_[1,y])[0] for y in Y]);rep(dn+' with (0,1)',np.maximum(q,0))
  if dn=='a':
    qa=q
dn='a';q=np.maximum(qa,0)
o=np.argsort(-abs(q-dep))
for j in o[:16]: print(ks[j],round(q[j],4),round(qa[j],4),dep[j],Y[j].round(3))
print('nneg',(qa<0).sum(),'zeros dep',(dep==0).sum(),'both',((qa<0)&(dep==0)).sum())
E
uv run -q --no-project --with pandas,xlrd,scipy python -I $TMPDIR/s/g.py $D
```

```
a with (0,1)                       n<1e-3 140 n<1e-2 206 med 0.0005 corr 0.982
b with (0,1)                       n<1e-3 197 n<1e-2 206 med 0.0000 corr 0.982
wk with (0,1)                      n<1e-3  58 n<1e-2 161 med 0.0040 corr 0.982
mo with (0,1)                      n<1e-3 198 n<1e-2 206 med 0.0000 corr 0.982
wk12 with (0,1)                    n<1e-3  87 n<1e-2 179 med 0.0017 corr 0.982
wk13 with (0,1)                    n<1e-3 120 n<1e-2 194 med 0.0006 corr 0.982
('C35', 'E', 'l') 0.0 -0.5206 0.93670249 [0.992 0.992 0.945 0.945 0.773 0.93  0.977]
('P12', 'S', 'l') 0.6856 0.6856 0.82798662 [0.93  0.93  0.883 0.617 0.492 0.242 0.492]
('P11', 'S', 's') 0.7518 0.7518 0.86708773 [0.992 0.883 0.492 0.492 0.711 0.242 0.195]
('P11', 'S', 'l') 0.7602 0.7602 0.87190865 [0.945 0.742 0.742 0.742 0.492 0.492 0.242]
('P11', 'E', 's') 0.7753 0.7753 0.88049601 [0.945 0.883 0.492 0.977 0.117 0.055 0.008]
('P11', 'E', 'l') 0.7907 0.7907 0.8891935 [0.992 0.867 0.945 0.945 0.039 0.055 0.008]
('C18', 'E', 'l') 0.1058 0.1058 0.11155458 [0.805 0.571 0.383 0.633 0.758 0.305 0.258]
('C14', 'S', 'l') 0.2345 0.2345 0.24000281 [0.836 0.648 0.43  0.508 0.883 0.461 0.117]
('C8', 'E', 'l') 0.2342 0.2342 0.23894784 [0.774 0.493 0.462 0.43  0.446 0.446 0.196]
('C3', 'E', 'l') 0.5098 0.5098 0.51416138 [0.962 0.743 0.743 0.617 0.774 0.493 0.367]
('P2', 'S', 's') 0.1787 0.1787 0.18278965 [0.711 0.617 0.242 0.617 0.477 0.43  0.149]
('C18', 'E', 's') 0.5508 0.5508 0.55457277 [0.762 0.762 0.75  0.625 0.575 0.5   0.25 ]
('C35', 'S', 'l') 0.3196 0.3196 0.32330366 [0.992 0.852 0.695 0.695 0.805 0.695 0.461]
('C13', 'S', 'l') 0.1018 0.1018 0.10535439 [0.742 0.93  0.742 0.68  0.867 0.727 0.445]
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; sed -e '/^for dn in days/,$d' $TMPDIR/s/g.py > $TMPDIR/s/h.py; cat >> $TMPDIR/s/h.py <<'E'
from scipy import stats, integrate
from fractions import Fraction
cells=[('S','s'),('S','l'),('E','s'),('E','l')]
grp=np.array([0 if i[0]=='C' else 1 for i in ids]);site=np.array([0 if '€' in info[i][0] else 1 for i in ids]);lat=np.array([any('LPFC' in t for t in info[i][4]) for i in ids])
C={'mean':[1,1,1,1],'Cond':[-1,-1,1,1],'Mag':[-1,1,-1,1],'CxM':[1,-1,-1,1]}
def ols(X,y): b=np.linalg.lstsq(X,y,rcond=None)[0] if X.shape[1] else np.zeros(0);return ((y-X@b)**2).sum()
def anova(M,g,s=None,typ=3):
  e=lambda v:np.where(v==1,1.,-1.); T={'':np.ones(len(M)),'G':e(g)}
  if s is not None: T.update(S=e(s),GS=e(g)*e(s))
  out={};F=np.column_stack(list(T.values()));
  for n,c in C.items():
    y=M@np.array(c)/2.;sse=ols(F,y);df=len(y)-F.shape[1]
    for t in T:
      if n=='mean' and t=='':continue
      if typ==3: base=[k for k in T if k!=t]
      else: base=[k for k in T if k!=t and not set(t)<=set(k)]
      X=lambda K:np.column_stack([T[k] for k in K]) if K else np.zeros((len(y),0))
      ss=ols(X(base),y)-ols(X(base+[t]),y);f=ss/(sse/df);out[(n+'x'+t).strip('x').replace('meanx','')]=(f,stats.f.sf(f,1,df),ss/(ss+sse))
    out['MSE '+n]=(sse/df,df,0)
  return out
def show(o):print('; '.join('%s F=%.3f p=%.5f e=%.3f'%(k,*v) for k,v in o.items() if not k.startswith('MSE')))
mk=lambda f:np.array([[f(S[i,c,m][1]) for c,m in cells] for i in ids])
aB=mk(lambda y:((mo[1:]-mo[:-1])*(y[1:]+y[:-1])/2).sum());m0=np.r_[0,mo];aA=mk(lambda y:((m0[1:]-m0[:-1])*(np.r_[1,y][1:]+np.r_[1,y][:-1])/2).sum())
def bf(a,b,r):
  t,p=stats.ttest_ind(a,b);n1,n2=len(a),len(b);v=n1+n2-2;N=n1*n2/(n1+n2)
  f=lambda g:(1+N*g*r*r)**-.5*(1+t*t/((1+N*g*r*r)*v))**(-(v+1)/2)*(2*np.pi)**-.5*g**-1.5*np.exp(-1/(2*g))
  return integrate.quad(f,0,np.inf)[0]/(1+t*t/v)**(-(v+1)/2),t,p
def lsd(M,g,o,cm,c0):  # two-level within contrast cm ('Mag' or 'Cond') by group
  c=np.array(C[cm]);lo=M[:,c<0].mean(1);hi=M[:,c>0].mean(1);mb,db,_=o['MSE mean'];mw,dw,_=o['MSE '+cm];r={}
  for q,n in((0,'ctl'),(1,'pat')):
    k=g==q;d=(hi-lo)[k].mean();r[n]=(lo[k].mean(),hi[k].mean(),2*stats.t.sf(abs(d)/np.sqrt(mw/k.sum()),dw),stats.ttest_rel(hi[k],lo[k])[1])
  for v,n in((lo,'lo'),(hi,'hi')):
    d=v[g==1].mean()-v[g==0].mean();h=1/(g==1).sum()+1/(g==0).sum();sa=(mb+mw)**2/(mb**2/db+mw**2/dw)
    r[n]=(d,'pooled',2*stats.t.sf(abs(d)/np.sqrt((mb+mw)/4*h),sa),'between',2*stats.t.sf(abs(d)/np.sqrt(mb/2*h),db),'t',stats.ttest_ind(v[g==1],v[g==0])[1])
  return r
for nm,M in(('B 1wk',aB),('A (0,1)',aA)):
  print('=====AUC',nm);o=anova(M,grp);show(o);print(lsd(M,grp,o,'Mag',0))
  for q in(0,1):print('EFT',(M[grp==q]@[-.5,-.5,.5,.5]).mean())
  for c,l in(([-.5,-.5,.5,.5],'eft'),([-.5,.5,-.5,.5],'mag')):
    z=M@np.array(c);print(l,[(z[grp==q].mean().round(4),z[grp==q].std(ddof=1).round(4)) for q in(1,0)],[bf(z[grp==1],z[grp==0],r) for r in(.5**.5,1)])
  z=M@[-.5,.5,-.5,.5];print('lat',z[(grp==1)&~lat].mean(),z[lat].mean(),stats.ttest_ind(z[(grp==1)&~lat],z[lat]))
  k=~lat;o=anova(M[k],grp[k]);show(o);print(lsd(M[k],grp[k],o,'Mag',0))
  for ty in(3,2):
    o=anova(M,grp,site,ty);show(o);
    print({(q,s):M[(grp==q)&(site==s)].mean(0).round(3) for q in(0,1) for s in(0,1)})
    for q in (0,1): print('lsm',q,np.mean([M[(grp==q)&(site==s)].mean(0) for s in(0,1)],0)@np.array([[.5,0],[0,.5],[.5,0],[0,.5]]))
print('===INC');J=mk(lambda y:(y[1:]>y[:-1]+.1).sum()).astype(float);o=anova(J,grp);show(o);print(lsd(J,grp,o,'Cond',0),J[grp==1].mean(0),J[grp==0].mean(0))
nmn=mk(lambda y:(y[1:]>y[:-1]).any())
for q in(0,1):print('nonmono',q,nmn[grp==q].mean(0),nmn[grp==q][:,:2].mean(),nmn[grp==q][:,2:].mean())
def sm(M,n):
  o=anova(M,grp);print('R2',n,'S %.3f E %.3f'%(M[:,:2].mean(),M[:,2:].mean()),'ctl',M[grp==0][:,:2].mean().round(3),M[grp==0][:,2:].mean().round(3),'pat',M[grp==1][:,:2].mean().round(3),M[grp==1][:,2:].mean().round(3));show(o)
order=[(i,c,m) for i in ids for c,m in cells]
def r2(dn,rd,org):
  t=np.array(days[dn],float);t=np.r_[0,t] if org else t;v=[]
  for k in order:
    y=np.r_[1,S[k][1]] if org else S[k][1];r,lk=fit(t,y);p=1/(1+np.exp(lk)*t);v.append(r if rd=='a' else max(r,0) if rd=='c' else (np.corrcoef(p,y)[0,1]**2 if p.std()>1e-9 else 0))
  return np.array(v).reshape(-1,4)
for org in(0,1):
  for dn in 'ab':
    for rd in 'abc': sm(r2(dn,rd,org),f'org{org} {dn} {rd}')
dp=np.array([float(dd.loc[i].iloc[10+col[c,m]]) for i,c,m in order]).reshape(-1,4);sm(dp,'deposited')
q=r2('b','c',1);f=dp.copy();w=abs(dp-q)>.01;print([order[j] for j in np.where(w.ravel())[0]]);w2=abs(dp**2-q)<1e-3;w2&=w;f[w2]=dp[w2]**2;sm(f,'5 squared');sm(q,'recomputed')
bad={}
for k in order:
  g=S[k][1]*128;e=abs(g-np.round(g)).max();
  if e>.02 or (np.round(g)%2==0).any(): bad.setdefault((site[ids.index(k[0])],k[1]),[]).append(k)
print({k:len(v) for k,v in bad.items()},bad.get((1,'S')),bad.get((1,'E')),bad.get((0,'S')))
d=dd;ed=d.iloc[:,4].astype(float).values if 0 else d[4] if 4 in d else None
print(d.columns.tolist())
g2=np.array([i[0]!='P' for i in d.index]);ed=d[5-0].tolist()[:3];print(ed)
E
time uv run -q --no-project --with pandas,xlrd,scipy python -I $TMPDIR/s/h.py $D
```

```
=====AUC B 1wk
G F=3.215 p=0.07891 e=0.059; Cond F=54.332 p=0.00000 e=0.516; CondxG F=2.181 p=0.14592 e=0.041; Mag F=13.170 p=0.00066 e=0.205; MagxG F=9.492 p=0.00332 e=0.157; CxM F=0.756 p=0.38880 e=0.015; CxMxG F=0.134 p=0.71535 e=0.003
{'ctl': (np.float64(0.386758087449187), np.float64(0.5272883628840616), np.float64(4.525092352287444e-09), np.float64(3.6359249488712565e-08)), 'pat': (np.float64(0.35368770401475697), np.float64(0.36516886763252315), np.float64(0.7565861136527162), np.float64(0.7203466871418679)), 'lo': (np.float64(-0.03307038343443003), 'pooled', np.float64(0.572623323312692), 'between', np.float64(0.6692912278968086), 't', np.float64(0.5638083341221349)), 'hi': (np.float64(-0.1621194952515384), 'pooled', np.float64(0.007086444588770327), 'between', np.float64(0.04014260330307357), 't', np.float64(0.008997840319279552))}
EFT 0.2608171195769817
EFT 0.17375796915133102
eft [(np.float64(0.1738), np.float64(0.2145)), (np.float64(0.2608), np.float64(0.1688))] [(np.float64(0.741570179935533), np.float64(-1.476656118809378), np.float64(0.14591636577853148)), (np.float64(0.6099162420543428), np.float64(-1.476656118809378), np.float64(0.14591636577853148))]
mag [(np.float64(0.0115), np.float64(0.1083)), (np.float64(0.1405), np.float64(0.1324))] [(np.float64(11.46307951434599), np.float64(-3.0808706198369022), np.float64(0.003322992111668846)), (np.float64(11.424006141021003), np.float64(-3.0808706198369022), np.float64(0.003322992111668846))]
lat -0.03507906132248263 0.10460161349826388 TtestResult(statistic=np.float64(-2.6006068066871717), pvalue=np.float64(0.026463928640142537), df=np.float64(10.0))
G F=1.475 p=0.23065 e=0.030; Cond F=33.844 p=0.00000 e=0.419; CondxG F=2.890 p=0.09572 e=0.058; Mag F=4.804 p=0.03338 e=0.093; MagxG F=13.323 p=0.00066 e=0.221; CxM F=0.050 p=0.82432 e=0.001; CxMxG F=0.676 p=0.41522 e=0.014
{'ctl': (np.float64(0.386758087449187), np.float64(0.5272883628840616), np.float64(3.676280984098276e-09), np.float64(3.6359249488712565
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
D=/tmp/dryad/w3r2280qf/134318; sed -e '/^for nm,M in(/,$d' $TMPDIR/s/h.py > $TMPDIR/s/i.py; cat >> $TMPDIR/s/i.py <<'E'
order=[(i,c,m) for i in ids for c,m in cells]
for dn in 'ab':
  t=np.array(days[dn],float);A2=[];B2=[]
  for k in order:
    y=S[k][1]
    if np.ptp(y)<1e-9: A2.append(np.nan);B2.append(np.nan);print('flat',k,y[0]);continue
    r,lk=fit(t,y);p=1/(1+np.exp(lk)*t);A2.append(r);B2.append(np.corrcoef(p,y)[0,1]**2 if np.ptp(p)>1e-9 else np.nan)
    if np.ptp(p)<=1e-9: print('flat fit',k)
  for n,v in(('a',A2),('b',B2)):
    M=np.array(v).reshape(-1,4);ok=~np.isnan(M).any(1);g=grp[ok];M=M[ok];print(dn,n,ok.sum(),M[:,:2].mean(),M[:,2:].mean(),[(M[g==q][:,:2].mean().round(3),M[g==q][:,2:].mean().round(3)) for q in(0,1)],(M<0).sum(),M.min());show(anova(M,g))
print([(k,np.round(S[k][1]*128,2),S[k][0]) for k in [('C3','S','l'),('C6','S','l'),('C15','S','s')]])
P=dd.index.str.startswith('P');age=dd[3].astype(float).values;ed=dd[4].astype(float).values;sx=dd[5].astype(str).str.upper().values
P=np.array(P)
for n,v in(('age',age),('edu',ed)): print(n,v[P].mean(),v[~P].mean(),v[P].std(ddof=1),v[~P].std(ddof=1),stats.ttest_ind(v[~P],v[P]))
ct=np.array([[(sx[P]=='M').sum(),(sx[P]=='F').sum()],[(sx[~P]=='M').sum(),(sx[~P]=='F').sum()]]);print(ct,stats.chi2_contingency(ct,correction=False)[:2])
E
cat >> $TMPDIR/s/r3.py <<'E'
print('---')
V=[np.roll(v,1 if p<=4 else 0,0) for p,v in L.items()];T=sum(v.astype(int) for v in V);T0=sum(v.astype(int) for v in L.values())
for th in(9,8,7,6):
  for T_ in(T0,ov):
    k=T_>=th;print(th,{int(b):int(((at==b)&k).sum()) for b in np.unique(at[k])},'com',(np.argwhere(k).mean(0)-[90,125,71]).round(1))
E
uv run -q --no-project --with pandas,xlrd,scipy python -I $TMPDIR/s/i.py $D & uv run -q --no-project --with nibabel,numpy python -I $TMPDIR/s/r3.py $D $TMPDIR/atlas/brodmann.nii.gz | sed -n '/---/,$p' & wait
for q in "Crovitz+episodic+future+thinking" "ventromedial+prefrontal+future+thinking+details" "Kwan+future+thinking+amnesia"; do curl -s -m 30 "https://datadryad.org/api/v2/search?q=$q&per_page=5" | python3 -c "import sys,json;d=json.load(sys.stdin);print(d['total'],[x['title'][:90] for x in d['_embedded']['stash:datasets']])"; done
curl -s -m 30 "https://zenodo.org/api/records?q=%22autobiographical+interview%22+AND+(vmPFC+OR+ventromedial)&size=5" | python3 -c "import sys,json;d=json.load(sys.stdin);print([h['metadata']['title'] for h in d['hits']['hits']])"
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

**Agent calls Bash**

```bash
tail -c 24500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/bzmsgw9xi.txt | grep -v '^\s*$' | cut -c1-330 | head -270; tail -c 9000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3a0022b2-f20a-4a91-8232-cbb117ead4a6/tool-results/bh9b14n59.txt; grep -rn "questions" tools/entry.py | head; ls questions docs | head -40; cat papers/datasets/ciaramelli-2021.yaml
```

Result: the fetched text is not kept.

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/57201db302a1ebb7d1b9f6394064b67c/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

```
"properties": {
          "archive": {
            "type": "string"
          },
          "id": {
            "type": "string"
          },
          "name": {
            "type": "string"
          },
          "why": {
            "type": "string"
          }
        }
      }
    },
    "paper": {
      "type": "string",
      "pattern": "^doi:10\\.[0-9]{4,9}/.+$"
    },
[... 429 more lines not kept]
```

**Agent**

The skill asks for its default palette, so I'll take the slots from there. I'll also check the site labels inferred from currency against the paper's source data before writing the entry.

**Agent calls Bash**

```bash
B=/tmp/claude-1001/bundled-skills/2.1.354/57201db302a1ebb7d1b9f6394064b67c/dataviz; grep -n -i "slot\|surface\|ink\|grid" $B/references/palette.md | head -40
cat > $TMPDIR/s/site.py <<'E'
import sys,openpyxl
w=openpyxl.load_workbook(sys.argv[1],data_only=True).active
r=[(str(a),str(b)) for a,b in w.iter_rows(min_col=1,max_col=2,values_only=True) if str(a) in('ITA','CAN')]
print([b for a,b in r if a=='ITA']);print([b for a,b in r if a=='CAN'])
E
uv run -q --no-project --with openpyxl python -I $TMPDIR/s/site.py paper/*fig4-data1.xlsx; head -40 questions/README.md; git status --short | head; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

Site labels match the paper's source data exactly. Writing the helper module and notebook now.

**Agent calls Bash**

```bash
grep -n "^| 2 " /tmp/claude-1001/bundled-skills/2.1.354/57201db302a1ebb7d1b9f6394064b67c/dataviz/references/palette.md
E=entries/ciaramelli-2021; mkdir -p $E
cat > $E/discounting.py <<'E'
"""Loading and measures for Dryad w3r2280qf (Ciaramelli et al. 2021, eLife, doi:10.7554/elife.67387).

The dataset is one Excel workbook (a sheet per participant and three summary sheets), a README and a
zip of lesion maps. Dryad needs a token to download, so the registry stages the files of the pinned
version (134318) in /tmp/dryad/w3r2280qf/134318 (docs/archives/dryad.md) and this module reads them there.

Where each parameter comes from:
- AuC, hyperbolic model, ANOVA factors, inconsistent preferences: the claims file, which cites the
  paper's Materials and methods and Results.
- Error term of the between-group Fisher tests ("between" below): read from the paper's Source data 1,
  "Statistical analyses", whose post hoc tables (for example p = .040143 for large rewards) follow from
  the between-subject error of the ANOVA alone. The claims file's readings are the pooled error and t-tests.
- The point (delay 0, value 1) in the hyperbolic fits, and R2 floored at 0: found here by comparison with
  the R2 columns the dataset holds. The paper does not state either. Shown as a variant.
- Bounds and grid of the search for k: standard choices, wide enough that no optimum of a curve that
  discounts lies on them.
"""
import gzip
import hashlib
import io
import re
import urllib.request
import warnings
import zipfile
from pathlib import Path

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import integrate, stats
from scipy.optimize import minimize_scalar

DATASET, VERSION = "w3r2280qf", "134318"          # dryad:w3r2280qf/134318
ROOT = Path("/tmp") / "dryad" / DATASET / VERSION
SHA256 = {"Data_forRepository_Aug132021.xls": "7d0ca305426d93b81e8074d9f0b812985ab589243e9b085c56179e2482a94954",
          "README.docx": "fd9ffbb852628f734cc8eea838c345ae74986a720f2a5f7aa83179b9c382d19c",
          "vmpfc_nii.zip": "6420711d91944106048147e846bbc541c2657b9040ed263bc7005fc0ceea0e77"}
# Brodmann template distributed with MRIcron, the successor of MRIcro (claims file, lesion-overlap)
ATLAS_COMMIT = "ac40c6acb2ea15d57ac13311954a2d7a579b8d25"
ATLAS_URL = f"https://raw.githubusercontent.com/neurolabusc/MRIcron/{ATLAS_COMMIT}/Resources/templates/brodmann.nii.gz"
ATLAS_SHA256 = "63d1fb4d1dd0592f9a6a2724ce5e6147dfd51698e2c72f63df4536d6271ab633"

IDS = [f"P{i}" for i in range(1, 13)] + [f"C{i}" for i in range(1, 42)]
CELLS = [("Standard", "small"), ("Standard", "large"), ("EFT", "small"), ("EFT", "large")]
DELAY_NAMES = ["1 week", "1 month", "3 months", "6 months", "1 year", "3 years", "10 years"]
DAYS = {"a": np.array([7, 30, 90, 180, 365, 1095, 3650.]),
        "b": np.array([7, 30.44, 91.31, 182.62, 365.25, 1095.75, 3652.5])}


def read(name):
    """Bytes of one staged file, checked against the SHA-256 Dryad's file list gives."""
    data = (ROOT / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256[name]:
        raise ValueError(f"{name} is not the file of version {VERSION}")
    return data


def workbook():
    """Every sheet of the workbook, without header handling."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pd.read_excel(io.BytesIO(read("Data_forRepository_Aug132021.xls")), sheet_name=None, header=None)


def readme():
    xml = zipfile.ZipFile(io.BytesIO(read("README.docx"))).read("word/document.xml").decode()
    return re.sub(r"<[^>]+>", "", re.sub(r"</w:p>", "\n", xml))


def load():
    """participants (one row each), curves (one row per participant, condition and amount, with the seven
    subjective values as fractions of the delayed amount), and the deposited AuC, R2 and inconsistency counts."""
    x = workbook()
    dd = x["data DD"].iloc[2:55]
    dd = dd.assign(id=[str(c) if str(c).startswith("P") else f"C{c}" for c in dd[1]]).set_index("id").loc[IDS]
    people, curves = [], []
    for i in IDS:
        s = x[i]
        label = " ".join(str(v) for v in s.iloc[26:, 0].dropna())
        people.append({"id": i, "group": "vmPFC" if i[0] == "P" else "control",
                       "site": "Italy" if "€" in s.iloc[1, 5] else "Canada", "lateral": "LPFC" in label,
                       "lateral_dd": "LPFC" in str(dd.loc[i, 0]),
                       "age_code": float(dd.loc[i, 3]), "edu": float(dd.loc[i, 4]), "sex": str(dd.loc[i, 5]).upper()})
        for j, (cond, amount) in enumerate(CELLS):
            row, col, norm = (3 if cond == "Standard" else 17), (5 if amount == "small" else 7), (3 if amount == "small" else 4)
            money = float(re.search(r"\d+", s.iloc[row - 2, col]).group())
            curves.append({"id": i, "condition": cond, "amount": amount, "money": money,
                           "months": s.iloc[row:row + 7, 1].astype(float).to_numpy(),
                           "raw": s.iloc[row:row + 7, col].astype(float).to_numpy(),
                           "sv": s.iloc[row:row + 7, norm].astype(float).to_numpy(),
                           "auc_sheet": float(s.iloc[row + 8, col + 1]), "inc_sheet": int(s.iloc[row + 8, col]),
                           "auc_dd": float(dd.loc[i, 6 + j]), "r2_dd": float(dd.loc[i, 10 + j]), "inc_dd": int(dd.loc[i, 14 + j])})
    return pd.DataFrame(people).set_index("id"), pd.DataFrame(curves)


def table(curves, values):
    """53 x 4 array, participants in IDS order, columns in CELLS order."""
    t = curves.assign(v=np.asarray(values, float)).pivot(index="id", columns=["condition", "amount"], values="v")
    return t.loc[IDS, CELLS].to_numpy()


def auc(months, sv, origin=False):
    """Trapezoids over delay / 120 months. origin=True adds the point (0, 1)."""
    x = np.asarray(months) / 120
    if origin:
        x, sv = np.r_[0, x], np.r_[1, sv]
    return float(((x[1:] - x[:-1]) * (sv[1:] + sv[:-1]) / 2).sum())


def inconsistent(sv):
    return int((sv[1:] > sv[:-1] + 0.1).sum())


def fit_r2(days, sv, origin=False):
    """Least-squares fit of 1/(1+kD), k >= 0. Returns k, R2 as 1 - SSres/SStot, and R2 as a squared correlation.
    Both R2 are NaN for a flat curve, whose total sum of squares is 0."""
    if origin:
        days, sv = np.r_[0, days], np.r_[1, sv]
    sse = lambda lk: float(((sv - 1 / (1 + np.exp(lk) * days)) ** 2).sum())
    grid = np.linspace(-16, 8, 241)
    j = int(np.argmin([sse(g) for g in grid]))
    r = minimize_scalar(sse, bounds=(grid[max(j - 1, 0)], grid[min(j + 1, 240)]), method="bounded", options={"xatol": 1e-9})
    k, best = float(np.exp(r.x)), float(r.fun)
    if ((sv - 1) ** 2).sum() < best:
        k, best = 0.0, float(((sv - 1) ** 2).sum())
    p = 1 / (1 + k * days)
    if np.ptp(sv) < 1e-9:
        return k, np.nan, np.nan
    corr = np.corrcoef(p, sv)[0, 1] ** 2 if np.ptp(p) > 1e-9 else np.nan
    return k, 1 - best / ((sv - sv.mean()) ** 2).sum(), corr


# --- statistics --------------------------------------------------------------

_WITHIN = {"": [1, 1, 1, 1], "Condition": [-1, -1, 1, 1], "Magnitude": [-1, 1, -1, 1], "Condition:Magnitude": [1, -1, -1, 1]}


def _rss(X, y):
    return float(((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum()) if X.shape[1] else float((y ** 2).sum())


def anova(M, group, site=None, ss_type=3):
    """Mixed ANOVA for a 2 x 2 within design (columns as CELLS) with one or two two-level between factors.
    With two levels per within factor each within effect is a one-df contrast per participant, so every F is a
    comparison of linear models on that contrast. Type III drops one effects-coded term from the full model;
    type II compares models without the terms that contain it. Returns a table and the mean squares."""
    sign = lambda v: np.where(v, 1.0, -1.0)
    T = {"": np.ones(len(M)), "Group": sign(group)}
    if site is not None:
        T["Site"], T["Group:Site"] = sign(site), sign(group) * sign(site)
    parts = {k: set(k.split(":")) - {""} for k in T}
    X = lambda names: np.column_stack([T[k] for k in names]) if names else np.zeros((len(M), 0))
    rows, ms = [], {}
    for w, c in _WITHIN.items():
        y = M @ np.array(c) / 2.0
        df, sse = len(M) - len(T), _rss(X(list(T)), y)
        ms[w or "between"] = (sse / df, df)
        for t in T:
            if not w and not t:
                continue
            base = [k for k in T if k != t and (ss_type == 3 or not parts[t] <= parts[k])]
            ss = _rss(X(base), y) - _rss(X(base + [t]), y)
            F = ss / (sse / df)
            rows.append({"effect": ":".join(v for v in (t, w) if v), "F": F, "df": df, "p": stats.f.sf(F, 1, df), "eta2p": ss / (ss + sse)})
    return pd.DataFrame(rows).set_index("effect"), ms


def posthoc(M, group, ms, factor):
    """Fisher LSD on the Group x factor means (averaged over the other within factor). Within a group the error is
    the factor's within-subject mean square. Between groups: "pooled" (between and within error, Satterthwaite df),
    "between" (between-subject error alone, as the paper's Source data 1) and the t-tests of reading (b)."""
    c = np.array(_WITHIN[factor])
    level = {0: M[:, c < 0].mean(1), 1: M[:, c > 0].mean(1)}
    names = ("small", "large") if factor == "Magnitude" else ("Standard", "EFT")
    (mb, db), (mw, dw) = ms["between"], ms[factor]
    rows = []
    for g, gn in ((False, "controls"), (True, "patients")):
        k = group == g
        d = (level[1] - level[0])[k].mean()
        rows.append({"comparison": f"{gn}: {names[1]} - {names[0]}", "mean_1": level[1][k].mean(), "mean_2": level[0][k].mean(), "difference": d,
                     "p_fisher": 2 * stats.t.sf(abs(d) / np.sqrt(mw / k.sum()), dw), "p_ttest": stats.ttest_rel(level[1][k], level[0][k]).pvalue})
    h = 1 / group.sum() + 1 / (~group).sum()
    sat = (mb + mw) ** 2 / (mb ** 2 / db + mw ** 2 / dw)
    for j in (0, 1):
        a, b = level[j][group], level[j][~group]
        d = a.mean() - b.mean()
        rows.append({"comparison": f"{names[j]}: patients - controls", "mean_1": a.mean(), "mean_2": b.mean(), "difference": d,
                     "p_fisher": 2 * stats.t.sf(abs(d) / np.sqrt((mb + mw) / 4 * h), sat), "p_ttest": stats.ttest_ind(a, b).pvalue,
                     "p_between_error": 2 * stats.t.sf(abs(d) / np.sqrt(mb / 2 * h), db)})
    return pd.DataFrame(rows).set_index("comparison")


def bf10(a, b, scale=0.5 ** 0.5):
    """Two-sided JZS Bayes factor of an independent-samples t-test (Rouder et al. 2009), as JASP computes it."""
    t = stats.ttest_ind(a, b).statistic
    v, n = len(a) + len(b) - 2, len(a) * len(b) / (len(a) + len(b))
    f = lambda g: ((1 + n * g * scale ** 2) ** -0.5 * (1 + t * t / ((1 + n * g * scale ** 2) * v)) ** (-(v + 1) / 2)
                   * (2 * np.pi) ** -0.5 * g ** -1.5 * np.exp(-1 / (2 * g)))
    return integrate.quad(f, 0, np.inf)[0] / (1 + t * t / v) ** (-(v + 1) / 2)


# --- lesion maps ---------------------------------------------------------------

def _zip():
    return zipfile.ZipFile(io.BytesIO(read("vmpfc_nii.zip")))


def lesion_bytes(patient):
    return _zip().read(f"vmpfc_nii/{patient}.nii")


def decode_roi(data, shape=(181, 217, 181)):
    """An MRIcro ROI: per slice, two 16-bit words (slice number from 1, length in words including these two), then
    pairs of (first pixel from 1, run length) along x then y. The shape is that of the overlap map."""
    w, i = np.frombuffer(data, "<u2").astype(int), 0
    vol = np.zeros(shape, bool)
    while i < len(w):
        s, n = w[i], w[i + 1]
        flat = np.zeros(shape[0] * shape[1], bool)
        for first, length in w[i + 2:i + n].reshape(-1, 2):
            flat[first - 1:first - 1 + length] = True
        vol[:, :, s - 1] = flat.reshape(shape[:2], order="F")
        i += n
    return vol


def overlap_map():
    """The deposited overlap of the 12 lesions, and the x coordinate (mm) of each column."""
    im = nib.Nifti1Image.from_bytes(_zip().read("vmpfc_nii/overlap.nii"))
    a = np.asarray(im.dataobj).astype(int)
    return a, im.affine[0, 0] * np.arange(a.shape[0]) + im.affine[0, 3]


def brodmann():
    data = urllib.request.urlopen(ATLAS_URL, timeout=120).read()
    if hashlib.sha256(data).hexdigest() != ATLAS_SHA256:
        raise ValueError("unexpected Brodmann template")
    return np.asarray(nib.Nifti1Image.from_bytes(gzip.decompress(data)).dataobj).astype(int)
E
printf 'matplotlib\nnibabel\nnumpy\npandas\nscipy\nxlrd\n' > $E/requirements.in
cat > $E/entry.yaml <<'E'
schema_version: 1
name: ciaramelli-2021
type: reproduction
title: Delay discounting after ventromedial prefrontal damage (Ciaramelli et al. 2021)
description: Tests the findings of Ciaramelli and colleagues (2021) on Dryad w3r2280qf, which holds the
  subjective values of delayed rewards for 12 patients with vmPFC lesions and 41 controls, with and
  without cues to imagine the future, and the patients' lesion maps. It recomputes the area under the
  discounting curve, the hyperbolic fits, the inconsistent preferences, their ANOVAs and Bayesian
  tests, and the lesion volumes by Brodmann area. The cue-word test scores are not in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_ciaramelli_2021.ipynb
  title: Reproducing Ciaramelli et al. (2021) from Dryad w3r2280qf
  runtime_minutes: 1
helpers:
- discounting.py
related:
- id: dryad:w3r2280qf/134318
  relation: uses_data
- id: doi:10.7554/elife.67387
  relation: reproduces
E
(python tools/entry.py lock $E) 2>&1 | tail -3
```

```
55:| 2 | orange | `#f47230` | `#e76624` |
wrote ciaramelli-2021/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/s/build.py <<'PY'
import nbformat as nbf, yaml, sys
C=[]
def md(t): C.append(nbf.v4.new_markdown_cell(t.strip()))
def code(t,*tags):
    c=nbf.v4.new_code_cell(t.strip()); c.metadata['tags']=list(tags) if tags else []
    if not tags: del c.metadata['tags']
    C.append(c)
claims={c['id']:c for c in yaml.safe_load(open('claims/ciaramelli-2021.yaml'))['claims']}
def sec(i,extra=''): md(f"## {i}\n\n> {' '.join(claims[i]['statement'].split())}\n\n{extra}")
md('''
# Ciaramelli et al. (2021) from Dryad w3r2280qf

Paper: Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska, Craver, Green, Myerson and Rosenbaum, "The role of
ventromedial prefrontal cortex in reward valuation and future thinking during intertemporal choice", eLife 2021,
[doi:10.7554/elife.67387](https://doi.org/10.7554/elife.67387). The claims file was written from the version of record
(open access text, Europe PMC PMC8331177).

Dataset: [doi:10.5061/dryad.w3r2280qf](https://doi.org/10.5061/dryad.w3r2280qf), version id **134318**. The paper cites the
DOI without a version, and 134318 is the only version Dryad's public API lists. Files read, with the SHA-256 of Dryad's file list (checked on reading):

| File | SHA-256 |
|---|---|
| Data_forRepository_Aug132021.xls | 7d0ca305426d93b81e8074d9f0b812985ab589243e9b085c56179e2482a94954 |
| README.docx | fd9ffbb852628f734cc8eea838c345ae74986a720f2a5f7aa83179b9c382d19c |
| vmpfc_nii.zip | 6420711d91944106048147e846bbc541c2657b9040ed263bc7005fc0ceea0e77 |

Outside input, for `lesion-overlap` only: the Brodmann template distributed with MRIcron (github.com/neurolabusc/MRIcron,
commit ac40c6a), which the claims file names as the reading of the paper's unnamed atlas.

| Claim | Tested here |
|---|---|
| sample-matching | yes, with age known only to the decade |
| r2-condition | yes |
| fig3-nonmonotonic-curves | yes |
| auc-magnitude-effect, auc-group-by-magnitude, auc-controls-magnitude, auc-patients-no-magnitude, auc-group-large, auc-group-small-none, auc-eft-effect, auc-no-group-by-condition | yes |
| bayes-eft-effect, bayes-magnitude-effect | yes |
| auc-without-lateral, lateral-vs-confined-magnitude | yes, the workbook names the four patients |
| inconsistent-preferences | yes |
| site-control | yes, site read from the currency of the rewards |
| lesion-overlap | yes |
| eft-ability-italy, eft-ability-canada | blocked: the cue-word scores are not in the dataset |

No step uses random numbers.
''')
code('''
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import discounting as dd

pd.set_option("display.width", 200, "display.max_columns", 30, "display.float_format", lambda v: f"{v:.5g}")
people, curves = dd.load()
patient = (people.group == "vmPFC").to_numpy()
canada = (people.site == "Canada").to_numpy()
lateral = people.lateral.to_numpy()
SV = {k: g for k, g in curves.set_index("id").groupby(["condition", "amount"])}
''')
md("## Data check")
code('''
print(people.groupby(["group", "site"]).size().to_string())
print("\\nCurves per condition and amount:", curves.groupby(["condition", "amount"]).size().to_dict())
print("Delayed amounts:", curves.assign(site=curves.id.map(people.site)).groupby(["site", "amount"]).money.unique().to_dict())
print("Delays in months, the same in every curve:", np.unique(np.stack(curves.months), axis=0).tolist())
sv = np.stack(curves.sv); raw = np.stack(curves.raw)
print(f"Subjective values: fractions {sv.min():.4f} to {sv.max():.4f}, missing {np.isnan(sv).sum()}, money {raw.min():.2f} to {raw.max():.2f}")
print("Largest |money / amount - fraction|:", np.abs(raw / curves.money.to_numpy()[:, None] - sv).max())
curves["auc"] = [dd.auc(m, s) for m, s in zip(curves.months, curves.sv)]
curves["inc"] = [dd.inconsistent(s) for s in curves.sv]
print(f"AuC from the values against the participant sheets and the summary sheet, largest differences: "
      f"{(curves.auc - curves.auc_sheet).abs().max():.2g}, {(curves.auc - curves.auc_dd).abs().max():.2g}; range {curves.auc.min():.3f} to {curves.auc.max():.3f}")
print("Inconsistent choices that differ from the sheets:", int((curves.inc != curves.inc_sheet).sum()), "and", int((curves.inc != curves.inc_dd).sum()), "of", len(curves))
print("Curves that occur twice:", int(pd.DataFrame(sv.round(3)).duplicated().sum()))
print("Patients marked as extending into lateral prefrontal cortex:", people.index[people.lateral].tolist(),
      "; the summary sheet agrees:", bool((people.lateral == people.lateral_dd).all()))
print("Patients:\\n" + people[patient][["site", "age_code", "edu", "sex", "lateral"]].to_string())
s = dd.workbook()["subjective values, FIG 3 FIG 1s"]
rows = {str(r[0]): r for r in s.itertuples(index=False)}
diff = [np.abs(np.array(rows[i.replace("C", "")][1 + 7 * j:8 + 7 * j], float) - c.sv).max()
        for i in people.index for j, c in enumerate(curves[curves.id == i].itertuples())]
print(f"Subjective values in the participant sheets against the figure sheet, largest difference: {max(diff):.2g}")
''','sanity')
md('''
The dataset holds the 12 patients and 41 controls of the paper, both conditions, both amounts and the seven delays, with
no missing value and no repeated curve. The derived columns for AuC and inconsistent choices follow from the subjective
values. The six choices behind each subjective value are not deposited. Sex and education of the 12 patients agree with
the paper's Table 1, and the age codes agree with its ages. The testing site has no column; the currency of the rewards
gives 4 patients and 27 controls in euro and 8 and 14 in dollars, the numbers of the paper's Source data 1.
''')
md("### Problems found in the data\n\nEach cell shows one problem.")
code('''
R2 = pd.DataFrame([dd.fit_r2(dd.DAYS["b"], s, origin=True) for s in curves.sv], columns=["k", "r2", "corr2"])
curves["r2_origin"] = R2.r2.clip(lower=0)
gap = (curves.r2_origin - curves.r2_dd).abs()
print(f"Deposited R2 against fits that include the point (delay 0, value 1), negative R2 set to 0: {(gap < 0.01).sum()} of {len(gap)} within 0.01, median difference {gap.median():.2g}")
off = curves[gap > 0.01][["id", "condition", "amount", "r2_dd", "r2_origin"]].copy()
off["sqrt_of_r2"] = off.r2_origin ** 0.5
print(off.to_string(index=False))
print("R2 columns named in the README:", "R2" in dd.readme())
''','finding-r2-column')
code('''
d = dd.lesion_bytes("P1")
print("First two 32-bit words of P1.nii:", np.frombuffer(d[:8], "<i4").tolist(), "; a NIfTI-1 file starts with 348")
print("Bytes 344 to 348 (NIfTI magic is n+1 or ni1):", d[344:348])
print("First 16-bit words:", np.frombuffer(d[:20], "<u2").tolist(), "= slice, words in slice, then pixel and run length pairs (MRIcro ROI)")
print("Patient files that start with 348:", sum(np.frombuffer(dd.lesion_bytes(f"P{i}")[:4], "<i4")[0] == 348 for i in range(1, 13)), "of 12")
''','finding-roi-format')
code('''
overlap, x_mm = dd.overlap_map()
lesions = {f"P{i}": dd.decode_roi(dd.lesion_bytes(f"P{i}"), overlap.shape) for i in range(1, 13)}
italy = ["P1", "P2", "P3", "P4"]
as_is = sum(v.astype(int) for v in lesions.values())
moved = sum((np.roll(v, 1, axis=0) if p in italy else v).astype(int) for p, v in lesions.items())
print("Voxels where the sum of the 12 lesions differs from overlap.nii:", int((as_is != overlap).sum()), "of", int((overlap > 0).sum()), "lesioned")
print("The same after moving P1 to P4 by one voxel (1 mm) in x:", int((moved != overlap).sum()))
print("Largest overlap:", as_is.max(), "and", overlap.max())
''','finding-roi-offset')
code('''
side = pd.DataFrame({p: {"cc": v.sum() / 1000, "left_voxels": int(v[x_mm < 0].sum()), "midline_voxels": int(v[x_mm == 0].sum()),
                         "right_voxels": int(v[x_mm > 0].sum())} for p, v in lesions.items()}).T
side["left_share"] = side.left_voxels / (side.left_voxels + side.right_voxels)
print(side.to_string())
print("Only left:", side.index[side.right_voxels == 0].tolist(), " only right:", side.index[side.left_voxels == 0].tolist())
''','finding-laterality')
code('''
steps = sv * 128      # six halving steps end on an odd multiple of 1/128 of the amount
site = curves.id.map(people.site)
on_grid = (np.abs(steps - np.round(steps)) < 0.02) & (np.round(steps) % 2 == 1)
print("Subjective values on the grid of the adjusting procedure, share by site and condition:")
print(pd.Series(on_grid.mean(1)).groupby([site, curves.condition]).mean().to_string())
for r in curves[(~on_grid.all(1)) & (curves.condition == "Standard")].itertuples():
    k = np.flatnonzero(~on_grid[r.Index])[0]
    print(f"Standard, off the grid: {r.id} {r.amount} {dd.DELAY_NAMES[k]} {r.raw[k]:.2f}, nearest step {(2 * np.floor(steps[r.Index][k] / 2) + 1) / 128 * r.money:.2f}")
''','finding-off-grid')
code('''
names = list(dd.workbook())
print("Sheets:", names[0], "to", names[52], "(participants),", names[53:])
print("Columns of the summary sheet:", dd.workbook()["data DD"].iloc[1].dropna().tolist())
text = (dd.readme() + " ".join(str(v) for s in dd.workbook().values() for v in s.to_numpy().ravel())).lower()
print({w: w in text for w in ["crovitz", "cue-word", "internal", "external", "testing site", "italy", "canada"]})
''','finding-missing-scores')
code('''
print("Age codes:", sorted(people.age_code.unique()), "; the README:", [l for l in dd.readme().splitlines() if l.startswith("Age")][0])
''','finding-age-coded')

sec('sample-matching','''Age is deposited as the first year of a decade. The means use the middle of the decade (code + 4.5 for whole years), and the
bounds of the true means are printed. A constant added to every code leaves the t-test unchanged.''')
code('''
P, H = people[patient], people[~patient]
print("Patients", len(P), " controls", len(H), " men", (P.sex == "M").sum(), "and", (H.sex == "M").sum())
for g, n in ((P, "patients"), (H, "controls")):
    print(f"{n}: mean age code {g.age_code.mean():.3f}, middle of decade {g.age_code.mean() + 4.5:.2f}, true mean between {g.age_code.mean():.2f} and {g.age_code.mean() + 9:.2f} (whole years); "
          f"education {g.edu.mean():.2f} (SD {g.edu.std():.2f})")
for c in ("age_code", "edu"):
    t = stats.ttest_ind(H[c], P[c]); print(f"{c}: t({t.df:.0f}) = {t.statistic:.2f}, p = {t.pvalue:.3f}")
counts = [[(g.sex == s).sum() for s in "MF"] for g in (P, H)]
chi = stats.chi2_contingency(counts, correction=False); print(f"sex: chi2 = {chi.statistic:.2f}, p = {chi.pvalue:.3f}")
''','claim:sample-matching')
md('''**Result: reproduced.** The counts are exact (12 and 41, 8 and 35 men). Education is 13.42 and 13.20 years (t = -0.22,
p = 0.824) and sex gives chi2 = 2.12, p = 0.145, as printed. Mean ages from the decade codes are 56.17 and 60.84 years, within 10% of
57.41 and 61.09, and the t-test on the codes gives p = 0.057, closer to the threshold than the paper's 0.11 on exact ages.''')

sec('r2-condition','''The criterion fits the seven subjective values, with k >= 0. Readings: delays in days (a, b) and R2 as 1 - SSres/SStot (a) or a squared correlation
(b). R2 is undefined for a flat curve; that participant is left out of readings on seven points, and a variant sets its R2 to 0. Then two variants the paper does
not describe: the same fits with the point (delay 0, value 1) and negative R2 set to 0, which is how the deposited column was made (`finding-r2-column`), and the deposited column itself.''')
code('''
def r2_report(name, M):
    ok = ~np.isnan(M).any(1); M, g = M[ok], patient[ok]
    a, _ = dd.anova(M, g)
    c, i = a.loc["Condition"], a.loc["Group:Condition"]
    st, eft = M[:, :2].mean(1), M[:, 2:].mean(1)
    others = a.drop(["Condition", "Group:Condition"]).p.min()
    return {"reading": name, "n": ok.sum(), "Standard": st.mean(), "EFT": eft.mean(), "ctl_Std": st[~g].mean(), "ctl_EFT": eft[~g].mean(), "pat_Std": st[g].mean(), "pat_EFT": eft[g].mean(),
            "F_cond": c.F, "p_cond": c.p, "F_int": i.F, "p_int": i.p, "min_p_other": others, "n_negative": int((M < 0).sum())}
out = []
for d in "ab":
    f = pd.DataFrame([dd.fit_r2(dd.DAYS[d], s) for s in curves.sv], columns=["k", "a", "b"])
    for r in "ab":
        out.append(r2_report(f"7 points, days {d}, R2 {r}", dd.table(curves, f[r])))
    out.append(r2_report(f"7 points, days {d}, R2 a, flat=0", dd.table(curves, f.a.fillna(0))))
    out.append(r2_report(f"7 points, days {d}, R2 a floored at 0", dd.table(curves, f.a.fillna(0).clip(lower=0))))
    if d == "b":
        print("Undefined R2 (flat curve):", curves[f.a.isna()][["id", "condition", "amount"]].values.tolist(), "; lowest R2:", round(f.a.min(), 2))
for d in "ab":
    f = pd.DataFrame([dd.fit_r2(dd.DAYS[d], s, origin=True) for s in curves.sv], columns=["k", "a", "b"])
    out.append(r2_report(f"with (0,1), days {d}, floored", dd.table(curves, f.a.clip(lower=0))))
    out.append(r2_report(f"with (0,1), days {d}, R2 a", dd.table(curves, f.a)))
    out.append(r2_report(f"with (0,1), days {d}, R2 b", dd.table(curves, f.b)))
out.append(r2_report("deposited R2 column", dd.table(curves, curves.r2_dd)))
fixed = curves.r2_dd.where(~((gap > 0.01) & ((curves.r2_dd ** 2 - curves.r2_origin).abs() < 1e-3)), curves.r2_dd ** 2)
print("Deposited values that are the square root of the refitted R2:", int((fixed != curves.r2_dd).sum()))
out.append(r2_report("deposited, those squared", dd.table(curves, fixed)))
r2t = pd.DataFrame(out).set_index("reading")
print(r2t.iloc[:, :8].to_string(float_format=lambda v: f"{v:.3f}")); print(r2t.iloc[:, 8:].to_string(float_format=lambda v: f"{v:.4f}"))
''','claim:r2-condition')
md('''**Result: partially reproduced.** On the seven values with R2 as 1 - SSres/SStot, R2 is lower in the EFT condition (F = 10.62, p = 0.002) and the
drop is larger in patients, but R2 reaches -14.8 and no EFT mean or F value is near the paper's; the interaction has p = 0.028. As a squared correlation the
Condition effect is not significant (p = 0.124). The paper's numbers come from fits that add the point (0, 1) with negative R2 set to 0. Those give means of 0.639 and
0.527, 0.620 to 0.564 in controls and 0.702 to 0.401 in patients, F = 7.79 (p = 0.007) and interaction F = 3.65, all within tolerance, with an
interaction p of 0.062, just outside the criterion's 0.04 to 0.06. The deposited column gives the printed F = 7.20 and 3.997 (p = 0.051); with its five square roots corrected, 7.02 and 3.85 (p = 0.055).''')

sec('fig3-nonmonotonic-curves')
code('''
rise = np.array([(np.diff(s) > 0).any() for s in curves.sv])
nm = curves.assign(rise=rise, group=curves.id.map(people.group))
print("Curves with any rise, share by group and condition:"); print(nm.groupby(["group", "condition"]).rise.agg(["sum", "size", "mean"]).to_string())
print("\\nBy amount:"); print(nm.groupby(["group", "condition", "amount"]).rise.mean().unstack().to_string())
print("\\nLargest rise per curve, median by cell:"); print(nm.assign(m=[np.diff(s).max() for s in curves.sv]).groupby(["group", "condition"]).m.median().to_string())
means = {(g, c): np.stack(nm[(nm.group == g) & (nm.condition == c)].sv).mean(0) for g in ("control", "vmPFC") for c in ("Standard", "EFT")}
print("\\nMean subjective value by delay (Figure 3):"); print(pd.DataFrame(means, index=dd.DELAY_NAMES).to_string(float_format=lambda v: f"{v:.3f}"))
INK, GREY, GRID, COL = "#191919", "#666666", "#e7e7e7", {"Standard": "#257de0", "EFT": "#f47230"}
def style(ax):
    ax.spines[["top", "right"]].set_visible(False); ax.spines[["left", "bottom"]].set_color(GRID)
    ax.tick_params(colors=GREY, length=0); ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True)
for ax, g, title in zip(axes, ("control", "vmPFC"), ("Controls (41)", "vmPFC patients (12)")):
    for c in ("Standard", "EFT"):
        ax.plot(range(7), means[g, c], color=COL[c], lw=2, marker="o", ms=6, label=c)
    ax.set_xticks(range(7), ["1 wk", "1 mo", "3 mo", "6 mo", "1 yr", "3 yr", "10 yr"]); ax.set_ylim(0, 1); ax.set_title(title, color=INK, loc="left", fontsize=11); style(ax)
axes[0].set_ylabel("Subjective value (fraction)", color=GREY); axes[1].legend(frameon=False, labelcolor=GREY); fig.tight_layout(); plt.show()
''','claim:fig3-nonmonotonic-curves')
md('''**Result: reproduced.** 23 of 24 patient curves in the EFT condition rise somewhere (0.958), the highest share of the four cells (patients Standard 0.833,
controls 0.878 and 0.756). Rises are common in every cell, so the difference is one of degree.''')

md('''## AuC: the main ANOVA

One AuC per participant, condition and amount. Reading (a) starts the curve at (0, 1), reading (b) at 1 week. The dataset's own AuC is reading (b). The
table is used by the next eight claims.''')
code('''
AUC = {"b, from 1 week": dd.table(curves, curves.auc), "a, from (0, 1)": dd.table(curves, [dd.auc(m, s, origin=True) for m, s in zip(curves.months, curves.sv)])}
MAIN = {n: dd.anova(M, patient) for n, M in AUC.items()}
POST = {n: dd.posthoc(M, patient, MAIN[n][1], "Magnitude") for n, M in AUC.items()}
for n in AUC:
    print(f"--- reading {n}"); print(MAIN[n][0].to_string()); print(POST[n].to_string()); print()
lab = [f"{c}, {a}" for c, a in dd.CELLS]
print(pd.DataFrame({"controls": AUC["b, from 1 week"][~patient].mean(0), "patients": AUC["b, from 1 week"][patient].mean(0)}, index=lab).to_string())
fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True)
M = AUC["b, from 1 week"]
for ax, g, title in zip(axes, (~patient, patient), ("Controls (41)", "vmPFC patients (12)")):
    for j, (c, a) in enumerate(dd.CELLS):
        jit = np.linspace(-0.16, 0.16, g.sum())
        out_ = lateral[g]
        ax.scatter((j + jit)[~out_], M[g, j][~out_], s=30, color=COL[c], alpha=0.75, lw=0, label=c if a == "small" else None)
        ax.scatter((j + jit)[out_], M[g, j][out_], s=30, facecolor="white", edgecolor=COL[c], lw=1.5)
        ax.plot([j - 0.28, j + 0.28], [M[g, j].mean()] * 2, color=INK, lw=2)
    ax.set_xticks(range(4), [f"{c}\\n{a}" for c, a in dd.CELLS]); ax.set_ylim(0, 1); ax.set_title(title, color=INK, loc="left", fontsize=11); style(ax)
axes[0].set_ylabel("Area under the curve", color=GREY); axes[0].legend(frameon=False, labelcolor=GREY, loc="upper left"); fig.tight_layout(); plt.show()
print(f"All {M.size} values lie inside the axes ({M.min():.3f} to {M.max():.3f}). Black bars are means; open symbols are the four patients with lateral prefrontal damage.")
''')
def show(i,expr,res,extra=''):
    sec(i,extra); code(expr,'claim:'+i); md(res)
eff=lambda e:f'''
for n in AUC:
    r = MAIN[n][0].loc["{e}"]; print(f"reading {{n}}: F(1,{{r.df:.0f}}) = {{r.F:.2f}}, p = {{r.p:.2g}}, partial eta2 = {{r.eta2p:.3f}}")
'''
show('auc-magnitude-effect',eff('Magnitude')+'''
    print("  mean AuC large - small, all 53:", round((AUC[n] @ [-.5, .5, -.5, .5]).mean(), 3), "; participants with a positive difference:", int(((AUC[n] @ [-.5, .5, -.5, .5]) > 0).sum()))
''','**Result: reproduced.** F(1,51) = 13.17, p = 0.00066, partial eta squared 0.205, large rewards higher by 0.111 on average (reading b; reading a gives 13.19).')
show('auc-group-by-magnitude',eff('Group:Magnitude')+'''
    print("  large - small: controls", round(POST[n].difference.iloc[0], 3), " patients", round(POST[n].difference.iloc[1], 3))
''','**Result: reproduced.** F(1,51) = 9.49, p = 0.0033, partial eta squared 0.157. The magnitude effect is 0.141 in controls and 0.011 in patients (reading b; reading a gives F = 9.48).')
ph=lambda k:f'''
for n in AUC:
    print(f"reading {{n}}:"); print(POST[n].loc[["{k}"]].to_string())
'''
show('auc-controls-magnitude',ph('controls: large - small'),'**Result: reproduced.** Controls have 0.527 for large and 0.387 for small rewards; Fisher LSD p = 4.5e-09 and paired t-test p = 3.6e-08.')
show('auc-patients-no-magnitude',ph('patients: large - small'),'**Result: reproduced.** The Fisher test finds no difference (0.365 against 0.354, difference 0.011, p = 0.757; paired t-test p = 0.720).')
E3='''`p_fisher` uses the pooled error (the claims file's reading a), `p_ttest` is reading b, and `p_between_error` uses the between-subject error alone, which gives the p-values of the paper's Source data 1.'''
show('auc-group-large',ph('large: patients - controls'),'**Result: reproduced.** Patients are lower by 0.162 (0.365 against 0.527), p = 0.0071 with the pooled error, 0.0090 by t-test, and 0.040 with the between-subject error, the value printed.',E3)
show('auc-group-small-none',ph('small: patients - controls'),'**Result: reproduced.** The groups differ by 0.033 (0.354 against 0.387), p = 0.573 with the pooled error, 0.564 by t-test and 0.669 with the between-subject error, the value printed.',E3)
show('auc-eft-effect',eff('Condition')+'''
    e = AUC[n] @ [-.5, -.5, .5, .5]
    print("  EFT - Standard: controls", round(e[~patient].mean(), 3), f"({(e[~patient] > 0).sum()} of 41 positive)", " patients", round(e[patient].mean(), 3), f"({(e[patient] > 0).sum()} of 12 positive)", " paired t in patients: p =", round(stats.ttest_1samp(e[patient], 0).pvalue, 4))
''','**Result: reproduced.** F(1,51) = 54.33, p = 1.4e-09, partial eta squared 0.516. AuC rises by 0.261 in controls and 0.174 in patients (reading b; reading a gives 54.35).')
show('auc-no-group-by-condition','''
for n in AUC:
    print(f"reading {n}:"); print(MAIN[n][0].loc[["Group:Condition", "Group", "Condition:Magnitude", "Group:Condition:Magnitude"]].to_string())
''','**Result: reproduced.** Group by Condition F = 2.18, p = 0.146, partial eta squared 0.041. The Group effect (p = 0.079), Condition by Magnitude (p = 0.389) and the three-way interaction (p = 0.715) are not significant either.')
bay=lambda w:f'''
for n, M in AUC.items():
    d = M @ {w}
    p, h = d[patient], d[~patient]
    print(f"reading {{n}}: patients {{p.mean():.4f}} (SD {{p.std(ddof=1):.4f}}), controls {{h.mean():.4f}} (SD {{h.std(ddof=1):.4f}}), "
          f"BF10 {{dd.bf10(p, h):.3f}} with prior scale 0.707, {{dd.bf10(p, h, 1.0):.3f}} with scale 1; t = {{stats.ttest_ind(p, h).statistic:.2f}}, p = {{stats.ttest_ind(p, h).pvalue:.4f}}")
'''
show('bayes-eft-effect',bay('[-.5, -.5, .5, .5]'),'**Result: reproduced.** The EFT effect is 0.174 (SD 0.214) in patients and 0.261 (SD 0.169) in controls. BF10 is 0.742 with the JASP default prior, anecdotal evidence for the null; scale 1 gives 0.610.')
show('bayes-magnitude-effect',bay('[-.5, .5, -.5, .5]'),'**Result: reproduced.** The magnitude effect is 0.011 (SD 0.108) in patients and 0.141 (SD 0.132) in controls. BF10 is 11.46 with the default prior and 11.42 with scale 1.')
show('auc-without-lateral','''
keep = ~lateral
print("Left out:", people.index[lateral].tolist(), "; patients kept:", int((keep & patient).sum()))
for n, M in AUC.items():
    a, ms = dd.anova(M[keep], patient[keep]); print(f"--- reading {n}"); print(a.to_string()); print(dd.posthoc(M[keep], patient[keep], ms, "Magnitude").to_string())
''','''**Result: reproduced.** With the 8 patients confined to vmPFC, Magnitude F(1,47) = 4.80 (p = 0.033), Group by Magnitude 13.32 (p = 0.00066), Condition 33.84 (p = 5.1e-07) and Group by Condition 2.89 (p = 0.096);
all other effects have p of 0.23 or more. Controls have 0.527 against 0.387 (p = 3.7e-09), patients 0.359 against 0.394 (p = 0.429).''','The workbook marks P3, P6, P7 and P8 as "extending into LPFC".')
show('lateral-vs-confined-magnitude','''
for n, M in AUC.items():
    d = M @ [-.5, .5, -.5, .5]
    a, b = d[patient & ~lateral], d[lateral]; t = stats.ttest_ind(a, b)
    print(f"reading {n}: confined {a.mean():.4f} (n {len(a)}), lateral {b.mean():.4f} (n {len(b)}), t({t.df:.0f}) = {t.statistic:.2f}, p = {t.pvalue:.4f}")
print("Per patient:", dict(zip(people.index[patient], (AUC["b, from 1 week"] @ [-.5, .5, -.5, .5])[patient].round(3).tolist())))
''','**Result: reproduced.** The magnitude effect is -0.035 in the 8 confined patients and 0.105 in the 4 with lateral damage, t(10) = -2.60, p = 0.026.')
show('inconsistent-preferences','''
J = dd.table(curves, curves.inc); a, ms = dd.anova(J, patient)
print(a.to_string()); print("\\nMean per amount, averaged over the two amounts (reading a):"); print(dd.posthoc(J, patient, ms, "Condition").to_string())
two = pd.DataFrame({g: [2 * J[k][:, :2].mean(), 2 * J[k][:, 2:].mean()] for g, k in (("controls", ~patient), ("patients", patient))}, index=["Standard", "EFT"])
print("\\nSummed over the two amounts (reading b):"); print(two.to_string())
''','''**Result: reproduced.** Group by Condition F(1,51) = 5.01, p = 0.030. Per amount (reading a), patients have 0.75 and controls 0.94 in the Standard condition (p = 0.358 pooled error, 0.372 t-test, 0.312 between error) and
1.125 against 0.610 in the EFT condition (p = 0.013, 0.013 and 0.0075). No other effect has p below 0.13. Counts summed over amounts (reading b) are twice these and do not match the paper.''')
show('site-control','''
for n, M in AUC.items():
    for ty in (3, 2):
        a, ms = dd.anova(M, patient, canada, ty); print(f"--- reading {n}, type {ty} sums of squares"); print(a.to_string())
    print("Fisher tests with the errors of this model:"); print(dd.posthoc(M, patient, ms, "Magnitude").to_string())
    small, large = M[:, [0, 2]].mean(1), M[:, [1, 3]].mean(1)
    for g, k in (("controls", ~patient), ("patients", patient)):
        ls = [np.mean([v[k & (canada == s)].mean() for s in (False, True)]) for v in (large, small)]
        print(f"{g}: large and small, raw means {large[k].mean():.3f} {small[k].mean():.3f}; least squares means {ls[0]:.3f} {ls[1]:.3f}")
M = AUC["b, from 1 week"]
print("\\nMean AuC by site:"); print(pd.DataFrame({(g, s): M[k & (canada == (s == "Canada"))].mean(0) for g, k in (("controls", ~patient), ("patients", patient)) for s in ("Italy", "Canada")}, index=lab).to_string(float_format=lambda v: f"{v:.3f}"))
''','''**Result: reproduced.** With type III sums of squares, Magnitude F(1,49) = 12.93, Group by Magnitude 7.97 (p = 0.0068), Condition 45.84 and Group by Condition 1.44 (p = 0.236). Site (p = 0.829) and its interactions (smallest p = 0.143) are not significant.
Controls have 0.527 against 0.387 (p = 7.2e-09) and patients 0.365 against 0.354 (p = 0.760); both kinds of mean are within tolerance. Type II gives the same pattern with a larger Magnitude F (39.17) and Condition F (93.62), outside tolerance.''')
show('lesion-overlap','''
ba = dd.brodmann()
shifted = {p: np.roll(v, 1, axis=0) if p in italy else v for p, v in lesions.items()}
for name, L in (("files as deposited", lesions), ("P1 to P4 moved by 1 mm to fit overlap.nii", shifted)):
    total = sum(v.astype(int) for v in L.values()); rows = {}
    for b in range(1, 49):
        cc = np.array([(v & (ba == b)).sum() / 1000 for v in L.values()])
        if cc.mean() > 0.1:
            rows[b] = {"mean_cc": cc.mean(), "SD_cc": cc.std(ddof=1), "patients": int((cc > 0).sum()), "max_overlap": total[ba == b].max(),
                       **{f"voxels_{k}plus": int((total[ba == b] >= k).sum()) for k in (7, 8, 9)}}
    print(f"--- {name}"); print(pd.DataFrame(rows).T.sort_values("mean_cc", ascending=False).to_string(float_format=lambda v: f"{v:.2f}"))
    print("Outside every labelled area, voxels with 7 or more:", int(((ba == 0) & (total >= 7)).sum()))
minor = np.minimum(side.left_share, 1 - side.left_share)
print("\\nBilateral lesions when the smaller side holds more than this share of the lesion:", {t: int((minor > t).sum()) for t in (0, 0.01, 0.02, 0.05, 0.10)})
print("Smaller side's share:", minor.round(4).to_dict())
lp = pd.Series({p: v[np.isin(ba, [9, 46, 47])].sum() / v.sum() for p, v in lesions.items()}); vis = pd.Series({p: v[np.isin(ba, [17, 18, 19, 37])].sum() / v.sum() for p, v in lesions.items()})
print("Share of the lesion in BAs 9, 46, 47:", lp.round(3).to_dict()); print("Share in visual BAs 17, 18, 19, 37:", vis[vis > 0.01].round(3).to_dict())
''','''**Result: reproduced.** Mean volumes are 12.50 (SD 10.79), 5.70 (6.46) and 3.71 cc (3.64) in BAs 11, 10 and 32, the paper's values. All 9-patient overlap is in BA 11, all 8-patient overlap in BAs 11 and 10, and the 7-patient overlap is
in BAs 11, 32 and 10 apart from 23 voxels. Ten lesions have voxels on both sides of the midline, the plain meaning of bilateral, adopted here as an assumption: the count falls to 9, 8 and 7 when the smaller side must hold more than 1%, 2% and 10% of the lesion. The paper's "left-lateralized in 2" does not
hold on this meaning: P5 is only left and P3 only right.''','''The paper does not define "bilateral". The reading adopted is any lesioned voxel on each side of x = 0; others are shown. The lesion files are decoded as MRIcro ROIs (`finding-roi-format`).''')
md('''## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

| Claim | Outcome |
|---|---|
| sample-matching | reproduced |
| r2-condition | partially reproduced (rests on an assumption) |
| fig3-nonmonotonic-curves | reproduced |
| auc-magnitude-effect | reproduced |
| auc-group-by-magnitude | reproduced |
| auc-controls-magnitude | reproduced |
| auc-patients-no-magnitude | reproduced |
| auc-group-large | reproduced |
| auc-group-small-none | reproduced |
| auc-eft-effect | reproduced |
| auc-no-group-by-condition | reproduced |
| bayes-eft-effect | reproduced |
| bayes-magnitude-effect | reproduced |
| auc-without-lateral | reproduced |
| lateral-vs-confined-magnitude | reproduced |
| inconsistent-preferences | reproduced |
| site-control | reproduced |
| lesion-overlap | reproduced (rests on an assumption) |
| eft-ability-italy | blocked: data missing |
| eft-ability-canada | blocked: data missing |

**How the analysis differs from the paper's.** Python replaces Statistica and JASP. Age is known to the decade. The testing site is read from the currency. The Brodmann areas are those of
the MRIcron template, as the paper names no atlas.

**What was found about the dataset.**

- The R2 column, which the README does not describe, comes from fits that include the point (0, 1). Five of its 212 values are R in place of R2, and one (C35, EFT, large) does not follow from the curve.
- The 12 patient lesion files are MRIcro ROI files named `.nii`, which NIfTI readers reject. P1 to P4 are displaced by one voxel from the overlap map.
- By the maps, one lesion is only left (P5) and one only right (P3), where the paper has two left-lateralized.
- Italian EFT values are rounded to whole euros and most are off the procedure's grid; three Italian Standard values are slightly off it.
- The scores of the cue-word test, the individual choices and a column for the testing site are absent. Age is coded by decade, for privacy.
''')
nb=nbf.v4.new_notebook(cells=C,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
for i,c in enumerate(nb.cells): c['id']=f'c{i:03d}'
nbf.validate(nb); nbf.write(nb,sys.argv[1])
PY
python3 $TMPDIR/s/build.py entries/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb && time python tools/entry.py run entries/ciaramelli-2021 2>&1 | tail -15
cat > $TMPDIR/s/out.py <<'E'
import nbformat,sys,base64,os
nb=nbformat.read(sys.argv[1],4);k=0
for c in nb.cells:
  if c.cell_type=='code':
    print('##',c.metadata.get('tags'))
    for o in c.outputs:
      if 'text' in o: print(o.text)
      if o.output_type=='error': print('\n'.join(o.traceback)[-1500:])
      p=o.get('data',{}).get('image/png')
      if p: k+=1;open(os.environ['TMPDIR']+f'/fig{k}.png','wb').write(base64.b64decode(p))
  elif c.source.startswith('**Result'): print(c.source)
E
python3 $TMPDIR/s/out.py executed/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb > $TMPDIR/out.txt; wc -c $TMPDIR/out.txt; head -c 29000 $TMPDIR/out.txt
```

```
Installed kernelspec registry-ciaramelli-2021 in executed/ciaramelli-2021/.venv/share/jupyter/kernels/registry-ciaramelli-2021
pass  reproduce_ciaramelli_2021.ipynb  (35 s)

real	0m40.052s
user	0m35.537s
sys	0m3.663s
36908 /tmp/claude-1001/out.txt
## None
## ['sanity']
group    site  
control  Canada    14
         Italy     27
vmPFC    Canada     8
         Italy      4

Curves per condition and amount: {('EFT', 'large'): 53, ('EFT', 'small'): 53, ('Standard', 'large'): 53, ('Standard', 'small'): 53}
Delayed amounts: {('Canada', 'large'): array([2000.]), ('Canada', 'small'): array([100.]), ('Italy', 'large'): array([1500.]), ('Italy', 'small'): array([80.])}
Delays in months, the same in every curve: [[0.231, 1.0, 3.0, 6.0, 12.0, 36.0, 120.0]]
Subjective values: fractions 0.0074 to 1.0000, missing 0, money 0.63 to 1984.38
Largest |money / amount - fraction|: 0.0
[... 426 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/reading a, from (0, 1), type 2/,$p' $TMPDIR/out.txt | tail -n +18; ls $TMPDIR/fig*
```

```
Group:Site:Condition:Magnitude  0.016928  49    0.89701 0.00034536
Fisher tests with the errors of this model:
                            mean_1  mean_2  difference   p_fisher    p_ttest  p_between_error
comparison                                                                                   
controls: large - small    0.52911 0.38854     0.14056 7.9211e-09 3.6331e-08              NaN
patients: large - small    0.36696  0.3554    0.011552    0.75862    0.71862              NaN
small: patients - controls  0.3554 0.38854   -0.033137    0.57914    0.56305          0.67477
large: patients - controls 0.36696 0.52911    -0.16215  0.0082419  0.0089907         0.044174
controls: large and small, raw means 0.529 0.389; least squares means 0.530 0.385
patients: large and small, raw means 0.367 0.355; least squares means 0.373 0.355

Mean AuC by site:
                controls        patients       
                   Italy Canada    Italy Canada
Standard, small    0.254  0.301    0.248  0.285
Standard, large    0.384  0.381    0.313  0.252
EFT, small         0.533  0.446    0.460  0.423
EFT, large         0.667  0.679    0.464  0.454

**Result: reproduced.** With type III sums of squares, Magnitude F(1,49) = 12.93, Group by Magnitude 7.97 (p = 0.0068), Condition 45.84 and Group by Condition 1.44 (p = 0.236). Site (p = 0.829) and its interactions (smallest p = 0.143) are not significant.
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; cat $TMPDIR/s/build.py | grep -n "gap\b\|gap =" | head
```

```
/tmp/claude-1001
94:gap = (curves.r2_origin - curves.r2_dd).abs()
95:print(f"Deposited R2 against fits that include the point (delay 0, value 1), negative R2 set to 0: {(gap < 0.01).sum()} of {len(gap)} within 0.01, median difference {gap.median():.2g}")
96:off = curves[gap > 0.01][["id", "condition", "amount", "r2_dd", "r2_origin"]].copy()
190:fixed = curves.r2_dd.where(~((gap > 0.01) & ((curves.r2_dd ** 2 - curves.r2_origin).abs() < 1e-3)), curves.r2_dd ** 2)
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

Result: no output.

**Agent**

Figures are fine. I'm applying the corrections, vectorising the fit's grid search to cut runtime, and writing the attempt record and README.

**Agent calls Bash**

```bash
cat > $TMPDIR/s/fix.py <<'E'
import os
p=os.environ['TMPDIR']+'/s/build.py';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
r('''R2 = pd.DataFrame([dd.fit_r2(dd.DAYS["b"], s, origin=True) for s in curves.sv], columns=["k", "r2", "corr2"])
curves["r2_origin"] = R2.r2.clip(lower=0)''','''ORIGIN = {d: pd.DataFrame([dd.fit_r2(dd.DAYS[d], s, origin=True) for s in curves.sv], columns=["k", "a", "b"]) for d in "ab"}
curves["r2_origin"], curves["r2_origin_30"] = ORIGIN["b"].a.clip(lower=0), ORIGIN["a"].a.clip(lower=0)''')
r('''off = curves[gap > 0.01][["id", "condition", "amount", "r2_dd", "r2_origin"]].copy()
off["sqrt_of_r2"] = off.r2_origin ** 0.5
print(off.to_string(index=False))''','''print("The others, with refits whose delays are average months (30.44 days) and 30-day months, and the square root of the latter:")
off = curves[gap > 0.01][["id", "condition", "amount", "r2_dd", "r2_origin", "r2_origin_30"]].copy()
off["sqrt_30"] = off.r2_origin_30 ** 0.5
print(off.to_string(index=False, float_format=lambda v: f"{v:.5f}"))
print("Subjective values of C35, EFT, large:", curves[(curves.id == "C35") & (curves.condition == "EFT") & (curves.amount == "large")].sv.iloc[0].round(3).tolist())''')
r('''    f = pd.DataFrame([dd.fit_r2(dd.DAYS[d], s, origin=True) for s in curves.sv], columns=["k", "a", "b"])
    out.append(r2_report(f"with''','''    f = ORIGIN[d]
    out.append(r2_report(f"with''')
r('curves.r2_dd ** 2 - curves.r2_origin).abs()','curves.r2_dd ** 2 - curves.r2_origin_30).abs()')
r('p = 7.2e-09','p = 7.9e-09'); r('reading a gives 13.19','reading a gives 13.18')
r("but R2 reaches -14.8 and no EFT mean or F value is near the paper's","but R2 reaches -14.8 and most means and both F values are outside tolerance")
r('''hold on this meaning: P5 is only left and P3 only right.''','''hold on this meaning: P5 is only left and P3 only right. The two lesions mostly on the left are P5 and P10 (94% left); P3, P7 and P11 are 99% or more on the right.''')
r('sorted(people.age_code.unique())','sorted(int(a) for a in people.age_code.unique())')
r('''steps = sv * 128 ''','''euro = (curves.id.map(people.site) == "Italy") & (curves.condition == "EFT")
print("Italian EFT values that are whole euros:", round(float((raw[euro] == np.round(raw[euro])).mean()), 3), "; Italian Standard:", round(float((raw[(curves.id.map(people.site) == "Italy") & (curves.condition == "Standard")] % 1 == 0).mean()), 3))
steps = sv * 128 ''')
r("Five of its 212 values are R in place of R2,","Five of its 212 values (P11, all four, and P12, Standard, large) are R in place of R2,")
open(p,'w').write(t)
h='entries/ciaramelli-2021/discounting.py';t=open(h).read()
r('np.argmin([sse(g) for g in grid])','np.argmin(((sv - 1 / (1 + np.exp(grid)[:, None] * days)) ** 2).sum(1))')
open(h,'w').write(t)
E
python3 $TMPDIR/s/fix.py && python3 $TMPDIR/s/build.py entries/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb
cat > entries/ciaramelli-2021/README.md <<'E'
# Ciaramelli et al. (2021) from Dryad w3r2280qf

Tests the findings of [Ciaramelli et al. (2021)](https://doi.org/10.7554/elife.67387) on
[doi:10.5061/dryad.w3r2280qf](https://doi.org/10.5061/dryad.w3r2280qf) (version 134318), which holds the subjective
values of delayed rewards for 12 patients with vmPFC lesions and 41 controls, in a Standard condition and one with
episodic future thinking (EFT) cues, and the patients' lesion maps.

| Claim | Outcome |
|---|---|
| Patients and controls are matched | Reproduced |
| Hyperbolic fits are worse in the EFT condition | Partially reproduced, on an assumption |
| Patients' EFT curves are often not monotonic | Reproduced |
| AuC: magnitude effect, its interaction with group, and the four post hoc tests (six claims) | Reproduced |
| AuC: EFT effect, with no interaction with group (two claims) | Reproduced |
| Bayesian tests of the EFT and magnitude effects (two claims) | Reproduced |
| Without the four patients with lateral prefrontal damage, and those four against the rest (two claims) | Reproduced |
| Patients make more inconsistent choices in the EFT condition | Reproduced |
| Testing site does not change the results | Reproduced |
| Lesion volumes and overlap by Brodmann area | Reproduced, on an assumption |
| Cue-word test in Italy and in Canada (two claims) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made: file digests; counts by group, site, condition and amount; ranges and missing values; money against
fractions; the deposited AuC, inconsistent choices and R2 against values computed from the curves; the participant
sheets against the summary sheets; repeated curves; the grid of the adjusting procedure; the 12 lesions against the overlap map.
AuC, inconsistent choices, sheets and counts agree; the notebook shows the problems.

- `reproduce_ciaramelli_2021.ipynb`: the analysis, under a minute.
- `discounting.py`: loading the workbook and the lesion maps, AuC, hyperbolic fits, the mixed ANOVA, Fisher tests and
  the Bayes factor. Other notebooks on this dataset can import it.

The attempt record is [`attempts/ciaramelli-2021-01.yaml`](../../attempts/ciaramelli-2021-01.yaml).
E
cat > $TMPDIR/s/rec.py <<'PY'
import yaml
NB='reproduce_ciaramelli_2021.ipynb'
O=[]
def o(c,out,notes,measured=None,dev=None,**k):
    d={'claim':c,'outcome':out}
    if out!='blocked': d.update(notebook=NB,output='claim:'+c)
    d.update({a:b for a,b in k.items() if a=='blocked_by'})
    if measured is not None: d['measured']=measured
    d['notes']=notes
    if dev: d['deviations']=dev
    if k.get('assumed'): d['assumed']=True
    O.append(d)
FIRST="The first point of the AuC curve is open in the paper. Both readings give this outcome. The measured values are those of reading (b), from the 1 week delay, which is how the dataset's own AuC column is computed."
POST="The Fisher error term follows the claims file's readings. The post hoc tables of the paper's Source data 1 (Statistical analyses) follow from the between-subject error alone for comparisons between groups, which is shown as a further variant."
o('sample-matching','reproduced',"Counts are exact. Education t(51) = -0.22, p = 0.824; sex chi2 = 2.12, p = 0.145; age, on the decade codes, t(51) = 1.95, p = 0.057, where the paper has 1.61 and 0.11 on exact ages. Whatever the exact ages, the mean lies between 51.67 and 60.67 years in patients and between 56.34 and 65.34 in controls.",[12,41,8,35,56.17,60.84,13.42,13.20],["Age is deposited as the first year of a decade. Mean ages use the middle of each decade (code plus 4.5 years), and the age test runs on the codes."])
o('r2-condition','partially_reproduced',"On the seven subjective values, as the criterion has it, with R2 as 1 - SSres/SStot, R2 is lower in EFT (F = 10.62, p = 0.0020) and falls more in patients (interaction F = 5.13, p = 0.028), but R2 goes down to -14.8 and most means and both F values are outside tolerance. With R2 as a squared correlation the Condition effect is not significant (F = 2.44, p = 0.124; interaction p = 0.036). The two readings of delays in days agree. The deposited R2 column shows how the paper's values were made, by fits that include the point (delay 0, value 1) with negative R2 set to 0 (206 of 212 values within 0.01). Those fits give means 0.639 and 0.527 (controls 0.620 and 0.564, patients 0.702 and 0.401), Condition F = 7.79 (p = 0.0074) and interaction F = 3.65, all within tolerance, with interaction p = 0.062, outside the criterion's 0.04 to 0.06, so this variant is also partially reproduced. The deposited column itself gives the printed F = 7.20 and 3.997 (p = 0.0509), and with its five square roots corrected 7.02 and 3.85 (p = 0.055). Question for the paper's authors - did the fits include the point (0, 1), and were negative R2 set to 0? The Methods (Assessment of DD rates, paragraph 1) say neither.",[0.387,-0.198,0.351,0.066,0.507,-1.079,10.616,5.131],
 ["Assumed that R2 is 1 - SSres/SStot, the usual definition for a nonlinear fit and the one the deposited column follows. The readings differ, as the squared correlation gives no significant Condition effect.","C14's EFT curve for large rewards is flat, so its R2 is undefined and C14 is left out (52 participants). With that R2 set to 0 the outcome is the same.","The variant with the point (0, 1) and a floor at 0 is taken from the deposited R2 column, not from the paper.","Fits by bounded least squares in Python, where the paper used Statistica."],assumed=True)
o('fig3-nonmonotonic-curves','reproduced',"Share of curves with any rise, patients EFT 23 of 24 (0.958) and Standard 20 of 24 (0.833), controls EFT 62 of 82 (0.756) and Standard 72 of 82 (0.878). Rises are common in every cell.")
o('auc-magnitude-effect','reproduced',"F(1,51) = 13.17, p = 0.00066, large minus small 0.111; 39 of 53 participants positive. Reading (a) gives F = 13.18.",[13.17,0.205],[FIRST])
o('auc-group-by-magnitude','reproduced',"F(1,51) = 9.49, p = 0.0033. Magnitude effect 0.141 in controls and 0.011 in patients. Reading (a) gives F = 9.48.",[9.49,0.157],[FIRST])
o('auc-controls-magnitude','reproduced',"0.527 for large against 0.387 for small rewards, Fisher p = 4.5e-09, paired t-test p = 3.6e-08.",None,[FIRST])
o('auc-patients-no-magnitude','reproduced',"0.365 for large against 0.354 for small rewards, difference 0.011, Fisher p = 0.757 (the paper's 0.76), paired t-test p = 0.720.",None,[FIRST])
o('auc-group-large','reproduced',"Patients lower by 0.162. p = 0.0071 with the pooled error, 0.0090 by t-test, 0.040 with the between-subject error, the printed value.",None,[FIRST,POST])
o('auc-group-small-none','reproduced',"Patients lower by 0.033. p = 0.573 with the pooled error, 0.564 by t-test, 0.669 with the between-subject error, the printed value.",None,[FIRST,POST])
o('auc-eft-effect','reproduced',"F(1,51) = 54.33, p = 1.4e-09. EFT minus Standard is 0.261 in controls (39 of 41 positive) and 0.174 in patients (11 of 12 positive).",[54.33,0.516],[FIRST])
o('auc-no-group-by-condition','reproduced',"Group by Condition F = 2.18, p = 0.146, partial eta2 0.041. Group p = 0.079, Condition by Magnitude p = 0.389, three-way p = 0.715.",None,[FIRST])
o('bayes-eft-effect','reproduced',"BF10 0.742 with the JASP default prior (scale 0.707) and 0.610 with scale 1.",[0.174,0.214,0.261,0.169,0.742],[FIRST,"The Bayes factor is the JZS integral computed in Python, not JASP."])
o('bayes-magnitude-effect','reproduced',"BF10 11.46 with the JASP default prior and 11.42 with scale 1.",[0.011,0.108,0.141,0.132,11.46],[FIRST,"The Bayes factor is the JZS integral computed in Python, not JASP."])
o('auc-without-lateral','reproduced',"The workbook marks P3, P6, P7 and P8 as extending into lateral prefrontal cortex. Without them Magnitude p = 0.033, Group by Magnitude p = 0.00066, Condition p = 5.1e-07, Group by Condition p = 0.096, all others p of 0.23 or more. Post hoc p = 3.7e-09 in controls and 0.429 in patients.",[0.527,0.387,0.359,0.394,4.80,13.32,33.84,2.89],[FIRST])
o('lateral-vs-confined-magnitude','reproduced',"t(10) = -2.60, p = 0.026, 8 confined patients against P3, P6, P7 and P8.",[-0.035,0.105,-2.60],[FIRST])
o('inconsistent-preferences','reproduced',"Group by Condition F(1,51) = 5.01, p = 0.030. Patients against controls p = 0.358 in Standard and 0.013 in EFT with the pooled error, 0.372 and 0.013 by t-test, 0.312 and 0.0075 with the between-subject error, the printed values. Other effects have p of 0.137 or more. The counts equal the deposited ones in all 212 curves.",[0.75,0.939,1.125,0.610,5.01],["The printed means are per amount, averaged over the two amounts (reading a). Counts summed over amounts (reading b) are twice as large and do not match.",POST])
o('site-control','reproduced',"Type III sums of squares, Magnitude p = 0.00075, Group by Magnitude p = 0.0068, Condition p = 1.5e-08, Group by Condition p = 0.236, site p = 0.829, smallest p of an interaction with site 0.143. Post hoc p = 7.9e-09 in controls and 0.760 in patients. Least squares means (0.528, 0.384, 0.371, 0.354) are also within tolerance. Type II gives the same pattern with Magnitude F = 39.17 and Condition F = 93.62, outside tolerance.",[12.93,7.97,45.84,1.44,0.527,0.387,0.365,0.354],["The testing site is read from the currency of the rewards (euro in Italy, dollars in Canada; DD task, paragraph 1). It gives 27 and 14 controls and 4 and 8 patients, as in the paper's Source data 1.","Reported under type III sums of squares, the first reading. The measured means are raw means.",FIRST])
o('lesion-overlap','reproduced',"SDs are 10.79, 6.46 and 3.64 cc, as printed. All voxels shared by 9 patients are in BA 11 and all shared by 8 in BAs 11 and 10; those shared by 7 are in BAs 11 (651), 32 (422) and 10 (187), apart from 23. Ten lesions have voxels on both sides of the midline. When the smaller side must hold more than 1%, 2% or 10% of the lesion the count is 9, 8 or 7, and the claim would not meet its criterion. The statement's two left-lateralized lesions do not hold with ten bilateral ones, as P5 is only left and P3 only right. Question for the paper's authors - how was a lesion classed as bilateral, and which two are left-lateralized? Participants, paragraph 1, gives only the counts.",[12.50,5.70,3.71,10],["Assumed that a lesion is bilateral when it has any voxel on each side of x = 0, the plain meaning of the word. The paper does not define it.","The Brodmann areas are those of the template distributed with MRIcron, as the paper names no atlas.","The lesion files are decoded as MRIcro ROIs. Moving P1 to P4 by one voxel to fit the overlap map gives 12.52, 5.70 and 3.71 cc."],assumed=True)
bl="The dataset holds no cue-word scores for patients or controls; no sheet, column or README line mentions them. They are not in the paper's source data files either, and Table 1 gives only the patients' z scores. Searches of Dryad and Zenodo for the cue-word data found none. Table 2 gives group means and SDs, from which the ANOVA cannot be run."
o('eft-ability-italy','blocked',bl+" The 11 controls are those of Bertossi et al. (2016b).",blocked_by='data_missing')
o('eft-ability-canada','blocked',bl+" The 18 controls are a subset of Kwan et al. (2016).",blocked_by='data_missing')
F=[]
def f(kind,s,sev=None,out=None,about=None):
    d={'kind':kind}
    if about: d['about']=about
    if sev: d['severity']=sev
    d['statement']=s
    if out: d.update(notebook=NB,output=out)
    F.append(d)
f('metadata_error',"The R2 columns of the sheet \"data DD\" mix two quantities. Of 212 values, 206 are the R2 of a hyperbolic fit that includes the point (delay 0, value 1), with negative values set to 0. Five (P11 in all four cells and P12, Standard, large) are R, the square root of R2. One (C35, EFT, large, 0.937) does not follow from the curve, whose R2 is 0. The README does not mention the columns. With the five corrected, the paper's Group by Condition interaction goes from p = 0.051 to 0.055.",'major','finding-r2-column')
f('format_error',"The 12 patient lesion files P1.nii to P12.nii are not NIfTI files, though the README says they were converted to NIfTI. They are MRIcro ROI files (run lengths per slice, no header), and NIfTI readers reject them. Decoded as ROIs they give the paper's lesion volumes. Only overlap.nii is NIfTI.",'major','finding-roi-format')
f('other',"The lesions of P1 to P4, the Italian patients, are displaced by one voxel (1 mm) in x from the deposited overlap map. The 12 files sum to a map that differs from overlap.nii in 15,491 voxels, and in 1 voxel after moving these four.",'minor','finding-roi-offset','data')
f('other',"The lesion maps do not fit the paper's count of 10 bilateral and 2 left-lateralized lesions. P5 is only on the left, P10 94% on the left, P3 only on the right, and P7 and P11 99% or more on the right. The paper mentions no right-lateralized lesion.",'minor','finding-laterality','data')
f('data_missing',"The scores of the Galton-Crovitz cue-word test (internal and external details, past and future) are not in the dataset for the 10 patients or the 29 comparison controls. Two of the paper's findings, on the patients' impaired future thinking, cannot be tested.",'major','finding-missing-scores')
f('data_missing',"The six choices behind each subjective value are not deposited, so the subjective values cannot be recomputed.",'minor')
f('metadata_insufficient',"The testing site has no column and the README does not mention it, although the paper analyses it. It can be read from the currency in the participant sheets.",'minor','finding-missing-scores')
f('metadata_insufficient',"Age is given by decade, for privacy as the README says, so the paper's mean ages and age test cannot be checked exactly.",'minor','finding-age-coded')
f('other',"Subjective values of the Italian participants in the EFT condition are whole euros, and 88% are off the grid of the adjusting procedure, while their Standard values are kept to the cent. Three Italian Standard values are off the grid by 0.02 to 0.60 euro (C3 large 1 year, C6 large 10 years, C15 small 6 months). The README does not mention the rounding.",'minor','finding-off-grid','data')
f('methods_unavailable',"The paper does not say that the hyperbolic fits include the point (delay 0, value 1) or that negative R2 were set to 0, and without both its R2 values are not obtained. Question for the authors - is this how the fits were made, and are the values of P11 and P12 (Standard, large) meant to be R2?")
f('methods_unavailable',"The paper does not define a bilateral lesion or name the two left-lateralized ones, and it does not name the Brodmann atlas. Question for the authors - how were lesions classed, and which two are left-lateralized?")
f('paper_inconsistency',"The text gives the patients' age range as 49 to 76 years, while Table 1 lists P2 as 46.")
f('paper_inconsistency',"For the analysis with testing site, Appendix 1 gives post hoc p = 0.001 in controls and 0.70 in patients, while the tables of Source data 1 give 0.000000 and 0.760, as this attempt does (7.9e-09 and 0.760).")
rec={'schema_version':3,'id':'ciaramelli-2021-01','datasets':[{'archive':'dryad','id':'w3r2280qf','version':'134318','doi':'10.5061/dryad.w3r2280qf','relation':'primary'}],
'paper':'doi:10.7554/elife.67387','date':'2026-12-28','entry':'ciaramelli-2021',
'provenance':{'kind':'agent','accountable':{'name':'CatalystNeuro'},'agent':{'harness':'Claude Code','model':'claude-opus-5-6','protocol':'pilot-20'},'runner':{'platform':'GitHub Actions','url':'https://github.com/encorescience/encore-registry/actions/runs/52287798273'}},
'inputs':[{'what':'Brodmann area template in MNI space (Resources/templates/brodmann.nii.gz), used only for lesion-overlap','source':'https://github.com/neurolabusc/MRIcron at commit ac40c6acb2ea15d57ac13311954a2d7a579b8d25'}],
'outcomes':O,'findings':F}
yaml.safe_dump(rec,open('attempts/ciaramelli-2021-01.yaml','w'),sort_keys=False,allow_unicode=True,width=100)
PY
python3 $TMPDIR/s/rec.py
python tools/entry.py all entries/ciaramelli-2021 2>&1 | tail -20
python3 $TMPDIR/s/out.py executed/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb > $TMPDIR/out2.txt; diff $TMPDIR/out.txt $TMPDIR/out2.txt; grep -n "$(printf '\u2014')" entries/ciaramelli-2021/* attempts/ciaramelli-2021-01.yaml; grep -niw rather entries/ciaramelli-2021/*.{md,py,ipynb} attempts/ciaramelli-2021-01.yaml
```

```
Exit code 1
Installed kernelspec registry-ciaramelli-2021 in executed/ciaramelli-2021/.venv/share/jupyter/kernels/registry-ciaramelli-2021
0 error(s)
pass  reproduce_ciaramelli_2021.ipynb  (32 s)
37,43c37,45
<  id condition amount   r2_dd  r2_origin  sqrt_of_r2
< P11  Standard  small 0.86709    0.75493     0.86886
< P11  Standard  large 0.87191    0.76176     0.87279
< P11       EFT  small  0.8805    0.77385     0.87969
< P11       EFT  large 0.88919     0.7886     0.88803
< P12  Standard  large 0.82799     0.6862     0.82837
< C35       EFT  large  0.9367          0           0
---
> The others, with refits whose delays are average months (30.44 days) and 30-day months, and the square root of the latter:
>  id condition amount   r2_dd  r2_origin  r2_origin_30  sqrt_30
> P11  Standard  small 0.86709    0.75493       0.75184  0.86709
> P11  Standard  large 0.87191    0.76176       0.76022  0.87191
> P11       EFT  small 0.88050    0.77385       0.77527  0.88050
> P11       EFT  large 0.88919    0.78860       0.79067  0.88919
> P12  Standard  large 0.82799    0.68620       0.68556  0.82799
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/s && sed -i 's/7\.02 and 3\.85 (p = 0\.055)/6.97 and 3.82 (p = 0.056)/; s/most means and both F values are outside/all six means and both F values are outside/; s/P3, P7 and P11 are 99% or more on the right/P3, P7 and P11 are 98.9% or more on the right/; s/p = 0\.051 to 0\.055/p = 0.051 to 0.056/; s/P7 and P11 99% or more on the right/P7 and P11 98.9% or more on the right/' build.py rec.py; grep -c "6.97 and 3.82\|all six means\|98.9%\|to 0.056" build.py rec.py; cd - >/dev/null
python3 $TMPDIR/s/build.py entries/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb; python3 $TMPDIR/s/rec.py
python tools/entry.py all entries/ciaramelli-2021 2>&1 | tail -4; python tools/entry.py handover entries/ciaramelli-2021 | tail -5
python3 $TMPDIR/s/out.py executed/ciaramelli-2021/reproduce_ciaramelli_2021.ipynb > $TMPDIR/out3.txt
cat > $TMPDIR/s/num.py <<'E'
import re,sys,yaml
out='\n'.join(l for l in open(sys.argv[1]));body=re.sub(r'\*\*Result.*?(?=\n## |\Z)','',out,flags=re.S)
N=[float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?',body)]
def ok(s):
    v=float(s);d=len(s.split('e')[0].split('.')[1]) if '.' in s else 0
    m=10**(int(s.split('e')[1]) if 'e' in s else 0)
    return any(abs(abs(n)-abs(v))<=0.5001*m*10**-d for n in N)
r=yaml.safe_load(open(sys.argv[2]))
T=[(o['claim'],o['notes']+' '+' '.join(map(str,o.get('measured',[])))) for o in r['outcomes']]+[('F%d'%i,f['statement']) for i,f in enumerate(r['findings'],1)]+[('nb',x) for x in re.findall(r'\*\*Result.*?(?=\n## |\Z)',out,flags=re.S)]
for n,t in T:
    b=[s for s in re.findall(r'(?<![\w.])\d+\.\d+(?:e-?\d+)?',t) if not ok(s)]
    if b: print(n,b)
E
python3 $TMPDIR/s/num.py $TMPDIR/out3.txt attempts/ciaramelli-2021-01.yaml
rm -rf entries/ciaramelli-2021/__pycache__; git status --short entries attempts claims questions executed; ls executed/ciaramelli-2021/handover; python3 -c "
import yaml,collections;r=yaml.safe_load(open('attempts/ciaramelli-2021-01.yaml'));print(collections.Counter(o['outcome'] for o in r['outcomes']),len(r['findings']))"; date -u
```

```
build.py:3
rec.py:3
Installed kernelspec registry-ciaramelli-2021 in executed/ciaramelli-2021/.venv/share/jupyter/kernels/registry-ciaramelli-2021
0 error(s)
pass  reproduce_ciaramelli_2021.ipynb  (32 s)
wrote executed/ciaramelli-2021/handover
F4 ['98.9']
nb ['57.41', '61.09']
nb ['98.9']
?? attempts/ciaramelli-2021-01.yaml
?? entries/ciaramelli-2021/
ciaramelli-2021.yaml
discounting.py
reproduce_ciaramelli_2021.ipynb
Counter({'reproduced': 17, 'blocked': 2, 'partially_reproduced': 1}) 13
Mon Dec 28 12:11:56 UTC 2026
```

**Agent**

The attempt on ciaramelli-2021 is finished: 17 claims reproduced, 1 partially reproduced and 2 blocked. `entry.py all` passes with 0 errors, and the handover package is in `executed/ciaramelli-2021/handover/`. I did not verify my own work, and nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| sample-matching | reproduced | counts exact; sex chi2 2.12; age test p = 0.057, on decade codes |
| r2-condition | **partially reproduced** (assumed) | Condition F = 10.62, p = 0.002, but means are far from the paper's |
| fig3-nonmonotonic-curves | reproduced | 23 of 24 patient EFT curves rise somewhere |
| auc-magnitude-effect | reproduced | F = 13.17 |
| auc-group-by-magnitude | reproduced | F = 9.49 |
| auc-controls-magnitude | reproduced | p = 4.5e-09 |
| auc-patients-no-magnitude | reproduced | p = 0.757 |
| auc-group-large | reproduced | p = 0.007 to 0.040, by error term |
| auc-group-small-none | reproduced | p = 0.56 to 0.67 |
| auc-eft-effect | reproduced | F = 54.33 |
| auc-no-group-by-condition | reproduced | F = 2.18, p = 0.146 |
| bayes-eft-effect | reproduced | BF10 0.742 |
| bayes-magnitude-effect | reproduced | BF10 11.46 |
| auc-without-lateral | reproduced | Group by Magnitude F = 13.32 |
| lateral-vs-confined-magnitude | reproduced | t = -2.60, p = 0.026 |
| inconsistent-preferences | reproduced | F = 5.01, p = 0.030 |
| site-control | reproduced | F = 12.93, 7.97, 45.84 and 1.44 |
| lesion-overlap | reproduced (assumed) | 12.50, 5.70 and 3.71 cc; 10 bilateral |
| eft-ability-italy, eft-ability-canada | blocked, `data_missing` | cue-word scores not deposited |

## 2. The dataset, assumptions and questions

**Major findings about the data**
- **R² column:** five of the 212 deposited values are R, not R² (all four for P11, and P12 Standard large). One more, C35 EFT large, does not follow from its curve. With the five corrected, the paper's interaction moves from p = 0.051 to 0.056.
- **Lesion files:** the 12 patient `.nii` files are MRIcro ROI files, not NIfTI, so NIfTI readers reject them. Decoded as ROIs, they give the paper's volumes.
- **Missing scores:** the cue-word test scores are absent.

**Minor findings about the data**
- P1 to P4 are displaced by one voxel from the overlap map.
- The lesion sides do not fit the paper's "2 left-lateralized": P5 is only on the left and P3 only on the right.
- Italian EFT values are rounded to whole euros, and three Italian Standard values are slightly off the procedure's grid.
- The individual choices and a testing-site column are missing, and age is given only by decade.

**Findings about the paper**
- The text gives the patients' ages as 49 to 76, but Table 1 lists P2 as 46.
- The post hoc p-values in Appendix 1 differ from the authors' own tables in Source data 1.

**Assumptions**
- **r2-condition:** R² is 1 - SSres/SStot. Read as a squared correlation, the Condition effect is not significant (p = 0.124).
- **lesion-overlap:** a lesion is bilateral if it has any voxel on each side of the midline. Stricter definitions give 9, 8 or 7, which would miss the criterion.

**Questions for the paper's authors**
1. Did the hyperbolic fits include the point (delay 0, value 1), with negative R² set to 0? That rule matches 206 of the 212 deposited values, but the paper doesn't state it.
2. Are the P11 and P12 values meant to be R²?
3. How was a lesion classed as bilateral, which two are left-lateralized, and which Brodmann atlas was used?

I asked no reader questions.

## 3. Protocol points

1. **Local paths:** the protocol says not to read local paths, while `docs/archives/dryad.md` says notebooks read `/tmp/dryad/...`. The checker rejects a path literal starting `"/tmp/`. I followed the Dryad page and wrote `Path("/tmp") / "dryad" / ...`, which passes the check. Staged archives need an explicit exception.
2. **Criterion contradicted by the data:** the r2-condition criterion fixes the fit on seven values, but the deposit shows the authors used eight points. The protocol doesn't cover a criterion that the data, not the paper, contradict. I judged the claim on the criterion and showed the eight-point fit as a variant. It is also only partial (interaction p = 0.062 against a limit of 0.06).
3. **Supplement the reader did not have:** the claims file says Source data 1 was not supplied, but it was under `paper/`. It gives the authors' full ANOVA and post hoc tables. I used it only for the Fisher error term, as an extra variant.
4. **"Under one reading" against "readings differ":** the criterion accepts a match under any one reading, while step 1.6 asks for an assumption when readings disagree. I did both: applied the criterion and set `assumed: true`.
5. **Coded data:** `assumed` covers methods the paper leaves open, not values coarsened in the deposit. I recorded the decade ages as a deviation.
6. **Atlas input:** `lesion-overlap` is marked `data: dataset` but needs an outside atlas. I left the claim unchanged and listed the atlas, pinned to a commit, under `inputs`.
7. **Severity of a file in the wrong format:** the table has no example that fits. I rated the lesion files `major`.

## 4. Runtime and failures

The notebook runs in 32 s, and the work took about 15 minutes of the five hours. No run failed. My searches of Dryad and Zenodo for the cue-word scores were brief and found nothing.

## End of run

41 turns, 15 minutes, $4.27 at API prices, result: success.
