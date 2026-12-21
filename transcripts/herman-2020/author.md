# herman-2020 · author · run 50828342832

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/bdw4up0z5.txt

Preview (first 2KB):
Mon Dec 21 15:05:58 UTC 2026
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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/bdw4up0z5.txt"
}
```

```
1	Mon Dec 21 15:05:58 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 830 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dryad.md; ls docs docs/archives; wc -c README.md docs/design.md; cat claims/herman-2020.yaml; ls paper; ls -la /tmp/dryad/xd2547dcx/79965/
```

```
<persisted-output>
Output too large (63.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/b6yiwdtbo.txt

Preview (first 2KB):
# Dryad

- **Datasets.** A Dryad dataset, named by its DOI's suffix without the
  `dryad.` prefix: `10.5061/dryad.bvq83bkk9` is `DRYAD:bvq83bkk9`, in folders
  `dryad-bvq83bkk9` (Dryad DOIs ignore case). The registry's list,
  `targets/dryad.json`, is built from chosen DOIs by
  `tools/build_dryad_targets.py`, which reads each dataset's metadata, latest
  version and file list from the public API v2; for now it holds three datasets
  outside neuroscience, to test the pipeline on a general-purpose repository.
  The papers are the dataset's related works marked `primary_article` (and
  `preprint`); related works marked `software` are the paper's code, usually on
  Zenodo.
- **Versions.** The DOI always resolves to the latest version, and versions
  have no DOIs of their own. Each version has an id in the API
  (`/api/v2/versions/<id>`), which is `published_version` in the target list
  and pins it; a version's number (`versionNumber`) counts metadata edits as
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md docs/design.md | head -400
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 20000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/b6yiwdtbo.txt | tail -c 18500
```

```
ersion id>/files`. Downloading a file is not:
  `/api/v2/files/<file id>/download` answers 401 without a bearer token, and
  the website's download links (`/downloads/file_stream/<file id>`) answer 403
  to scripts. A token comes from an API account, which a person makes from
  their Dryad account (an ORCID login), "My account", "API account"; its client
  id and secret are exchanged for a token, which lasts 10 hours, at
  `POST https://datadryad.org/oauth/token` (`grant_type=client_credentials`).
  The download answers 302 to a presigned URL in Dryad's S3 bucket, which
  answers 400 if the bearer header comes with it.
