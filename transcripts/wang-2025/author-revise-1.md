# wang-2025 · author-revise-1 · run 49103045247

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/wang-2025 transcripts/wang-2025 paper questions 2>&1 | head -50; wc -l docs/protocol.md transcripts/wang-2025/verifier-1-report.md
```

```
Sun Dec 13 11:29:57 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 64 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/wang-2025/verifier-1-report.md"
}
```

```
1	**A. Outcomes**
2	
3	The claims file has 30 claims. The notebook tests 3 of them and treats the other 27 as blocked.
4	
5	| Claim | My outcome | Reason |
6	|---|---|---|
7	| link-authors-deposit | reproduced | Cell 11: all 16 of 16 areas have at least one annotation name in the dataset. Cell 12: all 106 of 106 deposit sessions match a dataset file, 106 distinct files, and every one of the 101 days has as many files as named sessions. |
8	| data-scale | reproduced | Cell 16: in all 174 sessions there are 69,453 `classification`="good" units (46,658 above 2 Hz), spread over 13 major divisions with ALM counted apart. That passes the criterion, which accepts either the pre- or post-2 Hz count. The result depends on the reading: the paper's 106 sessions with the `classification` label give only 42,259 (they pass only with `unit_quality`), and the 71 sessions with video in the newest version fail both the unit count and the structure count. |
9	| fig6e-marker-clustering | partially_reproduced | Cell 20: clustering by mouse is significant in all 20 runs (p = 0/1000). The null mean is 1.03–1.06, against the paper's 1.05 ± 0.54. Both kinds of mice occur (3–4 "nose" mice, 5–7 "jaw" mice). But the CH score is 6.3–10.8 in every combination of decoder reading, AUC kind and seed, so it is never within 12.57 ± 1.257. |
10	| fig2b-medulla-vs-midbrain, fig2b-area-ordering, edfig3-epochs, fig2e-method-improvement, fig2-ordering-across-methods, edfig1-reliable-unpredicted | blocked (data_missing) | The pinned version holds no video: I checked the API, and 0 of 174 assets are `+image`. Version 0.231012.2129 has 71 video files, which cover only 34 of the paper's 106 sessions (cell 8). The end-to-end network and the embedding need raw video. |
11	| fig3-thalamus-nonuniform, fig3e-nearest-neighbor, fig3f-thalamic-nuclei, thalamus-ev-not-rate, supfig2-noise-injection | blocked (data_missing) | The neuron set needs embedding explained variance above 0.01, and the embedding cannot be built
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md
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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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

**Agent calls Bash**

```bash
ls attempts | grep wang; ls -la entries/wang-2025 executed/wang-2025 transcripts/wang-2025; cat entries/wang-2025/entry.yaml; wc -l entries/wang-2025/map_video.py attempts/wang-2025-02.yaml claims/wang-2025.yaml
```

```
wang-2019-01.yaml
wang-2021-01.yaml
wang-2024-01.yaml
wang-2025-02.yaml
entries/wang-2025:
total 172
drwxr-xr-x   2 runner runner  4096 Dec 13 11:19 .
drwxr-xr-x 428 runner runner 20480 Dec 13 11:19 ..
-rw-r--r--   1 runner runner  3025 Dec 13 11:19 README.md
-rw-r--r--   1 runner runner  1216 Dec 13 11:19 entry.yaml
-rw-r--r--   1 runner runner 16228 Dec 13 11:19 map_video.py
-rw-r--r--   1 runner runner 41779 Dec 13 11:19 reproduce_wang_2025.ipynb
-rw-r--r--   1 runner runner    74 Dec 13 11:19 requirements.in
-rw-r--r--   1 runner runner 76792 Dec 13 11:19 requirements.lock.txt

executed/wang-2025:
total 136
drwxr-xr-x 3 runner runner   4096 Dec 13 11:04 .
drwxr-xr-x 3 runner runner   4096 Dec 13 11:29 ..
-rw-r--r-- 1 runner runner    313 Dec 13 11:04 .clean-run.json
[... 42 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2025-02.yaml"
}
```

```
1	schema_version: 3
2	id: wang-2025-02
3	datasets:
4	- archive: dandi
5	  id: '000363'
6	  version: 0.230822.0128
7	  doi: 10.48324/dandi.000363/0.230822.0128
8	  relation: reuses
9	paper: doi:10.1038/s41593-025-02114-x
10	date: '2026-12-13'
11	entry: wang-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 516 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/wang-2025/map_video.py"
}
```

```
1	"""Loading and measures for Wang et al. (2025) on DANDI:000363 (Mesoscale Activity Map Dataset).
2	
3	Paper: Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide
4	analysis reveals movement encoding structured across and within brain areas", Nature
5	Neuroscience, doi:10.1038/s41593-025-02114-x.
6	
7	Every file is streamed from the archive (remfile + h5py); nothing is written to disk.
8	
9	Where each parameter comes from:
10	- VERSION, 0.230822.0128: the version the paper cites (Data availability, "publicly available
11	  via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128").
12	- VIDEO_VERSION, 0.231012.2129: the newest published version, the only one with the raw video;
13	  used only to measure how long reading the video would take (no claim's result uses it).
14	- Trial exclusions (photoinhibition, free water, early licks, no response): Methods, Trial
15	  selection and cross-validation, "trials with photoinhibition, water administration regardless
16	  of the animals' choice (free water trials), early licks and trials where the animal ignores the
17	  lick-spouts. These were excluded from all analyses." Free water is read from both the
18	  `free_water` and the `auto_water` columns (assumption: the files' two columns for water given
19	  without a choice; neither has a description).
20	- Correct trials only and 20-fold stratified cross-validation for behavioural prediction:
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python -c "
import json;nb=json.load(open('reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type'],c['metadata'].get('tags'))
  print(''.join(c['source'])[:3000])
"
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e3b457e4-37fb-4b2b-aec7-18bb76ddc571/tool-results/bqbyc7tzs.txt

Preview (first 2KB):
===== 0 markdown []
# Wang et al. (2025) on DANDI:000363

Paper. Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide analysis reveals movement encoding structured across and within brain areas", *Nature Neuroscience*, doi:10.1038/s41593-025-02114-x. The claims file (`claims/wang-2025.yaml`) was written from the version of record with its Methods, Extended Data legends and Supplementary Information, and from the paper's code (github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624).

Dataset. DANDI:000363, Mesoscale Activity Map Dataset, pinned at version 0.230822.0128 (doi:10.48324/dandi.000363/0.230822.0128). This is the version the paper cites in its Data availability statement ("publicly available via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128"), so the protocol pins it. The newest published version, 0.231012.2129, holds the same 174 sessions and adds the raw video (ImageSeries) to 71 of them. No tested claim uses the video. The notebook reads that version only to list which sessions have video and to time how long reading it would take (section "Video").

Outside inputs. The authors' processed-data deposit on Zenodo (doi:10.5281/zenodo.16740783), read by range requests without downloading the archive. Three members are used: `area2anno.json` (the paper's grouping of CCF annotation names into areas), `cal4cat-delay.pickle` (the 106 session names of Figs. 6 and 7) and `mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx` (the Allen hierarchy the code uses). They supply only labels and session names. Every measurement comes from the dataset.

| Claim | Tested here |
|---|---|
| link-authors-deposit | tested |
| data-scale | tested |
| fig6e-marker-clustering | t
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e3b457e4-37fb-4b2b-aec7-18bb76ddc571/tool-results/bqbyc7tzs.txt"
}
```

```
1	===== 0 markdown []
2	# Wang et al. (2025) on DANDI:000363
3	
4	Paper. Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide analysis reveals movement encoding structured across and within brain areas", *Nature Neuroscience*, doi:10.1038/s41593-025-02114-x. The claims file (`claims/wang-2025.yaml`) was written from the version of record with its Methods, Extended Data legends and Supplementary Information, and from the paper's code (github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624).
5	
6	Dataset. DANDI:000363, Mesoscale Activity Map Dataset, pinned at version 0.230822.0128 (doi:10.48324/dandi.000363/0.230822.0128). This is the version the paper cites in its Data availability statement ("publicly available via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128"), so the protocol pins it. The newest published version, 0.231012.2129, holds the same 174 sessions and adds the raw video (ImageSeries) to 71 of them. No tested claim uses the video. The notebook reads that version only to list which sessions have video and to time how long reading it would take (section "Video").
7	
8	Outside inputs. The authors' processed-data deposit on Zenodo (doi:10.5281/zenodo.16740783), read by range requests without downloading the archive. Three members are used: `area2anno.json` (the paper's grouping of CCF annotation names into areas), `cal4cat-delay.pickle` (the 106 session names of Figs. 6 and 7) and `mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx` (the Allen hierarchy the code uses). They supply only labels and session names. Every measurement comes from the dataset.
9	
10	| Claim | Tested here |
11	|---|---|
12	| link-authors-deposit | tested |
13	| data-scale | tested |
14	| fig6e-marker-clustering | tested (jaw and nose markers only) |
15	| fig2b-medulla-vs-midbrain, fig2b-area-ordering, edfig3-epochs, fig2e-method-improvement, fig2-ordering-across-methods, edfig1-reliable-unpredicted | blocked: 
[... 372 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/wang-2025/reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code': continue
  print('=====',i,c['metadata'].get('tags'))
  for o in c.get('outputs',[]):
    t=o.get('text') or o.get('data',{}).get('text/plain','')
    print(''.join(t)[:2500])
"; cat executed/wang-2025/result.json executed/wang-2025/.clean-run.json
```

```
===== 1 []
dataset 000363 version 0.230822.0128 | video version read for timing only: 0.231012.2129

===== 3 []
read 174 files in 403 s

===== 4 ['sanity']
files 174 | total size 53.6 GB
subjects (subject_id) 28 | mice (subject description) 28
sessions per mouse {'SC011': 8, 'SC013': 5, 'SC015': 4, 'SC016': 4, 'SC017': 5, 'SC022': 5, 'SC023': 6, 'SC026': 4, 'SC027': 6, 'SC030': 4, 'SC031': 3, 'SC032': 4, 'SC033': 4, 'SC035': 4, 'SC038': 10, 'SC043': 6, 'SC045': 7, 'SC048': 9, 'SC049': 7, 'SC050': 7, 'SC052': 9, 'SC053': 10, 'SC060': 6, 'SC061': 6, 'SC064': 9, 'SC065': 9, 'SC066': 7, 'SC067': 6}
trials 94990 by outcome {'ignore': 14095, 'hit': 65254, 'miss': 15641} | flagged: {'early lick': 10805, 'photoinhibition': 18588, 'free_water': 2450, 'auto_water': 1339}
task values Counter({'audio delay': 94990})
instruction values Counter({'right': 48913, 'left': 46077})
correct trials kept per session: min 36, median 255, max 502
units 272227 | classification {'unlabelled': 200922, 'good': 69453, 'nan': 1852} | unit_quality {'multi': 117279, 'good': 154948}
annotation present, by classification {('unlabelled', False): 200922, ('good', True): 69453, ('nan', True): 1852}
avg_firing_rate (Hz): min 0.000174, median 2.29, max 217, NaN 0
electrode CCF x, y, z (um): ranges [(1320, 9960), (340, 7480), (1940, 12840)]
probe targets [('left ALM', 108), ('right ALM', 103), ('left Midbrain', 68), ('right Midbrain', 68), ('right Striatum', 57), ('left Striatum', 54), ('left Thalamus', 45), ('right Thalamus', 36), ('right Medulla', 24), ('left Medulla', 23), ('left ECT', 18), ('right ECT', 14), ('left BLA', 9), ('right BLA', 8)]
tracking series sets Counter({('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking'): 147, ('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking', 'Camera0_side_WhiskerTracking_whisker'): 20, ('Camera0_side_JawTracking', 'Camera0_side_LickPortTracking', 'Camera0_side_NoseTracking', 'Camera0_side_T
[... 166 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "id: \|google\|drive\|Drive" claims/wang-2025.yaml | head -60; sed -n 1,80p claims/wang-2025.yaml
```

```
63:# into areas) and go-cue aligned single-trial autoencoder embeddings (a Google Drive folder linked
91:- id: link-authors-deposit
106:- id: data-scale
121:- id: fig2b-medulla-vs-midbrain
157:- id: fig2b-area-ordering
231:- id: edfig3-epochs
298:- id: fig2e-method-improvement
358:- id: fig2-ordering-across-methods
373:- id: edfig1-reliable-unpredicted
394:- id: fig3-thalamus-nonuniform
412:- id: fig3e-nearest-neighbor
432:- id: fig3f-thalamic-nuclei
470:- id: thalamus-ev-not-rate
499:- id: supfig2-noise-injection
515:- id: fig4b-medulla-leads
534:- id: edfig6-offset-ev-correlation
615:- id: fig5a-somatosensory-vs-alm
654:- id: fig5b-po-vs-vm
687:- id: fig5c-pretectal-vs-scm
720:- id: fig5-significant-offsets
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 760,884p claims/wang-2025.yaml
```

```
- id: fig6a-choice-from-video
  statement: Single-trial choice can be decoded from video; at chance before the sample epoch (AUC
    0.51), above chance in the sample and delay epochs (0.66) before any instructed movement, and
    near perfect after the go cue (0.99).
  source: Results, Analyzing and interpreting uninstructed movements, paragraph 1; Figure 6a,b
  quote: We found that before the sample epoch, predictions of choice were at chance (area under the
    curve (AUC) of receiver operating characteristic (ROC) was 0.51 ± 0.06 s.d., n = 106 sessions
    ... In the sample and delay epochs, the mean AUC increased significantly (0.66 ± 0.12 s.d., n =
    106 sessions ... (0.99 ± 0.01 s.d., n = 106 sessions, mean AUC ROC of the second half of response
    epoch)
  expected:
  - quantity: AUC before sample epoch, mean over sessions
    value: 0.51
    tolerance: 0.06
  - quantity: AUC, second half of sample epoch and delay epoch, mean over sessions
    value: 0.66
    tolerance: 0.12
  - quantity: AUC, second half of response epoch, mean over sessions
    value: 0.99
    tolerance: 0.01
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; date -u; time ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, pickletools, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
for i in dep.infolist():
    if 'auc' in i.filename.lower() or 'cal4cat' in i.filename or i.filename.count('/')<2: print(i.filename, i.file_size)
cal = pickle.loads(dep.read('cal4cat-delay.pickle'))
k=list(cal)[0]; v=cal[k]
print(k, type(v), list(v.keys()) if hasattr(v,'keys') else None)
for kk,vv in v.items():
    print(kk, type(vv), (list(vv.keys())[:10] if hasattr(vv,'keys') else getattr(vv,'shape',None)))
    if hasattr(vv,'keys'):
        for a,b in list(vv.items())[:3]: print('   ',a,type(b),getattr(b,'shape',None), b[:10] if hasattr(b,'__getitem__') else b)
"
```

```
Sun Dec 13 11:30:43 UTC 2026
area2anno.json 23875
auc_analysis.pickle 2086689482
auc_delay_data_new.pickle 13576659
cal4cat-delay.pickle 1239204
combined_methods_r2_new.pickle 14287412
e2e_saliency_map_session_goode2e_bad_other.pickle 2151902
example_e2e_data.pickle 759798695
example_e2e_data_response.pickle 220532850
example_images.npy 268928
fig6_example_jaw_data.pickle 519414
fig6_example_marker.pickle 4908782
fig6_example_neurons.pickle 83872721
mousebrainontology_2.csv 51129
mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx 52852
nn_and_shuffle_r2_thalamus_subnuclei_new.pkl 57038217
r2_embed_cv_timeshift_long.pkl 1279396661
s1_like_neuron_fr.pkl 281878705
SC035_20200108_right_Medulla.pickle 217412832
session_latents.pkl 91290039
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, numpy as np, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
cal = pickle.loads(dep.read('cal4cat-delay.pickle'))
for k in ['SC026_080519','SC065_050621']:
  v=cal[k]
  print(k)
  for kk in ['gh','baFull','ba']:
    x=v[kk]; print(' ',kk,len(x),[ (type(e).__name__, getattr(e,'shape',None)) for e in x[:4]])
  S=v['samp']; tot=sum(m.astype(int) for m in S.values()); print('  samp sums',{a:int(b.sum()) for a,b in S.items()}, 'overlap max',tot.max(),'covered',int((tot>0).sum()))
assets=mv.list_assets()
import re
for want in ['SC026','SC065']:
  pass
" 2>&1 | head -40
```

```
SC026_080519
  gh 465 [('str', None), ('str', None), ('str', None), ('str', None)]
  baFull 465 [('str', None), ('str', None), ('str', None), ('str', None)]
  ba 465 [('str', None), ('str', None), ('str', None), ('str', None)]
  samp sums {(0, 0): 80, (0, 1): 46, (1, 0): 43, (1, 1): 132} overlap max 1 covered 301
SC065_050621
  gh 425 [('str', None), ('str', None), ('str', None), ('str', None)]
  baFull 425 [('str', None), ('str', None), ('str', None), ('str', None)]
  ba 425 [('str', None), ('str', None), ('str', None), ('str', None)]
  samp sums {(0, 0): 65, (0, 1): 59, (1, 0): 48, (1, 1): 72} overlap max 1 covered 244
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
cal = pickle.loads(dep.read('cal4cat-delay.pickle'))
v=cal['SC065_050621']
for kk in ['gh','baFull','ba']: print(kk, collections.Counter(v[kk]).most_common(8), v[kk][:12])
a=[m for m in mv.list_assets() if 'sub-484674_ses-20210506T174036' in m['path']][0]
m=mv.session_meta(a); tr=m['trials']
print(len(tr['outcome']), collections.Counter(tr['outcome']))
ok=mv.good_trials(tr); print('good',ok.sum(), collections.Counter(np.array(tr['outcome'])[ok]))
print(collections.Counter(zip(np.array(tr['outcome'])[ok], np.array(tr['trial_instruction'])[ok])))
print('free',sum(tr['free_water']),sum(tr['auto_water']), 'early', collections.Counter(tr['early_lick']))
"
```

```
gh [('SC065_050621-629-25000-a3-rightStriatum', 135), ('SC065_050621-629-25000-a4-rightOrbital', 126), ('SC065_050621-629-25000-a2-rightMidbrain', 115), ('SC065_050621-629-25000-a6-rightCorticalSubplate', 49)] ['SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate', 'SC065_050621-629-25000-a6-rightCorticalSubplate']
baFull [('rightStriatum', 135), ('rightOrbital', 126), ('rightMidbrain', 115), ('rightCorticalSubplate', 49)] ['rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate', 'rightCorticalSubplate']
ba [('Striatum', 135), ('Orbital', 126), ('Midbrain', 115), ('CorticalSubplate', 49)] ['CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate', 'CorticalSubplate']
545 Counter({'hit': 453, 'ignore': 58, 'miss': 34})
good 286 Counter({np.str_('hit'): 276, np.str_('miss'): 10})
Counter({(np.str_('hit'), np.str_('right')): 138, (np.str_('hit'), np.str_('left')): 138, (np.str_('miss'), np.str_('left')): 5, (np.str_('miss'), np.str_('right')): 5})
free 27 2 early Counter({'no early': 449, 'early': 96})
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, pickletools, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
for fn in ['auc_delay_data_new.pickle','all_session_delay_choice_selectivity_data_withAUC.pkl']:
  raw=dep.read(fn)
  globs = {arg for op, arg, pos in pickletools.genops(raw) if op.name in ('GLOBAL', 'STACK_GLOBAL')}
  print(fn, globs)
" 2>&1 | tail -5
```

```
auc_delay_data_new.pickle {'numpy.core.multiarray _reconstruct', 'numpy ndarray', 'numpy dtype'}
all_session_delay_choice_selectivity_data_withAUC.pkl {'numpy.core.multiarray _reconstruct', 'numpy ndarray', 'numpy dtype'}
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
def show(x, ind='', depth=0):
    if depth>4: return
    if isinstance(x, dict):
        ks=list(x.keys()); print(ind+'dict', len(ks), ks[:8])
        for k in ks[:2]: print(ind+' key',repr(k)); show(x[k], ind+'   ', depth+1)
    elif isinstance(x,(list,tuple)):
        print(ind+type(x).__name__, len(x)); 
        if len(x): show(x[0], ind+'   ', depth+1)
    elif isinstance(x,np.ndarray): print(ind+'arr',x.shape,x.dtype, x.ravel()[:6])
    else: print(ind+repr(x)[:100])
for fn in ['auc_delay_data_new.pickle','all_session_delay_choice_selectivity_data_withAUC.pkl']:
  print('#####',fn); show(pickle.loads(dep.read(fn)))
"
```

