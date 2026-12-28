# bellet-2021 · claims · run 50969981908

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; ls -la paper claims tools; wc paper/*
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Bash**

```bash
ls -la paper; ls claims tools; wc paper/*.txt; head -c 1500 paper/*.txt; cat tools/claims_check.py | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -n '=== page\|^=== ' paper/*.txt | head -120; grep -rn -A12 'CJ9N-6CZ' targets* papers/datasets/bellet-2021.yaml 2>/dev/null | cut -c1-1500 | head -40; cat papers/datasets/bellet-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR<=900' paper/*.txt | awk 'length>0' | paste -sd' ' | fold -w 4000 -s | head -c 60000 | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>=539 && NR<=1482' paper/*.txt | awk 'length>0' | paste -sd' ' | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>=539 && NR<=1482' paper/*.txt | awk 'length>0' | paste -sd' ' | tail -c +29001 | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>=1482 && NR<=1745' paper/*.txt | awk 'length>0' | paste -sd' ' | grep -v zzz | head -c 6000; echo; echo =====SUPP; awk 'NR>=1745 && NR<=2420' paper/*.txt | awk 'length>0' | paste -sd' ' | head -c 22000
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is the published Cell Reports version with its supplement, and the Methods are there. I still have to read the rest of the Methods, the supplementary tables and the linked code.

**Agent calls Bash**

```bash
awk 'NR>=505 && NR<=539' paper/*.txt | paste -sd' '; echo; echo ====; awk 'NR>=1482 && NR<=1745' paper/*.txt | awk 'length>0' | paste -sd' ' | tail -c +5700
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>=2414 && NR<=3600' paper/*.txt | awk 'length>0' | paste -sd' ' | head -c 9000;echo; echo ....; awk 'NR>=3580 && NR<=5222' paper/*.txt | awk 'length>0' | paste -sd' ' | head -c 18000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>=5222 && NR<=5290' paper/*.txt | paste -sd' ' | head -c 2500; mkdir -p $TMPDIR/z; cd $TMPDIR/z; curl -sS -m 60 https://zenodo.org/api/records/10665315 | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/z; curl -sSL -m 300 -o ../c.zip https://zenodo.org/api/records/10665315/files-archive; ls -la ..; unzip -o -q ../c.zip; ls -la; for z in *.zip; do unzip -l "$z"; done
```

**Agent calls Bash**

```bash
awk 'NR>=428 && NR<=505' paper/*.txt | paste -sd' '
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat $TMPDIR/c.zip; echo; curl -sS -m 60 https://zenodo.org/api/records/10665315/files | head -c 1500; mkdir -p $TMPDIR/g; cd $TMPDIR; git ls-remote https://github.com/mebellet/PFCSequenceModels; git clone --filter=blob:none --no-checkout https://github.com/mebellet/PFCSequenceModels g/repo; git -C g/repo log --oneline | head; git -C g/repo tag; git -C g/repo ls-tree -r HEAD --name-only | head -100
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/g/repo && git checkout -q v1.2 && ls -la && cat README.md && cat > $TMPDIR/nb.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f'--- [{i}] {c["cell_type"]}')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if t.strip(): print('>>> OUT:',t[:1500])
E
for f in *.ipynb; do python3 -I $TMPDIR/nb.py "$f" > "$TMPDIR/${f// /_}.txt"; wc "$TMPDIR/${f// /_}.txt"; done; cat $TMPDIR/preprocessing.ipynb.txt $TMPDIR/Figure_3.ipynb.txt
```

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d0333e9f-0568-4982-af69-b5cf36c762e1/tool-results/blnupjv3z.txt

Preview (first 2KB):
total 3116
drwxr-xr-x 3 runner runner    4096 Dec 22 04:26 .
drwxr-xr-x 3 runner runner    4096 Dec 22 04:26 ..
drwxr-xr-x 7 runner runner    4096 Dec 22 04:26 .git
-rw-r--r-- 1 runner runner  754658 Dec 22 04:26 Figure 2.ipynb
-rw-r--r-- 1 runner runner  687345 Dec 22 04:26 Figure 2_supplement.ipynb
-rw-r--r-- 1 runner runner  180271 Dec 22 04:26 Figure 3-supplement2.ipynb
-rw-r--r-- 1 runner runner  302282 Dec 22 04:26 Figure 3.ipynb
-rw-r--r-- 1 runner runner   13847 Dec 22 04:26 Figure 3_supplement.ipynb
-rw-r--r-- 1 runner runner   88771 Dec 22 04:26 Figure 4.ipynb
-rw-r--r-- 1 runner runner   62624 Dec 22 04:26 Figure 5.ipynb
-rw-r--r-- 1 runner runner 1055057 Dec 22 04:26 Figure 6.ipynb
-rw-r--r-- 1 runner runner     472 Dec 22 04:26 README.md
-rw-r--r-- 1 runner runner    8620 Dec 22 04:26 preprocessing.ipynb
# PFCSequenceModels
Code used in Bellet et al. (link will be added here)
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/preprocessing.ipynb.txt; head -c 21000 $TMPDIR/Figure_3.ipynb.txt
```

```
--- [0] code
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
plt.rcParams["font.family"] = "Arial"

# functions for PSTH
from scipy.signal import gaussian
from scipy.ndimage import filters
def rate_binning(spike_times,time_bins,binsize):
[... 728 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +21001 $TMPDIR/Figure_3.ipynb.txt
```

**Agent calls Bash**

```bash
head -c 28000 $TMPDIR/Figure_4.ipynb.txt
```

```
ing the ndarray
  return array(a, dtype, copy=False, order=order, subok=True)

>>> OUT: Session 1
Session 2
Session 3
Session 4
Session 5
Session 6

--- [7] markdown
Item number decoding
--- [8] code
soa = .6
shift = binsize*4 # by how much to shift to take into account stimulus response (ms)
num_bins = int(.6/binsize ) # how large averaging window is for each item 
K = 10 # 10-fold cv
print('Shifting by %s ms the label of each item'%(shift*1000))
print('Averaging window for each item (ms): %s'%(num_bins*binsize*1000))
seq_start_bin = int(np.round(abs(time_bins[0])/binsize))
[... 426 more lines not kept]
```

```
--- [0] code
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
from sklearn import preprocessing
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
plt.rcParams["font.family"] = "Arial"
from sklearn.metrics import roc_auc_score

# functions 
from skimage.measure import label
[... 687 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/Figure_4.ipynb.txt; cat $TMPDIR/Figure_5.ipynb.txt
```

```
py/core/_methods.py:163: RuntimeWarning: invalid value encountered in true_divide
  ret, rcount, out=ret, casting='unsafe', subok=False)
/Library/Frameworks/Python.framework/Versions/3.6/lib/python3.6/site-packages/numpy/core/_methods.py:234: R
>>> OUT: <Figure size 324x288 with 2 Axes>
--- [10] markdown
### Effect of distance from global deviant
--- [11] code
# get all global deviant trials and plot average global context response as a function of the distance from the global deviant trials
trials_around = np.arange(-3,6)
# selectrion criteria: global deviant trial and next 5 trials in same session & same block

glob_criterion = Global[Include==1][abs(trials_around[0]):-trials_around[-1]]==1
noglob_criterion = glob_criterion.copy()# check if no global deviants around
for shift in trials_around:
    if shift==0:
        continue
    elif shift<trials_around[-1]:
        noglob_criterion = (noglob_criterion==1) & (Global[Include==1][abs(trials_around[0])+shift:-trials_around[-1]+shift]==0)
    else:
        noglob_criterion = (noglob_criterion==1) & (Global[Include==1][abs(trials_around[0])+shift:]==0)
[... 318 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^--- \[1\]/{f=1} f' $TMPDIR/Figure_2.ipynb.txt | head -c 29000
```

```
--- [1] markdown
Load preprocessed data and extract sequence variables
--- [2] code
# parameters
animal_id = 'A11' # A11, H07
exp = 'classical' # 'wang or classical
out_path = '/Volumes/Bellet/PhD/Local_Global/processedData/%s/'%animal_id # path to the data

# load preprocessed data
df = pd.read_pickle(os.path.join(out_path,'%s_stims_spikes_dataframe_SU_classical.pkl'%(animal_id)))
--- [3] code
# extract basic variables
dates = np.unique(df.date)
ndates = len(dates)
nitems = np.max(df.ItemID)
stimID = np.unique(df.StimID)
nstim = len(stimID)
print(list(df.keys()))
print('Recording dates:',dates)
>>> OUT: ['PFC_SU', 'Channel', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
[... 656 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^--- \[1\]/{f=1} f' $TMPDIR/Figure_2.ipynb.txt | tail -c +29001 | head -c 22000; echo; echo "#### F3supp"; cat $TMPDIR/Figure_3_supplement.ipynb.txt
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d0333e9f-0568-4982-af69-b5cf36c762e1/tool-results/bgs25ezlu.txt

Preview (first 2KB):
fill_between(time_bins_gauss+binsize,av-sem,av+sem,linewidth=0,alpha=.2,color=stim_colors[c])
        ax[i,0].plot(time_bins_gauss+binsize,av,linewidth=1,label=labels[0][c],color=stim_colors[c])
    ax[i,0].legend(bbox_to_anchor=(0.7,1))
    # local selectivity
    for c in range(2):
        ind = (Local[sess]==c) & (Global[sess]==0) & (StimID[sess]==0) & (Include[sess]==1)
        av = np.mean(MUA_smooth[sess][ind,neuron_id,:],0)
        sem = np.std(MUA_smooth[sess][ind,neuron_id,:],0)/np.sqrt(sum(ind))
        ax[i,1].fill_between(time_bins_gauss+binsize,av-sem,av+sem,linewidth=0,alpha=.2,color=Aloc_colors[c])
        ax[i,1].plot(time_bins_gauss+binsize,av,linewidth=1,label=labels[1][c],color=Aloc_colors[c])
    ax[i,1].legend(bbox_to_anchor=(0.7,1))
    for c in range(2):
        ind = (Local[sess]==c) & (Global[sess]==0) & (StimID[sess]==1) & (Include[sess]==1)
        av = np.mean(MUA_smooth[sess][ind,neuron_id,:],0)
        sem = np.std(MUA_smooth[sess][ind,neuron_id,:],0)/np.sqrt(sum(ind))
        ax[i,2].fill_between(time_bins_gauss+binsize,av-sem,av+sem,linewidth=0,alpha=.2,color=Bloc_colors[c])
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/Figure_3-supplement2.ipynb.txt | awk '/^--- \[1\]/{f=1} f' | head -c 29500
```

```
--- [1] markdown
Load preprocessed data and extract sequence variables
--- [2] code
# parameters
animal_id = 'A11' # A11, H07
exp = 'classical' # 'wang or classical
out_path = '/Volumes/Bellet/PhD/Local_Global/processedData/%s/'%animal_id # path to the data

# load preprocessed data
df = pd.read_pickle(os.path.join(out_path,'%s_stims_spikes_dataframe.pkl'%(animal_id)))

# extract basic variables
dates = np.unique(df.date)
ndates = len(dates)
nitems = np.max(df.ItemID)
stimID = np.unique(df.StimID)
nstim = len(stimID)
print(list(df.keys()))
print('Recording dates:',dates)

[... 449 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^--- \[1\]/{f=1} f' $TMPDIR/Figure_2_supplement.ipynb.txt | head -c 29500
```

```
--- [1] markdown
Load preprocessed data and extract sequence variables
--- [2] code
# parameters
animal_id = 'A11' # A11, H07
exp = 'classical' # 'wang or classical
out_path = '/Volumes/Bellet/PhD/Local_Global/processedData/%s/'%animal_id # path to the data

# load preprocessed data
df = pd.read_pickle(os.path.join(out_path,'%s_stims_spikes_dataframe_SU_classical.pkl'%(animal_id)))
--- [3] code
# extract basic variables
dates = np.unique(df.date)
ndates = len(dates)
nitems = np.max(df.ItemID)
stimID = np.unique(df.StimID)
nstim = len(stimID)
print(list(df.keys()))
print('Recording dates:',dates)
>>> OUT: ['PFC_SU', 'Channel', 'TrialID', 'ItemID', 'StimID', 'StimName', 'StimOn', 'blockID', 'blockType', 'date', 'StimDur', 'ISIDur', 'RewardOn']
[... 664 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/Figure_3_supplement.ipynb.txt; grep -n "^from\|^import" $TMPDIR/Figure_2.ipynb.txt; grep -rniE "participation|abs\(coef|cross-cond|xx trials|fdr_bh|method *=" $TMPDIR/*.ipynb.txt | cut -c1-250; tail -c 6500 $TMPDIR/Figure_2.ipynb.txt
```

```
--- [0] code
# imports
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
from glob import glob as glob
import os
from neo import io
import seaborn as sb
from sklearn import preprocessing
import matplotlib as mpl
mpl.rcParams['pdf.fonttype'] = 42
mpl.rcParams['ps.fonttype'] = 42
plt.rcParams["font.size"]= 12
plt.rcParams["font.family"] = "Arial"


 
--- [1] markdown
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 $TMPDIR/Figure_6.ipynb.txt
```

```
--- [0] markdown
# Control experiments: alternation vs. change
--- [1] code
# imports and functions
import numpy as np
from matplotlib import pyplot as plt
from scipy import signal
import pandas as pd
import scipy.io as sio
#from scipy.signal import savgol_filter
from scipy.signal import butter, lfilter
#from sklearn import mixture#
from glob import glob as glob
import os
import scipy.io as io
from scipy.ndimage import gaussian_filter1d
from skimage.measure import label
import seaborn as sb
import h5py
from scipy.signal import gaussian
[... 787 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 $TMPDIR/Figure_6.ipynb.txt
```

```
prob = np.zeros((4,ntr,total_bins))*np.nan
for j in range(4):
    if j==0:
        signal[j,:,:nbins] = np.mean(MUAc[3:,:][ind-3+j,:],1)#[:-int(tpre/step)]
        prob[j,:,:nbins] = Prob[3:,:][ind-3+j,:]
    else:
        signal[j,:,int(np.round(j*soa/step)):int(np.round(tpre/step + (j+1)*soa/step+(tpost-soa-binsize)/step))] = np.mean(MUAc[3:,:][ind-3+j,:],1)
        prob[j,:,int(np.round(j*soa/step)):int(np.round(tpre/step + (j+1)*soa/step+(tpost-soa-binsize)/step))] = Prob[3:,:][ind-3+j,:]
# plot
y = [signal,prob]
for i in range(2):
    for j in range(4):
        av = np.mean(y[i][j,:],0)
        sem = np.std(y[i][j,:],0)/np.sqrt(ntr)
        ax[i,3].plot(np.arange(0,total_bins*step,step)-tpre + binsize,av,color=colors[:,j],linewidth=1)
        ax[i,3].fill_between(np.arange(0,total_bins*step,step)-tpre + binsize,av-sem,av+sem,alpha=.2,color=colors[:,j])
ax[0,3].set_title('ABCD')
for i in range(2):
    ymin,ymax = ax[i,3].get_ylim()
    for k in range(4):
[... 654 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import re,glob,collections
L=open(glob.glob('paper/*.txt')[0]).read().split('\n')
tok=[t for l in L[2413:3580] for t in l.split()]
i=tok.index('0'); 
vals=[]
nums=[t for t in tok if re.fullmatch(r'-?\d+(\.\d+)?',t)]
# rows: id rec + 18 values
rows=[];k=nums.index('0',1) if nums[0]!='0' else 0
s=' '.join(nums); 
start=[j for j in range(len(nums)) if nums[j]=='0' and nums[j+1]=='1' and nums[j+2]=='0.42'][0]
nums=nums[start:]
for r in range(0,len(nums)-19,20): rows.append([float(x) for x in nums[r:r+20]])
rows=[r for n,r in enumerate(rows) if r[0]==n]
print(len(rows),rows[-1])
for thr in (0.01,0.0051):
  C=collections.defaultdict(list)
  for r in rows:
    p=[r[4+3*v] for v in range(6)]  # stim loc glob loc:glob loc:stim stim:glob
    sg=[x<thr for x in p]
    m=sum(sg[:3]); inter=any(sg[3:])
    c='NMS' if inter else 'LMS' if m>1 else 'CS_'+'SLG'[sg[:3].index(True)] if m==1 else 'NS'
    C[int(r[1])].append((c,sg))
  n=sum(len(v) for v in C.values())
  allc=collections.Counter(c for v in C.values() for c,_ in v)
  print(thr,{k:v/n for k,v in allc.items()}, {k:round(sum(sum(c==k for c,_ in v)/len(v) for v in C.values())/6,3) for k in allc}, [ (nm,sum(s[j] for v in C.values() for _,s in v)/n, sum(sum(s[j] for _,s in v)/len(v) for v in C.values())/6) for nm,j in (('L:G',3),('L:S',4),('S:G',5))],{k:len(v) for k,v in C.items()})
for a,b,n,name in ((3590,4549,0,'S3'),(4549,5222,0,'S4')):
  pass
txt=' '.join(L)
for name,seg in (('A',txt[txt.index('=== page 11 === Recording Channel') if '=== page 11 === Recording Channel' in txt else 0:]),):
  pass
t=re.sub(r'\s+',' ',txt); a=t.index('=== page 11 === Recording Channel N'); m=t.index('Table S3. Statistics',a); e=t.index('Table S4. Statistics',m)
for nm,seg in (('A',t[a:m]),('H',t[m:e])):
  R=re.findall(r'(\d+) (\d+) (\d+) (\d+) [\d.]+ [\d.]+ (\d+) [\d.]+ [\d.]+ (-?[\d.]+) p<0.01',seg)
  c=collections.defaultdict(lambda:[0,0])
  for r in R: c[int(r[1])][float(r[5])>0]+=1
  print(nm,len(R),dict(c),'mean xx<xY',sum(v[0] for v in c.values())/len(c),'xx>xY',sum(v[1] for v in c.values())/len(c))
E
python3 $TMPDIR/t.py
```

Result: not kept, because it reads the paper's text.

**Agent**

The tables agree with the text's counts to within rounding. The bars marking significant time bins appear only in the figures, so I'm rendering those pages now.

**Agent calls Bash**

```bash
sed -i 's/(0.01,0.0051)/(0.011,)/' $TMPDIR/t.py; python3 $TMPDIR/t.py | head -3; grep -n "PPC\|parietal" paper/*.txt | head; which pdftoppm; python3 -c "import fitz" 2>&1; cd $TMPDIR; P=paper; cat > r.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1])
for n in map(int,sys.argv[3].split(',')): d[n-1].get_pixmap(dpi=170).save(f"{sys.argv[2]}{n}.png")
E
python3 r.py $P/10.1101-2021.10.04.463064.pdf m 6,8,9,10; python3 r.py $P/10.1101-2021.10.04.463064.supp1.pdf s 4,5,6,7; ls *.png; for f in m6 m8 m9 m10 s4 s5 s6 s7; do pdftoppm -v 2>/dev/null; done; ls /tmp/claude-1001/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && (pip install -q --target $TMPDIR/py pymupdf 2>&1 | tail -2); P=paper; export PYTHONPATH=$TMPDIR/py; python3 r.py $P/10.1101-2021.10.04.463064.pdf m 6,8,9,10; python3 r.py $P/10.1101-2021.10.04.463064.supp1.pdf s 4,5,6,7; ls $TMPDIR/*.png
```

```
/tmp/claude-1001/py/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
/tmp/claude-1001/py/fitz/__init__.py:17: FutureWarning: The `fitz` API is deprecated and will be removed in future. Use `import pymupdf` instead.
  warnings.warn(
/tmp/claude-1001/m10.png
/tmp/claude-1001/m6.png
/tmp/claude-1001/m8.png
/tmp/claude-1001/m9.png
/tmp/claude-1001/s4.png
/tmp/claude-1001/s5.png
/tmp/claude-1001/s6.png
/tmp/claude-1001/s7.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s4.png"
}
```

Result: no output.

**Agent**

The figures settle which time windows are marked significant. One last check of the interaction design matrix and how recent claims files are laid out, then I'll write the file.

**Agent calls Bash**

```bash
grep -n -A28 "def designMatrixInteractions" $TMPDIR/Figure_3-supplement2.ipynb.txt; git log --oneline -2; ls -t claims | head -3; f=$(grep -L '^dataset:' claims/*.yaml | head -2); echo $f; head -60 $(echo $f | cut -d' ' -f1); python3 - <<'E'
import scipy.stats as s
E
cat paper/*.data-description.txt 2>/dev/null | head; grep -n "ttest_ind" $TMPDIR/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 640,912p $TMPDIR/Figure_2_supplement.ipynb.txt; sed -n 60,200p claims/adams-2017.yaml
```

```
responsive_sites = np.where((P_seq[sess]<0.05) & (IncludeNeuron[sess]==1))[0] # include unique, responsive neurons

for i,ch in enumerate(nms):
    neuron_id = responsive_sites[ch]
    # stimulus selectivity
    for c in range(2):
        ind = (Local[sess]==0) & (Global[sess]==0) & (StimID[sess]==c) & (Include[sess]==1)
        av = np.mean(MUA_smooth[sess][ind,neuron_id,:],0)
        sem = np.std(MUA_smooth[sess][ind,neuron_id,:],0)/np.sqrt(sum(ind))
        ax[i,0].fill_between(time_bins_gauss+binsize,av-sem,av+sem,linewidth=0,alpha=.2,color=stim_colors[c])
        ax[i,0].plot(time_bins_gauss+binsize,av,linewidth=1,label=labels[0][c],color=stim_colors[c])
    ax[i,0].legend(bbox_to_anchor=(0.7,1))
    # local selectivity
    for c in range(2):
        ind = (Local[sess]==c) & (Global[sess]==0) & (StimID[sess]==0) & (Include[sess]==1)
        av = np.mean(MUA_smooth[sess][ind,neuron_id,:],0)
        sem = np.std(MUA_smooth[sess][ind,neuron_id,:],0)/np.sqrt(sum(ind))
        ax[i,1].fill_between(time_bins_gauss+binsize,av-sem,av+sem,linewidth=0,alpha=.2,color=Aloc_colors[c])
        ax[i,1].plot(time_bins_gauss+binsize,av,linewidth=1,label=labels[1][c],color=Aloc_colors[c])
    ax[i,1].legend(bbox_to_anchor=(0.7,1))
[... 394 more lines not kept]
```

**Agent**

I have what I need, so I'm writing the claims file.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'PYEOF'
import yaml, textwrap
HEAD = r'''
Claims for Bellet et al. (2024), Cell Reports 43, 113952, first posted as bioRxiv 2021.10.04.463064,
"Spontaneously emerging internal models of visual sequences combine abstract and event-specific
information in the prefrontal cortex".
Written by an agent (model claude-opus-5-6, Claude Code, runner GitHub Actions), 2026-12-22,
protocol as stated in docs/protocol.md (Reader).

Text read: paper/10.1101-2021.10.04.463064.txt. Its header calls it a preprint, but the PDF is the
version of record (Cell Reports 43, 113952, March 26, 2024), with STAR Methods, and the supplement
(Figures S1 to S6, Tables S1 to S4). The second supplement PDF repeats the article and the
supplement. Figures 3, 4, 5, 6, S3, S4, S5 and S6 were looked at in the PDF.

Code read: github.com/mebellet/PFCSequenceModels, tag v1.2 (commit a799d3e), which Zenodo record
10665315 (the paper's key resources table) archives. One notebook per figure (preprocessing,
Figure 2, Figure 2_supplement, Figure 3, Figure 3_supplement, Figure 3-supplement2, Figure 4,
Figure 5, Figure 6). It has no code for the eye movements (Figure S5A,B), the incomplete trials
(Figure S3), the cross-condition decoder (Figure S4E,F), the local-axis decoding of global
deviance (Figure S4G,H), spike sorting, or the MUA channel tests of Tables S3 and S4.
The notebooks keep some printed outputs, for monkey A only.

Data the paper used.
- Two adult male rhesus macaques, A (A11 in Tables S2 and S3) and H (H07 in Tables S2 and S4). One
  96-channel Utah array each in ventrolateral prefrontal cortex. Local-global experiment in 6
  sessions of monkey A (4 stimulus pairs) and 10 sessions of monkey H (5 stimulus pairs). The
  Random permutation test section says 7 sessions in monkey A; Table S2, the Sequence paradigm
  section and the code have 6, and 6 is used here.
- Trials of 4 images, 300 ms each with 300 ms between, so onsets at 0, 0.6, 1.2 and 1.8 s. xx
  trials are aaaa or bbbb, xY trials aaaB or bbbA. Four blocks per session of about 200 trials
  (frequent sequence aa, aB, bb, bA). The first 50 trials of a block are habituation, all of the
  frequent sequence; of the other 150 (test trials) 20% are the rare sequence. Notation xY|xx is
  an xY trial in an xx block. Rare is global deviant, xY is local deviant.
- Variables: multi-unit spike times (MUA) per channel aligned to stimulus onsets, isolated single
  units (11 per session on average in monkey A), stimulus identity, item number, block, date,
  uncalibrated horizontal and vertical eye position, and trials aborted by a fixation break.
- Control experiment: 2 sessions of monkey A with XXXX, XXXY, XYYZ and WXYZ chunks drawn from 948
  grayscale images, deposited on its own at Figshare doi:10.6084/m9.figshare.24311929.v1. The
  local-global data are at Figshare doi:10.6084/m9.figshare.24311767.v1. The description of
  EBRAINS CJ9N-6CZ names the local-global recordings only (vlPFC, with parietal recordings that
  this paper does not report), so the control claims are marked data elsewhere.

Shared method, cited by number in the criteria.
- M1, firing rates (Data preprocessing; code preprocessing.ipynb). Spike counts in non-overlapping 25
  ms bins, as rates, smoothed with a Gaussian of 50 ms standard deviation. From the code, bins run
  from -0.3 s to 1.6 s after the last onset, 4 standard deviations are cut at each edge, which
  leaves about -0.1 to 1.4 s, and a bin is plotted at its end.
- M2, normalisation (code only). Each channel is z-scored over all trials and bins of its session.
- M3, population axes (Multiple linear regression, Eqs 1 and 2). Ordinary least squares per channel,
  regressors coded -1 and 1, plus a constant (code). Before the last onset one regression on
  stimulus and context of the rate averaged over 0 to 1.8 s from sequence onset. After it one
  regression per time bin on stimulus, local and global deviance. All 96 channels. Test trials
  only (Results, vlPFC ensembles, paragraph 1). Axes are scaled to unit length (code).
- M4, cross-validation (Cross-validation). Ten folds per session, shuffled. Training trials are
  subsampled so that conditions are equal in number. Held-out trials are projected on the axis
  (Eqs 3 and 4), and one AUROC per bin is computed over all tested trials of the session.
- M5, significance (Random permutation test). AUROCs are averaged over sessions, one animal at a
  time. 100 surrogates with shuffled labels of the test trials give a mean and standard deviation per
  bin; bins with absolute t above 3 form clusters; a cluster is significant when its summed
  absolute t exceeds that of the largest surrogate cluster in 95% of the surrogates (p < 0.05).
  "Significant above chance" below means such a cluster with AUROC above 0.5.

Where the code departs from the Methods. The Methods give the main result, the code a variant.
- V1. Figure 3 and Figure S5C,D use a t threshold of 4, not 3. Figure 6 uses 1.96 for the deviance
  decoder and 3 for the change decoder, both at p <= 0.01.
- V2. Training trials are balanced over local by global deviance (after the last onset) or context by
  stimulus (before it), 4 cells. The legend of Table S2 says the number was the same for all trial
  types, of which the table has 8.
- V3. The AUROC of context, within and across sessions, and that of stimulus identity are computed on
  global standard trials only, and the plotted identity curve on xx|xx trials only.
- V4. The serial position decoder averages 575 ms per item, not 300 ms, and uses the habituation trials.
- V5. The window around the peak of global deviance decoding is 5 bins either side (125 ms), not 100 ms.

Details the paper leaves open, or on which it contradicts itself, used by the criteria below.
- O1, correction called false discovery rate (could change the counts). The Methods cite Benjamini
  and Hochberg; the code calls statsmodels multipletests with its default, which is Holm-Sidak.
  The corrected p values of Table S1 (0.15 for F = 14.85) and the smallest t values listed in Tables S3
  and S4 (about 4.2 and 4.0) look like the latter. Readings: (a) Benjamini-Hochberg; (b) Holm-Sidak.
- O2, trials of the single-channel context test. Readings: (a) all completed trials, as the N of
  Tables S3 and S4 add up to the session totals of Table S2, habituation included; (b) test
  trials only, as in the code's single-unit version of this test.
- O3, participation ratio. Readings: (a) as in Methods, the fraction of sites whose absolute coefficient
  beats 100 permutations; (b) as in the code, the squared sum over the sum of squares of
  the coefficients' variances across the ten folds, divided by the number of sites. The values
  the code prints for monkey A round to the paper's, so the reported numbers appear to come from (b).
- O4, channel numbers in figures. Tables S3 and S4 count from 1 to 96. The channels of Figure S4A,B
  agree with those tables only if the figure counts from 0. Readings: (a) from 0; (b) from 1.
- O5, windows of phases the paper names only as "early", "late" or "after"; the readings are given
  in each criterion.
- O6, classifiers of the serial position and cross-condition decoders. Neither the penalty nor the
  intercept is in the Methods. The code's position decoder and deviance decoder use scikit-learn
  LogisticRegression defaults (L2, C = 1) without intercept; the same is used for the
  cross-condition decoder, whose code is not published.
- Standard choices that cannot change an outcome in principle: random seeds (43 for the regressions
  in the code); the spread over a few seeds is shown.
'''
S=lambda about=None,**k: dict(({'about':about} if about else {}),**k)
P05=lambda about=None,n='6 sessions of monkey A and 10 of monkey H',p=0.05: S(about,test='random permutation test, cluster-based',p=p,p_relation='<',corrected='cluster-based, across time',n=n)
E=lambda q,v,t,u=None: dict(quantity=q,value=v,tolerance=t,**({'unit':u} if u else {}))
C=[]
def c(id,st,src,quote,**k): C.append(dict(id=id,statement=st,source=src,quote=quote,**k))
R4='Results, vlPFC ensembles form a rich representation of visual sequences'
UPD='Results, The representation of global context is learned spontaneously during habituation and is updated upon errors'
GEN='Results, The population code for sequence structure generalizes across stimulus identities'
CTRL=dict(data='elsewhere',where='Figshare doi:10.6084/m9.figshare.24311929.v1')

c('tables2-trial-counts','The dataset holds the recordings of Table S2, with the same number of completed trials per session, sequence and block type in both monkeys.',
 'Table S2','N trials per recording session and trial type. N represents number of completed trials in each recording session.',kind='link',
 criterion='Completed trials (all four items shown) are counted per session for the 8 trial types of Table S2 (current sequence, block sequence), habituation included, since the counts of frequent trials exceed the 120 a block has after habituation. Sessions are matched in date order. Reproduced when all sessions of the table (6 of A11, 10 of H07) are present and every total N matches exactly; partially reproduced when at least half of the session totals match exactly; not reproduced otherwise. Counts by trial type are shown for every session.')

c('fig2d-selectivity-types','On average over the six sessions of monkey A, 28% of isolated neurons had non-linear mixed selectivity, 4% linear mixed selectivity, 33% classical selectivity to one variable, and 35% were not selective.',
 'Results, vlPFC spiking activity during the visual local-global paradigm, paragraph 6; Figure 2D; Table S1',
 'We found that on average 28% of neurons had NMS ... Four percent of neurons had linear mixed selectivity to local deviance and stimulus identity, 33% had classical selectivity to only one variable ... and 35% were not selective',
 expected=[E('neurons with non-linear mixed selectivity',28,2.8,'percent'),E('neurons with linear mixed selectivity',4,1.5,'percent'),E('neurons with classical selectivity',33,3.3,'percent'),E('neurons not selective',35,3.5,'percent')],
 criterion='Mixed selectivity analysis section and Figure 2.ipynb. Per isolated neuron of monkey A, an ANOVA (type II, code) of the mean unsmoothed rate over 0 to 1 s after the last onset on stimulus, local and global deviance and their three pairwise interactions, on test trials, with global standards subsampled to the number of deviants, 100 times. P values are corrected over all neurons and sessions within each subsample and averaged over subsamples; significant at p < 0.01. Any significant interaction is non-linear mixed; two or more main effects without interaction linear mixed; one main effect classical; none not selective. The code keeps neurons whose rate differs between the 300 ms before the sequence and the 300 ms after the last onset (paired t test, corrected p < 0.05 within session); this gives the 11 neurons per session the paper reports. Percentages are computed per session and averaged. Correction as in O1, readings (a) and (b). Reproduced when under one reading all four are within tolerance; partially reproduced when two or three are. The tolerance for the 4% is 1.5 points, the weight of a single neuron among the 66 of Table S1; the others are 10%.')

c('fig2-selectivity-variables','Single neurons mostly carried local deviance and stimulus identity (interaction of the two in 27% of neurons, local alone 19%, stimulus alone 13%); global deviance drove only a few (alone 2%, interaction with local 8%, with stimulus 3%).',
 'Results, vlPFC spiking activity during the visual local-global paradigm, paragraph 6; Table S1',
 'Local deviants and stimulus identity were most prominently represented by single-neuron responses, whereas global deviants yielded responses of only a few neurons',
 expected=[E('stimulus by local interaction',27,2.7,'percent'),E('local by global interaction',8,1.5,'percent'),E('stimulus by global interaction',3,1.5,'percent'),E('classical, stimulus',13,1.5,'percent'),E('classical, local',19,1.9,'percent'),E('classical, global',2,1.5,'percent')],
 depends_on=['fig2d-selectivity-types'],
 criterion='Same ANOVA, neurons and correction readings as fig2d-selectivity-types, split by variable as in Figure 2.ipynb. The finding is the order. Reproduced when, under one reading of O1, the stimulus by local interaction is the most frequent interaction, and classical selectivity for local and for stimulus are each more frequent than for global deviance; the six percentages are compared with the expected values and those outside tolerance are listed. Partially reproduced when only the interactions or only the classical types are so ordered. Tolerances are 10%, or 1.5 points (one neuron of 66) where that is larger.')

c('figs2-informative-channels','The channels most informative for the decoders were, in monkey A, 10 for global deviance, 11 for local deviance and 33 for the stimulus, and in monkey H, 19 for local deviance and 54 for both global deviance and the stimulus.',
 'Figure S2 legend',
 'In monkey A, channels 10, 11 and 33 are the most informative for global, local and stimulus, repectively. In Monkey H, channel 19 is the most informative for local and 54 is the most informative both for global and stimulus.',
 criterion='The paper does not define "most informative" beyond "in the most informative channels of the decoding procedure (see Fig. 3)". Axes as in M1 to M4. Readings: (a) the channel with the largest absolute coefficient, averaged over folds and sessions, at the bin of maximum decoding performance of that variable (the bin the Participation ratio section uses); (b) as (a), averaged over all bins from 0 to 1.4 s after the last onset. Each with channel numbers from 0 or from 1 (O4). Reproduced when under one combination all six assignments hold; partially reproduced when at least three do. The rank of each named channel is reported.')

c('fig3af-stimulus-identity','The identity of the image on screen (A or B) could be decoded from the vlPFC population with an AUROC close to 1 for every item of the sequence, including the last item when it changed on xY trials.',
 R4+', paragraph 3; Figure 3A and 3F',
 'the decoding performance for stimulus identity (image A vs. image B within each recording session) was close to 1 for every item in a sequence, including the last sequence item when it changed on xY trials',
 statistics=[P05()],
 criterion='Stimulus axis from the regression before the last onset, applied to all bins, as M1 to M5. The label is the image shown, so on xY trials it switches at the last onset (Figure 3.ipynb). "Close to 1" is read as within the registry\'s default 10% of 1, a peak AUROC of at least 0.9 between the onset of an item and the next onset (600 ms for the last). Reproduced when in both monkeys decoding is significant above chance throughout the four stimulus periods and the peak is at least 0.9 for each item; partially reproduced when it is significant for each item but a peak is below 0.9. The last item is also tested on xY trials alone. Variants V1 to V3.')

c('fig3bg-serial-position','The serial position of an item could be predicted from population activity, best for the first and last items and above chance for positions 2 and 3.',
 R4+', paragraph 3; Figure 3B and 3G',
 'using a separate decoder for serial position within a sequence, we could predict serial position, particularly for the first and last items, reflecting known primacy and recency effects, ... but also at above-chance levels for positions 2 and 3',
 criterion='Decoding of serial position section. Multinomial logistic regression (O6) on the 4 items, features the mean activity of each channel from 100 to 400 ms after each onset, trained on xx trials with 10-fold cross-validation within session, applied to each bin of held-out trials. The paper reports no test here; chance is 0.25 and the figure marks the most probable position over time. On the session average, for xx trials, the probability of position k is averaged over 100 to 400 ms after onset k. Reproduced when in both monkeys all four values exceed 0.25 and those of positions 1 and 4 exceed those of 2 and 3; partially reproduced when the first part holds in one monkey only, or only positions 1 and 4 exceed 0.25. Test trials, with all trials and the code\'s longer window as variant V4. Results on xY trials are shown.')

c('fig3bg-first-item-reactivation','The population code for the first item was partly reactivated by the last image of xY trials, the first image with that identity.',
 R4+', paragraph 3; Figure 3B and 3G, lower plots (arrows)',
 "the code for ''1st item'' was partially reactivated for the last image of xY trials (the first image with this identity)",
 depends_on=['fig3bg-serial-position'],
 criterion='The decoder of fig3bg-serial-position. The paper marks the effect with an arrow and gives no test. Per session, the mean probability of position 1 after the last onset on held-out xY trials minus that on held-out xx trials. Window, open: (a) 0 to 300 ms, the stimulus period; (b) 100 to 400 ms, the window that defines an item in the Methods. Reproduced when under one reading the session average of the difference is above zero in both monkeys; partially reproduced when in one. A paired t test over sessions is shown and does not decide.')

c('figs3-last-item-incomplete-trials','On trials aborted by a fixation break after item 1, 2 or 3, the code for the fourth item was activated early, so that it reflected the end of the sequence and not elapsed time.',
 R4+', paragraph 3; Figure S3',
 "the code for ''4th item'' was reactivated at ordinal positions 1, 2, or 3 on trials when the monkey broke fixation and the visual sequence was aborted",
 depends_on=['fig3bg-serial-position'],
 criterion='Decoding of serial position section and Figure S3 legend. The decoder trained on completed xx trials is applied to trials whose last shown item was 1, 2 or 3, time from the first onset. The paper gives no test. Per monkey and stop position, the session average of the probability of position 4 on aborted trials is compared with that on completed trials at the same times. Window after the last shown onset, open: (a) 0 to 600 ms; (b) 300 to 900 ms, from the latest break the figure marks. Reproduced when under one reading the probability is higher than on completed trials for all three stop positions in both monkeys; partially reproduced when for all three in one monkey, or for at least one in each.')

c('fig3ch-global-context','The global context (xx or xY block) could be decoded from population activity before the last stimulus, and even before the sequence started.',
 R4+', paragraph 4; Figure 3C and 3H',
 'We indeed identified a population subspace whose activity allowed us to infer the global context even before the sequence presentation started',
 statistics=[P05()],
 criterion='Context axis from the regression before the last onset, M1 to M5. Reproduced when in both monkeys decoding of block type is significant above chance in the bins before sequence onset (about -100 to 0 ms) and through the first three items (0 to 1.8 s); partially reproduced when it is significant through the first three items but not before onset, or in one monkey only. Bins just before onset contain some later activity through the 50 ms smoothing, which is noted. Variants V1 to V3.')

c('tables3-s4-context-channels','On average per session 64 channels in monkey A and 22 in monkey H responded to the sequences, of which 12 and 6 were sensitive to context; in xx blocks firing was lower in 8 and higher in 4 of them in monkey A, and 3 and 3 in monkey H, so that adaptation alone cannot explain context coding.',
 R4+', paragraph 4; Tables S3 and S4',
 'On average across sessions, 64 channels were responsive in monkey A (22 in monkey H), out of which 12 channels were context sensitive (6 in monkey H) ... Eight out of the 12 channels showed decreased firing rate during the first three stimuli of xx blocks compared to xY blocks, but four channels had an increased firing rate (3 and 3 in monkey H)',
 expected=[E('responsive channels per session, monkey A',64,6.4),E('responsive channels per session, monkey H',22,2.2),E('context-sensitive channels per session, monkey A',12,1.2),E('context-sensitive channels per session, monkey H',6,1),E('context-sensitive channels with lower firing in xx blocks, monkey A',8,1),E('context-sensitive channels with higher firing in xx blocks, monkey A',4,1),E('context-sensitive channels with lower firing in xx blocks, monkey H',3,1),E('context-sensitive channels with higher firing in xx blocks, monkey H',3,1)],
 criterion='Effect of context in individual channels section. Responsive channels: two-tailed paired t test per channel and session between the 300 ms before sequence onset and the first 300 ms after the last onset, corrected over all channels and sessions of an animal, p < 0.01. Among these, a two-tailed independent t test of the rate averaged over the first three stimuli (0 to 1.8 s) between xx and xY blocks, corrected, p < 0.01; the sign of t gives the direction. Unsmoothed rates, as the code uses for responsiveness. Correction O1 and trials O2, each with two readings. Counts are averaged over sessions. Reproduced when under one combination all eight are within tolerance; partially reproduced when, under one, both directions occur in both monkeys but some counts are outside. Tolerance of 1 where the count is small, because the paper drops the decimals (Tables S3 and S4 list 76 and 66 channels, 12.7 and 6.6 per session).')

c('figs4ab-example-channels','Example channels with opposite context effects during the first three stimuli are channel 54 in monkey A and 45 in monkey H, which fire more in xY blocks, and channel 18 in both, which fires more in xx blocks.',
 'Figure S4A and S4B',
 'Channel 54 (monkey A) and channel 45 (monkey H) show increased firing in xY blocks compared to xx blocks. Channels 18 (in both animals) show the opposite effect. Effects hold for both stimulus A and B.',
 statistics=[S(test='independent t-test',p=0.01,p_relation='<',corrected='multiple comparisons (false discovery rate in the Methods)')],
 depends_on=['tables3-s4-context-channels'],
 criterion='The context test of tables3-s4-context-channels for the four named channels, numbered from 0 or from 1 (O4). The session shown is not named. Reproduced when under one numbering each channel is significant in the stated direction in at least one session, with the difference of the same sign for a and for b sequences in that session; partially reproduced when two or three channels are.')

c('fig3di-local-deviance','Local deviance (xY against xx) was decoded almost perfectly on single trials, with an early peak about 200 ms after the last onset.',
 R4+', paragraph 5; Figure 3D and 3I',
 'Decoding local deviance was almost perfect on a single-trial basis, with an early peak (',
 statistics=[P05()],
 expected=[E('time of peak local deviance decoding, monkey A',0.2,0.06,'s'),E('time of peak local deviance decoding, monkey H',0.2,0.06,'s')],
 criterion='Local axis, one regression per bin after the last onset, M1 to M5, trained and tested on the same bin. Peak of the session-average AUROC. "Almost perfect" has no number; it is read as within the default 10% of 1, at least 0.9. Reproduced when in both monkeys decoding is significant, the peak AUROC is at least 0.9 and the peak time is within tolerance; partially reproduced when decoding is significant in both but one of the other conditions fails. The tolerance of 60 ms is half the width at half height of the smoothing kernel (118 ms), within which a peak cannot be placed; the paper gives the time as approximate. Variants V1 and V2.')

c('figs4gh-unpredicted-local-deviants','The local deviance code responded to predicted and unpredicted local deviants, and more strongly to unpredicted (xY|xx) than to predicted ones (xY|xY).',
 R4+', paragraph 5; Figure 3D and 3I; Figure S4G and S4H, left',
 'the activation was stronger upon unpredicted than predicted local deviants, in agreement with the predictive-coding framework',
 statistics=[P05('rare against frequent xY trials decoded from the local axis')],
 depends_on=['fig3di-local-deviance'],
 criterion='Figure S4 legend. Held-out trials projected on the local axis of the same bin; AUROC of rare against frequent xY trials, tested as in M5. Reproduced when in both monkeys there is a significant cluster above 0.5 and the session-average trajectories of both xY trial types exceed those of both xx types at the peak of local deviance decoding; partially reproduced when in one monkey.')

c('fig3ej-global-deviance','Global deviance (rare against frequent sequences) was decoded above chance, with a later peak than local deviance, about 500 ms after the last onset.',
 R4+', paragraph 5; Figure 3E and 3J',
 'We also decoded global deviance ... (rare vs. frequent sequences in a given block), with the effect showing a later peak',
 statistics=[P05()],
 expected=[E('time of peak global deviance decoding, monkey A',0.5,0.06,'s'),E('time of peak global deviance decoding, monkey H',0.5,0.06,'s')],
 depends_on=['fig3di-local-deviance'],
 criterion='Global axis, one regression per bin after the last onset, M1 to M5. Peak of the session-average AUROC. Reproduced when in both monkeys decoding is significant above chance, the peak is later than that of local deviance and its time is within tolerance (60 ms, for the reason given in fig3di-local-deviance); partially reproduced when decoding is significant and its peak later than the local one in both, but a peak time is outside tolerance, or when all holds in one monkey only. Figure 3J has a broad maximum, so the range of bins within 0.01 of the peak is reported. Variants V1 and V2.')

c('fig3ej-biphasic','Activity along the global deviance axis was biphasic. Until about 300 ms (200 ms in monkey H) only local deviant trials were positive, more so when unpredicted; later both rare trial types moved in the same direction, opposite to the frequent ones.',
 R4+', paragraph 5; Figure 3E and 3J',
 'until around 300 ms (200 ms in monkey H) following the last stimulus onset, only trials with a local deviant showed a positive activation ... again with a higher amplitude for unpredicted local deviants. Somewhat later, both types of rare trials (xY|xx and xx|xY) evoked a response in the same direction (yellow and cyan) and opposite to the frequent trials',
 depends_on=['fig3ej-global-deviance'],
 criterion='Session-average projections of held-out trials on the global axis of the same bin, per trial type; shown as trajectories without a test. First phase, 0 to 300 ms in monkey A and 0 to 200 ms in monkey H. Second phase, open: (a) 100 ms either side of the peak of global decoding, the window the paper uses for this axis in Figure 4I,J; (b) from the end of the first phase to 1.4 s. Reproduced when, under one reading and in both monkeys, the first-phase means of xY|xx and xY|xY are positive and above both xx types with xY|xx above xY|xY, and in the second phase both rare types are above both frequent types; partially reproduced when one phase holds in both monkeys or both phases in one. Whether the second-phase signs are opposite is reported.')

c('figs4cd-global-deviance-by-sequence','Global deviance was decoded both for rare against frequent xY trials and for rare against frequent xx trials, slightly earlier for xY.',
 R4+', paragraph 5; Figure S4C and S4D',
 'The effect was significant for both and slightly earlier for xY than for xx trials, suggesting that deviant detection for xx trials requires a longer integration time',
 statistics=[P05('rare against frequent xY trials'),P05('rare against frequent xx trials')],
 depends_on=['fig3ej-global-deviance'],
 criterion='The time-varying global axis of fig3ej-global-deviance, with the AUROC computed separately on xY trials and on xx trials, M5. "Earlier" is read from the figure as the start of the first significant cluster above 0.5. Reproduced when in both monkeys both comparisons have such a cluster and it starts earlier for xY; partially reproduced when both are significant in both monkeys but the order holds in one or neither.')

c('figs4ef-cross-condition','A decoder of global deviance trained on xx trials generalized to xY trials late after the last onset (about 300 to 500 ms), so the late code for global deviance is shared by the two sequences.',
 R4+', paragraph 6; Figure S4E and S4F (cited in the text as S3E and S3F)',
 'We did indeed find that decoding significantly generalized across the two sequence structures, occurring late after the last item onset',
 statistics=[P05('decoder trained on rare against frequent xx, tested on rare against frequent xY')],
 criterion='Cross-condition decoding of global deviance section. Per animal and bin after the last onset, logistic regression (O6) of rare against frequent on the xx trials of all sessions pooled (z-scored within session, M2), tested on xY trials, AUROC per session, tested as in M5. Class balance in training is open: (a) frequent trials subsampled to the number of rare ones, as for the other decoders; (b) all trials. Reproduced when under both readings each monkey has a significant cluster above 0.5 that overlaps 300 to 500 ms; partially reproduced when in one monkey. Values below 0.5 around the last onset are the context effect the legend describes and do not count against it.')

c('figs4gh-local-axis-no-global','The late response to pure global deviants (rare xx trials) was not encoded in the subspace that codes local deviance.',
 R4+', paragraph 6; Figure S4G and S4H, right',
 'the late global mismatch response was indeed not encoded in the subspace that showed a late local mismatch response',
 depends_on=['fig3di-local-deviance','fig3ej-global-deviance'],
 criterion='A claim of absence, judged on the paper\'s test. AUROC of rare against frequent xx trials from held-out projections on the local axis of the same bin, permutation test M5. "Late" is after the first phase the Results define for the global response, from 300 ms in monkey A and 200 ms in monkey H to 1.4 s. Reproduced when in neither monkey a significant cluster above 0.5 begins in that period; an early cluster in monkey H is described by the legend and does not count. Not reproduced when one does. Significant values below 0.5, which the legend reports for monkey A, are given, with the AUROC from the global axis as reference.')

c('figs5ab-eye-velocity-local','Eye velocity was a behavioral readout of local novelty, higher after local deviants than after local standards.',
 R4+', paragraph 6; Figure S5A and S5B',
 'The eye velocity was a behavioural read-out of local surprise, indicated by the horizontal black bars on top of the graphs',
 statistics=[S(test='random permutation test',p=0.05,p_relation='<',corrected='cluster-based, across time')],
 criterion='Analysis of eye movements section. Eye velocity is the sum of the absolute differences between time bins of horizontal and vertical position (Eq 5), smoothed with a 20 ms moving average; the median over trials of all sessions is compared between xY and xx trials with the permutation test of M5. Reproduced when in both monkeys a significant cluster with higher velocity after local deviants occurs within 0 to 0.8 s, the period plotted; partially reproduced when in one. The sampling interval of the eye signal is not stated; that of the data is used.')

c('figs5ab-eye-velocity-global','Global deviance had no main effect on eye movements.',
 'Figure S5A and S5B legend','No main effect of global deviance onto eye movements was found.',
 criterion='A claim of absence, judged on the test of figs5ab-eye-velocity-local with rare against frequent trials in place of xY against xx. Reproduced when no significant cluster is found in either monkey within 0 to 0.8 s after the last onset; not reproduced when one is. The size of the largest difference is given.')

c('figs5ab-deviance-without-eye-movements','The neural response to local deviants remained after removing deviant trials with an eye movement.',
 R4+', paragraph 6; Figure S5A and S5B',
 'the generation of eye movements, found to be a behavioral readout of local novelty detection, could not explain neural deviance responses, as the effects remained after the removal of trials in which the monkeys made an eye movement',
 depends_on=['figs5ab-eye-velocity-local','fig3di-local-deviance'],
 criterion='Analysis of eye movements section. In the window of the significant velocity effect, widened by 100 ms on each side, local deviant trials with a mean velocity above the median of the standard trials are removed. The paper compares trajectories by eye. Reproduced when in both monkeys, after removal, local deviance decoding from the local axis is still significant above chance (M5) and both xY trajectories stay above both xx trajectories at the peak of local decoding; partially reproduced when in one. If the velocity effect has two clusters, the first is used, as the box in the figure. The legend\'s window is drawn narrower than the Methods say; the drawn window (no widening) is shown as a variant.')

c('participation-ratio','Each population subspace was distributed over most responsive sites, with participation ratios of 66% to 74% for stimulus, context, local deviance, global deviance and the four item positions.',
 R4+', paragraph 7',
 'The PR for the stimulus subspace was 73% in monkey A and 74% in monkey H, for context 72% and 73%, for local deviance 72% and 69%, and for global deviance 74% and 69%. For item position, the PR was 74% and 70% for item 1, 72% and 70% for item 2, 74% and 67% for item 3, and 72% and 66% for item 4',
 expected=[E(f'participation ratio, {v}, monkey {m}',x,round(x/10,1),'percent') for v,a,h in [('stimulus',73,74),('context',72,73),('local deviance',72,69),('global deviance',74,69),('item 1',74,70),('item 2',72,70),('item 3',74,67),('item 4',72,66)] for m,x in (('A',a),('H',h))],
 depends_on=['tables3-s4-context-channels'],
 criterion='O3, two readings, over responsive sites only (the test of tables3-s4-context-channels), averaged over sessions. (a) Participation ratio section: coefficients at the bin of maximum decoding performance of each variable are compared with those of 100 permutations of trials; p is the fraction of absolute permuted coefficients above the true one, corrected across subspaces by false discovery rate, and the ratio is the fraction of sites with p < 0.05. (b) Figure 3_supplement.ipynb: per site the variance of the coefficient over the ten training folds; the squared sum of the variances over the sum of their squares, divided by the number of sites. The code takes the bin of maximum local decoding for the global axis too, and swaps the labels of the stimulus and context axes; both are corrected here and shown as variants. Reproduced when under one reading all 16 values are within tolerance; partially reproduced when at least 8 are.')

c('figs5cd-interactions-main-effects','Decoding of stimulus, local and global deviance after the last stimulus was not altered when pairwise interactions were added to the regression.',
 R4+', paragraph 8; Figure S5C and S5D',
 'Decoding performance of the main effects after the last stimulus in the sequence was not altered when interaction effects were included',
 depends_on=['fig3di-local-deviance','fig3ej-global-deviance'],
 criterion='Figure S5 legend and Figure 3-supplement2.ipynb. The regression after the last onset with the three pairwise products added, then decoding as in M1 to M5. In the code the products are formed from 0 and 1 variables and 0 is then recoded to -1. The paper compares the curves by eye and states that "All three main effects persist". Reproduced when in both monkeys the three main effects are significant above chance and each peak AUROC differs by no more than 10% from that of the regression without interactions, the registry\'s default tolerance; partially reproduced when all are significant but a peak differs by more.')

c('figs5cd-interactions-decoded','All pairwise interactions (local by global, stimulus by local, stimulus by global) could be decoded from the population.',
 R4+', paragraph 8; Figure S5C and S5D',
 'all pairwise interactions could be decoded from the population activity, potentially due to the block structure of the paradigm',
 statistics=[P05()],depends_on=['figs5cd-interactions-main-effects'],
 criterion='Interaction axes of figs5cd-interactions-main-effects. The label decoded is the product of the two 0 and 1 variables (Figure 3-supplement2.ipynb), tested as in M5. Reproduced when all three are significant above chance in both monkeys; partially reproduced when at least three of the six are.')

c('fig4a-d-context-after-any-trial','The global context could be decoded during the first three stimuli whether the previous trial was xx or xY, so also after a global deviant.',
 UPD+', paragraph 1; Figure 4A to 4D',
 'In both blocks, the global context can still be decoded after a global deviant trial (after xx trials in xY blocks and after xY trials in xx blocks), i.e., when the previous trial is suggestive of the opposite block',
 statistics=[P05('context decoded on trials after xx'),P05('context decoded on trials after xY')],
 depends_on=['fig3ch-global-context'],
 criterion='Held-out projections on the context axis of fig3ch-global-context, up to the last onset. As Figure 4.ipynb does, trials are kept when the previous trial was completed, in the same block and a test trial. The AUROC of xY against xx blocks is computed separately on trials after an xx and after an xY trial, M5. Reproduced when in both monkeys both are significant above chance over most of 0 to 1.8 s (more than half of the bins); partially reproduced when in one monkey, or when some comparison is significant for fewer bins.')

c('fig4ef-context-weakened','The strength of the global context signal dropped on the trial after a global deviant, in both block types and both monkeys.',
 UPD+', paragraph 2; Figure 4A, 4B, 4E and 4F',
 'the encoding strength of global context was reduced after the occurrence of a global deviant',
 statistics=[S('trial of the global deviant (0) against the following trial',test='paired t test',p=0.05,p_relation='<')],
 depends_on=['fig3ch-global-context'],
 criterion='Figure 4E,F legend and Figure 4.ipynb. Held-out projections on the context axis averaged over the first three stimuli (0 to 1.8 s), for test trials from 3 before to 5 after each global deviant, all in the same session and block type, pooled over sessions. Paired t test of trial 1 against trial 0, the deviant itself, whose first three stimuli precede the deviance. Reproduced when in all four cases (two block types, two monkeys) trial 1 lies closer to the other context than trial 0 at p < 0.05; partially reproduced in two or three.')

c('fig4ef-context-restored','The drop in context signal was transient and was restored within the following one or two standard trials.',
 UPD+', paragraph 2; Figure 4E and 4F',
 'This effect was transient, and activity was quickly restored within the following 1',
 depends_on=['fig4ef-context-weakened'],
 criterion='A claim of absence of a lasting drop, judged on the paired t test of fig4ef-context-weakened at p < 0.05, uncorrected as in the code. Trial 1 still carries the drop, so one or two standard trials later is trial 2 or 3. Reproduced when in all four cases trial 3 does not differ significantly from trial 0 in the direction of a weaker signal; not reproduced when it does in any. Results for trial 2 are shown; Figure 4F marks one that is still significant.')

c('fig4gh-habituation-slope','The separation of xx and xY blocks along the context axis grew over the 50 habituation trials, with slopes of 0.0069 (monkey A) and 0.0031 (monkey H) per trial.',
 UPD+', paragraph 2; Figure 4G and 4H',
 'The divergence between xx and xY blocks increased continuously through the habituation period of 50 trials (linear regression of the average difference between xY and xx blocks onto the trial number for monkeys A and H, respectively',
 statistics=[S('monkey A',test='linear regression',statistic='slope 0.0069, confidence interval ±0.0015, Z = 8.87',p=7.4e-19,n='50 trials, averaged over 6 sessions'),S('monkey H',test='linear regression',statistic='slope 0.0031, confidence interval ±0.0007, Z = 8.65',p=5.26e-18,n='50 trials, averaged over 10 sessions')],
 expected=[E('slope per habituation trial, monkey A',0.0069,0.0015),E('slope per habituation trial, monkey H',0.0031,0.0007)],
 depends_on=['fig3ch-global-context'],
 criterion='Assessment of learning effects section and Figure 4.ipynb. Each habituation trial (the first 50 of a block) is projected on the ten fold axes for context, averaged over folds and over 0 to 1.6 s from sequence onset. Blocks of the same type are averaged within a session, xY minus xx taken, averaged over sessions, and regressed on trial number; Z is the slope over its standard error, with a normal p value. Rates are z-scored (M2). In this analysis the code does not scale the axes to unit length, unlike elsewhere; the Methods do not say, so the readings are (a) unscaled, (b) unit length. Reproduced when under one reading both slopes are positive at p < 0.05 and within tolerance (the paper\'s confidence interval); partially reproduced when both are positive at p < 0.05 but a value is outside.')

c('fig4ij-context-on-deviance-axis','The axis coding global deviance also separated the contexts before the last stimulus, with activity more in the direction of deviance in xY than in xx blocks.',
 'Results, A shared population code for global deviance and context, paragraph 1; Figure 4I and 4J',
 'During the first three items, there was a slightly larger population trajectory deviation into the direction of global deviance on xY blocks than on xx blocks. This was reflected by a significant AUROC for context decoding from these trajectories',
 statistics=[S(test='random permutation test, cluster-based',p=0.05,p_relation='<',corrected='cluster-based, across time',n='trials pooled over sessions')],
 depends_on=['fig3ej-global-deviance'],
 criterion='Global axis averaged within 100 ms of the bin of maximum global decoding, scaled to unit length, applied to held-out test trials over the whole sequence, with rates z-scored by the mean and standard deviation of the period after the last onset (Figure 4.ipynb). Only trials after a global standard (legend). AUROC of xY against xx blocks. The Methods average AUROCs over sessions; the code pools the projections of all sessions, as the legend ("average across all trials from all sessions") suggests. Readings: (a) pooled; (b) averaged over sessions. Reproduced when under both readings, in both monkeys, a significant cluster above 0.5 lies within 0 to 1.8 s; partially reproduced when in one monkey. Variant V5; the code also applies p <= 0.01, and its line selecting trials after a standard is faulty, so the legend is followed.')

c('fig4ij-rare-xx-extra-deviation','Context alone does not explain the response to pure global deviants, as rare xx trials showed a further deviation along the global deviance axis after the last stimulus.',
 'Results, A shared population code for global deviance and context, paragraph 1; Figure 4I and 4J, top',
 'this effect of context cannot entirely explain the deviance response to rare xx trials because the latter elicited an additional trajectory deviation after the last stimulus',
 depends_on=['fig4ij-context-on-deviance-axis'],
 criterion='Trajectories of fig4ij-context-on-deviance-axis, averaged over trials; the paper gives no test. If only context mattered, xx|xY would keep its level from the first three items and equal xY|xY, which shares its context. Reproduced when in both monkeys the mean of xx|xY within 100 ms of the peak of global decoding exceeds its own mean over 0 to 1.8 s and that of xY|xY in the same window; partially reproduced when in one monkey.')

for key,name,pan,txt,win in [
 ('context','the global context','Figure 5A and 5D','Context axis of fig3ch-global-context','within 0 to 1.8 s, before the last onset, since after it the block type is confounded with the frequent last item'),
 ('local-deviance','local deviance','Figure 5B and 5E','Local axis of fig3di-local-deviance, same bin for training and test','after the last onset'),
 ('global-deviance','global deviance','Figure 5C and 5F','Global axis of fig3ej-global-deviance, same bin for training and test','after the last onset')]:
 dep={'context':'fig3ch-global-context','local-deviance':'fig3di-local-deviance','global-deviance':'fig3ej-global-deviance'}[key]
 c('fig5-generalization-'+key,f'Population axes for {name} from one session decoded it in other sessions, also when those used a different pair of images.',
 GEN+', paragraph 1; '+pan,
 'We found that the same neuronal population vectors allowed us to decode global sequence context, local deviants, and global deviants, respectively, even for stimulus pairs that differed completely from those presented in the training session',
 statistics=[P05('sessions with a different stimulus pair'),P05('sessions with the same stimulus pair')],
 depends_on=[dep],
 criterion=f'Cross-validation and Random permutation test sections. {txt}. The axis of one random training fold of each session is applied to all test trials of every other session; the AUROC is averaged for each test session over its training sessions, separately for same and different image pairs, then over test sessions, and tested as in M5. Reproduced when in both monkeys the different-pair curve has a significant cluster above 0.5 {win}; partially reproduced when in one monkey. The same-pair curve is reported. '+('Variant V3.' if key=='context' else 'Variant V2.'))

DEC='Decoding of deviance or change in control data section and Figure 6.ipynb. Rates in 50 ms windows every 10 ms, z-scored per channel; logistic regression per bin (L2, C = 1, no intercept, code) of XXXY against XXXX from the activity after the last stimulus, balanced, leaving out one image at a time (757 images), applied to all stimuli. The code keeps stimuli with a stimulus onset asynchrony of 0.6 s. '
PERM='Permutation test M5 with 100 shuffles at p < 0.01, as the figure states; the code\'s cluster threshold of 1.96 is variant V1. '
c('fig6b-deviance-decoder','In the control experiment, a decoder of local deviance trained on XXXY against XXXX separated, for images left out of training, XXXY from XXXX, WXYZ from XXXX, and any transition from a single repeat.',
 'Figure 6B','All conditions could be decoded above chance level with p < 0.01 (random permutation test).',
 statistics=[S(a,test='random permutation test',p=0.01,p_relation='<',corrected='cluster-based, across time',n='2 sessions of monkey A') for a in ('XXXY against XXXX','WXYZ against XXXX','XY against XX')],
 criterion=DEC+'AUROC of the predicted probability at the last item for the first two contrasts, and at the second item, or the third after a change, for the last. '+PERM+'Reproduced when all three have a significant cluster above 0.5; partially reproduced when one or two do.',**CTRL)
c('fig6c-deviance-not-adaptation','The deviance population responded more to a deviant after repetitions (XXXY) than to an equally novel image without preceding regularity (WXYZ), which speaks for deviance detection over stimulus-specific adaptation.',
 'Figure 6C; '+GEN+', paragraph 3',
 'Rare stimuli violating a local pattern of repetitions (XXXY) yielded a significantly higher response of this population than rare stimuli without preceding regularity (WXYZ)',
 statistics=[S(test='random permutation test',p=0.01,p_relation='<',corrected='cluster-based, across time',n='2 sessions of monkey A')],
 depends_on=['fig6b-deviance-decoder'],
 criterion=DEC+'AUROC of the predicted probability at the last item for XXXY against WXYZ. '+PERM+'Reproduced when there is a significant cluster above 0.5; not reproduced otherwise.',**CTRL)
c('figs6-change-decoder','A decoder trained on change against repetition at the second and third items also separated deviants from repeats, and again responded more to XXXY than to WXYZ.',
 'Figure S6',
 'Also for this slightly different population, rare stimuli that violate a local pattern of repetitions (XXXY) yielded a significantly higher response compared to any rare stimuli without preceding regularity (WXYZ).',
 statistics=[S('XXXY against WXYZ',test='random permutation test',p=0.01,p_relation='<',corrected='cluster-based, across time',n='2 sessions of monkey A')],
 criterion='Decoding of deviance or change in control data section and Figure 6.ipynb. As fig6b-deviance-decoder, but trained on alternations against repeats at the second item, and at the third after a change at the second, with an intercept (code). The contrasts of Figure 6B and 6C are then computed on its output, with M5 at p < 0.01 (cluster threshold 3 in the code as well). Reproduced when XXXY against WXYZ has a significant cluster above 0.5 and XXXY against XXXX does too; partially reproduced when only the latter does.',**CTRL)
c('fig6a-change-response-declines','In WXYZ sequences every image still activated the deviance population, with a response that decreased with every transition.',
 'Discussion, An abstract neural code for stimulus transitions, paragraph 1; Figure 6A',
 "each stimulus in a WXYZ sequence still elicited a response of the ''deviance population.'' ... The response of this ''change detector'' population decreased with every transition (Figure 6A)",
 depends_on=['fig6b-deviance-decoder'],
 criterion=DEC+'The paper shows the probability per position without a test. Response per position in WXYZ trials, open: (a) mean probability over 0 to 600 ms from onset; (b) its peak in that period. Reproduced when under one reading the response is above 0.5 at all four positions and falls from each position to the next; partially reproduced when it is above 0.5 at all four and lower at the fourth than at the first. The same sentence goes on to say that the response to XXXY was weaker than to WXYZ, against Figure 6C and the sentence before it; that part is taken as a slip and not claimed.',**CTRL)
c('fig6d-diverse-mua','The multi-unit responses behind the deviance axis were more diverse than a decrease with repetition, with some units firing less and others more to deviants.',
 GEN+', paragraph 3; Figure 6D',
 'MUA responses underlying this population subspace were far more diverse than what would be expected based on the adaptation hypothesis (Figure 6D), namely a simple decrease in response amplitude upon repetition',
 depends_on=['fig6b-deviance-decoder'],
 criterion='Shown with six example units and no test. As in Figure 6.ipynb, channels are ranked by their coefficient on the deviance axis, averaged over the left-out images and over the first 13 bins in which XXXY against WXYZ is significant, and the five lowest and five highest are taken. Adaptation alone predicts higher rates to XXXY than to XXXX in all of them. Reproduced when, over the same bins, at least one of the five lowest fires less to XXXY than to XXXX and at least one of the five highest fires more, each by an independent t test over trials at p < 0.05, a threshold set here as the paper gives none.',**CTRL)

order=['id','kind','statement','source','quote','inferred','statistics','data','where','depends_on','expected','criterion']
C=[{k:x[k] for k in order if k in x} for x in C]
class D(yaml.SafeDumper): pass
D.add_representer(float,lambda d,v:d.represent_scalar('tag:yaml.org,2002:float',repr(v) if 'e' not in repr(v) else ('%.3g'%v).replace('e','0e').replace('.40e','.40e') if False else f'{v:.2e}'))
D.ignore_aliases=lambda s,x:True
body=yaml.dump(dict(schema_version=2,paper='doi:10.1101/2021.10.04.463064',claims=C),Dumper=D,sort_keys=False,allow_unicode=True,width=98)
head='\n'.join(('# '+l).rstrip() for l in HEAD.strip('\n').split('\n'))
open('claims/bellet-2021.yaml','w').write(head+'\n'+body)
PYEOF
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/bellet-2021.yaml paper/10.1101-2021.10.04.463064.txt; grep -n "—\|–\|rather" claims/bellet-2021.yaml; python3 - <<'E'
import yaml,re
d=yaml.safe_load(open('claims/bellet-2021.yaml'));c=d['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])
ids={x['id'] for x in c}
print([(x['id'],y) for x in c for y in x.get('depends_on',[]) if y not in ids])
def w(o,p=''):
  if isinstance(o,dict): [w(v,p+'/'+str(k)) for k,v in o.items()]
  elif isinstance(o,list): [w(v,p+'/'+str(i)) for i,v in enumerate(o)]
  elif isinstance(o,str) and ': ' in o: print(p,o[max(0,o.index(': ')-40):][:60])
w(d)
print([s['p'] for x in c for s in x.get('statistics',[]) if s['p']<.001])
print(max(len(l) for l in open('claims/bellet-2021.yaml')))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

All 38 claims pass the checker. A few quotes are cut short where the PDF text garbles a symbol, so I'm tidying those and the colon phrasing.

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
p=os.environ['TMPDIR']+'/gen.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r("'Decoding local deviance was almost perfect on a single-trial basis, with an early peak ('","'Decoding local deviance was almost perfect on a single-trial basis, with an early peak ... 200 ms) indicating a very robust and fast response to local novelty'")
r("quickly restored within the following 1'","quickly restored within the following 1-2 standard trials'")
r("for monkeys A and H, respectively'","for monkeys A and H, respectively: slope mean, 0.0069 and 0.0031; confidence interval, ±0.0015 and ±0.0007'")
r("with the effect showing a later peak'","with the effect showing a later peak ... 500 ms after last item onset'")
r("occurring late after the last item onset'","occurring late after the last item onset ... 500 ms), indicating that by that time, the neural code for global surprise was shared by the two sequences with a different local structure'")
r("p < 0.05, a threshold set here as the paper gives none.","p < 0.01, the threshold of the single-channel tests in the Methods, since the paper gives none for this figure.")
r("C=[{k:x[k] for k in order if k in x} for x in C]","""for x in C:
    t=x['criterion']
    for a,b in (('Readings: (','Readings are ('),('open: (','open, ('),('Responsive channels: two','Responsive channels come from a two'),('(a) Participation ratio section: coeff','(a) Participation ratio section, where coeff'),('(b) Figure 3_supplement.ipynb: per','(b) Figure 3_supplement.ipynb, where per')): t=t.replace(a,b)
    assert ': ' not in t,t
    x['criterion']=t
C=[{k:x[k] for k in order if k in x} for x in C]""")
open(p,'w').write(s)
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/bellet-2021.yaml paper/10.1101-2021.10.04.463064.txt; grep -c "—\|–\|rather" claims/bellet-2021.yaml; sed -n '1,175p' claims/bellet-2021.yaml; grep -n "p: \|value: 0" claims/bellet-2021.yaml | sort -u -k2 | head -30; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The file passes the checker. The last thing to confirm is the paragraph numbers in the `source` fields, which I'll check against the page layout.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > b.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
for n in (4,5,6,7,8,9):
    print('=== p',n)
    for b in d[n-1].get_text('dict')['blocks']:
        L=[(round(l['bbox'][0]),''.join(s['text'] for s in l['spans'])) for l in b.get('lines',[])]
        for x,t in L:
            if len(t)>25 and (54<x<66 or 306<x<318): print(x,t[:70])
E
PYTHONPATH=$TMPDIR/py python3 b.py paper/10.1101-2021.10.04.463064.pdf | awk '/===/||/^(5[5-9]|6[0-6]|30[7-9]|31[0-8]) [A-Z]/' | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; cat > b2.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
for n in (4,5,6,7,8,9):
    print('=== p',n)
    rows=[]
    for b in d[n-1].get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']); rows.append((l['bbox'],t))
    # line starts per column; indent = x0 greater than column min by 5-15
    for col in (0,1):
        R=[(bb,t) for bb,t in rows if (bb[0]>300)==bool(col) and len(t)>20]
        from collections import Counter
        m=Counter(round(bb[0]) for bb,_ in R).most_common(1)[0][0]
        for bb,t in sorted(R,key=lambda r:r[0][1]):
            if 5<bb[0]-m<16 : print(col,round(bb[1]),t[:80])
E
PYTHONPATH=$TMPDIR/py python3 b2.py paper/10.1101-2021.10.04.463064.pdf
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; PYTHONPATH=$TMPDIR/py python3 -c "
import pymupdf
d=pymupdf.open('paper/10.1101-2021.10.04.463064.pdf')
for n in (4,7): d[n-1].get_pixmap(dpi=130).save(f'q{n}.png')"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/q7.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent**

Many paragraph numbers were off, because the text extraction drops indents. I'm correcting them from the page layout.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py';s=open(p).read()
s=s.replace("local-global paradigm, paragraph 6","local-global paradigm, paragraph 3")
fix='''
PAR={'fig3bg-serial-position':(3,4),'fig3bg-first-item-reactivation':(3,4),'figs3-last-item-incomplete-trials':(3,4),
'fig3ch-global-context':(4,5),'tables3-s4-context-channels':(4,5),'fig3di-local-deviance':(5,6),'figs4gh-unpredicted-local-deviants':(5,6),
'fig3ej-global-deviance':(5,6),'fig3ej-biphasic':(5,6),'figs4cd-global-deviance-by-sequence':(5,6),'figs4ef-cross-condition':(6,7),
'figs4gh-local-axis-no-global':(6,7),'figs5ab-eye-velocity-local':(6,8),'figs5ab-deviance-without-eye-movements':(6,8),'participation-ratio':(7,8),
'figs5cd-interactions-main-effects':(8,9),'figs5cd-interactions-decoded':(8,9),'fig4ef-context-weakened':(2,1),'fig4ef-context-restored':(2,1),
'fig6c-deviance-not-adaptation':(3,2),'fig6d-diverse-mua':(3,2)}
for x in C:
    if x['id'] in PAR:
        a,b=PAR.pop(x['id']); assert f'paragraph {a}' in x['source'],x['id']; x['source']=x['source'].replace(f'paragraph {a}',f'paragraph {b}')
    if x['id']=='fig4a-d-context-after-any-trial': x['source']='Figure 4C and 4D legend; '+UPD+', paragraph 1'
    if x['id']=='figs5ab-eye-velocity-local': x['source']='Figure S5A and S5B legend; '+R4+', paragraph 8'
assert not PAR
order=['''
s=s.replace("\norder=[",fix,1)
open(p,'w').write(s)
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/bellet-2021.yaml paper/10.1101-2021.10.04.463064.txt; python3 -c "
import yaml
c=yaml.safe_load(open('claims/bellet-2021.yaml'))['claims']
for x in c: print(x['id'],'|',x['source'])
print(len(c),{k:sum(k in x for x in c) for k in('quote','statistics','criterion','expected')},sum(x.get('data')=='elsewhere' for x in c))"; grep -c "—\|–\|[Rr]ather" claims/bellet-2021.yaml; git status --short | grep claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bellet-2021.yaml` with 38 claims. The quote checker reports 0 problems. The two slope p values, garbled in the text extraction, were confirmed on the PDF page.

## Text read
- **Paper:** the file header says "preprint", but the PDF is the version of record (Cell Reports 43, 113952, 2024). It includes the STAR Methods and the supplement (Figures S1 to S6, Tables S1 to S4).
- **Code:** `mebellet/PFCSequenceModels`, v1.2 (commit a799d3e). I read all nine notebooks except some plotting code. Some hold printed outputs, for monkey A only.

## Claims

| | Count |
|---|---|
| Claims (37 findings, 1 link check on the Table S2 trial counts) | 38 |
| With quotes | 38 |
| With statistics | 20 |
| With criteria | 38 |
| With expected values | 7 |
| Marked `elsewhere` (monkey A control experiment, Figshare 24311929) | 5 |

The control experiment is marked `elsewhere` because the EBRAINS description names only the local-global recordings.

## Details left open or contradictory, with the readings named
- **"False discovery rate" correction:** Benjamini-Hochberg (Methods) or Holm-Sidak (what the code runs). The supplementary tables look like Holm-Sidak.
- **Trials in the channel context test:** all completed trials or test trials only.
- **Participation ratio:** fraction of significant sites (Methods) or a variance-based ratio (code). The code's printed values round to the paper's numbers for monkey A.
- **Channel numbers in figures:** counted from 0 or from 1.
- **Most informative channel:** judged at the peak bin or averaged over bins.
- **Cross-condition decoder:** training classes balanced or not; its penalty is assumed from the code's other decoders.
- **Habituation slope:** population axis unscaled or at unit length.
- **Context on the deviance axis:** AUROC pooled over trials or averaged over sessions.
- **Time windows not defined:** two readings each for first-item reactivation, aborted trials, the second phase of the global response, and the WXYZ response.
- **Thresholds I set:** "Close to 1" and "almost perfect" are read as an AUROC of at least 0.9. Where the paper shows an effect without a test, the decision rule is mine and the criterion says no test is given.

Where the code departs from the Methods (cluster threshold, trial balancing, trial selection, window lengths), the Methods give the main result and the code is a variant.

## Missing from the paper or its code
- **No published code:** eye movements, aborted trials, the cross-condition decoder, local-axis decoding of global deviance, spike sorting, and the multi-unit channel tests.
- **Data some claims need:** eye position, aborted trials and sorted single units. I did not check whether the dataset has them.
- **Paper inconsistencies:** the Methods once give 7 sessions for monkey A, but everything else says 6, which I used. One Discussion sentence on XXXY against WXYZ contradicts Figure 6C, so I did not claim it.

## End of run

50 turns, 7 minutes, $4.26 at API prices, result: success.
