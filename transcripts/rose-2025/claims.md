# rose-2025 · claims · run 51933939922

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims docs tools; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; ls claims | wc -l; wc claims/fouke-2025.yaml tools/claims_check.py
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 215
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
[... 195 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-sleepadvances-zpaf025.txt"
}
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
python - <<'E'
import zipfile,re,html
z=zipfile.ZipFile('paper/10.1093-sleepadvances-zpaf025.supp-zpaf025_suppl_supplementary_materials.docx')
print([ (i.filename,i.file_size) for i in z.infolist()])
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x);x=re.sub(r'</w:tc>',' | ',x)
print(html.unescape(re.sub(r'<[^>]+>','',x)))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement has Figures S1 and S2 and Tables S3 and S4 only as images. I'll extract those, fetch the code, and check the archive description.

**Agent calls Bash**

```bash
cat papers/datasets/rose-2025.yaml; grep -rl ds006366 --include=*.yaml --include=*.md --include=*.json . | head; which libreoffice soffice inkscape unoconv convert; mkdir -p $TMPDIR/supp $TMPDIR/code; cd $TMPDIR/supp && unzip -qo $OLDPWD/paper/*.docx 'word/*' && ls -la word/media; cat word/_rels/document.xml.rels | tr '>' '\n' | grep media; cd $TMPDIR/code && git clone https://github.com/laulaurose/usleep-mouse 2>&1 | tail -2; cd usleep-mouse && git log --oneline | head; git ls-files | head -150
```

**Agent calls Bash**

```bash
curl -s https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds006366\"){id name latestSnapshot{tag readme description{Name Authors ReferencesAndLinks DatasetDOI}}}}"}'; echo; curl -sI https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12163710/fullTextXML | head -3; curl -s https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12163710/fullTextXML | grep -o '<disp-formula.\{0,1500\}' | head -c 4000
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; git rev-parse HEAD; cat README.md; git ls-files | tail -n +150 | grep -v split_ ; wc -l *.py experiments/*.py experiments/*/*.py; cat features.py; diff features.py features_DTA.py
```

```
<persisted-output>
Output too large (64.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/50afbe61-d0ca-405a-ac16-5138f5a6064b/tool-results/byphv3mo8.txt

Preview (first 2KB):
4e4d5dde55627632f5816e76a40bdd683f3c19b7
For using this pipeline: 
First use any of the sleep stage models that can be found in Models. 
Next the features.py script can be used to extract features from EEG and EMG signals based on the sleep scores that is ouputted from the automatic sleep staging algorithm. 
Finally the exp_a.py includes the application and training of the lasso model on a test set. 
   365 exp_a.py
   996 features.py
   909 features_DTA.py
   365 experiments/exp_a.py
   721 experiments/experiments_v2.py
   704 experiments/experiments_v2_dta.py
   653 experiments/experiments_v2_hcrtko_k.py
   730 experiments/experiments_v2_noriaki.py
   828 experiments/misclassification_EEGEMG_v2.py
   660 experiments/misclassification_EEG_v2.py
   527 experiments/misclassification_EMG_v2.py
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; cat experiments/misclassification_EMG_v2.py; diff experiments/misclassification_EMG_v2.py experiments/misclassification_EEG_v2.py; cat experiments/usleep-EEG/main_pred_v2_aggregated.py; diff experiments/usleep-EEG/main_pred_v2_aggregated.py experiments/usleep-EMG/main_pred_v2_aggregated.py
```

```
<persisted-output>
Output too large (50.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/50afbe61-d0ca-405a-ac16-5138f5a6064b/tool-results/byn7g1rht.txt

Preview (first 2KB):
import numpy as np
import os
import usleep
import typing
from psg_utils.dataset.sleep_study import SleepStudy
from utime.bin.predict_one import get_sleep_study
import h5py 
import pandas as pd 
import matplotlib.pyplot as plt 
import glob 
import sys
from statsmodels.stats.contingency_tables import Table2x2
import seaborn as sns
from utime.bin.evaluate import get_and_load_model, get_sequencer
from utime.hyperparameters import YAMLHParams
from utime import Defaults
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp/word/media; for i in 1 2 6 7; do python - $i <<'E'
import struct,sys
from collections import Counter
b=open(f'image{sys.argv[1]}.emf','rb').read();p=0;c=Counter();txt=[];big=[]
while p<len(b):
    t,s=struct.unpack_from('<II',b,p);c[t]+=1
    if t==84:
        n,o=struct.unpack_from('<II',b,p+44);x,y=struct.unpack_from('<ii',b,p+36);txt.append((x,y,b[p+o:p+o+2*n].decode('utf-16le')))
    if s>50000: big.append((t,s,p))
    p+=s
print(sys.argv[1],c,big[:5],txt[:80])
E
done
```

```
1 Counter({70: 2, 1: 1, 14: 1}) [(70, 2073828, 108), (70, 207640, 2073936)] []
2 Counter({70: 2, 1: 1, 14: 1}) [(70, 2073828, 108), (70, 385204, 2073936)] []
6 Counter({70: 2, 1: 1, 14: 1}) [(70, 2073828, 108)] []
7 Counter({70: 2, 1: 1, 14: 1}) [(70, 2073828, 108)] []
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp/word/media; for i in 1 2 6 7; do python - $i <<'E'
import sys,struct
b=open(f'image{sys.argv[1]}.emf','rb').read()
print(sys.argv[1],b[108:108+80]); 
for m in (b'%PDF',b'\x89PNG',b'\xff\xd8\xff',b'%!PS',b'<svg'): print(m,b.find(m))
p=108
print(struct.unpack_from('<20I',b,p)); print(struct.unpack_from('<20I',b,2073936 if i else 0) if (i:=1) else 0)
# EMF+ records
q=108+16
for _ in range(12):
    if q+12>len(b):break
    t,f,s,d=struct.unpack_from('<HHII',b,q);print(hex(t),hex(f),s,d);q+=s
    if s==0:break
E
done; python -c "import PIL,numpy;print('ok')"; which pdftoppm mutool gs
```

```
Exit code 1
1 b'F\x00\x00\x00\xe4\xa4\x1f\x00\xd8\xa4\x1f\x00EMF+\x01@\x00\x00\x1c\x00\x00\x00\x10\x00\x00\x00\x02\x10\xc0\xdb\x01\x00\x00\x00`\x00\x00\x00`\x00\x00\x000@\x02\x00\x10\x00\x00\x00\x04\x00\x00\x00\x00\x00\x80?\t@\x00\x00\x10\x00\x00\x00\x04\x00\x00\x00\xff\xff\xff\x00#@\x00\x00'
b'%PDF' 2073992
b'\x89PNG' -1
b'\xff\xd8\xff' -1
b'%!PS' -1
b'<svg' -1
(70, 2073828, 2073816, 726027589, 16385, 28, 16, 3686797314, 1, 96, 96, 147504, 16, 4, 1065353216, 16393, 16, 4, 16777215, 16419)
(70, 207640, 207625, 1128875079, 1073741828, 0, 0, 0, 0, 1, 1346651680, 0, 207581, 44, 1178882085, 858665261, 3854837002, 2817254898, 3302007027, 540216006)
0x4001 0x0 28 16
0x4030 0x2 16 4
0x4009 0x0 16 4
0x4023 0x0 12 0
0x4008 0x800 36 24
0x4008 0x501 2073640 2073628
0x401a 0x1 52 40
0x4002 0x0 12 0
0x46 0x0 207640 207625
0xe 0x0 16 0
2 b'F\x00\x00\x00\xe4\xa4\x1f\x00\xd8\xa4\x1f\x00EMF+\x01@\x00\x00\x1c\x00\x00\x00\x10\x00\x00\x00\x02\x10\xc0\xdb\x01\x00\x00\x00`\x00\x00\x00`\x00\x00\x000@\x02\x00\x10\x00\x00\x00\x04\x00\x00\x00\x00\x00\x80?\t@\x00\x00\x10\x00\x00\x00\x04\x00\x00\x00\xff\xff\xff\x00#@\x00\x00'
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; sed -n 45,527p experiments/misclassification_EMG_v2.py
```

```
def cat_char(pred, true,x):
        n_classes = 3
        # Argmax and CM elements
        pred = pred.argmax(-1).ravel()
        print(np.unique(pred))
        true = true.ravel()
        xnew = x.reshape(x.shape[0]*x.shape[1],x.shape[2])

        # True array may include negative or non-negative integers larger than n_classes, e.g. int class 5 "UNKNOWN"
        # Here we mask out any out-of-range values any evaluate only on in-range classes.
        
        idx_c    = np.where(true==3)
        counts_c = np.bincount(pred[idx_c[0]])

        c_w = xnew[np.where((true==3)&(pred==0))[0],:]
        c_n = xnew[np.where((true==3)&(pred==1))[0],:]
        c_r = xnew[np.where((true==3)&(pred==2))[0],:]

        xx = [c_w,c_n,c_r]
        
[... 463 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; sed -n 45,420p features.py
```

```
def count_df(df): 
        p_w   = []
        p_n   = []
        p_r   = []
        p_wr  = []
        p_nr  = []
        p_wn  = []
        p_wnr = []
        p_res = []
        p_ss  = []

        for k in range(len(df)):
            if df[k,0] > 0.8: # wake  
                p_w.append(df[k,:])
                p_ss.append(0)
            elif df[k,1] > 0.8: # nrem
                p_n.append(df[k,:])
                p_ss.append(1)
            elif df[k,2] > 0.8: # rem
                p_r.append(df[k,:])  
[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; sed -n 420,996p features.py
```