```
##### auc_delay_data_new.pickle
dict 9 ['motor_type_auc_test', 'motor_type_auc_train', 'trial_type_auc_test', 'trial_type_auc_train', 'ccf_unit_ids', 'ccf_labels', 'ccf_coords', 'session_names']
 key 'motor_type_auc_test'
   arr (34196,) float64 [0.46998016 0.55524058 0.54906746 0.50421379 0.55021577 0.44812996]
 key 'motor_type_auc_train'
   arr (34196,) float64 [0.48971884 0.55420548 0.53999395 0.53734452 0.55758923 0.52434294]
##### all_session_delay_choice_selectivity_data_withAUC.pkl
dict 11 ['session_names', 'd_primes', 'd_primes_raw', 'mean_diffs', 'mean_diffs_raw', 'aucs', 'aucs_raw', 'ccf_coords']
 key 'session_names'
   arr (41284,) <U17 ['SC035_20200107_33' 'SC035_20200107_33' 'SC035_20200107_33'
 'SC035_20200107_33' 'SC035_20200107_33' 'SC035_20200107_33']
 key 'd_primes'
   arr (41284,) float64 [ 0.01134877 -0.05092371  0.32746665 -0.41604807  0.13903465  0.84978822]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, pickletools, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
def show(x, ind='', depth=0):
    if depth>3: return
    if isinstance(x, dict):
        ks=list(x.keys()); print(ind+'dict', len(ks), ks[:12])
        for k in ks[:3]: print(ind+' key',repr(k)); show(x[k], ind+'   ', depth+1)
    elif isinstance(x,(list,tuple)):
        print(ind+type(x).__name__, len(x)); 
        if len(x): show(x[0], ind+'   ', depth+1)
    elif isinstance(x,np.ndarray): print(ind+'arr',x.shape,x.dtype, x.ravel()[:6])
    else: print(ind+repr(x)[:100])
for fn in ['fig6_example_marker.pickle','fig6_example_jaw_data.pickle']:
  raw=dep.read(fn)
  globs = {arg for op, arg, pos in pickletools.genops(raw) if op.name in ('GLOBAL', 'STACK_GLOBAL')}
  print('#####',fn, globs)
  if all(g and g.startswith('numpy') for g in globs): show(pickle.loads(raw))
"
```

```
##### fig6_example_marker.pickle {None}
##### fig6_example_jaw_data.pickle {None}
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, io, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        print('  needs', mod, name)
        if mod.startswith('numpy') or (mod=='collections' and name=='OrderedDict'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
def show(x, ind='', depth=0):
    if depth>3: return
    if isinstance(x, dict):
        ks=list(x.keys()); print(ind+'dict', len(ks), ks[:12])
        for k in ks[:3]: print(ind+' key',repr(k)); show(x[k], ind+'   ', depth+1)
    elif isinstance(x,(list,tuple)):
        print(ind+type(x).__name__, len(x)); 
        if len(x): show(x[0], ind+'   ', depth+1)
    elif isinstance(x,np.ndarray): print(ind+'arr',x.shape,x.dtype, x.ravel()[:6])
    else: print(ind+repr(x)[:100])
for fn in ['fig6_example_marker.pickle','fig6_example_jaw_data.pickle']:
  print('#####',fn)
  try: show(U(io.BytesIO(dep.read(fn))).load())
  except Exception as e: print('ERR',e)
"
```

```
##### fig6_example_marker.pickle
  needs numpy.core.multiarray _reconstruct
  needs numpy ndarray
  needs numpy dtype
dict 1 [1]
 key 1
   dict 5 ['session_name', 'marker_name', 'marker', 'tt', 'trial_type_info']
    key 'session_name'
      'SC043_20200925_27'
    key 'marker_name'
      'jaw height'
    key 'marker'
      arr (1324, 461) float64 [81.51660057 82.7075805  81.91680966 82.30568518 82.73076602 82.70040254]
##### fig6_example_jaw_data.pickle
  needs numpy.core.multiarray _reconstruct
  needs numpy ndarray
  needs numpy dtype
dict 5 ['session_name', 'marker_data_mean', 'marker_data_sem', 'marker_time', 'groups']
 key 'session_name'
   'SC043_20200925_27'
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, io, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('numpy'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
d=U(io.BytesIO(dep.read('fig6_example_marker.pickle'))).load()[1]
print('tt', np.asarray(d['tt']).shape, np.asarray(d['tt'])[[0,1,-1]])
ti=d['trial_type_info']; print(type(ti))
if isinstance(ti,dict):
  for k,v in ti.items(): print(k, type(v), getattr(v,'shape',None), np.asarray(v).ravel()[:20], (np.unique(v, return_counts=True) if np.asarray(v).dtype!=object and np.asarray(v).size<5000 else ''))
else: print(np.asarray(ti).shape, ti[:20] if hasattr(ti,'__getitem__') else ti)
mk=d['marker']; print('marker nan frac', np.isnan(mk).mean(), np.nanmean(mk), np.nanstd(mk))
j=U(io.BytesIO(dep.read('fig6_example_jaw_data.pickle'))).load()
print('time', np.asarray(j['marker_time']).shape, np.asarray(j['marker_time'])[[0,-1]])
print('groups', j['groups'])
print('means over time per col per group', np.nanmean(j['marker_data_mean'],axis=1).round(1))
"
```

```
tt (1324,) [-3.     -2.9966  1.4982]
<class 'dict'>
uids <class 'numpy.ndarray'> (152,) ['SC-SC043-20200925-426' 'SC-SC043-20200925-28' 'SC-SC043-20200925-108'
 'SC-SC043-20200925-189' 'SC-SC043-20200925-116' 'SC-SC043-20200925-67'
 'SC-SC043-20200925-78' 'SC-SC043-20200925-274' 'SC-SC043-20200925-225'
 'SC-SC043-20200925-107' 'SC-SC043-20200925-74' 'SC-SC043-20200925-310'
 'SC-SC043-20200925-46' 'SC-SC043-20200925-25' 'SC-SC043-20200925-201'
 'SC-SC043-20200925-100' 'SC-SC043-20200925-58' 'SC-SC043-20200925-427'
 'SC-SC043-20200925-160' 'SC-SC043-20200925-435'] (array(['SC-SC043-20200925-100', 'SC-SC043-20200925-102',
       'SC-SC043-20200925-105', 'SC-SC043-20200925-106',
       'SC-SC043-20200925-107', 'SC-SC043-20200925-108',
       'SC-SC043-20200925-109', 'SC-SC043-20200925-110',
       'SC-SC043-20200925-111', 'SC-SC043-20200925-114',
       'SC-SC043-20200925-116', 'SC-SC043-20200925-117',
       'SC-SC043-20200925-118', 'SC-SC043-20200925-120',
       'SC-SC043-20200925-13', 'SC-SC043-20200925-137',
       'SC-SC043-20200925-140', 'SC-SC043-20200925-141',
       'SC-SC043-20200925-142', 'SC-SC043-20200925-144',
       'SC-SC043-20200925-146', 'SC-SC043-20200925-15',
       'SC-SC043-20200925-150', 'SC-SC043-20200925-152',
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, io, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('numpy'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
cal = U(io.BytesIO(dep.read('cal4cat-delay.pickle'))).load()
ks=[k for k in cal if k.startswith('SC043')]; print(ks)
for k in ks: print(k, len(next(iter(cal[k]['samp'].values()))), {a:int(b.sum()) for a,b in cal[k]['samp'].items()})
d=U(io.BytesIO(dep.read('fig6_example_marker.pickle'))).load()[1]
ti=d['trial_type_info']; print({a:int(b.sum()) for a,b in ti['trial_labels'][0].items()}, len(ti['trial_labels']))
assets=mv.list_assets()
a=[x for x in assets if 'SC043' in x['path'] or 'ses-20200925' in x['path']]; print([x['path'] for x in a])
m=mv.session_meta([x for x in a if 'ses-20200925' in x['path']][0]); tr=m['trials']
print(m['identifier'], len(tr['outcome']))
inds=np.sort(ti['trial_inds'])
oc=np.array(tr['outcome']); ok=mv.good_trials(tr); trialno=np.array(tr['trial'])
print('trial col first', trialno[:5])
print('outcome of authors trials', collections.Counter(oc[inds]), 'good', ok[inds].sum())
keep=np.flatnonzero(ok&(oc=='hit')); print('kept here', len(keep), 'authors', len(inds), 'authors not in kept', sorted(set(inds)-set(keep))[:20])
extra=sorted(set(keep)-set(inds)); print('kept here not authors', len(extra), extra[:60])
ins=np.array(tr['trial_instruction']); print('instr authors', collections.Counter(ins[inds]), 'kept', collections.Counter(ins[keep]))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 12, in <module>
    ti=d['trial_type_info']; print({a:int(b.sum()) for a,b in ti['trial_labels'][0].items()}, len(ti['trial_labels']))
                                                              ~~~~~~~~~~~~~~~~~~^^^
KeyError: 0
['SC043_092220', 'SC043_092320', 'SC043_092420', 'SC043_092520']
SC043_092220 220 {(0, 0): 78, (0, 1): 28, (1, 0): 15, (1, 1): 99}
SC043_092320 261 {(0, 0): 104, (0, 1): 15, (1, 0): 21, (1, 1): 121}
SC043_092420 374 {(0, 0): 132, (0, 1): 49, (1, 0): 60, (1, 1): 133}
SC043_092520 152 {(0, 0): 36, (0, 1): 29, (1, 0): 33, (1, 1): 54}
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, io, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('numpy'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
cal = U(io.BytesIO(dep.read('cal4cat-delay.pickle'))).load()
d=U(io.BytesIO(dep.read('fig6_example_marker.pickle'))).load()[1]
ti=d['trial_type_info']; print(type(ti['trial_labels']), getattr(ti['trial_labels'],'shape',None))
tl=ti['trial_labels'].item() if hasattr(ti['trial_labels'],'item') else ti['trial_labels']
print({a:int(b.sum()) for a,b in tl.items()})
same=all((tl[k]==cal['SC043_092520']['samp'][k]).all() for k in tl); print('labels equal cal4cat samp:', same)
assets=mv.list_assets()
a=[x for x in assets if 'ses-20200925' in x['path']]; print([x['path'] for x in a])
m=mv.session_meta(a[0]); tr=m['trials']
print(m['identifier'], m['mouse'], len(tr['outcome']))
inds=ti['trial_inds']
oc=np.array(tr['outcome']); ok=mv.good_trials(tr); trialno=np.array(tr['trial'])
print('trial col first', trialno[:5])
print('outcome of authors trials', collections.Counter(oc[inds]), 'good', ok[inds].sum())
keep=np.flatnonzero(ok&(oc=='hit')); print('kept here', len(keep), 'authors', len(inds), 'authors not in kept', sorted(set(inds)-set(keep))[:20])
extra=sorted(set(keep)-set(inds)); print('kept here not authors', len(extra), extra)
ins=np.array(tr['trial_instruction']); print('instr authors', collections.Counter(ins[inds]), 'kept', collections.Counter(ins[keep]))
# instruction vs label key
for k in tl: print(k, collections.Counter(ins[inds][tl[k]]))
"
```

```
<class 'dict'> None
{(0, 0): 36, (0, 1): 29, (1, 0): 33, (1, 1): 54}
labels equal cal4cat samp: True
['sub-479121/sub-479121_ses-20200925T153348_behavior+ecephys+ogen.nwb']
SC043_20200925_153348_s27 SC043 461
trial col first [1 2 3 4 5]
outcome of authors trials Counter({np.str_('hit'): 152}) good 144
kept here 171 authors 152 authors not in kept [np.int64(177), np.int64(188), np.int64(309), np.int64(361), np.int64(364), np.int64(370), np.int64(393), np.int64(403)]
kept here not authors 27 [np.int64(0), np.int64(1), np.int64(2), np.int64(3), np.int64(5), np.int64(6), np.int64(7), np.int64(8), np.int64(9), np.int64(10), np.int64(33), np.int64(54), np.int64(68), np.int64(71), np.int64(88), np.int64(114), np.int64(118), np.int64(130), np.int64(132), np.int64(150), np.int64(152), np.int64(194), np.int64(212), np.int64(214), np.int64(217), np.int64(271), np.int64(382)]
instr authors Counter({np.str_('right'): 87, np.str_('left'): 65}) kept Counter({np.str_('right'): 99, np.str_('left'): 72})
(0, 0) Counter({np.str_('left'): 36})
(0, 1) Counter({np.str_('left'): 29})
(1, 0) Counter({np.str_('right'): 33})
(1, 1) Counter({np.str_('right'): 54})
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, io, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('numpy'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
d=U(io.BytesIO(dep.read('fig6_example_marker.pickle'))).load()[1]
inds=np.sort(d['trial_type_info']['trial_inds'])
a=[x for x in mv.list_assets() if 'ses-20200925' in x['path']][0]
m=mv.session_meta(a); tr=m['trials']
f=mv.open_nwb(a); go=mv.go_cues(f,tr)
st=np.array(tr['start_time'])
cols=['outcome','early_lick','photostim_onset','free_water','auto_water']
print('authors trials failing exclusions:')
ok=mv.good_trials(tr)
for i in inds[~ok[inds]]: print(i, [tr[c][i] for c in cols])
oc=np.array(tr['outcome']); keep=np.flatnonzero(ok&(oc=='hit'))
print('mine not authors:')
for i in sorted(set(keep)-set(inds)): print(i, [tr[c][i] for c in cols], 'go-start %.2f'%(go[i]-st[i]), 'dur %.2f'%(tr['stop_time'][i]-st[i]))
print('authors go-start range', np.nanmin(go[inds]-st[inds]), np.nanmax(go[inds]-st[inds]))
print('photostim values', collections.Counter(tr['photostim_onset']).most_common(6))
# marker in example: 461 trials x 1324 bins; compare jaw y from dataset for trial 12
mk=d['marker']; tt=np.asarray(d['tt'])
g=f['acquisition/BehavioralTimeSeries/Camera0_side_JawTracking']; ts=g['timestamps'][:]
for i in [12, 100]:
  a0,b0=np.searchsorted(ts,[go[i]-3, go[i]+1.5]); seg=g['data'][a0:b0]
  print('trial',i,'n frames',b0-a0,'dataset jaw x mean %.1f y mean %.1f'%(seg[:,0].mean(),seg[:,1].mean()),'| authors jaw height mean %.1f sd %.2f'%(mk[:,i].mean(), mk[:,i].std()), 'ds y sd %.2f x sd %.2f'%(seg[:,1].std(), seg[:,0].std()))
  n=min(len(seg),1324); print('  corr with y', np.corrcoef(mk[:n,i], seg[:n,1])[0,1], 'with x', np.corrcoef(mk[:n,i], seg[:n,0])[0,1])
"
```

```
authors trials failing exclusions:
177 ['hit', 'no early', 'N/A', 0, 1]
188 ['hit', 'no early', 'N/A', 0, 1]
309 ['hit', 'no early', 'N/A', 0, 1]
361 ['hit', 'no early', 'N/A', 0, 1]
364 ['hit', 'no early', 'N/A', 0, 1]
370 ['hit', 'no early', 'N/A', 0, 1]
393 ['hit', 'no early', 'N/A', 0, 1]
403 ['hit', 'no early', 'N/A', 0, 1]
mine not authors:
0 ['hit', 'no early', 'N/A', 0, 0] go-start 3.09 dur 4.93
1 ['hit', 'no early', 'N/A', 0, 0] go-start 3.24 dur 5.10
2 ['hit', 'no early', 'N/A', 0, 0] go-start 3.65 dur 5.53
3 ['hit', 'no early', 'N/A', 0, 0] go-start 3.03 dur 4.86
5 ['hit', 'no early', 'N/A', 0, 0] go-start 3.05 dur 4.86
6 ['hit', 'no early', 'N/A', 0, 0] go-start 3.26 dur 4.94
7 ['hit', 'no early', 'N/A', 0, 0] go-start 3.23 dur 4.93
8 ['hit', 'no early', 'N/A', 0, 0] go-start 3.05 dur 5.47
9 ['hit', 'no early', 'N/A', 0, 0] go-start 3.14 dur 5.05
10 ['hit', 'no early', 'N/A', 0, 0] go-start 3.85 dur 5.67
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import remfile, zipfile, pickle, io, numpy as np, collections, map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('numpy'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
d=U(io.BytesIO(dep.read('fig6_example_marker.pickle'))).load()[1]
inds=np.sort(d['trial_type_info']['trial_inds'])
a=[x for x in mv.list_assets() if 'ses-20200925' in x['path']][0]
m=mv.session_meta(a); tr=m['trials']
f=mv.open_nwb(a)
be=f['acquisition/BehavioralEvents']; print(list(be))
st=np.array(tr['start_time']); sp=np.array(tr['stop_time'])
def ev(name):
    e=be[name]['timestamps'][:]; out=np.full(len(st),np.nan); j=np.searchsorted(e,st)
    for i in range(len(st)):
        if j[i]<len(e) and e[j[i]]<sp[i]: out[i]=e[j[i]]
    return out
E={k:ev(k) for k in be if k.endswith('_times')}
go=E['go_start_times']
for k,v in E.items(): print(k, np.round(np.nanpercentile(go-v,[0,50,100]),3) )
ok=mv.good_trials(tr); oc=np.array(tr['outcome']); keep=np.flatnonzero(ok&(oc=='hit'))
for k in ['delay_start_times','sample_start_times']:
  if k in E:
    dl=go-E[k]
    print(k,'authors', np.round(np.unique(np.round(dl[inds],2)),2))
    print(k,'mine-not-authors', np.round(dl[sorted(set(keep)-set(inds))],2))
print([c for c in f['intervals/trials'].keys()])
"
```

```
executed/wang-2025/.venv/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1396: RuntimeWarning: All-NaN slice encountered
  return _nanquantile_unchecked(
['delay_start_times', 'delay_stop_times', 'go_start_times', 'go_stop_times', 'left_lick_times', 'photostim_start_times', 'photostim_stop_times', 'presample_start_times', 'presample_stop_times', 'right_lick_times', 'sample_start_times', 'sample_stop_times', 'trialend_start_times', 'trialend_stop_times']
delay_start_times [0.3  1.2  2.69]
delay_stop_times [0.    0.    2.662]
go_start_times [0. 0. 0.]
go_stop_times [-0.05 -0.05 -0.05]
left_lick_times [-1.652 -0.256  2.662]
photostim_start_times [0.499 0.5   0.5  ]
photostim_stop_times [-0.001 -0.     0.   ]
presample_start_times [1.63  2.644 4.123]
presample_stop_times [1.62  2.634 4.113]
right_lick_times [-1.342 -0.321  2.156]
sample_start_times [0.95  1.85  3.341]
sample_stop_times [0.3  1.2  2.69]
trialend_start_times [nan nan nan]
trialend_stop_times [nan nan nan]
delay_start_times authors [1.2]
delay_start_times mine-not-authors [1.2 1.2 1.8 1.2 1.2 1.2 1.2 1.2 1.2 1.8 1.8 1.8 1.8 0.3 0.3 1.8 0.3 1.8
 1.8 0.3 0.3 0.3 1.8 1.8 0.3 1.8 0.3]
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import numpy as np, collections, map_video as mv
a=[x for x in mv.list_assets() if 'ses-20200925' in x['path']][0]
f=mv.open_nwb(a); t=f['intervals/trials']
tp=t['task_protocol'][:]; print(collections.Counter(tp.tolist()), tp[:15])
for c in ['photostim_duration','photostim_power','trial_uid','task_protocol']: print(c, t[c].attrs.get('description'), t[c][:3])
"
```

