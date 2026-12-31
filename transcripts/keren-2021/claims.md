# keren-2021 · claims · run 52964105600

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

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
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; ls -la paper claims tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 30,
 "limit": 345
}
```

```
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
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
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,190p claims/fouke-2025.yaml
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json
```

```
# pmc.ncbi.nlm.nih.gov).
schema_version: 2
dataset:
  archive: dandi
  id: "001453"
paper: doi:10.1016/j.cub.2025.04.027
claims:
- id: stimulus-code-link
  kind: link
  statement: The dandiset's stimulus codes can be linked to the stimuli the paper names, using
    the paper's analysis code and the protocol file of its stimulus software, and the values
    computed through that link agree with those the paper's code printed.
  source: Data and Code Availability; the paper's Fig1-S1.ipynb at GitLab commit 33a5c29
  data: with_labels
  criterion: Records are matched by the integer stimulus code. The link holds (reproduced) when
    every code the analysis uses (0 to 7, 9, 10, 11, 13 and 20) occurs in the dandiset, and the
    species' median speeds for the nine whole-field stimuli computed here are within 10% of the
    values printed in Fig1-S1.ipynb for at least 14 of the 18 species and stimulus pairs. It is
    partially reproduced for 9 to 13 pairs and not reproduced below 9. The fish cannot be
    matched one to one, as no identifier links the dandiset's subjects to the code's folders;