```
slowtheta.append(np.nan)
            fasttheta.append(np.nan)
            alpha.append(np.nan)
            beta.append(np.nan)
            gamma.append(np.nan)
   
    return np.array(slowoscillations), np.array(slowdelta),np.array(fastdelta), np.array(slowtheta), np.array(fasttheta),np.array(alpha), np.array(beta), np.array(gamma)


def bout_analysis(ss):
    df = ss.copy() 
    
    df['bout'] = (df.pEEG_EMG!=df.pEEG_EMG.shift(1)).cumsum() 
    df = df.merge(df.groupby('bout').pEEG_EMG.count().reset_index().rename(columns={'pEEG_EMG':'len_bout'}), how='left')   
    df["len_bout_sec"]    = df["len_bout"]*4

    f1        = []
    f2        = []
    f3        = []
    bout_int1 = []
[... 558 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; cat exp_a.py
```

```
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.decomposition import PCA
import seaborn as sns 
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, roc_curve
from sklearn.utils import shuffle
from sklearn.linear_model import LogisticRegressionCV
from sklearn.metrics import roc_curve, auc
import statistics
scaler = StandardScaler()
import random
import os 

def  train_model(df,outdir,df_DTA,df_N,df_k, eeg, emg,gglobal):
    ########################## mkdir if ~ exist ##########################
    if not os.path.exists(outdir):
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/supp; for i in 1 2 6 7; do python - $i <<'E'
import sys,re,zlib
i=sys.argv[1];b=open(f'word/media/image{i}.emf','rb').read();s=b.find(b'%PDF');e=b.rfind(b'%%EOF')+6
p=b[s:e];open(f'img{i}.pdf','wb').write(p)
print('=====',i,len(p))
for m in re.finditer(rb'stream\r?\n',p):
    try:d=zlib.decompressobj().decompress(p[m.end():])
    except Exception:continue
    if b'Tj' in d or b'TJ' in d:
        print(len(d)); print([x[:60] for x in re.findall(rb'BT.*?ET',d,re.S)][:6])
E
done; pwd; python -c "import fitz" ; python -c "import pypdf"; pip list 2>/dev/null | head -50
```

```
===== 1 207581
338795
[b'BT 83.33333 0 0 83.33333 0 2250\nTm /TT2 1 Tf (!) Tj ET', b'BT 83.33333 0 0 83.33333 0 2250\nTm /TT2 1 Tf (") Tj ET', b'BT 83.33333 0 0 83.33333 0 2250\nTm /TT2 1 Tf (#) Tj ET', b'BT 83.33333 0 0 83.33333 0 2250\nTm /TT2 1 Tf ($) Tj ET', b'BT -0.0055 Tc\n41.66666 0 0 41.66666 0 2250 Tm /TT3 1 Tf [ (M', b'BT -0.0055 Tc\n41.66666 0 0 41.66666 0 2250 Tm /TT3 1 Tf [ (M']
===== 2 385146
668121
[b'BT 83.33333 0 0 83.33333 0 2250\nTm /TT2 1 Tf (!) Tj ET', b'BT 83.33333 0 0 83.33333 0 2250\nTm /TT2 1 Tf (") Tj ET', b'BT 83.33333 0 0 83.33333 0 2250\nTm /TT2 1 Tf (#) Tj ET', b'BT 83.33333 0 0 83.33333 0 2250\nTm /TT2 1 Tf ($) Tj ET', b'BT -0.0055 Tc\n41.66666 0 0 41.66666 0 2250 Tm /TT3 1 Tf [ (M', b'BT -0.0055 Tc\n41.66666 0 0 41.66666 0 2250 Tm /TT3 1 Tf [ (M']
===== 6 22596
12972
[b'BT -0.005 Tc 41.66666 0 0 41.66666 0 2250 Tm /TT2 1 Tf [ (!"', b'BT -0.005 Tc 41.66666 0 0 41.66666 0 2250\nTm /TT2 1 Tf [ (%&', b'BT 29.16667 0 0 29.16667 0 2250 Tm /TT4 1 Tf (!) Tj ET', b'BT -0.005 Tc 41.66666 0 0 41.66666 0 2250 Tm /TT2 1 Tf [ (%&', b'BT 29.16667 0 0 29.16667 0 2250 Tm /TT4 1 Tf (") Tj ET', b"BT 41.66666 0 0 41.66666 0 2250 Tm /TT2 1 Tf (') Tj ET"]
===== 7 42928
10625
[b'BT 18.025 0 0 18.025 316.55 417.02\nTm /TT2 1 Tf [ (!) 66 (")', b'BT -0.016 Tc 18.025 0 0 18.025 541.33 417.02 Tm /TT2 1 Tf\n[ ', b'BT -0.008 Tc 18.025 0 0 18.025 769.55 417.02 Tm /TT2 1 Tf [ ', b'BT 0.005 Tc 18.025 0 0 18.025 265.85 366.55\nTm /TT4 1 Tf [ (', b'BT 0.019\nTc 18.025 0 0 18.025 376.7 366.55 Tm /TT4 1 Tf [ (\\', b'BT 0.005 Tc 18.025 0 0 18.025 487.57 366.55 Tm /TT4 1 Tf [ (']
/tmp/claude-1001/supp
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; sed -n 225,640p experiments/misclassification_EEG_v2.py
```

```
cmap2 = LinearSegmentedColormap.from_list("custom_cmap", shades)

    # Create the plot
    fig, ax = plt.subplots(figsize=(4, 4))
    labels = ["Wake","NREM","REM"] 
    norm = None
    if odds:
        norm = colors.TwoSlopeNorm(vmin=normalized_cm.min(), vcenter=0, vmax=normalized_cm.max())
    im = ax.imshow(normalized_cm, interpolation='nearest', cmap=cmap2, norm=norm)

    # Adjust the colorbar
    cbar = fig.colorbar(im, ax=ax, shrink=0.8, aspect=20)  # Shrink to 80% of the axes height, aspect ratio is thinner

    if not odds:
        im.set_clim(vmin=0, vmax=100)  # Normalize color bar for percentage values

    # Set labels and ticks

    ax.set_xlabel('Predicted label', fontsize=10)
    ax.set_ylabel('True label', fontsize=10)
[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; cat models/usleep_EEG/hyperparameters/hparams.yaml models/usleep_EEG/hyperparameters/pre_proc_hparams.yaml; cat models/usleep_EEG/hyperparameters/dataset_configurations/Kornum-cleaned-data_v2.yaml models/usleep_EMG/hyperparameters/dataset_configurations/Kornum-cleaned-data_v2.yaml; diff models/usleep_EEG/hyperparameters/hparams.yaml models/usleep_EMG/hyperparameters/hparams.yaml; diff models/usleep_EEG/hyperparameters/hparams.yaml models/usleep_all/hyperparameters/hparams.yaml; cat models/usleep_EEG/train.sbatch models/usleep_EEG/finetune.sbatch
```

```
# Components prefixed CB are for callback hyperparameter settings

__package_info__:
  package: utime
  version: 1.1.8

CB_tb: &TB
  # tensorboard
  nickname: tb
  class_name: TensorBoard
  kwargs: {log_dir: ./tensorboard, profile_batch: 0}

CB_es: &ES
  # Early stopping
  nickname: es
  class_name: EarlyStopping
  kwargs: {monitor: val_dice, min_delta: 0, patience: 200, verbose: 1, mode: max}

CB_mcp: &MCP
  # Model checkpoint
[... 306 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; cat helper_files/correct_labels.py; diff experiments/experiments_v2.py experiments/experiments_v2_dta.py; diff experiments/experiments_v2.py experiments/experiments_v2_noriaki.py; sed -n 330,509p experiments/usleep-EEG/main_pred_v2_aggregated.py
```

```
from argparse import ArgumentParser
import glob
import os
import numpy as np 
import csv 
import pandas as pd 
import matplotlib.pyplot as plt


experts = ["/scratch/users/laurose/usleep_all/data/Alessandro-cleaned-data/processed/",
           "/scratch/users/laurose/usleep_all/data/Antoine-cleaned-data/processed/",
           "/scratch/users/laurose/usleep_all/data/Kornum-cleaned-data_v2/processed/kornum/",
           "/scratch/users/laurose/usleep_all/data/Maiken-cleaned-data/processed/",
           "/scratch/users/laurose/usleep_all/data/Sebastian-cleaned-data/processed/"
           ]

cv_splits = ["views/5_CV/split_0/",
          "views/5_CV/split_1/",
          "views/5_CV/split_2/",
          "views/5_CV/split_3/",
[... 532 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; sed -n 40,330p experiments/experiments_v2.py
```

```
if n_channels == 1:
            X = np.expand_dims(X, -1)
        y = np.expand_dims(y.astype(Defaults.HYP_DTYPE).squeeze(), -1)

        expected_dim = len(batch_shape)
        if X.ndim == expected_dim-1:
            if batch_shape[1] == 1:
                X = np.expand_dims(X, 1)
            else:
                X, y = np.expand_dims(X, 0), np.expand_dims(y, 0)
        elif X.ndim != expected_dim:
            raise RuntimeError("Dimensionality of X is {} (shape {}), but "
                               "expected {}".format(X.ndim,
                                                    X.shape,
                                                    expected_dim))
       
        return X,y


def bout_analysis(ss,n_classes):
[... 272 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; sed -n 330,721p experiments/experiments_v2.py
```