```
Counter({1: 461}) [1 1 1 1 1 1 1 1 1 1 1 1 1 1 1]
photostim_duration calculated attribute [b'N/A' b'N/A' b'N/A']
photostim_power calculated attribute [b'N/A' b'N/A' b'N/A']
trial_uid unique across sessions/animals [1 2 3]
task_protocol task protocol [1 1 1]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/rules.py <<'EOF'
import remfile, zipfile, pickle, io, numpy as np, collections, sys, time, json
sys.path.insert(0,'.')
import map_video as mv
from concurrent.futures import ThreadPoolExecutor
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('numpy'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
cal = U(io.BytesIO(dep.read('cal4cat-delay.pickle'))).load()
assets=mv.list_assets()
def ident_of(a):
    return a
def work(a):
    f=mv.open_nwb(a)
    mouse=mv._s(f['general/subject/description'][()]); start=mv._s(f['session_start_time'][()]); ident=mv._s(f['identifier'][()])
    t=f['intervals/trials']
    tr={c:[(mv._s(x) if t[c].dtype==object else x.item()) for x in t[c][:]] for c in ['start_time','stop_time','outcome','early_lick','trial_instruction','photostim_onset','free_water','auto_water']}
    st=np.array(tr['start_time']); sp=np.array(tr['stop_time'])
    be=f['acquisition/BehavioralEvents']
    def ev(name):
        e=be[name]['timestamps'][:]; out=np.full(len(st),np.nan); j=np.searchsorted(e,st)
        for i in range(len(st)):
            if j[i]<len(e) and e[j[i]]<sp[i]: out[i]=e[j[i]]
        return out
    go=ev('go_start_times'); dl=go-ev('delay_start_times'); sm=ev('delay_start_times')-ev('sample_start_times')
    ts=f['acquisition/BehavioralTimeSeries/Camera0_side_JawTracking/timestamps'][:]
    a0=np.searchsorted(ts,go-3); b0=np.searchsorted(ts,go+1.5)
    f.close()
    return dict(mouse=mouse,start=start,ident=ident,tr=tr,dl=dl.tolist(),sm=sm.tolist(),nfr=(b0-a0).tolist())
t0=time.time()
with ThreadPoolExecutor(8) as ex: res=list(ex.map(work, assets))
print('read', time.time()-t0)
pickle.dump(res, open(sys.argv[1],'wb'))
EOF
cd entries/wang-2025; date -u; ../../executed/wang-2025/.venv/bin/python $TMPDIR/w/rules.py $TMPDIR/w/res.pkl
```

```
Sun Dec 13 11:34:16 UTC 2026
read 455.06204652786255
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/an.py <<'EOF'
import pickle, io, zipfile, remfile, numpy as np, collections, re, sys
sys.path.insert(0,'.')
import map_video as mv
res=pickle.load(open(sys.argv[1],'rb'))
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('numpy'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
cal = U(io.BytesIO(dep.read('cal4cat-delay.pickle'))).load()
for r in res: r['name']=mv.session_name(r)
byname=collections.defaultdict(list)
for r in res: byname[r['name']].append(r)
def match(s):
    base="_".join(s.split("_")[:2]); c=byname.get(base,[])
    if len(c)>1 and re.search(r"_s\d+$", s): c=[m for m in c if m['ident'].endswith("_"+s.split("_")[-1])]
    return c[0] if len(c)==1 else None
rows=[]
for s in cal:
    r=match(s); tr=r['tr']
    oc=np.array(tr['outcome']); hit=oc=='hit'
    el=np.array(tr['early_lick'])!='early'; ph=np.array([p in ('N/A','','nan') for p in tr['photostim_onset']])
    fw=np.array(tr['free_water'])==0; aw=np.array(tr['auto_water'])==0
    dl=np.round(np.array(r['dl']),2); nfr=np.array(r['nfr'])
    ins=np.array(tr['trial_instruction'])
    S=cal[s]['samp']; dep_l=int(S[(0,0)].sum()+S[(0,1)].sum()); dep_r=int(S[(1,0)].sum()+S[(1,1)].sum())
    rules={'stated':hit&el&ph&fw&aw, 'noAW':hit&el&ph&fw, 'noAW+d1.2':hit&el&ph&fw&(dl==1.2), 'stated+d1.2':hit&el&ph&fw&aw&(dl==1.2),
           'noAW+d1.2+fr':hit&el&ph&fw&(dl==1.2)&(nfr>=1300)}
    row=dict(s=s,dep_l=dep_l,dep_r=dep_r)
    for k,m in rules.items(): row[k]=( int((m&(ins=='left')).sum()), int((m&(ins=='right')).sum()))
    row['firstkept']=int(np.flatnonzero(rules['noAW+d1.2'])[0])
    rows.append(row)
for k in ['stated','noAW','noAW+d1.2','stated+d1.2','noAW+d1.2+fr']:
    dl_=np.array([r[k][0]-r['dep_l'] for r in rows]); dr=np.array([r[k][1]-r['dep_r'] for r in rows]); tot=dl_+dr
    print(f"{k:15s} exact both {np.sum((dl_==0)&(dr==0))}/106, total diff min {tot.min()} med {np.median(tot)} max {tot.max()}, neg {np.sum(tot<0)}")
for r in rows[:20]: print(r['s'], r['dep_l'], r['dep_r'], r['noAW+d1.2'], r['noAW+d1.2+fr'], r['firstkept'])
EOF
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python $TMPDIR/w/an.py $TMPDIR/w/res.pkl
```

```
stated          exact both 0/106, total diff min 0 med 27.0 max 57, neg 0
noAW            exact both 0/106, total diff min 3 med 31.0 max 57, neg 0
noAW+d1.2       exact both 1/106, total diff min 0 med 4.5 max 10, neg 0
stated+d1.2     exact both 4/106, total diff min -15 med 3.0 max 9, neg 19
noAW+d1.2+fr    exact both 1/106, total diff min 0 med 4.5 max 10, neg 0
SC026_080519 126 175 (127, 177) (127, 177) 1
SC026_080619 157 186 (160, 189) (160, 189) 2
SC026_080819 190 255 (192, 258) (192, 258) 2
SC027_072919 177 121 (178, 124) (178, 124) 0
SC027_073019 179 130 (182, 135) (182, 135) 1
SC027_073119 131 121 (135, 125) (135, 125) 1
SC027_080119 155 142 (157, 144) (157, 144) 0
SC027_080319 167 125 (170, 127) (170, 127) 1
SC027_080419 139 85 (142, 86) (142, 86) 2
SC030_100319 89 143 (89, 144) (89, 144) 7
SC030_100419 115 115 (117, 117) (117, 117) 4
SC030_100519 181 167 (184, 171) (184, 171) 0
SC031_102119 74 80 (77, 81) (77, 81) 1
SC031_102319 69 102 (70, 103) (70, 103) 2
SC032_121819 71 106 (74, 108) (74, 108) 2
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/w/an.py <<'EOF'
print('---- drop first k trials')
for k in range(0,16):
    ex=0; diffs=[]
    for s in cal:
        r=match(s); tr=r['tr']; oc=np.array(tr['outcome'])
        m=(oc=='hit')&(np.array(tr['early_lick'])!='early')&np.array([p in ('N/A','','nan') for p in tr['photostim_onset']])&(np.array(tr['free_water'])==0)&(np.round(np.array(r['dl']),2)==1.2)
        m[:k]=False
        ins=np.array(tr['trial_instruction']); S=cal[s]['samp']
        d=(int((m&(ins=='left')).sum())-int(S[(0,0)].sum()+S[(0,1)].sum()), int((m&(ins=='right')).sum())-int(S[(1,0)].sum()+S[(1,1)].sum()))
        ex+= d==(0,0); diffs.append(sum(d))
    diffs=np.array(diffs); print(k, 'exact',ex, 'diff min',diffs.min(),'med',np.median(diffs),'max',diffs.max())
EOF
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python $TMPDIR/w/an.py $TMPDIR/w/res.pkl 2>&1 | tail -17
```

```
---- drop first k trials
0 exact 1 diff min 0 med 4.5 max 10
1 exact 2 diff min 0 med 4.0 max 9
2 exact 3 diff min 0 med 4.0 max 8
3 exact 6 diff min 0 med 3.0 max 7
4 exact 8 diff min 0 med 3.0 max 7
5 exact 9 diff min 0 med 3.0 max 6
6 exact 11 diff min 0 med 2.0 max 6
7 exact 18 diff min 0 med 2.0 max 6
8 exact 34 diff min 0 med 1.0 max 5
9 exact 49 diff min 0 med 1.0 max 4
10 exact 97 diff min 0 med 0.0 max 3
11 exact 54 diff min -1 med 0.0 max 2
12 exact 27 diff min -2 med -1.0 max 2
13 exact 17 diff min -3 med -1.0 max 1
14 exact 7 diff min -4 med -2.0 max 1
15 exact 4 diff min -5 med -2.0 max 1
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/an2.py <<'EOF'
exec(open(sys.argv[2]).read().split("rows=[]")[0]) if False else None
EOF
cat > $TMPDIR/w/an3.py <<'EOF'
import pickle, io, zipfile, remfile, numpy as np, collections, re, sys
sys.path.insert(0,'.')
import map_video as mv
res=pickle.load(open(sys.argv[1],'rb'))
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith('numpy'): return super().find_class(mod,name)
        raise pickle.UnpicklingError(mod+'.'+name)
cal = U(io.BytesIO(dep.read('cal4cat-delay.pickle'))).load()
for r in res: r['name']=mv.session_name(r)
byname=collections.defaultdict(list)
for r in res: byname[r['name']].append(r)
def match(s):
    base="_".join(s.split("_")[:2]); c=byname.get(base,[])
    if len(c)>1 and re.search(r"_s\d+$", s): c=[m for m in c if m['ident'].endswith("_"+s.split("_")[-1])]
    return c[0] if len(c)==1 else None
def rule(r):
    tr=r['tr']; oc=np.array(tr['outcome'])
    m=(oc=='hit')&(np.array(tr['early_lick'])!='early')&np.array([p in ('N/A','','nan') for p in tr['photostim_onset']])&(np.array(tr['free_water'])==0)&(np.round(np.array(r['dl']),2)==1.2)
    m[:10]=False; return m
d=U(io.BytesIO(dep.read('fig6_example_marker.pickle'))).load()[1]
inds=np.sort(d['trial_type_info']['trial_inds'])
m=rule(match('SC043_092520')); print('SC043 rule', m.sum(), 'authors', len(inds), 'identical', set(np.flatnonzero(m))==set(inds))
# label order check: samp masks index trials in time order?
ins=np.array(match('SC043_092520')['tr']['trial_instruction'])[np.flatnonzero(m)]
S=cal['SC043_092520']['samp']; lab=np.where(S[(1,0)]|S[(1,1)],'right','left'); print('order agrees', (lab==ins).all())
bad=0
for s in cal:
    r=match(s); m=rule(r); ins=np.array(r['tr']['trial_instruction'])[np.flatnonzero(m)]; S=cal[s]['samp']
    n=len(S[(0,0)])
    if n!=len(ins):
        print(s, 'rule',len(ins),'dep',n, 'nfr<1300 in rule set', int((np.array(r['nfr'])[np.flatnonzero(m)]<1320).sum()), 'ntrials', len(r['tr']['outcome']))
        continue
    lab=np.where(S[(1,0)]|S[(1,1)],'right','left'); bad+= not (lab==ins).all()
print('sessions with equal counts whose instruction sequence differs:', bad)
EOF
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python $TMPDIR/w/an3.py $TMPDIR/w/res.pkl
```

```
SC043 rule 152 authors 152 identical True
order agrees False
SC027_073119 rule 253 dep 252 nfr<1300 in rule set 0 ntrials 524
SC030_100419 rule 231 dep 230 nfr<1300 in rule set 0 ntrials 491
SC030_100519 rule 350 dep 348 nfr<1300 in rule set 0 ntrials 700
SC032_122019 rule 218 dep 217 nfr<1300 in rule set 0 ntrials 490
SC033_111519 rule 256 dep 255 nfr<1300 in rule set 0 ntrials 665
SC035_010720 rule 306 dep 305 nfr<1300 in rule set 0 ntrials 541
SC035_010820 rule 358 dep 355 nfr<1300 in rule set 0 ntrials 640
SC035_011020 rule 256 dep 255 nfr<1300 in rule set 0 ntrials 500
SC043_092420 rule 375 dep 374 nfr<1300 in rule set 0 ntrials 629
sessions with equal counts whose instruction sequence differs: 97
```

**Agent calls Bash**

```bash
cd  grep -n -i "occlu\|jaw height\|first 10\|delay dur\|five-sigma\|5-sigma\|15-dimensional\|Calinski" paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is one long line; I'll extract the relevant passages with a regex.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import re
t=open('paper/10.1038-s41593-025-02114-x.txt').read()
for pat in ['occlu','jaw height','15-dimensional','outliers','Calinski','0.65','single marker','delay epoch \(1','1.2 s','Trial selection']:
    for m in re.finditer(pat,t):
        print('##',pat,':',t[max(0,m.start()-400):m.end()+400].replace('\n',' '),'\n')
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 30 https://raw.githubusercontent.com/druckmann-lab/MapVideoAnalysis/7d276243db16db5af6da68a48de7720ef77007c2/README.md | grep -n -i -B2 -A2 "drive\|embedding" | head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 30 -o drive.html -w "%{http_code} %{size_download}\n" "https://drive.google.com/drive/folders/1E5l99q7pjoWSudbT4sf_zMwLsuzDEEeW?usp=sharing"; grep -o '<title>[^<]*' drive.html; grep -o '\.pkl\|\.pickle\|\.npy\|\.npz\|\.h5' drive.html | sort | uniq -c | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "
import re
t=open('drive.html',encoding='utf8',errors='ignore').read()
names=sorted(set(re.findall(r'([A-Za-z0-9_\-]+\.pkl)',t)))
print(len(names)); print(names[:10], names[-5:])
"
```

```
100
['SC026_20190805_21_aligned_embed.pkl', 'SC026_20190806_22_aligned_embed.pkl', 'SC026_20190808_23_aligned_embed.pkl', 'SC027_20190729_17_aligned_embed.pkl', 'SC027_20190730_18_aligned_embed.pkl', 'SC027_20190731_19_aligned_embed.pkl', 'SC027_20190801_20_aligned_embed.pkl', 'SC027_20190803_21_aligned_embed.pkl', 'SC027_20190804_22_aligned_embed.pkl', 'SC030_20191003_33_aligned_embed.pkl'] ['x22SC048_20201229_13_aligned_embed.pkl', 'x22SC048_20201230_14_aligned_embed.pkl', 'x22SC048_20201231_15_aligned_embed.pkl', 'x22SC048_20210101_16_aligned_embed.pkl', 'x22SC048_20210103_17_aligned_embed.pkl']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
p='map_video.py'; s=open(p).read()
old_doc='''- Time bins for the delay-epoch decoding: every 30th frame (100 ms) from -1.05 to -0.15 s, ten
  bins. A deviation for run time: the paper decodes at every 3.4 ms bin.
"""'''
new_doc='''- Time bins for the delay-epoch decoding: every 30th frame (100 ms) from -1.05 to -0.15 s, ten
  bins. A deviation for run time: the paper decodes at every 3.4 ms bin. The same 100 ms spacing
  is used for the pre-sample check (-2.75 to -2.05 s; sample onset is at -1.85 s in the code's
  epochs, claims file opening comment) and the response epoch (0.15 to 1.35 s).
- Marker coordinates: x and y of a marker (readings (a), (b)), or y alone (reading (c)). The
  Methods count one value per marker ("15-dimensional ... (3 markers times the 5 time points)",
  Prediction of neural activity using embedding or markers) and Fig. 7b uses "jaw height"; the
  deposit's example marker trace for Fig. 7b (fig6_example_marker.pickle, "jaw height") follows
  the dataset's y column (checked in the notebook).
- The authors' trial set (`authors_trials`): a reconstruction, checked in the notebook against the
  trial counts of the deposit's Fig. 6 and 7 trial groups (cal4cat-delay.pickle) and against the
  one session whose trial numbers the deposit gives (fig6_example_marker.pickle). It applies the
  stated exclusions except `auto_water`, keeps only trials with the 1.2 s delay the paper
  describes (Results, "a 1.2 s delay"; claims file opening comment), and leaves out the first 10
  trials of the session. The last two rules are not in the paper; they are read from the deposit.
"""'''
assert old_doc in s; s=s.replace(old_doc,new_doc)
old='''    m["trial_desc"] = {c: _s(t[c].attrs.get("description", "")) for c in cols}'''
new='''    m["trial_desc"] = {c: _s(t[c].attrs.get("description", "")) for c in cols}
    # delay duration of each trial: go cue minus delay onset, the events inside the trial
    be = f["acquisition/BehavioralEvents"]
    st, sp = np.array(m["trials"]["start_time"]), np.array(m["trials"]["stop_time"])
    ev = {}
    for k in ("go_start_times", "delay_start_times"):
        e = be[k]["timestamps"][:]
        j = np.searchsorted(e, st)
        ev[k] = np.array([e[j[i]] if j[i] < len(e) and e[j[i]] < sp[i] else np.nan for i in range(len(st))])
    m["delay_dur"] = (ev["go_start_times"] - ev["delay_start_times"]).tolist()'''
assert old in s; s=s.replace(old,new)
old='''    ok &= np.array(tr["auto_water"]) == 0
    return ok
'''
new='''    ok &= np.array(tr["auto_water"]) == 0
    return ok


def authors_trials(tr: dict, delay_dur, n_first: int = 10) -> np.ndarray:
    """Correct trials as the authors' deposit selects them (module docstring): the stated
    exclusions without `auto_water`, the 1.2 s delay only, and not the first `n_first` trials."""
    oc = np.array(tr["outcome"])
    ok = (oc == "hit") & (np.array(tr["early_lick"]) != "early")
    ok &= np.array([p in ("N/A", "", "nan") for p in tr["photostim_onset"]])
    ok &= np.array(tr["free_water"]) == 0
    ok &= np.round(np.array(delay_dur, dtype=float), 2) == 1.2
    ok[:n_first] = False
    return ok
'''
assert old in s; s=s.replace(old,new)
old='''    Returns an array (trials, len(rel_times), 2*half+1, 2): for each trial and each time bin, the
    x and y of the frame nearest to go + rel_time and of `half` frames on each side.
    Reads the timestamps and the samples of the trial windows only."""'''
new='''    Returns an array (trials, len(rel_times), 2*half+1, 2): for each trial and each time bin, the
    x and y of the first frame at or after go + rel_time (at most one 3.4 ms frame from the
    nearest) and of `half` frames on each side. Outliers are cleaned within each trial's window
    (from 50 ms before the first bin to 50 ms after the last), not across the session.
    Reads the timestamps and the samples of the trial windows only."""'''
assert old in s; s=s.replace(old,new)
old='''    Returns [w..., b]. Checked against scikit-learn in the notebook's data-check section."""'''
new='''    Returns [w..., b]. Checked against scikit-learn in the notebook (cell decoder-check)."""'''
assert old in s; s=s.replace(old,new)
old='''def _auc(y: np.ndarray, s: np.ndarray) -> float:'''
new='''def fit_logistic_multi(X: np.ndarray, y: np.ndarray, Cs, n_iter: int = 25) -> np.ndarray:
    """fit_logistic for several C at once (Newton's method run in parallel over C, the same
    objective and stopping rule). Returns an array (len(Cs), p + 1)."""
    n, p = X.shape
    Z = np.hstack([X, np.ones((n, 1))])
    k = len(Cs)
    beta = np.zeros((k, p + 1))
    R = np.zeros((k, p + 1, p + 1))
    for j, C in enumerate(Cs):
        R[j, :p, :p] = np.eye(p) / C
    R += 1e-9 * np.eye(p + 1)
    Rb = R - 1e-9 * np.eye(p + 1)
    done = np.zeros(k, bool)
    for _ in range(n_iter):
        mu = 1.0 / (1.0 + np.exp(-(Z @ beta.T)))          # n x k
        g = (Z.T @ (mu - y[:, None])).T + np.einsum("kij,kj->ki", Rb, beta)
        w = mu * (1 - mu)
        H = np.einsum("ni,nk,nj->kij", Z, w, Z) + R
        step = np.linalg.solve(H, g[..., None])[..., 0]
        step[done] = 0.0
        beta -= step
        done |= np.max(np.abs(step), axis=1) < 1e-8
        if done.all():
            break
    return beta


def _auc(y: np.ndarray, s: np.ndarray) -> float:'''
assert old in s; s=s.replace(old,new)
old='''    for tr, te in skf.split(X, y):
        for j, C in enumerate(C_GRID):
            b = fit_logistic(X[tr], y[tr], C)
            score[j] += _auc(y[te], X[te] @ b[:-1] + b[-1])
    return fit_logistic(X, y, C_GRID[int(np.argmax(score))])'''
new='''    for tr, te in skf.split(X, y):
        B = fit_logistic_multi(X[tr], y[tr], C_GRID)
        for j in range(len(C_GRID)):
            score[j] += _auc(y[te], X[te] @ B[j, :-1] + B[j, -1])
    return fit_logistic(X, y, C_GRID[int(np.argmax(score))])'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
p='map_video.py'; s=open(p).read()
i=s.index('# ---------------------------------------------------------------- per-session work for fig6e')
j=s.index('def tongue_clock')
k=s.index('def session_marker_aucs')
head=s[:i]; tc=s[j:k]
new_block='''# ---------------------------------------------------------------- per-session work for fig6e
DELAY_BINS = np.round(np.arange(DELAY_TRIM[0], DELAY_TRIM[1] + 1e-9, 0.1), 3)
PRESAMPLE_BINS = np.round(np.arange(-2.75, -2.05 + 1e-9, 0.1), 3)
RESPONSE_BINS = np.round(np.arange(0.15, 1.35 + 1e-9, 0.1), 3)
ALL_BINS = np.concatenate([PRESAMPLE_BINS, DELAY_BINS, RESPONSE_BINS])


'''
new_fn='''def _features(w: np.ndarray, b: int, reading: str) -> np.ndarray:
    """Features of one time bin. w: (trials, bins, 5 frames, x/y). (a) five frames, x and y;
    (b) the frame at t, x and y; (c) five frames, y only."""
    if reading == "a":
        return w[:, b].reshape(len(w), -1)
    if reading == "b":
        return w[:, b, 2, :]
    return w[:, b, :, 1]


def _session_auc(w, y, bins, reading, seed):
    """Mean over `bins` (indices into ALL_BINS) of the per-bin (pooled, per-fold) AUC."""
    per_bin = []
    for b in bins:
        X = _features(w, b, reading)
        ok = np.all(np.isfinite(X), axis=1)
        per_bin.append(decode_auc(X[ok], y[ok], seed=seed % (2**32)))
    return np.mean(per_bin, axis=0).tolist()


def session_marker_aucs(asset: dict, meta: dict, seeds: list[int], seed_response: int) -> dict:
    """Choice AUC from the jaw marker alone and the nose marker alone, for one session.

    Two trial sets: "S", correct trials after the paper's stated exclusions (good_trials), and
    "D", the authors' trial set as reconstructed from their deposit (authors_trials). Label: the
    instructed (= licked) direction. Delay epoch: readings (a), (b) and (c) of _features, each
    under every seed in `seeds` (the seed of the 20 outer folds and the inner folds). Pre-sample
    bins (chance check): reading (a), set D only (in set S the trials with 0.3 or 1.8 s delays have
    their sample epoch elsewhere), the first seed. Response epoch: reading (a), both sets,
    `seed_response`, whole (0.15 to 1.15 s) and second half (0.75 to 1.35 s). Each session value
    is the mean over the bins of the per-bin AUC, kept as (pooled out-of-fold AUC, mean of the
    per-fold AUCs)."""
    import warnings

    warnings.filterwarnings("ignore")
    f = open_nwb(asset)
    tr = meta["trials"]
    go = go_cues(f, tr)
    sets = {"S": good_trials(tr) & (np.array(tr["outcome"]) == "hit") & np.isfinite(go),
            "D": authors_trials(tr, meta["delay_dur"]) & np.isfinite(go)}
    union = sets["S"] | sets["D"]
    out = {"n_trials": {k: int(v.sum()) for k, v in sets.items()},
           "clock": tongue_clock(f, go[sets["S"]])}
    W = {nm: marker_windows(f, nm, go[union], ALL_BINS) for nm in ("Jaw", "Nose")}
    f.close()
    out["nan_frac"] = {nm: float(np.isnan(W[nm]).mean()) for nm in W}
    ins = np.array(tr["trial_instruction"])
    nP, nD = len(PRESAMPLE_BINS), len(DELAY_BINS)
    b_pre = list(range(nP))
    b_delay = list(range(nP, nP + nD))
    b_resp = list(range(nP + nD, len(ALL_BINS)))
    b_resp_whole = [b for b in b_resp if ALL_BINS[b] <= 1.15 + 1e-9]
    b_resp_half = [b for b in b_resp if ALL_BINS[b] >= 0.75 - 1e-9]
    res, pre, resp = {}, {}, {}
    for sname, mask in sets.items():
        sel = mask[union]
        y = (ins[mask] == "right").astype(int)
        out.setdefault("n_right", {})[sname] = int(y.sum())
        for nm, w in W.items():
            w = w[sel]
            for reading in ("a", "b", "c"):
                res[(sname, nm, reading)] = [_session_auc(w, y, b_delay, reading, s) for s in seeds]
            if sname == "D":
                pre[(sname, nm)] = _session_auc(w, y, b_pre, "a", seeds[0])
            per = [decode_auc(w[:, b].reshape(len(w), -1), y, seed=seed_response % (2**32)) for b in b_resp]
            per = dict(zip(b_resp, per))
            resp[(sname, nm, "whole")] = np.mean([per[b] for b in b_resp_whole], axis=0).tolist()
            resp[(sname, nm, "half")] = np.mean([per[b] for b in b_resp_half], axis=0).tolist()
    out["auc"], out["presample"], out["response"] = res, pre, resp
    return out
'''
s=head+new_block+tc+new_fn
open(p,'w').write(s)
EOF
grep -n "nan" map_video.py | head
```