- **Staged, not streamed.** An agent's commands never see credentials (the
  workflows and `encore check` strip them), so an agent cannot download from
  Dryad. Before an agent starts, `tools/stage_files.py` (the adapter's
  `stage()`) downloads every file of the pinned version to
  `/tmp/dryad/<id>/<version id>/` and checks each against the SHA-256 the file
  list gives; the agent reads them there, in place, into memory
  (`pandas.read_excel` for the Excel workbooks most datasets hold, listing every
  sheet; `zipfile` for zips). The notebooks read the same paths. The
  credentials are the secrets `DRYAD_CLIENT_ID` and `DRYAD_CLIENT_SECRET` in
  the workflows that run agents and entries (`attempt.yml`, `check.yml`), and
  the same environment variables for `encore check`. The dataset's README
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +20000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/b6yiwdtbo.txt
```

```
<persisted-output>
Output too large (44.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/bjy00a17g.txt

Preview (first 2KB):
o-way ANOVA of
    per-neuron per-epoch ROC areas on task-epoch and inactivation state, separately for same-side
    (1409 total d.o.f.) and opposite-side (529) data (Methods, Data analysis, paragraph 7).
    Prevalence, the logistic regression of the proportion of neurons with a significant
    preference on cue-side, task-epoch and inactivation state (paragraph 8; see
    fig4-logistic-same-side for its form and readings), fit to each of the four data sets
    (continuously isolated and independent, same-side and opposite-side), as paragraph 8 says
    "All models"; Figure 3, figure supplement 1B, C, E and F show the independent subpopulation.
    Reproduced when no epoch effect, and no epoch by state interaction (Methods, smallest p =
    0.17), has p < 0.05; not reproduced when any does. The paper prints p = 0.98 for F = 0.9 (an F(4, 1400) of 0.9
    gives p near 0.46) and gives the smallest prevalence p as 0.26 in the Results and 0.14 in the
    Methods; the p-values found are reported against all of these.
- id: fig3ab-same-side-redistribution
  statement: In continuously isolated neurons, same-side SC inactivation cut significant cue-contra
    preferences (across epochs) from 45% (63/141) to 16% (23/141) and raised cue-ipsi preferences
    from 16% (23/141) to 34% (48/141), both changes significant by chi-square proportions tests.
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/bjy00a17g.txt"
}
```

```
1	o-way ANOVA of
2	    per-neuron per-epoch ROC areas on task-epoch and inactivation state, separately for same-side
3	    (1409 total d.o.f.) and opposite-side (529) data (Methods, Data analysis, paragraph 7).
4	    Prevalence, the logistic regression of the proportion of neurons with a significant
5	    preference on cue-side, task-epoch and inactivation state (paragraph 8; see
6	    fig4-logistic-same-side for its form and readings), fit to each of the four data sets
7	    (continuously isolated and independent, same-side and opposite-side), as paragraph 8 says
8	    "All models"; Figure 3, figure supplement 1B, C, E and F show the independent subpopulation.
9	    Reproduced when no epoch effect, and no epoch by state interaction (Methods, smallest p =
10	    0.17), has p < 0.05; not reproduced when any does. The paper prints p = 0.98 for F = 0.9 (an F(4, 1400) of 0.9
11	    gives p near 0.46) and gives the smallest prevalence p as 0.26 in the Results and 0.14 in the
12	    Methods; the p-values found are reported against all of these.
13	- id: fig3ab-same-side-redistribution
14	  statement: In continuously isolated neurons, same-side SC inactivation cut significant cue-contra
15	    preferences (across epochs) from 45% (63/141) to 16% (23/141) and raised cue-ipsi preferences
16	    from 16% (23/141) to 34% (48/141), both changes significant by chi-square proportions tests.
17	  source: Results, Effects of SC inactivation on CDh cue location preferences, paragraph 4; Figure
18	    3A and 3B
19	  quote: Before same-side SC inactivation 45% of CDh neurons (63/141) had significant cue-contra
20	    preferences and 16% (23/141) had significant cue-ipsi preferences ... During same-side SC
[... 883 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; for f in *.txt; do echo "=== $f"; cat "$f"; echo; done
```

```
=== figure1_readme.txt
% Descriptions of the 7 columns of the “data” array.

% (1) "x"       	- number of trials with joystick release
% (2) "y"       	- number of trials with or without joystick release
% (3) "cue in"  	- logical variable indicating whether the cue was inside the
%                 	  inactivation deficit area (true / 1) or not (false / 0).
% (4) "cue chg" 	- logical variable indicating whether the cued stimulus
%                 	  changed (true / 1) or the foil stimulus changes (false / 0).
% (5) "before / during" - logical variable indicating whether responses are
%                  	  from before inactivation (false / 0) or during inactivation  (true / 1).
% (6) "inact side" 	- data from a "same-side" (1) or "opposite-side" (2)
%               	  inactivation (relative to the location of recorded CDh neurons).
% (7) "monkey"   	- data from monkey P (1) or monkey R (2).
=== figure2_panelsABCD_readme.txt
% column descriptions for "countData_stim" (stimulus-onset-aligned mean count data).
% (1) bin centers aligned on stimulus onset
% (2) mean spike count, cue contra, before inactivation, stim onset aligned
% (3) mean spike count, cue ipsi, before inactivation, stim onset aligned
% (4) mean spike count, cue contra, during inactivation, stim onset aligned
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; python -c "
import scipy.io as sio, glob, numpy as np
for f in sorted(glob.glob('*.mat')):
    try:
        d=sio.loadmat(f)
    except Exception as e:
        print(f,'ERR',e); continue
    print('==',f,{k:(v.shape,v.dtype) for k,v in d.items() if not k.startswith('__')}, d['__header__'][:80])
"; head -c 200 figure4_panelD.mat | xxd | head
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import scipy.io as sio, glob, numpy as np
ModuleNotFoundError: No module named 'scipy'
00000000: 4d41 544c 4142 2035 2e30 204d 4154 2d66  MATLAB 5.0 MAT-f
00000010: 696c 652c 2050 6c61 7466 6f72 6d3a 204d  ile, Platform: M
00000020: 4143 4936 342c 2043 7265 6174 6564 206f  ACI64, Created o
00000030: 6e3a 2054 6875 2044 6563 2020 3520 3232  n: Thu Dec  5 22
00000040: 3a32 383a 3232 2032 3031 3920 2020 2020  :28:22 2019     
00000050: 2020 2020 2020 2020 2020 2020 2020 2020                  
00000060: 2020 2020 2020 2020 2020 2020 2020 2020                  
00000070: 2020 2020 0000 0000 0000 0000 0001 494d      ..........IM
00000080: 0f00 0000 0701 0000 789c 3591 214c c241  ........x.5.!L.A
00000090: 14c6 8f20 53e7 4c64 3366 acee 4bce 8c99  ... S.Ld3f..K...
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q sv && . sv/bin/activate && uv pip install -q scipy numpy pandas statsmodels 2>&1 | tail -2; cd /tmp/dryad/xd2547dcx/79965/; python -c "
import scipy.io as sio, glob, numpy as np
np.set_printoptions(linewidth=200, precision=4, suppress=True)
for f in sorted(glob.glob('*.mat')):
    d=sio.loadmat(f)
    print('==',f,{k:(v.shape,v.dtype) for k,v in d.items() if not k.startswith('__')})
"
```

```
== figure1_panelsCD.mat {'data': ((104, 7), dtype('uint8'))}
== figure2_panelsABCD.mat {'countData_stim': ((40, 5), dtype('<f8')), 'countData_change': ((20, 5), dtype('<f8')), 'rocArea': ((5, 2), dtype('<f8')), 'rocAreaCI': ((5, 2, 2), dtype('<f8'))}
== figure2_panelsEFGH.mat {'countData_stim': ((40, 5), dtype('<f8')), 'countData_change': ((20, 5), dtype('<f8')), 'rocArea': ((5, 2), dtype('<f8')), 'rocAreaCI': ((5, 2, 2), dtype('<f8'))}
== figure3_panelA.mat {'data': ((196, 5), dtype('<i2'))}
== figure3_panelB.mat {'data': ((191, 5), dtype('<i2'))}
== figure3_panelC.mat {'data': ((85, 5), dtype('<i2'))}
== figure3_panelD.mat {'data': ((72, 5), dtype('<i2'))}
== figure3_panelE.mat {'binEdges': ((1, 21), dtype('<f8')), 'data': ((980, 3), dtype('<f8'))}
== figure3_panelF.mat {'binEdges': ((1, 21), dtype('<f8')), 'data': ((955, 3), dtype('<f8'))}
== figure3_panelG.mat {'binEdges': ((1, 21), dtype('<f8')), 'data': ((425, 3), dtype('<f8'))}
== figure3_panelH.mat {'binEdges': ((1, 21), dtype('<f8')), 'data': ((360, 3), dtype('<f8'))}
== figure4_panelA.mat {'binEdges': ((1, 51), dtype('<f8')), 'data': ((21700, 1), dtype('<f8'))}
== figure4_panelB.mat {'binEdges': ((1, 51), dtype('<f8')), 'data': ((11580, 1), dtype('<f8'))}
== figure4_panelC.mat {'binEdges': ((1, 51), dtype('<f8')), 'data': ((20210, 1), dtype('<f8'))}
== figure4_panelD.mat {'binEdges': ((1, 51), dtype('<f8')), 'data': ((7510, 1), dtype('<f8'))}
== figure5_panelC.mat {'data': ((10, 10), dtype('<f8'))}
== figure5_panelD.mat {'data': ((10, 10), dtype('<f8'))}
== figure5_panelE.mat {'data': ((10, 10), dtype('<f8'))}
== figure5_panelF.mat {'data': ((10, 9, 3), dtype('<f8'))}
== figure5_panelG.mat {'data': ((10, 4, 3), dtype('<f8'))}
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*; grep -n -i "dryad\|data availab\|Figure 1—source\|source data" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53998.txt",
 "limit": 120
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk 'NR>=120 && NR<=362 {print NR": "substr($0,1,150)}' paper/10.7554-elife.53998.txt | grep -v "^[0-9]*: $"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for n in 121 143 151 153 155 161 163 185 191 193 195 217 219 221 271 273 285 287 289 293 299 301 303 305 307 309 311 313 315 317 319 321 323; do echo "[$n] $(sed -n ${n}p paper/10.7554-elife.53998.txt)"; echo; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/b0uwtl6ch.txt"
}
```

```
1	[121] Effects of SC inactivation on cue-side preferences in independent CDh neuron subpopulations. ( A ) Cue-side preferences in each task-epoch (columns) for each CDh neuron (rows) recorded before same-side SC inactivation. Green areas indicate significant cue-contra preference, gray areas indicate no significant preference, and purple areas indicate significant cue-ipsi preference. Rows (neurons) are sorted from most cue-contra preference at top to most cue-ipsi preference at bottom. Black arrowhead at left edge indicates the example neuron shown in Figure 2A . ( B ) Presentation as in panel ( A ), but for neurons recorded during same-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2B . ( C ) Presentation as in panel ( A ), but for neurons recorded before opposite-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2E . ( D ) Presentation as in panel ( A ), but for neurons recorded during opposite-side SC inactivation. Black arrowhead at left edge indicates the example neuron shown in Figure 2F . ( E ) Histogram of ROC areas comparing cue-contra to cue-ipsi for all CDh neurons recorded before same-side SC inactivation, collapsed across task-epochs. Green bars indicate significant cue-contra preferences, and purple bars indicate significant cue-ipsi preferences. Colored text indicates percentages of significant cue-side preference epochs. ( F ) Presentation as in ( E ), but for during same-side SC inactivation. ( G ) Presentation as in ( E ) but for before opposite-side SC inactivation. ( H ) Presentation as in ( E ) but for during opposite-side SC inactivation. ( I ) Difference-of-histograms plot showing the change in ROC area distribution during same-side SC inactivation. Histogram values in ( E ) were subtracted from values in ( F ), ignoring cue-side preferences. ( J ) Presentation as in ( I ) but for opposite-side SC inactivation data.
2	
3	[143] Figure 4—figure suppl
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np
np.set_printoptions(linewidth=200, precision=4, suppress=True)
d=sio.loadmat('figure1_panelsCD.mat')['data']
print(d)
"
```

```
Mon Dec 21 15:07:24 UTC 2026
[[ 49  91   1   1   1   1   1]
 [ 62  89   1   1   1   1   1]
 [ 50  83   1   1   1   1   1]
 [ 62 115   1   1   1   1   1]
 [ 73 117   1   1   1   1   1]
 [ 73 128   1   1   1   1   2]
 [ 83 120   1   1   1   1   2]
 [ 78 105   1   1   1   1   2]
 [ 78 111   1   1   1   1   2]
 [ 47  87   0   1   1   1   1]
 [ 68  93   0   1   1   1   1]
 [ 63  90   0   1   1   1   1]
 [ 57  92   0   1   1   1   1]
 [ 79 117   0   1   1   1   1]
 [ 57 109   0   1   1   1   2]
 [ 74 118   0   1   1   1   2]
 [ 70 124   0   1   1   1   2]
 [ 75 117   0   1   1   1   2]
 [ 37  43   1   0   1   1   1]
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np, pandas as pd
d=pd.DataFrame(sio.loadmat('figure1_panelsCD.mat')['data'].astype(int),columns=['x','y','cuein','cuechg','during','side','monkey'])
d['k']=d.groupby(['cuein','cuechg','during','side']).cumcount()
d['sess']=d.k+ (d.side==2)*9
print(d.groupby(['sess','during']).y.sum().unstack())
print(d.groupby(['sess','during','cuein']).y.sum().unstack([1,2]))
print(d.groupby(['sess']).monkey.agg(['min','max']).T)
"
```

```
during    0    1
sess            
0       409  267
1       365  272
2       483  264
3       364  305
4       484  356
5       267  343
6       541  341
7       492  330
8       420  335
9       352  328
10      276  302
11      356  294
12      648  331
during    0         1     
cuein     0    1    0    1
sess                      
0       218  191  133  134
1       179  186  139  133
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np, pandas as pd
from scipy.stats import chi2_contingency
d=pd.DataFrame(sio.loadmat('figure1_panelsCD.mat')['data'].astype(int),columns=['x','y','cuein','cuechg','during','side','monkey'])
d['k']=d.groupby(['cuein','cuechg','during','side']).cumcount()
d['sess']=d.k+ (d.side==2)*9
def run(name, contra_col3, before_col5):
    print('==',name)
    for chg in (1,0):
      for contra in (True,False):
        c3 = contra_col3 if contra else 1-contra_col3
        out=[]
        for s in range(13):
            b=d[(d.sess==s)&(d.cuein==c3)&(d.cuechg==chg)&(d.during==before_col5)].iloc[0]
            u=d[(d.sess==s)&(d.cuein==c3)&(d.cuechg==chg)&(d.during==1-before_col5)].iloc[0]
            t=np.array([[b.x,b.y-b.x],[u.x,u.y-u.x]])
            chi,p,_,_=chi2_contingency(t,correction=False)
            out.append((round(b.x/b.y,2),round(u.x/u.y,2),round(chi,1),p<0.01))
        print('chg',chg,'contra' if contra else 'ipsi', 'n sig',sum(o[3] for o in out), 'n up',sum(o[1]>o[0] for o in out))
        print('  ',out)
run('A: col5 inverted',1,1)
run('B: col3 inverted',0,0)
run('as labelled',1,0)
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 21, in <module>
    run('A: col5 inverted',1,1)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 17, in run
    chi,p,_,_=chi2_contingency(t,correction=False)
              ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/sv/lib/python3.13/site-packages/scipy/stats/contingency.py", line 328, in chi2_contingency
    raise ValueError("The internally computed table of expected "
                     f"frequencies has a zero element at {zeropos}.")
ValueError: The internally computed table of expected frequencies has a zero element at (np.int64(0), np.int64(1)).
== A: col5 inverted
chg 1 contra n sig 12 n up 0
   [(np.float64(0.54), np.float64(0.26), np.float64(17.9), np.True_), (np.float64(0.7), np.float64(0.48), np.float64(9.9), np.True_), (np.float64(0.6), np.float64(0.39), np.float64(9.6), np.True_), (np.float64(0.54), np.float64(0.29), np.float64(14.9), np.True_), (np.float64(0.62), np.float64(0.26), np.float64(34.2), np.True_), (np.float64(0.57), np.float64(0.15), np.float64(38.2), np.True_), (np.float64(0.69), np.float64(0.32), np.float64(41.4), np.True_), (np.float64(0.74), np.float64(0.41), np.float64(28.2), np.True_), (np.float64(0.7), np.float64(0.44), np.float64(17.8), np.True_), (np.float64(0.68), np.float64(0.56), np.float64(4.1), np.False_), (np.float64(0.74), np.float64(0.55), np.float64(7.1), np.True_), (np.float64(0.63), np.float64(0.11), np.float64(68.9), np.True_), (np.float64(0.72), np.float64(0.49), np.float64(17.2), np.True_)]
chg 1 ipsi n sig 5 n up 10
   [(np.float64(0.54), np.float64(0.7), np.float64(5.9), np.False_), (np.float64(0.73), np.float64(0.79), np.float64(0.9), np.False_), (np.float64(0.7), np.float64(0.87), np.float64(10.9), np.True_), (np.float64(0.62), np.float64(0.92), np.float64(29.5), np.True_), (np.float64(0.68), np.float64(0.86), np.float64(14.7), np.True_), (np.float64(0.52), np.float64(0.51), np.float64(0.0), np.False_), (np.float64(0.
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np, pandas as pd
from scipy.stats import chi2_contingency
d=pd.DataFrame(sio.loadmat('figure1_panelsCD.mat')['data'].astype(int),columns=['x','y','cuein','cuechg','during','side','monkey'])
d['k']=d.groupby(['cuein','cuechg','during','side']).cumcount()
d['sess']=d.k+ (d.side==2)*9
def chi(t):
    if (t.sum(0)==0).any(): return 0.0,1.0
    c,p,_,_=chi2_contingency(t,correction=False); return c,p
def run(name, contra_col3, before_col5):
    print('==',name)
    for chg in (1,0):
      for contra in (True,False):
        c3 = contra_col3 if contra else 1-contra_col3
        out=[]
        for s in range(13):
            b=d[(d.sess==s)&(d.cuein==c3)&(d.cuechg==chg)&(d.during==before_col5)].iloc[0]
            u=d[(d.sess==s)&(d.cuein==c3)&(d.cuechg==chg)&(d.during==1-before_col5)].iloc[0]
            t=np.array([[b.x,b.y-b.x],[u.x,u.y-u.x]])
            c,p=chi(t)
            out.append((round(b.x/b.y,2),round(u.x/u.y,2),round(c,1),p<0.01))
        print('chg',chg,'contra' if contra else 'ipsi', 'n sig',sum(o[3] for o in out), 'n up',sum(o[1]>o[0] for o in out), 'sig up', sum(o[3] and o[1]>o[0] for o in out),'sig down', sum(o[3] and o[1]<o[0] for o in out))
        print('  ',[o[:3] for o in out])
run('A: col5 inverted',1,1)
run('B: col3 inverted',0,0)
run('as labelled',1,0)
" 2>&1 | grep -v "^   "
```

```
== A: col5 inverted
chg 1 contra n sig 12 n up 0 sig up 0 sig down 12
chg 1 ipsi n sig 5 n up 10 sig up 5 sig down 0
chg 0 contra n sig 2 n up 1 sig up 0 sig down 2
chg 0 ipsi n sig 1 n up 10 sig up 1 sig down 0
== B: col3 inverted
chg 1 contra n sig 5 n up 1 sig up 0 sig down 5
chg 1 ipsi n sig 12 n up 13 sig up 12 sig down 0
chg 0 contra n sig 1 n up 2 sig up 0 sig down 1
chg 0 ipsi n sig 2 n up 11 sig up 2 sig down 0
== as labelled
chg 1 contra n sig 12 n up 13 sig up 12 sig down 0
chg 1 ipsi n sig 5 n up 1 sig up 0 sig down 5
chg 0 contra n sig 2 n up 11 sig up 2 sig down 0
chg 0 ipsi n sig 1 n up 2 sig up 0 sig down 1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np
np.set_printoptions(linewidth=200, precision=4, suppress=True)
for f in ['figure2_panelsABCD.mat','figure2_panelsEFGH.mat']:
    d=sio.loadmat(f); print(f); print('roc',d['rocArea']); print('ci',d['rocAreaCI'][:,:,0], d['rocAreaCI'][:,:,1]); print(d['countData_stim'][[0,1,-1]], d['countData_change'][[0,1,-1]])
for p in 'ABCD':
    a=sio.loadmat(f'figure3_panel{p}.mat')['data']; print(p,a.shape,np.unique(a,return_counts=True), (a==1).mean(), (a==-1).mean())
for p in 'EFGH':
    a=sio.loadmat(f'figure3_panel{p}.mat'); x=a['data']; print(p,x.shape, np.isnan(x).sum(), x[:,0].min(),x[:,0].max(), x[:,1].sum(), x[:,2].sum(), x[:,0].mean(), a['binEdges'])
"
```

```
figure2_panelsABCD.mat
roc [[0.605  0.5328]
 [0.6495 0.4503]
 [0.5916 0.486 ]
 [0.606  0.4686]
 [0.5463 0.4163]]
ci [[0.5336 0.4831]
 [0.5933 0.3967]
 [0.5187 0.437 ]
 [0.5383 0.4216]
 [0.4855 0.3683]] [[0.6665 0.5766]
 [0.6995 0.4981]
 [0.6572 0.5484]
 [0.6553 0.5196]
 [0.6109 0.4702]]
[[-0.975   0.2816  0.1596  0.2351  0.1998]
 [-0.925   0.4396  0.2155  0.2459  0.2069]
 [ 0.975   0.4483  0.3062  0.3034  0.3363]] [[-0.975   0.5748  0.4713  0.346   0.4541]
 [-0.925   0.6495  0.5179  0.3885  0.4782]
 [-0.025   0.7311  0.6201  0.3765  0.4514]]
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np
np.set_printoptions(linewidth=200, precision=4, suppress=True)
L=lambda f:sio.loadmat(f)
f2a=L('figure2_panelsABCD.mat')['rocArea']; f2e=L('figure2_panelsEFGH.mat')['rocArea']
for p,ref in zip('EFGH',[f2a[:,0],f2a[:,1],f2e[:,0],f2e[:,1]]):
    x=L(f'figure3_panel{p}.mat')['data']
    print(p,'col2==col3',(x[:,1]==x[:,2]).all())
    idx=[np.where(np.isclose(x[:,0],v,atol=1e-4))[0] for v in ref]
    print('  matches',idx)
"
```

```
E col2==col3 True
  matches [array([40]), array([41]), array([42]), array([ 43, 213]), array([44])]
F col2==col3 True
  matches [array([ 40, 699]), array([ 41, 182, 210, 738, 947]), array([ 42, 169, 247]), array([ 43, 397, 469, 474]), array([44])]
G col2==col3 True
  matches [array([], dtype=int64), array([], dtype=int64), array([], dtype=int64), array([], dtype=int64), array([], dtype=int64)]
H col2==col3 True
  matches [array([], dtype=int64), array([], dtype=int64), array([], dtype=int64), array([239]), array([], dtype=int64)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np
np.set_printoptions(linewidth=200, precision=4, suppress=True)
L=lambda f:sio.loadmat(f)
f2e=L('figure2_panelsEFGH.mat')['rocArea']
for p in 'EFGH':
    x=L(f'figure3_panel{p}.mat')['data'][:,0].reshape(-1,5)
    for j in range(2):
        dist=np.abs(x-f2e[:,j]).max(1); i=dist.argmin(); print(p,j,i,dist[i],x[i])
A=L('figure3_panelA.mat')['data']; B=L('figure3_panelB.mat')['data']; print(A[8],B[8])
for p,q in zip('ABCD','EFGH'):
    s=L(f'figure3_panel{p}.mat')['data']; x=L(f'figure3_panel{q}.mat')['data']
    r=x[:,0].reshape(-1,5); fl=x[:,1].reshape(-1,5)
    print(p,q,'flag==(s!=0)',(fl==(s!=0)).mean(), 'sign agree', ((s==1)<= (r>0.5)).all(), ((s==-1)<=(r<0.5)).all())
"
```

```
E 0 107 0.019456833784664063 [0.3824 0.3671 0.3679 0.3774 0.3739]
E 1 28 0.020880870286312858 [0.4529 0.4529 0.4433 0.4584 0.4641]
F 0 104 0.019873684879651132 [0.3824 0.381  0.3837 0.377  0.3686]
F 1 136 0.00731555103550291 [0.472  0.4451 0.4661 0.4745 0.4496]
G 0 15 0.05309902160410135 [0.4347 0.4113 0.3612 0.3688 0.4114]
G 1 18 0.025589670406093667 [0.4462 0.47   0.4332 0.459  0.4684]
H 0 52 0.05343815898812293 [0.3879 0.39   0.3684 0.3434 0.3674]
H 1 41 0.026493922991476515 [0.4436 0.4298 0.4624 0.4903 0.4496]
[1 1 1 1 1] [0 1 1 1 0]
A E flag==(s!=0) 0.5918367346938775 sign agree False False
B F flag==(s!=0) 0.6376963350785341 sign agree False False
C G flag==(s!=0) 0.7058823529411765 sign agree False False
D H flag==(s!=0) 0.5972222222222222 sign agree False False
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np
L=lambda f:sio.loadmat(f)
for p,q in zip('ABCD','EFGH'):
    s=L(f'figure3_panel{p}.mat')['data']; x=L(f'figure3_panel{q}.mat')['data']
    r=x[:,0]; fl=x[:,1].astype(bool)
    print(q,'flagged',fl.sum(),'flagged r>.5',(fl&(r>.5)).sum(),'flagged r<.5',(fl&(r<.5)).sum(), 'A +1',(s==1).sum(),'A -1',(s==-1).sum(), 'min flagged r', r[fl].min(), 'max unflagged r>.5', r[(~fl)&(r>.5)].max())
    # per-neuron count of +1 in A vs per neuron flagged in E: compare multisets
    a=np.sort((s==1).sum(1)); e=np.sort(fl.reshape(-1,5).sum(1)); print('  per-neuron +1 multiset equal', (a==e).all())
    # sort key test: A rows sorted by mean roc?
"
```

```
E flagged 240 flagged r>.5 240 flagged r<.5 0 A +1 240 A -1 148 min flagged r 0.5498782467532467 max unflagged r>.5 0.5791455007256894
  per-neuron +1 multiset equal True
F flagged 93 flagged r>.5 93 flagged r<.5 0 A +1 93 A -1 236 min flagged r 0.5468782004729718 max unflagged r>.5 0.563246001154498
  per-neuron +1 multiset equal True
G flagged 54 flagged r>.5 54 flagged r<.5 0 A +1 54 A -1 71 min flagged r 0.5520239460059172 max unflagged r>.5 0.5716157381278724
  per-neuron +1 multiset equal True
H flagged 63 flagged r>.5 63 flagged r<.5 0 A +1 63 A -1 45 min flagged r 0.542272443602071 max unflagged r>.5 0.5615916955017302
  per-neuron +1 multiset equal True
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np
np.set_printoptions(linewidth=200, precision=4, suppress=True)
L=lambda f:sio.loadmat(f)
print(L('figure3_panelE.mat')['data'][40:45], L('figure3_panelF.mat')['data'][40:45])
for p in 'ABCD':
    a=L('figure4_panel'+p+'.mat'); x=a['data'][:,0]
    from scipy.stats import skew
    print(p,x.size,np.isnan(x).sum(),x.min(),x.max(),x.mean(),np.std(x),skew(x[~np.isnan(x)]), np.diff(a['binEdges'][0])[:2])
for p in 'CDEFGHIJKLMN':
    x=L('figure5_panel'+p+'.mat')['data']; print(p,x.shape, x.sum(0).round(3) if x.ndim==2 else x.sum(2).round(3)[:, :])
"
```

```
Mon Dec 21 15:09:20 UTC 2026
[[0.605  1.     1.    ]
 [0.6495 1.     1.    ]
 [0.5916 1.     1.    ]
 [0.606  1.     1.    ]
 [0.5463 0.     0.    ]] [[0.5328 0.     0.    ]
 [0.4503 0.     0.    ]
 [0.486  0.     0.    ]
 [0.4686 0.     0.    ]
 [0.4163 0.     0.    ]]
A 21700 0 -0.557783471439873 0.72886052919554 0.01940126406612578 0.1066691988441268 0.5309642426417296 [0.02 0.02]
B 11580 0 -0.4343918778789065 0.8228355930872695 0.010578078199452898 0.09516201525790748 0.8238643216889064 [0.02 0.02]
C 20210 0 -0.31028293786802513 0.6850909229984214 0.020843271424855307 0.08958906175228037 1.01539746370949 [0.02 0.02]
D 7510 0 -0.3289365795144425 0.9022424218859152 0.01753227353357774 0.11246226603719237 1.934113955753587 [0.02 0.02]
C (10, 10) [1. 1. 1. 1. 1. 1. 1. 1. 1. 1.]
D (10, 10) [1. 1. 1. 1. 1. 1. 1. 1. 1. 1.]
E (10, 10) [-0.  0.  0.  0.  0. -0. -0.  0. -0.  0.]
F (10, 9, 3) [[1. 1. 1. 1. 1. 1. 1. 1. 1.]
 [1. 1. 1. 1. 1. 1. 1. 1. 1.]
 [1. 1. 1. 1. 1. 1. 1. 1. 1.]
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy.io as sio, numpy as np
np.set_printoptions(linewidth=200, precision=3, suppress=True)
L=lambda p:sio.loadmat('figure5_panel'+p+'.mat')['data']
F,G,H,Lm,M,N=[L(p) for p in 'FGHLMN']
print('H==L-F',np.abs(H-(Lm-F)).max(),' N==M-G',np.abs(N-(M-G)).max(), 'N==G-M', np.abs(N-(G-M)).max())
C,D,E,I,J,K=[L(p) for p in 'CDEIJK']
print('E==D-C',np.abs(E-(D-C)).max(),'K==J-I',np.abs(K-(J-I)).max())
print('diag C',np.diag(C).round(3), np.diag(C).mean(), 'D',np.diag(D).mean(),'I',np.diag(I).mean(),'J',np.diag(J).mean())
for nm,X in zip('F L G M'.split(),[F,Lm,G,M]): print(nm, X[:,:,0].mean().round(4), X[:,:,0].mean(0).round(3))
print('C[0,0], C[5,0]',C[0,0],C[5,0])
"
```

```
H==L-F 6.938893903907228e-17  N==M-G 5.551115123125783e-17 N==G-M 0.34087530966143686
E==D-C 0.0 K==J-I 0.0
diag C [0.808 0.82  0.621 0.612 0.61  0.819 0.83  0.609 0.585 0.596] 0.6908706308971142 D 0.4628944866495554 I 0.7065654549078306 J 0.6918035512850669
F 0.6978 [0.763 0.981 0.588 0.643 0.676 0.539 0.577 0.734 0.779]
L 0.4645 [0.533 0.686 0.339 0.395 0.348 0.396 0.348 0.628 0.507]
G 0.7118 [0.767 0.795 0.703 0.582]
M 0.7215 [0.764 0.8   0.711 0.612]
C[0,0], C[5,0] 0.8079814921920185 0.18970503181029497
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; python -c "
import scipy, scipy.io as sio, numpy as np, time
from scipy.stats import levy_stable
print(scipy.__version__)
x=sio.loadmat('figure4_panelA.mat')['data'][:,0]
t=time.time(); p0=levy_stable._fitstart(x); print('mcculloch',p0, time.time()-t)
t=time.time(); 
xs=np.random.default_rng(0).choice(x,2000,replace=False)
ll=levy_stable.logpdf(xs,*p0).sum(); print('logpdf 2000',time.time()-t, ll)
"
```

```
1.18.1
mcculloch (np.float64(1.7818438527190024), np.float64(0.7703193056968096), np.float64(0.024099957074546388), np.float64(0.06609175257178299)) 0.0017604827880859375
logpdf 2000 1.9919166564941406 1662.2617320709196
Shell cwd was reset to
```

**Agent calls Bash**

```bash
ls entries/fouke-2025/ attempts/ | head -50; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150; cat papers/datasets/herman-2020.yaml; ls questions | head
```

```
attempts/:
adams-2017-01.yaml
aimon-2019-01.yaml
alasfour-2024-01.yaml
allen-2026-01.yaml
alonso-2020-01.yaml
alvarez-estevez-2022-01.yaml
amjad-2025-01.yaml
amjad-2025-02.yaml
andreassen-2022-01.yaml
andrews-2024-01.yaml
arbabi-2023-01.yaml
arbabi-2023-02.yaml
armstrong-2026-01.yaml
arsenault-2019-01.yaml
asari-2009-01.yaml
asari-2009-02.yaml
ashworth-2025-01.yaml
athalye-2023-01.yaml
azcorra-2023-01.yaml
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; grep -rl "/tmp/dryad" entries tools 2>/dev/null | head; ls schemas; grep -n "dryad" tools/entry.py | head -20
```

```
findings:
- kind: data_missing
  statement: The dandiset holds only the freely swimming tracking of Figure 1 and Figure S1. The
    two-photon imaging and the head-fixed tail tracking behind Figures 2 to 4 are not in it, and
    the GitLab repository the paper names for all behavioural and imaging data holds analysis
    notebooks only. Nine of the paper's main findings cannot be tested.
- kind: metadata_insufficient
  statement: The stimulus codes 0 to 20 have no names or description in the files or the
    dandiset metadata. They can be named only from the paper's analysis notebook and the protocol
    file of its stimulus software.
- kind: code_mismatch
  statement: The paper's analysis notebook labels code 9 as lateral right and 11 as lateral left,
    while its conversion of the stimulus software's names gives the reverse (it carries a remap
    that swaps them). The data do not settle which is right; zebrafish barely turn to either, and
    Danionella turn more to the right for code 11, which fits the stimulus software's assignment
    only if the fish turn with lateral motion.
- kind: metadata_error
  statement: Subject ids 0 to 11 are each used for one zebrafish and one Danionella cerebrum, so
    subject_id does not identify an animal. The archive's summary counts 25 subjects and lists
    only Danio rerio; the files hold 37 fish of two species.
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
ls tools tools/archives; grep -n "def \|tmp/dryad\|DRYAD" tools/archives/dryad.py | head -40
```

```
tools:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
build_reuse_targets.py
build_site.py
build_sparc_targets.py
build_targets.py
[... 65 more lines not kept]
```

**Agent**

Now the archive metadata (public API) for versions and digests.

**Agent calls Bash**

```bash
curl -s https://datadryad.org/api/v2/versions/79965/files | python -c "
import json,sys; d=json.load(sys.stdin); fs=d['_embedded']['stash:files']
for f in fs: print(f['path'], f.get('size'), f.get('digestType'), f.get('digest'))
print(len(fs), d.get('total'))
"; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.xd2547dcx/versions" | python -c "
import json,sys; d=json.load(sys.stdin); 
for v in d['_embedded']['stash:versions']: print(v['_links']['self']['href'], v.get('versionNumber'), v.get('versionStatus'), v.get('publicationDate'), v.get('lastModificationDate'))
"; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.xd2547dcx" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://datadryad.org/api/v2/versions/79965/files?page=2" | python -c "
import json,sys; d=json.load(sys.stdin); fs=d['_embedded']['stash:files']
for f in fs: print(f['path'], f.get('size'), f.get('digestType'), f.get('digest'))
"; curl -s "https://datadryad.org/api/v2/versions/79965/files?page=3" | python -c "
import json,sys; d=json.load(sys.stdin); fs=d['_embedded']['stash:files']
for f in fs: print(f['path'], f.get('size'), f.get('digestType'), f.get('digest'))
"; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.xd2547dcx" | python -c "
import json,sys; d=json.load(sys.stdin); [print(k, str(v)[:1500]) for k,v in d.items() if k not in ('_links','authors')]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
wc -l tools/entry.py; grep -n "def \|tmp\|local path\|sanity\|finding-\|claim:" tools/entry.py | head -80
```

```
795 tools/entry.py
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 182,240p tools/entry.py; sed -n 470,506p tools/entry.py
```

```
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
    for name in sorted(set(listed) - set(present)):
        report.error(rel / "entry.yaml", f"listed notebook {name!r} does not exist")
    helpers = entry.get("helpers", [])
    for name in helpers:
        if not (entry_dir / name).is_file():
            report.error(rel / "entry.yaml", f"listed helper {name!r} does not exist")

[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "tmp\|dryad\|DRYAD" entries/chan-2024/chan.py | head -20; grep -rn "dryad" tools/archives/__init__.py | head
```

```
1:"""Loading and measures for Chan et al. (2024), Science 383, 607, on Dryad doi:10.5061/dryad.vt4b8gtzk.
4:token, so the files are staged before the run in /tmp/dryad/vt4b8gtzk/289757/ and read there, in
6:list by `check_dryad_files`.
34:DRYAD_ID = "vt4b8gtzk"
35:DRYAD_VERSION = "289757"
36:DRYAD_DOI = "10.5061/dryad.vt4b8gtzk"
38:# root / "dryad" / id / version); docs/archives.md, "Dryad", has notebooks read them there.
39:STAGED = Path("/tmp")
40:DRYAD_DIR = STAGED / "dryad" / DRYAD_ID / DRYAD_VERSION
41:DRYAD_FILES_API = f"https://datadryad.org/api/v2/versions/{DRYAD_VERSION}/files"
52:def dryad_file_list():
54:    out, url = {}, DRYAD_FILES_API
62:        url = "https://datadryad.org" + nxt["href"] if nxt else None
74:def check_dryad_files():
77:    for name, (size, digest) in sorted(dryad_file_list().items()):
78:        p = DRYAD_DIR / name
84:def dryad(name):
85:    return DRYAD_DIR / name
293:    return pd.read_csv(dryad("Fig2D_ToFdata.txt"), sep="\t")
298:    a = np.loadtxt(dryad(f"Fig_S4_{name}_NO3_oxidation_benzene_cation_CIMS.txt"))
```

**Agent calls Bash**

```bash
date -u; mkdir -p entries/herman-2020; grep -n "runtime_minutes\|python" schemas/entry.schema.json | head; python -c "import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties'],indent=0)[:6000])"
```

```
Mon Dec 21 15:10:51 UTC 2026
20:    "python": {"description": "The Python version the entry runs on, major.minor; its lock is compiled for it (tools/entry.py lock). Entries from before the field run on the version their lock names.", "type": "string", "pattern": "^3\\.[0-9]+$"},
31:          "runtime_minutes": {"description": "Roughly how long it takes to run.", "type": "integer", "minimum": 1}
{
"schema_version": {
"const": 3
},
"id": {
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
},
"datasets": {
"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").",
"type": "array",
"minItems": 1,
"items": {
"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.",
"type": "object",
"additionalProperties": false,
"required": [
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));p=s['properties']
print(json.dumps(p['outcomes']['items']['properties'],indent=0)[2500:5000]); print(json.dumps(p['findings'],indent=0)[:4000]); print(list(p.keys()))"
```

```
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
"methods_unavailable",
"format_error",
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; cat > $TMPDIR/st.py <<'EOF'
import scipy.io as sio, numpy as np, time
from scipy.stats import levy_stable
from scipy.optimize import minimize
levy_stable.parameterization='S0'
def nll(theta, x, grid=np.linspace(-60,60,601)):
    a,b,c,mu=theta
    if not (0.5<a<=2 and -1<=b<=1 and c>0): return 1e12
    z=(x-mu)/c
    g=np.linspace(min(z.min(),-1)-0.1, max(z.max(),1)+0.1, 400)
    lp=np.log(np.maximum(levy_stable.pdf(g,a,b),1e-300))
    return -(np.interp(z,g,lp)-np.log(c)).sum()
for p in 'ABCD':
    x=sio.loadmat(f'figure4_panel{p}.mat')['data'][:,0]
    t=time.time(); p0=levy_stable._fitstart(x)
    a0,b0,l0,s0=p0
    r=minimize(nll,[min(a0,1.99),b0,s0,np.median(x)],args=(x,),method='Nelder-Mead',options=dict(maxiter=400,xatol=1e-4,fatol=1e-3))
    print(p, 'mcc',np.round(p0,4),'mle',np.round(r.x,4), r.nfev, round(time.time()-t,1))
EOF
python $TMPDIR/st.py
```

```
A mcc [1.7818 0.7703 0.0059 0.0661] mle [1.8271 0.6866 0.0675 0.0086] 222 90.0
B mcc [ 1.8688  1.     -0.0023  0.0602] mle [ 1.8374e+00  8.6860e-01  5.9900e-02 -7.0000e-04] 402 166.3
C mcc [1.8006 1.     0.0049 0.0549] mle [1.7958 0.9532 0.0547 0.0064] 195 78.6
D mcc [ 1.6683  0.8344 -0.0067  0.0581] mle [ 1.7056  0.8989  0.059  -0.0065] 291 105.6
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; cat > $TMPDIR/lg.py <<'EOF'
import scipy.io as sio, numpy as np, pandas as pd
import statsmodels.api as sm, statsmodels.formula.api as smf
L=lambda f:sio.loadmat(f)['data']
for side,(pb,pd_) in {'same':('A','B'),'opp':('C','D')}.items():
    rows=[]
    for state,p in ((0,pb),(1,pd_)):
        a=L(f'figure3_panel{p}.mat'); n=a.shape[0]
        for e in range(5):
            for cue,val in (('contra',1),('ipsi',-1)):
                k=int((a[:,e]==val).sum()); rows.append(dict(state=state,epoch=e+1,cue=cue,k=k,n=n,prop=k/n))
    df=pd.DataFrame(rows)
    for name,f in (('a','prop ~ C(cue, Treatment("contra")) + C(epoch) + state + C(cue, Treatment("contra")):state'),
                   ('b','prop ~ C(cue, Treatment("contra")) * epoch * state')):
        m=smf.glm(f,df,family=sm.families.Binomial(),var_weights=df.n).fit()
        print(side,name,m.df_resid); print(pd.DataFrame({'coef':m.params,'t':m.tvalues,'p':m.pvalues}).round(4))
        print(' dev vs const', m.null_deviance-m.deviance)
EOF
python $TMPDIR/lg.py
```

```
same a 12
                                             coef        t       p
Intercept                                 -1.2293 -10.7404  0.0000
C(cue, Treatment("contra"))[T.ipsi]       -0.6010  -5.1753  0.0000
C(epoch)[T.2]                              0.1520   1.1355  0.2562
C(epoch)[T.3]                              0.1774   1.3303  0.1834
C(epoch)[T.4]                              0.1174   0.8732  0.3826
C(epoch)[T.5]                              0.0643   0.4742  0.6353
state                                     -1.1012  -8.3389  0.0000
C(cue, Treatment("contra"))[T.ipsi]:state  1.7142   9.7304  0.0000
 dev vs const 111.15491403558953
same b 12
                                                   coef       t       p
Intercept                                       -1.1758 -6.7177  0.0000
C(cue, Treatment("contra"))[T.ipsi]             -0.6714 -2.4382  0.0148
epoch                                            0.0166  0.3151  0.7527
C(cue, Treatment("contra"))[T.ipsi]:epoch        0.0233  0.2832  0.7770
state                                           -0.9975 -3.2336  0.0012
C(cue, Treatment("contra"))[T.ipsi]:state        1.7559  4.2445  0.0000
epoch:state                                     -0.0344 -0.3687  0.7123
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd /tmp/dryad/xd2547dcx/79965/; . $TMPDIR/sv/bin/activate; cat > $TMPDIR/cl.py <<'EOF'
import scipy.io as sio, numpy as np, pandas as pd, warnings
warnings.filterwarnings('ignore')
import statsmodels.api as sm, statsmodels.formula.api as smf
from scipy.stats import chi2_contingency
L=lambda p:sio.loadmat('figure5_panel'+p+'.mat')['data']
print('chi all-trials', chi2_contingency([[240,740],[93,862]],correction=False)[:2], chi2_contingency([[148,832],[236,719]],correction=False)[:2])
def frame(B,D):
    rows=[]
    for state,X in ((0,B),(1,D)):
        for cls in range(10):
            for s in range(X.shape[1]):
                for cat,nm in enumerate(['cc','ee','ce']):
                    rows.append(dict(state=state,cls=cls,sess=s,cat=nm,rate=X[cls,s,cat]))
    return pd.DataFrame(rows)
for side,(b,d) in {'same':('F','L'),'opp':('G','M')}.items():
    df=frame(L(b),L(d))
    for ref in ('cc','ee'):
        f=f'rate ~ state*C(cat, Treatment("{ref}")) + C(sess) + C(cls)'
        m=smf.glm(f,df,family=sm.families.Binomial()).fit()
        t=m.tvalues; print(side,ref,len(df),m.df_resid); print(t[[i for i in t.index if 'state' in i]].round(4).to_dict(), m.pvalues[[i for i in t.index if 'state' in i]].round(4).to_dict())
    B,D=L(b),L(d)
    print(' before cc',B[:,:,0].mean(),'during',D[:,:,0].mean(),'fall contra',(B[:5,:,0]-D[:5,:,0]).mean(),'fall ipsi',(B[5:,:,0]-D[5:,:,0]).mean(),'rise ce',(D[:,:,2]-B[:,:,2]).mean(),'rise ee',(D[:,:,1]-B[:,:,1]).mean())
EOF
python $TMPDIR/cl.py
```

```
chi all-trials (np.float64(73.87211187628021), np.float64(8.334553544639345e-18)) (np.float64(28.081109716740563), np.float64(1.1633587301033345e-07))
same cc 540 517
{'state': -3.138, 'state:C(cat, Treatment("cc"))[T.ce]': 3.7847, 'state:C(cat, Treatment("cc"))[T.ee]': 3.1135} {'state': 0.0017, 'state:C(cat, Treatment("cc"))[T.ce]': 0.0002, 'state:C(cat, Treatment("cc"))[T.ee]': 0.0018}
same ee 540 517
{'state': 1.4732, 'state:C(cat, Treatment("ee"))[T.cc]': -3.1135, 'state:C(cat, Treatment("ee"))[T.ce]': 0.5247} {'state': 0.1407, 'state:C(cat, Treatment("ee"))[T.cc]': 0.0018, 'state:C(cat, Treatment("ee"))[T.ce]': 0.5998}
 before cc 0.6978082597709541 during 0.4644985245194278 fall contra 0.2584800689272471 fall ipsi 0.2081394015758056 rise ce 0.1465204774495049 rise ee 0.08678925780202149
opp cc 240 222
{'state': 0.0959, 'state:C(cat, Treatment("cc"))[T.ce]': -0.1162, 'state:C(cat, Treatment("cc"))[T.ee]': -0.0991} {'state': 0.9236, 'state:C(cat, Treatment("cc"))[T.ce]': 0.9075, 'state:C(cat, Treatment("cc"))[T.ee]': 0.921}
opp ee 240 222
{'state': -0.0513, 'state:C(cat, Treatment("ee"))[T.cc]': 0.0991, 'state:C(cat, Treatment("ee"))[T.ce]': -0.0141} {'state': 0.959, 'state:C(cat, Treatment("ee"))[T.cc]': 0.921, 'state:C(cat, Treatment("ee"))[T.ce]': 0.9887}
 before cc 0.7118012269113682 during 0.7214697436304013 fall contra -0.015076372967001267 fall ipsi -0.004260660471064726 rise ce -0.005702133932718711 rise ee -0.00396638278631428
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "entries/herman-2020/herman.py",
 "content": "\"\"\"Loading and measures for Herman, Arcizet and Krauzlis (2020), eLife 9, e53998, on Dryad\ndoi:10.5061/dryad.xd2547dcx, version 79965 (the only published version).\n\nDryad needs a token to download a file, which an entry's commands cannot hold (docs/archives/dryad.md),\nso the files of the pinned version are staged before the run in /tmp/dryad/xd2547dcx/79965/ and read\nthere, in place, into memory. `check_dryad_files` checks each file read against the SHA-256 that\nDryad's public file list gives.\n\nThe deposit holds the source data of the paper's figures, numbered as in the bioRxiv preprint\n(10.1101/843235v1) that the Dryad record cites for its methods, not as in the eLife version:\n\n- figure1_panelsCD.mat: behavioral counts (paper Figure 1C to 1G);\n- figure2_panels*.mat: the two example neurons (paper Figure 2);\n- figure3_panel*.mat: independent subpopulations, per-epoch significance and ROC areas (paper Figure 4);\n- figure4_panel*.mat: pairwise spike-count correlations (paper Figure 5);\n- figure5_panel*.mat: classifier confusion matrices and per-session rates (paper Figure 6).\n\nWhere each parameter comes from is said next to it: the claims file (`claims/herman-2020.yaml`), a\npassage of the paper (Author, step 1.6), an assumption (said what and why), or a standard choice\nfor a detail that cannot change a result.\n\"\"\"\nfrom __future__ import annotations\n\nimport hashlib\nimport json\nimport urllib.request\nfrom pathlib import Path\n\nimport numpy as np\nimport pandas as pd\nimport scipy.io as sio\nfrom scipy import stats\nfrom scipy.optimize import minimize\n\nDRYAD_ID = \"xd2547dcx\"\nDRYAD_VERSION = \"79965\"\nDRYAD_DOI = \"10.5061/dryad.xd2547dcx\"\n# Staged copy of the pinned version (docs/archives/dryad.md): root / \"dryad\" / id / version.\nSTAGED = Path(\"/tmp\")\nDRYAD_DIR = STAGED / \"dryad\" / DRYAD_ID / DRYAD_VERSION\nDRYAD_FILES_API = f\"https://datadryad.org/api/v2/versions/{DRYAD_VERSION}/files\"\n\nEPOCHS = [\"pre-cue\", \"post-cue\", \"visual\", \"delay\", \"pre-change\"]\n\n\n# --- files -------------------------------------------------------------------------------------\n\ndef dryad_file_list() -> dict:\n    \"\"\"Name -> (size, sha256) from Dryad's public file list of the pinned version.\"\"\"\n    out, url = {}, DRYAD_FILES_API\n    while url:\n        with urllib.request.urlopen(url, timeout=60) as r:\n            page = json.load(r)\n        for f in page[\"_embedded\"][\"stash:files\"]:\n            out[f[\"path\"]] = (f[\"size\"], f[\"digest\"])\n        nxt = page.get(\"_links\", {}).get(\"next\")\n        url = \"https://datadryad.org\" + nxt[\"href\"] if nxt else None\n    return out\n\n\ndef check_dryad_files() -> pd.DataFrame:\n    \"\"\"Every listed file, its size and SHA-256 as listed, and whether the staged copy matches.\"\"\"\n    rows = []\n    for name, (size, digest) in sorted(dryad_file_list().items()):\n        p = DRYAD_DIR / name\n        data = p.read_bytes() if p.is_file() else b\"\"\n        rows.append(dict(file=name, size=size, sha256=digest,\n                         matches=p.is_file() and len(data) == size and hashlib.sha256(data).hexdigest() == digest))\n    return pd.DataFrame(rows)\n\n\ndef mat(name: str) -> dict:\n    \"\"\"The variables of one .mat file of the deposit (MATLAB 5 format).\"\"\"\n    d = sio.loadmat(DRYAD_DIR / name)\n    return {k: v for k, v in d.items() if not k.startswith(\"__\")}\n\n\ndef readme(name: str) -> str:\n    return (DRYAD_DIR / name).read_text(errors=\"replace\")\n\n\n# --- behavior (figure1_panelsCD.mat, paper Figure 1) ---------------------------------------------\n\nBEHAVIOR_COLUMNS = [\"x\", \"y\", \"cue_in\", \"cue_chg\", \"during\", \"side\", \"monkey\"]\n\n\ndef behavior_raw() -> pd.DataFrame:\n    \"\"\"The 104 x 7 array with the readme's column names, and a session index.\n\n    The file has no session column. Its rows come in 8 groups (cue in x cue changed x phase) per\n    inactivation side, each group listing the sessions in the same order (monkey P first). The\n    session index is the row's position within its group; that the k-th row of every group is the\n    same session is an assumption, supported by the monkey column agreeing across all 8 groups and\n    by the balanced cue-in and cue-out trial counts within each phase (shown in the notebook).\n    \"\"\"\n    d = pd.DataFrame(mat(\"figure1_panelsCD.mat\")[\"data\"].astype(int), columns=BEHAVIOR_COLUMNS)\n    d[\"k\"] = d.groupby([\"cue_in\", \"cue_chg\", \"during\", \"side\"]).cumcount()\n    d[\"session\"] = d[\"k\"] + (d[\"side\"] == 2) * 9 + 1\n    return d\n\n\n# The readings of the behavioral labels (see the notebook's data check):\n# - \"as_labelled\": column 5 is 1 during inactivation, column 3 is 1 for the cue inside the deficit\n#   area, x counts releases (hits on cued changes, false alarms on foil changes), as the readme says.\n# - \"phase_swapped\": column 5 is 1 before inactivation, and x counts the correct responses (hits on\n#   cued changes, correct rejects on foil changes). Assumed, because the phase labelled \"before\" has\n#   more completed trials in 11 of 13 sessions, where the Methods (Neuronal recordings and\n#   inactivation, paragraph 2) give 6 to 8 blocks before and 8 to 14 during; and because x / y on\n#   foil changes is 0.7 to 1.0, which as a false-alarm rate is implausible.\n# - \"cue_swapped\": column 3 is 1 for the cue outside the deficit area, x counts correct responses.\nREADINGS = (\"as_labelled\", \"phase_swapped\", \"cue_swapped\")\n\n\ndef behavior_rates(reading: str) -> pd.DataFrame:\n    \"\"\"Per session and phase: hit rate and false-alarm rate, cue-contra and cue-ipsi to the inactivated\n    SC (Figure 1 legend: cue-contra is inside the deficit area), with the counts behind them.\n\n    Hit rate is hits / (hits + misses) on cued-change trials; false-alarm rate is false alarms /\n    (false alarms + correct rejects) on foil-change trials (claims file, fig1d and fig1e criteria;\n    Methods, Tasks and stimuli).\"\"\"\n    d = behavior_raw()\n    if reading not in READINGS:\n        raise ValueError(reading)\n    during = d[\"during\"] == 1 if reading != \"phase_swapped\" else d[\"during\"] == 0\n    contra = d[\"cue_in\"] == 1 if reading != \"cue_swapped\" else d[\"cue_in\"] == 0\n    x_is_release = reading == \"as_labelled\"\n    rows = []\n    for (s, ph, cc, chg), g in d.assign(ph=np.where(during, \"during\", \"before\"),\n                                        cue=np.where(contra, \"contra\", \"ipsi\")).groupby(\n            [\"session\", \"ph\", \"cue\", \"cue_chg\"]):\n        r = g.iloc[0]\n        if chg == 1:\n            measure, k = \"hit\", r.x                       # releases on cued changes are hits\n        else:\n            measure = \"fa\"\n            k = r.x if x_is_release else r.y - r.x       # false alarms\n        rows.append(dict(session=s, side=int(r.side), monkey=int(r.monkey), phase=ph, cue=cc,\n                         measure=measure, k=int(k), n=int(r.y)))\n    out = pd.DataFrame(rows)\n    out[\"rate\"] = out.k / out.n\n    return out\n\n\ndef chi2_2x2(k1, n1, k2, n2) -> tuple[float, float]:\n    \"\"\"Uncorrected chi-square proportions test of k1/n1 against k2/n2 (claims file, opening comment:\n    the paper's 0.6928 is the uncorrected statistic). A table with an empty column (both rates 0 or\n    both 1) has no difference to test and gives (0, 1).\"\"\"\n    t = np.array([[k1, n1 - k1], [k2, n2 - k2]], float)\n    if (t.sum(0) == 0).any():\n        return 0.0, 1.0\n    chi, p, _, _ = stats.chi2_contingency(t, correction=False)\n    return float(chi), float(p)\n\n\ndef per_session_tests(rates: pd.DataFrame, measure: str, cue: str) -> pd.DataFrame:\n    \"\"\"Before against during, per session, for one measure and cue side.\"\"\"\n    r = rates[(rates.measure == measure) & (rates.cue == cue)].pivot_table(\n        index=[\"session\", \"side\", \"monkey\"], columns=\"phase\", values=[\"k\", \"n\", \"rate\"])\n    out = []\n    for (s, side, monkey), v in r.iterrows():\n        chi, p = chi2_2x2(v[(\"k\", \"before\")], v[(\"n\", \"before\")], v[(\"k\", \"during\")], v[(\"n\", \"during\")])\n        out.append(dict(session=s, side=\"same\" if side == 1 else \"opposite\", monkey=\"P\" if monkey == 1 else \"R\",\n                        before=v[(\"rate\", \"before\")], during=v[(\"rate\", \"during\")],\n                        change=v[(\"rate\", \"during\")] - v[(\"rate\", \"before\")], chi2=chi, p=p))\n    return pd.DataFrame(out)\n\n\n# --- independent subpopulations (figure3_panel*.mat, paper Figure 4) ------------------------------\n\n# Panels A to D: neurons x epochs, +1 significant cue-contra, -1 significant cue-ipsi, 0 none. The\n# readme of every panel says \"recorded before same-side inactivation\"; the paper's Figure 4 legend\n# gives A before same-side, B during same-side, C before opposite-side, D during opposite-side.\nPREF_PANELS = {(\"same\", \"before\"): \"A\", (\"same\", \"during\"): \"B\",\n               (\"opposite\", \"before\"): \"C\", (\"opposite\", \"during\"): \"D\"}\n# Panels E to H: one row per neuron-epoch, ROC area and two flags. Rows are neuron-major (5 epochs per\n# neuron in order): rows 40 to 44 of E and F hold the five epoch ROC areas of the Figure 2A to 2D unit.\nROC_PANELS = {(\"same\", \"before\"): \"E\", (\"same\", \"during\"): \"F\",\n              (\"opposite\", \"before\"): \"G\", (\"opposite\", \"during\"): \"H\"}\n\n\ndef preferences(side: str, phase: str) -> np.ndarray:\n    return mat(f\"figure3_panel{PREF_PANELS[(side, phase)]}.mat\")[\"data\"].astype(int)\n\n\ndef roc_table(side: str, phase: str) -> pd.DataFrame:\n    x = mat(f\"figure3_panel{ROC_PANELS[(side, phase)]}.mat\")[\"data\"]\n    n = x.shape[0]\n    return pd.DataFrame(dict(neuron=np.arange(n) // 5, epoch=np.arange(n) % 5 + 1, roc=x[:, 0],\n                             flag_contra=x[:, 1].astype(bool), flag_ipsi=x[:, 2].astype(bool)))\n\n\ndef proportion_table(side: str) -> pd.DataFrame:\n    \"\"\"Counts of significant neurons per cue side, epoch and state: the 20 observations of the logistic\n    regression (Methods, Data analysis, paragraph 8).\"\"\"\n    rows = []\n    for state, phase in ((0, \"before\"), (1, \"during\")):\n        a = preferences(side, phase)\n        for e in range(5):\n            for cue, val in ((\"contra\", 1), (\"ipsi\", -1)):\n                k = int((a[:, e] == val).sum())\n                rows.append(dict(state=state, epoch=e + 1, cue=cue, k=k, n=a.shape[0], prop=k / a.shape[0]))\n    return pd.DataFrame(rows)\n\n\nLOGISTIC_FORMULAS = {\n    # (a) categorical epoch, cue-side, state and the cue-side by state interaction (claims file).\n    \"a\": 'prop ~ C(cue, Treatment(\"contra\")) + C(epoch) + state + C(cue, Treatment(\"contra\")):state',\n    # (b) numeric epoch with the full three-way factorial (claims file).\n    \"b\": 'prop ~ C(cue, Treatment(\"contra\")) * epoch * state',\n}\n\n\ndef logistic_fit(side: str, reading: str):\n    \"\"\"Binomial GLM (logit) of the proportion significant, weighted by the number of neurons; cue-contra\n    and before are the reference levels (claims file, fig4-logistic-same-side).\"\"\"\n    import statsmodels.api as sm\n    import statsmodels.formula.api as smf\n    df = proportion_table(side)\n    return smf.glm(LOGISTIC_FORMULAS[reading], df, family=sm.families.Binomial(), var_weights=df.n).fit()\n\n\ndef coef_table(fit) -> pd.DataFrame:\n    return pd.DataFrame({\"coef\": fit.params, \"tStat\": fit.tvalues, \"p\": fit.pvalues})\n\n\ndef bootstrap_mean_skew(x: np.ndarray, rng: np.random.Generator, n_boot: int = 10000) -> dict:\n    \"\"\"Mean and sample (moment, biased) skewness, MATLAB's default, with 95% percentile intervals from\n    10000 resamples with replacement (Methods, Data analysis, paragraph 9; claims file).\"\"\"\n    x = np.asarray(x, float)\n    idx = rng.integers(0, x.size, size=(n_boot, x.size))\n    xb = x[idx]\n    means = xb.mean(1)\n    skews = stats.skew(xb, axis=1, bias=True)\n    return dict(n=x.size, mean=x.mean(), mean_ci=np.percentile(means, [2.5, 97.5]),\n                skew=stats.skew(x, bias=True), skew_ci=np.percentile(skews, [2.5, 97.5]))\n\n\ndef overlap(ci1, ci2) -> bool:\n    return not (ci1[1] < ci2[0] or ci2[1] < ci1[0])\n\n\n# --- correlations (figure4_panel*.mat, paper Figure 5) ---------------------------------------------\n\n# Panel letters as in the paper's Figure 5 legend (A same-side before, B opposite-side before,\n# C same-side during, D opposite-side during); panel D has no readme.\nCORR_PANELS = {(\"same\", \"before\"): \"A\", (\"opposite\", \"before\"): \"B\",\n               (\"same\", \"during\"): \"C\", (\"opposite\", \"during\"): \"D\"}\n\n\ndef correlations(side: str, phase: str) -> np.ndarray:\n    return mat(f\"figure4_panel{CORR_PANELS[(side, phase)]}.mat\")[\"data\"][:, 0]\n\n\ndef _stable_nll(theta, x, n_grid=300):\n    \"\"\"Negative log-likelihood of a stable distribution (alpha, beta, c, mu), S0 parameterization. The\n    density is evaluated on a grid of standardized values and interpolated in log, a standard numerical\n    shortcut that cannot change the fit beyond the grid's precision.\"\"\"\n    from scipy.stats import levy_stable\n    a, b, c, mu = theta\n    if not (0.5 < a <= 2 and -1 <= b <= 1 and c > 0):\n        return 1e12\n    z = (x - mu) / c\n    g = np.linspace(min(z.min(), -1) - 0.1, max(z.max(), 1) + 0.1, n_grid)\n    levy_stable.parameterization = \"S0\"\n    lp = np.log(np.maximum(levy_stable.pdf(g, a, b), 1e-300))\n    return -(np.interp(z, g, lp) - np.log(c)).sum()\n\n\ndef stable_quantile_fit(x) -> np.ndarray:\n    \"\"\"McCulloch's quantile estimator (scipy's starting values for levy_stable): alpha, beta, c, mu.\n    Fast; used for the 10000 bootstrap and shuffle refits, where 10000 maximum-likelihood fits do\n    not fit the time limit (a deviation, stated in the record).\"\"\"\n    from scipy.stats import levy_stable\n    a, b, loc, c = levy_stable._fitstart(np.asarray(x, float))\n    return np.array([a, b, c, loc])\n\n\ndef stable_mle(x) -> np.ndarray:\n    \"\"\"Maximum-likelihood stable fit (Methods, Data analysis, paragraph 10, fit by maximum likelihood),\n    with one set of parameters for the pooled values (the deposit has no epoch or cue-side labels for\n    them): alpha, beta, c (width), mu.\"\"\"\n    x = np.asarray(x, float)\n    a0, b0, c0, _ = stable_quantile_fit(x)\n    r = minimize(_stable_nll, [min(a0, 1.99), np.clip(b0, -0.99, 0.99), c0, np.median(x)], args=(x,),\n                 method=\"Nelder-Mead\", options=dict(maxiter=400, xatol=1e-4, fatol=1e-3))\n    return r.x\n\n\n# --- classifier (figure5_panel*.mat, paper Figure 6) ------------------------------------------------\n\n# Per-session category rates (10 true classes x sessions x [correct, epoch error, cue-side error]).\n# The readmes give panels F, G, H for same-side before, during and difference, and L, M, N for\n# opposite-side; the files' shapes and the stored differences (H = L - F, N = M - G) show that G and L\n# are swapped: L holds same-side during (9 sessions) and G opposite-side before (4 sessions).\nCLASS_PANELS_AS_LABELLED = {(\"same\", \"before\"): \"F\", (\"same\", \"during\"): \"G\", (\"same\", \"diff\"): \"H\",\n                            (\"opposite\", \"before\"): \"L\", (\"opposite\", \"during\"): \"M\", (\"opposite\", \"diff\"): \"N\"}\nCLASS_PANELS = {(\"same\", \"before\"): \"F\", (\"same\", \"during\"): \"L\", (\"same\", \"diff\"): \"H\",\n                (\"opposite\", \"before\"): \"G\", (\"opposite\", \"during\"): \"M\", (\"opposite\", \"diff\"): \"N\"}\nCONFUSION_PANELS = {(\"same\", \"before\"): \"C\", (\"same\", \"during\"): \"D\", (\"same\", \"diff\"): \"E\",\n                    (\"opposite\", \"before\"): \"I\", (\"opposite\", \"during\"): \"J\", (\"opposite\", \"diff\"): \"K\"}\nCATEGORIES = [\"correct\", \"epoch_error\", \"cue_side_error\"]\n\n\ndef class_rates(side: str, phase: str) -> np.ndarray:\n    return mat(f\"figure5_panel{CLASS_PANELS[(side, phase)]}.mat\")[\"data\"]\n\n\ndef confusion(side: str, phase: str) -> np.ndarray:\n    return mat(f\"figure5_panel{CONFUSION_PANELS[(side, phase)]}.mat\")[\"data\"]\n\n\ndef class_frame(side: str) -> pd.DataFrame:\n    rows = []\n    for state, phase in ((0, \"before\"), (1, \"during\")):\n        x = class_rates(side, phase)\n        for cls in range(10):\n            for s in range(x.shape[1]):\n                for j, cat in enumerate(CATEGORIES):\n                    rows.append(dict(state=state, cls=cls + 1, session=s + 1, cat=cat, rate=x[cls, s, j]))\n    return pd.DataFrame(rows)\n\n\ndef class_logistic(side: str, ref: str = \"correct\", interaction: bool = True):\n    \"\"\"Logistic regression on rates with state, session, outcome category and true epoch index as\n    categorical predictors (Results, Changes in classifier performance, paragraph 4), and the state by\n    category interaction the Results read. The rates are fit as binomial proportions of one trial each,\n    as MATLAB's fitglm does for a proportion response with no binomial size; the paper does not give the\n    size, so this is an assumption, stated in the record.\"\"\"\n    import statsmodels.api as sm\n    import statsmodels.formula.api as smf\n    df = class_frame(side)\n    cat = f'C(cat, Treatment(\"{ref}\"))'\n    f = f\"rate ~ state + {cat} + C(session) + C(cls)\" + (f\" + state:{cat}\" if interaction else \"\")\n    return smf.glm(f, df, family=sm.families.Binomial()).fit()\n"
}
```

```
File created successfully at: entries/herman-2020/herman.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/herman-2020 && . $TMPDIR/sv/bin/activate && python -c "
import time, numpy as np, herman as h
x=h.correlations('same','before'); y=h.correlations('same','during')
t=time.time()
for i in range(50): h.stable_quantile_fit(x)
print('mcc per call', (time.time()-t)/50)
t=time.time(); r=h.bootstrap_mean_skew(h.roc_table('same','before').roc.values, np.random.default_rng(1)); print(r, time.time()-t)
t=time.time(); print(h.stable_mle(y), time.time()-t)
import resource; print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e3,'MB')
"
```

```
mcc per call 0.0013387489318847656
{'n': 980, 'mean': np.float64(0.5151293453334398), 'mean_ci': array([0.50981417, 0.52049768]), 'skew': np.float64(0.11887995604934892), 'skew_ci': array([-0.09966797,  0.32608652])} 0.6724722385406494
[1.7957211  0.95243765 0.05476671 0.00645406] 77.02287983894348
517.896 MB
```

**Agent calls Bash**

```bash
date -u; cd entries/herman-2020 && . $TMPDIR/sv/bin/activate && python -c "
import numpy as np, pandas as pd, herman as h
pd.set_option('display.width',200)
r=h.behavior_rates('phase_swapped')
for m,c in [('hit','contra'),('fa','contra'),('hit','ipsi'),('fa','ipsi')]:
    t=h.per_session_tests(r,m,c); print(m,c,'mean change',t.change.mean().round(4),'mean abs',t.change.abs().mean().round(4),'n up',(t.change>0).sum(),'sig',(t.p<0.01).sum(), 'sig up',((t.p<0.01)&(t.change>0)).sum(),'min chi sig', t.chi2[t.p<0.01].min().round(2))
print(t)
"
```

```
Exit code 1
Mon Dec 21 15:21:37 UTC 2026
/bin/bash: line 1: cd: entries/herman-2020: No such file or directory
```

**Agent calls Bash**

```bash
. $TMPDIR/sv/bin/activate && python -c "
import numpy as np, pandas as pd, herman as h
pd.set_option('display.width',200)
r=h.behavior_rates('phase_swapped')
for m,c in [('hit','contra'),('fa','contra'),('hit','ipsi'),('fa','ipsi')]:
    t=h.per_session_tests(r,m,c); print(m,c,'mean change',t.change.mean().round(4),'mean abs',t.change.abs().mean().round(4),'n up',(t.change>0).sum(),'sig',(t.p<0.01).sum(), 'sig up',((t.p<0.01)&(t.change>0)).sum(),'min chi sig', t.chi2[t.p<0.01].min().round(2))
print(t)
"
```

```
hit contra mean change -0.29 mean abs 0.29 n up 0 sig 12 sig up 0 min chi sig 7.15
fa contra mean change 0.0954 mean abs 0.0978 n up 11 sig 2 sig up 2 min chi sig 15.08
hit ipsi mean change 0.1205 mean abs 0.1224 n up 11 sig 5 sig up 5 min chi sig 8.17
fa ipsi mean change -0.0245 mean abs 0.0584 n up 2 sig 1 sig up 0 min chi sig 9.36
    session      side monkey    before    during    change      chi2         p
0         1      same      P  0.195652  0.027778 -0.167874  9.357607  0.002221
1         2      same      P  0.152174  0.140351 -0.011823  0.028599  0.865708
2         3      same      P  0.217391  0.202381 -0.015010  0.040697  0.840124
3         4      same      P  0.133333  0.344262  0.210929  6.069177  0.013756
4         5      same      P  0.100000  0.055556 -0.044444  1.046436  0.306329
5         6      same      R  0.043478  0.023810 -0.019669  0.257930  0.611546
6         7      same      R  0.039216  0.011364 -0.027852  1.186101  0.276117
7         8      same      R  0.000000  0.000000  0.000000  0.000000  1.000000
8         9      same      R  0.035088  0.000000 -0.035088  2.389416  0.122159
9        10  opposite      P  0.115385  0.065574 -0.049811  0.863420  0.352783
10       11  opposite      P  0.148936  0.044444 -0.104492  2.844077  0.091711
11       12  opposite      R  0.081081  0.018182 -0.062899  2.104266  0.146889
12       13  opposite      R  0.000000  0.009804  0.009804  0.483595  0.486799
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/make_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(s):\n    cells.append(nbf.v4.new_markdown_cell(s.strip()))\n\n\ndef code(s, tags=()):\n    c = nbf.v4.new_code_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = list(tags)\n    cells.append(c)\n\n\nmd(\"\"\"\n# Reproducing Herman, Arcizet and Krauzlis (2020) from Dryad doi:10.5061/dryad.xd2547dcx\n\n**Paper.** Herman JP, Arcizet F, Krauzlis RJ (2020). Attention-related modulation of caudate neurons\ndepends on superior colliculus activity. eLife 9, e53998. doi:10.7554/elife.53998.\n\n**Claims.** `claims/herman-2020.yaml`, written from the version of record (Europe PMC, PMC7544506,\nJATS full text with every figure legend and figure supplement legend; no PDF).\n\n**Dataset.** Dryad `DRYAD:xd2547dcx`, version id 79965 (`dryad:xd2547dcx/79965`). Why this version:\nthe paper cites the dataset by its DOI only, which always resolves to the latest version, and the\nDryad API lists one version, 79965 (published 2020-08-28), so it is both the newest and the one the\npaper was published with. The files were staged from Dryad before the run and checked against the\nSHA-256 digests of Dryad's public file list; the first code cell repeats that check and prints every\ndigest.\n\n**What the dataset holds.** Source data for the paper's figures, numbered as in the bioRxiv preprint\n(10.1101/843235v1, which the Dryad record cites for its methods): behavioral counts per session\n(paper Figure 1), the two example neurons' epoch ROC areas and mean counts (Figure 2), per-epoch\ncue-side significance and ROC areas of the independent subpopulations (deposit \"figure3\", paper\nFigure 4), pooled pairwise correlations (deposit \"figure4\", paper Figure 5), and classifier confusion\nmatrices and per-session outcome rates (deposit \"figure5\", paper Figure 6). There are no spike times,\ntrial tables, eye traces or unit identities, and nothing for the continuously isolated subpopulation\nof the paper's Figure 3 and its supplements.\n\n| claim | tested here |\n|---|---|\n| fig1d-cue-contra-hit-rate-falls | tested (behavior counts) |\n| fig1e-cue-contra-false-alarms-rise | tested |\n| fig1f-cue-ipsi-hit-rate-rises | tested |\n| fig1g-cue-ipsi-false-alarms-unchanged | tested |\n| methods-behavior-stable-within-phase | blocked: no counts per half phase |\n| methods-unit-counts | tested in part (independent counts only) |\n| fig2abcd-example-same-side | tested (deposited ROC areas and intervals) |\n| fig2efgh-example-opposite-side | tested (deposited ROC areas and intervals) |\n| fig3s1-no-epoch-dependence | tested in part (independent subpopulations only) |\n| fig3ab-same-side-redistribution | blocked: continuously isolated data not deposited |\n| fig3s2-opposite-side-preferences | blocked: continuously isolated data not deposited |\n| fig3cd-redistribution-not-shift | blocked: continuously isolated data not deposited |\n| fig4-independent-proportions | tested |\n| fig4-logistic-same-side | tested |\n| fig4-logistic-opposite-side | tested |\n| fig4i-same-side-skew-and-mean | tested (reading a) |\n| methods-opposite-side-mean-skew | tested (reading a) |\n| fig4s3-not-microsaccades | blocked: no eye data or trial-level spikes |\n| fig5-same-side-correlations-narrow | tested (pooled values, one fit per phase) |\n| fig5-opposite-side-correlations | tested (pooled values, one fit per phase) |\n| fig3s1gh-single-neuron-rates | blocked: no spikes |\n| fig3s1ip-population-rates-unchanged | blocked: no spikes |\n| fig6-same-side-classifier | tested on the deposited classifier outputs |\n| fig6-opposite-side-classifier | tested on the deposited classifier outputs |\n| methods-bdt-best-classifier | blocked: other classifiers' results not deposited |\n\"\"\")\n\ncode(\"\"\"\nimport zlib\nimport numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt\nimport herman as h\n\npd.set_option(\"display.width\", 200)\npd.set_option(\"display.max_columns\", 30)\npd.set_option(\"display.max_rows\", 200)\nnp.set_printoptions(linewidth=200, precision=4, suppress=True)\nKEY = \"herman-2020\"\n\n\ndef seed(claim):\n    return zlib.crc32(f\"{KEY}/{claim}\".encode())\n\n\nfiles = h.check_dryad_files()\nprint(files.to_string())\nprint(\"files listed:\", len(files), \" all staged copies match their SHA-256:\", bool(files.matches.all()))\n\"\"\")\n\nmd(\"\"\"\n## Data check\n\nEvery variable of every `.mat` file, with its shape and type, and every readme as deposited.\n\"\"\")\n\ncode(\"\"\"\nfor name in sorted(files.file):\n    if name.endswith(\".mat\"):\n        v = h.mat(name)\n        print(name, {k: (a.shape, str(a.dtype)) for k, a in v.items()})\nprint()\nfor name in sorted(files.file):\n    if name.endswith(\".txt\"):\n        print(\"=====\", name)\n        print(h.readme(name).strip())\nprint(\"\\\\n.mat files without a readme:\",\n      sorted(n for n in files.file if n.endswith(\".mat\")\n             and not any(t.startswith(n.rsplit(\".\", 1)[0]) and t.endswith(\"readme.txt\") for t in files.file)))\n\"\"\")\n\ncode(\"\"\"\n# Behavior (figure1_panelsCD.mat): counts by session, phase (as labelled) and condition.\nb = h.behavior_raw()\nprint(b.shape, \"rows; sessions per side:\", b.groupby(\"side\").session.nunique().to_dict())\nprint(\"monkey agrees within each session index across the 8 groups:\",\n      bool((b.groupby(\"session\").monkey.nunique() == 1).all()))\nprint(\"sessions per side and monkey:\", b.groupby([\"side\", \"monkey\"]).session.nunique().to_dict())\ntot = b.groupby([\"session\", \"during\", \"cue_in\"]).y.sum().unstack([\"during\", \"cue_in\"])\ntot.columns = [f\"during={d} cue_in={c}\" for d, c in tot.columns]\nprint(tot)\nprint(\"x <= y everywhere:\", bool((b.x <= b.y).all()), \" y range\", b.y.min(), \"-\", b.y.max())\n\n# Independent subpopulations (deposit figure3, paper Figure 4).\nfor (side, phase), p in h.PREF_PANELS.items():\n    a = h.preferences(side, phase)\n    print(f\"panel {p} ({side} {phase}): {a.shape[0]} neurons x {a.shape[1]} epochs; values\",\n          dict(zip(*np.unique(a, return_counts=True))))\nfor (side, phase), p in h.ROC_PANELS.items():\n    t = h.roc_table(side, phase)\n    print(f\"panel {p} ({side} {phase}): {len(t)} rows = {t.neuron.nunique()} neurons x 5; ROC range \"\n          f\"{t.roc.min():.3f} to {t.roc.max():.3f}; flags col2 {t.flag_contra.sum()}, col3 {t.flag_ipsi.sum()}\")\n\n# The ROC rows are neuron-major: the Figure 2 example unit's five epoch ROC areas are rows 40-44.\nex = h.mat(\"figure2_panelsABCD.mat\")[\"rocArea\"]\nfor j, (phase, p) in enumerate(((\"before\", \"E\"), (\"during\", \"F\"))):\n    t = h.roc_table(\"same\", phase)\n    print(f\"figure2 panel {'CD'[j]} ROC areas == figure3 panel {p} rows 40-44:\",\n          np.allclose(t.roc.values[40:45], ex[:, j]), \"epochs\", t.epoch.values[40:45].tolist())\n# Significance flags agree with the sign of the ROC area and with the counts of panels A to D.\nfor side in (\"same\", \"opposite\"):\n    for phase in (\"before\", \"during\"):\n        t, a = h.roc_table(side, phase), h.preferences(side, phase)\n        print(side, phase, \"flag col2 all ROC > 0.5:\", bool((t.roc[t.flag_contra] > 0.5).all()),\n              \"| col2 count == +1 count of A-D:\", int(t.flag_contra.sum()) == int((a == 1).sum()),\n              \"| per-neuron +1 counts match as multisets:\",\n              bool((np.sort(t.flag_contra.values.reshape(-1, 5).sum(1)) == np.sort((a == 1).sum(1))).all()))\n\n# Correlations (deposit figure4, paper Figure 5).\nfor (side, phase), p in h.CORR_PANELS.items():\n    x = h.correlations(side, phase)\n    print(f\"panel {p} ({side} {phase}): {x.size} values, NaN {np.isnan(x).sum()}, range {x.min():.3f} to {x.max():.3f}\")\n\n# Classifier (deposit figure5, paper Figure 6).\nfor (side, phase), p in h.CLASS_PANELS_AS_LABELLED.items():\n    print(f\"panel {p} (readme: {side} {phase}): shape {h.mat(f'figure5_panel{p}.mat')['data'].shape}\")\nfor (side, phase), p in h.CONFUSION_PANELS.items():\n    m = h.confusion(side, phase)\n    print(f\"panel {p} ({side} {phase}): column sums {m.sum(0).round(6).min()} to {m.sum(0).round(6).max()}\")\nfor (side, phase) in ((\"same\", \"before\"), (\"same\", \"during\"), (\"opposite\", \"before\"), (\"opposite\", \"during\")):\n    x = h.class_rates(side, phase)\n    print(side, phase, x.shape, \"categories sum to 1 per class and session:\", bool(np.allclose(x.sum(2), 1)),\n          \"range\", x.min().round(3), x.max().round(3))\n\"\"\", tags=[\"sanity\"])\n\nmd(\"\"\"\nThe checks above, stated:\n\n- All 53 files of version 79965 are staged and match Dryad's SHA-256 digests.\n- Behavior: 104 rows, 9 same-side and 4 opposite-side sessions (5 P and 4 R; 2 P and 2 R), as the\n  paper says. The file has no session column; the session index is the row's place within each\n  condition group, and the monkey column agrees across all eight groups for every index, which is\n  consistent with (not proof of) that reading.\n- Independent subpopulations: 196 + 85 = 281 neurons before inactivation, the paper's count of\n  putative MSNs, and 191 + 72 = 263 during, the paper's count of neurons recorded through both\n  phases. The ROC rows are neuron-major (the Figure 2 example unit is rows 40 to 44 of panels E and\n  F, epochs 1 to 5), which gives each ROC area its epoch. The first flag column agrees with the\n  cue-contra counts of panels A to D.\n- There is no time series apart from the Figure 2 mean counts, so the clock of the data streams\n  cannot be checked against trial events; no session could be checked this way.\n- The problems found are shown in the `finding-` cells below.\n\"\"\")\n\ncode(\"\"\"\n# The behavior labels, read as the readme gives them, contradict the paper and the Methods.\nr = h.behavior_rates(\"as_labelled\")\nt = h.per_session_tests(r, \"hit\", \"contra\")\nprint(\"As labelled: cue-contra hit rate before -> during, per session\")\nprint(t[[\"session\", \"side\", \"before\", \"during\", \"chi2\"]].round(3).to_string(index=False))\nprint(\"sessions where cue-contra hit rate rises:\", int((t.change > 0).sum()), \"of 13\")\nfa = r[(r.measure == \"fa\")]\nprint(\"as labelled, 'false-alarm' rate (x/y on foil changes): median\", round(fa.rate.median(), 3),\n      \"range\", round(fa.rate.min(), 3), \"-\", round(fa.rate.max(), 3))\nn = b.groupby([\"session\", \"during\"]).y.sum().unstack()\nprint(\"completed trials per phase (during column as labelled):\")\nprint(n.rename(columns={0: \"labelled before\", 1: \"labelled during\"}).T)\nprint(\"sessions with more trials in the phase labelled 'before':\", int((n[0] > n[1]).sum()), \"of 13\",\n      \"(Methods: 6-8 blocks before, 8-14 blocks during)\")\n\"\"\", tags=[\"finding-behavior-labels\"])\n\ncode(\"\"\"\n# Panels E-H: the cue-ipsi flag column is a copy of the cue-contra column.\nfor (side, phase), p in h.ROC_PANELS.items():\n    t, a = h.roc_table(side, phase), h.preferences(side, phase)\n    print(f\"panel {p}: col3 identical to col2: {bool((t.flag_contra == t.flag_ipsi).all())}; \"\n          f\"col3 count {int(t.flag_ipsi.sum())}, cue-ipsi count in panel {'ABCD'['EFGH'.index(p)]}: {int((a == -1).sum())}; \"\n          f\"col3-flagged rows with ROC < 0.5: {int((t.flag_ipsi & (t.roc < 0.5)).sum())}\")\n\"\"\", tags=[\"finding-ipsi-flags\"])\n\ncode(\"\"\"\n# Readmes of figure3 panels B, C, D describe panel A's population; figure4 panel D has no readme.\nfor p in \"ABCD\":\n    line = [l for l in h.readme(f\"figure3_panel{p}_readme.txt\").splitlines() if \"Rows correspond\" in l][0]\n    print(p, h.preferences(*[k for k, v in h.PREF_PANELS.items() if v == p][0]).shape, \"|\", line.strip())\nprint(\"figure4_panelD_readme.txt listed:\", \"figure4_panelD_readme.txt\" in set(files.file))\n\"\"\", tags=[\"finding-readmes\"])\n\ncode(\"\"\"\n# figure5 panels G and L are swapped: shapes, and the stored differences H and N.\nF, G, H, Lp, M, N = (h.mat(f\"figure5_panel{p}.mat\")[\"data\"] for p in \"FGHLMN\")\nprint(\"readme of G and of L: 10 x 9 x 3 (same-side has 9 sessions, opposite-side 4)\")\nprint(\"shapes: F\", F.shape, \"G\", G.shape, \"L\", Lp.shape, \"M\", M.shape)\nprint(\"max |H - (L - F)| =\", np.abs(H - (Lp - F)).max(), \"  max |N - (M - G)| =\", np.abs(N - (M - G)).max())\n\"\"\", tags=[\"finding-classifier-panels\"])\n\ncode(\"\"\"\n# Correlations: the number of values against the paper's pair counts, with no pair, epoch or cue labels.\npaper_pairs = {(\"same\", \"before\"): 4280, (\"opposite\", \"before\"): 2302, (\"same\", \"during\"): 4042, (\"opposite\", \"during\"): 1468}\nfor k, n_paper in paper_pairs.items():\n    n = h.correlations(*k).size\n    print(k, \"values\", n, \" paper pairs\", n_paper, \" values / pairs\", round(n / n_paper, 3), \" values / 10\", n / 10)\n\"\"\", tags=[\"finding-correlation-counts\"])\n\ncode(\"\"\"\n# What the deposit holds against the paper's figures and analyses.\nheld = sorted({f.split(\"_\")[0] for f in files.file})\nprint(\"deposit figure files:\", held)\nprint(\"paper Figure 3 (continuously isolated subpopulation), Figure 3 supplements 1-4, Figure 4 supplements\")\nprint(\"1-3 (per monkey, microsaccades), Figure 5 and 6 supplements, Figure 1 supplements: no files.\")\nprint(\"no file holds spike times, trial tables, eye position, unit identities or per-half-phase behavior.\")\n\"\"\", tags=[\"finding-missing-data\"])\n\n# ---------------- claims ----------------\n\nmd(\"\"\"\n## fig1d-cue-contra-hit-rate-falls\n\n> When the cue was inside the inactivation-deficit area (cue-contra to the inactivated SC), hit rate\n> fell during SC inactivation, significantly in every one of the 13 sessions by a chi-square\n> proportions test (all chi-square above 9.5, p below 0.01).\n\nCriterion: reproduced when the hit rate falls with p < 0.01 in at least 12 of 13 sessions. The\nbehavior labels are read three ways (helper, `READINGS`); \"phase_swapped\" is the assumed reading\n(see the finding above); all three are shown.\n\"\"\")\n\ncode(\"\"\"\nbeh = {rd: h.behavior_rates(rd) for rd in h.READINGS}\n\n\ndef summarize(measure, cue):\n    out = []\n    for rd in h.READINGS:\n        t = h.per_session_tests(beh[rd], measure, cue)\n        sig = t.p < 0.01\n        out.append(dict(reading=rd, n_up=int((t.change > 0).sum()), n_down=int((t.change < 0).sum()),\n                        sig_up=int((sig & (t.change > 0)).sum()), sig_down=int((sig & (t.change < 0)).sum()),\n                        mean_change=t.change.mean(), mean_abs_change=t.change.abs().mean(),\n                        min_chi2_all=t.chi2.min(), min_chi2_sig=t.chi2[sig].min() if sig.any() else np.nan))\n    return pd.DataFrame(out)\n\n\nt = h.per_session_tests(beh[\"phase_swapped\"], \"hit\", \"contra\")\nprint(t.round(4).to_string(index=False))\nprint(summarize(\"hit\", \"contra\").round(4).to_string(index=False))\nprint(\"by side (phase_swapped): significant falls\",\n      t[(t.p < 0.01) & (t.change < 0)].groupby(\"side\").size().to_dict(), \" of\", t.groupby(\"side\").size().to_dict())\n\"\"\", tags=[\"claim:fig1d-cue-contra-hit-rate-falls\"])\n\nmd(\"\"\"\n**Result: reproduced, under the assumed reading of the labels.** With the phase labels swapped, the\ncue-contra hit rate falls in 13 of 13 sessions and significantly (p < 0.01) in 12, which meets the\ncriterion of at least 12; the one session without a significant fall (session 10, opposite-side,\nmonkey P) has chi-square 4.1, and the smallest chi-square among the 12 is 7.15, not above 9.5 as the\npaper prints. Read as labelled, the hit rate rises in all 13 sessions; with the cue labels swapped,\nit falls significantly in only 5.\n\"\"\")\n\nmd(\"\"\"\n## fig1e-cue-contra-false-alarms-rise\n\n> With the cue inside the deficit area, false-alarm rate rose during SC inactivation.\n\nCriterion: false-alarm rate higher during than before in more than half of the 13 sessions, and the\nmean change across sessions positive.\n\"\"\")\n\ncode(\"\"\"\nt = h.per_session_tests(beh[\"phase_swapped\"], \"fa\", \"contra\")\nprint(t.round(4).to_string(index=False))\nprint(summarize(\"fa\", \"contra\").round(4).to_string(index=False))\n\"\"\", tags=[\"claim:fig1e-cue-contra-false-alarms-rise\"])\n\nmd(\"\"\"\n**Result: reproduced, under the assumed reading of the labels.** The cue-contra false-alarm rate is\nhigher during inactivation in 11 of 13 sessions, mean change +0.095; 2 rises are significant at\np < 0.01 and no session falls significantly. As labelled, the rate read off the file falls in 11 of\n13 sessions.\n\"\"\")\n\nmd(\"\"\"\n## fig1f-cue-ipsi-hit-rate-rises\n\n> With the cue outside the deficit area (cue-ipsi), hit rate rose during SC inactivation,\n> significantly in 5 of 13 sessions (all chi-square above 7.1, p below 0.01).\n\nCriterion: exactly 5 significant rises (p < 0.01) and a positive mean change.\n\"\"\")\n\ncode(\"\"\"\nt = h.per_session_tests(beh[\"phase_swapped\"], \"hit\", \"ipsi\")\nprint(t.round(4).to_string(index=False))\nprint(summarize(\"hit\", \"ipsi\").round(4).to_string(index=False))\n\"\"\", tags=[\"claim:fig1f-cue-ipsi-hit-rate-rises\"])\n\nmd(\"\"\"\n**Result: reproduced, under the assumed reading of the labels.** 5 of 13 sessions show a\nsignificant rise in cue-ipsi hit rate, the smallest of their chi-squares is 8.17 (above the paper's\n7.1), and the mean change is +0.12. Read as labelled, 5 sessions show a significant fall instead.\n\"\"\")\n\nmd(\"\"\"\n## fig1g-cue-ipsi-false-alarms-unchanged\n\n> With the cue outside the deficit area, false-alarm rate showed little change during SC inactivation.\n\nCriterion: fewer than half of the sessions show a significant change (p < 0.01), and the mean\nabsolute change is smaller than that of the cue-contra false-alarm rate.\n\"\"\")\n\ncode(\"\"\"\nt = h.per_session_tests(beh[\"phase_swapped\"], \"fa\", \"ipsi\")\nprint(t.round(4).to_string(index=False))\ns_ipsi, s_contra = summarize(\"fa\", \"ipsi\"), summarize(\"fa\", \"contra\")\nprint(s_ipsi.round(4).to_string(index=False))\nprint(\"mean absolute change, cue-ipsi against cue-contra, per reading:\")\nprint(pd.DataFrame(dict(reading=s_ipsi.reading, ipsi=s_ipsi.mean_abs_change, contra=s_contra.mean_abs_change,\n                        n_sig_ipsi=s_ipsi.sig_up + s_ipsi.sig_down)).round(4).to_string(index=False))\n\"\"\", tags=[\"claim:fig1g-cue-ipsi-false-alarms-unchanged\"])\n\nmd(\"\"\"\n**Result: reproduced, under the assumed reading of the labels.** One of 13 sessions shows a\nsignificant change in cue-ipsi false-alarm rate (a fall), the mean change is -0.025, and the mean\nabsolute change (0.058) is smaller than the cue-contra one (0.098).\n\"\"\")\n\nmd(\"\"\"\n## methods-unit-counts\n\n> Of 483 clearly isolated waveforms, 281 met the putative MSN criteria (171 from monkey P, 110 from\n> monkey R); 263 were recorded through both phases, and 194 of them were classed as continuously\n> isolated (141 in same-side sessions, 53 in opposite-side sessions).\n\nCriterion: counted from the units the dataset provides, by session type. The deposit gives\nindependent-subpopulation rows only, with no unit identity, monkey or continuous-isolation label.\n\"\"\")\n\ncode(\"\"\"\nn = {k: h.preferences(*k).shape[0] for k in h.PREF_PANELS}\nprint(n)\nprint(\"MSNs before (same + opposite):\", n[(\"same\", \"before\")] + n[(\"opposite\", \"before\")], \" paper 281\")\nprint(\"neurons during (same + opposite):\", n[(\"same\", \"during\")] + n[(\"opposite\", \"during\")], \" paper 263 recorded through both phases\")\nprint(\"continuously isolated neurons (paper 141 same-side, 53 opposite-side): no label in the deposit\")\n\"\"\", tags=[\"claim:methods-unit-counts\"])\n\nmd(\"\"\"\n**Result: partially reproduced.** The deposit holds 281 neurons before inactivation (196 same-side,\n85 opposite-side), the paper's count of MSNs, and 263 during, its count of neurons recorded through\nboth phases. The continuously isolated counts (141 and 53) and the split by monkey cannot be\ncounted, as no file labels them.\n\"\"\")\n\nmd(\"\"\"\n## fig2abcd-example-same-side\n\n> An example continuously isolated neuron had significant cue-contra preferences in epochs 1 to 4\n> before same-side SC inactivation; during inactivation it had no significant preference in epochs\n> 1 to 4 and a significant cue-ipsi preference in epoch 5.\n\nThe ROC areas cannot be recomputed (no spike counts per trial); the test reads the deposited ROC\nareas and 95% intervals (`rocArea`, `rocAreaCI`, the paper's own intervals, \"bootstrapped\" in the\nreadme) and applies the significance rule (interval excludes 0.5). Criterion: all nine stated\nepoch results match; partially reproduced at 7 or 8.\n\"\"\")\n\ncode(\"\"\"\ndef epoch_table(fname, stated):\n    d = h.mat(fname)\n    rows = []\n    for j, ph in enumerate((\"before\", \"during\")):\n        for e in range(5):\n            lo, hi = d[\"rocAreaCI\"][e, :, j]\n            got = \"contra\" if lo > 0.5 else \"ipsi\" if hi < 0.5 else \"none\"\n            rows.append(dict(phase=ph, epoch=e + 1, roc=d[\"rocArea\"][e, j], ci_low=lo, ci_high=hi, significance=got,\n                             stated=stated.get((ph, e + 1), \"not stated\")))\n    t = pd.DataFrame(rows)\n    t[\"matches\"] = np.where(t.stated == \"not stated\", \"\", np.where(t.significance == t.stated, \"yes\", \"NO\"))\n    return t\n\n\nstated = {(\"before\", e): \"contra\" for e in (1, 2, 3, 4)}\nstated.update({(\"during\", e): \"none\" for e in (1, 2, 3, 4)})\nstated[(\"during\", 5)] = \"ipsi\"\nt = epoch_table(\"figure2_panelsABCD.mat\", stated)\nprint(t.round(4).to_string(index=False))\nprint(\"stated results matched:\", int((t.matches == \"yes\").sum()), \"of\", int((t.matches != \"\").sum()))\n\"\"\", tags=[\"claim:fig2abcd-example-same-side\"])\n\nmd(\"\"\"\n**Result: partially reproduced.** 8 of the 9 stated epoch results match. During inactivation,\nepoch 2 has ROC area 0.450 with interval [0.397, 0.498], which excludes 0.5 by 0.002, so it is a\nsignificant cue-ipsi preference where the paper states none. Epoch 5 before (not stated) is not\nsignificant.\n\"\"\")\n\nmd(\"\"\"\n## fig2efgh-example-opposite-side\n\n> Another example neuron had significant cue-ipsi preferences across epochs before opposite-side SC\n> inactivation; during inactivation its cue-ipsi preferences weakened and remained significant in\n> epochs 2, 3 and 5.\n\nCriterion: all five epochs before significantly cue-ipsi, and during exactly epochs 2, 3 and 5, with\nthe across-epoch ROC area closer to 0.5 than before; partially reproduced when the before pattern\nholds and two of the three during epochs are significant. The across-epoch ROC area is not in the\ndeposit.\n\"\"\")\n\ncode(\"\"\"\nstated = {(\"before\", e): \"ipsi\" for e in range(1, 6)}\nstated.update({(\"during\", e): (\"ipsi\" if e in (2, 3, 5) else \"none\") for e in range(1, 6)})\nt = epoch_table(\"figure2_panelsEFGH.mat\", stated)\nprint(t.round(4).to_string(index=False))\nprint(\"before: all five significantly cue-ipsi:\", bool((t[t.phase == \"before\"].significance == \"ipsi\").all()))\nprint(\"during: significant epochs\", t[(t.phase == \"during\") & (t.significance != \"none\")].epoch.tolist(), \" stated [2, 3, 5]\")\nprint(\"mean of epoch ROC areas (not the paper's across-epoch value): before\",\n      round(t[t.phase == \"before\"].roc.mean(), 4), \" during\", round(t[t.phase == \"during\"].roc.mean(), 4))\nprint(\"across-epoch ROC area in the deposit:\", \"rocArea has\", h.mat(\"figure2_panelsEFGH.mat\")[\"rocArea\"].shape[0], \"rows (epochs only)\")\n\"\"\", tags=[\"claim:fig2efgh-example-opposite-side\"])\n\nmd(\"\"\"\n**Result: partially reproduced.** All five epochs before are significantly cue-ipsi, and during\ninactivation epochs 2 and 5 are significant, but epoch 3 is not: its interval is [0.421, 0.5003],\nwhich includes 0.5 by 0.0003. The across-epoch ROC area is not deposited; the mean of the epoch ROC\nareas moves from 0.380 to 0.459, toward 0.5.\n\"\"\")\n\nmd(\"\"\"\n## fig3s1-no-epoch-dependence\n\n> Neither the prevalence (proportion of neurons with a significant preference, tested in both\n> subpopulations) nor the strength (mean ROC area of continuously isolated neurons) of cue-side\n> preferences varied significantly with task-epoch.\n\nCriterion: a claim of absence on the paper's tests: the two-way ANOVA of per-neuron per-epoch ROC\nareas of continuously isolated neurons, and the logistic regression on prevalence in all four data\nsets. Only the independent subpopulations are in the deposit, so the logistic regression is run on\nthose two (both readings of the model); the ANOVA on the continuously isolated neurons cannot be\nrun. As a variant that is not the paper's test, the same ANOVA is run on the independent\nsubpopulations' ROC areas.\n\"\"\")\n\ncode(\"\"\"\nimport statsmodels.api as sm\nimport statsmodels.formula.api as smf\n\nrows = []\nfor side in (\"same\", \"opposite\"):\n    for rd in (\"a\", \"b\"):\n        ct = h.coef_table(h.logistic_fit(side, rd))\n        for term, v in ct.iterrows():\n            if \"epoch\" in term:\n                rows.append(dict(side=side, reading=rd, term=term, tStat=v.tStat, p=v.p))\nep = pd.DataFrame(rows)\nprint(\"Logistic regression, epoch terms (independent subpopulations):\")\nprint(ep.round(4).to_string(index=False))\nprint(\"smallest p of an epoch term or epoch by state interaction:\",\n      ep.groupby(\"reading\").p.min().round(4).to_dict())\n\nprint(\"\\\\nVariant, not the paper's test: two-way ANOVA (epoch x state) of independent-subpopulation ROC areas\")\nfor side in (\"same\", \"opposite\"):\n    d = pd.concat([h.roc_table(side, ph).assign(state=ph) for ph in (\"before\", \"during\")])\n    m = smf.ols(\"roc ~ C(epoch) * C(state)\", d).fit()\n    an = sm.stats.anova_lm(m, typ=2)\n    print(side, \"n =\", len(d), \" error d.o.f.\", int(m.df_resid))\n    print(an.round(4))\n\"\"\", tags=[\"claim:fig3s1-no-epoch-dependence\"])\n\nmd(\"\"\"\n**Result: partially reproduced.** In the independent subpopulations, no epoch term and no epoch by\nstate interaction of the logistic regression has p < 0.05 under either reading (smallest p 0.16\nunder reading a, 0.18 under reading b, the reading whose epoch tStats equal the paper's: 0.3151 and\n-1.3342). The paper's tests on the continuously isolated neurons (the ANOVA of ROC areas and the\nlogistic regression) cannot be run, as those neurons are not identified in the deposit. The variant\nANOVA on independent-subpopulation ROC areas finds no epoch effect either (p 0.81 same-side, 0.20\nopposite-side).\n\"\"\")\n\nmd(\"\"\"\n## fig4-independent-proportions\n\n> In the independent subpopulations, same-side SC inactivation cut significant cue-contra preferences\n> from 25% to 10% and raised cue-ipsi preferences from 15% to 25%; opposite-side inactivation raised\n> cue-contra from 13% to 18% and lowered cue-ipsi from 17% to 13% (percentages over neuron-epochs).\n\nThe significance of each neuron-epoch is the deposited one (panels A to D), which is the paper's\nown; the two interval readings of the claims file concern recomputing it from spikes, which the\ndeposit does not allow. Criterion: all eight percentages within tolerance.\n\"\"\")\n\ncode(\"\"\"\nexpected = {(\"same\", \"before\", \"contra\"): (25, 2.5), (\"same\", \"during\", \"contra\"): (10, 1),\n            (\"same\", \"before\", \"ipsi\"): (15, 1.5), (\"same\", \"during\", \"ipsi\"): (25, 2.5),\n            (\"opposite\", \"before\", \"contra\"): (13, 1.3), (\"opposite\", \"during\", \"contra\"): (18, 1.8),\n            (\"opposite\", \"before\", \"ipsi\"): (17, 1.7), (\"opposite\", \"during\", \"ipsi\"): (13, 1.3)}\nrows = []\nfor (side, phase, cue), (v, tol) in expected.items():\n    a = h.preferences(side, phase)\n    k = int((a == (1 if cue == \"contra\" else -1)).sum())\n    pct = 100 * k / a.size\n    rows.append(dict(side=side, phase=phase, cue=cue, k=k, neuron_epochs=a.size, percent=pct, expected=v,\n                     tolerance=tol, within=abs(pct - v) <= tol))\nprop = pd.DataFrame(rows)\nprint(prop.round(2).to_string(index=False))\nprint(\"within tolerance:\", int(prop.within.sum()), \"of 8\")\nprint(\"\\\\nPer-neuron variant (neurons with at least one significant epoch of that side):\")\nfor side in (\"same\", \"opposite\"):\n    for phase in (\"before\", \"during\"):\n        a = h.preferences(side, phase)\n        print(side, phase, \"contra\", round(100 * (a == 1).any(1).mean(), 1), \"% ipsi\", round(100 * (a == -1).any(1).mean(), 1), \"%\")\nprint(\"\\\\nChi-square of neuron-epoch proportions, same-side, before against during (the 'all trials' \"\n      \"statistics of Figure 4 supplement 3: 73.7152 and 24.2135):\")\nfor cue, val in ((\"contra\", 1), (\"ipsi\", -1)):\n    A, B = h.preferences(\"same\", \"before\"), h.preferences(\"same\", \"during\")\n    print(cue, np.round(h.chi2_2x2((A == val).sum(), A.size, (B == val).sum(), B.size), 4))\n\"\"\", tags=[\"claim:fig4-independent-proportions\"])\n\nmd(\"\"\"\n**Result: reproduced.** All eight percentages are within tolerance: same-side cue-contra 24.5% to\n9.7%, cue-ipsi 15.1% to 24.7%; opposite-side cue-contra 12.7% to 17.5%, cue-ipsi 16.7% to 12.5%. The\nchi-square of the same-side cue-contra proportions is 73.87 (the supplement prints 73.7152); for\ncue-ipsi it is 28.08 (printed 24.2135).\n\"\"\")\n\nmd(\"\"\"\n## fig4-logistic-same-side\n\n> Logistic regression on the proportions of independent-subpopulation neurons with significant\n> preferences confirmed that same-side inactivation significantly reduced the cue-contra proportion\n> and increased the cue-ipsi proportion, with no effect of task-epoch.\n\nCriterion: binomial logistic regression of number significant out of neurons recorded, 20\nobservations, 12 error d.o.f., cue-contra and before as reference levels; readings (a) categorical\nepoch and (b) numeric epoch with the full factorial. Reproduced when, under one reading, the state\nterm is negative with p < 0.01, the cue-side by state interaction positive with p < 0.01, and no\nepoch term has p < 0.05.\n\"\"\")\n\ncode(\"\"\"\nfor rd in (\"a\", \"b\"):\n    f = h.logistic_fit(\"same\", rd)\n    print(f\"reading ({rd}): {h.LOGISTIC_FORMULAS[rd]}   residual d.o.f. {int(f.df_resid)}; \"\n          f\"chi-square vs constant {f.null_deviance - f.deviance:.2f}\")\n    print(h.coef_table(f).round(4).to_string())\n    print()\n\"\"\", tags=[\"claim:fig4-logistic-same-side\"])\n\nmd(\"\"\"\n**Result: reproduced.** Under reading (b) the state term is -0.998 (tStat -3.2336, p = 0.0012), the\ncue-side by state interaction +1.756 (tStat 4.2445, p = 2.2e-05), and the epoch terms have p 0.71 to\n0.91 (epoch tStat 0.3151); these are the paper's printed statistics to four decimals, and the\nchi-square against a constant model is 109.46 (paper 109). Reading (a) gives the same conclusion\n(state tStat -8.34, interaction 9.73, epoch terms p 0.18 to 0.64).\n\"\"\")\n\nmd(\"\"\"\n## fig4-logistic-opposite-side\n\n> In opposite-side sessions the same logistic regression found no significant effect of inactivation\n> on the proportion preferring either cue side, and no effect of task-epoch.\n\nCriterion: a claim of absence on the model of fig4-logistic-same-side, under both readings.\nReproduced when neither the state term, the cue-side by state interaction, nor an epoch term has\np < 0.05.\n\"\"\")\n\ncode(\"\"\"\nfor rd in (\"a\", \"b\"):\n    f = h.logistic_fit(\"opposite\", rd)\n    ct = h.coef_table(f)\n    print(f\"reading ({rd}): residual d.o.f. {int(f.df_resid)}; chi-square vs constant {f.null_deviance - f.deviance:.2f}\")\n    print(ct.round(4).to_string())\n    tested = ct[[(\"state\" in i) or (\"epoch\" in i) for i in ct.index]]\n    print(\"terms with p < 0.05:\", tested.index[tested.p < 0.05].tolist())\n    print()\n\"\"\", tags=[\"claim:fig4-logistic-opposite-side\"])\n\nmd(\"\"\"\n**Result: reproduced.** Under reading (b), whose statistics equal the paper's (state tStat 0.5689,\np = 0.57; interaction -1.1691, p = 0.24; epoch -1.3342, p = 0.18; chi-square against constant 9.24),\nno state, interaction or epoch term has p < 0.05. Under reading (a) the cue-side by state\ninteraction has p = 0.013 (tStat -2.49), so the absence holds only under the reading that matches\nthe paper's printed model.\n\"\"\")\n\nmd(\"\"\"\n## fig4i-same-side-skew-and-mean\n\n> Same-side SC inactivation changed the skewness of the independent-subpopulation ROC area\n> distribution from positive (0.12) to negative (-0.29) and lowered its mean from 0.515 to 0.478,\n> both significant by bootstrap.\n\nCriterion: mean and sample skewness with 95% intervals from 10000 resamples with replacement,\nsignificant when the intervals do not overlap; readings (a) per-neuron per-epoch ROC areas pooled\nover epochs and (b) one across-epoch ROC area per neuron. Only reading (a) can be run: the\nacross-epoch ROC areas are not deposited. The result under the claim's seed decides; four more seeds\nshow its dependence on the draws.\n\"\"\")\n\ncode(\"\"\"\ndef mean_skew_claim(claim, side, expected):\n    base = seed(claim)\n    rows = []\n    for off in (0, 1000, 2000, 3000, 4000):\n        res = {ph: h.bootstrap_mean_skew(h.roc_table(side, ph).roc.values, np.random.default_rng(base + off + i))\n               for i, ph in enumerate((\"before\", \"during\"))}\n        rows.append(dict(seed_offset=off,\n                         mean_before=res[\"before\"][\"mean\"], mean_before_ci=res[\"before\"][\"mean_ci\"].round(4),\n                         mean_during=res[\"during\"][\"mean\"], mean_during_ci=res[\"during\"][\"mean_ci\"].round(4),\n                         skew_before=res[\"before\"][\"skew\"], skew_before_ci=res[\"before\"][\"skew_ci\"].round(3),\n                         skew_during=res[\"during\"][\"skew\"], skew_during_ci=res[\"during\"][\"skew_ci\"].round(3),\n                         means_overlap=h.overlap(res[\"before\"][\"mean_ci\"], res[\"during\"][\"mean_ci\"]),\n                         skews_overlap=h.overlap(res[\"before\"][\"skew_ci\"], res[\"during\"][\"skew_ci\"])))\n    t = pd.DataFrame(rows)\n    print(t.round(4).to_string(index=False))\n    v = t.iloc[0]\n    got = [v.skew_before, v.skew_during, v.mean_before, v.mean_during]\n    for (name, e, tol), g in zip(expected, got):\n        print(f\"{name}: {g:.4f} expected {e} +/- {tol}: within {abs(g - e) <= tol}\")\n    return t\n\n\nt = mean_skew_claim(\"fig4i-same-side-skew-and-mean\", \"same\",\n                    [(\"skewness before\", 0.12, 0.17), (\"skewness during\", -0.29, 0.18),\n                     (\"mean before\", 0.515, 0.006), (\"mean during\", 0.478, 0.004)])\n\"\"\", tags=[\"claim:fig4i-same-side-skew-and-mean\"])\n\nmd(\"\"\"\n**Result: reproduced, under reading (a).** Skewness 0.119 before and -0.291 during, mean 0.515 and\n0.478, all within tolerance; the mean intervals ([0.510, 0.520] and [0.474, 0.483]) do not overlap,\nand neither do the skewness intervals under the claim's seed, as under the four other seeds.\n\"\"\")\n\nmd(\"\"\"\n## methods-opposite-side-mean-skew\n\n> Opposite-side SC inactivation caused a small but significant rise in mean ROC area (0.494 to 0.506)\n> and a non-significant change in skewness (-0.12 to 0.12).\n\nCriterion: as fig4i, on opposite-side data; reproduced when, under one reading, the means are within\ntolerance with non-overlapping intervals and the skewness intervals overlap.\n\"\"\")\n\ncode(\"\"\"\nt = mean_skew_claim(\"methods-opposite-side-mean-skew\", \"opposite\",\n                    [(\"skewness before\", -0.12, 0.96), (\"skewness during\", 0.12, 0.32),\n                     (\"mean before\", 0.494, 0.006), (\"mean during\", 0.506, 0.006)])\n\"\"\", tags=[\"claim:methods-opposite-side-mean-skew\"])\n\nmd(\"\"\"\n**Result: not reproduced, under reading (a).** Both means are within tolerance (0.496 and 0.506),\nbut their intervals overlap under the claim's seed and under all four other seeds (shown above), so\nthe rise is not significant by the paper's rule. The skewness intervals overlap, as the claim says.\n\"\"\")\n\nmd(\"\"\"\n## fig5-same-side-correlations-narrow\n\n> Same-side SC inactivation narrowed the distribution of pairwise spike-count correlations among CDh\n> neurons; the width parameter of the fitted stable distribution fell from 0.071 to 0.057, with fewer\n> positively and negatively correlated pairs.\n\nThe deposited correlations are pooled, with no epoch, cue-side or pair labels, so the paper's joint\nfit with categorical predictors cannot be made; one stable distribution is fit by maximum likelihood\nto each phase's pooled values (equivalent to the paper's model with the state factor only). The\nbootstrap test is run under both readings of the claims file, (a) shuffling before/during labels and\nrefitting, (b) resampling each phase with replacement and comparing 95% intervals, each with 10000\nrefits by McCulloch's quantile estimator (helper, `stable_quantile_fit`), as 10000 maximum-likelihood\nfits do not fit the time limit. Criterion: reproduced when c during is below c before with p < 0.01\nand both values within tolerance; partially reproduced when the narrowing is significant but a value\nis outside tolerance.\n\"\"\")\n\ncode(\"\"\"\nimport time\n\n\ndef width_tests(claim, side, n_boot=10000):\n    xb, xd = h.correlations(side, \"before\"), h.correlations(side, \"during\")\n    t0 = time.time()\n    fits = {ph: h.stable_mle(x) for ph, x in ((\"before\", xb), (\"during\", xd))}\n    print(f\"maximum-likelihood fits ({time.time() - t0:.0f} s):\")\n    for ph, f in fits.items():\n        print(f\"  {ph}: alpha {f[0]:.4f} beta {f[1]:.4f} c {f[2]:.4f} mu {f[3]:.4f}\")\n    q = {ph: h.stable_quantile_fit(x) for ph, x in ((\"before\", xb), (\"during\", xd))}\n    print(\"quantile-estimator c: before %.4f during %.4f\" % (q[\"before\"][2], q[\"during\"][2]))\n    pooled = np.concatenate([xb, xd])\n    d_obs = q[\"during\"][2] - q[\"before\"][2]\n    rows = []\n    base = seed(claim)\n    for off in (0, 1000, 2000, 3000, 4000):\n        rng_b, rng_p = np.random.default_rng(base + off), np.random.default_rng(base + off + 1)\n        cb = np.array([h.stable_quantile_fit(xb[rng_b.integers(0, xb.size, xb.size)])[2] for _ in range(n_boot)])\n        cd = np.array([h.stable_quantile_fit(xd[rng_b.integers(0, xd.size, xd.size)])[2] for _ in range(n_boot)])\n        perm = np.empty(n_boot)\n        for i in range(n_boot):\n            p = rng_p.permutation(pooled)\n            perm[i] = h.stable_quantile_fit(p[xb.size:])[2] - h.stable_quantile_fit(p[:xb.size])[2]\n        ci_b, ci_d = np.percentile(cb, [2.5, 97.5]), np.percentile(cd, [2.5, 97.5])\n        rows.append(dict(seed_offset=off, c_before_ci=ci_b.round(4), c_during_ci=ci_d.round(4),\n                         intervals_overlap=h.overlap(ci_b, ci_d),\n                         p_bootstrap_diff=min(1.0, 2 * min(((cd - cb) >= 0).mean(), ((cd - cb) <= 0).mean())),\n                         p_shuffle=(np.sum(np.abs(perm) >= abs(d_obs)) + 1) / (n_boot + 1)))\n    t = pd.DataFrame(rows)\n    print(\"difference in quantile-estimator c (during - before): %.4f\" % d_obs)\n    print(t.to_string(index=False))\n    print(f\"{time.time() - t0:.0f} s in all\")\n    return fits, t\n\n\nfits5, t5 = width_tests(\"fig5-same-side-correlations-narrow\", \"same\")\nprint(\"c before %.4f (expected 0.071 +/- 0.001), c during %.4f (expected 0.057 +/- 0.001)\" % (fits5[\"before\"][2], fits5[\"during\"][2]))\nprint(\"pair counts: values before %d, during %d; /10 (each pair once, if every pair has all 10 conditions) %.0f, %.0f; expected 4280 and 4042\"\n      % (h.correlations(\"same\", \"before\").size, h.correlations(\"same\", \"during\").size,\n         h.correlations(\"same\", \"before\").size / 10, h.correlations(\"same\", \"during\").size / 10))\nedges = np.linspace(-0.6, 0.9, 51)\nhb = np.histogram(h.correlations(\"same\", \"before\"), edges, density=True)[0]\nhd = np.histogram(h.correlations(\"same\", \"during\"), edges, density=True)[0]\nmid = (edges[:-1] + edges[1:]) / 2\nprint(\"density difference (during - before): |r| > 0.2: %.3f, |r| < 0.05: %.3f (summed density x bin width)\"\n      % (((hd - hb) * np.diff(edges))[np.abs(mid) > 0.2].sum(), ((hd - hb) * np.diff(edges))[np.abs(mid) < 0.05].sum()))\nfig, ax = plt.subplots(figsize=(5, 3))\nax.step(mid, hd - hb, where=\"mid\")\nax.axhline(0, color=\"k\", lw=0.5)\nax.set_xlabel(\"spike-count correlation\")\nax.set_ylabel(\"density, during - before\")\nax.set_title(\"same-side (all values within the axis)\")\nplt.show()\n\"\"\", tags=[\"claim:fig5-same-side-correlations-narrow\"])\n\nmd(\"\"\"\n**Result: partially reproduced.** The fitted width falls from 0.0675 to 0.0548, and the fall is\nsignificant under both test readings and all five seeds (the shuffle p is at its floor of 1/10001;\nthe bootstrap intervals do not overlap). Both widths are outside the paper's narrow tolerance\n(0.071 and 0.057, plus or minus 0.001). The density of correlations above 0.2 in absolute value\nfalls and that below 0.05 rises. The number of values (21700 and 20210) matches neither pair-count\nreading of 4280 and 4042.\n\"\"\")\n\nmd(\"\"\"\n## fig5-opposite-side-correlations\n\n> Opposite-side SC inactivation did not change the width of the correlation distribution (0.062\n> against 0.061, p = 0.88) but significantly raised its skewness from 0.76 to 1.88.\n\nCriterion: the width change not significant by the paper's bootstrap test at p < 0.05, and, under one\nskewness reading, (a) sample skewness of the pooled values with 95% bootstrap intervals, or (b) the\nfitted stable beta, skewness rises with non-overlapping intervals.\n\"\"\")\n\ncode(\"\"\"\nfits6, t6 = width_tests(\"fig5-opposite-side-correlations\", \"opposite\")\nprint(\"c before %.4f, c during %.4f (paper 0.062 and 0.061)\" % (fits6[\"before\"][2], fits6[\"during\"][2]))\nprint(\"beta (skewness reading b): before %.4f, during %.4f\" % (fits6[\"before\"][1], fits6[\"during\"][1]))\nrows = []\nbase = seed(\"fig5-opposite-side-correlations\") + 2\nfor off in (0, 1000, 2000, 3000, 4000):\n    res = {ph: h.bootstrap_mean_skew(h.correlations(\"opposite\", ph), np.random.default_rng(base + off + i))\n           for i, ph in enumerate((\"before\", \"during\"))}\n    rows.append(dict(seed_offset=off, skew_before=res[\"before\"][\"skew\"], ci_before=res[\"before\"][\"skew_ci\"].round(3),\n                     skew_during=res[\"during\"][\"skew\"], ci_during=res[\"during\"][\"skew_ci\"].round(3),\n                     overlap=h.overlap(res[\"before\"][\"skew_ci\"], res[\"during\"][\"skew_ci\"])))\nsk = pd.DataFrame(rows)\nprint(\"skewness reading (a), sample skewness (expected 0.76 +/- 0.21 and 1.88 +/- 0.21):\")\nprint(sk.round(4).to_string(index=False))\nprint(\"values before %d, during %d (expected pairs 2302 and 1468; values / 10: %.0f and %.0f)\"\n      % (h.correlations(\"opposite\", \"before\").size, h.correlations(\"opposite\", \"during\").size,\n         h.correlations(\"opposite\", \"before\").size / 10, h.correlations(\"opposite\", \"during\").size / 10))\n\"\"\", tags=[\"claim:fig5-opposite-side-correlations\"])\n\nmd(\"\"\"\n**Result: see the summary.** Filled in from the numbers above.\n\"\"\")\n\nmd(\"\"\"\n## fig6-same-side-classifier\n\n> A boosted decision-tree classifier decoded cue side and task-epoch from CDh population activity\n> correctly about 70% of the time before same-side SC inactivation and about 47% during; correct\n> rates fell by 26% for cue-contra and 21% for cue-ipsi, cue-side errors rose by 16% and epoch\n> errors by 9%; by logistic regression the fall was significant and cue-side errors rose\n> significantly more than epoch errors.\n\nThe classifier cannot be trained here (no spike counts are deposited); the test uses the deposited\nclassifier outputs: per-session category rates (deposit figure5 panels F and L, the latter holding\nsame-side during; see the finding) and the aggregated confusion matrices (C, D). Readings of the\naggregate: (a) mean over sessions and true classes of the per-session rates, (b) the aggregated\nconfusion matrix's mean diagonal. Criterion: before and during rates within tolerance under one\nreading and the state effect negative with p < 0.02.\n\"\"\")\n\ncode(\"\"\"\ndef classifier_summary(side):\n    B, D = h.class_rates(side, \"before\"), h.class_rates(side, \"during\")\n    Cb, Cd = h.confusion(side, \"before\"), h.confusion(side, \"during\")\n    out = dict(before_a=100 * B[:, :, 0].mean(), during_a=100 * D[:, :, 0].mean(),\n               before_b=100 * np.diag(Cb).mean(), during_b=100 * np.diag(Cd).mean(),\n               fall_contra=100 * (B[:5, :, 0] - D[:5, :, 0]).mean(), fall_ipsi=100 * (B[5:, :, 0] - D[5:, :, 0]).mean(),\n               rise_cue_side_err=100 * (D[:, :, 2] - B[:, :, 2]).mean(), rise_epoch_err=100 * (D[:, :, 1] - B[:, :, 1]).mean(),\n               precue_contra_before=100 * Cb[0, 0], sessions=B.shape[1])\n    print({k: round(v, 2) for k, v in out.items()})\n    print(\"per-session correct rate before:\", (100 * B[:, :, 0].mean(0)).round(1))\n    print(\"per-session correct rate during:\", (100 * D[:, :, 0].mean(0)).round(1))\n    print(\"stored difference panel equals during - before:\",\n          bool(np.allclose(h.class_rates(side, \"diff\"), D - B)))\n    return out\n\n\ndef classifier_logistic(side):\n    rows = []\n    for ref in (\"correct\", \"epoch_error\"):\n        for inter in (True, False):\n            f = h.class_logistic(side, ref, inter)\n            ct = h.coef_table(f)\n            for term, v in ct.iterrows():\n                if \"state\" in term:\n                    rows.append(dict(reference=ref, interaction=inter, term=term, tStat=v.tStat, p=v.p, dof=int(f.df_resid)))\n    print(pd.DataFrame(rows).round(4).to_string(index=False))\n\n\ns6 = classifier_summary(\"same\")\nclassifier_logistic(\"same\")\n\"\"\", tags=[\"claim:fig6-same-side-classifier\"])\n\nmd(\"\"\"\n**Result: reproduced, on the deposited classifier outputs.** The aggregate correct rate is 69.8%\nbefore and 46.4% during (reading a; 69.1% and 46.3% under reading b), within tolerance. Correct rates\nfall by 25.8 points for cue-contra and 20.8 for cue-ipsi; cue-side errors rise by 14.7 and epoch\nerrors by 8.7, and the pre-cue cue-contra rate before is 80.8%, all within tolerance. The state\neffect on correct rates is negative (tStat -3.14, p = 0.0017; paper -2.3893). Cue-side errors rise\nmore than epoch errors, but their difference in the regression (tStat 0.52, p = 0.60, with epoch\nerrors as reference) is not significant, where the paper reports tStat 2.2681.\n\"\"\")\n\nmd(\"\"\"\n## fig6-opposite-side-classifier\n\n> Opposite-side SC inactivation had essentially no effect on classification; the aggregate correct\n> rate was 71% before and 72% during, with no significant effect of inactivation and no significant\n> interactions.\n\nDeposit panels G (opposite-side before; see the finding) and M. Criterion: no state term or\ninteraction significant at p < 0.05 and both rates within tolerance under one reading.\n\"\"\")\n\ncode(\"\"\"\ns6o = classifier_summary(\"opposite\")\nclassifier_logistic(\"opposite\")\n\"\"\", tags=[\"claim:fig6-opposite-side-classifier\"])\n\nmd(\"\"\"\n**Result: reproduced, on the deposited classifier outputs.** The aggregate correct rate is 71.2%\nbefore and 72.1% during (reading a; 70.7% and 69.2% under reading b), within tolerance, and no state\nterm or state by category interaction has p < 0.05 (smallest p 0.91).\n\"\"\")\n\nmd(\"\"\"\n## Summary\n\n| claim | outcome |\n|---|---|\n| fig1d-cue-contra-hit-rate-falls | reproduced (assumed label reading) |\n| fig1e-cue-contra-false-alarms-rise | reproduced (assumed label reading) |\n| fig1f-cue-ipsi-hit-rate-rises | reproduced (assumed label reading) |\n| fig1g-cue-ipsi-false-alarms-unchanged | reproduced (assumed label reading) |\n| methods-behavior-stable-within-phase | blocked, data_missing |\n| methods-unit-counts | partially reproduced |\n| fig2abcd-example-same-side | partially reproduced |\n| fig2efgh-example-opposite-side | partially reproduced |\n| fig3s1-no-epoch-dependence | partially reproduced |\n| fig3ab-same-side-redistribution | blocked, data_missing |\n| fig3s2-opposite-side-preferences | blocked, data_missing |\n| fig3cd-redistribution-not-shift | blocked, data_missing |\n| fig4-independent-proportions | reproduced |\n| fig4-logistic-same-side | reproduced |\n| fig4-logistic-opposite-side | reproduced |\n| fig4i-same-side-skew-and-mean | reproduced |\n| methods-opposite-side-mean-skew | not reproduced |\n| fig4s3-not-microsaccades | blocked, data_missing |\n| fig5-same-side-correlations-narrow | partially reproduced |\n| fig5-opposite-side-correlations | see below |\n| fig3s1gh-single-neuron-rates | blocked, data_missing |\n| fig3s1ip-population-rates-unchanged | blocked, data_missing |\n| fig6-same-side-classifier | reproduced |\n| fig6-opposite-side-classifier | reproduced |\n| methods-bdt-best-classifier | blocked, data_missing |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\n**How the analysis differs from the paper's.** The deposit holds figure source data, not recordings,\nso every neuronal claim is tested on the paper's own intermediate results (significance flags, ROC\nareas, correlation values, classifier outputs), not recomputed from spikes. The behavior labels are\nread with the phase labels swapped (an assumption). The stable fits use one distribution per phase\nin place of the paper's joint categorical model, and the bootstrap and shuffle refits use a quantile\nestimator in place of maximum likelihood.\n\n**What was found about the dataset.** The behavior file's phase labels, read as documented, reverse\nthe paper's behavioral findings, and it has no session column; the cue-ipsi flag column of the four\nROC files is a copy of the cue-contra column; two classifier panels (G and L) are swapped; three\nreadmes of the deposit's figure3 describe the wrong population and figure4 panel D has none; the\nnumber of correlation values does not match the paper's pair counts; and the paper's Figure 3, all\nfigure supplements, and all trial-level data (spikes, eye position, trial tables) are not deposited.\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/herman-2020/reproduce_herman_2020.ipynb\")\nprint(\"ok\", len(cells))\n"
}
```

```
File created successfully at: /tmp/claude-1001/make_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/sv/bin/activate && uv pip install -q nbformat nbclient ipykernel matplotlib 2>&1|tail -1; python -c "
import time,numpy as np, herman as h
xb=h.correlations('same','before'); rng=np.random.default_rng(0)
t=time.time()
for i in range(200): h.stable_quantile_fit(xb[rng.integers(0,xb.size,xb.size)])
print('per boot', (time.time()-t)/200)
pooled=np.concatenate([xb,h.correlations('same','during')])
t=time.time()
for i in range(100): p=rng.permutation(pooled); h.stable_quantile_fit(p[xb.size:]); h.stable_quantile_fit(p[:xb.size])
print('per perm', (time.time()-t)/100)
"
```

```
Mon Dec 21 15:24:23 UTC 2026
per boot 0.0014922356605529786
per perm 0.003130762577056885
```

**Agent calls Bash**

```bash
. $TMPDIR/sv/bin/activate && python $TMPDIR/make_nb.py && time python -c "
import nbformat
from nbclient import NotebookClient
nb=nbformat.read('reproduce_herman_2020.ipynb',4)
NotebookClient(nb,timeout=3000,kernel_name='python3',resources={'metadata':{'path':'.'}}).execute()
nbformat.write(nb,'$TMPDIR/out.ipynb')
" 2>&1 | tail -5
```

```
ok 64
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

real	13m47.744s
user	13m42.529s
sys	0m4.046s
```

**Agent calls Bash**

```bash
. $TMPDIR/sv/bin/activate && python -c "
import nbformat
nb=nbformat.read('$TMPDIR/out.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type!='code' or i<3: continue
    print('#### cell',i,c.metadata.get('tags'))
    for o in c.outputs:
        if 'text' in o: print(o['text'][:6000])
        elif 'data' in o and 'text/plain' in o['data']: print(o['data']['text/plain'][:3000])
"
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/b95l4klh9.txt

Preview (first 2KB):
#### cell 3 None
figure1_panelsCD.mat {'data': ((104, 7), 'uint8')}
figure2_panelsABCD.mat {'countData_stim': ((40, 5), 'float64'), 'countData_change': ((20, 5), 'float64'), 'rocArea': ((5, 2), 'float64'), 'rocAreaCI': ((5, 2, 2), 'float64')}
figure2_panelsEFGH.mat {'countData_stim': ((40, 5), 'float64'), 'countData_change': ((20, 5), 'float64'), 'rocArea': ((5, 2), 'float64'), 'rocAreaCI': ((5, 2, 2), 'float64')}
figure3_panelA.mat {'data': ((196, 5), 'int16')}
figure3_panelB.mat {'data': ((191, 5), 'int16')}
figure3_panelC.mat {'data': ((85, 5), 'int16')}
figure3_panelD.mat {'data': ((72, 5), 'int16')}
figure3_panelE.mat {'binEdges': ((1, 21), 'float64'), 'data': ((980, 3), 'float64')}
figure3_panelF.mat {'binEdges': ((1, 21), 'float64'), 'data': ((955, 3), 'float64')}
figure3_panelG.mat {'binEdges': ((1, 21), 'float64'), 'data': ((425, 3), 'float64')}
figure3_panelH.mat {'binEdges': ((1, 21), 'float64'), 'data': ((360, 3), 'float64')}
figure4_panelA.mat {'binEdges': ((1, 51), 'float64'), 'data': ((21700, 1), 'float64')}
figure4_panelB.mat {'binEdges': ((1, 51), 'float64'), 'data': ((11580, 1), 'float64')}
figure4_panelC.mat {'binEdges': ((1, 51), 'float64'), 'data': ((20210, 1), 'float64')}
figure4_panelD.mat {'binEdges': ((1, 51), 'float64'), 'data': ((7510, 1), 'float64')}
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/#### cell 4 /,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/b95l4klh9.txt | grep -v "^%" | head -400
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: sed -n '/#### cell 4 /,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/b95l4klh9.txt
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6d9e411-7156-4144-b039-c089f4a8b56e/tool-results/b95l4klh9.txt",
 "offset": 150
}
```

```
150	same before (10, 9, 3) categories sum to 1 per class and session: True range 0.0 0.994
151	same during (10, 9, 3) categories sum to 1 per class and session: True range 0.0 0.832
152	opposite before (10, 4, 3) categories sum to 1 per class and session: True range 0.0 0.936
153	opposite during (10, 4, 3) categories sum to 1 per class and session: True range 0.0 0.966
154	
155	#### cell 6 ['finding-behavior-labels']
156	As labelled: cue-contra hit rate before -> during, per session
157	 session     side  before  during   chi2
158	       1     same   0.258   0.538 17.885
159	       2     same   0.480   0.697  9.921
160	       3     same   0.392   0.602  9.559
161	       4     same   0.293   0.539 14.903
162	       5     same   0.262   0.624 34.169
163	       6     same   0.149   0.570 38.231
164	       7     same   0.315   0.692 41.388
165	       8     same   0.413   0.743 28.213
166	       9     same   0.439   0.703 17.811
167	      10 opposite   0.556   0.684  4.080
168	      11 opposite   0.554   0.736  7.146
169	      12 opposite   0.115   0.635 68.905
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && python - <<'EOF'
s=open('make_nb.py').read()
rep=[
('lo, hi = d["rocAreaCI"][e, :, j]','lo, hi = d["rocAreaCI"][e, j, :]  # [epoch, panel, bound]: see finding-figure2-ci'),
('''    for ref in ("correct", "epoch_error"):
        for inter in (True, False):
            f = h.class_logistic(side, ref, inter)''','''    for ref in ("correct", "epoch_error"):
        for inter in (True,):
            f = h.class_logistic(side, ref, inter)'''),
("print(pd.DataFrame(rows).round(4).to_string(index=False))\n\n\ns6 =","print(pd.DataFrame(rows).to_string(index=False, float_format=lambda v: f'{v:.4g}'))\n\n\ns6 ="),
('''    print(h.coef_table(f).round(4).to_string())
    print()
""", tags=["claim:fig4-logistic-same-side"])''','''    print(h.coef_table(f).to_string(float_format=lambda v: f"{v:.5g}"))
    print()
""", tags=["claim:fig4-logistic-same-side"])'''),
('''    print(ct.round(4).to_string())
    tested''','''    print(ct.to_string(float_format=lambda v: f"{v:.5g}"))
    tested'''),
("skew_before_ci=res[\"before\"][\"skew_ci\"].round(3)","skew_before_ci=res[\"before\"][\"skew_ci\"].round(4)"),
("skew_during_ci=res[\"during\"][\"skew_ci\"].round(3)","skew_during_ci=res[\"during\"][\"skew_ci\"].round(4)"),
]
for a,b in rep:
    assert a in s, a[:60]
    s=s.replace(a,b)
open('make_nb.py','w').write(s)
EOF
```

```
Mon Dec 21 15:39:02 UTC 2026
Shell cwd was reset to
```

**Agent**

Now add the Figure 2 interval finding cell and update the conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
s=open('make_nb.py').read()
rep=[
# new finding cell after finding-readmes
('''""", tags=["finding-readmes"])
''','''""", tags=["finding-readmes"])

code("""
# figure2 rocAreaCI: the readme gives [epoch, bound, panel]; the values are [epoch, panel, bound].
for f in ("figure2_panelsABCD.mat", "figure2_panelsEFGH.mat"):
    d = h.mat(f)
    ci, roc = d["rocAreaCI"], d["rocArea"]
    readme_lo, readme_hi = ci[:, 0, :], ci[:, 1, :]
    lo, hi = ci[:, :, 0], ci[:, :, 1]
    print(f, "| readme reading: lower > upper in", int((readme_lo > readme_hi).sum()), "of 10; ROC inside", int(((roc >= readme_lo) & (roc <= readme_hi)).sum()), "of 10",
          "| [epoch, panel, bound]: lower > upper in", int((lo > hi).sum()), "of 10; ROC inside", int(((roc >= lo) & (roc <= hi)).sum()), "of 10")
""", tags=["finding-figure2-ci"])
'''),
('''**Result: reproduced, under the assumed reading of the labels.** The cue-contra false-alarm rate is
higher during inactivation in 11 of 13 sessions, mean change +0.095; 2 rises are significant at
p < 0.01 and no session falls significantly. As labelled, the rate read off the file falls in 11 of
13 sessions.''','''**Result: reproduced, under the assumed reading of the labels.** The cue-contra false-alarm rate is
higher during inactivation in 11 of 13 sessions, mean change +0.095; 2 rises are significant at
p < 0.01 and no session falls significantly. Read as labelled (x as false alarms, phases as
labelled) the changes are the same, as the two readings swap both the phase and the response, but
the "false-alarm" rates are then 0.48 to 1.0 (finding-behavior-labels).'''),
('''**Result: partially reproduced.** 8 of the 9 stated epoch results match. During inactivation,
epoch 2 has ROC area 0.450 with interval [0.397, 0.498], which excludes 0.5 by 0.002, so it is a
significant cue-ipsi preference where the paper states none. Epoch 5 before (not stated) is not
significant.''','''**Result: partially reproduced.** 8 of the 9 stated epoch results match. During inactivation,
epoch 2 has ROC area 0.450 with interval [0.397, 0.498], which excludes 0.5 by 0.002, so it is a
significant cue-ipsi preference where the paper states none. Epoch 5 before (not stated) is not
significant ([0.486, 0.611]).'''),
('''**Result: partially reproduced.** In the independent subpopulations, no epoch term and no epoch by
state interaction of the logistic regression has p < 0.05 under either reading (smallest p 0.16
under reading a, 0.18 under reading b, the reading whose epoch tStats equal the paper's: 0.3151 and
-1.3342). The paper's tests on the continuously isolated neurons (the ANOVA of ROC areas and the
logistic regression) cannot be run, as those neurons are not identified in the deposit. The variant
ANOVA on independent-subpopulation ROC areas finds no epoch effect either (p 0.81 same-side, 0.20
opposite-side).''','''**Result: partially reproduced.** In the independent subpopulations, no epoch term and no epoch by
state interaction of the logistic regression has p < 0.05 under either reading (smallest p 0.158
under reading a, 0.182 under reading b, the reading whose epoch tStats equal the paper's: 0.3151 and
-1.3342). The paper's tests on the continuously isolated neurons (the ANOVA of ROC areas and the
logistic regression) cannot be run, as those neurons are not identified in the deposit. The variant
ANOVA on independent-subpopulation ROC areas finds no epoch effect either (epoch p 0.99 same-side,
0.51 opposite-side; epoch by state p 0.80 and 0.56).'''),
('''the cue-side by state interaction +1.756 (tStat 4.2445, p = 2.2e-05)''','''the cue-side by state interaction +1.756 (tStat 4.2445, p = 2.2e-05)'''),
('''**Result: reproduced, under reading (a).** Skewness 0.119 before and -0.291 during, mean 0.515 and
0.478, all within tolerance; the mean intervals ([0.510, 0.520] and [0.474, 0.483]) do not overlap,
and neither do the skewness intervals under the claim's seed, as under the four other seeds.''','''**Result: not reproduced, under reading (a), the only one the deposit allows.** All four values are
within tolerance (skewness 0.119 before and -0.290 during, mean 0.515 and 0.478) and the mean
intervals ([0.510, 0.521] and [0.474, 0.483]) do not overlap, but the skewness intervals overlap
under the claim's seed and under all four other seeds (before lower bound -0.091 to -0.098, during
upper bound -0.084 to -0.091), so the skewness change is not significant by the paper's rule, and
the criterion's partial outcome also needs both differences significant. The paper's skewness
intervals are narrower ([-0.05, 0.29] and [-0.47, -0.11]) than these ([-0.09, 0.33] and
[-0.50, -0.09]).'''),
('''**Result: not reproduced, under reading (a).** Both means are within tolerance (0.496 and 0.506),
but their intervals overlap under the claim's seed and under all four other seeds (shown above), so
the rise is not significant by the paper's rule. The skewness intervals overlap, as the claim says.''','''**Result: not reproduced, under reading (a), the only one the deposit allows.** Both means are
within tolerance (0.496 and 0.506), but their intervals ([0.490, 0.502] and [0.500, 0.512]) overlap
under the claim's seed and under all four other seeds, so the rise is not significant by the
paper's rule. The skewness values are within tolerance (-0.170 and 0.119) and their intervals
overlap, as the claim says.'''),
('''**Result: see the summary.** Filled in from the numbers above.''','''**Result: reproduced.** The width does not change significantly: the maximum-likelihood widths are
0.0599 and 0.0591, the bootstrap intervals overlap and p is 0.074 to 0.081 (bootstrap difference)
and 0.128 to 0.143 (shuffle) over the five seeds. Under skewness reading (a) the sample skewness
rises from 0.824 [0.657, 0.994] to 1.934 [1.725, 2.129], both within tolerance, with intervals that
do not overlap under any seed. The fitted beta (reading b) moves only from 0.869 to 0.901. The
number of values (11580 and 7510) matches neither pair-count reading of 2302 and 1468.'''),
('''effect on correct rates is negative (tStat -3.14, p = 0.0017; paper -2.3893). Cue-side errors rise
more than epoch errors, but their difference in the regression (tStat 0.52, p = 0.60, with epoch
errors as reference) is not significant, where the paper reports tStat 2.2681.''','''effect on correct rates is negative (tStat -3.138, p = 0.0017; paper -2.3893). Cue-side errors rise
more than epoch errors, but their difference in the regression (tStat 0.5247, p = 0.60, with epoch
errors as reference) is not significant, where the paper reports tStat 2.2681.'''),
('''term or state by category interaction has p < 0.05 (smallest p 0.91).''','''term or state by category interaction has p < 0.05 (smallest p 0.908).'''),
('''| fig4i-same-side-skew-and-mean | reproduced |
| methods-opposite-side-mean-skew | not reproduced |''','''| fig4i-same-side-skew-and-mean | not reproduced |
| methods-opposite-side-mean-skew | not reproduced |'''),
('''| fig5-opposite-side-correlations | see below |''','''| fig5-opposite-side-correlations | reproduced |'''),
('''readmes of the deposit's figure3 describe the wrong population and figure4 panel D has none; the''','''readmes of the deposit's figure3 describe the wrong population, figure4 panel D has none, and the
figure2 readme gives the wrong dimension order for the intervals; the'''),
]
for a,b in rep:
    assert a in s, a[:70]
    s=s.replace(a,b)
open('make_nb.py','w').write(s)
EOF
grep -n "interaction +1.756" $TMPDIR/make_nb.py
```

```
Traceback (most recent call last):
  File "<stdin>", line 84, in <module>
AssertionError: the cue-side by state interaction +1.756 (tStat 4.2445, p = 2.2e-05)
583:cue-side by state interaction +1.756 (tStat 4.2445, p = 2.2e-05), and the epoch terms have p 0.71 to
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import re
src=open('/dev/stdin').read() if False else None
EOF
python - <<'EOF'
import os
p=os.environ.get('TMPDIR','/tmp/claude-1001')+'/fix.py'
EOF
echo skip
```

```
skip
Shell cwd was reset to
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/fix1.py",
 "content": "s = open('/tmp/claude-1001/make_nb.py').read()\nrep = [\n('''\"\"\", tags=[\"finding-readmes\"])\n''', '''\"\"\", tags=[\"finding-readmes\"])\n\ncode(\"\"\"\n# figure2 rocAreaCI: the readme gives [epoch, bound, panel]; the values are [epoch, panel, bound].\nfor f in (\"figure2_panelsABCD.mat\", \"figure2_panelsEFGH.mat\"):\n    d = h.mat(f)\n    ci, roc = d[\"rocAreaCI\"], d[\"rocArea\"]\n    readme_lo, readme_hi = ci[:, 0, :], ci[:, 1, :]\n    lo, hi = ci[:, :, 0], ci[:, :, 1]\n    print(f, \"| readme reading: lower > upper in\", int((readme_lo > readme_hi).sum()), \"of 10; ROC inside\", int(((roc >= readme_lo) & (roc <= readme_hi)).sum()), \"of 10\",\n          \"| [epoch, panel, bound]: lower > upper in\", int((lo > hi).sum()), \"of 10; ROC inside\", int(((roc >= lo) & (roc <= hi)).sum()), \"of 10\")\n\"\"\", tags=[\"finding-figure2-ci\"])\n'''),\n('''**Result: reproduced, under the assumed reading of the labels.** The cue-contra false-alarm rate is\nhigher during inactivation in 11 of 13 sessions, mean change +0.095; 2 rises are significant at\np < 0.01 and no session falls significantly. As labelled, the rate read off the file falls in 11 of\n13 sessions.''', '''**Result: reproduced, under the assumed reading of the labels.** The cue-contra false-alarm rate is\nhigher during inactivation in 11 of 13 sessions, mean change +0.095; 2 rises are significant at\np < 0.01 and no session falls significantly. Read as labelled (x as false alarms, phases as\nlabelled) the changes are the same, as the two readings swap both the phase and the response, but\nthe \"false-alarm\" rates are then 0.48 to 1.0 (finding-behavior-labels).'''),\n('''significant cue-ipsi preference where the paper states none. Epoch 5 before (not stated) is not\nsignificant.''', '''significant cue-ipsi preference where the paper states none. Epoch 5 before (not stated) is not\nsignificant ([0.486, 0.611]).'''),\n('''state interaction of the logistic regression has p < 0.05 under either reading (smallest p 0.16\nunder reading a, 0.18 under reading b, the reading whose epoch tStats equal the paper's: 0.3151 and\n-1.3342).''', '''state interaction of the logistic regression has p < 0.05 under either reading (smallest p 0.158\nunder reading a, 0.182 under reading b, the reading whose epoch tStats equal the paper's: 0.3151 and\n-1.3342).'''),\n('''ANOVA on independent-subpopulation ROC areas finds no epoch effect either (p 0.81 same-side, 0.20\nopposite-side).''', '''ANOVA on independent-subpopulation ROC areas finds no epoch effect either (epoch p 0.99 same-side,\n0.51 opposite-side; epoch by state p 0.80 and 0.56).'''),\n('''**Result: reproduced, under reading (a).** Skewness 0.119 before and -0.291 during, mean 0.515 and\n0.478, all within tolerance; the mean intervals ([0.510, 0.520] and [0.474, 0.483]) do not overlap,\nand neither do the skewness intervals under the claim's seed, as under the four other seeds.''', '''**Result: not reproduced, under reading (a), the only one the deposit allows.** All four values are\nwithin tolerance (skewness 0.119 before and -0.290 during, mean 0.515 and 0.478) and the mean\nintervals ([0.510, 0.521] and [0.474, 0.483]) do not overlap, but the skewness intervals overlap\nunder the claim's seed and under all four other seeds (before lower bound -0.091 to -0.098, during\nupper bound -0.084 to -0.091), so the skewness change is not significant by the paper's rule, and\nthe criterion's partial outcome also needs both differences significant. The paper's skewness\nintervals are narrower ([-0.05, 0.29] and [-0.47, -0.11]) than these ([-0.09, 0.33] and\n[-0.50, -0.09]).'''),\n('''**Result: not reproduced, under reading (a).** Both means are within tolerance (0.496 and 0.506),\nbut their intervals overlap under the claim's seed and under all four other seeds (shown above), so\nthe rise is not significant by the paper's rule. The skewness intervals overlap, as the claim says.''', '''**Result: not reproduced, under reading (a), the only one the deposit allows.** Both means are\nwithin tolerance (0.496 and 0.506), but their intervals ([0.490, 0.502] and [0.500, 0.512]) overlap\nunder the claim's seed and under all four other seeds, so the rise is not significant by the\npaper's rule. The skewness values are within tolerance (-0.170 and 0.119) and their intervals\noverlap, as the claim says.'''),\n('''**Result: see the summary.** Filled in from the numbers above.''', '''**Result: reproduced.** The width does not change significantly: the maximum-likelihood widths are\n0.0599 and 0.0591, the bootstrap intervals overlap and p is 0.074 to 0.081 (bootstrap difference)\nand 0.128 to 0.143 (shuffle) over the five seeds. Under skewness reading (a) the sample skewness\nrises from 0.824 [0.657, 0.994] to 1.934 [1.725, 2.129], both within tolerance, with intervals that\ndo not overlap under any seed. The fitted beta (reading b) moves only from 0.869 to 0.901. The\nnumber of values (11580 and 7510) matches neither pair-count reading of 2302 and 1468.'''),\n('''effect on correct rates is negative (tStat -3.14, p = 0.0017; paper -2.3893). Cue-side errors rise\nmore than epoch errors, but their difference in the regression (tStat 0.52, p = 0.60, with epoch\nerrors as reference) is not significant, where the paper reports tStat 2.2681.''', '''effect on correct rates is negative (tStat -3.138, p = 0.0017; paper -2.3893). Cue-side errors rise\nmore than epoch errors, but their difference in the regression (tStat 0.5247, p = 0.60, with epoch\nerrors as reference) is not significant, where the paper reports tStat 2.2681.'''),\n('''(smallest p 0.91).''', '''(smallest p 0.908).'''),\n('''| fig4i-same-side-skew-and-mean | reproduced |''', '''| fig4i-same-side-skew-and-mean | not reproduced |'''),\n('''| fig5-opposite-side-correlations | see below |''', '''| fig5-opposite-side-correlations | reproduced |'''),\n('''readmes of the deposit's figure3 describe the wrong population and figure4 panel D has none; the''', '''readmes of the deposit's figure3 describe the wrong population, figure4 panel D has none, and the\nfigure2 readme gives the wrong dimension order for the intervals; the'''),\n]\nfor a, b in rep:\n    assert a in s, a[:70]\n    s = s.replace(a, b)\nopen('/tmp/claude-1001/make_nb.py', 'w').write(s)\nprint(\"ok\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/fix1.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/sv/bin/activate && python $TMPDIR/fix1.py && python $TMPDIR/make_nb.py && cd entries/herman-2020 && python -c "
import numpy as np, herman as h, zlib
for f in ('figure2_panelsABCD.mat','figure2_panelsEFGH.mat'):
    d=h.mat(f)
    for j in range(2):
        for e in range(5):
            lo,hi=d['rocAreaCI'][e,j,:]; print(f[-8:-4],j,e+1,round(d['rocArea'][e,j],4),round(lo,4),round(hi,4))
base=zlib.crc32(b'herman-2020/fig4i-same-side-skew-and-mean')
for off in (0,1000):
    r=[h.bootstrap_mean_skew(h.roc_table('same',ph).roc.values,np.random.default_rng(base+off+i)) for i,ph in enumerate(('before','during'))]
    print(off, r[0]['skew_ci'], r[1]['skew_ci'], r[0]['mean_ci'], r[1]['mean_ci'])
"
```

```
ok
ok 65
ABCD 0 1 0.605 0.5336 0.6665
ABCD 0 2 0.6495 0.5933 0.6995
ABCD 0 3 0.5916 0.5187 0.6572
ABCD 0 4 0.606 0.5383 0.6553
ABCD 0 5 0.5463 0.4855 0.6109
ABCD 1 1 0.5328 0.4831 0.5766
ABCD 1 2 0.4503 0.3967 0.4981
ABCD 1 3 0.486 0.437 0.5484
ABCD 1 4 0.4686 0.4216 0.5196
ABCD 1 5 0.4163 0.3683 0.4702
EFGH 0 1 0.3816 0.3201 0.4455
EFGH 0 2 0.3711 0.3091 0.4391
EFGH 0 3 0.3681 0.3043 0.4245
EFGH 0 4 0.3969 0.3304 0.454
EFGH 0 5 0.38 0.3178 0.4583
EFGH 1 1 0.4701 0.4361 0.5107
EFGH 1 2 0.4453 0.4084 0.4843
EFGH 1 3 0.4588 0.4212 0.5003
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entry.yaml <<'EOF'
schema_version: 1
name: herman-2020
type: reproduction
title: Caudate cue-side preferences and SC inactivation (Herman, Arcizet and Krauzlis 2020)
description: Tests the findings of Herman, Arcizet and Krauzlis (2020) on the figure source data the
  authors deposited on Dryad (doi:10.5061/dryad.xd2547dcx, version 79965). The deposit holds the
  behavioral counts of Figure 1, the example neurons of Figure 2, the independent-subpopulation
  significance and ROC areas of Figure 4, the pooled spike-count correlations of Figure 5 and the
  classifier outputs of Figure 6; it holds no spikes, trial tables, eye data or continuously
  isolated neurons, so claims on those are blocked.
license: Apache-2.0
notebooks:
- path: reproduce_herman_2020.ipynb
  title: Reproducing Herman et al. (2020) from Dryad xd2547dcx
  runtime_minutes: 15
helpers:
- herman.py
related:
- id: dryad:xd2547dcx/79965
  relation: uses_data
- id: doi:10.7554/elife.53998
  relation: reproduces
EOF
printf "matplotlib\nnumpy\npandas\nscipy\nstatsmodels\n" > requirements.in
cd ../.. && python tools/entry.py lock entries/herman-2020 2>&1 | tail -3 && python tools/entry.py check entries/herman-2020
```

```
wrote herman-2020/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent calls Write**

```json
{
 "file_path": "entries/herman-2020/README.md",
 "content": "# herman-2020\n\nTests the claims in `claims/herman-2020.yaml` for Herman, Arcizet and Krauzlis (2020), eLife 9,\ne53998, on Dryad doi:10.5061/dryad.xd2547dcx, version 79965, the only published version.\n\nDryad files need a token to download, so they are staged before a run in\n`/tmp/dryad/xd2547dcx/79965/` and read there; `herman.check_dryad_files()` checks each against the\nSHA-256 of Dryad's public file list.\n\nThe deposit holds figure source data, not recordings: behavioral counts per session, the two\nexample neurons, per-epoch significance and ROC areas of the independent subpopulations, pooled\npairwise correlations and classifier outputs. Every neuronal claim is therefore tested on the\npaper's own intermediate results. Claims on the continuously isolated neurons, microsaccades,\nfiring rates, within-phase behavior and the comparison of classifier types are blocked\n(`data_missing`).\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\nChecks made on the data (notebook, `sanity` cell): file digests; every variable and readme; session\nand monkey counts of the behavior file; that 281 neurons before and 263 during match the paper's\ncounts; that the ROC rows are neuron-major (the Figure 2 example unit is rows 40 to 44); that the\nsignificance flags agree with the ROC signs and the per-epoch matrices; that confusion matrices and\ncategory rates sum to one; and that the stored difference panels equal during minus before. No\ndata stream has trial-aligned timestamps, so no clock could be checked.\n\nProblems found, each in a `finding-` cell: the behavior file's phase labels, read as documented,\nreverse the paper's behavioral results, and it has no session column; the cue-ipsi flag column of\nthe four ROC files copies the cue-contra column; classifier panels G and L are swapped; three\nfigure3 readmes describe the wrong population, figure4 panel D has no readme, and the figure2\nreadme gives the interval array's dimensions in the wrong order; the number of correlation values\ndoes not match the paper's pair counts; the paper's Figure 3, its figure supplements and all\ntrial-level data are not deposited.\n"
}
```

```
File created successfully at: entries/herman-2020/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/herman-2020 2>&1 | tail -15
```

```
Mon Dec 21 15:40:18 UTC 2026
Installed kernelspec registry-herman-2020 in executed/herman-2020/.venv/share/jupyter/kernels/registry-herman-2020
0 error(s)
pass  reproduce_herman_2020.ipynb  (835 s)

real	14m6.443s
user	13m58.624s
sys	0m6.438s
```

**Agent**

The notebook ran cleanly in 14 minutes. Checking the executed outputs against the conclusions.

**Agent calls Bash**

```bash
ls executed/herman-2020/; . $TMPDIR/sv/bin/activate && python -c "
import nbformat
nb=nbformat.read('executed/herman-2020/reproduce_herman_2020.ipynb',4)
for c in nb.cells:
    t=c.metadata.get('tags',[])
    if c.cell_type=='code' and any(x in str(t) for x in ['figure2-ci','fig2abcd','fig2efgh','fig4i','logistic-same','fig6','fig5-opp']):
        print('####',t)
        for o in c.outputs:
            if 'text' in o: print(o['text'][:2500])
"
```

```
reproduce_herman_2020.ipynb
result.json
#### ['finding-figure2-ci']
figure2_panelsABCD.mat | readme reading: lower > upper in 10 of 10; ROC inside 0 of 10 | [epoch, panel, bound]: lower > upper in 0 of 10; ROC inside 10 of 10
figure2_panelsEFGH.mat | readme reading: lower > upper in 0 of 10; ROC inside 9 of 10 | [epoch, panel, bound]: lower > upper in 0 of 10; ROC inside 10 of 10

#### ['claim:fig2abcd-example-same-side']
 phase  epoch    roc  ci_low  ci_high significance     stated matches
before      1 0.6050  0.5336   0.6665       contra     contra     yes
before      2 0.6495  0.5933   0.6995       contra     contra     yes
before      3 0.5916  0.5187   0.6572       contra     contra     yes
before      4 0.6060  0.5383   0.6553       contra     contra     yes
before      5 0.5463  0.4855   0.6109         none not stated        
during      1 0.5328  0.4831   0.5766         none       none     yes
during      2 0.4503  0.3967   0.4981         ipsi       none      NO
during      3 0.4860  0.4370   0.5484         none       none     yes
during      4 0.4686  0.4216   0.5196         none       none     yes
during      5 0.4163  0.3683   0.4702         ipsi       ipsi     yes
stated results matched: 8 of 9

[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls questions/ | grep herman; python -c "import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['outcomes']['items']['properties'],indent=0)[2400:4200]); print(json.dumps(s['properties']['inputs'],indent=0)[:800])"
```

```
Mon Dec 21 15:54:54 UTC 2026

{
"description": "Everything the attempt used that is not in the dataset.",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"what",
"source"
],
"properties": {
"what": {
"type": "string",
"minLength": 1
},
"source": {
"description": "A DOI, or a repository URL with the commit read.",
"type": "string",
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;s=json.load(open('schemas/attempt.schema.json'));p=s['properties']['outcomes']['items']['properties'];print(list(p.keys())); print(p.get('deviations'), p.get('assumed'), p.get('seed_sensitive'))"
```

```
['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
{'description': "How the test differed from the paper's method or data, e.g. one session of four, or a substituted model.", 'type': 'array', 'items': {'type': 'string', 'minLength': 1}} {'description': 'True when the outcome rests on an assumption about a method the paper leaves open: a choice the paper best supports, stated in a deviation that says what was assumed and why (docs/protocol.md, Author, step 1.6).', 'type': 'boolean'} {'type': 'boolean', 'description': 'True when the outcome is not the same under all five seeds the protocol asks for (docs/protocol.md, Author, step 3).'}
```

**Agent calls Write**

```json
{
 "file_path": "attempts/herman-2020-01.yaml",
 "content": "schema_version: 3\nid: herman-2020-01\ndatasets:\n- archive: dryad\n  id: xd2547dcx\n  version: \"79965\"\n  doi: 10.5061/dryad.xd2547dcx\n  relation: primary\npaper: doi:10.7554/elife.53998\ndate: 2026-12-21\nentry: herman-2020\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50828342832\noutcomes:\n- claim: fig1d-cue-contra-hit-rate-falls\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig1d-cue-contra-hit-rate-falls\n  measured: 12\n  notes: Under the assumed reading of the behavior labels (phase column swapped), the cue-contra hit\n    rate falls in 13 of 13 sessions and significantly (uncorrected chi-square, p < 0.01) in 12, which\n    meets the criterion of at least 12. The session without a significant fall is session 10\n    (opposite-side, monkey P; 0.684 to 0.556, chi-square 4.08, p = 0.043). The smallest chi-square of\n    the 12 significant sessions is 7.15, where the paper prints all above 9.5; the mean change is\n    -0.290. Read as the readme labels them, the same counts give a significant rise in 12 sessions;\n    with the cue labels swapped instead, 5 significant falls.\n  deviations:\n  - Assumed that column 5 of figure1_panelsCD.mat is 1 before inactivation (the readme says during)\n    and that x on foil-change rows counts trials without release. Reasons from the data, before\n    any comparison with the paper's results; the phase labelled \"before\" has more completed trials\n    in 11 of 13 sessions, where the Methods (Neuronal recordings and inactivation, paragraph 2) give\n    6 to 8 blocks before and 8 to 14 during; and x / y on foil changes is 0.48 to 1.0, implausible\n    as a false-alarm rate. All three readings are shown.\n  - The file has no session column; sessions are matched by row position within each condition\n    group (consistent with the monkey column, which agrees across all eight groups).\n- claim: fig1e-cue-contra-false-alarms-rise\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig1e-cue-contra-false-alarms-rise\n  notes: The cue-contra false-alarm rate is higher during inactivation in 11 of 13 sessions, lower in\n    1 and unchanged in 1 (0 before and during); the mean change is +0.095. Two rises are significant\n    at p < 0.01 (chi-square 18.6 and 15.1) and no fall is. The changes are the same under the\n    as-labelled reading, which swaps both the phase and the response, but its rates are implausible.\n  deviations:\n  - Rests on the label reading of fig1d-cue-contra-hit-rate-falls.\n- claim: fig1f-cue-ipsi-hit-rate-rises\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig1f-cue-ipsi-hit-rate-rises\n  measured: 5\n  notes: 5 of 13 sessions show a significant rise in cue-ipsi hit rate (p < 0.01), with chi-square\n    8.17 to 29.5, all above the paper's 7.1; 11 sessions rise and the mean change is +0.120. Read as\n    labelled, the same 5 sessions show significant falls.\n  deviations:\n  - Rests on the label reading of fig1d-cue-contra-hit-rate-falls.\n- claim: fig1g-cue-ipsi-false-alarms-unchanged\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig1g-cue-ipsi-false-alarms-unchanged\n  notes: One of 13 sessions shows a significant change in cue-ipsi false-alarm rate (a fall, session\n    1, chi-square 9.36). The mean change is -0.025 and the mean absolute change 0.058, smaller than\n    the cue-contra 0.098.\n  deviations:\n  - Rests on the label reading of fig1d-cue-contra-hit-rate-falls.\n- claim: methods-behavior-stable-within-phase\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The behavior file gives one count of releases and trials per session, phase, cue side and\n    changed stimulus. It has no trial order or counts per half phase, and no other file holds\n    behavior. Checked every file of version 79965 and the readmes.\n- claim: methods-unit-counts\n  outcome: partially_reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:methods-unit-counts\n  notes: The deposit's independent-subpopulation files hold 196 same-side and 85 opposite-side\n    neurons before inactivation, 281 in all as the paper states, and 191 and 72 during, 263 in all,\n    the paper's count of neurons recorded through both phases. No file labels neurons as\n    continuously isolated or by monkey, so the counts of 141 and 53 (and 171 and 110 by monkey)\n    cannot be counted; no measured values are recorded for them.\n  deviations:\n  - Only the count of 281 could be compared; the continuous-isolation and per-monkey counts are not\n    in the deposit.\n- claim: fig2abcd-example-same-side\n  outcome: partially_reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig2abcd-example-same-side\n  notes: 8 of the 9 stated epoch results match. Before inactivation epochs 1 to 4 are significantly\n    cue-contra (intervals above 0.5); during, epochs 1, 3 and 4 are not significant and epoch 5 is\n    cue-ipsi ([0.368, 0.470]). Epoch 2 during has ROC area 0.450 with interval [0.397, 0.498], which\n    excludes 0.5 by 0.002, a significant cue-ipsi preference where the paper states none. Epoch 5\n    before (not stated) is not significant ([0.486, 0.611]).\n  deviations:\n  - The ROC areas and intervals are the deposited ones (figure2_panelsABCD.mat), not recomputed; no\n    spike counts per trial are deposited, so the interval readings of the claims file could not be\n    compared.\n  - The interval array is read as [epoch, panel, bound], not as its readme describes it; under the\n    readme's order every lower bound exceeds its upper bound.\n- claim: fig2efgh-example-opposite-side\n  outcome: partially_reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig2efgh-example-opposite-side\n  notes: All five epochs before are significantly cue-ipsi (upper bounds 0.425 to 0.458). During,\n    epochs 2 and 5 are significant ([0.408, 0.484], [0.400, 0.482]) but epoch 3 is not, its interval\n    [0.421, 0.5003] including 0.5 by 0.0003. The across-epoch ROC area is not deposited; the mean of\n    the epoch ROC areas moves from 0.380 to 0.459, toward 0.5.\n  deviations:\n  - Deposited ROC areas and intervals, as for fig2abcd-example-same-side; the across-epoch value the\n    criterion uses is not in the deposit.\n- claim: fig3s1-no-epoch-dependence\n  outcome: partially_reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig3s1-no-epoch-dependence\n  notes: On the independent subpopulations, the logistic regression on prevalence finds no epoch\n    term and no epoch by state interaction with p < 0.05 under either model reading (smallest p\n    0.158 under reading a, 0.182 under reading b; reading b reproduces the paper's printed epoch\n    tStats 0.3151 and -1.3342). The paper's tests on the continuously isolated neurons (the two-way\n    ANOVA of ROC areas, and the logistic regression on that subpopulation) cannot be run. A variant\n    that is not the paper's test, the two-way ANOVA on independent-subpopulation ROC areas (1925\n    and 775 error d.o.f.), finds no epoch effect (p 0.99 and 0.51) and no epoch by state interaction\n    (p 0.80 and 0.56).\n  deviations:\n  - Two of the four logistic regressions (independent subpopulations) were run; the ANOVA on the\n    continuously isolated subpopulation could not be, as it is not in the deposit.\n- claim: fig3ab-same-side-redistribution\n  outcome: blocked\n  blocked_by: data_missing\n  notes: The across-epoch ROC areas and significance of the continuously isolated neurons (paper\n    Figure 3) are not in the deposit, and the per-epoch files neither mark which neurons are\n    continuously isolated nor give spike counts to compute an across-epoch ROC area. The deposit's\n    \"figure3\" files hold the paper's Figure 4 (independent subpopulations).\n- claim: fig3s2-opposite-side-preferences\n  outcome: blocked\n  blocked_by: data_missing\n  notes: As fig3ab-same-side-redistribution; Figure 3, figure supplement 2 has no deposited data.\n- claim: fig3cd-redistribution-not-shift\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Depends on fig3ab-same-side-redistribution, which is blocked; the before and during\n    categories of the same neurons are not in the deposit, and the independent-subpopulation rows\n    of before and during cannot be paired.\n- claim: fig4-independent-proportions\n  outcome: reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig4-independent-proportions\n  measured:\n  - 24.49\n  - 9.74\n  - 15.1\n  - 24.71\n  - 12.71\n  - 17.5\n  - 16.71\n  - 12.5\n  notes: All eight percentages of significant neuron-epochs are within tolerance (same-side\n    cue-contra 240/980 to 93/955, cue-ipsi 148/980 to 236/955; opposite-side cue-contra 54/425 to\n    63/360, cue-ipsi 71/425 to 45/360). As a check against the statistics of Figure 4, figure\n    supplement 3 (all trials), the uncorrected chi-square of the same-side proportions is 73.87 for\n    cue-contra (printed 73.7152) and 28.08 for cue-ipsi (printed 24.2135).\n  deviations:\n  - The significance of each neuron-epoch is the deposited one (figure3 panels A to D), not\n    recomputed from spikes, so the claims file's two interval readings could not be compared.\n- claim: fig4-logistic-same-side\n  outcome: reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig4-logistic-same-side\n  notes: Under reading (b) (numeric epoch, full factorial) the state term is -0.998 (tStat -3.2336,\n    p = 0.0012), the cue-side by state interaction +1.756 (tStat 4.2445, p = 2.2e-05) and the epoch\n    terms have p 0.71 to 0.91 (epoch tStat 0.3151), the paper's printed statistics to four decimals;\n    the chi-square against a constant model is 109.46 (paper 109). Reading (a) agrees (state tStat\n    -8.34, interaction 9.73, epoch terms p 0.18 to 0.64).\n- claim: fig4-logistic-opposite-side\n  outcome: reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig4-logistic-opposite-side\n  notes: Under reading (b), which gives the paper's printed statistics (state tStat 0.5689, p = 0.57;\n    interaction -1.1691, p = 0.24; epoch -1.3342, p = 0.18; chi-square against constant 9.24), no\n    state, interaction or epoch term has p < 0.05. Under reading (a) the cue-side by state\n    interaction has p = 0.013 (tStat -2.49) and the state term p = 0.061; the absence is judged on\n    reading (b), the model whose statistics are the paper's.\n  deviations:\n  - The claims file names two readings of the model; reading (b) reproduces every statistic the\n    paper prints for both sides, so it is taken as the paper's test, and reading (a) is shown as a\n    variant.\n- claim: fig4i-same-side-skew-and-mean\n  outcome: not_reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig4i-same-side-skew-and-mean\n  measured:\n  - 0.1189\n  - -0.29\n  - 0.5151\n  - 0.4784\n  notes: All four values are within tolerance, and the mean intervals do not overlap ([0.5098,\n    0.5205] and [0.4744, 0.4825]), but the skewness intervals overlap under the claim's seed (before\n    [-0.0909, 0.3263], during [-0.4982, -0.0906], an overlap of 0.0003) and under the other four\n    seeds (before lower bound -0.0909 to -0.0981, during upper bound -0.0843 to -0.0907). By the\n    paper's rule the skewness change is then not significant, and the criterion's partial outcome\n    also needs both differences significant. The paper's skewness intervals ([-0.05, 0.29],\n    [-0.47, -0.11]) are narrower than these. Reading (b), one across-epoch ROC area per neuron,\n    cannot be run, as those values are not deposited.\n  deviations:\n  - Only reading (a), the per-neuron per-epoch ROC areas pooled over epochs (deposit figure3 panels\n    E and F), could be run.\n- claim: methods-opposite-side-mean-skew\n  outcome: not_reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:methods-opposite-side-mean-skew\n  measured:\n  - 0.4956\n  - 0.5063\n  - -0.1702\n  - 0.1194\n  notes: Both means are within tolerance but their 95% intervals overlap ([0.4898, 0.5015] and\n    [0.5004, 0.5123] under the claim's seed; the same under all five seeds), so the rise is not\n    significant by the paper's rule, where the paper prints [0.488, 0.499] and [0.500, 0.512]. The\n    deposited mean before is 0.4956 against the paper's 0.494. The skewness values are within\n    tolerance and their intervals overlap, as stated.\n  deviations:\n  - Only reading (a) could be run (deposit figure3 panels G and H).\n- claim: fig4s3-not-microsaccades\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs eye position to detect microsaccades and trial-level spike counts to recompute ROC\n    areas on microsaccade-free trials; neither is in the deposit, and Figure 4, figure supplement 3\n    has no deposited data. The all-trials statistics of that supplement are compared under\n    fig4-independent-proportions.\n- claim: fig5-same-side-correlations-narrow\n  outcome: partially_reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig5-same-side-correlations-narrow\n  measured:\n  - 2170\n  - 2021\n  - 0.0675\n  - 0.0548\n  notes: The maximum-likelihood stable width falls from 0.0675 to 0.0548 (alpha 1.83 and 1.80, beta\n    0.69 and 0.95). The fall is significant under both test readings and all five seeds; the shuffle\n    p is 0.0001 (its floor) under each seed, the bootstrap intervals do not overlap ([0.0651, 0.0672]\n    against [0.0536, 0.0561] over the seeds) and the bootstrap p of the difference is 0. Both widths\n    are outside the paper's tolerance (0.071 and 0.057, plus or minus 0.001). The density of\n    correlations with absolute value above 0.2 falls (-0.022) and that below 0.05 rises (+0.080).\n    The deposit has 21700 and 20210 values; read as each pair once (values over the 10 epoch and\n    cue-side conditions) that is 2170 and 2021 pairs, and read as once per condition 21700 and\n    20210, neither within tolerance of 4280 and 4042 (the values are 5.07 and 5.00 times the paper's\n    counts). The first reading is recorded as measured.\n  deviations:\n  - The deposited correlations have no epoch, cue-side or pair labels, so one stable distribution\n    is fit to each phase's pooled values in place of the paper's joint fit with categorical\n    predictors (Methods, Data analysis, paragraph 10).\n  - The 10000 bootstrap and shuffle refits use McCulloch's quantile estimator, not maximum\n    likelihood, which does not fit the time limit 10000 times (about 80 s per fit here); the\n    estimator's widths (0.0661 and 0.0549) are close to the maximum-likelihood ones.\n- claim: fig5-opposite-side-correlations\n  outcome: reproduced\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig5-opposite-side-correlations\n  measured:\n  - 1158\n  - 751\n  - 0.8239\n  - 1.9341\n  notes: The maximum-likelihood widths are 0.0599 and 0.0591 (paper 0.062 and 0.061); the change is\n    not significant under either test reading (bootstrap intervals overlap, bootstrap p 0.074 to\n    0.081 and shuffle p 0.128 to 0.143 over the five seeds). Under skewness reading (a) the sample\n    skewness rises from 0.824 [0.657, 0.994] to 1.934 [1.725, 2.129], both within tolerance, with\n    non-overlapping intervals under all five seeds. Under reading (b) the fitted beta moves from\n    0.869 to 0.901. The values (11580 and 7510) give 1158 and 751 pairs if each pair is counted\n    once, against the paper's 2302 and 1468, neither reading within tolerance.\n  deviations:\n  - One stable fit per phase and quantile-estimator refits, as for\n    fig5-same-side-correlations-narrow.\n- claim: fig3s1gh-single-neuron-rates\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs per-trial firing rates of each continuously isolated neuron before and during; the\n    deposit holds no spike data, and Figure 3, figure supplement 1G and 1H have no deposited data.\n- claim: fig3s1ip-population-rates-unchanged\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the inter-spike intervals of every neuron by session, phase and epoch for the gamma\n    GLM, and the per-neuron rates; the deposit holds no spike data.\n- claim: fig6-same-side-classifier\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig6-same-side-classifier\n  measured:\n  - 69.78\n  - 46.45\n  - 25.85\n  - 20.81\n  - 14.65\n  - 8.68\n  - 80.8\n  notes: From the deposited per-session outcome rates, the aggregate correct rate is 69.78% before and\n    46.45% during (reading a; 69.09% and 46.29% under reading b), correct rates fall by 25.85 points\n    for cue-contra and 20.81 for cue-ipsi, cue-side errors rise by 14.65 and epoch errors by 8.68, and\n    the pre-cue cue-contra rate before is 80.8%, all within tolerance. The state effect on correct\n    rates is negative, tStat -3.138, p = 0.0017 (paper -2.3893, p < 0.02). The rise in cue-side\n    errors exceeds that in epoch errors, but their difference in the regression is not significant\n    (tStat 0.5247, p = 0.60, epoch errors as reference), where the paper reports an interaction tStat\n    of 2.2681; with correct classifications as reference, both error interactions are significant\n    (3.785 and 3.114).\n  deviations:\n  - The classifier was not trained; no spike counts are deposited. The test uses the deposited\n    classifier outputs (deposit figure5 panels C, D, F and L), with panel L taken as same-side\n    during (see the findings).\n  - Assumed that the logistic regression fits each rate as a binomial proportion of one trial, as\n    MATLAB's fitglm does for a proportion response without a binomial size; the paper gives neither\n    the size nor the reference category of the interaction it reads.\n- claim: fig6-opposite-side-classifier\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_herman_2020.ipynb\n  output: claim:fig6-opposite-side-classifier\n  measured:\n  - 71.18\n  - 72.15\n  notes: The aggregate correct rate is 71.18% before and 72.15% during (reading a; 70.66% and 69.18%\n    under reading b), within tolerance, and no state term or state by category interaction has\n    p < 0.05 (smallest p 0.908, tStats -0.116 to 0.099).\n  deviations:\n  - As fig6-same-side-classifier; panel G is taken as opposite-side before.\n- claim: methods-bdt-best-classifier\n  outcome: blocked\n  blocked_by: data_missing\n  notes: Needs the correct-classification rates of all seven classifier types per dataset, or the\n    spike counts to train them; the deposit holds the boosted-tree outputs only.\nfindings:\n- kind: metadata_error\n  severity: critical\n  statement: In figure1_panelsCD.mat (the behavior of Figure 1), the before/during labels, read as the\n    readme gives them, reverse the paper's behavioral results. Taken as documented (column 5 is 1\n    during inactivation, x counts joystick releases), the cue-contra hit rate rises during SC\n    inactivation in 13 of 13 sessions (significantly in 12), and the \"false-alarm\" rates on foil\n    changes are 0.48 to 1.0. The phase labelled before has more completed trials than the phase\n    labelled during in 11 of 13 sessions, where the Methods give 6 to 8 blocks before and 8 to 14\n    during. The data fit column 5 being 1 before inactivation and x counting correct responses\n    (hits, correct rejects); under that reading the cue-contra hit rate falls in all 13 sessions, as\n    the paper reports. Nothing in the file shows the inversion.\n  notebook: reproduce_herman_2020.ipynb\n  output: finding-behavior-labels\n- kind: identifier_missing\n  severity: minor\n  statement: figure1_panelsCD.mat has no session column. Sessions can be matched across the 8\n    condition rows only by their position in each group, which the monkey column supports but does\n    not prove.\n  notebook: reproduce_herman_2020.ipynb\n  output: sanity\n- kind: format_error\n  severity: major\n  statement: In figure3_panelE to panelH.mat (the ROC areas of the paper's Figure 4E to 4H), column 3,\n    described as significant cue-ipsi preferences (ROC area below 0.5), is an exact copy of column 2,\n    the cue-contra flags. Every value it flags is above 0.5, and its counts (240, 93, 54, 63) are the\n    cue-contra counts where panels A to D give 148, 236, 71 and 45 cue-ipsi neuron-epochs. The\n    cue-ipsi significance of each ROC value cannot be recovered, as panels A to D are sorted in\n    another order.\n  notebook: reproduce_herman_2020.ipynb\n  output: finding-ipsi-flags\n- kind: data_missing\n  severity: major\n  statement: The deposit holds only part of the data for the main figures that the paper's Data\n    availability statement describes. There is nothing for the paper's Figure 3 (the continuously\n    isolated subpopulation) or any figure supplement (per-monkey data, microsaccades, firing rates,\n    Figure 3 supplements 1 to 4), no label of which neurons are continuously isolated, and no\n    spike times, trial tables, eye position or per-half-phase behavior. Nine of the paper's 25\n    claimed findings cannot be tested.\n  notebook: reproduce_herman_2020.ipynb\n  output: finding-missing-data\n- kind: metadata_insufficient\n  severity: major\n  statement: The pooled correlation files (figure4_panelA to panelD.mat) give no pair, session, epoch\n    or cue-side label for their values, so the paper's joint stable fit over epoch, cue side and\n    state cannot be made, and their counts (21700, 11580, 20210, 7510) do not match the paper's\n    pair counts (4280, 2302, 4042, 1468) under either reading; they are 5.00 to 5.12 times them.\n  notebook: reproduce_herman_2020.ipynb\n  output: finding-correlation-counts\n- kind: metadata_error\n  severity: minor\n  statement: The classifier panels figure5_panelG.mat and figure5_panelL.mat are swapped. The readmes\n    make G same-side during and L opposite-side before, both 10 x 9 x 3, but G is 10 x 4 x 3 and the\n    stored differences give H = L - F and N = M - G exactly, so L holds same-side during and G\n    opposite-side before.\n  notebook: reproduce_herman_2020.ipynb\n  output: finding-classifier-panels\n- kind: metadata_error\n  severity: minor\n  statement: The readmes of figure3 panels B, C and D say the rows are neurons recorded before\n    same-side inactivation, as for panel A; by the paper's Figure 4 legend and their sizes they are\n    during same-side, before opposite-side and during opposite-side. figure4_panelD.mat has no\n    readme. The deposit's figures are numbered as in the bioRxiv preprint, not the eLife paper\n    (deposit figure3 to figure5 are the paper's Figures 4 to 6), which no readme says.\n  notebook: reproduce_herman_2020.ipynb\n  output: finding-readmes\n- kind: metadata_error\n  severity: minor\n  statement: The figure2 readmes describe rocAreaCI as [epoch, bound, panel]; the values are [epoch,\n    panel, bound]. Read as described, every lower bound of panel C exceeds its upper bound.\n  notebook: reproduce_herman_2020.ipynb\n  output: finding-figure2-ci\n- kind: methods_unavailable\n  statement: Question for the authors. The logistic regression on classifier rates (Results, Changes\n    in classifier performance, paragraph 4) is not specified enough to repeat. Were the rates fit as\n    proportions of one trial or with the number of classified vectors as binomial size, and which\n    category was the reference for the interaction (tStat 2.2681) said to show that cue-side errors\n    rose more than epoch errors? With proportions of one trial and categorical session, category\n    and true class, this attempt finds the state tStat -3.138 (paper -2.3893) and a cue-side against\n    epoch error interaction of 0.5247 (p = 0.60).\n- kind: methods_unavailable\n  statement: Question for the authors. How were the bootstrap intervals of the skewness of ROC areas\n    (Methods, Data analysis, paragraph 9) formed? Resampling the deposited 980 and 955 per-epoch ROC\n    areas 10000 times with replacement gives intervals of [-0.09, 0.33] and [-0.50, -0.09], wider\n    than the printed [-0.05, 0.29] and [-0.47, -0.11], and they overlap, so the skewness change is\n    not significant by the stated rule; the opposite-side mean intervals also overlap here.\n"
}
```

```
File created successfully at: attempts/herman-2020-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python -c "
import yaml,json,jsonschema
d=yaml.safe_load(open('attempts/herman-2020-01.yaml'))
s=json.load(open('schemas/attempt.schema.json'))
jsonschema.Draft202012Validator(s).validate(d); print('valid', len(d['outcomes']))
c=yaml.safe_load(open('claims/herman-2020.yaml')); print(set(x['id'] for x in c['claims'])^set(o['claim'] for o in d['outcomes']))
"; grep -n ": .*: " attempts/herman-2020-01.yaml | grep -v "^\s*[0-9]*:\s*- \|claim: \|output: " | head; python tools/entry.py check entries/herman-2020; grep -n "—\|rather" attempts/herman-2020-01.yaml entries/herman-2020/*.py entries/herman-2020/README.md $TMPDIR/make_nb.py | head
```

```
Traceback (most recent call last):
  File "<string>", line 5, in <module>
    jsonschema.Draft202012Validator(s).validate(d); print('valid', len(d['outcomes']))
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/jsonschema/validators.py", line 450, in validate
    raise error
jsonschema.exceptions.ValidationError: datetime.date(2026, 12, 21) is not of type 'string'

Failed validating 'type' in schema['properties']['date']:
    {'type': 'string', 'format': 'date'}

On instance['date']:
    datetime.date(2026, 12, 21)
0 error(s)
```

**Agent calls Bash**

```bash
python -c "
import yaml,json,jsonschema
d=yaml.safe_load(open('attempts/herman-2020-01.yaml')); d['date']=str(d['date'])
s=json.load(open('schemas/attempt.schema.json'))
jsonschema.Draft202012Validator(s).validate(d); print('valid', len(d['outcomes']))
c=yaml.safe_load(open('claims/herman-2020.yaml')); print('id mismatch', set(x['id'] for x in c['claims'])^set(o['claim'] for o in d['outcomes']))
"; ls tests | head -30
```

```
valid 25
id mismatch set()
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_requests.py
test_runner.py
```

**Agent calls Bash**

```bash
grep -n "attempts\b\|def main\|argv\|choices" tools/entry.py | head -20; sed -n 732,795p tools/entry.py | grep -n "add_parser\|command"
```

```
254:    # Claims and attempts that go with this entry.
270:    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
272:    for path in sorted((ROOT / "attempts").glob("*.yaml")):
278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
287:            earlier = load(Report(), ROOT / "attempts" / f"{rec.get('earlier')}.yaml")
364:            # the attempt record). Earlier attempts were not asked.
732:def main() -> int:
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
4:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
19:    if args.command == "check" and len(args.entry) > 1:
34:        parser.error(f"{args.command} takes one entry")
40:    if args.command == "hash":
43:    if args.command == "lock":
45:    if args.command == "upgrade-python":
51:    if args.command == "handover":
53:    if args.command in ("check", "all"):
58:        if report.errors or args.command == "check":
```

**Agent calls Bash**

```bash
cd $TMPDIR && grep -o '\*\*[^*]*\*\*' make_nb.py | grep -v '^\*\*Result' ; python - <<'EOF'
import re
p='/tmp/claude-1001/make_nb.py'
s=open(p).read()
s=re.sub(r'\*\*((?!Result)[^*\n]+)\*\*', r'\1', s)
open(p,'w').write(s)
EOF
grep -o '\*\*[^*]*\*\*' make_nb.py | grep -v '^\*\*Result' | wc -l
```

```
**Paper.**
**Claims.**
**Dataset.**
**What the dataset holds.**
**How the analysis differs from the paper's.**
**What was found about the dataset.**
0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='/tmp/claude-1001/make_nb.py'
s=open(p).read()
a="intervals ([0.510, 0.521] and [0.474, 0.483]) do not overlap"
assert a in s
s=s.replace(a,"intervals ([0.5098, 0.5205] and [0.4744, 0.4825]) do not overlap")
open(p,'w').write(s)
EOF
. $TMPDIR/sv/bin/activate && python $TMPDIR/make_nb.py && cd  && date -u && python tools/entry.py all entries/herman-2020 2>&1 | tail -3; date -u
```

```
ok 65
Mon Dec 21 15:56:40 UTC 2026
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Mon Dec 21 15:56:41 UTC 2026
```

**Agent calls Bash**

```bash
deactivate 2>/dev/null; cd  && /usr/bin/env -u VIRTUAL_ENV python tools/entry.py all entries/herman-2020 2>&1 | tail -3; date -u
```

```
Installed kernelspec registry-herman-2020 in executed/herman-2020/.venv/share/jupyter/kernels/registry-herman-2020
0 error(s)
pass  reproduce_herman_2020.ipynb  (831 s)
Mon Dec 21 16:10:47 UTC 2026
```

**Agent calls Bash**

```bash
python -c "
import nbformat
nb=nbformat.read('executed/herman-2020/reproduce_herman_2020.ipynb',4)
for c in nb.cells:
    t=str(c.metadata.get('tags',[]))
    if c.cell_type=='code' and any(x in t for x in ['fig4i','fig5-same','methods-opp']):
        for o in c.outputs:
            if 'text' in o: print(o['text'][:1500])
    if c.cell_type=='code' and c.get('outputs') and any(o.get('output_type')=='error' for o in c.outputs): print('ERROR', t)
" ; grep -c '"\*\*' entries/herman-2020/reproduce_herman_2020.ipynb; python tools/entry.py handover entries/herman-2020 2>&1 | tail -3; ls executed/herman-2020/handover/
```

```
seed_offset  mean_before   mean_before_ci  mean_during   mean_during_ci  skew_before    skew_before_ci  skew_during     skew_during_ci  means_overlap  skews_overlap
           0       0.5151 [0.5098, 0.5205]       0.4784 [0.4744, 0.4825]       0.1189 [-0.0909, 0.3263]        -0.29 [-0.4982, -0.0906]          False           True
        1000       0.5151 [0.5098, 0.5205]       0.4784 [0.4744, 0.4824]       0.1189 [-0.0981, 0.3286]        -0.29  [-0.4967, -0.087]          False           True
        2000       0.5151 [0.5098, 0.5205]       0.4784 [0.4745, 0.4825]       0.1189  [-0.096, 0.3345]        -0.29 [-0.4886, -0.0907]          False           True
        3000       0.5151 [0.5098, 0.5206]       0.4784 [0.4742, 0.4825]       0.1189 [-0.0949, 0.3245]        -0.29 [-0.5001, -0.0843]          False           True
        4000       0.5151 [0.5098, 0.5205]       0.4784 [0.4743, 0.4824]       0.1189  [-0.095, 0.3295]        -0.29 [-0.4923, -0.0863]          False           True
skewness before: 0.1189 expected 0.12 +/- 0.17: within True
skewness during: -0.2900 expected -0.29 +/- 0.18: within True
mean before: 0.5151 expected 0.515 +/- 0.006: within True
mean during: 0.4784 expected 0.478 +/- 0.004: within True

 seed_offset  mean_before   mean_before_ci  mean_during   mean_during_ci  skew_before    skew_before_ci  skew_during    skew_during_ci  means_overlap  skews_overlap
           0       0.4956 [0.4898, 0.5015]       0.5063 [0.5004, 0.5123]      -0.1702 [-0.8557, 0.4803]       0.1194  [-0.197, 0.4187]           True           True
        1000       0.4956 [0.4897, 0.5014]       0.5063 [0.5003, 0.5122]      -0.1702 [-0.8694, 0.4807]       0.1194 [-0.2019, 0.4275]           True           True
        2000       0.4956 [0.4895, 0.5015]       0.5063 [0.5003, 0.5122]      -0.1702 [-0.8779, 0.4818]       0.1194 [-0.2013, 0.4268]           True           True
        3000       0.4956 [0.4898, 0.5015]       0.5063 [0.5004, 0.5123]      -0.1702 [-0.8708, 0.4897]   
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
grep -o '\*\*[A-Za-z]*' entries/herman-2020/reproduce_herman_2020.ipynb | sort | uniq -c; git status --short
```

```
17 **
     17 **Result
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? attempts/herman-2020-01.yaml
?? entries/herman-2020/
?? scripts
```

**Agent**

I've built and run the entry for herman-2020: 16 of the 25 claims were tested and 9 are blocked. The run passed in 831 s (`entry.py all`, 0 check errors), and the handover package is in `executed/herman-2020/handover/`. Nothing is committed.

The Dryad deposit holds only the data behind the paper's figures. It has no spikes, trial tables, eye position or unit identities. So every neuronal claim was tested on the paper's own intermediate results (significance flags, ROC areas, correlation values, classifier outputs), not recomputed from recordings.

## 1. Outcomes

| claim | outcome |
|---|---|
| fig1d-cue-contra-hit-rate-falls | reproduced, assumed (12 of 13 sessions significant) |
| fig1e-cue-contra-false-alarms-rise | reproduced, assumed |
| fig1f-cue-ipsi-hit-rate-rises | reproduced, assumed (exactly 5 of 13) |
| fig1g-cue-ipsi-false-alarms-unchanged | reproduced, assumed |
| methods-behavior-stable-within-phase | blocked, data_missing |
| methods-unit-counts | partially reproduced (281 matches; the 141 and 53 cannot be counted) |
| fig2abcd-example-same-side | partially reproduced (8 of 9; one interval excludes 0.5 by 0.002) |
| fig2efgh-example-opposite-side | partially reproduced (epoch 3 interval includes 0.5 by 0.0003) |
| fig3s1-no-epoch-dependence | partially reproduced (only the independent-subpopulation tests can run) |
| fig3ab, fig3s2, fig3cd | blocked, data_missing |
| fig4-independent-proportions | reproduced (8 of 8 within tolerance) |
| fig4-logistic-same-side / opposite-side | reproduced (reading b gives the paper's tStats exactly) |
| fig4i-same-side-skew-and-mean | not reproduced (skewness intervals overlap by 0.0003 under the claim's seed; overlap under all 5 seeds) |
| methods-opposite-side-mean-skew | not reproduced (mean intervals overlap) |
| fig4s3-not-microsaccades | blocked, data_missing |
| fig5-same-side-correlations-narrow | partially reproduced (significant narrowing; widths 0.0675 and 0.0548 against 0.071 and 0.057) |
| fig5-opposite-side-correlations | reproduced |
| fig3s1gh, fig3s1ip | blocked, data_missing |
| fig6-same-side-classifier / opposite-side | reproduced on the deposited classifier outputs, assumed |
| methods-bdt-best-classifier | blocked, data_missing |

## 2. The dataset, assumptions and questions

**Dataset.** There is one published version, 79965, which is the one pinned. Its figures are numbered as in the bioRxiv preprint: the deposit's figure3 to figure5 are the paper's Figures 4 to 6. Problems found, each shown in its own notebook cell:
- **Critical (for the verifier to review):** in the behavior file, the before/during labels read as the readme gives them reverse the paper's results. The cue-contra hit rate then rises in 13 of 13 sessions.
  - The data point the other way. The phase labelled "before" has more trials in 11 of 13 sessions, while the Methods give more blocks during. The "false-alarm" rates come out at 0.48 to 1.0.
  - The file also has no session column.
- **Major:**
  - In the four ROC files, the cue-ipsi flag column is an exact copy of the cue-contra column.
  - The paper's Figure 3, every figure supplement and all trial-level data are missing.
  - The correlation values have no pair, epoch or cue labels, and their counts are 5.0 to 5.1 times the paper's pair counts.
- **Minor:**
  - Classifier panels G and L are swapped.
  - Three figure3 readmes describe the wrong population, and figure4 panel D has no readme.
  - The figure2 readme gives the interval array's dimensions in the wrong order.

**Assumptions:**
- **Behavior labels:** the before/during labels are swapped and x counts correct responses. All three readings are shown in the notebook. This choice is what the fig1 outcomes rest on.
- **Session matching:** sessions are matched by row position within each condition group.
- **Classifier regression:** it fits each rate as a binomial proportion of one trial.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How was the logistic regression on classifier rates specified? Its interaction tStat of 2.2681 is not recovered here; this attempt finds 0.52.
- How were the skewness bootstrap intervals formed? The paper's are narrower than what resampling the deposited ROC areas gives.

**Questions to a reader:** none.

## 3. Where the protocol was unclear or did not fit

1. **Deposited intermediate results:** the protocol assumes raw data. When the dataset holds only the paper's own results (flags, ROC areas, classifier outputs), it does not say whether testing on them counts. I tested on them and recorded a deviation on each claim.
2. **Claims tested only in part:** methods-unit-counts and fig3s1 could be tested only in part because data are absent. "Partially reproduced" is defined as a weaker effect, which is not quite this case. I used partially reproduced and explained it in the notes.
3. **Measured values:** `measured` must have one value per expected value, with no nulls. Where some values cannot be measured, I left the field out and gave the numbers in the notes.
4. **Severity:** "Labels that say the opposite" is listed as critical, but there is also the rule "at most major when the data could not settle it". The phase-label finding sits between the two. I rated it critical and gave my reasons.
5. **Readings that cannot run:** some criteria name readings the deposit cannot run (the two ROC-interval readings, across-epoch ROC areas). I ran what was possible and said so in each claim.
6. **Clock check:** the dataset has no time series, so no data stream could be checked against trial events. I said so in the notebook.

## 4. Runtime and failures

- The run took about 70 minutes in all. The notebook takes 14 minutes, over the ten-minute aim, mostly the stable-distribution fits and 10000 refits under five seeds.
- One `less` call to read the persisted output was denied for needing approval; I read the file another way.
- One run of `entry.py` failed because the wrong Python environment was active; I re-ran it in the right one.

## End of run

70 turns, 66 minutes, $6.40 at API prices, result: success.