[... 146 more lines not kept]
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
ls -la paper claims tools; wc paper/*.txt; head -c 3000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat papers/datasets/keren-2021.yaml; grep -n -A4 'keren' papers/keys.yaml | head; grep -L '^dataset:' $(ls -t claims/*.yaml|head -300) | head -3; grep -c . claims/keren-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.62051.txt",
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.62051.txt",
 "offset": 331
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; for f in *.docx; do echo "== $f"; python3 -I -c "
import zipfile,re,sys
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>','\n',x);x=re.sub(r'</w:p>',' ',x)
print(re.sub(r'<[^>]+>','',x))" $f; done; cd ..
```

```
== 10.7554-elife.62051.supp-elife-62051-supp1.docx

   |   | Training error  | Wilcoxon test  | Streaming prediction error  | Wilcoxon test  | 
  | Model  | Median  | iqr   | p value  | Median  | iqr   | p value  | 
Recency modelsimulation  | Primacy  | 0.0067  | 0.0028  | 1.70E-06  | 0.0091  | 0.0017  | 0.0034  | 
  | Recency  | 0.0062  | 0.0024  |   | 0.0083  | 0.0014  |   | 
Primacy modelsimulation  | Primacy  | 0.0059  | 0.0019  | 0.0014  | 0.0079  | 0.0022  | 6.10E-05  | 
  | Recency  | 0.0067  | 0.0022  |   | 0.0096  | 0.0039  |   | 
  |   |   |   |   |   |   |   | 
Supplementary File 1: Model parameters recovery analysis: results of fitting the Primacy and Recency models on simulated datasets as well as a statistical comparison between the two models in both the training errors and the streaming prediction errors. Note that only streaming prediction errors were used for model selection and we show the training errors for illustrative purposes.  
== 10.7554-elife.62051.supp-elife-62051-supp2.docx

Model name  | C  | E  | R  | 
Dynamic win probability  | C(t)  | ptHt+1-ptLt  | A(t) - E(t)  | 
No Certain term  | None  | Ht+Lt2  | A(t) - E(t)  | 
Outcome as expectation  | C(t)  | A(t-1)  | A(t) - E(t)  | 
Dynamic win probability and no Certain term  | None  | ptHt+1-ptLt  | A(t) - E(t)  | 
Supplementary File 2: The formulation of alternative variants of the Recency model.
[... 1 more lines not kept]
```

**Agent**

The paper and both supplements are complete, so I can write claims. Next I'll read the linked OSF code, listing files by name and opening scripts only, not the data.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,sys
def get(u):
    r=[]
    while u:
        d=json.load(urllib.request.urlopen(u,timeout=60)); r+=d['data']; u=d['links'].get('next')
    return r
def walk(u,p):
    for f in get(u):
        a=f['attributes']
        if a['kind']=='folder': print(p+a['name']+'/'); walk(f['relationships']['files']['links']['related']['href'],p+a['name']+'/')
        else: print(p+a['name'],a['size'],a['date_modified'],f['links']['download'])
def node(n):
    print('NODE',n)
    try: walk(f'https://api.osf.io/v2/nodes/{n}/files/osfstorage/','')
    except Exception as e: print(e)
    for c in get(f'https://api.osf.io/v2/nodes/{n}/children/'): node(c['id'])
for n in sys.argv[1:]: node(n)
E
python3 $TMPDIR/ls.py vw7sz; python3 $TMPDIR/ls.py g3u6n
```

```
<persisted-output>
Output too large (38.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b744229d-6565-4708-95e3-77e42e1c06e3/tool-results/bwf7w27lj.txt

Preview (first 2KB):
NODE vw7sz
Figure2_SourceData/
Figure2_SourceData/Random experiment data/
Figure2_SourceData/Random experiment data/30766_Mmi_RandomMturk.xlsx 34693 2020-08-22T07:15:59.255757 https://osf.io/download/5f40c62fbacde8013933d1ea/
Figure2_SourceData/Random experiment data/30763_Mmi_RandomMturk.xlsx 33618 2020-08-22T07:15:59.349525 https://osf.io/download/5f40c62ff5791500e2eae82a/
Figure2_SourceData/Random experiment data/30760_Mmi_RandomMturk.xlsx 34675 2020-08-22T07:15:59.546067 https://osf.io/download/5f40c62f746a8101141ac4e1/
Figure2_SourceData/Random experiment data/30772_Mmi_RandomMturk.xlsx 34516 2020-08-22T07:15:59.750431 https://osf.io/download/6qegr/
Figure2_SourceData/Random experiment data/30769_Mmi_RandomMturk.xlsx 34235 2020-08-22T07:16:00.169493 https://osf.io/download/xpez2/
Figure2_SourceData/Random experiment data/30781_Mmi_RandomMturk.xlsx 34007 2020-08-22T07:16:01.992038 https://osf.io/download/5f40c631bacde8012e345924/
Figure2_SourceData/Random experiment data/30787_Mmi_RandomMturk.xlsx 34090 2020-08-22T07:16:02.559103 https://osf.io/download/5f40c632bacde8013633d5cb/
Figure2_SourceData/Random experiment data/30775_Mmi_RandomMturk.xlsx 34607 2020-08-22T07:16:03.258267 https://osf.io/download/2e845/
Figure2_SourceData/Random experiment data/30784_Mmi_RandomMturk.xlsx 34569 2020-08-22T07:16:03.537170 https://osf.io/download/5f40c633f5791500e9ea668c/
Figure2_SourceData/Random experiment data/30778_Mmi_RandomMturk.xlsx 34487 2020-08-22T07:16:03.697002 https://osf.io/download/9gxqn/
Figure2_SourceData/Random experiment data/30790_Mmi_RandomMturk.xlsx 34344 2020-08-22T07:16:05.022022 https://osf.io/download/erby2/
Figure2_SourceData/Random experiment data/30796_Mmi_RandomMturk.xlsx 34597 2020-08-22T07:16:06.547305 https://osf.i
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b744229d-6565-4708-95e3-77e42e1c06e3/tool-results/bwf7w27lj.txt; grep -v 'Figure2_SourceData/.*xlsx' $f; echo; grep '/$' $f; grep -o 'Figure2_SourceData/[^/]*/' $f | sort | uniq -c
```

```
<persisted-output>
Output too large (54.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b744229d-6565-4708-95e3-77e42e1c06e3/tool-results/bflfsasee.txt

Preview (first 2KB):
NODE vw7sz
Figure2_SourceData/
Figure2_SourceData/Random experiment data/
Figure2_SourceData/Structured experiment data/
Figure2_SourceData/Structured-Adaptive experiment data/
Figure2_SourceData/Structured-Adaptive experiment data/10086_Mmi_3levels_2019-07-03_08h16.23.957.csv 24316 2020-08-22T07:36:54.196880 https://osf.io/download/5t6pz/
Figure2_SourceData/Structured-Adaptive experiment data/10076_Mmi_3levels_2019-06-27_15h13.15.728.csv 24253 2020-08-22T07:36:54.373709 https://osf.io/download/5f40cb16f5791500e2eaec57/
Figure2_SourceData/Structured-Adaptive experiment data/10019_Mmi_3levels_2019-06-27_14h15.52.989.csv 23709 2020-08-22T07:36:54.962423 https://osf.io/download/5f40cb16bacde8013933d790/
Figure2_SourceData/Structured-Adaptive experiment data/10005_Mmi_3levels_2019-06-21_11h23.26.943.csv 22210 2020-08-22T07:36:55.136038 https://osf.io/download/rsyp3/
Figure2_SourceData/Structured-Adaptive experiment data/10041_Mmi_3levels_2019-06-27_15h28.29.125.csv 24475 2020-08-22T07:36:55.160333 https://osf.io/download/5f40cb17f5791500e2eaec5c/
Figure2_SourceData/Structured-Adaptive experiment data/10050_Mmi_3levels_2019-06-27_16h42.49.852.csv 24370 2020-08-22T07:36:57.259529 https://osf.io/download/cwfp6/
Figure2_SourceData/Structured-Adaptive experiment data/10072_Mmi_3levels_2019-06-27_15h22.10.239.csv 24281 2020-08-22T07:36:57.772051 https://osf.io/download/5f40cb19bacde801223466ca/
Figure2_SourceData/Structured-Adaptive experiment data/10075_Mmi_3levels_2019-06-27_15h14.57.862.csv 23361 2020-08-22T07:36:58.241560 https://osf.io/download/5f40cb1af5791500e1eabce3/
Figure2_SourceData/Structured-Adaptive experiment data/10092_Mmi_3levels_2019-07-03_09h31.29.209.csv 23868 2020-08-22T07:36:58.737881 https://osf.io/download/5f40cb1af5791500
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b744229d-6565-4708-95e3-77e42e1c06e3/tool-results/bwf7w27lj.txt; grep -v 'Figure2_SourceData/.*\(xlsx\|csv\)' $f | cut -c1-260; grep -o 'Figure2_SourceData/[^/]*/' $f | sort | uniq -c
```

```
NODE vw7sz
Figure2_SourceData/
Figure2_SourceData/Random experiment data/
Figure2_SourceData/Structured experiment data/
Figure2_SourceData/Structured-Adaptive experiment data/
Figure4_SourceData/
Figure4_SourceData/3dMVM_MoodQ_EV_LTAvsRut+tlrc.HEAD 3961 2020-08-21T22:27:29.188027 https://osf.io/download/cepg9/
Figure4_SourceData/3dMVM_MoodQ_LTAw_06302019+tlrc.HEAD 19685 2020-08-21T22:27:29.421467 https://osf.io/download/n8ymk/
Figure4_SourceData/3dMVM_MoodQ_EV_LTAvsRut+tlrc.BRIK 583680 2020-08-21T22:27:39.036190 https://osf.io/download/qp9uy/
Figure4_SourceData/3dMVM_MoodQ_LTAw_06302019+tlrc.BRIK 7587840 2020-08-21T22:28:27.495072 https://osf.io/download/fh7qg/
Mood modeling code_Keren2020/
Mood modeling code_Keren2020/readme_keren2020.md 1610 2020-08-21T22:29:19.191274 https://osf.io/download/2jtwz/
Mood modeling code_Keren2020/tensorflow-rldm-models.zip 320550 2020-08-21T22:29:21.038698 https://osf.io/download/vtxf7/
Mood modeling code_Keren2020/mturk_preprocessing.ipynb 22467 2020-08-21T22:30:28.650103 https://osf.io/download/gxd8b/
Mood modeling code_Keren2020/mturk_rutledge_indiv.ipynb 66701 2020-08-21T22:30:28.653800 https://osf.io/download/72hce/
Mood modeling code_Keren2020/mturk_lta_indiv.ipynb 34555 2020-08-21T22:30:28.677420 https://osf.io/download/cuqtf/
Mood modeling code_Keren2020/mturk_analysis_of_streaming_errs.ipynb 30064 2020-08-21T22:30:28.667162 https://osf.io/download/yxn6a/
fMRI analysis code_Keren2020/
fMRI analysis code_Keren2020/afni_proc_MoodPrimacyKeren2020.txt 2163 2020-08-22T09:14:53.528853 https://osf.io/download/uhqdw/
fMRI analysis code_Keren2020/3dMVM_PreRate&PrimacyModel_Keren2020.txt 687 2020-08-26T12:44:36.708558 https://osf.io/download/mtgry/
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/osf && cd $TMPDIR/osf && for p in 2jtwz:readme.md vtxf7:m.zip gxd8b:pre.ipynb 72hce:rut.ipynb cuqtf:lta.ipynb yxn6a:errs.ipynb uhqdw:afni.txt mtgry:mvm.txt cepg9:contrast.HEAD n8ymk:lta.HEAD; do curl -sL -o ${p#*:} https://osf.io/download/${p%%:*}/ & done; wait
ls -la; cat readme.md; echo; echo =====; cat afni.txt; echo =====; cat mvm.txt; echo ====; unzip -l m.zip; mkdir z; unzip -q m.zip -d z
python3 -I - <<'E'
import re
for f in ['contrast.HEAD','lta.HEAD']:
    s=open(f,errors='replace').read()
    m=re.search(r'name\s*=\s*HISTORY_NOTE\s*count\s*=\s*\d+\s*(.*?)\n\s*\n',s,re.S); print(f,m and m.group(1)[:5000])
    m=re.search(r'name\s*=\s*BRICK_LABS\s*count\s*=\s*\d+\s*(.*?)\n',s,re.S); print(m and m.group(1)[:1500])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; cat > ../nb.py <<'E'
import json,sys
d=json.load(open(sys.argv[1]))
for i,c in enumerate(d['cells']):
    print(f'--[{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])); print('  OUT>',t[:300])
E
for n in pre lta; do echo "##### $n"; python3 -I ../nb.py $n.ipynb; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; for n in errs; do echo "##### $n"; python3 -I ../nb.py $n.ipynb; done
```

Result: the fetched text is not kept.

```
##### pre
--[0] code
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
%matplotlib inline
import os
--[1] code
dn = 'MMI_3blocks_DATA/Mturk/' # dir name
flist = np.array(os.listdir(dn))
sids = np.array([int(fn[:5]) for fn in flist])
subs_df = pd.DataFrame({'filename': flist}, index = sids)
subs_df = subs_df.sort_index()
#subs_df
--[2] code
import warnings
warnings.filterwarnings("error")
--[3] code
for sid, fn in subs_df.itertuples():
    tab = pd.read_csv(dn + fn)
[... 215 more lines not kept]
```

```
##### errs
--[0] markdown
# Comparison of Rutledge and LTA model, and investigation of inter-individual differences in prediction error
--[1] code
import numpy as np
from matplotlib import pyplot as plt
%matplotlib inline
import pandas as pd
from scipy.stats import pearsonr, spearmanr, wilcoxon, mannwhitneyu, iqr
--[2] code
ddir = 'mturk_results2/'
--[3] code
yarr = np.loadtxt(ddir + 'yarr_3b.txt')
rut_str_mses = np.loadtxt(ddir + 'RUT_3b_streaming_preds_MSEs.txt')
lta_str_mses = np.loadtxt(ddir + 'LTA_3b_streaming_preds_MSEs.txt')
rut_str_preds = np.loadtxt(ddir + 'RUT_3b_streaming_preds.txt')
lta_str_preds = np.loadtxt(ddir + 'LTA_3b_streaming_preds.txt')
rut_preds = np.loadtxt(ddir + 'RUT_3b_preds.txt')
lta_preds = np.loadtxt(ddir + 'LTA_3b_preds.txt')
rut_mses = np.loadtxt(ddir + 'RUT_3b_trMSEs.txt')
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; python3 -I ../nb.py rut.ipynb | cut -c1-600 | head -330
```

```
--[0] code
import numpy as np
from matplotlib import pyplot as plt
%matplotlib inline
import pandas as pd
import os
os.environ['CUDA_VISIBLE_DEVICES']=str(0)
--[1] code
!pip install /data/MLcore/tensorflow_rldm_models
  OUT> [31mInvalid requirement: '/data/MLcore/tensorflow_rldm_models'
It looks like a path. File '/data/MLcore/tensorflow_rldm_models' does not exist.[0m

--[2] code
import tensorflow_rldm_models
--[3] code
ts_3b = pd.read_csv('mturk.csv', index_col = 0)
--[4] code
inds_train = np.unique(ts_3b.subject_id.values)
--[5] code
inds_train
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; tail -5 readme.md; echo =====; cat afni.txt; echo; echo =====; cat mvm.txt; echo; echo ====; unzip -l m.zip | grep -v '\.git/' | tail -60; python3 -I - <<'E'
import re
for f in ['contrast.HEAD','lta.HEAD']:
    s=open(f,errors='replace').read()
    for k in ['HISTORY_NOTE','BRICK_LABS','BRICK_STATAUX','DELTA','DATASET_DIMENSIONS','TEMPLATE_SPACE']:
        m=re.search(r'name\s*=\s*'+k+r'\s*count\s*=\s*\d+\s*(.*?)(\n\s*\n|\Z)',s,re.S); print(f,k,m and m.group(1)[:3500])
E
```

```
* keren2020_code/mturk_lta_indiv.ipynb: Code for fitting the LTA model, both fitting on the entire data and in streaming prediction mode.
 * keren2020_code/mturk_analysis_of_streaming_errs.ipynb: Code for running statistical tests comparing the two models
 * keren2020_code/simulated_lta.csv: Synthetic data generated from the LTA model.

Free software: 3-clause BSD license
=====
#! /bin/tcsh
#This model was used to analyze the Structured-Adaptive task; time of events were saved in text files separated for each of the 3 task blocks; feedback times were parametrically modulated by trial-wise RPE values and Pre-rating mood times were parametrically modulated by the consecutive mood rating value.  

set subj = $1

cd ../$subj
pwd

afni_proc.py   	-subj_id $subj								\
		-out_dir $subj.out_folder_name						\
	       	-subj_curly								\
              	-dsets afni/OutBrick+orig.HEAD				\
		-scr_overwrite								\
		-tcat_remove_first_trs 4						\
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/osf; m=$(find z -name models.py | grep -v __MACOSX | head -1); echo $m; wc -l $m; grep -n 'class \|def ' $m; awk '/class EWMA_Reg_Group_Regularized/{p=1} p' $m | head -260
```

```
z/tensorflow-rldm-models/tensorflow_rldm_models/models.py
444 z/tensorflow-rldm-models/tensorflow_rldm_models/models.py
9:def variable_or_constant(dtype, shape, name, initializer, value):
20:class TFModel(object):
24:    Base class is abstract.
26:    def __init__(
43:    def fit(self, *args, **kwargs):
48:    def train(self):
96:    def digest(self):
99:    def ingest(self, *args, **kwargs):
102:    def recover_fits(self):
105:    def print_fitting_progress(self):
110:    def predict(self):
114:class TFRegression(TFModel):
119:    def __init__(self, l2p, *args, **kwargs):
123:    def fit(self, Xmat, Yvec):
129:    def create_graph(self, p, l2p, bt=None):
148:    def digest(self, Xmat, Yvec=None):
164:    def recover_fits(self):
171:    def predict(self, Xmat):
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 209,424p $TMPDIR/osf/z/tensorflow-rldm-models/tensorflow_rldm_models/models.py; cat $TMPDIR/osf/z/tensorflow-rldm-models/tensorflow_rldm_models/utils.py | head -110
```

```
class EWMA_Regression(TFModel):
    '''
    Exponentially weighted moving average regression models e.g. Rutledge
    '''
    def __init__(self, autoreg_order, burnin_time, neg_pen_const,
                 *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.autoreg_order = autoreg_order
        self.burnin_time = burnin_time
        self.shared = True
        self.neg_pen_const = neg_pen_const

    def fit(self, df, ids_sel, x_vars, y_var, time_var, id_var):
        self.x_vars = x_vars
        self.y_var = y_var
        self.time_var = time_var
        self.id_var = id_var
        self.nsubs = len(ids_sel)
        self.time_sel = np.sort(np.unique(df[time_var]))
        assert_allclose(self.time_sel, np.arange(len(self.time_sel)))
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s 'https://openneuro.org/crn/graphql' -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds003709\"){latestSnapshot{tag description{Name DatasetDOI} readme}}}"}' | cut -c1-5000; echo; curl -s https://api.osf.io/v2/registrations/g3u6n/ | python3 -c "
import json,sys
d=json.load(sys.stdin); print(json.dumps(d.get('data',d).get('attributes',d) if 'data' in d else d)[:7000])"; curl -s https://api.osf.io/v2/nodes/g3u6n/registrations/ | head -c 9000
```

**Agent calls Bash**

```bash
ls -t claims/*.yaml | xargs grep -l 'openneuro\|OSF' | head -5; sed -n 1,110p claims/hahn-2022.yaml
```

Result: the fetched text is not kept.

```
claims/zaimi-2018.yaml
claims/xiao-2024.yaml
claims/wimmer-2023.yaml
claims/watters-2026.yaml
claims/washington-2024.yaml
# Claims for Hahn, Bothe, Heib, Schabus, Helfrich & Hoedlmoser (2022), eLife 11:e66761,
# "Slow oscillation-spindle coupling strength predicts real-life gross-motor learning in
# adolescents and adults", doi:10.7554/elife.66761, on Dryad doi:10.5061/dryad.qfttdz0gh.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
# Amended 2026-12-28, in answer to a question (questions/hahn-2022.yaml): the criterion of
# fig3s2a-adolescent-wake-first-proficiency now takes every adolescent with a test after sleep,
# not only those with a third test.
#
# Text read: the version of record as served by Europe PMC (PMC8860438, open access JATS,
# flattened to paper/10.7554-elife.66761.txt): main text, Materials and methods, the legends of
# Figures 1 to 3 and of Figure 2-figure supplement 1 and Figure 3-figure supplements 1 to 4, and
# Supplementary file 1 (elife-66761-supp1.docx, Tables 1 to 8, flattened into the same text). No
# PDF was supplied, so the figures were not seen. The three display equations of "Parameterizing
# juggling performance" (slope, intercept, task proficiency) were lost in extraction; the
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > z.py <<'E'
import math
zs=[1.8480,2.7440,1.9973,3.0053,1.6613,1.8853,3.8266,3.4533,3.7146,3.5279,3.6773,3.6770,2.8559,3.9013,2.9306,3.2666,3.3039,3.3786,3.4159]
for n in range(10,90):
    m=n*(n+1)/4; s=math.sqrt(n*(n+1)*(2*n+1)/24)
    err=0
    for z in zs:
        w=z*s+m
        err=max(err,abs(w*2-round(w*2))/2/s)
    if err<0.0004: print(n,round(err,5),'max z',round((n*(n+1)/2-m)/s,4),'W',[round(z*s+m,2) for z in zs])
E
python3 z.py
curl -sL -m 50 https://api.elifesciences.org/articles/62051 -o el.json; python3 - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/el.json'))
def w(o):
    if isinstance(o,dict):
        if o.get('type') in('figure','image') or 'image' in o: 
            im=o.get('image'); 
            if im: print(o.get('label'),im.get('uri'),im.get('size'))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
print(list(d)[:40]); w(d.get('body',d))
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; for f in fig3-figsupp2 fig2 fig3 fig4 fig4-figsupp1 fig4-figsupp2; do curl -sL -m 50 -o $f.jpg "https://iiif.elifesciences.org/lax/62051%2Felife-62051-$f-v3.tif/full/1500,/0/default.jpg" & done; wait; ls -la *.jpg; python3 - <<'E'
import json,os,re
d=json.load(open(os.environ['TMPDIR']+'/el.json'))
def t(o):
    if isinstance(o,dict): return ' '.join(t(v) for k,v in o.items() if k in('text','content','items','title','caption','label','mathml'))
    if isinstance(o,list): return '\n'.join(t(x) for x in o)
    return str(o) if isinstance(o,str) else ''
s=re.sub(r'<[^>]+>','',t(d['decisionLetter'])+'\n#### RESPONSE\n'+t(d['authorResponse']))
open(os.environ['TMPDIR']+'/resp.txt','w').write(s); print(len(s))
for p in s.split('\n'):
    if re.search(r'streaming|n ?= ?56|fifty|excluded|mood change|effect size|3dMVM|alternative primacy|t_?max|t-test|Wilcoxon|baseline mood|20 ',p): print('>',p[:1500])
E
```

Result: the fetched text is not kept.

**Agent**

Useful: the author response says how the recovery data were simulated.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig3-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
echo $TMPDIR; grep -n -i 'group\b.*model\|questionnaire\|fMRI\|neural' $TMPDIR/resp.txt | cut -c1-900 | head -40
```

```
/tmp/claude-1001
3:The authors identify as their "baseline" model that proposed by Rutledge and colleagues, in which an important determinant of mood seems to be the reward prediction error - this is called the Recency model. They contrast it with a Primacy model, in which earlier events (in this case, aggregated and weighted experienced outcomes) play a more important role. They validate the model across different behavioural conditions, involving healthy participants and depressed patients. The conclusion is that the data are more consistent with their Primacy model, in other words a stronger weight of earlier events on reported mood. In the fMRI experiment they found that the weights of the Primacy model correlated with prefrontal activation across participants, while this was not the case for the Recency model.
10:This is a very interesting study whose goal is to determine what drives subjective mood over time during a reward-based decision making task. The authors report data from a series of online studies and one performed with fMRI. Participants played a well-established gambling task during which they had to select between a sure outcome and a 50:50 gamble, reporting momentary mood assessments throughout the game. The authors compared the performance of a number of models of how the mood ratings were generated.
11:The authors identify as their "baseline" model that proposed by Rutledge and colleagues, in which an important determinant of mood seems to be the reward prediction error - the authors call this Recency model. They contrast it with a Primacy model, where earlier events (in this case, average experienced outcomes) play a more important role. They validate the model across different behavioural conditions, involving healthy subjects, teenagers and depressive patients. The conclusion is that the data are more consistent with their Primacy model, in other words a higher weight of earlier events on reported mood. In the fMRI experiment they found that 
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig4-figsupp2.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n '105,111p' $TMPDIR/resp.txt; grep -n -i 'alternative.*model\|decay\|five' $TMPDIR/resp.txt | cut -c1-600 | tail -12; head -c 1500 docs/archives.md; grep -n -i osf docs/*.md | head
```

```
To address this point, we now explain the comparison of the regression coefficients we have conducted in more detail. In this analysis, we contrasted between the regression coefficients of the two models and showed that the activation in the prefrontal cortex was more strongly correlated to the individual expectation weights of the Primacy model versus the Recency model (with t = 5.00, p = 0.0017, peak at [11,49,9], and a cluster size of 529 voxels). We explain this analysis in more details in the figure legend, as follows:
On page 19 of the Results, Figure 4:
“A formal comparison between the relation of brain activation to the Primacy versus the Recency models, was conducted. We compared the regression coefficients of the correlation between participants’ brain activation and the Primacy expectation term weights, versus the regression coefficients of the relation to the Recency model expectation term (see Figure S5 for the two images before thresholding and before contrasting against each other)”
Although we strongly agree that a trial level correlation would be an interesting analysis, we believe the number of trials in our task is insufficient to allow us to test this question with sufficient rigor. We definitely agree that this question of the trial-level correlations will be important to study, as it might inform of a different resolution of such task-brain relations, e.g., temporal processes that occur across trials and within blocks. Although this is of great interest to us, it is unfortunately beyond the scope of our collected data. However, we believe that our current results answer a different but not less important question, namely the relation between the overall individual weight of the expectation term across the entire task and the overall neural activation along the 34 mood ratings.
9. Similar to point 6, it is hard to conclude much about the models from the fact that the Primacy model E beta (but not the Recency model E beta) correlates with BOLD re
[... 32 more lines not kept]
```

**Agent**

The evidence is complete, so I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'PY'
import yaml
HEAD = '''\
# Claims for Keren, Zheng, Jangraw, Chang, Vitale, Rutledge, Pereira, Nielson & Stringaris (2021),
# "The temporal representation of experience in subjective mood", eLife, doi:10.7554/elife.62051,
# on OpenNeuro ds003709.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record as served by PubMed Central (PMC8241441, JATS, flattened to
# paper/10.7554-elife.62051.txt): main text, Materials and methods, all legends, Tables 1 and 2;
# Supplementary file 1 (model recovery) and Supplementary file 2 (formulas of the Recency
# variants), both docx. No PDF was supplied. Three figures were viewed on the eLife site because
# the text lacks what they hold: Figure 3-figure supplement 2 (Equations S1 and S2), Figure 2 (the
# axes) and Figure 4-figure supplement 2. The published author response (eLife API, article 62051)
# was read for method details and is cited as "author response".
#
# Code read: OSF vw7sz (files dated 2020-08-21 to 2020-08-26; OSF gives no commit). It holds the
# modeling notebooks (mturk_preprocessing, mturk_lta_indiv for Primacy, called LTA there,
# mturk_rutledge_indiv for Recency, mturk_analysis_of_streaming_errs), the package
# tensorflow-rldm-models (TensorFlow 1), the afni_proc and 3dMVM scripts, and the two Figure 4
# images. Of those images only header fields were read (command history, sub-brick labels, degrees
# of freedom, grid), not voxel values. The code fits the online structured-adaptive sample only.
# There is no code for the Recency variants, the simulations, the mixed-effects models or the
# decay models. The preregistration (OSF g3u6n, registration uwt62) was read too.
# What the reader has seen of results outside the paper: the outputs printed in those notebooks
# (n = 80 online structured-adaptive; per-participant streaming MSE medians 0.0161 Recency and
# 0.0102 Primacy, one-sided Wilcoxon p = 8.2e-10), and the names and number of the behavioral files
# on OSF (69 random, 80 structured, 84 structured-adaptive). No behavioral file was opened. Of
# ds003709 only the title ("NIMH-CompyPsych MMI") and the readme, which points to the paper, were
# read.
#
# Data the paper used. Four samples, one gambling task (81 trials, 34 mood ratings, one rating
# every 2 to 3 trials; choose a certain amount or a 50/50 gamble between two values; outcome).
# - Online adults (Amazon Mechanical Turk): random task (n = 60 in the text; Table 2 prints n = 67
#   with 37 male and 32 female), structured task (n = 89), structured-adaptive task (n = 80; RPE
#   set in real time by a PI controller; three blocks of 27 trials, mood targets high, low, high).
#   Their trial values and ratings are on OSF vw7sz (Figure2_SourceData), so claims resting on them
#   are data elsewhere. The paper does not say that the CESD scores are there.
# - Lab-based adolescents, structured-adaptive task in a 3T GE MR750 scanner: n = 72 after
#   exclusions, 15.49 +- 1.48 years, 29 healthy and 43 with a depression diagnosis, MFQ scores.
#   EPI TR 2 s, 47 slices of 3 mm, 2.5 mm in-plane; T1 at 1 mm. This is the sample ds003709 is
#   meant to hold ("All the unprocessed neuroimaging data"). The paper does not say in words that
#   the behavioral data and the diagnosis and MFQ scores of the adolescents are deposited.
#   The brain analysis uses n = 56 of the 72.
#
# METHODS SHARED BY THE MODEL CLAIMS (cited in the criteria by these letters).
# M. Models. Recency (Equations 2, 6, 7): regressors C (certain amount when chosen, else 0), E
#   (mean of the two gamble values) and R = A - E, with E = R = 0 on trials where the certain
#   amount is chosen. Primacy (Equations 3, 7, 8): E is the mean of outcomes 1 to t-1, R = A - E, no
#   C, and no distinction between gambling and certain trials. E on trial 1 is 0 (code,
#   mturk_lta_indiv cell 5). The legend of Figure 1-figure supplement 1 describes E as including
#   the current trial; Equation 3 and the code do not, and are followed; the legend is a variant.
#   Variants of Recency (Equations 4, 5; Supplementary file 2): dynamic win probability, E = pH +
#   (1-p)L with p = (earlier wins + 5)/(earlier gambles + 10); no Certain term; outcome as
#   expectation, E = A(t-1), 0 on trial 1 as in the code for Primacy; both dynamic win and no
#   Certain. OPEN: whether E and R are 0 on certain trials in the variants. Readings: (i) yes, as
#   in the Recency model they modify (Equation 6); (ii) for the two models without C, no
#   distinction, as in Primacy.
# F. Fitting (Materials and methods, 2). Mood = M0 + sum over regressors of beta times the
#   exponentially discounted sum over trials 1 to t (discount gamma = logistic(xi)); betas >= 0;
#   squared error over the rated trials with t >= 11, plus 10 Var(xi) + 100 sum of Var(beta) over
#   participants. All participants of a sample are fitted together, on the entire sample (the 40%
#   subsample was a first pass, confirmed on the entire sample). Mood on a 0 to 1 scale (Figure 2B
#   axis; notebooks). Outcome values in points. Optimizer settings from the notebooks (15000
#   iterations, learning rate 5e-5, 40 parallel starts, best objective kept); any optimizer that
#   reaches the minimum of Equation 13 is a standard choice.
#   Code variant, to be shown: the package sums over the last 10 trials only (autoreg_order = 10)
#   and weights the current trial by gamma, not 1; the notebooks carry each rating forward to the
#   unrated trials and fit all of trials 11 to 80 counted from 0.
# S. Streaming prediction error. For each rating, fit F on the ratings before it, predict it, and
#   square the error (Results, comparison criteria; Figure 3 legend). "First 10 mood ratings being
#   discarded". OPEN: which ratings are kept. Readings: (i) ratings 11 to 34; (ii) ratings 15 to
#   34, if the 10 are discarded from the predictions that begin after the fourth rating (Figure 3
#   legend). Code variant: predictions from the second rated trial after trial 11 (Primacy
#   notebook); the Recency notebook as deposited predicts every fifth trial from 16 to 76.
# W. Test. One-sided Wilcoxon signed-rank test that the Primacy errors are smaller, p < 0.05
#   (Results, comparison criteria). OPEN: what a pair is. Readings: (a) one pair per participant,
#   each the mean squared error over the kept ratings (the Results say "tested across
#   participants"; the errors notebook does this); (b) one pair per rating position, each the
#   mean squared error over participants. Reading (b) is not stated by the paper. It is named
#   because every z-value of Table 1 is a value the signed-rank z (normal approximation, with
#   continuity correction) can take with 20 pairs, and with no other number of pairs from 10 to
#   89, in all five samples alike, and S(ii) keeps 20 ratings. The medians and
#   IQRs of Table 1 are then over the same pairs.
# J. Judging a Table 1 claim. The outcome of the tests is the one that readings W(a) and W(b)
#   give. If they differ, W(a), which the text states, is adopted as an assumption. Each printed median
#   counts as matched when it is within tolerance under any one reading of S and W, the same
#   reading for all medians of the claim.
#
# METHODS SHARED BY THE BRAIN CLAIMS.
# B1. Participant level (Materials and methods, 5; afni_proc script on OSF): first 4 TRs removed;
#   despike, slice timing, nonlinear warp to Talairach (TT_N27), motion correction, 2.5 mm grid,
#   6 mm blur, scaling to percent signal change; GAM regressors for choice (one per block),
#   expectation, outcome (one per block, modulated by RPE), rating, and the pre-rating interval
#   modulated by the mood rating that follows it; 6 motion regressors and polynomial drift;
#   censoring at 0.8 motion and 0.1 outlier fraction.
# B2. Group level: 3dMVM with the individual model weights as covariates. Primacy: gamma, m0, wLTE
#   (beta_E), wLTR (beta_R); Recency: gamma, m0, wCR, wEV (beta_E), wRPE, all entered together (3dMVM
#   script; image headers). The headers give 51 error degrees of freedom for Primacy, as n = 56
#   and 4 covariates do. Input is the pre-rating activation "across all trials", read as the
#   unmodulated coefficient (#0) of the pre-rating regressor. The script names it only as sub-brick
#   37 of a statistics file, so it is to be found by its label. Mask: voxels in the EPI masks of
#   90% of participants, read from the mask's name (gpEPImask.0.9).
#   Weights from fit F on the entire sample of 72 adolescents. OPEN: whether they were fitted on
#   72 or on the 56; both are readings.
# B3. Threshold: voxelwise p < 0.005/3 = 0.0017 and at least 100 voxels of 2.5 mm (Materials and
#   methods, Statistical significance). The t-test is two-sided (the 3dMVM t). OPEN: the
#   neighbourhood that joins voxels in a cluster; readings: faces touching (NN1), or faces and
#   edges (NN2).
# B4. OPEN: which 56 of the 72 were used, and why the others were left out. Nothing read says.
#   Readings: (a) all adolescents with usable task and imaging data; (b) those left after
#   removing participants with excessive censoring, for which the paper gives no limit.
#   Coordinates are Talairach with left and posterior negative (a frontal peak has y = +52).
# B5. "ACC and vmPFC": the paper names the AAL atlas for orientation. A cluster is in the region when
#   it overlaps the AAL anterior cingulum or medial orbital frontal labels; the choice of labels
#   is the reader's, a standard one.
'''
OSF='OSF vw7sz (https://osf.io/vw7sz), Figure2_SourceData'
C=[]
def tol(v): return float(f'{abs(v)*0.1:.3g}')
def ex(*a): return [dict(quantity=q,value=v,tolerance=tol(v) if t is None else t,**({'unit':u} if u else {})) for q,v,t,u in a]
def add(id,statement,source,quote=None,inferred=None,statistics=None,expected=None,criterion=None,elsewhere=None,data=None,depends=None):
    c=dict(id=id,statement=statement,source=source)
    if quote: c['quote']=quote
    if inferred: c['inferred']=inferred
    if statistics: c['statistics']=statistics
    if elsewhere: c['data']='elsewhere'; c['where']=elsewhere
    elif data: c['data']=data
    if depends: c['depends_on']=depends
    if expected: c['expected']=expected
    if criterion: c['criterion']=criterion
    C.append(c)

add('adolescent-sample','The lab-based sample comprised 72 adolescents (mean age 15.49 years, 55 female), of whom 43 met criteria for depression and 29 were healthy volunteers, with a mean MFQ score of 5.81.',
 'Materials and methods, 4. Testing the Primacy model across participant characteristics and neural signals, paragraph 1; Table 2',
 quote='n = 72, mean age ± SD = 15.49 ± 1.48, 76% females, mean depression score MFQ ± SD = 5.81 ± 5.98, n = 43 participants met diagnostic criteria for depression',
 expected=ex(('adolescents analysed',72,0,None),('mean age',15.49,None,'years'),('female adolescents',55,0,None),('adolescents with a depression diagnosis',43,0,None),('healthy adolescents',29,0,None),('mean MFQ score',5.81,None,None)),
 criterion='Counts and means over the participants analysed. The paper excluded five participants with incomplete data files and three who gave one fixed mood value for an entire block (same paragraph); counts are taken after these exclusions, and before them as a second reading if the dataset holds excluded participants. Counts have no tolerance; means have 10%.')

add('manipulation-unnoticed','Most adolescents did not notice that the win probability was rigged between blocks (65 of 72 unaware; mean unfairness rating 0.36 on a scale of 0 to 3).',
 'Materials and methods, 3. Testing the Primacy model across reward environments, The structured-adaptive task, last paragraph',
 quote='most participants (90%, 65/72) were unaware of the manipulation (in a scale between 0 and 3, the average rating for whether the task was unfair was 0.36 ± 0.69 SD with 7/72 subjects indicating',
 expected=ex(('participants unaware of the manipulation',65,None,None),('mean rating of whether the task was unfair',0.36,None,None)),
 criterion="Aware means a rating of 'agree' or 'strongly agree', read as 2 or 3 on the 0 to 3 scale; all others are unaware. The paper does not name the sample; the denominator of 72 is that of the lab-based adolescents.")

base=' OPEN, the measure of baseline mood. Readings are (a) the first mood rating of the task ("initial mood" in the same sentence), (b) the fitted M0 of the Primacy model, which Materials and methods, 1 calls the participant\'s baseline mood.'
corr=' OPEN, the kind of correlation ("CC"). Readings are Pearson and Spearman.'
add('baseline-mood-mfq','In adolescents, baseline mood ratings correlate negatively with depressive symptoms on the MFQ (CC = -0.62).',
 'Results, The Primacy and Recency models of mood, paragraph 1',
 quote='a significant correlation between baseline mood ratings and participant’s depressive symptom scores (with Mood and Feelings Questionnaire [MFQ] measure in adolescent sample: CC = −0.62, p = 2.62e-8, CI = [−0.75,–0.44]',
 statistics=[dict(test='correlation (kind not named)',statistic='CC = -0.62',p=2.62e-8,ci=dict(low=-0.75,high=-0.44),n='adolescent sample')],
 expected=ex(('correlation of baseline mood with MFQ score',-0.62,0.18,None)),
 criterion='Across adolescents, the correlation of baseline mood with MFQ score, two-sided. Reproduced when, under one reading, it is negative with p < 0.05 and lies inside the printed interval (-0.75 to -0.44; the tolerance is the wider half of that interval, and the interval decides). Partially reproduced when it is negative with p < 0.05 but outside the interval.'+base+corr)

add('baseline-mood-cesd','In adults, baseline mood ratings correlate negatively with depressive symptoms on the CESD (CC = -0.69).',
 'Results, The Primacy and Recency models of mood, paragraph 1',
 quote='with Center for Epidemiologic Studies Depression [CESD] measure in adult sample: CC = −0.69, p = 7.12e-13, CI = [−0.79,–0.56]',
 statistics=[dict(test='correlation (kind not named)',statistic='CC = -0.69',p=7.12e-13,ci=dict(low=-0.79,high=-0.56),n='adult sample')],
 elsewhere=OSF+'; the paper does not say whether the CESD scores are deposited',
 expected=ex(('correlation of baseline mood with CESD score',-0.69,0.13,None)),
 criterion='As baseline-mood-mfq, across adults, with the printed interval -0.79 to -0.56 deciding. OPEN, which adult sample. Readings are the structured-adaptive sample (the one compared with the adolescents under Results, age groups) and the three online samples pooled.'+base+corr)

add('baseline-mood-healthy-vs-depressed','The mean initial mood of healthy adolescents is higher than that of adolescents diagnosed with depression.',
 'Results, The Primacy and Recency models of mood, paragraph 1',
 quote='the mean initial mood of healthy was also significantly higher than of depressed, t = −3.36, df = 69, p = 0.0012, Cohen’s d effect size = 0.97',
 statistics=[dict(test='two-sided t-test',statistic="t(69) = -3.36, Cohen's d = 0.97",p=0.0012,n='healthy and depressed adolescents, 71 by the degrees of freedom')],
 expected=ex(('absolute t of healthy against depressed',3.36,None,None),("Cohen's d",0.97,None,None)),
 criterion="Two-sided (Materials and methods, Statistical testing) independent-samples t-test of initial mood between diagnostic groups (KSADS diagnosis). Reproduced when healthy is higher with p < 0.05 and t is within tolerance under one reading; partially reproduced when only the direction and significance hold. Cohen's d is reported. For groups of 29 and 43, t = 3.36 corresponds to a pooled-SD d of about 0.8, so a d outside tolerance with a matching t does not lower the outcome. The printed 69 degrees of freedom imply one participant fewer than 72; the paper does not say who."+base)

# --- mood by environment
lme=' Linear mixed-effects model (nlme in R), mood ~ t + t^2 + (t + t^2 | subject), t the trial index, over the rated trials (Equation 17); significant at p < 0.05.'
units=' OPEN, the units of the coefficients. The Methods give t as the trial index; readings of the mood scale are 0 to 1 (Figure 2B axis) and 0 to 100 (preregistration), and the index may be of trials (Methods) or of ratings (Figure 2B axis). A coefficient is matched when it is within tolerance under one combination.'
es=' OPEN, the "effect size [mean +- SD]" of mood change, which neither the paper nor its code defines. Readings, all the reader\'s, per participant and then averaged, are the last minus the first rating of the {w} divided by (a) the standard deviation of that participant\'s ratings in the {w}, (b) the standard deviation across participants of the first rating.'
add('random-mood-declines','In the random environment mood declines linearly over the task, with no quadratic effect of time.',
 'Results, Random environment, paragraph 1; Figure 2B, left',
 quote='with a significant effect of linear time, but not squared time, on mood in a linear mixed-effects model: β t i m e = -0.31, SE = 0.11, p = 0.006; β t i m e 2 = 0.0009, SE = 0.002, p>0.05, and mood change effect size [mean ± SD] = -0.93 ± 1.70',
 statistics=[dict(about='linear time',test='linear mixed-effects model',statistic='beta = -0.31, SE = 0.11',p=0.006,n='60 participants'),
  dict(about='squared time',test='linear mixed-effects model',statistic='beta = 0.0009, SE = 0.002',p=0.05,p_relation='>',n='60 participants')],
 elsewhere=OSF+', Random experiment data',
 expected=ex(('coefficient of linear time',-0.31,0.22,None),('mean mood change effect size',-0.93,None,None)),
 criterion=lme.strip()+' Reproduced when linear time is negative with p < 0.05, squared time has p >= 0.05 and the linear coefficient matches; partially reproduced when the signs and significance hold but the coefficient does not match, or only the linear effect holds. The tolerance of the coefficient is 1.96 times its printed SE. The effect size is reported and does not decide.'+units+es.format(w='task')+' The text gives n = 60 and Table 2 n = 67.')
add('structured-mood-fluctuates','In the structured environment mood changes with time, with significant linear and squared effects, rising in the first block and falling in the second and third.',
 'Results, Structured environment, paragraph 1; Figure 2B, middle',
 quote='with a significant effect of time, both linear and squared, on mood in a linear mixed-effects model: β t i m e = -0.02, SE = 0.006, p<0.0001; β t i m e 2 = 0.0004, SE = 0.0001, p = 0.009, and an effect size per block of [mean ± SD]: 0.56 ± 1.90, –1.42 ± –1.42, –0.55 ± –0.55',
 statistics=[dict(about='linear time',test='linear mixed-effects model',statistic='beta = -0.02, SE = 0.006',p=0.0001,p_relation='<',n='89 participants'),
  dict(about='squared time',test='linear mixed-effects model',statistic='beta = 0.0004, SE = 0.0001',p=0.009,n='89 participants')],
 elsewhere=OSF+', Structured experiment data',
 expected=ex(('coefficient of linear time',-0.02,0.012,None),('coefficient of squared time',0.0004,0.0002,None),('mean effect size, block 1',0.56,None,None),('mean effect size, block 2',-1.42,None,None),('mean effect size, block 3',-0.55,None,None)),
 criterion=lme.strip()+' Reproduced when linear time is negative and squared time positive, each with p < 0.05, and the mean change within blocks 1, 2 and 3 is positive, negative and negative. Partially reproduced when only the model effects hold. Coefficient tolerances are 1.96 times the printed SE. The match of the coefficients and effect sizes is reported and does not decide, as their definitions are open. The SDs printed for blocks 2 and 3 repeat the means with their minus signs and are taken as misprints.'+units+es.format(w='block'))
add('adaptive-mood-fluctuates','In the structured-adaptive environment mood changes with time, with significant linear and squared effects, rising in the first block, falling in the second and rising in the third.',
 'Results, Structured-adaptive environment, paragraph 1; Figure 2B, right',
 quote='a significant effect of time, both linear and squared, on mood in a linear mixed-effects model: β t i m e = -0.04, SE = 0.004, p<0.0001; β t i m e 2 = 0.001, SE = 0.0001, p<0.0001, and an effect size per block of [mean ± SD]: 0.92 ± 1.60, –1.75 ± 1.10, 1.45 ± 1.70',
 statistics=[dict(about='linear time',test='linear mixed-effects model',statistic='beta = -0.04, SE = 0.004',p=0.0001,p_relation='<',n='80 participants'),
  dict(about='squared time',test='linear mixed-effects model',statistic='beta = 0.001, SE = 0.0001',p=0.0001,p_relation='<',n='80 participants')],
 elsewhere=OSF+', Structured-Adaptive experiment data',
 expected=ex(('coefficient of linear time',-0.04,0.008,None),('coefficient of squared time',0.001,0.0002,None),('mean effect size, block 1',0.92,None,None),('mean effect size, block 2',-1.75,None,None),('mean effect size, block 3',1.45,None,None)),
 criterion=lme.strip()+' Reproduced when linear time is negative and squared time positive, each with p < 0.05, and the mean change within blocks 1, 2 and 3 is positive, negative and positive. Partially reproduced when only the model effects hold. Coefficient tolerances are 1.96 times the printed SE. The match of the coefficients and effect sizes is reported and does not decide, as their definitions are open.'+units+es.format(w='block'))
add('adaptive-largest-mood-change','The structured-adaptive environment produces the largest changes in mood of the three environments.',
 'Results, Structured-adaptive environment, paragraph 1; Figure 2B',
 quote='We found that this experimental setup leads to the largest changes in mood as can be seen in the rightmost panel of Figure 2B',
 elsewhere=OSF, depends=['random-mood-declines','structured-mood-fluctuates','adaptive-mood-fluctuates'],
 criterion='The paper reports no test between environments. Its support is the effect sizes, so the claim is reproduced when, under every reading of the effect size named in the three claims it depends on, the absolute mean effect size of the structured-adaptive task exceeds that of the structured task in each of the three blocks, and its largest block value exceeds the absolute effect size of the random task. Partially reproduced when this holds in two blocks, or under one reading only.')

# --- models
VN=['Recency with dynamic win probability','Recency without a Certain term','Recency with outcome as expectation','Recency with both dynamic win and no Certain']
T={'random':(.0165,[(.0171,1.8480,.0323),(.0170,2.7440,.0030),(.0176,1.9973,.0229),(.0187,3.0053,.0013),(.0171,2.7440,.0030)]),
'structured':(.0088,[(.0097,1.6613,.0483),(.0090,1.8853,.0297),(.0109,3.0053,.0013),(.0141,3.8266,.0001),(.0090,1.8853,.0290)]),
'adaptive':(.0137,[(.0160,3.4533,.0003),(.0171,3.7146,.0001),(.0189,3.5279,.0002),(.0179,3.6773,.0001),(.0172,3.6770,.0001)]),
'adolescent':(.0066,[(.0077,3.4533,.0003),(.0079,2.8559,.0021),(.0094,3.9013,0.0),(.0093,3.6773,.0001),(.0079,2.9306,.0017)]),
'depressed':(.0043,[(.0072,3.2666,.0005),(.0075,3.3039,.0004),(.0074,3.3786,.0003),(.0089,3.9013,0.0),(.0086,3.4159,.0003)])}
I={'random':('in the random environment','Results, Random environment, paragraph 2; Table 1, Random task; Figure 3','Comparing the Primacy versus the different Recency models, we found that the Primacy model outperformed each of the Recency models on the streaming-prediction criterion',OSF+', Random experiment data','60 online adults',''),
'structured':('in the structured environment','Results, Structured environment, paragraph 2; Table 1, Structured task; Figure 3','Comparing the Primacy versus the different Recency models, we found that the Primacy model outperformed each of the Recency models on the streaming prediction criterion',OSF+', Structured experiment data','89 online adults',''),
'adaptive':('in the structured-adaptive environment (online adults)','Results, Structured-adaptive environment, paragraph 2; Table 1, Structured adaptive; Figure 3','Comparing the Primacy versus the different Recency models, we found that the Primacy model outperformed each of the Recency models on the streaming prediction criterion',OSF+', Structured-Adaptive experiment data','80 online adults',''),
'adolescent':('in the lab-based adolescent sample','Results, Primacy versus Recency models across different age groups, paragraph 2; Table 1, Adolescents lab-based; Figure 3','We found that the Primacy model outperformed the different Recency models in both the online adult and the lab-based adolescent samples',None,'lab-based adolescents, 72 in the text',' OPEN, who is in this row of Table 1. Readings are all 72 adolescents (the Results give the adolescent sample as n = 72, and the table title says the sample includes depressed participants) and the 29 healthy ones (the row stands beside a separate row for the depressed). The table title says 40% were diagnosed as depressed, while the Methods give 43 of 72 (60%).'),
'depressed':('in the adolescents diagnosed with depression','Results, Primacy versus Recency models across different diagnostic groups, paragraph 2; Table 1, Depressed adolescents; Figure 3','Comparing the Primacy model versus the different Recency models in the depressed adolescent sample, we found that the Primacy model outperformed each of the Recency models',None,'43 adolescents with a depression diagnosis',' Participants are the 43 adolescents with a diagnosis of major depressive disorder. OPEN, whether the group-regularized fit was made on these 43 alone or on all 72 and the 43 then selected; both are readings.')}
for k,(p0,r) in T.items():
    w,src,q,els,n,x=I[k]
    st=lambda a,z,p: dict(about=a,test='one-sided Wilcoxon signed-rank test on streaming prediction errors',statistic=f'z = {z:.4f}',p=p,n=n)
    add(f'{k}-primacy-beats-recency',f'The Primacy model predicts mood ratings with a smaller streaming prediction error than the Recency model {w}.',src,quote=q,
     statistics=[st('Primacy against Recency',r[0][1],r[0][2])],elsewhere=els,
     expected=ex(('median streaming MSE, Primacy',p0,None,None),('median streaming MSE, Recency',r[0][0],None,None)),
     criterion='Models as in M, fitted as in F, streaming error as in S, test as in W, judged as in J (header of this file, with citations). Reproduced when the Primacy errors are smaller with p < 0.05 and both medians match. Partially reproduced when the test holds but the medians do not match. Not reproduced when the test does not hold.'+x)
    add(f'{k}-primacy-beats-recency-variants',f'The Primacy model also has a smaller streaming prediction error than each of four variants of the Recency model {w}.',src.replace('Figure 3','Figure 3B') ,quote=q,
     statistics=[st('Primacy against '+v,z,p) for v,(m,z,p) in zip(VN,r[1:])],elsewhere=els,
     expected=ex(('median streaming MSE, Primacy',p0,None,None),*[('median streaming MSE, '+v,m,None,None) for v,(m,z,p) in zip(VN,r[1:])]),
     criterion='Models as in M (Equations 4 and 5; Supplementary file 2), including both readings of the certain trials; fitted as in F, streaming error as in S, test as in W, judged as in J (header of this file, with citations). Reproduced when the Primacy errors are smaller with p < 0.05 against all four variants and the medians match. Partially reproduced when all four tests hold but medians do not match, or when two or three of the tests hold.'+x)

add('age-no-group-difference-in-mood','The strength of mood changes in the structured-adaptive task does not differ between the online adults and the lab-based adolescents.',
 'Results, Primacy versus Recency models across different age groups, paragraph 1',
 quote='We found no differences in the strength of the mood changes by age group (no significant group effect on mood in a linear mixed-effects model: F(152,1) = 2.35, p = 0.12',
 statistics=[dict(test='linear mixed-effects model, group effect',statistic='F(152,1) = 2.35',p=0.12,n='80 adults and 72 adolescents')],
 data='with_inputs',
 criterion='A claim of absence, judged on the paper\'s test, the group effect on mood in a linear mixed-effects model at p < 0.05. The model is that of Equation 17 with group added as a fixed effect, mood ~ t + t^2 + group + (t + t^2 | subject). Reproduced when the group effect has p >= 0.05; not reproduced when p < 0.05. The size of the effect is given either way. The formula with group is not printed; adding a main effect is what "group effect on mood" describes. The group by time interactions, which would test the strength of the change more directly, are shown as a variant. The adult data are on OSF vw7sz (Figure2_SourceData, Structured-Adaptive experiment data).')
add('diagnosis-no-group-difference-in-mood','The strength of mood changes does not differ between healthy and depressed adolescents once baseline mood is controlled for.',
 'Results, Primacy versus Recency models across different diagnostic groups, paragraph 1',
 quote='when controlling for the difference in baseline mood, there was no significant group effect on mood in a linear mixed-effects model: F(70,1) = 0.77, p = 0.38',
 statistics=[dict(test='linear mixed-effects model, group effect, controlling for baseline mood',statistic='F(70,1) = 0.77',p=0.38,n='29 healthy and 43 depressed adolescents')],
 criterion='A claim of absence, judged on the paper\'s test, the group effect on mood in a linear mixed-effects model with baseline mood controlled, at p < 0.05. The model is that of Equation 17 with diagnosis and baseline mood added as fixed effects, mood ~ t + t^2 + group + baseline + (t + t^2 | subject), baseline being the first mood rating. Reproduced when the group effect has p >= 0.05; not reproduced when p < 0.05. The size of the effect is given either way. The formula is not printed. Subtracting the baseline from each rating, and the group by time interactions, are shown as variants.')
add('high-risk-adults-primacy-beats-recency','In adults at high risk for depression (CESD above 16) the Primacy model has lower errors than the Recency model.',
 'Results, Primacy versus Recency models across different diagnostic groups, paragraph 2',
 quote='n = 28 participants with CESD scores above 16, being the cutoff for high risk for depression, showed significantly lower MSEs for the Primacy against the Recency model in a Wilcoxon test with p<0.001',
 statistics=[dict(test='Wilcoxon test',p=0.001,p_relation='<',n='28 adults with CESD above 16')],
 elsewhere=OSF+'; the paper does not say whether the CESD scores are deposited',
 expected=ex(('adults with CESD above 16',28,None,None)),
 criterion='Models as in M, fitted as in F, streaming error as in S, test as in W (header of this file, with citations), in adults with CESD > 16. Reproduced when the Primacy errors are smaller with p < 0.05 and the number of participants matches; the printed bound of 0.001 is compared and reported. If readings W(a) and W(b) differ, W(a) is adopted as an assumption. OPEN, which adult sample the 28 come from. Readings are the structured-adaptive sample and the three online samples pooled; the count of 28 tells them apart.')
add('primacy-beats-decay-models','The Primacy model has lower streaming prediction errors than five alternative models whose expectation term has a decay parameter and a limited number of previous outcomes.',
 'Results, Primacy versus Recency models across different diagnostic groups, paragraph 3; Figure 3-figure supplement 2',
 quote='Comparing five such alternative models showed that the Primacy model outperformed these models too (significantly lower streaming prediction errors for the Primacy model in a Wilcoxon test with p<0.001)',
 statistics=[dict(test='Wilcoxon test on streaming prediction errors',p=0.001,p_relation='<')],
 elsewhere=OSF,
 criterion='Expectation as in Figure 3-figure supplement 2A, E_t = (1/t_max) times the sum over i from t-t_max+1 to t of w_i A_i, with w_i = tau^i divided by the sum of tau^j over the same trials (Equations S1 and S2); the rest as for Primacy (M), with F, S and W (header of this file). OPEN, and able to change the outcome, are the decay and t_max of the five models and the sample. The paper gives three examples only (Figure 3-figure supplement 2B, gamma 0.8, 0.78 and 0.76 with decay 0.01, 0.05 and 0.1, over 30 previous trials), and does not say how "decay" relates to tau. Readings of the decay are tau = 1 - decay and tau = exp(-decay), with t_max = 30, or all earlier trials where there are fewer. Readings of the sample are each of the three online samples and the adolescents. Reproduced when the Primacy errors are smaller with p < 0.05 against every one of the three printed models under all readings; partially reproduced when against some. The Discussion says the Primacy model was "superior or statistically indistinguishable" against alternative primacy models, which is weaker than this sentence.')
add('primacy-expectation-weight-exceeds-rpe-weight','In the fitted Primacy model the coefficients of the expectation term are larger than those of the RPE term.',
 'Discussion, paragraph beginning "Our results demonstrate that the Primacy model is superior"',
 quote='when fitting the Primacy model the coefficients of the expectation term were significantly larger than the coefficients of the RPE term (which include recency-weighted outcomes), supporting the dominance of the expectation term primacy weighting (paired t-test with t = 2.6, p = 0.009, CI = [0.008,0.059])',
 statistics=[dict(test='paired t-test',statistic='t = 2.6',p=0.009,ci=dict(low=0.008,high=0.059))],
 data='with_inputs',
 expected=ex(('paired t of beta_E against beta_R',2.6,None,None)),
 criterion='Paired two-sided t-test across participants of beta_E against beta_R from the Primacy model (M, F in the header of this file, fitted to all ratings with t >= 11). Reproduced when beta_E is larger with p < 0.05 and, under one reading, t is within tolerance or the mean difference lies in the printed interval; partially reproduced when only the direction and significance hold. OPEN, the sample, which the paper does not name. Readings are the online structured-adaptive adults (the sample of the deposited code), the adolescents, and all samples pooled. If the readings disagree in significance, every one is shown and the first is adopted as an assumption. The adult data are on OSF vw7sz (Figure2_SourceData).')
add('primacy-better-without-gamble-distinction','The Primacy model performs better when gambling and non-gambling trials are not distinguished.',
 'Materials and methods, 1. The Primacy versus Recency mood models, last paragraph',
 quote='this model performed better when we did not distinguish between gambling and non-gambling trials, which was another divergence from the standard Recency model',
 data='with_inputs',
 criterion='The paper gives no number, test or sample. Primacy (M) is compared with the same model in which E and R are set to 0 on trials where the certain amount was chosen, as Equation 6 does for Recency, with F, S and W(a) (header of this file). Whether the certain amount then enters by a C term is open; readings are without and with it. Reproduced when the median streaming error is lower without the distinction in all four samples under both readings; partially reproduced when in two or three samples. The one-sided Wilcoxon p-values are reported. The online samples are on OSF vw7sz (Figure2_SourceData).')
rec=dict(test='Wilcoxon test')
add('model-recovery','On data simulated with the Recency model the Recency model has the smaller error, and on data simulated with the Primacy model the Primacy model has, by both training and streaming prediction error, so the criteria recover the model that generated the data.',
 'Results, Primacy versus Recency models comparison criteria, paragraph 2; Supplementary file 1',
 quote='According to both the training error and the streaming prediction criteria, it was possible to recover the true model from the simulated data (the Recency model performed better on data simulated with the Recency model, and vice versa; see Supplementary file 1 )',
 statistics=[dict(about='Recency simulation, training error',**rec,p=1.7e-6),dict(about='Recency simulation, streaming prediction error',**rec,p=0.0034),dict(about='Primacy simulation, training error',**rec,p=0.0014),dict(about='Primacy simulation, streaming prediction error',**rec,p=6.1e-5)],
 elsewhere=OSF+', Structured experiment data (the simulations are made from fits to these; the simulated data are named in the readme but are not in the repository)',
 expected=ex(*[(q,v,None,None) for q,v in [('Recency simulation, median training error, Primacy model',.0067),('Recency simulation, median training error, Recency model',.0062),('Recency simulation, median streaming error, Primacy model',.0091),('Recency simulation, median streaming error, Recency model',.0083),('Primacy simulation, median training error, Primacy model',.0059),('Primacy simulation, median training error, Recency model',.0067),('Primacy simulation, median streaming error, Primacy model',.0079),('Primacy simulation, median streaming error, Recency model',.0096)]]),
 criterion='Simulation as the author response describes (reply on model recovery). Fit each model to the structured task data; for each participant draw ratings from Gaussians around the model\'s predictions, with the variance of the residuals; fit both models to both simulated sets. Models, fit, streaming error and test as M, F, S and W (header of this file); the training error is the mean squared error of the fit. Reproduced when the generating model has the smaller error with p < 0.05 in all four comparisons and the medians match within tolerance under one reading; partially reproduced when all four comparisons hold but medians do not match, or when only the two streaming comparisons hold. Whether the residual variance is per participant or pooled is open; both are readings. The number and seed of simulations are not given; one data set per model, with a fixed seed and repeats shown, is a standard choice.')

# --- brain
add('fig4b-primacy-expectation-acc-vmpfc','Across participants, activity before the mood ratings correlates positively with the individual weight of the Primacy expectation term in a cluster in the ACC and vmPFC.',
 'Results, Primacy versus Recency models in relation to brain responses, paragraph 1; Figure 4B',
 quote='We found that neural activity preceding the mood rating phase ( Figure 4A ) was significantly correlated to the Primacy model expectation term ( β E ), which reflects the relationship between mood and previous events ( Figure 4B , cluster at the anterior cingulate cortex [ACC] and ventromedial prefrontal cortex [vmPFC] regions, n = 56, peak beta = 44.80, t = 3.37 and p = 0.0017',
 statistics=[dict(test='whole-brain 3dMVM, t of the beta_E covariate',statistic='t = 3.37, peak beta = 44.80',p=0.0017,corrected='cluster correction (3dClustSim, ACF) and Bonferroni for three tests',n='56 adolescents')],
 criterion='Participant level B1, group level B2, threshold B3, sample B4, region B5 (header of this file, with citations). Reproduced when the t map of beta_E of the Primacy model has a positive cluster of at least 100 voxels at p < 0.0017 in the region under every reading that can be run. If the readings differ, all are shown and the one closest to n = 56, with NN1 clusters and weights fitted on the entire sample, is adopted as an assumption. Partially reproduced when a positive cluster in the region passes p < 0.005 with at least 100 voxels, the threshold before the Bonferroni step, but not p < 0.0017.')
add('fig4b-primacy-cluster-values','The Primacy expectation cluster has 132 voxels and peaks at [-3, 52, 6], with a peak beta of 44.80 and t of 3.37.',
 'Figure 4B legend; Results, Primacy versus Recency models in relation to brain responses, paragraph 1',
 quote='A significant cluster was received with a peak at [–3,52,6], size of 132 voxels, threshold at p = 0.0017',
 depends=['fig4b-primacy-expectation-acc-vmpfc'],
 expected=ex(('cluster size',132,None,'voxels'),('peak beta',44.80,None,None),('peak t',3.37,None,None),('peak x',-3,6,'mm'),('peak y',52,6,'mm'),('peak z',6,6,'mm')),
 criterion='The cluster of fig4b-primacy-expectation-acc-vmpfc. The tolerance of each coordinate is 6 mm, the smoothing kernel (Materials and methods, Data preprocessing), as the paper gives no uncertainty. Reproduced when all six values match under one reading; partially reproduced when the peak position and either the size or the peak t match. Voxels are 2.5 mm cubes. With 51 degrees of freedom p = 0.0017 two-sided is about t = 3.3, so a printed peak of 3.37 lies just above the threshold. The paper may print the value at the focus or a cluster average, so the t at the printed coordinate and the cluster mean are reported as readings of "peak t".')
add('fig4-recency-no-correlation','Neither the original Recency model nor the Recency variant with dynamic win probability and no Certain term has individual parameters that relate significantly to activity before the mood ratings.',
 'Results, Primacy versus Recency models in relation to brain responses, paragraph 1; Figure 4-figure supplement 1',
 quote='By contrast, both Recency models’ individual parameters showed no significant relation to neural activity.',
 criterion='A claim of absence, judged on the paper\'s test. The same analysis as fig4b-primacy-expectation-acc-vmpfc (B1 to B4 in the header of this file) with the weights of each of the two Recency models (M) as covariates, thresholded at p < 0.0017 with at least 100 voxels. The images the paper shows are of beta_E, so the outcome is decided on beta_E; the other weights are reported, as the sentence says "parameters". Reproduced when no cluster survives for either model; not reproduced when one does. The largest cluster and peak t are given either way, with the maps at p < 0.05 and 50 voxels as in the figure supplement. For the variant, covariates are its own weights (gamma, m0, beta_E, beta_R).')
add('fig4c-primacy-vs-recency-contrast','The relation of the expectation weight to activity in the ACC and vmPFC is significantly stronger for the Primacy model than for the Recency model (t = 5.00 at [-11, 49, 9], 529 voxels).',
 'Results, Primacy versus Recency models in relation to brain responses, paragraph 1; Figure 4C and legend',
 quote='This showed a significantly stronger relation of the Primacy model to neural activity, specifically in the ACC and vmPFC regions ( Figure 4C , t = 5.00, using the corrected threshold of p = 0.0017) ... This contrast showed a significantly stronger relation of the Primacy model expectation weight to brain signals at [–11,49,9], extending to a cluster of 529 voxels (p = 0.0017)',
 statistics=[dict(test='contrast of the two voxel-wise images, Primacy beta_E minus Recency beta_E',statistic='t = 5.00',p=0.0017,corrected='cluster correction (3dClustSim, ACF) and Bonferroni for three tests',n='56 adolescents')],
 expected=ex(('peak t of the contrast',5.00,None,None),('cluster size',529,None,'voxels'),('peak x',-11,6,'mm'),('peak y',49,6,'mm'),('peak z',9,6,'mm')),
 criterion='Images from B1 and B2 for the Primacy and the original Recency model, sample B4, region B5 (header of this file). The deposited image was made with 3dcalc as a - b, a being sub-brick 10 of the Primacy 3dMVM output and b sub-brick 11 of the Recency output (header history). By the printed Primacy labels a is the t of beta_E, and by the same order b is the t of beta_E for Recency. The image is labelled as a t with 51 degrees of freedom and thresholded so. The code settles what the legend calls comparing "regression coefficients"; this difference of t maps is the paper\'s test. Threshold B3. Reproduced when a positive cluster of at least 100 voxels at p < 0.0017 lies in the region and the peak t, size and position match; partially reproduced when the cluster is there but values do not match. Coordinate tolerance as in fig4b-primacy-cluster-values. The difference of two t values is not itself t-distributed with 51 degrees of freedom, so a test of the difference of the two dependent correlations is shown as a variant. The author response says the merged Recency variant was contrasted too, with no values; it is shown as a second variant.')
add('fig4s2-mood-encoding-nacc','Mood ratings are encoded in activity of the pre-rating interval in a striatal cluster that peaks in the nucleus accumbens and covers the ACC and caudate (337 voxels, t = 4.96).',
 'Figure 4-figure supplement 2 legend; Results, Primacy versus Recency models in relation to brain responses, last sentence',
 quote='Cluster peaks in the nucleus accumbens (NACC) and covers the ACC and Caudate (337 voxels, t = 4.96).',
 expected=ex(('cluster size',337,None,'voxels'),('peak t',4.96,None,None)),
 criterion='Participant level B1, taking the coefficient of the mood modulation (#1) of the pre-rating regressor, whose modulator is the rating that follows (afni_proc script). Group threshold B3, which the Methods give for mood encoding too; sample B4, as the paper gives no n here. OPEN, the group test. Readings are a one-sample t-test against zero, and the intercept of the 3dMVM with the Primacy weights as covariates. Reproduced when a positive cluster of at least 100 voxels at p < 0.0017 peaks in the nucleus accumbens and extends to the caudate and ACC, with size and peak t within tolerance under one reading; partially reproduced when a positive striatal cluster passes the threshold but the peak or the values differ. The Results cite this as Figure 4-figure supplement 1; the figure is supplement 2.')
add('no-negative-mood-encoding','No region shows a negative correlation of its activity with mood ratings, unlike Vinckier et al. (2018).',
 'Discussion, paragraph beginning "Importantly, Vinckier et al., 2018"',
 quote='We did not find, however, the negative neural correlations to mood ratings that were also reported by that study.',
 depends=['fig4s2-mood-encoding-nacc'],
 criterion='A claim of absence, judged on the test of fig4s2-mood-encoding-nacc with threshold B3 (header of this file). The two group tests named there are not both the paper\'s, so the one-sample t-test decides and the other is shown. Reproduced when no negative cluster of at least 100 voxels passes p < 0.0017 anywhere in the mask; not reproduced when one does. The largest negative cluster and its peak t are given either way.')

class D(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
doc=dict(schema_version=2,paper='doi:10.7554/elife.62051',claims=C)
open('claims/keren-2021.yaml','w').write(HEAD+yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=98))
print(len(C),sum('quote' in c for c in C),sum('statistics' in c for c in C),sum('criterion' in c for c in C),sum('expected' in c for c in C))
from collections import Counter; print(Counter(c.get('data','dataset') for c in C))
PY
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/keren-2021.yaml paper/10.7554-elife.62051.txt; grep -n -i 'rather\|—' claims/keren-2021.yaml; git status --short | head; sed -n 125,175p claims/keren-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/increase_indent(flow,True)/increase_indent(flow,indentless)/' $TMPDIR/gen.py
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/keren-2021.yaml paper/10.7554-elife.62051.txt; grep -n -i 'rather\|—' claims/keren-2021.yaml; python3 -c "
import json,os;d=json.load(open(os.environ['TMPDIR']+'/el.json'));print([a.get('name',{}).get('preferred') for a in d['authors']])"
sed -n 118,215p claims/keren-2021.yaml; git status --short | grep -v '?? \.'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts | head; git status --short scripts
python3 -I -c "
import zipfile,re,sys
print(re.sub(r'<[^>]+>','',re.sub(r'</w:(tc|p)>',' ',zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode())))" paper/10.7554-elife.62051.supp-elife-62051-supp1.docx > $TMPDIR/supp1.txt
python tools/claims_check.py claims/keren-2021.yaml paper/10.7554-elife.62051.txt $TMPDIR/supp1.txt; grep -o '1.70E-06\|6.10E-05' $TMPDIR/supp1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p='claims/keren-2021.yaml'; s=open(p).read()
k="# What the reader has seen of results"
n="# The p-values of model-recovery are from Supplementary file 1, which prints 1.70E-06 and 6.10E-05, a\n# form the quote checker does not know; they were confirmed by reading.\n"
assert s.count(k)==1
open(p,'w').write(s.replace(k,n+k))
E
python tools/claims_check.py claims/keren-2021.yaml paper/10.7554-elife.62051.txt $TMPDIR/supp1.txt; sed -n 1,45p claims/keren-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/keren-2021.yaml` with 32 claims; it is valid against the schema and has not been committed.

**Checks.** All 32 quotes were found in the paper text. The checker, run on the paper text alone as you gave it, reports four p-values as not found, all in `model-recovery`. They come from Supplementary file 1. With that file added, two remain, because it prints them as 1.70E-06 and 6.10E-05. I confirmed all four by reading.

**Text read**
- **Paper:** the version of record (PubMed Central, PMC8241441) with Methods, legends, tables and Supplementary files 1 and 2.
- **From the eLife site:** three figures, needed for equations S1 and S2 and the axes, and the published author response.
- **Code:** the scripts on OSF `vw7sz`, and the preregistration.
- **Results I saw:** the notebooks print some results for the online adults, which I recorded in the file. I listed the OSF behavioral file names but opened none of them. For ds003709 I read only the title and readme.

**Counts**

| | Claims |
|---|---|
| With a quote | 32 |
| With a criterion | 32 |
| With statistics | 24 |
| With expected values | 24 |
| Resting on the dataset (adolescents) | 15 |
| Resting on OSF data (`elsewhere`) | 14 |
| Needing both (`with_inputs`) | 3 |

**Main open point: what Table 1's tests compare.** The text says the Wilcoxon tests run across participants. Every printed z-value fits exactly 20 pairs in all five samples, and no other number from 10 to 89. That suggests the pairs were rating positions. Both readings are named; if they disagree, the text's reading is adopted as an assumption.

**Other details the paper leaves open, with the readings named**
- **Ratings kept for the streaming error:** 11 to 34, or 15 to 34.
- **Certain-choice trials in the Recency variants:** expectation and prediction error set to zero, or not.
- **Baseline mood:** the first rating, or the fitted baseline. The correlation is Pearson or Spearman.
- **Who is in the samples:**
  - The adolescent row of Table 1 is all 72, or the 29 healthy.
  - The depressed group is fitted alone, or with everyone.
  - The adult sample for the CESD claims is not named.
  - The sample for the expectation versus prediction-error weights is not named.
- **Mood change:** the units of the time coefficients and the definition of effect size. The effect-size readings are my own.
- **Group mixed models:** the formulas are not printed. One is fixed in each criterion, with variants.
- **Brain analysis:** which 56 of the 72 adolescents were used, how voxels join into clusters, and the group test for mood encoding.
- **Model recovery:** whether the residual variance is per participant or pooled.

**Missing from the paper or its code**
- The settings of the five decay models; only three examples are shown.
- Code for the Recency variants, simulations and mixed models.
- The reason 16 adolescents were left out of the brain analysis.
- Any statement that the CESD, MFQ or diagnosis data, or the adolescents' behavioral data, were deposited.

**Inconsistencies in the paper, noted in the file**
- The random sample is 60 in the text and 67 in Table 2, whose sexes add to 69.
- Depressed adolescents are 40% in the Table 1 title but 43 of 72 in the Methods.
- Two standard deviations for the structured task look like misprints.
- Figure 4C's t is a difference between two t maps, according to the image header.

## End of run

37 turns, 6 minutes, $2.28 at API prices, result: success.