```
150:        ev[k] = np.array([e[j[i]] if j[i] < len(e) and e[j[i]] < sp[i] else np.nan for i in range(len(st))])
177:    ok &= np.array([p in ("N/A", "", "nan") for p in tr["photostim_onset"]])
188:    ok &= np.array([p in ("N/A", "", "nan") for p in tr["photostim_onset"]])
200:    out = np.full(len(st), np.nan)
213:        mu, sd = np.nanmean(v), np.nanstd(v)
233:    out = np.full((len(go), len(rel_times), 2 * half + 1, 2), np.nan)
336:    pred = np.full(len(y), np.nan)
381:            pre.append(np.nanmean(seg[: b - a]))
382:            post.append(np.nanmean(seg[b - a:]))
384:    out["go_range"] = (float(np.nanmin(go)), float(np.nanmax(go)))
```

**Agent calls Bash**

```bash
cd entries/wang-2025; date -u; cat > $TMPDIR/w/t1.py <<'EOF'
import sys, time, resource, numpy as np, zlib
sys.path.insert(0,'.')
import map_video as mv
rng=np.random.default_rng(0); X=rng.normal(size=(250,10)); y=(X[:,0]+rng.normal(size=250)>0).astype(int)
B=mv.fit_logistic_multi(X,y,mv.C_GRID)
print('max diff batched vs single', max(np.abs(B[j]-mv.fit_logistic(X,y,C)).max() for j,C in enumerate(mv.C_GRID)))
a=[x for x in mv.list_assets() if 'ses-20200925' in x['path']][0]
m=mv.session_meta(a)
S=zlib.crc32(b"wang-2025/fig6e-marker-clustering")
t=time.time(); r=mv.session_marker_aucs(a,m,[S+k for k in (0,1000,2000,3000,4000)], zlib.crc32(b"wang-2025/fig6-marker-vs-embedding-decoding"))
print('time', time.time()-t, 'mem GB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print(r['n_trials'], r['n_right'], r['nan_frac'])
for k,v in r['auc'].items(): print(k, np.round(v[0],3))
print(r['presample']); print(r['response'])
EOF
../../executed/wang-2025/.venv/bin/python $TMPDIR/w/t1.py
```

```
Sun Dec 13 11:44:31 UTC 2026
max diff batched vs single 2.220446049250313e-16
time 118.7740318775177 mem GB 0.18662
{'S': 171, 'D': 152} {'S': 99, 'D': 87} {'Jaw': 0.0, 'Nose': 0.0}
('S', 'Jaw', 'a') [0.709 0.716]
('S', 'Jaw', 'b') [0.708 0.718]
('S', 'Jaw', 'c') [0.636 0.654]
('S', 'Nose', 'a') [0.598 0.618]
('S', 'Nose', 'b') [0.601 0.619]
('S', 'Nose', 'c') [0.593 0.611]
('D', 'Jaw', 'a') [0.727 0.727]
('D', 'Jaw', 'b') [0.732 0.728]
('D', 'Jaw', 'c') [0.615 0.628]
('D', 'Nose', 'a') [0.596 0.612]
('D', 'Nose', 'b') [0.61  0.621]
('D', 'Nose', 'c') [0.608 0.613]
{('D', 'Jaw'): [0.5691202475685234, 0.5830729166666666], ('D', 'Nose'): [0.4886162687886826, 0.49239583333333337]}
{('S', 'Jaw', 'whole'): [0.6051805938169574, 0.6126704545454547], ('S', 'Jaw', 'half'): [0.6264430014430014, 0.6296428571428573], ('S', 'Nose', 'whole'): [0.590003571064177, 0.6008522727272727], ('S', 'Nose', 'half'): [0.5347923681257015, 0.5492559523809525], ('D', 'Jaw', 'whole'): [0.5906759906759906, 0.6026893939393939], ('D', 'Jaw', 'half'): [0.6287735253252495, 0.6471130952380953], ('D', 'Nose', 'whole'): [0.5727996141789244, 0.5750378787878789], ('D', 'Nose', 'half'): [0.5166350890488821, 0.5131845238095238]}
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import sys,cProfile,pstats,numpy as np
sys.path.insert(0,'.')
import map_video as mv
rng=np.random.default_rng(0); X=rng.normal(size=(250,10)); y=(X[:,0]+rng.normal(size=250)>0).astype(int)
import time; t=time.time(); mv.decode_auc(X,y,1); print('one call', time.time()-t)
cProfile.run('mv.decode_auc(X,y,1)', '/tmp/claude/p.out') if False else None
pr=cProfile.Profile(); pr.enable(); mv.decode_auc(X,y,1); pr.disable(); pstats.Stats(pr).sort_stats('tottime').print_stats(12)
" 2>&1 | head -40
```

```
one call 1.0996146202087402
         182012 function calls in 0.366 seconds

   Ordered by: internal time
   List reduced from 270 to 12 due to restriction <12>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
     1252    0.157    0.000    0.157    0.000 {built-in method numpy._core._multiarray_umath.c_einsum}
      100    0.030    0.000    0.217    0.002 entries/wang-2025/map_video.py:272(fit_logistic_multi)
      521    0.013    0.000    0.067    0.000 executed/wang-2025/.venv/lib/python3.13/site-packages/scipy/stats/_stats_py.py:10363(_rankdata)
      726    0.012    0.000    0.021    0.000 executed/wang-2025/.venv/lib/python3.13/site-packages/numpy/linalg/_linalg.py:374(solve)
       20    0.007    0.000    0.358    0.018 entries/wang-2025/map_video.py:313(fit_logistic_cv)
     3018    0.005    0.000    0.005    0.000 {method 'reduce' of 'numpy.ufunc' objects}
      521    0.005    0.000    0.005    0.000 executed/wang-2025/.venv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py:1414(diff)
     5210    0.005    0.000    0.025    0.000 executed/wang-2025/.venv/lib/python3.13/site-packages/scipy/_external/array_api_compat/_internal.py:33(wrapped_f)
      521    0.004    0.000    0.100    0.000 entries/wang-2025/map_video.py:299(_auc)
      521    0.004    0.000    0.006    0.000 executed/wang-2025/.venv/lib/python3.13/site-packages/numpy/lib/_stride_tricks_impl.py:447(_broadcast_to)
     1042    0.004    0.000    0.008    0.000 executed/wang-2025/.venv/lib/python3.13/site-packages/numpy/lib/_shape_base_impl.py:33(_make_along_axis_idx)
       20    0.003    0.000    0.007    0.000 entries/wang-2025/map_video.py:251(fit_logistic)
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
p='map_video.py'; s=open(p).read()
old='''        H = np.einsum("ni,nk,nj->kij", Z, w, Z) + R'''
new='''        H = np.matmul(Z.T[None] * w.T[:, None, :], Z) + R'''
assert old in s; s=s.replace(old,new)
old='''def _auc(y: np.ndarray, s: np.ndarray) -> float:
    from scipy.stats import rankdata
    r = rankdata(s)'''
new='''def _rank(s: np.ndarray) -> np.ndarray:
    """Ranks from 1, ties given their mean rank (as scipy.stats.rankdata)."""
    order = np.argsort(s, kind="mergesort")
    ss = s[order]
    first = np.r_[True, ss[1:] != ss[:-1]]
    grp = np.cumsum(first) - 1
    starts = np.flatnonzero(first)
    ends = np.r_[starts[1:], len(s)]
    r = np.empty(len(s))
    r[order] = ((starts + ends + 1) / 2.0)[grp]
    return r


def _auc(y: np.ndarray, s: np.ndarray) -> float:
    r = _rank(s)'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
EOF
../../executed/wang-2025/.venv/bin/python -c "
import sys,time,numpy as np
sys.path.insert(0,'.')
import map_video as mv
from scipy.stats import rankdata
from sklearn.metrics import roc_auc_score
rng=np.random.default_rng(0)
for _ in range(200):
    s=rng.integers(0,5,size=40).astype(float); assert np.allclose(mv._rank(s), rankdata(s))
    y=rng.integers(0,2,size=40); assert abs(mv._auc(y,s)-roc_auc_score(y,s))<1e-12
X=rng.normal(size=(250,10)); y=(X[:,0]+rng.normal(size=250)>0).astype(int)
B=mv.fit_logistic_multi(X,y,mv.C_GRID); print('diff', max(np.abs(B[j]-mv.fit_logistic(X,y,C)).max() for j,C in enumerate(mv.C_GRID)))
mv.decode_auc(X,y,1); t=time.time(); [mv.decode_auc(X,y,1) for _ in range(5)]; print('per call', (time.time()-t)/5)
"
```

```
diff 2.220446049250313e-16
per call 0.12213673591613769
```

**Agent calls Bash**

```bash
cd entries/wang-2025; ../../executed/wang-2025/.venv/bin/python -c "
import sys,cProfile,pstats,numpy as np
sys.path.insert(0,'.')
import map_video as mv
rng=np.random.default_rng(0); X=rng.normal(size=(250,10)); y=(X[:,0]+rng.normal(size=250)>0).astype(int)
mv.decode_auc(X,y,1)
pr=cProfile.Profile(); pr.enable(); mv.decode_auc(X,y,1); pr.disable(); pstats.Stats(pr).sort_stats('tottime').print_stats(8)
" 2>&1 | sed -n 1,25p
```

```
113963 function calls in 0.187 seconds

   Ordered by: internal time
   List reduced from 232 to 8 due to restriction <8>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      100    0.058    0.001    0.093    0.001 entries/wang-2025/map_video.py:272(fit_logistic_multi)
      726    0.013    0.000    0.023    0.000 executed/wang-2025/.venv/lib/python3.13/site-packages/numpy/linalg/_linalg.py:374(solve)
     1042    0.012    0.000    0.017    0.000 executed/wang-2025/.venv/lib/python3.13/site-packages/numpy/lib/_index_tricks_impl.py:343(__getitem__)
      521    0.008    0.000    0.036    0.000 entries/wang-2025/map_video.py:299(_rank)
       20    0.007    0.000    0.180    0.009 entries/wang-2025/map_video.py:325(fit_logistic_cv)
     2497    0.005    0.000    0.005    0.000 {method 'reduce' of 'numpy.ufunc' objects}
       20    0.004    0.000    0.008    0.000 entries/wang-2025/map_video.py:251(fit_logistic)
      521    0.004    0.000    0.042    0.000 entries/wang-2025/map_video.py:312(_auc)
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
p='map_video.py'; s=open(p).read()
old='''            for reading in ("a", "b", "c"):'''
new='''            for reading in (("a", "b", "c") if sname == "S" else ("a", "c")):'''
assert old in s; s=s.replace(old,new)
old='''    instructed (= licked) direction. Delay epoch: readings (a), (b) and (c) of _features, each
    under every seed in `seeds` (the seed of the 20 outer folds and the inner folds).'''
new='''    instructed (= licked) direction. Delay epoch: readings (a), (b) and (c) of _features for set
    S, (a) and (c) for set D (reading (b) is left out there for run time; in set S it gives the
    same outcome as (a)), each under every seed in `seeds` (the seed of the 20 outer folds and
    the inner folds).'''
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python -c "
import json;nb=json.load(open('reproduce_wang_2025.ipynb'))
print(''.join(nb['cells'][17]['source'])[2900:])
print(nb['cells'][4]['metadata'], nb['metadata'].keys())
"
```

```
=["reading", "quality label", "sessions", "units", "units >2 Hz", "area groups", "area groups >2 Hz", "major divisions", "major >2 Hz"])
print(scale.to_string(index=False))
{'tags': ['sanity']} dict_keys(['kernelspec'])
```

**Agent**

Now I'll write the notebook edits.

**Agent calls Bash**