```
#df.columns = ["pEEG","pEMG","pEEG_EMG"]
    return ss_joint 

def run_exp(n_classes,mixed,dis,pred_EEG_all,pred_EMG_all,agreement_exp,disagreement_exp,output_dir,x_EEG_all,x_EMG_all,group_all,aid_all,ss_n,both):
    print("here")
    if (mixed==0) & (dis==0) & (disagreement_exp==0) & (agreement_exp==0) & (ss_n==False) & (both==True):  
        features_all = []

        for j in range(len(x_EEG_all)): 
            hyp_EEG = pred_EEG_all[j].reshape(-1, 3).argmax(axis=1)
            mask = np.ones(n_classes)
            feature_combined,combined_list = features(hyp_EEG,x_EEG_all[j],x_EMG_all[j],n_classes,mask)
            features_all.append(feature_combined)
        # save as a dataframe  
        df = pd.DataFrame(features_all)
        df.columns  = ['eeg_emg' + item for item in combined_list]
        df["aid"]   = aid_all
        df["group"] = group_all 
        df.to_csv(output_dir + "model_both.csv", index=False)

[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv v -q 2>&1; UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q --python v/bin/python pymupdf 2>&1 | tail -3; for i in 1 2 6 7; do v/bin/python -I - $TMPDIR/supp/img$i.pdf $TMPDIR/supp/img$i.png <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]);p=d[0];print(sys.argv[1],p.rect);print(p.get_text()[:1500]);p.get_pixmap(dpi=130).save(sys.argv[2])
E
done
```

```
Exit code 127
usage: venv [-h] [--system-site-packages] [--symlinks | --copies] [--clear]
            [--upgrade] [--without-pip] [--prompt PROMPT] [--upgrade-deps]
            [--without-scm-ignore-files]
            ENV_DIR [ENV_DIR ...]
venv: error: unrecognized arguments: -q
error: No virtual environment or system Python installation found for path `v/bin/python`; run `uv venv` to create an environment
/bin/bash: line 1: v/bin/python: No such file or directory
/bin/bash: line 1: v/bin/python: No such file or directory
/bin/bash: line 1: v/bin/python: No such file or directory
/bin/bash: line 1: v/bin/python: No such file or directory
```

**Agent calls Bash**

```bash
grep -rn "zpaf025\|rose-2025" papers/manifest.yaml | head; sed -n 1,60p papers/match/openneuro-ds006366.yaml
```

```
5760:  - doi: 10.1093/sleepadvances/zpaf025
# Whether each paper OpenNeuro:ds006366 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds006366
date: '2026-12-26'
papers:
- doi: 10.1093/sleepadvances/zpaf025
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset holds the paper's scored EEG and EMG recordings from healthy mice of the five labs behind cohorts A to F, so the sleep stage classifiers and probably their performance in wild-type mice (Figure 2A and 2C) can be tested on it, but it holds no DTA mice, so the narcolepsy classifier, the genotype comparisons and the disease progression findings cannot. It is uncertain which wild-type mice are included, since the dataset has 92 mice while the paper counts 83 in cohorts A to E and 11 more in cohort F; the paper names no deposit for the DTA recordings and offers its data on request.
  evidence:
  - source: archive metadata
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && export UV_CACHE_DIR=$TMPDIR/uvc; uv venv -q v && uv pip install -q --python v/bin/python pymupdf 2>&1 | tail -3; for i in 1 2 6 7; do v/bin/python -I - $TMPDIR/supp/img$i.pdf $TMPDIR/supp/img$i.png <<'E'
import fitz,sys
d=fitz.open(sys.argv[1]);p=d[0];print(sys.argv[1],p.rect);print(p.get_text()[:1500]);p.get_pixmap(dpi=130).save(sys.argv[2])
E
done
```

```
/tmp/claude-1001/v/lib/python3.13/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
/tmp/claude-1001/supp/img1.pdf Rect(0.0, 0.0, 960.0, 540.0)
A
C
E
F
Manual label
Manual label
B
C
D
Manual label
Manual label
UsleepEEG - WT
UsleepEEG - NT1
UsleepEMG - WT
UsleepEMG - NT1

/tmp/claude-1001/v/lib/python3.13/site-packages/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
[... 116 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/img1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/img2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p fig && cd fig; curl -s -m 40 "https://pmc-oa-opendata.s3.amazonaws.com/?list-type=2&prefix=PMC12163710" | head -c 3000; echo; curl -sL -m 40 -A Mozilla/5.0 https://pmc.ncbi.nlm.nih.gov/articles/PMC12163710/ | grep -o 'https://cdn[^"]*jpg' | sort -u | head
```

Result: the fetched text is not kept.

**Agent**

PubMed Central's open-data bucket has the open-access PDF and the figures, so I'll use the PDF and render the figure pages at full resolution.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; B=https://pmc-oa-opendata.s3.amazonaws.com/PMC12163710.1; curl -s -m 60 -O $B/PMC12163710.1.pdf & curl -s -m 60 -o p.xml https://pmc-oa-opendata.s3.amazonaws.com/PMC12163710.1/PMC12163710.1.xml & wait
cd $TMPDIR/fig; ../v/bin/python -I - <<'E' 2>/dev/null
import pymupdf as f
d=f.open('PMC12163710.1.pdf');print(len(d))
for i,p in enumerate(d):
    t=p.get_text();import re
    c=re.findall(r'Figure \d\. [^\n]*',t)
    print(i,c)
    if c: p.get_pixmap(dpi=170).save(f'p{i}.png')
E
grep -o '<disp-formula.*\?</disp-formula>' p.xml | head -c 3000; ls
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; ../v/bin/python -I - <<'E' 2>/dev/null
import pymupdf as f
d=f.open('PMC12163710.1.pdf')
for i,p in enumerate(d):
    im=[x for x in p.get_image_info() if x['width']>300]
    print(i,[(x['width'],x['height'],[round(v) for v in x['bbox']]) for x in im])
    if im: p.get_pixmap(dpi=170).save(f'p{i}.png')
t='\n'.join(p.get_text() for p in d)
import re
i=t.find('contingency table (see');print(t[i-1200:i+700])
E
grep -o 'LOR\b.\{0,600\}' p.xml | grep -i 'mml\|tex\|graphic' | head -c 2500; ls
```

```
0 [(365, 140, [121, 34, 252, 85])]
1 [(1394, 459, [44, 54, 546, 219])]
2 [(1394, 761, [50, 378, 551, 651])]
3 []
4 []
5 []
6 [(1394, 1491, [50, 54, 551, 590])]
7 [(1394, 741, [44, 439, 546, 705])]
8 [(1394, 698, [50, 54, 551, 305]), (1394, 744, [50, 406, 551, 674])]
9 []
10 []
11 []
12 []

PMC12163710.1.pdf
p.xml
p0.png
p1.png
p2.png
p6.png
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/p2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; ../v/bin/python -I - <<'E' 2>/dev/null
import pymupdf as f
d=f.open('PMC12163710.1.pdf')
for i,p in enumerate(d):
    t=p.get_text()
    for k in ('LOR','confidence intervals (CI)'):
        j=t.find(k)
        if j>=0: print(i,k,t[max(0,j-300):j+900].replace('\n',' '));print('--')
p=d[8]
p.get_pixmap(dpi=330,clip=f.Rect(50,50,552,308)).save('f5.png'); p.get_pixmap(dpi=330,clip=f.Rect(50,400,552,676)).save('f6.png')
E
```

```
2 LOR ratio of the confusion matrices of UsleepEMG from  11 WT and 19 NT mice. Blue color indicates a higher likelihood of the event occurring in WT mice and green color indicates a higher likelihood of  the event occurring in NT mice. * Significant difference between WT and NT (CI of the log-odds ratio (LOR) does not include 0). (C) Confusion matrix  of UsleepEEG with row-wise normalization (recall) tested in the held-out WT mice cohort. (D) The log-odds ratio of the confusion matrix from WT  and NT mice for UsleepEEG. (E) Average root mean square for NT (green) and WT (blue) mice and W = Wakefulness, N = NREM sleep and R = REM  sleep. First window includes epochs where the model and the expert agree, the remaining windows are disagreement epochs where manual label  and predicted label are not the same. (F) Bar plot of the average relative delta power across genotypes (G) Bar plot of the average relative theta power  across genotypes. 
--
5 LOR ifiers  were evaluated against manual labels in confusion matrices. Two  confusion matrices were obtained for each model as the models  were tested in a cohort of NT1 mice and WT mice. Differences in  the performance of the models in NT1 mice and WT mice were  computed by taking the log odds ratio (LOR) between the two con­ fusion matrices. The LOR were iteratively applied across all fields  of the matrices resulting in a likelihood for a certain (mis)classifi­ cation that is more likely to happen for an NT1 mouse. LOR = ln Åx1 · x2 x3 · x2 ã where x1, x2, x3 and x4 represents elements in the contingency  table (see Supplementary Data S3 for details). The confidence intervals (CI) were further computed as CIup = exp  ln Åx1 · x4 x3 · x2 ã + 1.96 ·   1 x1 + 1 x 2 + 1 x 3 + 1 x4 
 CIin = exp  ln Åx1 · x4 x3 · x2 ã −1.96 ·   1 x1 + 1 x 2 + 1 x 3 + 1 x4 
 The computation of the ci enabled the evaluation of the sta­ tistical significance of the LOR; if the ci does not include zero,  the LOR is considered statistically significa
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; ls -la models/usleep_EEG/hyperparameters/logs models/usleep_EMG/hyperparameters/logs; head -c 6000 models/usleep_EEG/hyperparameters/logs/preprocessing; grep -rhoiE "M(16|88|96|121)\b|\bWT[_-]?[0-9]+|kornum[^ \"']{0,60}" --include=* . 2>/dev/null | grep -v h5 | sort | uniq -c | sort -rn | head -40
```

```
models/usleep_EEG/hyperparameters/logs:
total 8
drwxr-xr-x 2 runner runner 4096 Dec 26 10:32 .
drwxr-xr-x 4 runner runner 4096 Dec 26 10:32 ..
-rw-r--r-- 1 runner runner    0 Dec 26 10:32 preprocessing