```bash
cd entries/wang-2025; cat > $TMPDIR/w/edit_nb.py <<'PYEOF'
import json
p='reproduce_wang_2025.ipynb'
nb=json.load(open(p))
C=nb['cells']
def code(src, tags=None):
    return {"cell_type":"code","execution_count":None,"metadata":({"tags":tags} if tags else {}),"outputs":[],"source":src}
def md(src, tags=None):
    return {"cell_type":"markdown","metadata":({"tags":tags} if tags else {}),"source":src}
def src(i): return ''.join(C[i]['source'])
def setsrc(i,s): C[i]['source']=s

# --- cell 0: header
s=src(0)
s=s.replace("""Outside inputs. The authors' processed-data deposit on Zenodo (doi:10.5281/zenodo.16740783), read by range requests without downloading the archive. Three members are used: `area2anno.json` (the paper's grouping of CCF annotation names into areas), `cal4cat-delay.pickle` (the 106 session names of Figs. 6 and 7) and `mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx` (the Allen hierarchy the code uses). They supply only labels and session names. Every measurement comes from the dataset.""",
"""Outside inputs. The authors' processed-data deposit on Zenodo (doi:10.5281/zenodo.16740783), read by range requests without downloading the archive. These members are used: `area2anno.json` (the paper's grouping of CCF annotation names into areas), `cal4cat-delay.pickle` (the 106 session names of Figs. 6 and 7, and the trial counts of their trial groups), `mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx` (the Allen hierarchy the code uses), `fig6_example_marker.pickle` (the trial numbers and jaw trace of one example session, used to check the trial selection and which marker coordinate the paper calls jaw height) and the export of one session in `ephys_for_e2e/`. `session_latents.pkl` and `auc_delay_data_new.pickle` are opened only to show what they hold. They supply labels, session names and trial selections; every measurement comes from the dataset. The authors' Google Drive folder of embeddings, linked from their code's README, is listed (section "Video") but not used, as it is not pinned.""")
s=s.replace("""| fig2b-medulla-vs-midbrain, fig2b-area-ordering, edfig3-epochs, fig2e-method-improvement, fig2-ordering-across-methods, edfig1-reliable-unpredicted | blocked: need the video embedding (and the end-to-end network) |
| fig3-thalamus-nonuniform, fig3e-nearest-neighbor, fig3f-thalamic-nuclei, thalamus-ev-not-rate, supfig2-noise-injection | blocked: need the video embedding |
| fig4b-medulla-leads, edfig6-offset-ev-correlation, fig5a-somatosensory-vs-alm, fig5b-po-vs-vm, fig5c-pretectal-vs-scm, fig5-significant-offsets, fig4e-alm-depth | blocked: need the video embedding |
| fig6a-choice-from-video, fig6d-mouse-clustering, fig6-marker-vs-embedding-decoding, edfig7-performance-correlation, fig7b-jaw-differs, fig7c-modulation-nonuniform, fig7d-alm-midbrain-vs-medulla, edfig10-subtraction-consistent | blocked: need the video embedding |
| supp-session-independent-autoencoder | blocked: needs the video |""",
"""| fig2b-medulla-vs-midbrain, fig2b-area-ordering, edfig3-epochs, fig2e-method-improvement, fig2-ordering-across-methods, edfig1-reliable-unpredicted | blocked, data_missing: they need the autoencoder embedding (and the end-to-end network) of the raw video; the pinned version has no video, and 72 of the paper's 106 sessions have none in any version |
| fig3-thalamus-nonuniform, fig3e-nearest-neighbor, fig3f-thalamic-nuclei, thalamus-ev-not-rate, supfig2-noise-injection | blocked, data_missing: as above (the neuron set needs the embedding's explained variance) |
| fig4b-medulla-leads, edfig6-offset-ev-correlation, fig5a-somatosensory-vs-alm, fig5b-po-vs-vm, fig5c-pretectal-vs-scm, fig5-significant-offsets, fig4e-alm-depth | blocked, data_missing: as above |
| fig6a-choice-from-video, fig6d-mouse-clustering, edfig7-performance-correlation, fig7b-jaw-differs, fig7c-modulation-nonuniform, fig7d-alm-midbrain-vs-medulla, edfig10-subtraction-consistent | blocked, data_missing: as above |
| fig6-marker-vs-embedding-decoding | blocked, data_missing: the embedding half needs the video; the marker half is computed and shown (cell marker-response-auc) |
| supp-session-independent-autoencoder | blocked, data_missing: needs the raw video of 100 sessions |""")
setsrc(0,s)

# --- decoder check cell, inserted after sanity markdown (cell 5)
dec=code("""# check of the decoder helpers on synthetic data (fit_logistic against scikit-learn, _auc against roc_auc_score, chance level)
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
rng_chk = np.random.default_rng(0)
Xs = rng_chk.normal(size=(250, 10)); ys = (Xs[:, 0] + rng_chk.normal(size=250) > 0).astype(int)
for C in mv.C_GRID:
    b = mv.fit_logistic(Xs, ys, C)
    sk = LogisticRegression(C=C, tol=1e-12, max_iter=10000).fit(Xs, ys)
    bm = mv.fit_logistic_multi(Xs, ys, [C])[0]
    print(f"C {C:>6}: max |coef - sklearn| {max(np.abs(b[:-1] - sk.coef_[0]).max(), abs(b[-1] - sk.intercept_[0])):.1e}, batched vs single {np.abs(bm - b).max():.1e}")
st = rng_chk.integers(0, 4, size=200).astype(float); yt = rng_chk.integers(0, 2, size=200)
print("AUC with ties: helper %.6f, sklearn %.6f" % (mv._auc(yt, st), roc_auc_score(yt, st)))
null_auc = [mv.decode_auc(Xs, rng_chk.permutation(ys), seed=k)[0] for k in range(10)]
print("decoder on shuffled labels, 10 draws: AUC mean %.3f, s.d. %.3f" % (np.mean(null_auc), np.std(null_auc)))""", ["decoder-check"])
C.insert(6, dec)
# indices shift by 1 from here: old 6->7, 7->8, 8->9, 9->10 ...
# --- after too-large-video (old 9 -> now 10): embeddings cell
emb=code("""# the embeddings the claims file names as the alternative input: the authors' Google Drive folder (README of
# github.com/druckmann-lab/MapVideoAnalysis at 7d27624) and the deposit's session_latents.pkl
import requests
class NumpyOnly(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith("numpy"): return super().find_class(mod, name)
        raise pickle.UnpicklingError(f"{mod}.{name} not allowed")
DRIVE = "https://drive.google.com/drive/folders/1E5l99q7pjoWSudbT4sf_zMwLsuzDEEeW"
try:
    r = requests.get(DRIVE, timeout=60)
    names = sorted(set(re.findall(r"(SC\\d{3}_\\d{8}_\\d+_aligned_embed\\.pkl)", r.text)))
    title = re.search(r"<title>([^<]*)", r.text)
    print(f"Drive folder: HTTP {r.status_code}, title {title.group(1) if title else None!r}; {len(names)} session files listed on the first page, e.g. {names[:3]}")
except Exception as e:
    print("Drive folder not reachable:", repr(e))
print("The folder has no DOI or version: its content can change, so it is not used (protocol, author step 1.4).")
lat = NumpyOnly(io.BytesIO(dep.read("session_latents.pkl"))).load()
k0 = list(lat)[0]
print("session_latents.pkl:", type(lat).__name__, len(lat), "sessions; first", k0, "->", type(lat[k0]).__name__, len(lat[k0]),
      "arrays of shape", sorted({np.shape(a) for a in lat[k0]}))""", ["embeddings-available"])
C.insert(11, emb)
# --- link claim: authors-trials cell after old cell 12 (now 14)
at=code("""# the authors' trial selection, read from the deposit: the per-instruction trial counts of each session's Fig. 6/7
# trial groups (cal4cat samp keys: (instructed direction, video prediction); 0 left, 1 right), and the trial numbers of
# the one session the deposit gives them for (fig6_example_marker.pickle, SC043_20200925)
def rule_counts(m, rule, n_first=0):
    tr = m["trials"]; oc = np.array(tr["outcome"]); dl = np.round(np.array(m["delay_dur"], float), 2)
    ok = (oc == "hit") & (np.array(tr["early_lick"]) != "early") & np.array([p in ("N/A", "", "nan") for p in tr["photostim_onset"]])
    ok &= np.array(tr["free_water"]) == 0
    if "auto" in rule: ok &= np.array(tr["auto_water"]) == 0
    if "delay" in rule: ok &= dl == 1.2
    ok[:n_first] = False
    ins = np.array(tr["trial_instruction"])
    return ok, (int((ok & (ins == "left")).sum()), int((ok & (ins == "right")).sum()))
def dep_counts(s):
    S = cal[s]["samp"]; return (int(S[(0, 0)].sum() + S[(0, 1)].sum()), int(S[(1, 0)].sum() + S[(1, 1)].sum()))
print("delay durations (s) over all trials of the 174 files:", dict(collections.Counter(np.round(np.concatenate([m["delay_dur"] for m in metas]), 1)).most_common(6)))
rows = []
for name, rule, nf in [("stated exclusions (free_water and auto_water)", "auto", 0), ("stated, auto_water not excluded", "", 0),
                       ("stated + 1.2 s delay", "auto delay", 0), ("stated, auto_water not excluded, + 1.2 s delay", "delay", 0)] + \\
                      [(f"as above, first {k} trials left out", "delay", k) for k in (8, 9, 10, 11, 12)]:
    d = np.array([np.subtract(rule_counts(m, rule, nf)[1], dep_counts(s)) for s, m in matched.items()])
    rows.append((name, int((d == 0).all(axis=1).sum()), int(d.sum(1).min()), float(np.median(d.sum(1))), int(d.sum(1).max())))
print(pd.DataFrame(rows, columns=["trial rule", "sessions matching both counts", "diff min", "diff median", "diff max"]).to_string(index=False))
ex6 = NumpyOnly(io.BytesIO(dep.read("fig6_example_marker.pickle"))).load()[1]
m43 = matched["SC043_092520"]
auth = set(int(i) for i in ex6["trial_type_info"]["trial_inds"])
mine = set(np.flatnonzero(mv.authors_trials(m43["trials"], m43["delay_dur"])).tolist())
stated = set(np.flatnonzero(mv.good_trials(m43["trials"]) & (np.array(m43["trials"]["outcome"]) == "hit")).tolist())
print(f"SC043_20200925 ({ex6['session_name']}): deposit trial numbers {len(auth)}, cal4cat trials {len(cal['SC043_092520']['samp'][(0, 0)])}; "
      f"reconstructed rule {len(mine)}, identical: {mine == auth}; stated exclusions {len(stated)}, of which {len(stated & auth)} are the authors'")
print("  authors' trials that the stated exclusions drop:", sorted(auth - stated), "auto_water:", sorted({m43['trials']['auto_water'][i] for i in auth - stated}))
dd = np.round(np.array(m43["delay_dur"], float), 2)
print("  trials kept by the stated exclusions, not the authors':", len(stated - auth), "| their delays (s):", dict(collections.Counter(dd[sorted(stated - auth)])),
      "| among the first 10 trials:", sum(i < 10 for i in stated - auth))
# which coordinate is "jaw height": correlate the deposit's trace with the dataset's jaw x and y on the same trials
f43 = mv.open_nwb(asset_by_path[m43["path"]]); go43 = mv.go_cues(f43, m43["trials"])
g = f43["acquisition/BehavioralTimeSeries/Camera0_side_JawTracking"]; ts43 = g["timestamps"][:]
cx, cy = [], []
for i in sorted(auth)[:20]:
    a0 = np.searchsorted(ts43, go43[i] - 3.0); seg = g["data"][a0:a0 + ex6["marker"].shape[0], :2]
    cx.append(np.corrcoef(ex6["marker"][: len(seg), i], seg[:, 0])[0, 1]); cy.append(np.corrcoef(ex6["marker"][: len(seg), i], seg[:, 1])[0, 1])
f43.close()
print(f"'{ex6['marker_name']}' trace against the dataset's jaw tracking, 20 trials: correlation with y median {np.median(cy):.4f} (min {np.min(cy):.4f}), with x median {np.median(cx):.3f}")""", ["authors-trials"])
# asset_by_path is defined in old cell 20; define earlier: add to this cell's top
at["source"] = "asset_by_path = {a[\"path\"]: a for a in assets}\n" + at["source"]
C.insert(15, at)
json.dump(nb, open(p,'w'), indent=1)
print([ (i, c['cell_type'], c['metadata'].get('tags')) for i,c in enumerate(C)])
PYEOF
python $TMPDIR/w/edit_nb.py
```

```
[(0, 'markdown', []), (1, 'code', []), (2, 'markdown', []), (3, 'code', []), (4, 'code', ['sanity']), (5, 'markdown', []), (6, 'code', ['decoder-check']), (7, 'markdown', []), (8, 'code', []), (9, 'code', ['finding-video-missing']), (10, 'code', ['too-large-video']), (11, 'code', ['embeddings-available']), (12, 'markdown', []), (13, 'code', ['claim:link-authors-deposit']), (14, 'code', ['claim:link-authors-deposit']), (15, 'code', ['authors-trials']), (16, 'markdown', ['conclusion']), (17, 'markdown', []), (18, 'code', ['finding-annotation-classified-only']), (19, 'markdown', []), (20, 'code', ['claim:data-scale']), (21, 'markdown', ['conclusion']), (22, 'markdown', []), (23, 'code', []), (24, 'code', ['clock-check']), (25, 'code', ['claim:fig6e-marker-clustering']), (26, 'code', ['claim:fig6e-marker-clustering']), (27, 'markdown', ['conclusion']), (28, 'markdown', []), (29, 'code', ['finding-classification-nan']), (30, 'code', ['finding-newest-version']), (31, 'markdown', ['summary']), (32, 'code', [])]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; cat > $TMPDIR/w/edit2.py <<'PYEOF'
import json
p='reproduce_wang_2025.ipynb'
nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
s=src(20)
s += '''
# units per major division (annotated units only; ALM apart), and units per area group of area2anno.json
for rd in ("(i) paper's 106 sessions", "(ii) all 174 sessions"):
    for label in ("classification", "unit_quality"):
        per_div, per_grp = collections.Counter(), collections.Counter()
        for m in readings[rd]:
            alm = np.array(["ALM" in t for t in m["unit_target"]])
            for i in np.flatnonzero(np.array(m[label]) == "good"):
                a = m["anno_name"][i]
                if alm[i]: per_div["ALM"] += 1; per_grp["ALM"] += 1; continue
                if a in ("",): per_div["(no annotation)"] += 1; continue
                per_div[major(a) or "(not in hierarchy)"] += 1
                for ar in anno2area.get(a.replace(",", ""), []): per_grp[ar] += 1
        print(f"{rd}, {label} good, units per major division:", dict(per_div.most_common()))
        if label == "classification": print(f"{rd}, {label} good, units per area group (groups nest: Thalamus holds MD, VM and VAL; Midbrain holds SC, MRN, SNr and PPN):", dict(per_grp.most_common()))'''
C[20]['source']=s
# fig6e method markdown (22)
C[22]['source']="""## Claim fig6e-marker-clustering

> With single markers the mouse-specific structure of uninstructed movements remains; for some mice the nose is more informative than the jaw and for others the jaw more than the nose.

Criterion (claims file): per session the delay-epoch choice AUC from the nose marker alone and from the jaw marker alone; clusters by mouse; only sessions with jaw or nose AUC of at least 0.65 and mice with two or more such sessions; Calinski-Harabasz score against 1,000 random reassignments of the mouse labels, p the fraction of null scores at or above the observed; decoder readings of fig6a-choice-from-video applied to the marker positions. Reproduced when the score is 12.57 ± 1.257 and p < 0.001, and both kinds of mice occur.

Method details, each from the paper or the claims file (also in the helper's docstring): the paper's 106 sessions (link-authors-deposit); 20-fold stratified cross-validation on correct trials (Methods, Trial selection and cross-validation); label the instructed direction; L2 logistic regression with the penalty by inner fivefold CV (fig6a reading (a)); delay epoch -1.2 to 0 s with 150 ms trimmed at each edge; five-sigma velocity outliers interpolated (Methods).

Readings run, as the paper does not settle them:
- Trial set. (S) correct trials after the exclusions the Methods state; (D) the authors' trial set as reconstructed from their deposit (cell authors-trials): the stated exclusions without `auto_water`, the 1.2 s delay only, and not the first 10 trials of a session.
- Marker features. (a) the five-frame window of x and y (10 features); (b) the single frame, x and y (2 features; set S only, for run time); (c) the five-frame window of y alone (5 features), one value per marker as the Methods' 15 features for three markers and Fig. 7b's "jaw height" suggest (the deposit's jaw height trace is the dataset's y, cell authors-trials).
- Session AUC. (p) from the pooled out-of-fold predictions, (f) the mean of the 20 per-fold AUCs.

Deviation for run time: the AUC is computed at ten bins 100 ms apart across the trimmed delay epoch, not every 3.4 ms. The decoder's folds use the claim's seed and the four seeds 1000 to 4000 above it; the label permutations use a second generator (seed plus 1). A chance check (pre-sample bins, -2.75 to -2.05 s, set D, reading (a), claim seed) and the response-epoch AUC of the marker half of fig6-marker-vs-embedding-decoding (seed of that claim) are computed in the same pass.
"""
C[23]['source']="""S6E = seed_of("fig6e-marker-clustering")
SEEDS = [S6E + k for k in (0, 1000, 2000, 3000, 4000)]
jobs = [(s, m) for s, m in paper_meta.items() if m is not None]
t = time.time()
with ProcessPoolExecutor(4) as ex:
    futs = {s: ex.submit(mv.session_marker_aucs, asset_by_path[m["path"]], m, SEEDS, seed_of("fig6-marker-vs-embedding-decoding")) for s, m in jobs}
    marker = {s: f.result() for s, f in futs.items()}
print(f"{len(marker)} sessions decoded in {(time.time()-t)/60:.1f} min; peak memory of this process {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB")"""
s=src(24)
s=s.replace('''print("trials decoded per session: min %d, median %d, max %d; NaN marker values: max fraction %.4f"
      % (min(r["n_trials"] for r in marker.values()), np.median([r["n_trials"] for r in marker.values()]),
         max(r["n_trials"] for r in marker.values()), max(max(r["nan_frac"].values()) for r in marker.values())))''',
'''for st in ("S", "D"):
    n = [r["n_trials"][st] for r in marker.values()]
    print("trial set %s: trials decoded per session min %d, median %d, max %d" % (st, min(n), np.median(n), max(n)))
print("NaN marker values: max fraction %.4f" % max(max(r["nan_frac"].values()) for r in marker.values()))''')
C[24]['source']=s
C[25]['source']="""mouse_of = {s: paper_meta[s]["mouse"] for s in marker}
def table(tset, reading, kind, k):
    j = 0 if kind == "p" else 1
    return pd.DataFrame({"session": list(marker), "mouse": [mouse_of[s] for s in marker],
                         "jaw": [marker[s]["auc"][(tset, "Jaw", reading)][k][j] for s in marker],
                         "nose": [marker[s]["auc"][(tset, "Nose", reading)][k][j] for s in marker]})

def ch_test(df, rng):
    sel = df[(df.jaw >= 0.65) | (df.nose >= 0.65)]
    keep = sel.mouse.map(sel.mouse.value_counts()) >= 2
    sel = sel[keep]
    obs, null, p = mv.calinski_null(sel[["nose", "jaw"]].to_numpy(), sel.mouse.to_numpy(), rng)
    per_mouse = sel.assign(nose_gt=sel.nose > sel.jaw).groupby("mouse").nose_gt.mean()
    return dict(sessions=len(sel), mice=sel.mouse.nunique(), CH=obs, null_mean=null.mean(), null_sd=null.std(),
                p=p, nose_mice=int((per_mouse > 0.5).sum()), jaw_mice=int((per_mouse < 0.5).sum()))

rows = []
for tset, readings_ in (("S", ("a", "b", "c")), ("D", ("a", "c"))):
    for reading in readings_:
        for kind in ("p", "f"):
            for k, s in enumerate(SEEDS):
                r = ch_test(table(tset, reading, kind, k), np.random.default_rng(s + 1))
                rows.append(dict(trials=tset, decoder=reading, auc=kind, seed_offset=s - S6E, **r))
res6e = pd.DataFrame(rows)
res6e["within tol"] = (res6e.CH - 12.57).abs() <= 1.257
res6e["reproduced"] = res6e["within tol"] & (res6e.p < 0.001) & (res6e.nose_mice > 0) & (res6e.jaw_mice > 0)
pd.set_option("display.width", 200)
print(res6e.round(3).to_string(index=False))
print("CH range per reading over the five seeds:")
print(res6e.groupby(["trials", "decoder", "auc"]).CH.agg(["min", "max", "mean"]).round(2).to_string())
print("rows within tolerance:", int(res6e["within tol"].sum()), "of", len(res6e), "| rows meeting the whole criterion:", int(res6e.reproduced.sum()))"""
C[26]['source']="""for tset in ("S", "D"):
    main = table(tset, "a", "p", 0)
    print(f"trial set {tset}, all 106 sessions, decoder (a), pooled AUC, claim seed:")
    print("  jaw AUC: mean %.3f, range %.3f to %.3f | nose AUC: mean %.3f, range %.3f to %.3f"
          % (main.jaw.mean(), main.jaw.min(), main.jaw.max(), main.nose.mean(), main.nose.min(), main.nose.max()))
    print("  sessions with jaw or nose AUC >= 0.65:", ((main.jaw >= 0.65) | (main.nose >= 0.65)).sum(),
          "| sessions above 0.6 (the legend's highlight):", ((main.jaw > 0.6) | (main.nose > 0.6)).sum())
    sel = main[(main.jaw >= 0.65) | (main.nose >= 0.65)]
    sel = sel[sel.mouse.map(sel.mouse.value_counts()) >= 2]
    print(sel.groupby("mouse").agg(sessions=("jaw", "size"), jaw=("jaw", "mean"), nose=("nose", "mean"),
                                   nose_above_jaw=("nose", lambda x: int((x > sel.loc[x.index, "jaw"]).sum()))).round(3).to_string())
    allm = main[main.mouse.map(main.mouse.value_counts()) >= 2]
    o, nl, p = mv.calinski_null(allm[["nose", "jaw"]].to_numpy(), allm.mouse.to_numpy(), np.random.default_rng(S6E + 1))
    print(f"  variant without the 0.65 selection ({len(allm)} sessions, {allm.mouse.nunique()} mice): CH {o:.2f}, null {nl.mean():.2f} +/- {nl.std():.2f}, p {p:.3f}")
# chance check: pre-sample bins, trial set D, decoder (a), claim seed
pre = pd.DataFrame({nm: [marker[s]["presample"][("D", nm)][0] for s in marker] for nm in ("Jaw", "Nose")})
print("pre-sample AUC (-2.75 to -2.05 s), set D: jaw mean %.3f s.d. %.3f, nose mean %.3f s.d. %.3f; sessions >= 0.65: jaw %d, nose %d"
      % (pre.Jaw.mean(), pre.Jaw.std(), pre.Nose.mean(), pre.Nose.std(), (pre.Jaw >= 0.65).sum(), (pre.Nose >= 0.65).sum()))
main = table("D", "a", "p", 0)
sel = main[(main.jaw >= 0.65) | (main.nose >= 0.65)]; sel = sel[sel.mouse.map(sel.mouse.value_counts()) >= 2]
fig, ax = plt.subplots(figsize=(5, 5))
for mo, g in sel.groupby("mouse"): ax.plot(g.nose, g.jaw, "^", label=mo)
rest = main.drop(sel.index); ax.plot(rest.nose, rest.jaw, "o", mfc="none", c="0.6")
ax.plot([0.4, 1], [0.4, 1], "k:", lw=0.8); ax.set_xlabel("nose AUC (delay)"); ax.set_ylabel("jaw AUC (delay)")
ax.set_xlim(0.4, 1); ax.set_ylim(0.4, 1); ax.legend(fontsize=6, ncol=2); ax.set_title("trial set D, decoder (a), pooled AUC")
print("points outside the axes:", int(((main[["jaw", "nose"]] < 0.4) | (main[["jaw", "nose"]] > 1)).any(axis=1).sum()))
plt.show()"""
resp=dict(cell_type="code",execution_count=None,metadata={"tags":["marker-response-auc"]},outputs=[],source="""# the marker half of fig6-marker-vs-embedding-decoding (the claim stays blocked: its embedding half needs the video).
# Response-epoch choice AUC per session, decoder (a), pooled out-of-fold AUC, seed of that claim; claim readings (a) the
# better of jaw and nose per session, (b) jaw alone; windows: whole (0.15 to 1.15 s) and second half (0.75 to 1.35 s)
rows = []
for tset in ("S", "D"):
    for win in ("whole", "half"):
        jaw = np.array([marker[s]["response"][(tset, "Jaw", win)][0] for s in marker])
        nose = np.array([marker[s]["response"][(tset, "Nose", win)][0] for s in marker])
        best = np.maximum(jaw, nose)
        rows.append((tset, win, len(jaw), jaw.mean(), jaw.std() / np.sqrt(len(jaw)), nose.mean(), best.mean(), best.std() / np.sqrt(len(best))))
print(pd.DataFrame(rows, columns=["trials", "window", "sessions", "jaw mean", "jaw s.e.m.", "nose mean", "better of two mean", "better s.e.m."]).round(3).to_string(index=False))
print("the paper's marker value: 0.88 +/- 0.01 s.e.m.")""")
C.insert(27, resp)
json.dump(nb, open(p,'w'), indent=1)
PYEOF
python $TMPDIR/w/edit2.py; date -u
```

```
Sun Dec 13 11:48:44 UTC 2026
```

**Agent calls Bash**

```bash
cd  ls executed/wang-2025/.venv/bin | grep -i -E "jupyter|papermill|nbconvert|nbclient" ; grep -n "nbclient\|nbconvert\|papermill" tools/entry.py | head
```

```
jupyter
jupyter-dejavu
jupyter-execute
jupyter-kernel
jupyter-kernelspec
jupyter-migrate
jupyter-nbconvert
jupyter-run
jupyter-troubleshoot
jupyter-trust
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
663:            [str(python), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
```

**Agent calls Bash**

```bash
cd entries/wang-2025; mkdir -p $TMPDIR/t; cp map_video.py $TMPDIR/t/; python - <<'EOF'
import json,os
nb=json.load(open('reproduce_wang_2025.ipynb'))
c=nb['cells'][23]; c['source']=c['source'].replace('jobs = [(s, m) for s, m in paper_meta.items() if m is not None]','jobs = [(s, m) for s, m in paper_meta.items() if m is not None and m["mouse"] in ("SC043", "SC061", "SC038")]')
json.dump(nb,open(os.environ['TMPDIR']+'/t/test.ipynb','w'))
EOF
cd $TMPDIR/t; date -u; timeout 3000 executed/wang-2025/.venv/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 --ExecutePreprocessor.allow_errors=True test.ipynb --output out.ipynb 2>&1 | tail -3; date -u
```

```
Sun Dec 13 11:48:56 UTC 2026
  _validate(nbdict, ref, version, version_minor, relax_add_props)
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 130731 bytes to out.ipynb
Sun Dec 13 12:11:42 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/t; python3 -c "
import json;nb=json.load(open('out.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code' or i in (3,4,9,13,18,29,30): continue
  print('=====',i,c['metadata'].get('tags'))
  for o in c.get('outputs',[]):
    if o['output_type']=='error': print('ERROR', o['ename'], o['evalue'], ''.join(o['traceback'][-2:])[-1500:])
    t=o.get('text') or o.get('data',{}).get('text/plain','')
    print(''.join(t)[:5000])
"
```

```
===== 1 []
dataset 000363 version 0.230822.0128 | video version read for timing only: 0.231012.2129

===== 6 ['decoder-check']
C   0.01: max |coef - sklearn| 3.6e-09, batched vs single 2.8e-17
C    0.1: max |coef - sklearn| 3.6e-09, batched vs single 2.8e-17
C    1.0: max |coef - sklearn| 8.3e-08, batched vs single 5.6e-17
C   10.0: max |coef - sklearn| 8.6e-09, batched vs single 0.0e+00
C  100.0: max |coef - sklearn| 8.0e-09, batched vs single 6.9e-17
AUC with ties: helper 0.549277, sklearn 0.549277

decoder on shuffled labels, 10 draws: AUC mean 0.487, s.d. 0.038

===== 8 []
deposit sessions 106 | pickle globals ['numpy dtype', 'numpy ndarray', 'numpy.core.multiarray _reconstruct']

===== 10 ['too-large-video']
368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 27.5 ms per frame -> 5.2 h to stream this session once
for the paper's 34 sessions with video: about 177 h at this rate, before any training
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; date -u; ../../executed/wang-2025/.venv/bin/python -c "
import sys,time,numpy as np
sys.path.insert(0,'.')
import map_video as mv
a=[x for x in mv.list_assets() if 'ses-20200925' in x['path']][0]
m=mv.session_meta(a); f=mv.open_nwb(a); tr=m['trials']; go=mv.go_cues(f,tr)
keep=mv.good_trials(tr)&(np.array(tr['outcome'])=='hit')
t=time.time(); W=mv.marker_windows(f,'Jaw',go[keep],mv.ALL_BINS); print('windows one marker', time.time()-t, W.shape)
g=f['acquisition/BehavioralTimeSeries/Camera0_side_JawTracking/data']; print(g.shape, g.chunks, g.compression)
t=time.time(); d=g[:, :2]; print('full read', time.time()-t)
y=(np.array(tr['trial_instruction'])[keep]=='right').astype(int)
t=time.time(); [mv.decode_auc(W[:,b].reshape(len(y),-1), y, 1) for b in range(10)]; print('10 calls', time.time()-t)
"
```

```
Sun Dec 13 12:12:18 UTC 2026
windows one marker 1.9388840198516846 (171, 31, 5, 2)
(863084, 3) None None
full read 3.6834444999694824
10 calls 1.93599271774292
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
p='map_video.py'; s=open(p).read()
old='''            for reading in (("a", "b", "c") if sname == "S" else ("a", "c")):
                res[(sname, nm, reading)] = [_session_auc(w, y, b_delay, reading, s) for s in seeds]'''
new='''            for (sn, reading), n_seeds in READINGS.items():
                if sn == sname:
                    res[(sname, nm, reading)] = [_session_auc(w, y, b_delay, reading, s) for s in seeds[:n_seeds]]'''
assert old in s; s=s.replace(old,new)
old='''    instructed (= licked) direction. Delay epoch: readings (a), (b) and (c) of _features for set
    S, (a) and (c) for set D (reading (b) is left out there for run time; in set S it gives the
    same outcome as (a)), each under every seed in `seeds` (the seed of the 20 outer folds and
    the inner folds).'''
new='''    instructed (= licked) direction. Delay epoch: the readings of READINGS (trial set, reading of
    _features), each under the first n of `seeds` (the seed of the 20 outer folds and the inner
    folds).'''
assert old in s; s=s.replace(old,new)
old='''    `seed_response`, whole (0.15 to 1.15 s) and second half (0.75 to 1.35 s).'''
new='''    `seed_response`, set D, whole (0.15 to 1.15 s) and second half (0.75 to 1.35 s).'''
assert old in s; s=s.replace(old,new)
old='''            per = [decode_auc('''
new='''            if sname != "D":
                continue
            per = [decode_auc('''
assert old in s; s=s.replace(old,new)
old='''ALL_BINS = np.concatenate([PRESAMPLE_BINS, DELAY_BINS, RESPONSE_BINS])
'''
new='''ALL_BINS = np.concatenate([PRESAMPLE_BINS, DELAY_BINS, RESPONSE_BINS])
# delay-epoch readings run, (trial set, marker features): number of seeds. All five seeds for the
# readings that can decide the outcome; the claim's seed alone for the two variants (b) and (c) on
# set S, for run time (the whole pass is about 35 min on four processes).
READINGS = {("S", "a"): 5, ("S", "b"): 1, ("S", "c"): 1, ("D", "a"): 5, ("D", "c"): 5}
'''
assert old in s; s=s.replace(old,new)
s=s.replace('''Pre-sample
    bins (chance check): reading (a), set D only (in set S the trials with 0.3 or 1.8 s delays have
    their sample epoch elsewhere), the first seed. Response epoch: reading (a), both sets,''','''Pre-sample
    bins (chance check): reading (a), set D only (in set S the trials with 0.3 or 1.8 s delays have
    their sample epoch elsewhere), the first seed. Response epoch: reading (a),''')
open(p,'w').write(s)
import json
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
s=''.join(C[25]['source'])
old='''for tset, readings_ in (("S", ("a", "b", "c")), ("D", ("a", "c"))):
    for reading in readings_:
        for kind in ("p", "f"):
            for k, s in enumerate(SEEDS):'''
new='''for (tset, reading), n_seeds in mv.READINGS.items():
        for kind in ("p", "f"):
            for k, s in enumerate(SEEDS[:n_seeds]):'''
assert old in s; s=s.replace(old,new)
s=s.replace('''print("CH range per reading over the five seeds:")''','''print("CH range per reading over its seeds (five for S-a, D-a, D-c; the claim's seed for S-b, S-c):")''')
C[25]['source']=s
s=''.join(C[27]['source'])
s=s.replace('''for tset in ("S", "D"):
    for win''','''for tset in ("D",):
    for win''')
s=s.replace("seed of that claim; claim readings","seed of that claim, trial set D; claim readings")
C[27]['source']=s
s=''.join(C[22]['source'])
s=s.replace("(b) the single frame, x and y (2 features; set S only, for run time)","(b) the single frame, x and y (2 features; set S only)")
s=s.replace("The decoder's folds use the claim's seed and the four seeds 1000 to 4000 above it;","The decoder's folds use the claim's seed and the four seeds 1000 to 4000 above it, for S-a, D-a and D-c; S-b and S-c are run under the claim's seed only, for run time;")
C[22]['source']=s
json.dump(nb,open(p,'w'),indent=1)
EOF
grep -n "for (tset" -A3 reproduce_wang_2025.ipynb | head; date -u
```

```
453:   "source": "mouse_of = {s: paper_meta[s][\"mouse\"] for s in marker}\ndef table(tset, reading, kind, k):\n    j = 0 if kind == \"p\" else 1\n    return pd.DataFrame({\"session\": list(marker), \"mouse\": [mouse_of[s] for s in marker],\n                         \"jaw\": [marker[s][\"auc\"][(tset, \"Jaw\", reading)][k][j] for s in marker],\n                         \"nose\": [marker[s][\"auc\"][(tset, \"Nose\", reading)][k][j] for s in marker]})\n\ndef ch_test(df, rng):\n    sel = df[(df.jaw >= 0.65) | (df.nose >= 0.65)]\n    keep = sel.mouse.map(sel.mouse.value_counts()) >= 2\n    sel = sel[keep]\n    obs, null, p = mv.calinski_null(sel[[\"nose\", \"jaw\"]].to_numpy(), sel.mouse.to_numpy(), rng)\n    per_mouse = sel.assign(nose_gt=sel.nose > sel.jaw).groupby(\"mouse\").nose_gt.mean()\n    return dict(sessions=len(sel), mice=sel.mouse.nunique(), CH=obs, null_mean=null.mean(), null_sd=null.std(),\n                p=p, nose_mice=int((per_mouse > 0.5).sum()), jaw_mice=int((per_mouse < 0.5).sum()))\n\nrows = []\nfor (tset, reading), n_seeds in mv.READINGS.items():\n        for kind in (\"p\", \"f\"):\n            for k, s in enumerate(SEEDS[:n_seeds]):\n                r = ch_test(table(tset, reading, kind, k), np.random.default_rng(s + 1))\n                rows.append(dict(trials=tset, decoder=reading, auc=kind, seed_offset=s - S6E, **r))\nres6e = pd.DataFrame(rows)\nres6e[\"within tol\"] = (res6e.CH - 12.57).abs() <= 1.257\nres6e[\"reproduced\"] = res6e[\"within tol\"] & (res6e.p < 0.001) & (res6e.nose_mice > 0) & (res6e.jaw_mice > 0)\npd.set_option(\"display.width\", 200)\nprint(res6e.round(3).to_string(index=False))\nprint(\"CH range per reading over its seeds (five for S-a, D-a, D-c; the claim's seed for S-b, S-c):\")\nprint(res6e.groupby([\"trials\", \"decoder\", \"auc\"]).CH.agg([\"min\", \"max\", \"mean\"]).round(2).to_string())\nprint(\"rows within tolerance:\", int(res6e[\"within tol\"].sum()), \"of\", len(res6e), \"| rows meeting the whole criterion:\", i
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
import json, ast
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
s=''.join(C[25]['source'])
i=s.index('for (tset, reading), n_seeds'); j=s.index('res6e = pd.DataFrame(rows)')
blk=s[i:j].split('\n'); blk=[blk[0]]+[l[4:] if l.startswith('        ') else l for l in blk[1:]]
s=s[:i]+'\n'.join(blk)+s[j:]; C[25]['source']=s
json.dump(nb,open(p,'w'),indent=1)
for k,c in enumerate(C):
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
print(s[s.index('rows = []'):s.index('res6e = pd')])
EOF
cd ../..; python tools/entry.py check entries/wang-2025 2>&1 | tail -5
```

```
rows = []
for (tset, reading), n_seeds in mv.READINGS.items():
    for kind in ("p", "f"):
        for k, s in enumerate(SEEDS[:n_seeds]):
            r = ch_test(table(tset, reading, kind, k), np.random.default_rng(s + 1))
            rows.append(dict(trials=tset, decoder=reading, auc=kind, seed_offset=s - S6E, **r))

/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
0 error(s)
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
import json, uuid
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p))
print(nb.get('nbformat'), nb.get('nbformat_minor'), [('id' in c) for c in nb['cells']][:3])
for c in nb['cells']:
    if 'id' not in c and nb.get('nbformat_minor',0)>=5: c['id']=uuid.uuid4().hex[:8]
json.dump(nb,open(p,'w'),indent=1)
EOF
cd ../..; date -u; python tools/entry.py all entries/wang-2025 2>&1 | tail -15; date -u
```

```
4 5 [True, True, True]
Sun Dec 13 12:13:10 UTC 2026
Installed kernelspec registry-wang-2025 in executed/wang-2025/.venv/share/jupyter/kernels/registry-wang-2025
0 error(s)
pass  reproduce_wang_2025.ipynb  (3210 s)
Sun Dec 13 13:06:52 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;nb=json.load(open('executed/wang-2025/reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code' or i not in (6,10,11,15,23,24,25,26,27,33): continue
  print('=====',i,c['metadata'].get('tags'))
  for o in c.get('outputs',[]):
    if o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
    t=o.get('text') or o.get('data',{}).get('text/plain','')
    print(''.join(t)[:9000])
"
```

```
===== 6 ['decoder-check']
C   0.01: max |coef - sklearn| 3.6e-09, batched vs single 2.8e-17
C    0.1: max |coef - sklearn| 3.6e-09, batched vs single 2.8e-17
C    1.0: max |coef - sklearn| 8.3e-08, batched vs single 5.6e-17
C   10.0: max |coef - sklearn| 8.6e-09, batched vs single 0.0e+00
C  100.0: max |coef - sklearn| 8.0e-09, batched vs single 6.9e-17
AUC with ties: helper 0.549277, sklearn 0.549277

decoder on shuffled labels, 10 draws: AUC mean 0.487, s.d. 0.038

===== 10 ['too-large-video']
368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 23.9 ms per frame -> 4.5 h to stream this session once
for the paper's 34 sessions with video: about 154 h at this rate, before any training

===== 11 ['embeddings-available']
Drive folder: HTTP 200, title 'MAP_aligned_embed_vecs - Google Drive'; 50 session files listed on the first page, e.g. ['SC026_20190805_21_aligned_embed.pkl', 'SC026_20190806_22_aligned_embed.pkl', 'SC026_20190808_23_aligned_embed.pkl']
The folder has no DOI or version: its content can change, so it is not used (protocol, author step 1.4).

session_latents.pkl: dict 106 sessions; first SC026_080519 -> list 16 arrays of shape [(120, 112)]
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 -c "
import json;nb=json.load(open('reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']): print(i,c['cell_type'],c['metadata'].get('tags'), ''.join(c['source'])[:60].replace(chr(10),' '))
"; date -u
```