models/usleep_EMG/hyperparameters/logs:
total 8
drwxr-xr-x 2 runner runner 4096 Dec 26 10:32 .
drwxr-xr-x 4 runner runner 4096 Dec 26 10:32 ..
-rw-r--r-- 1 runner runner    0 Dec 26 10:32 preprocessing
     37 Kornum-cleaned-data_v2.yaml
     36 Kornum-cleaned-data_v2:
     18 Kornum-cleaned-data_v2_val_recall,Kornum-cleaned-data_v2_val_spars
     18 Kornum-cleaned-data_v2_val_dice,Kornum-cleaned-data_v2_val_loss,Ko
      9 Kornum_cleaned
      6 kornum/model_baseline.csv
      6 Kornum_cleaned_WT
      4 kornum/
      3 kornum_r_w
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/usleep-mouse; grep -n "def power_" -A25 experiments/misclassification_EEG_v2.py | head -40; grep -n "def calc_IQR" -A12 experiments/experiments_v2.py; tail -2 models/usleep_EEG/logs/training.csv; diff <(sed -n 440,600p experiments/misclassification_EEG_v2.py) <(sed -n 500,660p experiments/misclassification_EEGEMG_v2.py) | head -60; grep -n "PCA\|pca" -r --include=*.py . | head; cat models/usleep_EEG/hyperparameters/dataset_configurations/Alessandro-cleaned-data.yaml | grep -n "channel\|EEG"; grep -h -A1 "channel_sampling\|auto_channel" models/usleep_EEG/hyperparameters/dataset_configurations/*.yaml; cat experiments/spindle/pred.py | sed -n 330,391p
```

```
96:def power_(x,low,high):
97-    from scipy import signal
98-    from scipy.integrate import simps
99-
100-    if x.shape[0]>0:
101-        # Define window length (4 seconds)
102-        sf  = 128 # confirm that its 128
103-        win = 4 * sf
104-        freqs, psd = signal.welch(x, sf, nperseg=win)
105-
106-        # Find intersecting values in frequency vector
107-        idx_ = np.logical_and(freqs >= low, freqs <= high)
108-        freq_res = freqs[1] - freqs[0]  # = 1 / 4 = 0.25
109-
110-        # Compute the absolute power by approximating the area under the curve
111-        delta_power = simps(psd[:,idx_], dx=freq_res)
112-        total_power = simps(psd, dx=freq_res)
113-        delta_rel_power = delta_power / total_power
114-    else:
115-        delta_rel_power = np.nan
[... 163 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fig; ../v/bin/python -I - <<'E' 2>/dev/null
import pymupdf as f
d=f.open('PMC12163710.1.pdf')
d[6].get_pixmap(dpi=140,clip=f.Rect(45,50,555,680)).save('f3.png')
E
curl -s -m 60 -o m.xml https://pmc-oa-opendata.s3.amazonaws.com/PMC12163710.1/PMC12163710.1.xml; grep -o 'openneuro[^<]\{0,80\}' p.xml | head
```

Result: the fetched text is not kept.

**Agent**

Neither the code nor its logs identify the held-out wild-type mice, so that stays an open detail with named readings. I have everything else, so I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/rose-2025.yaml <<'E'
# Claims for Rose et al. (2025), Sleep Advances 6(2), zpaf025, tested on OPENNEURO:ds006366.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as JATS text from Europe PMC (PMC12163710), with
# its supplement (zpaf025_suppl_supplementary_materials.docx). Figures 2, 4, 5 and 6 and the
# formulas were read from the PDF in PubMed Central's open-data bucket. Figures S1 and S2 and
# Tables S3 and S4 are images inside the supplement's docx and were read from those images, so
# their numbers are not in the text file. Of the archive only the title and the description were
# read. No data were looked at.
#
# Code read: https://github.com/laulaurose/usleep-mouse at commit
# 4e4d5dde55627632f5816e76a40bdd683f3c19b7. It holds the trained weights of the three sleep stage
# models (models/usleep_EEG, epoch 938; models/usleep_EMG, epoch 569; models/usleep_all, epoch
# 984; the epochs match Figures S3 to S5), their hyperparameters and dataset settings, the scripts
# of Figure 2 (experiments/misclassification_EEG_v2.py and misclassification_EMG_v2.py), the
# feature extraction (experiments/experiments_v2.py) and the NT1 classifier (exp_a.py). It holds no
# recordings, no features, no predictions, no trained NT1 classifier, no list of mice per cohort,
# and no script for the PCA of Figure 4A.
#
# Data the paper used. EEG and neck EMG of mice from seven laboratories, at 128 Hz, scored in
# 4 s epochs as wakefulness, NREM sleep or REM sleep (Table 1).
#   Cohort A, lab 1 (Bologna), 10 WT, one fronto-parietal EEG.     Trains the sleep stage models.
#   Cohort B, lab 2 (Bern), 17 WT, 2 parietal and 2 frontal EEG.   Trains the sleep stage models.
#   Cohort C, lab 3 (Copenhagen, Kornum), 23 WT, 1 parietal and 1 frontal EEG.  Trains them.
#   Cohort D, lab 4 (Copenhagen, Nedergaard), 28 WT, 1 parietal or cerebellar and 1 frontal. Trains.
#   Cohort E, lab 5 (Lyon), 5 WT, 1 parietal and 1 frontal EEG.    Trains the sleep stage models.
#   Cohort F, lab 3, 11 WT and 19 DTA (NT1) mice, 1 parietal and 1 frontal EEG. Held out from the
#     sleep stage models; tests them (Figure 2) and trains the NT1 classifier (Figures 4 and 5).
#   Cohort G, lab 6 (SRI), 7 DTA mice at weeks 0, 2, 4 and 6 (Figure 6B). Held out.
#   Cohort H, lab 7 (Stanford), 8 WT and 6 NT1 mice (Figure 6E and 6F). Held out.
# NT1 mice of cohort F also carry manual labels for cataplexy and delta attacks. The archive
# describes the dataset as 92 healthy mice from five labs, so it is meant to hold wild-type mice
# of cohorts A to F and no DTA mice. The paper offers its data on request and names no other
# deposit.
#
# METHOD S (sleep staging), used by every claim. From the Methods ("Data preprocessing"), and the
# code where said.
#   - Each signal is resampled to 128 Hz, scaled to median 0 and interquartile range (IQR) 1,
#     clipped at 20 IQR from the median, then band-pass filtered at 0.3 to 35 Hz (an FIR filter in
#     the code's dataset settings). The settings do not state an order; the Methods' order is used.
#   - Labels other than the three stages become wakefulness, unless the next stage is not
#     wakefulness, when they take the previous stage. For the evaluation, epochs of cataplexy and
#     delta attack are left out (Methods, "Data collection overview").
#   - Predictions come from the published weights, on one channel, in consecutive windows of 11
#     epochs of 4 s without overlap; the epochs left over at the end are dropped; the stage is the
#     one of highest probability (code). No correction is applied afterwards (Discussion).
#   - EEG channel. The paper does not say which is used in cohort F. The code uses the channel it
#     calls EEG2 for UsleepEEG and for all EEG power measures in cohort F, and the first channel
#     (EEG1) in cohorts G and H.
#   - Epoch counts are summed over all recordings of a group into one confusion matrix (code).
#
# OPEN DETAILS of METHOD S that could change an outcome, with the readings the paper allows.
#   - Which wild-type mice are the 11 of cohort F. The paper and the code give no identifiers.
#     (C1) the mice the dataset itself marks as cohort F, held out, or apart from the training
#     cohort; (C2) if it marks none, all wild-type mice of lab 3 (cohorts C and F together, most of
#     which trained the models), which rests on an assumption. Mice are never picked by result.
#   - Which electrode EEG2 is. (E1) the channel named EEG2 where the dataset keeps that name; where
#     it names channels by position only, (E2) the frontal and (E3) the parietal channel, each run.
#
# METHOD F (features and NT1 classifier), from the Methods ("Feature extraction", "Model
# training") and, where said, the code.
#   - 16 features per stage and per hypnogram. Seven relative EEG powers (Welch, 4 s window,
#     Simpson's rule, over the integral of the whole spectrum), slow oscillations 0.5 to 1.5 Hz,
#     slow delta 1 to 2.25, fast delta 2.5 to 4, slow theta 5 to 8, fast theta 8 to 10, alpha 9 to
#     14, beta 14 to 30; EMG root mean square; mean bout length; share of total time; bouts per
#     hour; and the share of the stage's time in bouts of 4 s, 4 to 32 s, 32 to 60 s, 60 to 300 s
#     and over 300 s. Powers and root mean square are taken per epoch and averaged (code). Missing
#     features are set to 0 (code).
#   - L1-penalized logistic regression (LogisticRegressionCV, liblinear), leave one subject out,
#     inner 5-fold cross-validation over 10 values spaced on a log scale from 1e-4 to 1e4, features
#     standardized in each fold; NT1 is predicted above a probability of 0.5 (code). Recordings of
#     one mouse are left out together (code). Seeds are 42 for shuffling and 0 for the model (code).
#   - The final model is trained on all of cohort F with "the optimal value" of the penalty. The
#     Methods do not say how one value is taken from the folds. The code takes the most frequent
#     value over folds and, when values tie, the second of the tied ones.
#   - The held-out cohorts are standardized with their own mean and spread in the code. The Methods
#     do not say; the reading that uses cohort F's mean and spread is a variant.
#   - Unit of counting. The text speaks of 11 WT and 19 NT1 mice, while Figures 4B and 5B count 14
#     WT and 19 NT1, and the code assigns eight of its rows to four mice recorded twice. Accuracies
#     can be read (N1) over the 33 recordings, as the figures count, or (N2) over the 30 mice.
schema_version: 2
paper: doi:10.1093/sleepadvances/zpaf025
claims:
- id: fig2a-emg-recall-wt
  statement: In held-out wild-type mice UsleepEMG separates wakefulness from sleep well but tells
    the sleep stages apart poorly. It recovers 96.3% of wakefulness, 89.2% of NREM sleep and 35.3%
    of REM sleep epochs, calls 59% of REM sleep NREM sleep, and calls 6.7% of NREM sleep REM sleep.
  source: Results, Models trained on one modality, paragraph 1; Figure 2A
  quote: UsleepEMG was good at separating wakefulness from sleep; however, it did not perform well in
    differentiating between sleep stages ... Of the true REM sleep episodes, 59% were classified as
    NREM sleep, and 6.7% of the true NREM sleep episodes were predicted as REM sleep. UsleepEMG
    correctly identified 96.3% of the wakefulness epochs and 89.2% of the NREM sleep epochs ... Only
    35.3% of the true REM sleep epochs were correctly identified
  data: with_inputs
  expected:
  - quantity: UsleepEMG recall, wakefulness, WT
    value: 96.3
    tolerance: 9.63
    unit: "%"
  - quantity: UsleepEMG recall, NREM sleep, WT
    value: 89.2
    tolerance: 8.92
    unit: "%"
  - quantity: UsleepEMG recall, REM sleep, WT
    value: 35.3
    tolerance: 3.53
    unit: "%"
  - quantity: UsleepEMG, REM sleep epochs predicted as NREM sleep, WT
    value: 59
    tolerance: 5.9
    unit: "%"
  - quantity: UsleepEMG, NREM sleep epochs predicted as REM sleep, WT
    value: 6.7
    tolerance: 0.67
    unit: "%"
  criterion: METHOD S in the opening comment, with the published UsleepEMG weights (epoch 569) on the
    EMG of cohort F's wild-type mice, and the pooled confusion matrix normalized by row (Figure 2A
    legend, misclassification_EMG_v2.py). Which mice form cohort F is open; readings C1 and C2.
    Reproduced when all five values are within tolerance under a reading. Partially reproduced when
    they are not, but the stated pattern holds, that is, wakefulness has the highest recall and more
    REM sleep epochs are predicted as NREM sleep than as REM sleep.
- id: figs1c-emg-precision-wt
  statement: In held-out wild-type mice the precision of UsleepEMG is 96.7% for wakefulness, 85.4% for
    NREM sleep and only 45.5% for REM sleep.
  source: Results, Models trained on one modality, paragraph 1; Supplementary Figure S1C
  quote: The precision for UsleepEMG in wakefulness and NREM sleep was 96.7% and 85.4% ... only 45.5% of
    the epochs classified as REM sleep were manually labeled as REM sleep
  data: with_inputs
  expected:
  - quantity: UsleepEMG precision, wakefulness, WT
    value: 96.7
    tolerance: 9.67
    unit: "%"
  - quantity: UsleepEMG precision, NREM sleep, WT
    value: 85.4
    tolerance: 8.54
    unit: "%"
  - quantity: UsleepEMG precision, REM sleep, WT
    value: 45.5
    tolerance: 4.55
    unit: "%"
  criterion: The confusion matrix of fig2a-emg-recall-wt, normalized by column (Figure S1 legend,
    misclassification_EMG_v2.py), under readings C1 and C2. Reproduced when all three values are
    within tolerance under a reading; partially reproduced when two are.
  depends_on:
  - fig2a-emg-recall-wt
- id: fig2c-eeg-recall-wt
  statement: In held-out wild-type mice UsleepEEG has a high recall for wakefulness (94.7%) and NREM
    sleep (96.1%) and a lower one for REM sleep (77.8%), of which 10.3% is called wakefulness and
    11.9% NREM sleep.
  source: Results, Models trained on one modality, paragraph 2; Figure 2C
  quote: UsleepEEG achieved a high recall for both wakefulness (94.7%), NREM sleep (96.1%), and to a
    lesser extent REM sleep (77.8% ... 10.3% of the REM sleep was misclassified as wakefulness and
    11.9% of the REM sleep was misclassified as NREM sleep
  data: with_inputs
  expected:
  - quantity: UsleepEEG recall, wakefulness, WT
    value: 94.7
    tolerance: 9.47
    unit: "%"
  - quantity: UsleepEEG recall, NREM sleep, WT
    value: 96.1
    tolerance: 9.61
    unit: "%"
  - quantity: UsleepEEG recall, REM sleep, WT
    value: 77.8
    tolerance: 7.78
    unit: "%"
  - quantity: UsleepEEG, REM sleep epochs predicted as wakefulness, WT
    value: 10.3
    tolerance: 1.03
    unit: "%"
  - quantity: UsleepEEG, REM sleep epochs predicted as NREM sleep, WT
    value: 11.9
    tolerance: 1.19
    unit: "%"
  criterion: METHOD S in the opening comment, with the published UsleepEEG weights (epoch 938) on the
    channel EEG2 of cohort F's wild-type mice, and the pooled confusion matrix normalized by row
    (Figure 2C legend, misclassification_EEG_v2.py). Which mice form cohort F is open (readings C1
    and C2), and so is the electrode if the dataset does not keep the name EEG2 (readings E1 to E3).
    Reproduced when all five values are within tolerance under a combination of readings. Partially
    reproduced when the three recalls are within tolerance and the two misclassification rates are
    not both so.
- id: figs1a-eeg-precision-wt
  statement: In held-out wild-type mice UsleepEEG is precise for wakefulness (97.1%) and NREM sleep
    (92.0%) and, unlike UsleepEMG, also for REM sleep (80.7%).
  source: Results, Models trained on one modality, paragraph 2; Supplementary Figure S1A and Table S4
    (which print the values for wakefulness and NREM sleep)
  quote: as opposed to UsleepEMG, the precision ( Supplementary Figure S1A ) for REM sleep was 80.7%,
    indicating that most of the classified REM sleep was also manually labeled as REM sleep
  data: with_inputs
  expected:
  - quantity: UsleepEEG precision, wakefulness, WT
    value: 97.1
    tolerance: 9.71
    unit: "%"
  - quantity: UsleepEEG precision, NREM sleep, WT
    value: 92.0
    tolerance: 9.2
    unit: "%"
  - quantity: UsleepEEG precision, REM sleep, WT
    value: 80.7
    tolerance: 8.07
    unit: "%"
  criterion: The confusion matrix of fig2c-eeg-recall-wt, normalized by column (Figure S1 legend,
    misclassification_EEG_v2.py), under the same readings (C1 and C2, E1 to E3). Reproduced when all
    three values are within tolerance under a combination of readings; partially reproduced when two
    are.
  depends_on:
  - fig2c-eeg-recall-wt
- id: fig2-rem-hardest-stage
  statement: REM sleep is the stage both sleep stage models predict worst.
  source: Discussion, Automatic Sleep Stage Classifiers, paragraph 1; Results, Models trained on one
    modality, paragraph 2; Figure 2A and 2C
  quote: Our results show that REM sleep is the most difficult sleep stage to score
  data: with_inputs
  criterion: From the matrices of fig2a-emg-recall-wt and fig2c-eeg-recall-wt, in wild-type mice.
    Reproduced when REM sleep has both the lowest recall and the lowest precision of the three stages
    for UsleepEMG and for UsleepEEG, the two measures the Results use; partially reproduced when that
    holds for one model. It must hold under every reading of the mice and channel that is run.
  depends_on:
  - fig2a-emg-recall-wt
  - fig2c-eeg-recall-wt
- id: tables4-eeg-state-of-the-art
  statement: UsleepEEG performs on a scale similar to other published models (SPINDLE and the model of
    Grieger et al.), particularly for wakefulness and NREM sleep.
  source: Discussion, Automatic Sleep Stage Classifiers, paragraph 1; Supplementary Table S4
  quote: Comparing UsleepEEG to other state-of-the art models in the field [ 32 , 35 ], UsleepEEG performs
    on a similar scale particularly for wakefulness and NREM sleep
  data: with_inputs
  criterion: The paper names no measure of similarity. It compares its precision and recall in cohort
    F's wild-type mice with numbers printed by the other papers on their own data, given in Table S4
    as precision and recall in %. SPINDLE, wakefulness 99.3 and 98.9, NREM sleep 98.9 and 99.5;
    Grieger, wakefulness 96.2 and 98.1, NREM sleep 97.0 and 94.2. Reproduced when the precision and
    recall of UsleepEEG for wakefulness and NREM sleep computed here are within 10% of the printed
    value of both models, 10% being the protocol's usual tolerance and an assumption here; partially
    reproduced when that holds against one of the two models. The REM sleep values (98.3 and 96.8;
    87.5 and 91.8) are reported beside ours and not judged.
  depends_on:
  - fig2c-eeg-recall-wt
  - figs1a-eeg-precision-wt
- id: fig2b-emg-lor-wake-misclassified
  statement: With UsleepEMG, wakefulness is more often misclassified as NREM sleep (log-odds ratio 0.8)
    and as REM sleep (1.4) in NT1 mice than in wild-type mice.
  source: Results, Models trained on one modality, paragraph 3; Figure 2B; Supplementary Table S1 (its
    caption names Figure 2C, but its values are those of Figure 2B)
  quote: When using the UsleepEMG model, NT1 mice were significantly more likely to have an increased
    number of wakefulness-NREM sleep misclassifications (manual versus predicted; 0.8 LOR;
    Supplementary Table S1 for statistics) and wakefulness-REM sleep misclassifications (1.4 LOR
  statistics:
  - about: wakefulness predicted as NREM sleep, NT1 against WT
    test: log-odds ratio with confidence interval
    statistic: LOR = 0.818
    ci:
      level: 0.95
      low: 0.787
      high: 0.849
    n: 19 NT1 and 11 WT mice, epochs pooled
  - about: wakefulness predicted as REM sleep, NT1 against WT
    test: log-odds ratio with confidence interval
    statistic: LOR = 1.390
    ci:
      level: 0.95
      low: 1.3
      high: 1.48
    n: 19 NT1 and 11 WT mice, epochs pooled
  data: with_inputs
  expected:
  - quantity: UsleepEMG log-odds ratio, wakefulness predicted as NREM sleep
    value: 0.818
    tolerance: 0.031
  - quantity: UsleepEMG log-odds ratio, wakefulness predicted as REM sleep
    value: 1.39
    tolerance: 0.09
  criterion: METHOD S in cohort F, both genotypes. For a cell of the confusion matrix, x1 is its count
    in NT1 mice and x2 the rest of its row; x3 and x4 are the same in WT mice (Data S3). The log-odds
    ratio is ln(x1 x4 / (x3 x2)) and its interval adds and subtracts 1.96 times the root of the sum
    of the four reciprocals (Methods, Statistics; the intervals in Table S1 are on the log scale, as
    in the code, though the printed formula has an exponential). No correction for multiple
    comparisons. Reproduced when both values are within tolerance, which is the half width of the
    paper's interval. Partially reproduced when both intervals lie above zero.
- id: fig2d-eeg-lor-misclassified
  statement: With UsleepEEG, wakefulness called NREM sleep or REM sleep (log-odds ratios 0.8 and 1.3),
    NREM sleep called wakefulness or REM sleep (0.6 and 1.0) and REM sleep called wakefulness (0.6)
    are all more likely in NT1 mice than in wild-type mice.
  source: Results, Models trained on one modality, paragraph 3; Figure 2D; Supplementary Table S2
  quote: Wakefulness-NREM sleep and wakefulness-REM sleep misclassifications were more likely to occur in
    NT1 mice (compared predictions by UsleepEEG and manual labels; LOR of 0.8 and 1.3, respectively
    ... misclassifications of NREM sleep-wakefulness, NREM sleep-REM sleep, and REM sleep-wakefulness
    were more likely to occur in NT1 mice (LOR of 0.6, 1.0, and 0.6, respectively
  statistics:
  - about: wakefulness predicted as NREM sleep, NT1 against WT
    test: log-odds ratio with confidence interval
    statistic: LOR = 0.850
    ci:
      level: 0.95
      low: 0.821
      high: 0.878
    n: 19 NT1 and 11 WT mice, epochs pooled
  - about: wakefulness predicted as REM sleep, NT1 against WT
    test: log-odds ratio with confidence interval
    statistic: LOR = 1.285
    ci:
      level: 0.95
      low: 1.237
      high: 1.334
    n: 19 NT1 and 11 WT mice, epochs pooled
  - about: NREM sleep predicted as wakefulness, NT1 against WT
    test: log-odds ratio with confidence interval
    statistic: LOR = 0.610
    ci:
      level: 0.95
      low: 0.565
      high: 0.655
    n: 19 NT1 and 11 WT mice, epochs pooled
  - about: NREM sleep predicted as REM sleep, NT1 against WT
    test: log-odds ratio with confidence interval
    statistic: LOR = 1.012
    ci:
      level: 0.95
      low: 0.952
      high: 1.072
    n: 19 NT1 and 11 WT mice, epochs pooled
  - about: REM sleep predicted as wakefulness, NT1 against WT
    test: log-odds ratio with confidence interval
    statistic: LOR = 0.603
    ci:
      level: 0.95
      low: 0.537
      high: 0.668
    n: 19 NT1 and 11 WT mice, epochs pooled
  data: with_inputs
  expected:
  - quantity: UsleepEEG log-odds ratio, wakefulness predicted as NREM sleep
    value: 0.85
    tolerance: 0.029
  - quantity: UsleepEEG log-odds ratio, wakefulness predicted as REM sleep
    value: 1.285
    tolerance: 0.049
  - quantity: UsleepEEG log-odds ratio, NREM sleep predicted as wakefulness
    value: 0.61
    tolerance: 0.045
  - quantity: UsleepEEG log-odds ratio, NREM sleep predicted as REM sleep
    value: 1.012
    tolerance: 0.06
  - quantity: UsleepEEG log-odds ratio, REM sleep predicted as wakefulness
    value: 0.603
    tolerance: 0.066
  criterion: As fig2b-emg-lor-wake-misclassified, with UsleepEEG on channel EEG2 (readings E1 to E3 for
    the electrode). Reproduced when all five values are within tolerance, which is the half width of
    the paper's interval; partially reproduced when all five intervals lie above zero.
- id: fig2e-emg-amplitude-misclassified-wake
  statement: Wakefulness epochs that UsleepEMG predicts as NREM sleep or REM sleep have a lower EMG
    amplitude (root mean square) than correctly identified wakefulness, in both genotypes.
  source: Results, Models trained on one modality, paragraph 3; Figure 2E
  quote: A decreased EMG amplitude for these wakefulness-NREM sleep and wakefulness-REM sleep epochs was
    found across genotypes (expressed as RMS
  data: with_inputs
  criterion: METHOD S with UsleepEMG in cohort F. Root mean square of each 4 s epoch of the preprocessed
    EMG, averaged over a recording's epochs of each kind (manual stage by predicted stage), then
    averaged over recordings; recordings without such epochs are skipped (Figure 2E legend,
    misclassification_EMG_v2.py). The paper reports no test, so the direction of the means is judged.
    Reproduced when, in WT and in NT1 mice, the means of wakefulness predicted as NREM sleep and as
    REM sleep are both below that of wakefulness predicted as wakefulness. The finding covers both
    genotypes, so with WT mice alone it is at most partially reproduced. The number of recordings
    that show each difference is reported.
- id: fig2f-delta-wake-as-nrem
  statement: Wakefulness epochs that UsleepEEG predicts as NREM sleep have more relative delta power than
    correctly identified wakefulness.
  source: Results, Models trained on one modality, paragraph 3; Figure 2F
  quote: An increased delta power was found in wakefulness-NREM sleep epochs compared to correctly
    identified wakefulness
  data: with_inputs
  criterion: METHOD S with UsleepEEG in cohort F. Relative delta power of each epoch of the preprocessed
    EEG2 (Welch, 4 s window, Simpson's rule, over the integral of the whole spectrum; Methods, Feature
    extraction), averaged over a recording's epochs of each kind, then over recordings. The paper does
    not give the band of Figure 2F; its code uses 0.5 to 4 Hz (misclassification_EEG_v2.py), which is
    followed. No test is reported, so the direction of the means is judged. Reproduced when the mean
    of wakefulness predicted as NREM sleep exceeds that of correct wakefulness in WT and in NT1 mice,
    the genotypes Figure 2F shows; with WT mice alone at most partially reproduced. The electrode
    readings E1 to E3 apply.
- id: fig2f-delta-nrem-as-wake
  statement: NREM sleep epochs that UsleepEEG predicts as wakefulness have less relative delta power than
    correctly identified NREM sleep.
  source: Results, Models trained on one modality, paragraph 3; Figure 2F
  quote: A decreased delta power was observed for NREM sleep-wakefulness relative to NREM sleep
  data: with_inputs
  criterion: Measured as in fig2f-delta-wake-as-nrem. Reproduced when the mean of NREM sleep predicted as
    wakefulness is below that of correct NREM sleep in WT and in NT1 mice; with WT mice alone at most
    partially reproduced.
- id: fig2g-theta-wake-as-rem-unchanged
  statement: Relative theta power differs little or not at all between correctly identified wakefulness and
    wakefulness that UsleepEEG predicts as REM sleep.
  source: Results, Models trained on one modality, paragraph 3; Figure 2G
  quote: in contrast to little or no relative difference in theta power between wakefulness and
    wakefulness-REM sleep
  data: with_inputs
  criterion: Relative theta power measured as in fig2f-delta-wake-as-nrem, in the band the code uses for
    Figure 2G, 6 to 10 Hz, as the paper gives none. The paper reports no test for this absence, so it
    is judged on what Figure 2G displays, the mean over recordings with the 95% bootstrap interval
    that the code's plotting call (seaborn barplot) draws by default. Reproduced when, in WT and in
    NT1 mice, each of the two means lies inside the other's interval; not reproduced when, in either
    genotype, neither does; partially reproduced otherwise, and at most so with WT mice alone. The
    size of the difference is reported either way. That this display is the yardstick is an
    assumption.
- id: fig2g-theta-nrem-rem-misclassified
  statement: NREM sleep that UsleepEEG predicts as REM sleep has more relative theta power than correctly
    identified NREM sleep, and REM sleep predicted as wakefulness has less than correctly identified
    REM sleep, in both genotypes.
  source: Results, Models trained on one modality, paragraph 3; Figure 2G
  quote: Increased theta power in NREM sleep-REM sleep relative to NREM sleep and decreased theta power for
    REM sleep-wakefulness relative to REM sleep was found across genotypes
  data: with_inputs
  criterion: Measured as in fig2g-theta-wake-as-rem-unchanged (6 to 10 Hz, from the code). No test is
    reported, so the direction of the means is judged. Reproduced when both differences have the
    stated sign in WT and in NT1 mice; partially reproduced when three of the four do, or when both
    do in WT mice and no NT1 mice are available.
- id: fig3cd-both-models-sleep-in-scored-wake
  statement: In an NT1 mouse there are sequences the expert scored as wakefulness in which both models
    predict sleep with high certainty, with high delta or theta power in the EEG and low EMG amplitude
    when UsleepEMG predicts sleep.
  source: Results, Misclassifications by UsleepEEG and UsleepEMG, paragraph 1; Figure 3C and 3D
  quote: there were sequences where both models predicted sleep with high certainty while the expert labeled
    it as wakefulness ... the power spectrum showed either high delta or high theta power during the
    periods of high certainty for sleep ... A low EMG amplitude was observed when UsleepEMG predicted
    sleep
  data: with_inputs
  criterion: The paper shows two 120 s sequences of one unnamed NT1 mouse and defines neither "high
    certainty" nor "high" power. The code elsewhere takes a stage as certain above a probability of 0.8
    (experiments_v2.py), which is used here as an assumption. In the NT1 mice of cohort F, epochs
    scored as wakefulness in which both models give NREM sleep or REM sleep a probability above 0.8
    are collected. Reproduced when at least one mouse has such epochs, and their mean relative delta
    or theta power (bands of Figure 2F and 2G) is above, and their mean EMG root mean square below,
    those of the same mouse's correctly identified wakefulness.
- id: fig3e-delta-attacks-as-nrem
  statement: Both models assign delta attacks a high probability of NREM sleep.
  source: Results, Misclassifications by UsleepEEG and UsleepEMG, paragraph 2; Figure 3E
  quote: For delta attacks, both models predicted a high probability of NREM sleep, and the data exhibited
    the characteristics of NREM sleep
  data: with_inputs
  criterion: Shown for one sequence of one unnamed NT1 mouse. Two readings, (a) that sequence, if it can be
    identified, and (b) all epochs of cohort F labeled as delta attack. Reproduced when, under a
    reading, NREM sleep has the highest mean probability of the three stages for UsleepEEG and for
    UsleepEMG; partially reproduced when that holds for one model.
- id: fig3f-cataplexy-by-model
  statement: UsleepEEG labels cataplexy as wakefulness, while UsleepEMG detects it as NREM sleep or REM
    sleep.
  source: Results, Misclassifications by UsleepEEG and UsleepEMG, paragraph 2; Figure 3F
  quote: Although there was an increase in theta power during the period of cataplexy, UsleepEEG still
    labeled it as wakefulness. Cataplexy was detected as NREM sleep/REM sleep by UsleepEMG
  data: with_inputs
  criterion: Shown for one sequence of one unnamed NT1 mouse. Two readings, (a) that sequence, if it can be
    identified, and (b) all epochs of cohort F labeled as cataplexy. Reproduced when, under a reading,
    more than half of the epochs are predicted as wakefulness by UsleepEEG and more than half as NREM
    sleep or REM sleep by UsleepEMG; partially reproduced when one of the two holds.
- id: fig4a-pca-separates-genotypes
  statement: The first two principal components of the extracted features separate wild-type from NT1 mice.
  source: Results, Feature extraction from each sleep stage, paragraph 1; Figure 4A
  quote: A clear separation of WT mice and NT1 mice was observed suggesting that the computed features could
    differentiate the two genotypes
  data: with_inputs
  criterion: METHOD F features of cohort F (96 per recording), reduced to two principal components. The
    code of this figure is not published. Whether the features were standardized before the PCA is not
    said; readings are (a) standardized, as for the classifier, and (b) as computed. The paper gives
    no measure of separation, so Figure 4A is the yardstick, where by eye one straight line leaves one
    of the 33 points on the wrong side. Reproduced when, under a reading, a straight line in the plane
    of the two components leaves at most one recording on the wrong side. This measure is an
    assumption.
- id: fig4b-nt1-classifier-accuracy
  statement: The NT1 classifier trained on features of both hypnograms (the ensemble pipeline) tells NT1
    from wild-type mice with a leave-one-subject-out accuracy of 0.97, one NT1 mouse being missed.
  source: Results, Feature extraction from each sleep stage, paragraph 1; Figure 4B and Figure 5B
  quote: The features were thus used to train the NT1 classifier using 5-fold cross-validation, which
    achieved an accuracy of 0.97
  data: with_inputs
  expected:
    quantity: ensemble pipeline, leave-one-subject-out accuracy
    value: 0.97
    tolerance: 0.097
  criterion: METHOD F in cohort F with all 96 features. The accuracy is that of the outer
    leave-one-subject-out loop (Abstract; Methods, Model training), each prediction compared with the
    genotype of its own recording. It is read over recordings (N1) or over mice (N2). Reproduced when
    it is within tolerance under a reading. Figure 4B's counts (14 WT correct, 0 WT wrong, 18 NT1
    correct, 1 NT1 wrong) are shown beside ours.
- id: fig4c-important-features
  statement: The features that weigh most in the NT1 classifier include the average bout length of NREM sleep
    and of wakefulness, known marks of NT1, and slow-delta power in REM sleep.
  source: Results, Feature extraction from each sleep stage, paragraph 1; Figure 4C
  quote: Some of the most important features as determined by the model coincide with well-known
    characteristics of the NT1 phenotype, such as the average bout length of wakefulness and NREM sleep
    while other features, such as increased slow-delta power in REM sleep, might be additional features
  data: with_inputs
  criterion: METHOD F, final model trained on all of cohort F, features ranked by the absolute value of
    their coefficient (exp_a.py). The penalty is the most frequent value over folds, and each tied
    value is run, since the paper does not say how one was chosen. Figure 4C lists 15 features, with
    importance 2.38 for the UsleepEEG average bout length of NREM sleep, 1.50 for UsleepEEG slow delta
    in REM sleep and 1.31 for the UsleepEEG average bout length of wakefulness. Reproduced when all
    three are among the 15 highest and both bout lengths are shorter on average in NT1 mice, as Figure
    4C marks them; partially reproduced when two of the three are among them. The direction of slow
    delta is reported and not judged, because the Results say increased in NT1 mice and Figure 4C says
    decreased.
- id: fig5b-global-pipeline-drop
  statement: A classifier on features averaged over the whole recording, without sleep stages (the global
    pipeline), performs clearly worse, with an accuracy of 0.79.
  source: Results, Performance of different pipelines, paragraph 1; Figure 5B
  quote: Although the pipeline is much simpler, there was a clear drop in performance (0.79 accuracy
  data: with_inputs
  expected:
    quantity: global pipeline, leave-one-subject-out accuracy
    value: 0.79
    tolerance: 0.079
  criterion: METHOD F in cohort F with one value per recording for each of the seven EEG powers and the EMG
    root mean square, averaged over all epochs. The Methods, the Results and the code give eight
    features, which is followed; the legend of Figure 5 says nine but names the same eight. Reproduced
    when the accuracy, over recordings (N1) or mice (N2), is within tolerance and below that of
    fig4b-nt1-classifier-accuracy. The drop itself is not significant in the paper (Table S3, p =
    0.07).
  depends_on:
  - fig4b-nt1-classifier-accuracy
- id: fig5b-single-modality-pipelines
  statement: Using the EEG hypnogram alone gives most of the gain and matches the ensemble pipeline
    (accuracy 0.97, one mouse misclassified), while the EMG hypnogram alone reaches 0.91.
  source: Results, Performance of different pipelines, paragraph 1; Figure 5B and its legend (the value 0.91
    is printed in the figure only)
  quote: We found that the EEG pipeline provided most of the performance gain and performed similarly to the
    Ensemble Pipeline
  data: with_inputs
  expected:
  - quantity: single-EEG pipeline, leave-one-subject-out accuracy
    value: 0.97
    tolerance: 0.097
  - quantity: single-EMG pipeline, leave-one-subject-out accuracy
    value: 0.91
    tolerance: 0.091
  criterion: METHOD F in cohort F with the 48 features from the UsleepEEG hypnogram, and with the 48 from the
    UsleepEMG hypnogram; both sets hold EEG powers and EMG root mean square (Methods, Test of
    Alternative Pipelines; exp_a.py). Accuracy over recordings (N1) or mice (N2). Reproduced when both
    values are within tolerance under one reading and the single-EEG accuracy is at least that of the
    single-EMG pipeline; partially reproduced when only the single-EEG value is within tolerance.
  depends_on:
  - fig4b-nt1-classifier-accuracy
- id: fig5b-multichannel-pipeline
  statement: A pipeline built on one sleep stage model that takes EEG and EMG together makes one more wrong
    prediction than the ensemble pipeline (accuracy 0.94 against 0.97).
  source: Results, Performance of different pipelines, paragraph 1; Figure 5B (the value 0.94 is printed in
    the figure only)
  quote: we tested how a sleep stage model that relied on both EEG and EMG signals (i.e. a multi-channel
    pipeline) compared to the Ensemble approach, and found that it resulted in one additional incorrect
    prediction
  data: with_inputs
  expected:
    quantity: multi-channel pipeline, leave-one-subject-out accuracy
    value: 0.94
    tolerance: 0.094
  criterion: METHOD F in cohort F with the 48 features from the hypnogram of UsleepEEG,EMG (published
    weights, epoch 984, channels EEG2 and EMG). Reproduced when the accuracy is within tolerance, over
    recordings (N1) or mice (N2), and the pipeline makes exactly one more wrong prediction than the
    ensemble pipeline; partially reproduced when only the accuracy is within tolerance.
  depends_on:
  - fig4b-nt1-classifier-accuracy
- id: tables3-pipelines-not-different
  statement: None of the ten pairwise comparisons between the five pipelines shows a significant difference.
  source: Results, Performance of different pipelines, paragraph 1; Supplementary Table S3
  quote: All the models were tested against each other with a McNemar test ( Supplementary Table S3 ).
    Although none of the pipeline comparisons yielded significant differences
  statistics:
  - about: global against single-EEG pipeline
    test: McNemar test
    p: 0.07
    n: 33 recordings
  - about: global against single-EMG pipeline
    test: McNemar test
    p: 0.29
    n: 33 recordings
  - about: global against multi-channel pipeline
    test: McNemar test
    p: 0.18
    n: 33 recordings
  - about: global against ensemble pipeline
    test: McNemar test
    p: 0.07
    n: 33 recordings
  - about: single-EEG against single-EMG pipeline
    test: McNemar test
    p: 0.5
    n: 33 recordings
  - about: single-EEG against multi-channel pipeline
    test: McNemar test
    p: 1
    n: 33 recordings
  - about: single-EEG against ensemble pipeline
    test: McNemar test
    p: 1
    n: 33 recordings
  - about: single-EMG against multi-channel pipeline
    test: McNemar test
    p: 1
    n: 33 recordings
  - about: single-EMG against ensemble pipeline
    test: McNemar test
    p: 0.5
    n: 33 recordings
  - about: multi-channel against ensemble pipeline
    test: McNemar test
    p: 1
    n: 33 recordings
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test, the McNemar test with the binomial distribution
    (statsmodels, exact; Methods, Statistics; exp_a.py) on the paired leave-one-subject-out predictions
    of each pair of pipelines. The paper does not state its threshold; 0.05, the usual one, is taken.
    No correction is described. Reproduced when all ten p-values are at or above 0.05; not reproduced
    when any is below. The counts of discordant recordings are reported either way.
  depends_on:
  - fig4b-nt1-classifier-accuracy
  - fig5b-global-pipeline-drop
  - fig5b-single-modality-pipelines
  - fig5b-multichannel-pipeline
- id: fig6b-progression-cohort-g
  statement: In a held-out cohort of seven DTA mice recorded at weeks 0, 2, 4 and 6 of the disease, the
    pipeline's NT1 probability follows disease progression in every mouse.
  source: Results, The automated pipeline successfully captures disease progression, paragraph 1; Figure 6B;
    Discussion, paragraph 1 (accuracy of 100% on cohort G)
  quote: As shown in Figure 6B , the pipeline correctly captured disease progression across weeks for all mice
  data: with_inputs
  criterion: METHOD F, final ensemble model trained on cohort F, applied to cohort G (channel EEG1 in the
    code; features standardized within cohort G over all weeks in the code, with cohort F's mean and
    spread as a variant). The paper does not define "captured". A steady rise is not meant, as two
    mice in Figure 6B have a lower probability at week 6 than at week 4. It is taken from Figure 6B
    and its line at 0.5. Reproduced when all seven mice are below 0.5 at week 0 and above 0.5 at weeks
    4 and 6, as in the figure; partially reproduced when that holds for at least four of the seven.
    The values at week 2 are reported.
  depends_on:
  - fig4c-important-features
- id: fig6ef-artifacts-degrade
  statement: In cohort H the pipeline classifies every mouse with artifact-free recordings correctly (3 of 3 WT,
    3 of 3 NT1) but fails in part when recordings contain excessive noise (2 of 5 WT, 2 of 3 NT1).
  source: Results, The automated pipeline successfully captures disease progression, paragraph 1; Figure 6E
    and 6F (the counts are printed in the figure only)
  quote: The pipeline accurately detected WT and NT1 mice when the data was artifact free but failed when
    recordings contained excessive noise
  data: with_inputs
  expected:
  - quantity: artifact-free WT mice classified correctly, of 3
    value: 3
    tolerance: 0
  - quantity: artifact-free NT1 mice classified correctly, of 3
    value: 3
    tolerance: 0
  - quantity: WT mice with artifacts classified correctly, of 5
    value: 2
    tolerance: 0
  - quantity: NT1 mice with artifacts classified correctly, of 3
    value: 2
    tolerance: 0
  criterion: METHOD F, final ensemble model trained on cohort F, applied to cohort H (channel EEG1 and
    experiments 4 and 5 of each mouse in the code). Tolerances are zero because these are counts of
    few mice. How mice were sorted into those with and without artifacts is not said; readings are (a)
    the paper's own list, if it comes with the data, and (b) sorting by eye on the power spectra and
    traces, as Figure 6C and 6D show them. Reproduced when all four counts match under a reading.
    Partially reproduced when all artifact-free mice are correct and the share correct is lower among
    mice with artifacts.
  depends_on:
  - fig4c-important-features
- id: disc-held-out-accuracy
  statement: The pipeline is correct for 71.4% of the mice of cohort H, and over cohorts G and H together
    reaches an accuracy of 80%, a sensitivity of 92% and a specificity of 62%.
  source: Discussion, paragraph 1
  quote: The pipeline achieves an accuracy of 97% ( Figure 4 ) 100% on hold-out cohort G ( Figure 6 ), and
    71.4% on cohort H ( Figure 6 ). Subject-wise average on both these cohorts results in an accuracy of
    80%, a sensitivity of 92%, and a specificity of 62%
  data: with_inputs
  expected:
  - quantity: accuracy, cohort H
    value: 71.4
    tolerance: 7.14
    unit: "%"
  - quantity: accuracy, cohorts G and H
    value: 80
    tolerance: 8
    unit: "%"
  - quantity: sensitivity, cohorts G and H
    value: 92
    tolerance: 9.2
    unit: "%"
  - quantity: specificity, cohorts G and H
    value: 62
    tolerance: 6.2
    unit: "%"
  criterion: The predictions of fig6b-progression-cohort-g and fig6ef-artifacts-degrade, at a threshold of 0.5,
    one outcome per mouse. How the four recordings of a cohort G mouse become one outcome is not said;
    readings are (a) correct when the final week is predicted NT1, and (b) correct when week 0 is below
    0.5 and the final week above. Each mouse of cohort G counts as one NT1 mouse, as 12 of 13 gives
    the printed sensitivity and 5 of 8 the specificity. Reproduced when all four values are within
    tolerance under a reading; partially reproduced when cohort H's accuracy is and another is not.
  depends_on:
  - fig6b-progression-cohort-g
  - fig6ef-artifacts-degrade
E
python tools/claims_check.py claims/rose-2025.yaml paper/10.1093-sleepadvances-zpaf025.txt; echo exit $?
grep -nE "—|–|\brather\b" claims/rose-2025.yaml; git status --short | head; grep -c 'criterion:' claims/rose-2025.yaml; grep -c 'statistics:' claims/rose-2025.yaml; grep -c 'expected:' claims/rose-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python -I -W ignore -c "
import pymupdf,sys
open(sys.argv[2],'w').write(pymupdf.open(sys.argv[1])[0].get_text())" $TMPDIR/supp/img6.pdf $TMPDIR/tableS3.txt
python tools/claims_check.py claims/rose-2025.yaml paper/10.1093-sleepadvances-zpaf025.txt $TMPDIR/tableS3.txt; echo exit $?
grep -n "claims_check" -r .github docs tools 2>/dev/null | head; git status --short paper claims
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/rose-2025.yaml'));ids={c['id'] for c in d['claims']}
print([x for c in d['claims'] for x in c.get('depends_on',[]) if x not in ids])
for c in d['claims']:
    for k in('statement','criterion','source'): 
        if c[k].rstrip()[-1] not in '.)0123456789ABCDEFGS' : print(c['id'],k,c[k][-40:])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/rose-2025.yaml` with 26 claims; nothing essential was missing. However, the dataset can probably test only the wild-type (WT) sleep-staging claims.

**Text read**
- I read the version of record (Europe PMC, PMC12163710), including Methods and supplement.
- `paper/` had no PDF, so I took the figures and formulas from PubMed Central's open-access PDF.
- Figures S1–S2 and Tables S3–S4 are images inside the supplement file, so I read them there.
- I read the authors' code (`laulaurose/usleep-mouse`, commit `4e4d5dd`). It includes the three trained sleep-stage models.
- For the dataset, I read only the archive's title and description.

**Claims**

| Item | Count |
|---|---|
| Claims, all with quotes and criteria | 26 |
| With reported statistics | 3 (17 tests or intervals) |
| With expected values | 12 |

- **Quote check:** all quotes, the schema and the claim links pass. Against the paper text alone, the checker exits non-zero on two Table S3 p-values (0.29 and 0.18). I confirmed both in the table image, and adding its text gives 0 problems.
- **Data field:** every claim is marked `with_inputs`, because all depend on the trained models.

**Details the paper leaves open, with the readings named**
- **Held-out WT mice (cohort F):** no identifiers are given. The readings are the dataset's own marking, or all WT mice of that lab, most of which trained the models.
- **EEG channel:** the code uses "EEG2" but not its position. The readings are that name, the frontal channel or the parietal channel.
- **Accuracy counts:** the text gives 30 mice, but the figures count 33 recordings. Both are readings.
- **Classifier for narcolepsy type 1 (NT1):** the paper doesn't say how the final penalty was chosen or how held-out cohorts were standardized. The code's choices are followed; tied penalties are each run, and cohort F scaling is a variant.
- **Undefined terms:** these are "clear separation", "similar scale", "high certainty", "little or no difference" and "captured progression". Each has a stated yardstick, mostly marked as an assumption.
- **Other:** also open are standardization before the PCA, how mice were sorted by artifacts, which Figure 3 sequences were used, and how cohort G's four recordings become one outcome.

**Inconsistencies in the paper**
- The text says slow-delta power in REM sleep is increased in NT1 mice, but Figure 4C says decreased. The direction is reported, not judged.
- The global pipeline has eight features in the text but nine in the Figure 5 legend.
- Table S1's caption cites Figure 2C, but its values are those of Figure 2B.

**What the dataset can test**
- The archive describes 92 healthy mice and no NT1 mice; the paper offers its data only on request.
- The six WT staging claims look testable. The four claims comparing EMG amplitude or EEG power across both genotypes can be at most partially reproduced.
- The other 16 claims need NT1 recordings.

## End of run

43 turns, 6 minutes, $2.70 at API prices, result: success.