```
0 markdown [] # Wang et al. (2025) on DANDI:000363  Paper. Wang, Kurgyis, 
1 code [] import os, io, json, re, time, zlib, zipfile, pickle, pickle
2 markdown [] ## Data check  Every session's metadata, units table columns
3 code [] assets = mv.list_assets(mv.VERSION) with ThreadPoolExecutor(
4 code ['sanity'] print("files", len(assets), "| total size %.1f GB" % (sum(a[
5 markdown [] Checks of the description against the values, stated:  - 28 
6 code ['decoder-check'] # check of the decoder helpers on synthetic data (fit_logist
7 markdown [] ## Video: what the dataset holds  The paper's embedding and 
8 code [] # authors' deposit (Zenodo), read by range requests; the pic
9 code ['finding-video-missing'] newest = mv.list_assets(mv.VIDEO_VERSION) key = lambda p: re
10 code ['too-large-video'] # time to read the video of one session (newest version), to
11 code ['embeddings-available'] # the embeddings the claims file names as the alternative in
12 markdown [] ## Claim link-authors-deposit  > The authors' processed-data
13 code ['claim:link-authors-deposit'] ds_names = collections.Counter(a.replace(",", "") for m in m
14 code ['claim:link-authors-deposit'] matched = {s: m for s, m in paper_meta.items() if m is not N
15 code ['authors-trials'] asset_by_path = {a["path"]: a for a in assets} # the authors
16 markdown ['conclusion'] **Result: reproduced.** All 16 areas of `area2anno.json` hav
17 markdown [] ## Data check: the authors' own export of one session  The d
18 code ['finding-annotation-classified-only'] import scipy.io as sio ex = sio.loadmat(io.BytesIO(dep.read(
19 markdown [] ## Claim data-scale  > The analysis covers more than 50,000 
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; cat > $TMPDIR/w/edit3.py <<'PYEOF'
import json
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
C[7]['source'] = src(7) + "\n\nThe last cell of the section looks at the two sources of embeddings the claims file names: the authors' Google Drive folder, linked from their code's README, and `session_latents.pkl` in the Zenodo deposit."
C[16]['source'] = """**Result: reproduced.** All 16 areas of `area2anno.json` have at least one of their names among the dataset's annotations (162 of the 623 names occur), and all 106 session names match one dataset file each (100%), from 21 mice, with as many files as named sessions on each of the 101 days.

The matched sessions do not agree exactly on trials under the exclusions the Methods state: the deposit's Fig. 6 and 7 trial groups are 0 to 57 trials (median 27) smaller than the correct trials those exclusions keep, and equal in 1 session of 106. The cell `authors-trials` finds the rule behind the difference. Keeping the trials that `auto_water` flags, keeping only trials with the 1.2 s delay, and leaving out the first 10 trials of each session gives the deposit's count of left and of right trials exactly in 97 of the 106 sessions (0 to 3 more in the other 9). In the one session whose trial numbers the deposit gives (SC043_20200925), the rule gives the same 152 trials. None of the three rules is stated in the paper."""
C[21]['source'] = """**Result: reproduced, resting on an assumption.** The readings disagree, so the one the paper best supports is adopted: units labelled "good" in `unit_quality`, the good/multi label of the authors' own export (cell above, 253 good units on the probe in both), over the paper's 106 sessions. These hold 90,324 units, 52,649 of them above 2 Hz, and the annotated ones fall in 13 Allen major divisions with ALM apart. With `classification` "good", the only units with an annotation in the files, the same sessions hold 42,259 units (28,606 above 2 Hz), below 50,000. Over all 174 sessions they hold 69,453. The 71 sessions with video in the newest version hold 58,341 `unit_quality` "good" units (34,049 above 2 Hz) and 25,631 `classification` "good" units.

The structure count does not rest on a few units: with `classification` "good" over the 106 sessions the smallest major divisions hold 160 (Pons), 458 (Pallidum) and 492 (Olfactory areas) units. The count of 16 area groups nests (Thalamus holds MD, VM and VAL; Midbrain holds SC, MRN, SNr and PPN), so the 13 major divisions are the count to read; it is above 12 under every reading except the 71 sessions with video (11)."""
C[28]['source'] = """**Result: partially reproduced, resting on an assumption, and sensitive to the seed.** The readings give different outcomes, so the one the paper best supports is adopted: the authors' trial set (D, reconstructed from their deposit, cell `authors-trials`), one value per marker (c, y of the five frames: the Methods' marker features are "3 markers times the 5 time points", and the deposit's "jaw height" is the dataset's y), and the session AUC as the mean of the test-fold AUCs (f, as the Methods define the neurons' decoding AUC). Under the claim's seed, 32 sessions from 10 mice pass the selection, and the Calinski-Harabasz score of the mouse labels is 16.72, against a null of 1.04 ± 0.44 (p < 0.001; no shuffle reached it). In 4 mice the nose is the more informative marker in most sessions, and in 6 the jaw. The clustering and the two kinds of mice hold, and the score is above 12.57 ± 1.257. Over the five seeds this reading gives 13.15 to 18.88, inside the tolerance under 2 of them.

The other readings, with p < 0.001 and both kinds of mice in every row:
- D with x and y (a) and the pooled AUC (p): 13.68 under the claim's seed, inside the tolerance under 4 of 5 seeds (10.11 to 13.82).
- D, (a), per-fold AUC: 7.80 to 14.54, inside under 1 of 5.
- D, (c), pooled AUC: 17.44 to 19.18, above under all 5.
- The stated exclusions (S), as in the first round: 7.97 to 10.11 with (a) and the pooled AUC, 6.63 to 8.71 per fold, all below. Under the claim's seed only, (b) gives 10.67 (pooled) and 6.63 (per fold), and (c) gives 19.01 (pooled) and 8.28 (per fold).

6 of the 34 runs meet the whole criterion. The trial set raises the score by about 4 under (a), the y coordinate raises it further under the pooled AUC, and the fold seed alone moves it by up to 6.7 within one reading. The chance check holds: in the pre-sample bins the AUC is 0.506 for the jaw and 0.501 for the nose, and no session reaches 0.65. The tongue clock check holds in all 106 sessions: tongue likelihood rises at the go cue (median 0.489) and not 1 s earlier (median -0.001).

The marker half of fig6-marker-vs-embedding-decoding (cell `marker-response-auc`; that claim stays blocked) gives a response-epoch AUC of 0.772 ± 0.007 s.e.m. for the better of jaw and nose per session and 0.742 for the jaw alone, against the paper's 0.88 ± 0.01. The claim's third reading, all three markers with the tongue, is not run here."""
C[32]['source'] = """## Summary

| Claim | Outcome |
|---|---|
| link-authors-deposit | reproduced (the deposit's trial selection is reconstructed, cell `authors-trials`) |
| data-scale | reproduced (assumption: `unit_quality` "good", the paper's 106 sessions) |
| fig6e-marker-clustering | partially reproduced (assumption: the authors' trial set, y of each marker, mean of the fold AUCs; CH 16.72 against 12.57 ± 1.257 under the claim's seed, inside under 2 of 5 seeds; p < 0.001; both kinds of mice) |
| fig6-marker-vs-embedding-decoding | blocked, data_missing (the embedding half); the marker half gives 0.772 against 0.88 |
| the other 26 claims | blocked, data_missing: they need the autoencoder embedding (or the end-to-end networks) of the raw video, which the pinned version does not hold and which 72 of the paper's 106 sessions lack in every version; the authors' embeddings are on a Google Drive folder that is not pinned |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

How the analysis differs from the paper's. The marker decoding of fig6e uses ten time bins 100 ms apart in the trimmed delay epoch, not every 3.4 ms bin. Its trial set, marker features and session AUC are not given in the paper; the reading adopted uses the trial set reconstructed from the authors' deposit, which adds three rules the paper does not state (`auto_water` trials kept, 1.2 s delay only, first 10 trials left out), and the readings give scores from 6.63 to 19.18.

What was found about the dataset.
- The version the paper cites (0.230822.0128) holds no video. The newest version (0.231012.2129) has video for 71 of the 174 sessions, and for 34 of the paper's 106; 72 of the paper's sessions, from 13 mice, have video in no version (cell `finding-video-missing`). Streaming the video of one session takes hours (cell `too-large-video`).
- `anno_name` holds a CCF annotation only for units whose `classification` is "good" (71,305 of 272,227 units). The authors' own export annotates every unit of the probe it holds (cell `finding-annotation-classified-only`).
- In one session (SC017_20190216_162508_s4) `classification` is a float64 column of NaN for all 1,852 units, where every other file holds the strings "good" and "unlabelled"; all 1,852 units carry an annotation (cell `finding-classification-nan`). The newest version has the same (cell `finding-newest-version`).
- The trial table columns (`outcome`, `early_lick`, `free_water`, `auto_water`, `trial_instruction`) have empty descriptions; `free_water` and `auto_water` are two undescribed water flags, and the authors' own trial selection excludes the first and keeps trials the second flags (cell `authors-trials`). The trials also differ in delay duration (1.2 s in most, 0.3, 1.8 and others in some), which no column names; it can be read only from the event times. The newest version has the same descriptions, and the same `anno_name` coverage (cell `finding-newest-version`).

Checks that passed: unit, trial and tracking counts; CCF coordinates within the Allen volume; tracking at 3.4 ms per frame; the tracking shares the trial clock (tongue visibility rises at the go cue in all 106 sessions, not with the go cue shifted 1 s); the authors' export and the NWB file agree on trials kept (276) and unit quality labels for the session-probe compared; the decoder agrees with scikit-learn and is at chance on shuffled labels and before the sample epoch (cell `decoder-check`, and the pre-sample AUC above)."""
json.dump(nb,open(p,'w'),indent=1)
PYEOF
python $TMPDIR/w/edit3.py; grep -c "—" reproduce_wang_2025.ipynb map_video.py; grep -n -i "rather" reproduce_wang_2025.ipynb map_video.py README.md | head
```

```
reproduce_wang_2025.ipynb:0
map_video.py:0
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
import json
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
s=''.join(C[28]['source'])
a="- D, (a), per-fold AUC: 7.80 to 14.54, inside under 1 of 5."; assert a in s
s=s.replace(a,"- D, (a), per-fold AUC: 7.80 to 14.54, inside under none of the 5.")
a="The trial set raises the score by about 4 under (a)"; assert a in s
s=s.replace(a,"The trial set raises the mean score over the seeds by about 3 under (a) (8.88 to 12.36 pooled, 7.51 to 10.56 per fold)")
C[28]['source']=s
json.dump(nb,open(p,'w'),indent=1)
EOF
cat README.md
```

```
# Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025) from dandiset 000363

Tests the findings of [Wang et al. (2025)](https://doi.org/10.1038/s41593-025-02114-x) that can be
tested on [DANDI:000363](https://dandiarchive.org/dandiset/000363/0.230822.0128), the Mesoscale
Activity Map Dataset, at the version the paper cites (0.230822.0128). That version holds the
Neuropixels units, the trials and the DeepLabCut jaw, nose and tongue tracking of 174 sessions from
28 mice, but no video. The paper's main analyses predict activity and choice from an autoencoder
embedding of the raw video, or from networks trained end to end on it. The newest version
(0.231012.2129) has video for only 34 of the paper's 106 sessions, so those analyses are blocked.

| Claim | Outcome |
|---|---|
| The authors' processed-data deposit links to the dataset (areas and sessions) | Reproduced |
| More than 50,000 neurons in more than a dozen structures | Reproduced (rests on an assumption about the unit label) |
| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced |
| The 27 claims on the video embedding or end-to-end networks (Figs. 2 to 7, Extended Data, Supplementary) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
p='README.md'; s=open(p).read()
rep=[("| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced |",
"| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced (rests on assumptions about the trial set, the marker coordinate and the AUC; the score depends on the seed) |"),
("| The 27 claims on the video embedding or end-to-end networks (Figs. 2 to 7, Extended Data, Supplementary) | Blocked: data missing |",
"| The 27 claims on the video embedding or end-to-end networks (Figs. 2 to 7, Extended Data, Supplementary) | Blocked: data missing (the authors' embeddings are on a Google Drive folder that is not pinned) |"),
("""Labels come from the authors' Zenodo deposit (doi:10.5281/zenodo.16740783): the paper's grouping of
CCF names into areas, the names of its 106 sessions, and the Allen hierarchy table. Every
measurement comes from the dataset.""","""Labels come from the authors' Zenodo deposit (doi:10.5281/zenodo.16740783): the paper's grouping of
CCF names into areas, the names of its 106 sessions with the trial counts of their Fig. 6 and 7
trial groups, the trial numbers of one example session, and the Allen hierarchy table. From these the
notebook reconstructs the authors' trial selection, which adds three rules to the exclusions the
Methods state: trials flagged `auto_water` are kept, only trials with the 1.2 s delay are used, and
the first 10 trials of a session are left out. Every measurement comes from the dataset."""),
("""file agree on the trials kept and on the unit quality labels. What""","""file agree on the trials kept and on the unit quality labels; and that the choice decoder agrees
with scikit-learn and is at chance on shuffled labels and before the sample epoch. What"""),
("""trial columns without descriptions.""","""trial columns without descriptions, among them two water flags that the authors' own selection
treats differently, and a delay duration that differs between trials and that no column names."""),
("""It takes about 35 minutes, 25 of them decoding choice
  from the markers in 106 sessions on four processes.""","""It takes about 55 minutes, 38 of them decoding choice
  from the markers in 106 sessions on four processes."""),
("""the paper's trial exclusions, the
  marker windows""","""the paper's trial exclusions and the
  authors' trial selection as reconstructed, the marker windows"""),
]
for a,b in rep:
    assert a in s, a[:40]; s=s.replace(a,b)
open(p,'w').write(s)
s=open('entry.yaml').read(); s=s.replace("runtime_minutes: 35","runtime_minutes: 55"); open('entry.yaml','w').write(s)
EOF
date -u
```

```
Sun Dec 13 13:08:26 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
p='map_video.py'; s=open(p).read()
a='''  `free_water` and the `auto_water` columns (assumption: the files' two columns for water given
  without a choice; neither has a description).'''
assert a in s
s=s.replace(a,'''  `free_water` and the `auto_water` columns in `good_trials` (trial set S; assumption: the files'
  two columns for water given without a choice; neither has a description). The authors' own
  selection keeps the `auto_water` trials (`authors_trials`, set D).''')
open(p,'w').write(s)
EOF
cd ../..; date -u; python tools/entry.py all entries/wang-2025 2>&1 | tail -3; date -u
```

```
Sun Dec 13 13:08:31 UTC 2026
Installed kernelspec registry-wang-2025 in executed/wang-2025/.venv/share/jupyter/kernels/registry-wang-2025
0 error(s)
pass  reproduce_wang_2025.ipynb  (3111 s)
Sun Dec 13 14:00:32 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json;nb=json.load(open('executed/wang-2025/reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code' or i not in (10,11,23,25,26,27,33): continue
  print('=====',i)
  for o in c.get('outputs',[]):
    if o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
    t=o.get('text') or o.get('data',{}).get('text/plain','')
    t=''.join(t); print(t[-1400:] if i==25 else t[:1500])
"
```

```
===== 10
368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 26.5 ms per frame -> 5.0 h to stream this session once
for the paper's 34 sessions with video: about 170 h at this rate, before any training

===== 11
Drive folder: HTTP 200, title 'MAP_aligned_embed_vecs - Google Drive'; 50 session files listed on the first page, e.g. ['SC026_20190805_21_aligned_embed.pkl', 'SC026_20190806_22_aligned_embed.pkl', 'SC026_20190808_23_aligned_embed.pkl']
The folder has no DOI or version: its content can change, so it is not used (protocol, author step 1.4).

session_latents.pkl: dict 106 sessions; first SC026_080519 -> list 16 arrays of shape [(120, 112)]

===== 23
106 sessions decoded in 38.3 min; peak memory of this process 1.17 GB

===== 25
e       False
     D       c   p         4000        28     9 17.440      1.056    0.465 0.0          4         5       False       False
     D       c   f            0        32    10 16.723      1.043    0.435 0.0          4         6       False       False
     D       c   f         1000        31     9 13.775      1.046    0.425 0.0          4         5        True        True
     D       c   f         2000        30     9 18.409      1.021    0.433 0.0          4         5       False       False
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; grep -l "verifications:" attempts/*.yaml | head -3; python3 -c "
import json,glob
for f in glob.glob('schemas/*attempt*'):
  s=json.load(open(f)); v=s['properties'].get('verifications'); print(f); print(json.dumps(v,indent=1)[:3500])
"
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/adams-2017-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
schemas/attempt.schema.json
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A12 "^verifications:" attempts/allen-2026-01.yaml | head -30; grep -n "verifier\|by:" attempts/*.yaml | grep "by:" | sort | uniq -c | sort -rn | head -5; head -30 transcripts/wang-2025/verifier-1.md | cut -c1-300
```

```
606:verifications:
607-- date: '2026-11-25'
608-  kind: agent
609-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
610-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
611-    and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
612-    claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had no
613-    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
614-  results:
615-  - claim: fig1b-metabolic-rate
616-    agrees: true
617-    outcome: reproduced
618-    reason: Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey control
      1 attempts/zynudheen-2026-01.yaml:540:  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
      1 attempts/zynudheen-2026-01.yaml:378:  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
      1 attempts/zhuang-2025-01.yaml:85:  blocked_by: other
      1 attempts/zhuang-2025-01.yaml:734:  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
      1 attempts/zhuang-2025-01.yaml:648:  blocked_by: data_missing
# wang-2025 · verifier-1 · run 49099498332

[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; grep -n "^verifications\|^findings_review\|^questions" attempts/wang-2025-02.yaml; cat questions/wang-2025.yaml 2>/dev/null | head -20; python3 -c "import yaml,ruamel" 2>&1
```

```
Exit code 1
Sun Dec 13 14:01:00 UTC 2026
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml,ruamel
ModuleNotFoundError: No module named 'ruamel'
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/rec.py <<'PYEOF'
import yaml
p='attempts/wang-2025-02.yaml'
d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}

d['inputs'][0]['what']=("From the authors' processed-data deposit, read by range requests from MapVideoAnalysisProcessedData.zip, "
 "area2anno.json (the paper's grouping of CCF annotation names into 16 areas), cal4cat-delay.pickle (the 106 session names of Figs. 6 and 7 "
 "and the trial counts of their trial groups, loaded after checking that the pickle references numpy only), "
 "mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx (the Allen hierarchy, for major divisions), "
 "fig6_example_marker.pickle (the trial numbers and jaw height trace of one example session, used to check the reconstructed trial selection "
 "and which tracking coordinate the paper calls jaw height), ephys_for_e2e/map-export_SC065_20210506_174036_s7_p1.mat (the authors' export "
 "of one session and probe, compared with the NWB file), and session_latents.pkl (opened only to show what it holds). Labels, session names "
 "and trial selections only; no measurement is taken from them.")

old_blk=("The authors' go-cue aligned embeddings are linked from their code's README in a Google Drive folder, which is not pinned, so it cannot be used. "
 "The pinned Zenodo deposit holds session_latents.pkl, which, inspected while preparing (not in the notebook), holds 16 maps of 120 by 112 per session, "
 "the decoders' weights, not per-trial embeddings. For the 34 sessions with video, streaming the frames of one session took 3.1 h in the executed run "
 "(16.4 ms per frame, 680,502 frames; 20.8 and 63.5 ms per frame in earlier runs), about 105 h for the 34 sessions, before an autoencoder is trained "
 "(cell too-large-video), so the subset with video is also too large to test here.")
new_blk=("The authors' go-cue aligned embeddings are in a Google Drive folder linked from their code's README. It is public (cell embeddings-available "
 "lists 50 session files on its first page) but has no DOI or version, so it is not pinned and cannot be used as an input. The pinned Zenodo deposit "
 "holds session_latents.pkl, which holds 16 arrays of 120 by 112 for each of 106 sessions (cell embeddings-available), spatial maps, not per-trial "
 "embeddings. For the 34 sessions with video, streaming the frames of one session took 5.0 h in the executed run (26.5 ms per frame, 680,502 frames), "
 "about 170 h for the 34 sessions, before an autoencoder is trained (cell too-large-video), so the subset with video is also too large to test here.")
n=0
for o in d['outcomes']:
    if o['outcome']=='blocked':
        assert old_blk in o['notes'], o['claim']
        o['notes']=o['notes'].replace(old_blk,new_blk); n+=1
print('blocked updated', n)
o=O['fig6-marker-vs-embedding-decoding']
a="The marker half could be computed from the tracking, but the claim compares it with the embedding."
assert a in o['notes']
o['notes']=o['notes'].replace(a,"The marker half is computed (cell marker-response-auc): over the 106 sessions, on the authors' trial set "
 "(see fig6e-marker-clustering) with the five-frame x and y decoder, the response-epoch AUC is 0.772 +/- 0.007 s.e.m. for the better of jaw and nose "
 "per session (0.752 in the second half of the epoch) and 0.742 for the jaw alone (0.721), against the paper's 0.88 +/- 0.01. The claim's third "
 "reading, all three markers with the tongue, was not run. The marker half does not decide the claim, which compares it with the embedding.")

o=O['link-authors-deposit']
o['notes']=("All 16 areas of area2anno.json have at least one name among the dataset's anno_name values after removing commas (162 of the 623 names occur; "
 "from 1 of 1 for the single-structure areas to 40 of 74 for thalamus). All 106 session names of cal4cat-delay.pickle match exactly one dataset file (100%), "
 "the _s<n> suffix matching the identifier's, with as many files as named sessions on each of the 101 days; they come from 21 mice (SC026 to SC067). "
 "Under the exclusions the Methods state, the matched sessions do not agree exactly on trials. The deposit's trial groups (samp) are 0 to 57 (median 27) "
 "trials smaller than the correct trials those exclusions keep here, equal in 1 of 106; on the one session and probe the deposit exports (SC065_20210506_s7), "
 "the export and the NWB file agree on 545 trials and on 276 kept, while the deposit uses 244. The difference is reconstructed (cell authors-trials). "
 "Keeping the trials auto_water flags, keeping only trials with the 1.2 s delay, and leaving out the first 10 trials of each session gives the deposit's "
 "number of left and of right trials exactly in 97 of 106 sessions (0 to 3 more in the other 9; leaving out 9 or 11 first trials matches 49 or 54). "
 "In the one session whose trial numbers the deposit gives (SC043_20200925, fig6_example_marker.pickle), the rule gives the same 152 trials, while the "
 "stated exclusions keep 171, of which 144 are the authors'.")
o['deviations']=["The comparison of trial counts and the reconstruction of the authors' trial selection are additions to the criterion; they do not decide the outcome."]

o=O['data-scale']
o['notes']=o['notes'].replace("and the annotated units fall in 16 groups of the paper's area grouping with ALM (13 Allen major divisions with ALM apart from isocortex).",
 "and the annotated units fall in 13 Allen major divisions with ALM apart from isocortex (16 groups of the paper's area grouping with ALM, but these nest: "
 "Thalamus holds MD, VM and VAL, and Midbrain holds SC, MRN, SNr and PPN, so the major divisions are the count to read).")
a="Every reading gives more than 12 structures (16 groups)."
assert a in o['notes']
o['notes']=o['notes'].replace(a,"Every reading gives more than 12 major divisions (13), except the 71 sessions with video (11). The count does not rest on a few units: "
 "with classification good over the 106 sessions the smallest divisions hold 160 (Pons), 458 (Pallidum) and 492 (Olfactory areas) units, "
 "and ALM, the largest, 12,683.")

o=O['fig6e-marker-clustering']
o['outcome']='partially_reproduced'
o['assumed']=True
o['seed_sensitive']=True
o['measured']=[16.72, 1.04]
o['notes']=("The readings give different outcomes; the outcome is that of the reading adopted as an assumption (deviations): the authors' trial set (D), "
 "y of the five frames of each marker (c), and the session AUC as the mean of the 20 test-fold AUCs (f). Under the claim's seed, 32 of the 106 sessions, "
 "from 10 mice with two or more such sessions, are kept by the 0.65 selection. The Calinski-Harabasz score of the mouse labels is 16.72, against a null "
 "of 1.04 +/- 0.44 s.d. (no shuffle of 1,000 reached it, p < 0.001). In 4 mice the nose AUC exceeds the jaw AUC in most sessions and in 6 the reverse, "
 "so both kinds occur. The score is above 12.57 +/- 1.257; over the five seeds it is 16.72, 13.78, 18.41, 18.88 and 13.15, inside the tolerance under "
 "2 of them. The other readings (p < 0.001 and both kinds of mice in all 34 runs): D with x and y of the five frames (a) and the pooled out-of-fold AUC "
 "(p), 13.68 under the claim's seed and 10.11 to 13.82 over the seeds, inside under 4 of 5; D, (a), per-fold, 7.80 to 14.54, inside under none; D, (c), "
 "pooled, 17.44 to 19.18, above under all 5; the stated exclusions (S), as in the first round, (a) pooled 7.97 to 10.11 and per-fold 6.63 to 8.71, "
 "all below; and under the claim's seed only, S with the single frame (b) 10.67 pooled and 6.63 per fold, S with (c) 19.01 pooled and 8.28 per fold. "
 "6 of the 34 runs meet the whole criterion. The fold seed alone moves the score by up to 6.7 within one reading, more than the tolerance. Without "
 "the 0.65 selection, over all 106 sessions of 21 mice, CH is 5.26 against 1.01 +/- 0.27 (set D, (a), pooled; p < 0.001). Mean delay-epoch AUC over "
 "the 106 sessions (D, (a), pooled) is 0.611 for the jaw and 0.584 for the nose; in the pre-sample bins it is 0.506 and 0.501, and no session reaches "
 "0.65, so the decoder is at chance before the sample epoch. The criterion has no partial clause; the outcome is partially reproduced because the "
 "clustering and the two kinds of mice are present and the score, under the adopted reading and the claim's seed, is outside the tolerance.")
o['deviations']=[
 "The claim depends on fig6a-choice-from-video, which is blocked, but only for the decoder's readings, which the claims file states; the marker decoding needs no result of fig6a and is run here.",
 "The AUC is computed at ten bins 100 ms apart over the trimmed delay epoch (-1.05 to -0.15 s from the go cue), not at every 3.4 ms bin, to fit the run time.",
 "Assumption, trial set. The Methods state the exclusions (photoinhibition, free water, early licks, no response; Trial selection and cross-validation) but the authors' deposit uses fewer trials. The trial set adopted (D) is reconstructed from the deposit (cell authors-trials): the stated exclusions with the auto_water trials kept, only trials with the 1.2 s delay the paper describes, and not the first 10 trials of a session. It matches the deposit's left and right trial counts in 97 of 106 sessions and its trial numbers in the one session that gives them. The stated exclusions alone (S) are shown as a variant.",
 "Assumption, marker features. The paper does not describe the choice decoder. One value per marker per frame, the y coordinate of the five-frame window (c), is adopted, as the Methods give the marker features as 15-dimensional for three markers at five time points (Prediction of neural activity using embedding or markers) and Fig. 7b uses jaw height, which the deposit's example trace shows to be the dataset's y (correlation 0.998). For the nose, y is assumed by analogy. x and y of the five frames (a) and of the single frame (b) are shown as variants.",
 "Assumption, session AUC. The mean of the test-fold AUCs (f) is adopted, as the Methods define the neurons' choice decoding AUC that way (\"the average test-fold AUC across all cross-validation folds\", Defining choice-modulated neurons after subtraction of movement-related activity). The AUC of the pooled out-of-fold predictions (p) is shown as a variant.",
 "Readings S-b and S-c are run under the claim's seed only, for run time; S-a, D-a and D-c under all five seeds.",
 "Features are standardized within each training fold, and the penalty is chosen from C in 0.01 to 100 by inner fivefold cross-validation on ROC AUC, the grid of the paper's code (functions_for_r2.calculate_auc), as the decoder itself is not described (claims file, fig6a-choice-from-video reading (a)).",
]

F=d['findings']
assert F[3]['kind']=='metadata_insufficient' and 'free_water' in F[3]['statement']
F[3]['statement']=("The trial table's outcome, early_lick, free_water, auto_water and trial_instruction columns have empty descriptions in all 174 files. "
 "free_water and auto_water are two water flags whose difference is not said, and the authors' own trial selection for Figs. 6 and 7 excludes the "
 "first and keeps trials the second flags (cell authors-trials). The trials also differ in delay duration (1.2 s in most, 0.3, 1.8 and up to 2.5 s in "
 "others), which no column names; it can be read only from the event times.")
assert F[4]['kind']=='selection_undocumented'
F[4]['statement']=("The trial groups of the paper's Figs. 6 and 7 (cal4cat-delay.pickle in the authors' deposit) hold 0 to 57 (median 27) fewer trials "
 "per session than the correct trials left by the exclusions the Methods state (photoinhibition, free water, early licks, no response). The "
 "difference is reconstructed in the notebook (cell authors-trials). The authors keep trials flagged auto_water, use only trials with the 1.2 s delay, "
 "and leave out the first 10 trials of each session; this matches the deposit's left and right trial counts in 97 of 106 sessions and its trial "
 "numbers in the one session that gives them. None of the three rules is in the paper. Questions for the authors: are these the rules, what removes "
 "the 1 to 3 further trials in the other 9 sessions, and do the same rules apply to the other analyses?")
assert F[5]['kind']=='methods_unavailable' and 'decoder' in F[5]['statement']
F[5]['statement']=("The choice decoder of Fig. 6 is not described and its code is not public. For the single-marker decoding of Fig. 6e, questions for the "
 "authors: which marker coordinates were used (x and y, or one value per marker, as the 15 features for three markers in the activity prediction and "
 "the jaw height of Fig. 7b suggest), over which frames, which classifier and penalty, whether the session AUC pools the out-of-fold predictions or "
 "averages the fold AUCs, which trials, and at which time bins the delay-epoch AUC was averaged. The readings run here give scores from 6.63 to 19.18 "
 "against 12.57, and the fold seed alone moves the score by up to 6.7.")

V={'date':'2026-12-13','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 'reviewed':('The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper\'s '
  'full text. The verifier checked the archive\'s asset lists of both versions for the blocked claims, listed the Zenodo deposit, and tested the '
  'decoder helpers on synthetic data. Its report is transcripts/wang-2025/verifier-1-report.md.'),
 'results':[]}
R=V['results']
def add(claim, agrees, outcome, reason, response):
    R.append(dict(claim=claim, agrees=agrees, outcome=outcome, reason=reason, response=response))
blocked_resp_common=("The notebook's table now gives the archive-level reason, data_missing (point 11). A new cell (embeddings-available) fetches the "
 "authors' Google Drive folder: it is reachable and lists session files, but it has no DOI or version, so the protocol does not allow it as an input "
 "(author step 1.4), and the claim stays blocked. The same cell shows what session_latents.pkl holds, which the notes had cited from preparation only.")
add('link-authors-deposit', True, 'reproduced',
 "Cell 11: all 16 of 16 areas have at least one annotation name in the dataset. Cell 12: all 106 of 106 deposit sessions match a dataset file, 106 distinct files, and every one of the 101 days has as many files as named sessions.",
 "Outcome kept. In reply to point 3, a new cell (authors-trials) reconstructs the authors' further trial exclusions from the deposit (auto_water trials kept, 1.2 s delay only, first 10 trials left out), which match the deposit's trial counts in 97 of 106 sessions and its trial numbers in the one session that gives them; the notes say so.")
add('data-scale', True, 'reproduced',
 "Cell 16: in all 174 sessions there are 69,453 classification=\"good\" units (46,658 above 2 Hz), spread over 13 major divisions with ALM counted apart. That passes the criterion, which accepts either the pre- or post-2 Hz count. The result depends on the reading: the paper's 106 sessions with the classification label give only 42,259 (they pass only with unit_quality), and the 71 sessions with video in the newest version fail both the unit count and the structure count.",
 "Outcome kept, with its assumption. Added the units per major division and per area group asked for (smallest divisions 160, 458 and 492 units), and the conclusion and notes now say that the area groups nest and that the 13 major divisions are the count to read (point 10).")
add('fig6e-marker-clustering', True, 'partially_reproduced',
 "Cell 20: clustering by mouse is significant in all 20 runs (p = 0/1000). The null mean is 1.03-1.06, against the paper's 1.05 +/- 0.54. Both kinds of mice occur (3-4 \"nose\" mice, 5-7 \"jaw\" mice). But the CH score is 6.3-10.8 in every combination of decoder reading, AUC kind and seed, so it is never within 12.57 +/- 1.257.",
 "Outcome kept as partially reproduced, now resting on assumptions and marked seed-sensitive. The readings the verifier asked for were run: one value per marker (y, five frames) and the authors' trial set reconstructed from the deposit, besides the earlier ones. The scores now range from 6.63 to 19.18, and 6 of 34 runs meet the whole criterion, so the readings give different outcomes. The best-supported reading (authors' trials, y, mean of fold AUCs) is adopted as an assumption: CH 16.72 under the claim's seed, inside the tolerance under 2 of 5 seeds. A pre-sample chance check (0.506 jaw, 0.501 nose) was added. The per-session marker AUCs the verifier asked about are not in auc_delay_data_new.pickle, which holds per-neuron AUCs (34,196 values), and the paper does not print the number of sessions or mice in Fig. 6e.")
grp1=['fig2b-medulla-vs-midbrain','fig2b-area-ordering','edfig3-epochs','fig2e-method-improvement','fig2-ordering-across-methods','edfig1-reliable-unpredicted']
for c in grp1:
    add(c, True, 'blocked', "The pinned version holds no video: I checked the API, and 0 of 174 assets are +image. Version 0.231012.2129 has 71 video files, which cover only 34 of the paper's 106 sessions (cell 8). The end-to-end network and the embedding need raw video.", blocked_resp_common)
for c in ['fig3-thalamus-nonuniform','fig3e-nearest-neighbor','fig3f-thalamic-nuclei','thalamus-ev-not-rate','supfig2-noise-injection']:
    add(c, True, 'blocked', "The neuron set needs embedding explained variance above 0.01, and the embedding cannot be built (same reason as above).", blocked_resp_common)
for c in ['fig4b-medulla-leads','edfig6-offset-ev-correlation','fig5a-somatosensory-vs-alm','fig5b-po-vs-vm','fig5c-pretectal-vs-scm','fig5-significant-offsets','fig4e-alm-depth']:
    add(c, True, 'blocked', "All of these need explained variance from the embedding at each time shift.", blocked_resp_common)
for c in ['fig6a-choice-from-video','fig6d-mouse-clustering','edfig7-performance-correlation','fig7b-jaw-differs','fig7c-modulation-nonuniform','fig7d-alm-midbrain-vs-medulla','edfig10-subtraction-consistent']:
    add(c, True, 'blocked', "All of these need the embedding-based choice decoder or embedding predictions.", blocked_resp_common)
add('fig6-marker-vs-embedding-decoding', True, 'blocked',
 "Blocked (data_missing), with a testable half. The embedding half cannot be run. The marker half (response-epoch AUC 0.88) could be computed from the dataset's tracking with the notebook's own decoder, and was not.",
 "Outcome kept. The marker half is now computed (cell marker-response-auc): 0.772 +/- 0.007 s.e.m. for the better of jaw and nose per session, 0.742 for the jaw, against 0.88; the notes give it. " + blocked_resp_common)
add('supp-session-independent-autoencoder', True, 'blocked',
 "Blocked (data_missing; too_large for the subset that has video). Cell 9: streaming one session's video takes about 3.5 h, so about 120 h for the 34 sessions with video, before any training. 72 of the 106 sessions have no video in any version.",
 "Outcome kept; the notes give the timing of the new run (5.0 h for one session, about 170 h for the 34). " + blocked_resp_common)
assert len(R)==30 and len({r['claim'] for r in R})==30 and {r['claim'] for r in R}==set(O)
d['verifications']=[V]
yaml.safe_dump(d, open(p,'w'), sort_keys=False, width=120, allow_unicode=True, default_flow_style=False)
PYEOF
python3 $TMPDIR/w/rec.py && python tools/entry.py check entries/wang-2025 2>&1 | grep -v Warning | tail -5
```

```
blocked updated 27
0 error(s)
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import yaml
p='attempts/wang-2025-02.yaml'; d=yaml.safe_load(open(p))
r=[x for x in d['verifications'][0]['results'] if x['claim']=='fig6e-marker-clustering'][0]
r['response'] += (" On the other points: the decoder is checked against scikit-learn in a new cell (decoder-check), as the docstring said (point 5); "
 "the marker_windows docstring now says it takes the first frame at or after t, and that outliers are cleaned within each trial window (points 7 and 8); "
 "the spread over seeds is printed per reading and stated in the notes (point 4); the 100 ms bins stay a stated deviation for run time (point 9).")
yaml.safe_dump(d, open(p,'w'), sort_keys=False, width=120, allow_unicode=True, default_flow_style=False)
EOF
head -12 attempts/wang-2025-02.yaml; ls tools | head -40; grep -rn "attempt.schema" tools/*.py | head -3
```

```
schema_version: 3
id: wang-2025-02
datasets:
- archive: dandi
  id: '000363'
  version: 0.230822.0128
  doi: 10.48324/dandi.000363/0.230822.0128
  relation: reuses
paper: doi:10.1038/s41593-025-02114-x
date: '2026-12-13'
entry: wang-2025
provenance:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls tools | sed -n 40,80p; grep -n "def cmd_check\|attempts/" tools/entry.py | head -20
```

```
progress.py
protocol.sh
publish_site.py
readme_row.py
replicates.py
roots.py
runner
site_assets
site_worker
social_card.html
stage_files.py
submission.py
targets_diff.py
transcript.py
use_protocol.py
```

**Agent calls Bash**

```bash
cd  grep -n "attempt" tools/entry.py | head -30; ls tests | head
```

```
13:`check` validates entry.yaml, and the claims and attempt files that mention
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
90:    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
98:    """The identifiers of every dataset an attempt record used."""
113:def lookup(index: dict, attempt: dict):
114:    """The claims an attempt was tested on: the per-dataset file of its one dataset if there is one, else the
116:    one = dataset_id(attempt)
117:    if one is not None and (attempt.get("paper"), one) in index:
118:        return index[(attempt.get("paper"), one)]
119:    return index.get((attempt.get("paper"), None))
126:# Every entry's check reads every claims file and attempt record, so each text is parsed and validated once
254:    # Claims and attempts that go with this entry.
270:    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
272:    for path in sorted((ROOT / "attempts").glob("*.yaml")):
273:        attempt = load(report, path)
274:        if not isinstance(attempt, dict) or attempt.get("entry") != entry["name"]:
276:        validate(report, path, "attempt")
278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
279:        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
284:        # A repeat attempt's reconciliation points into the earlier record's findings and its own by number.
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/wang-2025 2>&1 | grep -v -i warning | tail -3; grep -c "—" attempts/wang-2025-02.yaml; grep -n -i "rather" attempts/wang-2025-02.yaml entries/wang-2025/README.md | head; python tools/entry.py run entries/wang-2025 2>&1 | tail -2; date -u
```

```
0 error(s)
0
pass  reproduce_wang_2025.ipynb  (3111 s, reused)
reused the executed copies of 2026-12-13 14:00 UTC: nothing the run reads has changed since (hash 6014b2d16286). Nothing was executed and no environment was built; --fresh runs it again.
Sun Dec 13 14:02:28 UTC 2026
```

**Agent**

I've worked through all 11 points of the round-1 report and re-run the entry. The run passes in about 52 minutes and `entry.py check` reports 0 errors. No outcome changed, but the reason behind fig6e-marker-clustering is now different.

**Outcomes**
- **link-authors-deposit:** reproduced, unchanged.
- **data-scale:** reproduced, unchanged, still resting on the `unit_quality` assumption.
- **fig6e-marker-clustering:** still partially reproduced, now marked as resting on assumptions and as sensitive to the seed.
  - The two readings the verifier asked for change the picture. Across 34 runs the score now ranges from 6.63 to 19.18, and 6 of those runs meet the whole criterion, so the readings disagree.
  - I adopted the reading the paper best supports: the authors' own trial set, one value per marker (the vertical coordinate), and the session AUC as the mean of the fold AUCs (how the Methods define the neurons' decoding AUC).
  - Under that reading the score is 16.72 against 12.57 ± 1.257, with p < 0.001 and both kinds of mice present. It falls inside the tolerance under only 2 of the 5 seeds.
  - Another reading (authors' trials, x and y of the marker, pooled AUC) is inside the tolerance under 4 of 5 seeds. The notes say all of this.
- **The other 27 claims:** still blocked as data_missing.

**What I added or corrected**
- **The authors' trial selection.** I worked it out from their Zenodo deposit. They keep the trials flagged `auto_water`, use only trials with the 1.2 s delay, and leave out the first 10 trials of each session.
  - This matches the deposit's left and right trial counts exactly in 97 of the 106 sessions.
  - It gives the same 152 trials in the one session whose trial numbers the deposit lists.
  - The deposit's "jaw height" trace is the dataset's y coordinate (correlation 0.998).
  - None of these three rules is in the paper. I rewrote the paper finding about undocumented selection to say so, and updated the finding on the trial columns.
- **The authors' Google Drive embeddings.** A new cell shows the folder can be reached and lists session files. It has no DOI or version, so the protocol does not let me use it, and the 27 blocked claims stay blocked. The same cell now shows what `session_latents.pkl` holds.
- **The marker half of fig6-marker-vs-embedding-decoding.** It is now computed: a response-epoch AUC of 0.772 ± 0.007 for the better of jaw and nose per session, against the paper's 0.88. The claim stays blocked because its other half needs the embedding.
- **New checks.**
  - The decoder now agrees with scikit-learn to within 1e-7.
  - It is at chance on shuffled labels.
  - It is at chance before the sample epoch (AUC 0.506 for the jaw, 0.501 for the nose).
  - The notebook now prints the number of units in each major division (the smallest holds 160).
- **Text fixes.** I fixed the helper docstrings, the blocked-reason wording, and the double counting of nested area groups. I also refreshed the video-timing numbers from the new run.
- **The record.** It now has the round-1 verification: the verifier agreed on all 30 outcomes, and each claim has its reason and my response. The record rates no finding `critical`, so there were no findings for the verifier to review, and the verifier reported no misreading of the claims file, so I added no questions.

**Not done**
- **Restricting the run to the deposit's exact trials.** The deposit's trial groups are bare masks with no trial numbers. The reconstructed rule takes their place.
- **Per-session marker AUCs from `auc_delay_data_new.pickle`.** That file holds per-neuron AUCs only, and the paper does not print how many sessions or mice Fig. 6e uses.
- **Three-marker reading with the tongue.** I did not run this reading of the marker-vs-embedding claim.
- **Fewer seeds for two variants.** To keep the run under 60 minutes, two variant readings on the Methods' stated exclusions use the claim's seed only. These are the single-frame reading and the one-value-per-marker reading.

## End of run

67 turns, 153 minutes, $5.21 at API prices, result: success.
