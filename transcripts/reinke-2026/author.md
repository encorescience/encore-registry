# reinke-2026 · author · run 52753644494

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs entries claims attempts entries/fouke-2025 tools; wc docs/*.md docs/archives/*.md README.md
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e990fb7e-bb62-4f72-9633-062f070a0225/tool-results/bbgkvun0o.txt

Preview (first 2KB):
Wed Dec 30 13:12:19 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 97 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "claims/reinke-2026.yaml"
}
```

```
1	# Claims for the Reinke 2026 paper "Hemispheric segregation is evident in early perception, not
2	# just higher cognition", Frontiers in Psychology (2026), 1879495, on OPENNEURO:ds007172.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
4	# 2026-12-30, protocol as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by PubMed Central (PMC13627375, JATS
7	# flattened to paper/10.3389-fpsyg.2026.1879495.txt), with Methods, Results, Tables 1 to 5 and
8	# legends, and both supplements: Supplement A (Data_Sheet_1.docx, the P1 analysis) and Supplement B
9	# (Data_Sheet_2.docx, other amplitude measures), text and figures. No PDF was supplied, so main
10	# Figures 1 to 7 were not seen. Nothing rests on them alone. Figures 2 to 7 are printed as numbers in
11	# the text and Tables 1 to 5; the emotional faces and faces rows of Figure 1 are repeated in
12	# Supplementary Figure 1 of Supplement B, and its words row in Supplementary Figure 4 there.
13	# Quotes from the supplements are in the two .docx files, not in the .txt. To check them, extract the
14	# text of each .docx and give it to tools/claims_check.py after the paper's text.
15	# The dataset's page on OpenNeuro could not be reached from this run; what it holds is taken from
16	# the paper's own Dataset section.
17	#
18	# Code read: the paper links no code for its own analysis. The OSF project it links for the
19	# preprocessed data (osf.io/g74vq) has a folder 00_Code with one file,
20	# Statistical_Analyses_EEG_Asymmetries.R (version 1, 2025-02-27, md5
[... 1546 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025 tools papers | head -80; cat docs/archives/openneuro.md docs/archives.md; cat papers/datasets/reinke-2026.yaml papers/datasets/fouke-2025.yaml; ls questions papers/author-notes 2>/dev/null | grep -i reinke; ls attempts entries | grep -i reinke; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md docs/design.md | cut -c1-1200 | head -420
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/fouke-2025; for f in entry.yaml requirements.in README.md; do echo "== $f"; cat $f; done; cat ../../attempts/fouke-2025-01.yaml | head -330; python3 - <<'E'
import json,glob
for f in glob.glob('*.ipynb'):
    n=json.load(open(f)); print(f,n['metadata'],len(n['cells']))
    for c in n['cells'][:9]: print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:1500])
E
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e990fb7e-bb62-4f72-9633-062f070a0225/tool-results/b8ftlosex.txt

Preview (first 2KB):
== entry.yaml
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
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cut -c1-6000 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import requests,json,collections,re,os
q='{ snapshot(datasetId: "ds007172", tag: "1.0.0") { created description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=requests.post('https://openneuro.org/crn/graphql',json={'query':q},timeout=300).json()
s=r['data']['snapshot']; print(s['created'],s['description'],len(s['files']))
json.dump(s,open(os.environ['TMPDIR']+'/files.json','w'))
f=[x for x in s['files'] if not x['directory']]
c=collections.Counter(); z=collections.Counter()
for x in f:
    k=re.sub(r'sub-[^/_]+','sub-X',x['filename']); c[k]+=1; z[k]+=x['size'] or 0
for k in sorted(c)[:200]: print(c[k],round(z[k]/1e6,2),k)
r=requests.post('https://openneuro.org/crn/graphql',json={'query':'{dataset(id:"ds007172"){snapshots{tag created}}}'}).json(); print(r)
E
date -u; pip list 2>/dev/null | grep -i -E "mne|pandas|requests|scipy|nbformat|yaml"; python3 $TMPDIR/ls.py
```

```
Exit code 1
Wed Dec 30 13:12:32 UTC 2026
nbformat                  5.11.1
PyYAML                    6.0.5
Traceback (most recent call last):
  File "/tmp/claude-1001/ls.py", line 1, in <module>
    import requests,json,collections,re,os
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
uv venv -q $TMPDIR/v && uv pip install -q --python $TMPDIR/v/bin/python requests numpy scipy pandas mne fsspec aiohttp matplotlib scikit-learn autoreject python-docx openpyxl nbformat pyyaml && $TMPDIR/v/bin/python $TMPDIR/ls.py
```

**Agent calls Bash**

```bash
cut -c1-6000 paper/*.txt | tail -c +28000 | head -c 27000
```

```
2026-01-06T13:23:50.000Z {'Name': 'EEG-Asymmetries Dataset', 'ReferencesAndLinks': None, 'HowToAcknowledge': 'Reinke, P., Deneke, L., & Ocklenburg, S. (2025). Hemispheric asymmetries in the EEG: Is there an association between N1 lateralization and alpha asymmetry?. Laterality, 1–50. Advance online publication. https://doi.org/10.1080/1357650X.2025.2591660'} 3812
1 0.0 .datalad/config
1 0.0 .gitattributes
1 0.0 CHANGES
1 0.0 README
1 0.0 dataset_description.json
1 0.0 participants.json
1 0.0 participants.tsv
99 0.09 sub-X/eeg/sub-X_space-CapTrak_coordsystem.json
99 0.21 sub-X/eeg/sub-X_space-CapTrak_electrodes.tsv
100 0.19 sub-X/eeg/sub-X_task-emotions_channels.tsv
100 2089.02 sub-X/eeg/sub-X_task-emotions_eeg.eeg
100 0.05 sub-X/eeg/sub-X_task-emotions_eeg.json
100 0.13 sub-X/eeg/sub-X_task-emotions_eeg.vhdr
100 1.12 sub-X/eeg/sub-X_task-emotions_eeg.vmrk
100 0.08 sub-X/eeg/sub-X_task-emotions_events.json
100 1.21 sub-X/eeg/sub-X_task-emotions_events.tsv
1 0.0 sub-X/eeg/sub-X_task-emotios_channels.tsv
1 19.41 sub-X/eeg/sub-X_task-emotios_eeg.eeg
1 0.0 sub-X/eeg/sub-X_task-emotios_eeg.json
[... 34 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import json,os,requests,io,pandas as pd,sys
s=json.load(open(os.environ['TMPDIR']+'/files.json')); F={x['filename']:x for x in s['files']}
g=lambda f: requests.get(F[f]['urls'][0],timeout=60).text
for f in ['README','CHANGES','dataset_description.json','participants.json']: print('==',f); print(g(f)[:4000])
p=g('participants.tsv'); print(p[:1500]); d=pd.read_csv(io.StringIO(p),sep='\t'); print(d.shape); print(d.describe(include='all').T.to_string())
for c in d.columns[1:]: 
    if d[c].nunique()<12: print(d[c].value_counts(dropna=False))
sub=d.participant_id[0]
fs=[f for f in F if f.startswith(sub+'/') and not F[f]['directory']]
for f in fs: print(f, F[f]['size'], F[f]['annexed'], F[f]['id'][:60], F[f]['urls'][0][:140])
for t in ['words','faces','emotions']:
    for e in ['events.tsv','events.json','channels.tsv','eeg.json','eeg.vhdr']:
        print('==',t,e); print(g(f'{sub}/eeg/{sub}_task-{t}_{e}')[:2600 if t=='words' else 1200])
    e=pd.read_csv(io.StringIO(g(f'{sub}/eeg/{sub}_task-{t}_events.tsv')),sep='\t'); print(e.groupby([c for c in e.columns if c in('trial_type','value')]).size())
print([f for f in F if 'emotios' in f])
E
$TMPDIR/v/bin/python $TMPDIR/meta.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/docx.py <<'E'
import docx,glob
for f in sorted(glob.glob('paper/*.docx')):
    print('=====',f)
    for p in docx.Document(f).paragraphs:
        if p.text.strip(): print(p.text)
E
$TMPDIR/v/bin/python $TMPDIR/docx.py; cut -c1-6000 paper/*.txt | tail -c +55000 | head -c 6000
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e990fb7e-bb62-4f72-9633-062f070a0225/tool-results/b2gmuhz7o.txt

Preview (first 2KB):
== README
ï»¿References BIDS
---------------
Appelhoff, S., Sanderson, M., Brooks, T., Vliet, M., Quentin, R., Holdgraf, C., Chaumon, M., Mikulan, E., Tavabi, K., HÃ¶chenberger, R., Welke, D., Brunner, C., Rockhill, A., Larson, E., Gramfort, A. and Jas, M. (2019). MNE-BIDS: Organizing electrophysiological data into the BIDS format and facilitating their analysis. Journal of Open Source Software 4: (1896).https://doi.org/10.21105/joss.01896

Pernet, C. R., Appelhoff, S., Gorgolewski, K. J., Flandin, G., Phillips, C., Delorme, A., Oostenveld, R. (2019). EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. Scientific Data, 6, 103.https://doi.org/10.1038/s41597-019-0104-8



References Dataset
------------------
Reinke, P., Deneke, L., & Ocklenburg, S. (2025). Hemispheric asymmetries in the EEG: Is there an association between N1 lateralization and alpha asymmetry?. Laterality, 1â50. Advance online publication. https://doi.org/10.1080/1357650X.2025.2591660


Dataset description 
-----------------------------
[... 4 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mv $TMPDIR/docx.py $TMPDIR/rd.py; rm -rf $TMPDIR/__pycache__; $TMPDIR/v/bin/python $TMPDIR/rd.py
```

```
===== paper/10.3389-fpsyg.2026.1879495.supp-Data_Sheet_1.docx
Supplement A: Calculations for P1
Patterns of Hemispheric Asymmetry across Tasks 
As the P1 is one of the earliest components associated with early cognition, we investigated lateralization and segregation patterns of the mean P1 amplitude exploratorily. 
To assess if most participants show the either left- or rightward P1 lateralization, we investigated each of the tasks separately (see Supplementary Figure 1). It can be observed that across all tasks, right-handers show an overall right-lateralized P1, especially during the faces and emotions task. The binomial test however suggests, that only mixed-handed females during the emotions task (85.7% right-lateralized; p.adj=.027) show significantly more right- than leftward lateralization. No other group showed such a pattern during any of the tasks, suggesting that leftward and rightward lateralization do not differ within each task and group.
Supplementary Figure 1. Hemispheric functional lateralization of the mean P1 amplitude for left-, mixed-, and right-handed females (left) and males (right).
Patterns of Hemispheric Segregation 
Across all participants different patterns of hemispheric segregation emerged. Supplementary Figure 2 shows the distribution across all participants. A pattern where all P1 amplitudes are larger over the right hemisphere is the most common pattern (39.8%), followed by a pattern where the P1 amplitude is larger over the right for faces and emotions, but larger over the left for words (23.5%). Importantly: this pattern of left-hemispheric lanuage and right-hemispheric emotions and faces is the expected typical pattern for the N1/N170 amplitudes, which was shown in 36.7% of participants. A pattern of all left P1 amplitudes is shown by 12.2% of participants, and 10.2% show a pattern where the P1 amplitude is larger over the left for faces and emotions, but larger over the right for words. All other patters occure with decreasing f
[... 27 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e990fb7e-bb62-4f72-9633-062f070a0225/tool-results/b2gmuhz7o.txt"
}
```

```
1	== README
2	ï»¿References BIDS
3	---------------
4	Appelhoff, S., Sanderson, M., Brooks, T., Vliet, M., Quentin, R., Holdgraf, C., Chaumon, M., Mikulan, E., Tavabi, K., HÃ¶chenberger, R., Welke, D., Brunner, C., Rockhill, A., Larson, E., Gramfort, A. and Jas, M. (2019). MNE-BIDS: Organizing electrophysiological data into the BIDS format and facilitating their analysis. Journal of Open Source Software 4: (1896).https://doi.org/10.21105/joss.01896
5	
6	Pernet, C. R., Appelhoff, S., Gorgolewski, K. J., Flandin, G., Phillips, C., Delorme, A., Oostenveld, R. (2019). EEG-BIDS, an extension to the brain imaging data structure for electroencephalography. Scientific Data, 6, 103.https://doi.org/10.1038/s41597-019-0104-8
7	
8	
9	
10	References Dataset
11	------------------
12	Reinke, P., Deneke, L., & Ocklenburg, S. (2025). Hemispheric asymmetries in the EEG: Is there an association between N1 lateralization and alpha asymmetry?. Laterality, 1â50. Advance online publication. https://doi.org/10.1080/1357650X.2025.2591660
13	
14	
15	Dataset description 
16	-----------------------------
17	The dataset comprises 100 participants (53 females, 46 males, 1 diverse individual). 27 of the females were right-handed, the rest was non-right-hand dominant. Of the males 24 were right-handed, while the rest was non-right-hand dominant. The mean age of the participants was 25.6 [4.91SD] years. All participants reported normal or 2 corrected-to-normal vision, had no unilateral sensory or motor deficits, no history of mental illnesses 3 or neurologic disorders, and were currently not taking any medication.
18	
19	All participants started with a resting state (RS) of approximately eight minutes, where periods of open and closed eyes were included (each period was 63seconds, leading to 4.2 minutes of open eyes and 4.2 minutes of closed eyes resting state). After the RS each participant completed four tasks in a randomized order. Each task was constructed in the same way: The participants wer
[... 769 more lines not kept]
```

**Agent**

The dataset holds raw recordings only: no EHI scores, just an R/L label, and no preprocessed ERPs. The paper says both are in its OSF project, so I'm checking that next.

**Agent calls Bash**

```bash
cat docs/archives/osf.md; cat > $TMPDIR/osf.py <<'E'
import requests
V='cc40b6db1a9d4745b70164d417fbe731'
def ls(url,ind=0):
    while url:
        r=requests.get(url,params={'view_only':V} if 'view_only' not in url else None,timeout=60)
        if r.status_code!=200: print(r.status_code,r.text[:300]); return
        j=r.json()
        for d in j['data']:
            a=d['attributes']; print(' '*ind,a['kind'],a['name'],a.get('size'),d['id'],a.get('current_version'),a.get('date_modified'),(a.get('extra') or {}).get('hashes',{}).get('md5'))
            if a['kind']=='folder': ls(d['relationships']['files']['links']['related']['href'],ind+3)
        url=j['links'].get('next')
r=requests.get('https://api.osf.io/v2/nodes/g74vq/',params={'view_only':V},timeout=60); print(r.status_code,r.text[:1500])
ls('https://api.osf.io/v2/nodes/g74vq/files/osfstorage/')
r=requests.get('https://api.osf.io/v2/nodes/g74vq/children/',params={'view_only':V},timeout=60); print(r.text[:500])
r=requests.get('https://api.osf.io/v2/nodes/g74vq/registrations/',params={'view_only':V},timeout=60); print(r.text[:500])
E
$TMPDIR/v/bin/python $TMPDIR/osf.py > $TMPDIR/osf.txt; wc $TMPDIR/osf.txt; head -c 9000 $TMPDIR/osf.txt; tail -5 $TMPDIR/osf.txt
```

```
# OSF

- **Datasets.** A public project, component or registration on OSF
  (`osf.io`), the Open Science Framework of the Center for Open Science, named
  by its GUID: `https://osf.io/qpc2d/` is `OSF:qpc2d`, in folders `osf-qpc2d`.
  GUIDs are five characters and ignore case. A project's DOI, when its owners
  have had one minted, is `10.17605/OSF.IO/<GUID>`; a registration always has
  one. Most public OSF projects hold study materials, preregistrations or
  course pages rather than data, so the registry's list, `targets/osf.json`,
  is built from chosen GUIDs by `tools/build_osf_targets.py`, which reads each
  project's metadata, files and papers from OSF's public API v2. A project
  rarely names its paper in its metadata. The builder takes the papers from a
  registration's article DOI and from the preprints (PsyArXiv and the other
  OSF preprint servers) that name the project as their supplemental
  materials, with the journal article each preprint was published as;
  otherwise give the paper's DOI to the builder (`<GUID>=<paper DOI>`). A
  preprint's GUID may also be given: the builder takes the project it links.
- **Components.** A project can hold components, each a node with its own
  GUID, files, contributors and sometimes its own DOI, nested to any depth. A
  dataset is often spread across them (one component per experiment, or one
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/osf2.py <<'E'
import requests,io,pandas as pd,hashlib,os,docx,pickle
V='cc40b6db1a9d4745b70164d417fbe731'
print('public without key', requests.get('https://api.osf.io/v2/nodes/g74vq/').status_code)
pd.set_option('display.width',250,'display.max_columns',60)
out={}
for n,i in [('Final_DF_AI','67c05018bd375bdfea556b62'),('Final_DF_emotions','67c05018e18de7efc3806171'),('Final_DF','67c0501a8ab6918545bd6443'),('Final_DF_AI_emotions','67c0501b4475fb723a2e92c6')]:
    u=f'https://osf.io/download/{i}/'
    r=requests.get(u,params={'version':1,'view_only':V},timeout=120); r0=requests.get(u,params={'version':1},timeout=120)
    print('=====',n,r.status_code,'nokey',r0.status_code,hashlib.md5(r.content).hexdigest(),hashlib.sha256(r.content).hexdigest())
    for sn,d in pd.read_excel(io.BytesIO(r.content),sheet_name=None).items():
        out[n]=d
        print(sn,d.shape); print(d.dtypes.to_string()); print(d.head(4).to_string())
        for c in d.columns:
            if d[c].nunique()<40: print(c,d[c].nunique(),list(d[c].unique())[:40])
pickle.dump(out,open(os.environ['TMPDIR']+'/osf.pkl','wb'))
r=requests.get('https://osf.io/download/695d0dcb2d6f0f167b78c474/',params={'view_only':V}); 
D=docx.Document(io.BytesIO(r.content)); print('\n'.join(p.text for p in D.paragraphs))
r=requests.get('https://osf.io/download/67c0525b69ecc6681c556a1c/',params={'view_only':V}); open(os.environ['TMPDIR']+'/code.R','w').write(r.text)
E
$TMPDIR/v/bin/python -I $TMPDIR/osf2.py
```

```
public without key 200
===== Final_DF_AI 200 nokey 200 98358873d0add36b3992fca5ffb389bf 65b09e48d659a118877776cb42ec223fdfb3ca640dd369976d3cd03e31f63ae8
Sheet1 (30492, 14)
Subjects               str
Sex                    str
Handedness             str
Age                  int64
LQ                 float64
Handedness_LQ2         str
Handedness_LQ3         str
Negative_Affect      int64
Positive_Affect      int64
WFQ                float64
Measurement            str
Task                   str
Location               str
AsymmetryIndex     float64
  Subjects Sex Handedness  Age     LQ Handedness_LQ2 Handedness_LQ3  Negative_Affect  Positive_Affect  WFQ Measurement   Task Location  AsymmetryIndex
0  sub-001   M          R   28  100.0          Right          Right               15               31  8.0        Mean  Words    O1_O2       -0.073656
1  sub-001   M          R   28  100.0          Right          Right               15               31  8.0        Mean  Words    P7_P8       -0.123566
[... 207 more lines not kept]
```

**Agent**

The OSF project is public. It holds the EHI score and the authors' own per-electrode amplitudes, so I can check whether those tables give the paper's printed counts.

**Agent calls Bash**

```bash
cat > $TMPDIR/o3.py <<'E'
import pickle,os,pandas as pd,numpy as np
o=pickle.load(open(os.environ['TMPDIR']+'/osf.pkl','rb')); d=o['Final_DF']
p=d.drop_duplicates('Subjects').set_index('Subjects')[['Sex','Handedness','LQ','EHI_group','Handedness_LQ','Handedness_LQ_2']]
print(len(p),sorted(set(f'sub-{i:03d}' for i in range(1,101))-set(p.index))); print(p[p.Sex.isna()]); print((d.duplicated(['Subjects','Channels','Task'])).sum(), d.isna().sum()[lambda x:x>0])
p['g3']=np.where(p.LQ>60,'R',np.where(p.LQ<-60,'L','M')); p['g2']=np.where(p.LQ>0,'R','L')
print(pd.crosstab([p.Sex.fillna('?'),p.g3],p.g2)); print(p.LQ.isna().sum(), p.LQ[p.LQ.abs().isin([60,0])])
print(pd.crosstab(p.g3,p.EHI_group),pd.crosstab(p.g3,p.Handedness_LQ),pd.crosstab(p.g2,p.Handedness))
L,R=['O1','P3','P7'],['O2','P4','P8']
def side(task,meas,neg=True):
    x=d[d.Task==task].pivot(index='Subjects',columns='Channels',values=meas); a=x[R].mean(axis=1)-x[L].mean(axis=1)
    return (a<0 if neg else a>0)
P2='Peak_to_Peak_Amplitude_N170';M='Mean_Amplitude_N170'
c=pd.DataFrame({'F':side('Faces',P2),'E':side('Emotions',P2),'W':side('Words',M),'WP':side('Words',P2),'FM':side('Faces',M),'EM':side('Emotions',M),**{'P'+t[0]:side(t,'Mean_Amplitude_P1',False) for t in['Faces','Emotions','Words']}})
c=c.loc[p.index][p.Sex.notna()]; q=p.loc[c.index]
print(len(c), 'EF',c.E.sum(),'F',c.F.sum(),'W left',(~c.W).sum())
def pat(w,f,e): return w.map({True:'R',False:'L'})+f.map({True:'R',False:'L'})+e.map({True:'R',False:'L'})
for n,a in {'main':('W','F','E'),'p2p':('WP','F','E'),'mean':('W','FM','EM'),'p1':('PW','PF','PE')}.items():
    k=pat(*[c[i] for i in a]); print(n,'(words,faces,emo)'); print(pd.crosstab([q.Sex,q.g3],k,margins=True))
pickle.dump((p,c),open(os.environ['TMPDIR']+'/osfc.pkl','wb'))
E
$TMPDIR/v/bin/python -I $TMPDIR/o3.py; grep -n -i -E "read|filter|exclu|outlier|sub-|0\.0?[0-9]+ *,|N170|LQ" $TMPDIR/code.R | head -90
```

```
99 ['sub-099']
          Sex Handedness     LQ EHI_group Handedness_LQ Handedness_LQ_2
Subjects                                                               
sub-100   NaN          R  100.0         R         Right           Right
0 Sex                             192
WFQ_score                       960
Peak_Amplitude_P1              6336
Mean_Amplitude_P1              6336
Peak_Amplitude_N170            6336
Mean_Amplitude_N170            6336
Peak_Amplitude_VPP             6336
Mean_Amplitude_VPP             6336
Peak_Amplitude_C1              6336
Mean_Amplitude_C1              6336
Abs_Beta_Power                 6336
Peak_to_Peak_Amplitude_N170    6336
Peak_to_Peak_Amplitude_VPP     6336
Peak_to_Peak_Amplitude_both    6732
dtype: int64
g2       L   R
[... 158 more lines not kept]
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

Result: no output.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; curl -s -m 40 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1080/1357650X.2025.2591660&format=json&resultType=core" | head -c 3000; echo; curl -s -m 40 "https://api.osf.io/v2/preprints/?filter%5Btitle%5D=Hemispheric+asymmetries+in+the+EEG" | head -c 1500; echo
uv pip install -q --python $TMPDIR/v/bin/python --no-deps mne-bids-pipeline; S=$(ls -d v/lib/python*/site-packages/mne_bids_pipeline); grep -n -E "^(l_freq|h_freq|notch|ica|eog|reject|autoreject|eeg_ref|eeg_bip|raw_res|epochs_|baseline|spatial|decim|l_trans|h_trans|min_|regress|event_rep|zapline|bandpass|find_|process_)" $S/_config.py; ls $S/steps/preprocessing; ls -d v/lib/python*/site-packages/mne_bids_pipeline*info
```

Result: the fetched text is not kept.

**Agent**

The original study has an open preprint (mvpwj), so I'm reading its preprocessing section.

**Agent calls Bash**

```bash
uv pip install -q --python $TMPDIR/v/bin/python pypdf; cat > $TMPDIR/pp.py <<'E'
import requests,io,pypdf,re,hashlib,os
for v in ['mvpwj_v4','mvpwj_v1','mvpwj']:
    j=requests.get(f'https://api.osf.io/v2/preprints/{v}/',timeout=60).json()
    if 'data' not in j: print(v,'none'); continue
    a=j['data']['attributes']; print(v,a.get('version'),a['date_published'],a.get('doi'),j['data']['links'])
    try:
        f=requests.get(j['data']['relationships']['primary_file']['links']['related']['href'],timeout=60).json()['data']
        r=requests.get(f['links']['download'],timeout=90); print(f['attributes']['name'],len(r.content),hashlib.sha256(r.content).hexdigest())
        t='\n'.join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(r.content)).pages); open(os.environ['TMPDIR']+f'/{v}.txt','w').write(t)
        if v=='mvpwj_v4':
            for m in re.finditer(r'(?i)preprocess',t): print(m.start(),t[m.start()-60:m.start()+80].replace('\n',' '))
    except Exception as e: print(repr(e))
E
$TMPDIR/v/bin/python -I $TMPDIR/pp.py; grep -n -i -E "autoreject|ICA|picard|threshold|exclud|peak-to-peak|average|MNE|target|median|omission|false alarm|P1 |EHI|LQ" $TMPDIR/mvpwj_v4.txt | head -120
```

```
mvpwj_v4 4 2025-12-04T16:43:54.069468 None {'self': 'https://api.osf.io/v2/preprints/mvpwj_v4/', 'html': 'https://osf.io/preprints/psyarxiv/mvpwj_v4/', 'preprint_doi': 'https://doi.org/10.31234/osf.io/mvpwj_v4', 'iri': 'https://osf.io/mvpwj'}
Manuscript_Final.pdf 1976109 9b3d8b3e6e6721f979cebf436daa7e15b033e0d7388ca86f136c2a8243832454
26318 ored offline for analysis.  20  2.5 EEG Processing  21  EEG preprocessing was done using the MNE BIDS Pipeline and MNE Python (Larson et al.
93984 from all EEG studies are highly influenced by the choice of preprocessing 13  as well as the analysis method. As we measured the N1/N170 amp
mvpwj_v1 1 2025-06-24T08:03:11.429028 None {'self': 'https://api.osf.io/v2/preprints/mvpwj_v1/', 'html': 'https://osf.io/preprints/psyarxiv/mvpwj_v1/', 'preprint_doi': 'https://doi.org/10.31234/osf.io/mvpwj_v1', 'iri': 'https://osf.io/mvpwj'}
KeyError('links')
mvpwj 4 2025-12-04T16:43:54.069468 None {'self': 'https://api.osf.io/v2/preprints/mvpwj_v4/', 'html': 'https://osf.io/preprints/psyarxiv/mvpwj_v4/', 'preprint_doi': 'https://doi.org/10.31234/osf.io/mvpwj_v4', 'iri': 'https://osf.io/mvpwj'}
Manuscript_Final.pdf 1976109 9b3d8b3e6e6721f979cebf436daa7e15b033e0d7388ca86f136c2a8243832454
10:1Department of Psychology, MSH Medical School Hamburg, Hamburg, Germany. 7 
11:2ICAN Institute for Cognitive and Affective Neuroscience, MSH Medical School Hamburg, Hamburg, 8 
17:Corresponding author address: Petunia Reinke, MSH Medical School Hamburg, Am Kaiserkai 1, 20457 14 
19:Email: [removed: an e-mail address]  16 
27:asymmetrically. One of the primary neuroscientific methods to assess such functional hemispheric 3 
31:Therefore, it was the aim of the present study to 1) replicate previous results on N1 and alpha band 7 
35:with words, faces, emotional faces, and houses as stimuli. Replication of previous EEG asymmetry 11 
50:Within the human brain, many processes are asymmetrically organized, meaning that either the 2 
55:resolution, cost-eff
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '216,262p;314,382p;485,496p;540,556p' $TMPDIR/mvpwj_v4.txt; grep -n -i -E "exclu|excluded|bad data" $TMPDIR/mvpwj_v4.txt; S=$(ls -d $TMPDIR/v/lib/python*/site-packages/mne_bids_pipeline); sed -n 1731,1760p $S/_config.py; cat $S/steps/preprocessing/_09_ptp_reject.py | sed -n 40,330p
```

```
2 Methods 1 
2.1 Preregistration and Open Science 2 
The current study has been preregistered at the Open Science Framework (OSF) under the link 3 
https://doi.org/10.17605/OSF.IO/CMUZW. All data (folder: 01_Data), as well as the used R-code 4 
(folder: 00_Code), can be found here: 5 
https://osf.io/g74vq/?view_only=d4bfe11815434c1b9490e2723b3b021e.  6 
2.2 Participants  7 
Data from 100 native German speakers was collected (53 females, 46 males, 1 diverse individual). Most 8 
participants were students from Medical School Hamburg (MSH) who received either two course 9 
credits or 24€ for participation. An a priori power analysis using G*Power 3.1 (Faul et al., 2007) was 10 
calculated for each of the planned t-tests. The suggested sample size ranged from 10 (alpha 11 
asymmetries) to 73 (N1 asymmetries for emotional faces). However, as we opted to calculate ANOVAS 12 
instead of individual t-tests (see section 2.7), an additional conservative a-posteriori power analysis 13 
was conducted using G*Power 3.1 (Faul et al., 2007). For a design with 2 (hemisphere) × 5 (location) 14 
repeated measures and 2 (sex) × 3 (handedness) groups, a medium effect size (f = 0.25), α = .05, power 15 
(1-β) = .95, an assumed correlation among repeated measures of r=.50, and ε=0.75 were specified. The 16 
analysis indicated a required total sample size of N=48 (= 8 per group). 17 
After initial exclusion of two participants (one due to excessive noise and one due to being of 18 
diverse gender), our sample size was 98 (53 females, 45 males). As we planned to analyze the effect of 19 
sex in our analysis, the person with a diverse gender had to be excluded as with a sample size of 1, no 20 
[... 410 more lines not kept]
```

**Agent calls Bash**

```bash
S=$(ls -d $TMPDIR/v/lib/python*/site-packages/mne_bids_pipeline); sed -n 60,420p $S/steps/preprocessing/_06a1_fit_ica.py; echo =========; sed -n 40,420p $S/steps/preprocessing/_06a2_find_ica_artifacts.py; echo ======; sed -n 40,200p $S/steps/preprocessing/_08a_apply_ica.py
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e990fb7e-bb62-4f72-9633-062f070a0225/tool-results/boa1hcwk0.txt

Preview (first 2KB):
        key = f"raw_task-{task}_run-{run}"
        in_files[key] = bids_basename.copy().update(
            run=run, task=task, processing=cfg.processing, suffix="raw"
        )
        _update_for_splits(in_files, key, single=True)
    return in_files


@failsafe_run(
    get_input_fnames=get_input_fnames_run_ica,
)
def run_ica(
    *,
    cfg: SimpleNamespace,
    exec_params: SimpleNamespace,
    subject: str,
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ev.py <<'E'
import json,os,requests,io,pandas as pd,collections,pickle
from concurrent.futures import ThreadPoolExecutor
s=json.load(open(os.environ['TMPDIR']+'/files.json')); F={x['filename']:x for x in s['files'] if not x['directory']}
c=collections.defaultdict(list)
for f,x in F.items():
    if f.endswith('.eeg'): c[x['id']].append(f)
print('dup eeg',[v for v in c.values() if len(v)>1])
S=requests.Session()
def get(f):
    for k in range(4):
        r=S.get(F[f]['urls'][0],timeout=60)
        if r.ok: return f,r.text.lstrip('\ufeff').replace('ï»¿','')
    return f,None
fs=[f for f in F if f.endswith('_events.tsv') and 'task-rest' not in f]
with ThreadPoolExecutor(16) as ex: R=dict(ex.map(get,fs+[f for f in F if f.endswith(('channels.tsv','_eeg.json','.vhdr','_scans.tsv'))]))
pickle.dump(R,open(os.environ['TMPDIR']+'/ev.pkl','wb'))
vals=collections.defaultdict(collections.Counter); 
for f in fs:
    e=pd.read_csv(io.StringIO(R[f]),sep='\t'); t=f.split('task-')[1].split('_')[0]
    e=e.drop_duplicates(['sample','value']); st=e[e.value<9999]
    vals[t].update(st.value.tolist())
    n=len(st); 
    if n!=160: print(f,n,st.value.value_counts().to_dict(), 'dur',e['sample'].max())
    if len(set(st.value//(10 if t in('words','houses') else 100)))!=2: print('hand',f)
for t in vals: print(t,sorted(vals[t].items()))
print(collections.Counter(R[f] for f in R if f.endswith('channels.tsv')).values())
print(collections.Counter((json.loads(R[f])['SamplingFrequency'],json.loads(R[f])['EEGChannelCount']) for f in R if f.endswith('_eeg.json')))
print([f for f in F if '/sub-044_' in f and 'emot' in f and f.endswith('.eeg')],[F[f]['size'] for f in F if '/sub-044_' in f and 'emot' in f and f.endswith('.eeg')])
print(sorted(set(f'sub-{i:03d}' for i in range(1,101))-set(f.split('/')[0] for f in F if 'electrodes' in f)))
E
$TMPDIR/v/bin/python $TMPDIR/ev.py
cd $TMPDIR; A=$(ls -d v/lib/python*/site-packages/autoreject)/autoreject.py; grep -n -A45 "def _get_bad_epochs" $A; grep -n -A40 "def _get_epochs_interp" $A | head -60; grep -n "consensus" $A | head -60
S=$(ls -d v/lib/python*/site-packages/mne_bids_pipeline); grep -n -E "find_bads|create_e|eog|Epochs\(|filter|n_components|decim|picks|baseline|ICA\(|reference|proj|threshold" $S/steps/preprocessing/_06a1_fit_ica.py $S/steps/preprocessing/_06a2_find_ica_artifacts.py $S/steps/preprocessing/_08a_apply_ica.py | cut -d/ -f8-
```

```
dup eeg [['sub-044/eeg/sub-044_task-emotions_eeg.eeg', 'sub-044/eeg/sub-044_task-emotios_eeg.eeg']]
sub-071/eeg/sub-071_task-faces_events.tsv 144 {118: 32, 117: 32, 218: 28, 217: 24, 128: 8, 127: 8, 227: 7, 228: 5} dur 117379
sub-004/eeg/sub-004_task-houses_events.tsv 158 {21: 60, 11: 59, 22: 20, 12: 19} dur 175275
emotions [(111, 1600), (112, 1600), (113, 400), (114, 1600), (121, 400), (122, 400), (123, 1600), (124, 400), (211, 1600), (212, 1600), (213, 400), (214, 1600), (221, 400), (222, 400), (223, 1600), (224, 400)]
faces [(117, 3200), (118, 3200), (127, 800), (128, 800), (217, 3192), (218, 3196), (227, 799), (228, 797)]
houses [(11, 5999), (12, 1999), (21, 6000), (22, 2000)]
words [(13, 1600), (14, 6400), (23, 1600), (24, 6400)]
emotios [(111, 16), (112, 16), (113, 4), (114, 16), (121, 4), (122, 4), (123, 16), (124, 4), (211, 16), (212, 16), (213, 4), (214, 16), (221, 4), (222, 4), (223, 16), (224, 4)]
dict_values([496, 5])
Counter({(500.0, 32): 496, (1000.0, 29): 5})
['sub-044/eeg/sub-044_task-emotions_eeg.eeg', 'sub-044/eeg/sub-044_task-emotios_eeg.eeg'] [19413760, 19413760]
['sub-099']
654:    def _get_bad_epochs(self, bad_sensor_counts, ch_type, picks):
655-        """Get the mask of bad epochs."""
656-        # XXX : avoid sorting twice
657-        sorted_epoch_idx = np.argsort(bad_sensor_counts)[::-1]
658-        bad_sensor_counts = np.sort(bad_sensor_counts)[::-1]
659-        n_channels = len(picks)
660-        n_consensus = self.consensus_[ch_type] * n_channels
661-        bad_epochs = np.zeros(len(bad_sensor_counts), dtype=bool)
[... 222 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/reinke-2026; cat > $TMPDIR/proto.py <<'E'
import os; os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
import json,requests,numpy as np,mne,time,pickle,io,pandas as pd,autoreject,resource,sys
mne.set_log_level('ERROR')
T=os.environ['TMPDIR']; F={x['filename']:x for x in json.load(open(T+'/files.json'))['files']}; ev=pickle.load(open(T+'/ev.pkl','rb')); o=pickle.load(open(T+'/osf.pkl','rb'))['Final_DF']
CH=[c for c in ev['sub-001/eeg/sub-001_task-words_channels.tsv'].split('\n')[1:] if c]; CH=[c.split('\t')[0] for c in CH]
def run(sub,task,seed,decim=4):
    t=[time.time()]
    f=f'{sub}/eeg/{sub}_task-{task}_eeg.eeg'; b=requests.get(F[f]['urls'][0]).content; t.append(time.time())
    x=np.frombuffer(b,'<f4').reshape(-1,32).T.astype(float)*1e-7
    info=mne.create_info(CH,500,'eeg'); raw=mne.io.RawArray(x,info); raw.set_montage('standard_1020')
    if seed==0: 
        p=raw.compute_psd(fmax=250).get_data().mean(0)*1e12; fr=np.linspace(0,250,len(p)); print('psd',{k:round(float(p[(fr>k-1)&(fr<k+1)].mean()),4) for k in(1,10,30,45,50,60,100,200)},'sd uV',x.std(1).round(7)[:5]*1e6)
    raw.notch_filter(50); raw.filter(1,40)
    e=pd.read_csv(io.StringIO(ev[f.replace('_eeg.eeg','_events.tsv')]),sep='\t').drop_duplicates(['sample','value']); e=e[e.value<9999]
    E=np.c_[e['sample'],0*e['sample'],e['value']].astype(int)
    raw.set_eeg_reference('average'); t.append(time.time())
    ep=mne.Epochs(raw,E,tmin=-.3,tmax=.8,baseline=None,preload=True)
    ica=mne.preprocessing.ICA(n_components=0.999999,method='picard',max_iter=500,random_state=seed); ica.fit(ep)
    eog=mne.preprocessing.create_eog_epochs(raw,ch_name=['Fp1','Fp2'],baseline=(None,-.2))
    bad,sc=ica.find_bads_eog(eog,ch_name=['Fp1','Fp2'],threshold=3.0); ica.exclude=bad; t.append(time.time())
    ica.apply(ep); ep.apply_baseline((None,0))
    d=ep.copy().decimate(decim) if decim>1 else ep
    th=autoreject.compute_thresholds(d,method='bayesian_optimization',random_state=seed,augment=True,verbose=False,n_jobs=1); t.append(time.time())
    ptp=np.ptp(ep.get_data(),axis=2); lab=ptp>np.array([th[c] for c in CH]); nb=lab.sum(1)
    X=ep.get_data(); keep=nb<=4
    for i in np.where(keep&(nb>0))[0]:
        q=ep[i].copy(); q.info['bads']=[CH[j] for j in np.where(lab[i])[0]]; q.interpolate_bads(); X[i]=q.get_data()[0]
    X=X[keep]; X-=X[:,:,:151].mean(2,keepdims=True); m=X.mean(0)*1e6; t.append(time.time())
    tm=ep.times; a=(tm>=.0899)&(tm<=.1301); n=(tm>=.1299)&(tm<=.2201)
    r=pd.DataFrame({'p1m':m[:,a].mean(1),'n1m':m[:,n].mean(1),'p1':m[:,a].max(1),'n1':m[:,n].min(1)},index=CH); r['p2p']=r.n1-r.p1
    q=o[(o.Subjects==sub)&(o.Task==task.capitalize())].set_index('Channels').loc[CH]
    ii=['O1','P3','P7','O2','P4','P8']
    print(sub,task,seed,'decim',decim,'excl',bad,'kept',keep.sum(),'t',np.diff(t).round(1),'r p2p %.3f mean %.3f'%(np.corrcoef(r.p2p,q.Peak_to_Peak_Amplitude_N170)[0,1],np.corrcoef(r.n1m,q.Mean_Amplitude_N170)[0,1]))
    print(pd.DataFrame({'p2p':r.p2p[ii],'osf':q.Peak_to_Peak_Amplitude_N170[ii],'n1m':r.n1m[ii],'osfn':q.Mean_Amplitude_N170[ii],'p1m':r.p1m[ii],'osfp':q.Mean_Amplitude_P1[ii]}).round(2).T.to_string(),flush=True)
    return ep
if __name__=='__main__':
    for a in sys.argv[1:]:
        s,t,k,d=a.split(','); run(s,t,int(k),int(d))
    print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
E
cd $TMPDIR; uv pip install -q --python v/bin/python python-picard; nproc
(v/bin/python proto.py sub-001,words,0,4 sub-001,words,1,4 > p1.txt 2>&1 & v/bin/python proto.py sub-001,words,0,1 > p2.txt 2>&1 & v/bin/python proto.py sub-020,faces,0,4 sub-045,emotions,0,4 >p3.txt 2>&1 & wait); cat p1.txt p2.txt p3.txt
```

```
4
psd {1: 41.6832, 10: 3.7088, 30: 0.2362, 45: 0.037, 50: 0.0001, 60: 0.0, 100: 0.0, 200: 0.0} sd uV [31.7  6.2  9.5 13.3 14.1]
sub-001 words 0 decim 4 excl [np.int64(0)] kept 115 t [1.1 0.6 6.9 0.4 0.3] r p2p 0.995 mean 0.992
         O1    P3     P7     O2    P4     P8
p2p  -18.54 -3.47 -17.90 -17.29 -3.74 -13.41
osf  -18.99 -5.05 -18.89 -17.23 -4.51 -12.95
n1m   -6.59 -0.19  -6.40  -5.62 -0.47  -4.74
osfn  -6.88 -0.52  -6.48  -5.94 -0.93  -5.05
p1m    2.51  0.06   1.68   2.61 -0.04   2.02
osfp   2.62  0.60   2.08   2.33  0.10   1.65
sub-001 words 1 decim 4 excl [np.int64(0)] kept 118 t [1.  0.2 4.1 0.2 0.2] r p2p 0.996 mean 0.997
         O1    P3     P7     O2    P4     P8
p2p  -18.49 -3.78 -17.89 -17.10 -3.84 -12.95
osf  -18.99 -5.05 -18.89 -17.23 -4.51 -12.95
n1m   -6.65 -0.45  -6.32  -5.89 -0.74  -4.93
osfn  -6.88 -0.52  -6.48  -5.94 -0.93  -5.05
p1m    2.53 -0.02   1.78   2.44 -0.40   1.78
osfp   2.62  0.60   2.08   2.33  0.10   1.65
0.459412 GB
psd {1: 41.6832, 10: 3.7088, 30: 0.2362, 45: 0.037, 50: 0.0001, 60: 0.0, 100: 0.0, 200: 0.0} sd uV [31.7  6.2  9.5 13.3 14.1]
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/reinke-2026/segregation.py <<'E'
"""Loading, preprocessing, lateralization classes and tests for Reinke et al. (2026) on ds007172.

Where each parameter comes from. "Paper" is doi:10.3389/fpsyg.2026.1879495. "Cited study" is
Reinke, Deneke and Ocklenburg (doi:10.1080/1357650X.2025.2591660), to which the paper's Methods refer
for "exact information on all preprocessing steps"; its accepted preprint was read,
doi:10.31234/osf.io/mvpwj_v4, section 2.5 "EEG Processing". [M], [P], [H], [B], [W], [N] and [O] are
the paragraphs of the shared method in claims/reinke-2026.yaml.

- Common average reference, 1 Hz high pass, 40 Hz low pass, 50 Hz notch, epochs -300 to 800 ms,
  baseline -300 to 0 ms: paper, Data preparation ([M]).
- ICA with Fp1 and Fp2 as EOG channels: cited study, 2.5 ("FP1 and FP2 were chosen as EOG channels").
  The components were chosen "semiautomatically" there, and the manual part is not described.
  ASSUMPTION: only the automatic part is run, with the defaults of MNE-BIDS-Pipeline 1.10.1 (picard,
  at most 500 iterations, components up to 0.999999 of the variance, EOG correlation z above 3).
- Rejection: cited study, 2.5: "autorejct_local (which finds an individual peak-to-peak threshold per
  EEG channel). Channels were interpolated if fewer than five (maximally four) channels were marked as
  bad ... If more than four channels were marked as bad, the epoch was rejected". The thresholds are
  those of autoreject.compute_thresholds, the threshold step of autoreject local.
- P1 90 to 130 ms, N1/N170 130 to 220 ms, electrodes O1/P3/P7 and O2/P4/P8: paper, Data preparation.
- ICA fitted on every second sample: a standard choice for speed on data low-passed at 40 Hz.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import hashlib
import io
import json
import time
import zlib

import mne
import numpy as np
import pandas as pd
import requests
from scipy import stats

mne.set_log_level("ERROR")

DATASET, TAG = "ds007172", "1.0.0"
OSF_FILE = "https://osf.io/download/67c0501a8ab6918545bd6443/?version=1"  # osf.io/g74vq, 01_Data/Final_DF.xlsx
OSF_SHA256 = "299cf4fc59efa8568fd0e22cdaddde25d3ba5470789294e7b4fa33ecffd0434d"
TASKS = {"words": "Words", "faces": "Faces", "emotions": "Emotions"}
LEFT, RIGHT = ["O1", "P3", "P7"], ["O2", "P4", "P8"]
POST = LEFT + RIGHT
P1_WIN, N1_WIN = (0.090, 0.130), (0.130, 0.220)


def seed_of(claim, k=0):
    """Seed of a claim's generator (protocol, step 3); k = 0..4 gives the seed plus 0..4000."""
    return zlib.crc32(f"reinke-2026/{claim}".encode()) + 1000 * k


# ---------------------------------------------------------------- reading
def _get(url, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            if r.ok:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 * (i + 1))
    raise OSError(f"could not read {url}")


def list_files():
    """Files of the pinned snapshot, {filename: {size, id, url}}."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         "{ filename size annexed directory id urls } } }" % (DATASET, TAG))
    for i in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=300)
        if r.ok and r.json().get("data"):
            break
        time.sleep(3)
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t", encoding="utf-8-sig")


def read_events(files, sub, task):
    """Stimulus events. Each event is written twice (durations 0 and 0.002 s); one copy is kept."""
    e = read_tsv(files, f"{sub}/eeg/{sub}_task-{task}_events.tsv").drop_duplicates(["sample", "value"])
    return e[e.value < 9999].reset_index(drop=True)


def read_osf():
    """The authors' table of participants and amplitudes on the OSF, checked against its SHA-256."""
    b = _get(OSF_FILE)
    assert hashlib.sha256(b).hexdigest() == OSF_SHA256
    return pd.read_excel(io.BytesIO(b))


def is_target(task, v):
    """README, Trigger description: x3 animal names; female faces have a tens digit of 2."""
    return v % 10 == 3 if task == "words" else (v // 10) % 10 == 2


def expression(v):
    return {1: "angry", 2: "fearful", 3: "happy", 4: "happy"}[v % 10]


# ---------------------------------------------------------------- preprocessing
def load_raw(files, sub, task):
    ch = read_tsv(files, f"{sub}/eeg/{sub}_task-{task}_channels.tsv")
    b = _get(files[f"{sub}/eeg/{sub}_task-{task}_eeg.eeg"]["url"])
    # float32, multiplexed, resolution 0.1 uV (.vhdr)
    x = np.frombuffer(b, "<f4").reshape(-1, len(ch)).T.astype(float) * 1e-7
    raw = mne.io.RawArray(x, mne.create_info(list(ch.name), float(ch.sampling_frequency[0]), "eeg"))
    raw.set_montage("standard_1020")
    return raw


def _local(y, sign):
    """O2 (b): largest local extremum strictly inside the window's neighbourhood, else the extreme."""
    z = sign * y
    i = np.where((z[1:-1] > z[:-2]) & (z[1:-1] >= z[2:]))[0] + 1
    return sign * (z[i].max() if len(i) else z[1:-1].max())


def measures(erp, times):
    """Amplitudes (uV) per electrode of one ERP (electrodes x samples)."""
    eps = 1e-6
    p = np.where((times >= P1_WIN[0] - eps) & (times <= P1_WIN[1] + eps))[0]
    n = np.where((times >= N1_WIN[0] - eps) & (times <= N1_WIN[1] + eps))[0]
    wide = lambda i: np.r_[i[0] - 1, i, i[-1] + 1]
    out = {"p1mean": erp[:, p].mean(1), "n1mean": erp[:, n].mean(1),
           "p2p_extreme": erp[:, n].min(1) - erp[:, p].max(1),
           "p2p_local": np.array([_local(y[wide(n)], -1) - _local(y[wide(p)], 1) for y in erp])}
    return out


def process(files, sub, task, seeds):
    """One recording, for each preprocessing seed: amplitudes of every reading of O2 to O4."""
    import autoreject
    raw = load_raw(files, sub, task)
    ch = raw.ch_names
    ev = read_events(files, sub, task)
    raw.notch_filter(50)
    raw.filter(1, 40)
    raw.set_eeg_reference("average")
    E = np.c_[ev["sample"], 0 * ev["sample"], ev["value"]].astype(int)
    base = mne.Epochs(raw, E, tmin=-0.3, tmax=0.8, baseline=None, preload=True)
    eog = mne.preprocessing.create_eog_epochs(raw, ch_name=["Fp1", "Fp2"], baseline=(None, -0.2))
    rows, erps = [], {}
    for k, seed in enumerate(seeds):
        ica = mne.preprocessing.ICA(n_components=0.999999, method="picard", max_iter=500,
                                    random_state=seed)
        ica.fit(base, decim=2)
        ica.exclude, _ = ica.find_bads_eog(eog, ch_name=["Fp1", "Fp2"], threshold=3.0)
        ep = ica.apply(base.copy()).apply_baseline((None, 0))
        th = autoreject.compute_thresholds(ep, random_state=seed, verbose=False, n_jobs=1)
        X = ep.get_data()
        bad = np.ptp(X, axis=2) > np.array([th[c] for c in ch])
        nbad = bad.sum(1)
        keep = nbad <= 4
        for i in np.where(keep & (nbad > 0))[0]:
            q = ep[i].copy()
            q.info["bads"] = [ch[j] for j in np.where(bad[i])[0]]
            X[i] = q.interpolate_bads().get_data()[0]
        X = X[keep]
        X -= X[:, :, ep.times <= 1e-9].mean(2, keepdims=True)
        v = ep.events[keep, 2]
        ix = [ch.index(c) for c in POST if c in ch]
        tgt = np.array([is_target(task, a) for a in v])
        emo = np.array([expression(a) for a in v]) if task == "emotions" else None
        for trials, m in (("all", np.ones(len(v), bool)), ("nontarget", ~tgt)):
            cells = {"pooled": [m]}
            if task == "emotions":
                cells["by_expression"] = [m & (emo == x) for x in ("happy", "angry", "fearful")]
            for avg, ms in cells.items():
                e = np.mean([X[mm][:, ix].mean(0) for mm in ms], axis=0) * 1e6
                for name, val in measures(e, ep.times).items():
                    for c, a in zip([c for c in POST if c in ch], val):
                        rows.append((sub, task, k, trials, avg, name, c, a))
                if k == 0 and trials == "all" and avg == "pooled":
                    erps = e
        rows += [(sub, task, k, "all", "count", "epochs", "", len(v)),
                 (sub, task, k, "nontarget", "count", "epochs", "", int((~tgt).sum())),
                 (sub, task, k, "all", "count", "presented", "", len(ev)),
                 (sub, task, k, "all", "count", "ics_removed", "", len(ica.exclude)),
                 (sub, task, k, "all", "count", "interpolated", "", int(bad[keep].sum()))]
    return rows, (sub, task, erps, ep.times)


def process_job(a):
    try:
        return process(*a)
    except Exception as err:  # reported by the notebook, never silently dropped
        return [(a[1], a[2], -1, "", "error", repr(err)[:200], "", np.nan)], None


# ---------------------------------------------------------------- classes
def right_side(amp, positive=False):
    """True where the right electrodes' mean is the more negative (or, for the P1, more positive)."""
    d = amp[RIGHT].mean(axis=1) - amp[LEFT].mean(axis=1)
    return d > 0 if positive else d < 0


def classes(people, table, peak="extreme", trials="all", avg="pooled"):
    """One row per participant: True = right, for each task and measure. `table(task, measure,
    trials, avg)` gives participants x electrodes."""
    out = people.copy()
    for t, s in (("words", "W"), ("faces", "F"), ("emotions", "E")):
        a = avg if t == "emotions" else "pooled"
        for m, suf in ((f"p2p_{peak}", "p"), ("n1mean", "m"), ("p1mean", "1")):
            out[s + suf] = right_side(table(t, m, trials, a), positive=suf == "1").reindex(out.index)
    return out


PATS = {"LRR": "TFS", "RRR": "language", "LLR": "faces", "LRL": "emotional", "LLL": "faces+emotional",
        "RLR": "faces+language", "RRL": "emotional+language", "RLL": "rTFS"}
PAT8 = list(PATS.values())
AGG = {"TFS": "TFS", "language": "1rFS", "faces": "1rFS", "emotional": "1rFS", "rTFS": "rTFS",
       "faces+emotional": "2rFS", "faces+language": "2rFS", "emotional+language": "2rFS"}
PAT4 = ["TFS", "1rFS", "2rFS", "rTFS"]
MEASURE = {"main": ("Wm", "Fp", "Ep"), "p2p": ("Wp", "Fp", "Ep"), "mean": ("Wm", "Fm", "Em"),
           "p1": ("W1", "F1", "E1")}
SIX = [("F", "L"), ("F", "M"), ("F", "R"), ("M", "L"), ("M", "M"), ("M", "R")]


def patterns(D, which="main"):
    s = D[list(MEASURE[which])].apply(lambda r: "".join("R" if v else "L" for v in r), axis=1)
    return s.map(PATS)


# ---------------------------------------------------------------- tests ([B], [W], [N])
def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    a = np.maximum.accumulate((len(p) - np.arange(len(p))) * p[o])
    r = np.empty(len(p))
    r[o] = np.minimum(a, 1)
    return r


def chi_ind(tab, rng, B=10000):
    """chisq.test(tab, simulate.p.value=TRUE, B=10000): statistic, p, bias-corrected V, stdres."""
    t = np.asarray(tab, float)
    t = t[:, t.sum(0) > 0]
    t = t[t.sum(1) > 0]
    n, r, c = t.sum(), t.sum(1), t.sum(0)
    if min(t.shape) < 2:
        return dict(x2=0.0, p=1.0, V=0.0)
    e = np.outer(r, c) / n
    x2 = ((t - e) ** 2 / e).sum()
    sim = stats.random_table(r.astype(int), c.astype(int)).rvs(B, random_state=rng)
    xs = ((sim - e) ** 2 / e).sum((1, 2))
    p = (1 + (xs >= x2 * (1 - 1e-9)).sum()) / (B + 1)
    a, b = t.shape
    ph = max(0, x2 / n - (a - 1) * (b - 1) / (n - 1))
    V = np.sqrt(ph / min(a - (a - 1) ** 2 / (n - 1) - 1, b - (b - 1) ** 2 / (n - 1) - 1))
    return dict(x2=x2, p=p, V=V)


def stdres(tab):
    """Adjusted standardized residuals, chisq.test()$stdres, as a DataFrame (nan for empty columns)."""
    n, r, c = tab.values.sum(), tab.sum(1).values, tab.sum(0).values
    e = np.outer(r, c) / n
    with np.errstate(divide="ignore", invalid="ignore"):
        return pd.DataFrame((tab.values - e) / np.sqrt(e * np.outer(1 - r / n, 1 - c / n)),
                            tab.index, tab.columns)


def chi_gof(k, rng, B=10000):
    """chisq.test(k, simulate.p.value=TRUE): equal frequencies."""
    k = np.asarray(k, float)
    if k.sum() == 0:
        return 0.0, 1.0
    e = k.sum() / len(k)
    x2 = ((k - e) ** 2 / e).sum()
    xs = ((rng.multinomial(int(k.sum()), np.ones(len(k)) / len(k), B) - e) ** 2 / e).sum(1)
    return x2, (1 + (xs >= x2 * (1 - 1e-9)).sum()) / (B + 1)


def within(k4, rng):
    """[W]: omnibus over the four patterns, then the six pairs, Holm-corrected."""
    x2, p = chi_gof(k4.values, rng)
    pairs = [(a, b) for i, a in enumerate(PAT4) for b in PAT4[i + 1:]]
    pp = holm([chi_gof([k4[a], k4[b]], rng)[1] for a, b in pairs])
    return x2, p, dict(zip(pairs, pp))


def count_table(D, by, pat, cols):
    return pd.crosstab(by, pat).reindex(columns=cols, fill_value=0)


def six_label(D):
    return D.sex + D.g3


def typical(D, which="main"):
    w, f, e = MEASURE[which]
    return pd.DataFrame({"words": ~D[w].astype(bool), "faces": D[f].astype(bool),
                         "emotions": D[e].astype(bool)})


def binom18(T, g):
    """[N]: exact two-sided binomial tests against 50%, Holm over six groups by three tasks."""
    r = [(t, a + b, int(T[t][g == a + b].sum()), int((g == a + b).sum()))
         for t in T for a, b in SIX]
    d = pd.DataFrame(r, columns=["task", "group", "k", "n"])
    d["share"] = 100 * d.k / d.n
    d["p"] = [stats.binomtest(int(k), int(n), 0.5).pvalue for k, n in zip(d.k, d.n)]
    d["p_adj"] = holm(d.p)
    return d.set_index(["task", "group"])
E
cat > $TMPDIR/runall.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/reinke-2026')
import segregation as S, pandas as pd
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    n=int(sys.argv[1]); files=S.list_files(); subs=[f'sub-{i:03d}' for i in range(1,100)][:n]
    if n<99: subs+=['sub-099']
    seeds=[S.seed_of('fig1-typical-most-common',k) for k in range(5)]
    t=time.time()
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(S.process_job,[(files,s,t,seeds) for s in subs for t in S.TASKS]))
    print('s',time.time()-t,len(R)); 
    d=pd.DataFrame([r for a,_ in R for r in a],columns='sub task seed trials avg measure ch value'.split()); print(d[d.avg=='error'].to_string())
    print(d[(d.avg=='count')&(d.trials=='all')&(d.seed==0)].pivot_table(index=['sub'],columns=['measure','task'],values='value').describe().round(1).T.to_string())
    if n<99: print(d[(d.avg=='count')&(d['sub']=='sub-099')&(d.seed==0)])
    pickle.dump((d,[e for _,e in R]),open(os.environ['TMPDIR']+f'/res{n}.pkl','wb'))
E
date -u; /usr/bin/time -v $TMPDIR/v/bin/python $TMPDIR/runall.py 2 2>&1 | grep -v -E "Page|Average|swaps|Socket|Signals|File system|context|Exit|Percent"
```

```
Wed Dec 30 13:17:29 UTC 2026
s 34.21313500404358 9
          sub      task  seed trials    avg                                                       measure ch  value
2070  sub-099     words    -1         error  ValueError('The specified EOG channel cannot be found: Fp1')       NaN
2071  sub-099     faces    -1         error  ValueError('The specified EOG channel cannot be found: Fp1')       NaN
2072  sub-099  emotions    -1         error  ValueError('The specified EOG channel cannot be found: Fp1')       NaN
                       count   mean    std    min    25%    50%    75%    max
measure      task                                                            
epochs       emotions    2.0  128.0    1.4  127.0  127.5  128.0  128.5  129.0
             faces       2.0  126.0    8.5  120.0  123.0  126.0  129.0  132.0
             words       2.0  110.5   31.8   88.0   99.2  110.5  121.8  133.0
ics_removed  emotions    2.0    1.0    0.0    1.0    1.0    1.0    1.0    1.0
             faces       2.0    1.0    0.0    1.0    1.0    1.0    1.0    1.0
             words       2.0    1.5    0.7    1.0    1.2    1.5    1.8    2.0
interpolated emotions    2.0  225.0   60.8  182.0  203.5  225.0  246.5  268.0
             faces       2.0  219.5   71.4  169.0  194.2  219.5  244.8  270.0
             words       2.0  223.5  101.1  152.0  187.8  223.5  259.2  295.0
presented    emotions    2.0  160.0    0.0  160.0  160.0  160.0  160.0  160.0
             faces       2.0  160.0    0.0  160.0  160.0  160.0  160.0  160.0
             words       2.0  160.0    0.0  160.0  160.0  160.0  160.0  160.0
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ar.py <<'E'
import sys,time; sys.path.insert(0,'entries/reinke-2026')
import segregation as S, numpy as np, mne, autoreject
from concurrent.futures import ProcessPoolExecutor
def f(a):
    files,s,t=a; raw=S.load_raw(files,s,t); ch=raw.ch_names; ev=S.read_events(files,s,t)
    raw.notch_filter(50); raw.filter(1,40); raw.set_eeg_reference('average')
    E=np.c_[ev['sample'],0*ev['sample'],ev['value']].astype(int)
    b=mne.Epochs(raw,E,tmin=-.3,tmax=.8,baseline=None,preload=True); eog=mne.preprocessing.create_eog_epochs(raw,ch_name=['Fp1','Fp2'],baseline=(None,-.2))
    ica=mne.preprocessing.ICA(n_components=.999999,method='picard',max_iter=500,random_state=1).fit(b,decim=2)
    ica.exclude,_=ica.find_bads_eog(eog,ch_name=['Fp1','Fp2'],threshold=3.0); ep=ica.apply(b.copy()).apply_baseline((None,0))
    th=autoreject.compute_thresholds(ep,random_state=1,verbose=False,n_jobs=1); nb=(np.ptp(ep.get_data(),axis=2)>np.array([th[c] for c in ch])).sum(1)
    o=[s,t,'literal',(nb<=4).sum()]
    for d in (1,4):
        t0=time.time(); ar=autoreject.AutoReject(n_interpolate=np.array([4]),random_state=1,n_jobs=1,verbose=False); ar.fit(ep.copy().decimate(d)); 
        l=ar.get_reject_log(ep); o+=[f'AR decim{d}',(~l.bad_epochs).sum(),'cons',{k:round(float(v),2) for k,v in ar.consensus_.items()},round(time.time()-t0,1)]
    return o
if __name__=='__main__':
    files=S.list_files()
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(f,[(files,s,t) for s,t in [('sub-001','words'),('sub-002','words'),('sub-030','faces'),('sub-060','emotions'),('sub-080','words'),('sub-045','emotions'),('sub-015','faces'),('sub-090','words')]]): print(*r)
E
$TMPDIR/v/bin/python $TMPDIR/ar.py
```

```
sub-001 words literal 121 AR decim1 159 cons {'eeg': 0.6} 1.1 AR decim4 158 cons {'eeg': 0.5} 0.5
sub-002 words literal 133 AR decim1 160 cons {'eeg': 0.3} 1.1 AR decim4 160 cons {'eeg': 0.4} 0.5
sub-030 faces literal 133 AR decim1 148 cons {'eeg': 0.2} 1.2 AR decim4 140 cons {'eeg': 0.2} 0.4
sub-060 emotions literal 144 AR decim1 158 cons {'eeg': 0.3} 1.1 AR decim4 157 cons {'eeg': 0.3} 0.4
sub-080 words literal 131 AR decim1 155 cons {'eeg': 0.4} 1.2 AR decim4 152 cons {'eeg': 0.4} 0.4
sub-045 emotions literal 115 AR decim1 158 cons {'eeg': 0.5} 0.8 AR decim4 158 cons {'eeg': 0.5} 0.3
sub-015 faces literal 130 AR decim1 153 cons {'eeg': 0.4} 1.2 AR decim4 154 cons {'eeg': 0.5} 0.5
sub-090 words literal 133 AR decim1 156 cons {'eeg': 0.3} 1.2 AR decim4 156 cons {'eeg': 0.4} 0.5
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed.py <<'E'
p='entries/reinke-2026/segregation.py'; s=open(p).read()
s=s.replace('''bad ... If more than four channels were marked as bad, the epoch was rejected". The thresholds are
  those of autoreject.compute_thresholds, the threshold step of autoreject local.
''','''bad ... If more than four channels were marked as bad, the epoch was rejected". Two readings:
  "pipeline", the step as MNE-BIDS-Pipeline runs it, AutoReject(n_interpolate=[4]), in which the number
  of bad channels that rejects an epoch is cross-validated; "literal", the same per-channel thresholds
  with every epoch of more than four bad channels rejected. ASSUMPTION: "pipeline" is the main reading,
  because the claims file asks for "that pipeline's automatic peak-to-peak rejection" and the paper
  reports more than 100 valid epochs for everybody, which only this reading gives (the notebook shows it).
''')
a=s.index('        th = autoreject.compute_thresholds('); b=s.index('    return rows, (sub, task, erps, ep.times)')
new='''        for rule in ("pipeline", "literal") if k == 0 else ("pipeline",):
            if rule == "pipeline":
                ar = autoreject.AutoReject(n_interpolate=np.array([4]), random_state=seed,
                                           n_jobs=1, verbose=False).fit(ep)
                th = {c: ar.threshes_[c] for c in ch}
                clean, log = ar.transform(ep, return_log=True)
                X, keep = clean.get_data(), ~log.bad_epochs
                repaired = int((log.labels[keep] == 2).sum())
            else:
                X = ep.get_data()
                bad = np.ptp(X, axis=2) > np.array([th[c] for c in ch])
                keep = bad.sum(1) <= 4
                for i in np.where(keep & bad.any(1))[0]:
                    q = ep[i].copy()
                    q.info["bads"] = [ch[j] for j in np.where(bad[i])[0]]
                    X[i] = q.interpolate_bads().get_data()[0]
                X = X[keep]
                repaired = int(bad[keep].sum())
            X = X - X[:, :, ep.times <= 1e-9].mean(2, keepdims=True)
            v = ep.events[keep, 2]
            ix = [ch.index(c) for c in POST]
            tgt = np.array([is_target(task, a) for a in v])
            emo = np.array([expression(a) for a in v]) if task == "emotions" else None
            add = lambda trials, name, val: rows.append(
                (sub, task, k, rule, trials, "count", name, "", int(val)))
            add("all", "epochs", len(v))
            add("nontarget", "epochs", (~tgt).sum())
            add("all", "presented", len(ev))
            add("all", "ics_removed", len(ica.exclude))
            add("all", "interpolated", repaired)
            for trials, m in (("all", np.ones(len(v), bool)), ("nontarget", ~tgt)):
                cells = {"pooled": [m]}
                if task == "emotions":
                    cells["by_expression"] = [m & (emo == x) for x in ("happy", "angry", "fearful")]
                for avg, ms in cells.items():
                    e = np.mean([X[mm][:, ix].mean(0) for mm in ms], axis=0) * 1e6
                    for name, val in measures(e, ep.times).items():
                        rows += [(sub, task, k, rule, trials, avg, name, c, a) for c, a in zip(POST, val)]
                    if k == 0 and rule == "pipeline" and trials == "all" and avg == "pooled":
                        erps = e
'''
s=s[:a]+new+s[b:]
s=s.replace('[(a[1], a[2], -1, "", "error", repr(err)[:200], "", np.nan)]','[(a[1], a[2], -1, "", "", "error", repr(err)[:200], "", np.nan)]')
s=s.replace('''def classes(people, table, peak="extreme", trials="all", avg="pooled"):
    """One row per participant: True = right, for each task and measure. `table(task, measure,
    trials, avg)` gives participants x electrodes."""''','''COLS = ["sub", "task", "seed", "rule", "trials", "avg", "measure", "channel", "value"]


def classes(people, table, peak="extreme", trials="all", avg="pooled"):
    """One row per participant: True = right, for each task and measure. `table(task, measure,
    trials, avg)` gives participants x electrodes."""''')
open(p,'w').write(s)
r=open(p.replace('entries/reinke-2026/segregation.py','')+'/dev/null') if 0 else None
E
python3 $TMPDIR/ed.py
sed -i "s/columns='sub task seed trials avg measure ch value'.split()/columns=S.COLS/; s/(d.trials=='all')&(d.seed==0)\]/(d.trials=='all')\&(d.seed==0)\&(d.rule=='pipeline')]/; s/if n<99: print(d.*/pass/; s/if n<99: subs/if 0: subs/; s/index=\['sub'\]/index='sub'/" $TMPDIR/runall.py
date -u; timeout 300 $TMPDIR/v/bin/python $TMPDIR/runall.py 1 && (nohup $TMPDIR/v/bin/python $TMPDIR/runall.py 99 > $TMPDIR/all.log 2>&1 &)
```

```
Wed Dec 30 13:18:52 UTC 2026
s 18.426749229431152 3
Empty DataFrame
Columns: [sub, task, seed, rule, trials, avg, measure, channel, value]
Index: []
                       count   mean  std    min    25%    50%    75%    max
measure      task                                                          
epochs       emotions    1.0  152.0  NaN  152.0  152.0  152.0  152.0  152.0
             faces       1.0  158.0  NaN  158.0  158.0  158.0  158.0  158.0
             words       1.0  156.0  NaN  156.0  156.0  156.0  156.0  156.0
ics_removed  emotions    1.0    1.0  NaN    1.0    1.0    1.0    1.0    1.0
             faces       1.0    1.0  NaN    1.0    1.0    1.0    1.0    1.0
             words       1.0    1.0  NaN    1.0    1.0    1.0    1.0    1.0
interpolated emotions    1.0  282.0  NaN  282.0  282.0  282.0  282.0  282.0
             faces       1.0  321.0  NaN  321.0  321.0  321.0  321.0  321.0
             words       1.0  244.0  NaN  244.0  244.0  244.0  244.0  244.0
presented    emotions    1.0  160.0  NaN  160.0  160.0  160.0  160.0  160.0
             faces       1.0  160.0  NaN  160.0  160.0  160.0  160.0  160.0
             words       1.0  160.0  NaN  160.0  160.0  160.0  160.0  160.0
```

**Agent**

The full run is going in the background. Meanwhile I'm coding each claim's criterion and testing it against the paper's own amplitudes on OSF, where the expected answers are known.

**Agent calls Bash**

```bash
sleep 20; cat $TMPDIR/all.log; ps aux | grep -c "runall.py 99"
cat > $TMPDIR/gen.py <<'E'
import yaml
c=yaml.safe_load(open('claims/reinke-2026.yaml'))['claims']
print('EXPECTED = {')
for x in c:
    if x.get('expected'):
        print(f'    "{x["id"]}": [')
        for e in x['expected']: print(f'        ({e["quantity"]!r}, {e["value"]}, {e["tolerance"]}),')
        print('    ],')
print('}')
E
python3 $TMPDIR/gen.py > $TMPDIR/exp.txt
cat > $TMPDIR/crit.py <<'E'
"""The criteria of claims/reinke-2026.yaml as code, one function per tested claim.

Each function takes the participants' classes (segregation.classes) and a generator, and returns the
outcome the criterion gives, the values in the order of `expected`, and a line of details. Keeping them
as functions lets the notebook apply the same criterion under every reading of the open details.
EXPECTED holds the paper's values and tolerances, copied from the claims file. They are only compared
with what is measured.
"""
import numpy as np
import pandas as pd

from segregation import (AGG, PAT4, PAT8, SIX, binom18, chi_gof, chi_ind, count_table, holm, patterns,
                         six_label, stdres, typical, within)

@@EXP@@

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
CRITERIA = {}


def claim(name):
    def wrap(f):
        CRITERIA[name] = f
        return f
    return wrap


def inside(name, vals):
    return [abs(v - e) <= t + 1e-9 for v, (_, e, t) in zip(vals, EXPECTED[name], strict=True)]


def judge(name, vals, conds):
    """All parts hold: reproduced. Some: partially. None: not reproduced."""
    a = inside(name, vals) + [bool(c) for c in conds]
    txt = f"values within tolerance {sum(inside(name, vals))}/{len(vals)}; conditions {[bool(c) for c in conds]}"
    return (R if all(a) else P if any(a) else N), vals, txt


def pct(mask):
    return 100 * float(np.mean(mask))


def grp(D, sex=None, g=None):
    m = pd.Series(True, D.index)
    if sex:
        m &= D.sex == sex
    if g:
        m &= D.g3 == g
    return m


def share(s, m, *names):
    return 100 * float(s[m].isin(names).mean())


# ---------------------------------------------------------------- Figure 1
@claim("fig1-typical-most-common")
def _(D, rng):
    T = typical(D)
    v = [pct(T[t]) for t in ("emotions", "faces", "words")]
    return judge("fig1-typical-most-common", v, [min(v) > 50])


def six_by_typical(D, task, which="main"):
    return count_table(D, six_label(D), typical(D, which)[task], [True, False])


@claim("fig1-no-group-difference")
def _(D, rng):
    r = {t: chi_ind(six_by_typical(D, t), rng) for t in ("emotions", "faces", "words")}
    p = holm([x["p"] for x in r.values()])
    txt = "; ".join(f"{t} X2={x['x2']:.2f} p_adj={q:.3f} V={x['V']:.2f}" for (t, x), q in zip(r.items(), p))
    return (R if min(p) >= 0.05 else N), [], txt


@claim("fig1-emotional-faces-female-residuals")
def _(D, rng):
    n = "fig1-emotional-faces-female-residuals"
    T, z = typical(D).emotions, stdres(six_by_typical(D, "emotions"))[True]
    o, v, t = judge(n, [pct(T[grp(D, "F", "L")]), pct(T[grp(D, "F", "M")])], [z["FL"] < -2, z["FM"] > 2])
    return o, v, t + f"; residuals FL {z['FL']:.2f}, FM {z['FM']:.2f}"


@claim("fig1-faces-mixed-male-residual")
def _(D, rng):
    T, z = typical(D).faces, stdres(six_by_typical(D, "faces"))[True]
    o, v, t = judge("fig1-faces-mixed-male-residual", [pct(T[grp(D, "M", "M")])],
                    [z["MM"] < -2, z.drop("MM").abs().max() <= 2])
    return o, v, t + "; residuals " + ", ".join(f"{k} {x:.2f}" for k, x in z.items())


@claim("fig1-words-no-residual")
def _(D, rng):
    z = stdres(six_by_typical(D, "words"))[True]
    return (R if z.abs().max() <= 2 else N), [], "residuals " + ", ".join(f"{k} {x:.2f}" for k, x in z.items())


@claim("fig1-words-typical-two-groups")
def _(D, rng):
    b = binom18(typical(D), six_label(D)).loc["words"]
    o, v, t = judge("fig1-words-typical-two-groups", [b.share["FM"], b.share["MR"]],
                    [b.p_adj[g] < 0.05 and b.share[g] > 50 for g in ("FM", "MR")])
    return o, v, t + f"; p_adj FM {b.p_adj['FM']:.4f}, MR {b.p_adj['MR']:.4f}"


@claim("fig1-no-other-group-above-chance")
def _(D, rng):
    b = binom18(typical(D), six_label(D)).drop([("words", "FM"), ("words", "MR")])
    i = b.p_adj.idxmin()
    return (R if b.p_adj.min() >= 0.05 else N), [], (
        f"smallest p_adj {b.p_adj.min():.3f} at {i}; shares {b.share.min():.1f} to {b.share.max():.1f}%")


@claim("disc-atypical-majority-groups")
def _(D, rng):
    T = ~typical(D)
    v = [pct(T.faces[grp(D, "M", "M")]), pct(T.emotions[grp(D, "M", "M")]),
         pct(T.emotions[grp(D, "F", "L")]), pct(T.emotions[grp(D, "M", "L")])]
    return judge("disc-atypical-majority-groups", v, [x > 50 for x in v])


# ---------------------------------------------------------------- Figure 2 and Discussion
def shares8(D, which="main"):
    return 100 * patterns(D, which).value_counts(normalize=True).reindex(PAT8, fill_value=0)


@claim("fig2-tfs-most-common")
def _(D, rng):
    s = shares8(D)
    return judge("fig2-tfs-most-common", [s.TFS], [s.drop("TFS").max() < s.TFS])


@claim("fig2-pattern-distribution")
def _(D, rng):
    n, s = "fig2-pattern-distribution", shares8(D)
    v = [s[k] for k in ("faces+emotional", "language", "emotional", "rTFS", "emotional+language",
                        "faces+language", "faces")]
    k = sum(inside(n, v))
    return (R if k == 7 and s.min() > 0 else P if k >= 4 else N), v, f"{k} of 7 values within tolerance; {(s > 0).sum()} patterns occur"


@claim("fig2-crowding-common")
def _(D, rng):
    s = shares8(D)
    a, b = s["faces+emotional"], s["language"]
    rk = lambda x, k: (s.drop(k) > x).sum() + 1, (s.drop(k) >= x).sum() + 1
    ra, rb = [((s > x).sum() + 1, (s >= x).sum()) for x in (a, b)]
    ok = ra == (2, 2) and rb == (3, 3)
    return (R if ok else P if max(ra[1], rb[1]) <= 3 else N), [], (
        f"all left {a:.1f}% rank {ra[0]}, all right {b:.1f}% rank {rb[0]} (ties to {ra[1]}, {rb[1]})")


@claim("fig2-rtfs-not-rarest")
def _(D, rng):
    s = shares8(D)
    o, v, t = judge("fig2-rtfs-not-rarest", [s.rTFS], [s["faces+language"] < s.rTFS, s["emotional+language"] < s.rTFS])
    return o, v, t + f"; faces+language {s['faces+language']:.1f}%, emotional+language {s['emotional+language']:.1f}%"


@claim("fig2-two-reversals-not-rarer")
def _(D, rng):
    s = shares8(D)
    g = s.groupby(AGG).sum()
    rest = s.drop("TFS")
    top = rest[rest == rest.max()].index
    return judge("fig2-two-reversals-not-rarer", [g["1rFS"], g["2rFS"]],
                 [g["2rFS"] >= g["1rFS"], all(AGG[k] == "2rFS" for k in top)])


@claim("disc-language-faces-same-hemisphere")
def _(D, rng):
    n = "disc-language-faces-same-hemisphere"
    v = [pct(D.Wm == D.Fp)]
    return (R if all(inside(n, v)) else N), v, ""


@claim("disc-faces-emotional-faces-same-hemisphere")
def _(D, rng):
    v = [pct(D.Fp == D.Ep), pct(D.Fp != D.Ep)]
    return judge("disc-faces-emotional-faces-same-hemisphere", v, [])


@claim("disc-emotional-faces-left")
def _(D, rng):
    v = [pct(~D.Ep.astype(bool))]
    return (R if all(inside("disc-emotional-faces-left", v)) else N), v, ""


# ---------------------------------------------------------------- handedness and sex
def p4(D):
    return patterns(D).map(AGG)


def four(D, by):
    return count_table(D, by, p4(D), PAT4)


def absence(tab, rng):
    x = chi_ind(tab, rng)
    return x, f"X2={x['x2']:.2f} p={x['p']:.4f} V={x['V']:.2f}; largest |residual| {np.nanmax(stdres(tab).abs().values):.2f}"


@claim("fig3-two-handedness-no-difference")
def _(D, rng):
    t = four(D, D.g2)
    x, s = absence(t, rng)
    big = np.nanmax(stdres(t).abs().values) > 2
    return (N if x["p"] < 0.05 else P if big else R), [], s


@claim("fig3-tfs-share-two-handedness")
def _(D, rng):
    s = p4(D)
    v = [share(s, D.g2 == "R", "TFS"), share(s, D.g2 == "L", "TFS")]
    return judge("fig3-tfs-share-two-handedness", v, [v[0] > v[1]])


def omnibus_absent(m):
    def f(D, rng):
        k = p4(D)[m(D)].value_counts().reindex(PAT4, fill_value=0)
        x2, p = chi_gof(k.values, rng)
        return (R if p >= 0.05 else N), [], f"counts {k.to_dict()} X2={x2:.2f} p={p:.4f}"
    return f


CRITERIA["table1-left-no-pattern-difference"] = omnibus_absent(lambda D: D.g2 == "L")
CRITERIA["table2-left-no-pattern-difference"] = omnibus_absent(lambda D: D.g3 == "L")


def within_text(k, x2, p, pp):
    return f"counts {k.to_dict()} X2={x2:.2f} p={p:.4f}; p_adj " + ", ".join(f"{a}/{b} {q:.3f}" for (a, b), q in pp.items())


def pattern_test(m, need, forbid_rest, only_omnibus_partial=True):
    """Omnibus significant; each pair (more, less) in `need` significant in that direction; with
    `forbid_rest`, no other pair significant (or, given a list, none of those)."""
    def f(D, rng):
        k = p4(D)[m(D)].value_counts().reindex(PAT4, fill_value=0)
        x2, p, pp = within(k, rng)
        q = lambda a, b: pp.get((a, b), pp.get((b, a)))
        ok = [k[a] > k[b] and q(a, b) < 0.05 for a, b in need]
        rest = [v for (a, b), v in pp.items() if (a, b) not in need and (b, a) not in need]
        good = all(ok) and (not forbid_rest or all(v >= 0.05 for v in rest))
        return (N if p >= 0.05 else R if good else P), [], within_text(k, x2, p, pp)
    return f


RAREST = [("TFS", "rTFS"), ("1rFS", "rTFS"), ("2rFS", "rTFS")]


def some_pairs(m):
    """table1-right and table2-right: partial when the omnibus holds and only some of the pairs do."""
    g = pattern_test(m, RAREST, True)
    return g


CRITERIA["table1-right-rtfs-rarer"] = some_pairs(lambda D: D.g2 == "R")
CRITERIA["table2-right-rtfs-rarer"] = some_pairs(lambda D: D.g3 == "R")
CRITERIA["table2-mixed-tfs-over-rtfs"] = pattern_test(lambda D: D.g3 == "M", RAREST[:1], True)


@claim("fig4-three-handedness-no-difference")
def _(D, rng):
    x, s = absence(four(D, D.g3), rng)
    return (R if x["p"] >= 0.05 else N), [], s


@claim("fig4-tfs-share-three-handedness")
def _(D, rng):
    s, z = p4(D), stdres(four(D, D.g3))
    o, v, t = judge("fig4-tfs-share-three-handedness", [share(s, D.g3 == g, "TFS") for g in "RML"], [z.loc["L", "TFS"] < -2])
    return o, v, t + f"; residual of TFS in left-handers {z.loc['L', 'TFS']:.2f}"


def rarest(tab, k="rTFS"):
    return [tab.loc[g, k] < tab.loc[g].drop(k).min() for g in tab.index]


@claim("fig4-rtfs-least-common")
def _(D, rng):
    s, t4 = p4(D), four(D, D.g3)
    o, v, t = judge("fig4-rtfs-least-common", [share(s, D.g3 == "R", "rTFS"), share(s, D.g3 == "L", "2rFS")], rarest(t4))
    return o, v, t + f" (rarest in {list(t4.index)})"


@claim("disc-right-handers-model-order")
def _(D, rng):
    s = p4(D)
    v = [share(s, D.g3 == "R", k) for k in PAT4]
    a = [share(s, D.g3 != "", k) for k in PAT4]
    dec = lambda x: all(i > j for i, j in zip(x, x[1:]))
    o, v, t = judge("disc-right-handers-model-order", v, [dec(v), not dec(a)])
    return o, v, t + "; whole sample " + ", ".join(f"{k} {x:.1f}%" for k, x in zip(PAT4, a))


@claim("fig5-sex-no-difference")
def _(D, rng):
    x, s = absence(four(D, D.sex), rng)
    return (R if x["p"] >= 0.05 else N), [], s


@claim("fig5-shares-by-sex")
def _(D, rng):
    s = p4(D)
    v = [share(s, D.sex == g, k) for k in ("TFS", "rTFS") for g in "FM"]
    return judge("fig5-shares-by-sex", v, [v[0] > v[1], *rarest(four(D, D.sex))])


CRITERIA["table3-females-pattern-difference"] = pattern_test(lambda D: D.sex == "F", [RAREST[0], RAREST[2]], False)
CRITERIA["table3-males-pattern-difference"] = pattern_test(lambda D: D.sex == "M", RAREST[2:], True)


def one_sex(sex, cols, present):
    def f(D, rng):
        d = D[D.sex == sex]
        s = patterns(d) if cols is PAT8 else p4(d)
        t = count_table(d, d.g3, s, cols)
        x, txt = absence(t.loc[:, t.sum() > 0], rng)
        if cols is PAT8:
            txt += f"; residual of TFS in right-handers {stdres(t).loc['R', 'TFS']:.2f}"
        return (R if (x["p"] < 0.05) == present else N), [], txt
    return f


CRITERIA["fig6-males-handedness-no-difference"] = one_sex("M", PAT4, False)
CRITERIA["fig6-females-handedness-difference"] = one_sex("F", PAT4, True)
CRITERIA["fig7-males-eight-patterns-no-difference"] = one_sex("M", PAT8, False)
CRITERIA["fig7-females-eight-patterns-difference"] = one_sex("F", PAT8, True)


@claim("fig6-mixed-females-tfs")
def _(D, rng):
    d = D[D.sex == "F"]
    s, z = p4(d), stdres(four(d, d.g3))
    o, v, t = judge("fig6-mixed-females-tfs", [share(s, d.g3 == "M", "TFS"), share(s, d.g3 == "M", "1rFS")],
                    [z.loc["M", "TFS"] > 2, z.loc["M", "1rFS"] < -2])
    return o, v, t + f"; residuals TFS {z.loc['M', 'TFS']:.2f}, 1rFS {z.loc['M', '1rFS']:.2f}"


@claim("fig6-males-tfs-by-handedness")
def _(D, rng):
    d = D[D.sex == "M"]
    s, z = p4(d), stdres(four(d, d.g3))
    o, v, t = judge("fig6-males-tfs-by-handedness", [share(s, d.g3 == g, "TFS") for g in "RLM"], [z.loc["R", "TFS"] > 2])
    return o, v, t + f"; residual of TFS in right-handers {z.loc['R', 'TFS']:.2f}"


@claim("fig6-males-2rfs-most-common")
def _(D, rng):
    d = D[D.sex == "M"]
    s, t4 = p4(d), four(d, d.g3)
    top = [t4.loc[g, "2rFS"] > t4.loc[g].drop("2rFS").max() for g in "LM"]
    return judge("fig6-males-2rfs-most-common", [share(s, d.g3 == g, "2rFS") for g in "LM"], top)


six = lambda sex, g: (lambda D: grp(D, sex, g))
CRITERIA["table4-right-males-tfs-over-rtfs"] = pattern_test(six("M", "R"), RAREST[:1], False)
CRITERIA["table4-mixed-females-tfs-over-rtfs"] = pattern_test(six("F", "M"), RAREST[:1], False)


@claim("table4-other-groups-no-pattern-difference")
def _(D, rng):
    s, out, ps = p4(D), [], []
    for a, b in (("M", "L"), ("M", "M"), ("F", "R"), ("F", "L")):
        k = s[grp(D, a, b)].value_counts().reindex(PAT4, fill_value=0)
        x2, p = chi_gof(k.values, rng)
        ps.append(p)
        out.append(f"{a}{b} {list(k)} X2={x2:.2f} p={p:.3f}")
    return (R if min(ps) >= 0.05 else N), [], "; ".join(out)


# ---------------------------------------------------------------- Figure 7
TWO = ["faces+emotional", "faces+language", "emotional+language"]
ONE = ["language", "faces", "emotional"]


@claim("fig7-males-2rfs-left-crowding")
def _(D, rng):
    d = D[D.sex == "M"]
    s, t = patterns(d), count_table(d, d.g3, patterns(d), PAT8)
    v = [share(s, d.g3 == "L", k) for k in TWO]
    c = [min(v) > 0 and v[0] > max(v[1:]), t.loc[["R", "M"], TWO[1:]].values.sum() == 0]
    o, v, x = judge("fig7-males-2rfs-left-crowding", v, c)
    return o, v, x + f"; other two 2rFS patterns in right- and mixed-handed males {t.loc[['R', 'M'], TWO[1:]].values.sum()}"


@claim("fig7-females-2rfs-left-crowding")
def _(D, rng):
    d = D[D.sex == "F"]
    s, t = patterns(d), count_table(d, d.g3, patterns(d), PAT8)
    v = [share(s, d.g3 == "R", TWO[1]), share(s, d.g3 == "L", TWO[2])]
    only = lambda k, g: t.loc[g, k] > 0 and t[k].drop(g).sum() == 0
    c = [t[TWO[0]].sum() > t[TWO[1:]].sum().max(), t[TWO[0]].min() > 0, only(TWO[1], "R"), only(TWO[2], "L")]
    o, v, x = judge("fig7-females-2rfs-left-crowding", v, c)
    return o, v, x + "; counts L/M/R " + ", ".join(f"{k} {list(t[k])}" for k in TWO)


@claim("fig7-language-reversal-most-common-1rfs")
def _(D, rng):
    s = patterns(D)
    v = [share(s, grp(D, a, b), "language") for a, b in (("M", "R"), ("M", "M"), ("M", "L"), ("F", "R"), ("F", "M"), ("F", "L"))]
    c, txt = [], []
    for g in "MF":
        k = s[D.sex == g].value_counts().reindex(ONE, fill_value=0)
        c.append(k.language > k.drop("language").max())
        txt.append(f"{g} {k.to_dict()}")
    o, v, x = judge("fig7-language-reversal-most-common-1rfs", v, c)
    return o, v, x + "; " + "; ".join(txt)


@claim("fig7-females-eight-patterns-residuals")
def _(D, rng):
    d = D[D.sex == "F"]
    s = patterns(d)
    z = stdres(count_table(d, d.g3, s, PAT8)).fillna(0)
    ks = [("L", "emotional+language"), ("M", "TFS"), ("R", "language")]
    o, v, t = judge("fig7-females-eight-patterns-residuals", [share(s, d.g3 == g, k) for g, k in ks], [z.loc[g, k] > 2 for g, k in ks])
    return o, v, t + "; residuals " + ", ".join(f"{z.loc[g, k]:.2f}" for g, k in ks)


# ---------------------------------------------------------------- Supplement A, P1
def p1_right(D):
    return pd.DataFrame({"emotions": D.E1, "faces": D.F1, "words": D.W1}).astype(bool)


@claim("supa-p1-right-handers-right")
def _(D, rng):
    T = p1_right(D)
    v = [pct(T[t][grp(D, s, "R")]) for s in "FM" for t in T]
    return judge("supa-p1-right-handers-right", v, [min(v) > 50, v[2] < min(v[:2]), v[5] < min(v[3:5])])


@claim("supa-p1-mixed-females-emotional-faces")
def _(D, rng):
    n = "supa-p1-mixed-females-emotional-faces"
    b = binom18(p1_right(D), six_label(D))
    me = b.loc[("emotions", "FM")]
    rest = b.drop(("emotions", "FM"))
    v = [me.share]
    sig = me.p_adj < 0.05 and me.share > 50
    o = R if all(inside(n, v)) and sig and rest.p_adj.min() >= 0.05 else P if sig else N
    return o, v, f"p_adj {me.p_adj:.4f}; {(rest.p_adj < 0.05).sum()} other tests below 0.05, smallest {rest.p_adj.min():.3f} at {rest.p_adj.idxmin()}"


def dist(name, which, order, top, extra=lambda D, s: True, need=0):
    def f(D, rng):
        s = shares8(D, which)
        v = [s[k] for k in order]
        k, first = sum(inside(name, v)), s[top] > s.drop(top).max()
        o = R if k == len(v) and first else P if first and extra(D, s) and k >= need else N
        return o, v, f"{k} of {len(v)} values within tolerance; most common {s.idxmax()} {s.max():.1f}%"
    return f


LESS = lambda D, s: s.TFS < shares8(D).TFS
CRITERIA["supa-p1-pattern-distribution"] = dist(
    "supa-p1-pattern-distribution", "p1",
    ["language", "TFS", "faces+emotional", "rTFS", "faces", "emotional", "emotional+language", "faces+language"],
    "language", need=4)
CRITERIA["supb-p2p-pattern-distribution"] = dist(
    "supb-p2p-pattern-distribution", "p2p",
    ["language", "faces+emotional", "TFS", "rTFS", "faces+language", "faces", "emotional+language"], "language", LESS)
CRITERIA["supb-mean-pattern-distribution"] = dist(
    "supb-mean-pattern-distribution", "mean",
    ["faces+emotional", "TFS", "language", "rTFS", "emotional+language", "faces", "faces+language"], "faces+emotional", LESS)


@claim("supa-p1-handedness-no-difference")
def _(D, rng):
    ps, txt = [], []
    for g in "MF":
        d = D[D.sex == g]
        x, t = absence(count_table(d, d.g3, patterns(d, "p1"), PAT8).loc[:, lambda t: t.sum() > 0], rng)
        ps.append(x["p"])
        txt.append(f"{g} {t}")
    return (R if min(ps) >= 0.05 else N), [], "; ".join(txt)


@claim("supa-p1-males-all-right")
def _(D, rng):
    d = D[D.sex == "M"]
    s = patterns(d, "p1")
    z = stdres(count_table(d, d.g3, s, PAT8)).fillna(0)
    ks = [("M", "faces+emotional"), ("R", "language"), ("L", "language")]
    q = [z.loc[k] for k in ks]
    o, v, t = judge("supa-p1-males-all-right", [share(s, d.g3 == g, k) for g, k in ks], [q[0] > 2, q[1] > 2, q[2] < -2])
    return o, v, t + "; residuals " + ", ".join(f"{x:.2f}" for x in q)


# ---------------------------------------------------------------- Supplement B
@claim("supb-p2p-words-no-lateralization")
def _(D, rng):
    T, lab = typical(D, "p2p"), six_label(D)
    b = binom18(T, lab).loc["words"]
    x = [chi_ind(six_by_typical(D, t, "p2p"), rng) for t in ("words", "faces", "emotions")]
    q = holm([i["p"] for i in x])[0]
    o, v, t = judge("supb-p2p-words-no-lateralization", [b.share["MR"], b.share["FL"]], [b.p_adj.min() >= 0.05, q >= 0.05])
    return o, v, t + f"; smallest binomial p_adj {b.p_adj.min():.3f}; X2={x[0]['x2']:.2f} p_adj={q:.3f} V={x[0]['V']:.2f}"


@claim("supb-mean-faces-reversal")
def _(D, rng):
    A, B = typical(D), typical(D, "mean")
    mr = grp(D, "M", "R")
    v = [pct(A.emotions[mr]), pct(A.faces[mr]), pct(B.emotions[mr]), pct(B.faces[mr])]
    gs = [("M", "R"), ("F", "R"), ("F", "M")]
    a = [pct(A[t][grp(D, *g)]) for g in gs for t in ("emotions", "faces")]
    b = [pct(B[t][grp(D, *g)]) for g in gs for t in ("emotions", "faces")]
    o, v, t = judge("supb-mean-faces-reversal", v, [max(b) < 50, min(a) > 50])
    f = lambda x: "/".join(f"{i:.0f}" for i in x)
    return o, v, t + f"; MR, FR, FM (emotional/faces) main {f(a)}%, mean {f(b)}%"


@claim("supb-mean-mixed-males-unchanged")
def _(D, rng):
    A, B = ~typical(D), ~typical(D, "mean")
    v = [pct(T[t][grp(D, "M", g)]) for g in "ML" for T in (A, B) for t in ("emotions", "faces")]
    ch = {f"M{g} {t}": int(B[t][grp(D, "M", g)].sum() - A[t][grp(D, "M", g)].sum()) for g in "ML" for t in ("emotions", "faces")}
    o, v, t = judge("supb-mean-mixed-males-unchanged", v, [])
    return o, v, t + f"; change in participants, mean minus main {ch}"


@claim("supb-tfs-reduced-by-group")
def _(D, rng):
    a, lab, ok, low, txt = patterns(D), six_label(D), [], [], []
    for w, gain in (("p2p", "language"), ("mean", "faces+emotional")):
        b = patterns(D, w)
        d = shares8(D, w) - shares8(D)
        g = {x: int((b[lab == x] == "TFS").sum() - (a[lab == x] == "TFS").sum()) for x in sorted(lab.unique())}
        low.append(d.TFS < 0)
        ok += [d.TFS < 0, max(g.values()) <= 0, d.drop(gain).max() < d[gain]]
        txt.append(f"{w}: TFS {d.TFS:+.1f} points, lower in {sum(v < 0 for v in g.values())} and higher in "
                   f"{sum(v > 0 for v in g.values())} of 6 groups, largest gain {d.idxmax()} {d.max():+.1f}")
    return (R if all(ok) else P if all(low) else N), [], "; ".join(txt)
E
cat > $TMPDIR/mk.py <<'E'
import os
T=os.environ['TMPDIR']; s=open(T+'/crit.py').read().replace('@@EXP@@',open(T+'/exp.txt').read().strip())
s=s.replace('''    rk = lambda x, k: (s.drop(k) > x).sum() + 1, (s.drop(k) >= x).sum() + 1\n''','')
s=s.replace('''def some_pairs(m):
    """table1-right and table2-right: partial when the omnibus holds and only some of the pairs do."""
    g = pattern_test(m, RAREST, True)
    return g


''','').replace('some_pairs(lambda D: D.g2 == "R")','pattern_test(lambda D: D.g2 == "R", RAREST, True)').replace('some_pairs(lambda D: D.g3 == "R")','pattern_test(lambda D: D.g3 == "R", RAREST, True)').replace(', only_omnibus_partial=True','')
s=s.replace('from segregation import (AGG, PAT4, PAT8, SIX, ','from segregation import (AGG, PAT4, PAT8, ')
open('entries/reinke-2026/criteria.py','w').write(s)
E
python3 $TMPDIR/mk.py
cat > $TMPDIR/t1.py <<'E'
import sys,os,pickle,yaml; sys.path.insert(0,'entries/reinke-2026')
import segregation as S, criteria as C, numpy as np, pandas as pd
o=pickle.load(open(os.environ['TMPDIR']+'/osf.pkl','rb'))['Final_DF']
p=o.drop_duplicates('Subjects').set_index('Subjects'); p=p[p.Sex.notna()]
M={'n1mean':'Mean_Amplitude_N170','p1mean':'Mean_Amplitude_P1','p2p_extreme':'Peak_to_Peak_Amplitude_N170'}
tab=lambda t,m,tr,a:o[o.Task==S.TASKS[t]].pivot(index='Subjects',columns='Channels',values=M[m])
ids=[c['id'] for c in yaml.safe_load(open('claims/reinke-2026.yaml'))['claims']]
print('missing',set(ids)-set(C.CRITERIA),'extra',set(C.CRITERIA)-set(ids))
for inc in (1,0):
    g3=np.where(p.LQ>=60,'R',np.where(p.LQ<=-60,'L','M')) if inc else np.where(p.LQ>60,'R',np.where(p.LQ<-60,'L','M'))
    D=S.classes(pd.DataFrame({'sex':p.Sex,'g3':g3,'g2':np.where(p.LQ>0,'R','L')},index=p.index),tab)
    for i in ids:
        if i in C.CRITERIA:
            r=C.CRITERIA[i](D,np.random.default_rng(S.seed_of(i))); 
            if inc or r[0]!='reproduced': print(inc,i,r[0],np.round(r[1],1),r[2])
E
$TMPDIR/v/bin/python $TMPDIR/t1.py; cat $TMPDIR/all.log
```

```
2
missing {'task-compliance'} extra set()
1 fig1-typical-most-common reproduced [55.1 63.3 74.5] values within tolerance 3/3; conditions [True]
1 fig1-no-group-difference reproduced [] emotions X2=11.64 p_adj=0.132 V=0.26; faces X2=5.70 p_adj=0.347 V=0.08; words X2=8.06 p_adj=0.303 V=0.18
1 fig1-emotional-faces-female-residuals reproduced [28.6 76.2] values within tolerance 2/2; conditions [True, True]; residuals FL -2.16, FM 2.19
1 fig1-faces-mixed-male-residual reproduced [30.] values within tolerance 1/1; conditions [True, True]; residuals FL 0.09, FM 0.88, FR 0.33, ML -0.14, MM -2.30, MR 0.54
1 fig1-words-no-residual reproduced [] residuals FL -0.95, FM 1.90, FR -0.84, ML -1.15, MM -1.11, MR 1.45
1 fig1-words-typical-two-groups reproduced [90.5 86.4] values within tolerance 2/2; conditions [True, True]; p_adj FM 0.0040, MR 0.0145
1 fig1-no-other-group-above-chance reproduced [] smallest p_adj 0.426 at ('emotions', 'FM'); shares 28.6 to 76.2%
1 disc-atypical-majority-groups reproduced [70.  70.  71.4 53.8] values within tolerance 4/4; conditions [True, True, True, True]
1 fig2-tfs-most-common reproduced [36.7] values within tolerance 1/1; conditions [True]
1 fig2-pattern-distribution reproduced [26.5 14.3  9.2  6.1  3.1  2.   2. ] 7 of 7 values within tolerance; 8 patterns occur
1 fig2-crowding-common reproduced [] all left 26.5% rank 2, all right 14.3% rank 3 (ties to 2, 3)
1 fig2-rtfs-not-rarest reproduced [6.1] values within tolerance 1/1; conditions [True, True]; faces+language 2.0%, emotional+language 3.1%
1 fig2-two-reversals-not-rarer reproduced [25.5 31.6] values within tolerance 2/2; conditions [True, True]
1 disc-language-faces-same-hemisphere reproduced [45.9] 
1 disc-faces-emotional-faces-same-hemisphere reproduced [83.7 16.3] values within tolerance 2/2; conditions []
1 disc-emotional-faces-left reproduced [44.9] 
1 fig3-two-handedness-no-difference reproduced [] X2=4.87 p=0.1907 V=0.14; largest |residual| 1.95
1 fig3-tfs-share-two-handedness reprodu
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat $TMPDIR/all.log; ls questions | head -3; f=$(ls questions/*.yaml | tail -1); head -50 $f; head -c 9000 attempts/fouke-2025-01.yaml; grep -n "provenance:" -A25 attempts/fouke-2025-01.yaml; ls schemas; python3 - <<'E'
import json
for f in ['schemas/attempt.schema.json','schemas/questions.schema.json','schemas/claims.schema.json']:
    try: print(f, json.dumps(json.load(open(f)))[:9000])
    except Exception as e: print(f,e)
E
```

```
Wed Dec 30 13:21:06 UTC 2026
README.md
adams-2017.yaml
aimon-2019.yaml
dandiset: "001193"
paper: doi:10.1038/s41562-022-01334-6
questions:
- claim: stimuli-word-frequency
  asked: 2026-11-02
  question: The criterion takes the frequencies from "the Modern Chinese word frequency list" of
    lingua.mtsu.edu/chinese-computing. The paper gives only the site's address, and the site has no
    word frequency list; its Modern Chinese frequency list counts single characters, and its only
    counts of two-character words are the bigram counts of two sub-corpora (news and general
    fiction). Should the criterion name the site's bigram counts, and say which sub-corpus and which
    total the frequencies per million divide by, or leave these open?
  passage: All the keywords were of two characters, and the word frequencies were matched between
    CORR (same in SYN-P and SEM, mean frequency = 31.88 per million, s.d. = 35.14) and SYN-C (mean
    frequency = 30.25 per million, s.d. = 73.58) (t(62) = 0.11, P = 0.91)
    (https://lingua.mtsu.edu/chinese-computing/). (Methods, The Chinese language and stimuli design)
  why: The list the criterion names does not exist, so the attempt used the site's bigram counts
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "kind: link" claims/*.yaml | head -3; f=$(grep -l "kind: link" claims/*.yaml | tail -1); grep -n -B3 -A22 "kind: link" $f | head -60; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:8]+n['cells'][-3:]: print('---',c['cell_type'],c['metadata']); print(''.join(c['source'])[:1100])
E
grep -n -E "def |embedded|literal|forbid|re\.compile|Install|install" tools/entry.py | head -90
```

```
claims/agarwal-2018.yaml
claims/aksenov-2026.yaml
claims/alasfour-2024.yaml
49-paper: doi:10.7554/elife.109538
50-claims:
51-- id: link-zheng-table-s2
52:  kind: link
53-  statement: The subjects of DANDI:000207 are the subjects with neurons in Supplementary Table 2 of
54-    Zheng et al. 2022 (ref. [41]), whose per-subject counts of boundary, event and clip-onset cells
55-    the subject exclusion of Methods E rests on.
56-  source: Methods E, paragraph 1; Figure S3 legend; Zheng et al. 2022, Supplementary Table 2
57-  quote: Subject IDs are presented according to the data in [41].
58-  data: with_labels
59-  criterion: Added by the author (protocol, Author, step 1.4). Subjects are matched by the patient
60-    ID in each file's NWB identifier (the part before "_CBID") and the CBID against the table's
61-    Patient ID and Subject ID. Reproduced when all 19 subjects with neurons in the table are found
62-    and agree on age and sex, and no file holds more units than the table's count of all cells
63-    (the files hold only MTL units); partially reproduced when some fail, naming them.
64-- id: fig1d-basic-capacity-four
65-  statement: In the network model with no chunking, after six items are presented at a uniform
[... 215 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/9e3fb5ec7e9d034e5d2821bf28de9bb6/dataviz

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

**Agent calls Bash**

```bash
date -u; cat $TMPDIR/all.log; sed -n 475,502p tools/entry.py; ls -d claims/../papers/datasets | head -1; grep -n -i "claims/" .github/workflows/*.yml 2>/dev/null | head -5; git status --short | head
```

```
Wed Dec 30 13:21:23 UTC 2026
def _local_data(code: str, start: int) -> bool:
    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
    the one local path an entry on a local dataset may name."""
    allowed = os.environ.get("ENCORE_LOCAL_DATA", "").rstrip("/")
    return bool(allowed) and code.startswith(allowed, start) and code[start + len(allowed):start + len(allowed) + 1] in ("/", "'", '"')


# A generator made with no seed, or a draw from numpy's global generator that no cell seeds: the results would differ
# from one run to the next (docs/protocol.md, Author, step 3).
UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")


def _derivation_checks(report: Report, where, code: str) -> None:
    if UNSEEDED.search(code) or (GLOBAL_DRAW.search(code) and "np.random.seed(" not in code):
        report.error(where, "draws random numbers without a seed; take the seed from the claim (docs/protocol.md)")
    if EMBEDDED_IMAGE.search(code):
        report.error(where, "contains an encoded image; figures must be computed from the data")
    if READS_A_FIGURE.search(code):
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "slot|#[0-9a-f]{6}" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -24; cp $TMPDIR/res1.pkl $TMPDIR/x.pkl
cat > $TMPDIR/evalcell.py <<'E'
RULES, PEAKS, TRIALS, AVGS = ("pipeline", "literal"), ("extreme", "local"), ("all", "nontarget"), ("pooled", "by_expression")
MAIN = ("pipeline", "extreme", "all", "pooled")
amp_t = amp[amp.avg != "count"]
wide = {k: g.pivot(index="sub", columns="channel", values="value")
        for k, g in amp_t.groupby(["seed", "rule", "task", "measure", "trials", "avg"])}


def classes_for(reading=MAIN, k=0, people=people):
    rule, peak, trials, avg = reading
    return S.classes(people, lambda t, m, tr, a: wide[(k, rule, t, m, tr, a)], peak, trials, avg)


CLASSES = {(r, 0): classes_for(r) for r in itertools.product(RULES, PEAKS, TRIALS, AVGS)}
CLASSES |= {(MAIN, k): classes_for(MAIN, k) for k in range(1, 5)}
# The handedness groups with the sizes the paper prints: scores of exactly 60 and -60 not mixed.
as_paper = lambda D: D.assign(g3=people.g3_paper.reindex(D.index))
# The same criteria on the authors' own amplitudes from the OSF table.
OSF_COL = {"n1mean": "Mean_Amplitude_N170", "p1mean": "Mean_Amplitude_P1", "p2p_extreme": "Peak_to_Peak_Amplitude_N170"}
D_osf = S.classes(people, lambda t, m, tr, a: osf[osf.Task == S.TASKS[t]].pivot(
    index="Subjects", columns="Channels", values=OSF_COL[m]))
LABEL = {"reproduced": "R", "partially_reproduced": "P", "not_reproduced": "N"}
RESULT = {}


def test(cid, D, k=0):
    return C.CRITERIA[cid](D, np.random.default_rng(S.seed_of(cid, k)))


def show(cid):
    """Apply the claim's criterion under the main reading, every other reading, five seeds, the
    paper's group sizes, and the authors' own amplitudes."""
    o, v, txt = test(cid, CLASSES[(MAIN, 0)])
    print(f"{cid}: {o}  (raw recordings, main reading, claims file's handedness rule)")
    if v:
        t = pd.DataFrame([(q, e, tol, m, abs(m - e) <= tol + 1e-9) for (q, e, tol), m in zip(C.EXPECTED[cid], v)],
                         columns=["quantity", "paper", "tolerance", "measured", "within"])
        print(t.round(2).to_string(index=False))
    print("  ", txt)
    r = {rd: test(cid, CLASSES[(rd, 0)]) for rd in itertools.product(RULES, PEAKS, TRIALS, AVGS)}
    print("16 readings of the open details:", dict(Counter(x[0] for x in r.values())))
    names = ("rejection", "peak", "trials", "emotional ERP")
    for i, n in enumerate(names):
        alt = tuple(x if j != i else [y for y in (RULES, PEAKS, TRIALS, AVGS)[i] if y != x][0] for j, x in enumerate(MAIN))
        print(f"   only {n} changed to {alt[i]}: {r[alt][0]}; {np.round(r[alt][1], 1).tolist() or r[alt][2]}")
    s = [test(cid, CLASSES[(MAIN, k)], k) for k in range(5)]
    print("five seeds (preprocessing and simulated p):", [x[0] for x in s])
    if v:
        a = np.array([x[1] for x in s])
        print("   range of each value:", "; ".join(f"{lo:.1f} to {hi:.1f}" for lo, hi in zip(a.min(0), a.max(0))))
    else:
        for x in s[1:]:
            print("  ", x[2])
    p = test(cid, as_paper(CLASSES[(MAIN, 0)]))
    print(f"with the paper's group sizes: {p[0]}; {np.round(p[1], 1).tolist() or ''} {p[2]}")
    pr = Counter(test(cid, as_paper(CLASSES[(rd, 0)]))[0] for rd in r)
    print("   16 readings with the paper's group sizes:", dict(pr))
    q = test(cid, D_osf), test(cid, as_paper(D_osf))
    print(f"authors' own amplitudes (OSF): {q[0][0]} by the claims file's rule, {q[1][0]} with the paper's group sizes"
          f"; {np.round(q[1][1], 1).tolist() or ''} {q[1][2]}")
    RESULT[cid] = dict(outcome=o, measured=v, text=txt, readings=Counter(x[0] for x in r.values()), seeds=[x[0] for x in s],
                       paper_groups=p, osf_file_rule=q[0][0], osf=q[1],
                       ranges=[(min(x[1][i] for x in s), max(x[1][i] for x in s)) for i in range(len(v))])
E
sleep 240; date -u; cat $TMPDIR/all.log
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
52:| Slot | Hue | Light | Dark |
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
[... 5 more lines not kept]
```

**Agent**

While the run continues, I'm building the notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/build.py <<'E'
import os,sys,yaml,nbformat as nbf,json
T=os.environ['TMPDIR']; dev='--dev' in sys.argv
cl=yaml.safe_load(open('claims/reinke-2026.yaml'))['claims']; ids=[c['id'] for c in cl]; by={c['id']:c for c in cl}
RES=json.load(open(T+'/results_md.json')) if os.path.exists(T+'/results_md.json') else {}
md=lambda s:nbf.v4.new_markdown_cell(s.strip('\n'))
def code(s,*tags):
    c=nbf.v4.new_code_cell(s.strip('\n')); 
    if tags: c.metadata['tags']=list(tags)
    return c
cells=[]
rows='\n'.join(f"| {i} | {'blocked: data missing' if i=='task-compliance' else 'tested'} |" for i in ids)
cells.append(md(f'''
# Reproducing Reinke and Ocklenburg's group (2026) from OpenNeuro ds007172

**Paper.** Reinke et al. (2026). Hemispheric segregation is evident in early perception, not just higher
cognition. *Frontiers in Psychology*, 1879495. [doi:10.3389/fpsyg.2026.1879495](https://doi.org/10.3389/fpsyg.2026.1879495).
The claims file was written from the version of record in PubMed Central (PMC13627375) and Supplements A and B.

**Dataset.** [OPENNEURO:ds007172](https://openneuro.org/datasets/ds007172/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds007172.v1.0.0. The paper cites no version. 1.0.0 is the only published snapshot.
The `id` (checksum) of every file read is summarized by a digest in the data check.

**What the dataset holds.** Raw EEG of 100 participants in the words, faces, emotional faces (`emotions`) and houses
tasks and at rest. It holds no preprocessed ERPs and no EHI scores.

**What comes from outside.** The paper says that it used "the already preprocessed ERP data published on the OSF" and
that the handedness data are there too. The authors' OSF project [osf.io/g74vq](https://osf.io/g74vq) is public. Its table
`01_Data/Final_DF.xlsx` (version 1, SHA-256 `299cf4fc...`) gives the EHI score, used in every claim on handedness groups,
and the authors' own amplitudes per electrode, used only for comparison. A link claim tests that its participants are
those of the dataset.

**How outcomes are decided.** From the raw recordings, preprocessed here. Every criterion is also applied to the authors'
amplitudes, which shows whether a difference comes from the preprocessing or from the later steps.

| Claim | Status |
|---|---|
{rows}
'''))
cells.append(md('''
## Method, and where each part comes from

The parameters are cited in the docstring of `segregation.py`, and the criteria are coded in `criteria.py`. In short:

- **Main reading.** Common average reference, 1 to 40 Hz, 50 Hz notch, epochs of -300 to 800 ms (paper, Data preparation).
  Ocular components are found from Fp1 and Fp2, and epochs are repaired or rejected by autoreject local with at most four
  interpolated channels (the study the paper refers to for its preprocessing, doi:10.1080/1357650X.2025.2591660, read in its
  accepted preprint, doi:10.31234/osf.io/mvpwj_v4, section 2.5). Peaks are the extreme samples of the two windows, all valid
  epochs enter, and all emotional faces are averaged together.
- **Assumption.** The cited study removed components "semiautomatically" and detected peaks "semi-automatically using custom
  Python scripts". The manual part of either is not described. Only the automatic part is run here. Every outcome on
  amplitudes rests on this.
- **Other readings.** All 16 combinations of rejection rule (as the pipeline runs it, or literally as the cited text words
  it), peak (extreme sample or local extremum), trials (all or non-target) and emotional ERP (pooled or by expression).
- **Handedness.** The claims file's rule puts EHI scores of exactly 60 and -60 in the mixed group. The paper's printed group
  sizes need them in the right and left groups. The file's rule decides the outcome. The paper's sizes are shown beside it,
  and a reader is asked.
- **Seeds.** The preprocessing has random parts (ICA start, cross-validation) shared by all claims. It uses the seed of the
  first claim that rests on it, `fig1-typical-most-common`. Each simulated p-value uses its own claim's seed. Both are
  repeated with 1000, 2000, 3000 and 4000 added.
'''))
cells.append(code('''
import hashlib
import itertools
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import criteria as C
import segregation as S

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)

started = time.time()
files = S.list_files()
participants = S.read_tsv(files, "participants.tsv").set_index("participant_id").sort_index()
subs = list(participants.index)
jobs = [(s, t) for s in subs for t in S.TASKS]
with ThreadPoolExecutor(12) as ex:
    events = dict(zip(jobs, ex.map(lambda a: S.read_events(files, *a), jobs)))
    channels = dict(zip(jobs, ex.map(lambda a: S.read_tsv(files, f"{a[0]}/eeg/{a[0]}_task-{a[1]}_channels.tsv"), jobs)))
osf = S.read_osf()
print(f"{len(files)} files in snapshot {S.TAG}; read tables of {len(subs)} participants in {time.time() - started:.0f} s")
'''))
cells.append(md('## Data check'))
cells.append(code('''
used = sorted(f for s, t in jobs for f in (f"{s}/eeg/{s}_task-{t}_eeg.eeg", f"{s}/eeg/{s}_task-{t}_events.tsv",
                                           f"{s}/eeg/{s}_task-{t}_channels.tsv")) + ["participants.tsv"]
print("Files read:", len(used), "; SHA-256 of their ids:", hashlib.sha256("".join(files[f]["id"] for f in used).encode()).hexdigest())
print("\\nSex and hand in participants.tsv:")
print(pd.crosstab(participants.sex, participants.hand).to_string())
n = pd.DataFrame({t: {s: len(events[(s, t)]) for s in subs} for t in S.TASKS})
print("\\nStimuli per recording (paper: 160):", {t: dict(Counter(n[t])) for t in n})
print("Target share (paper: 20%):", {t: round(float(np.mean([S.is_target(t, v) for s in subs for v in events[(s, t)].value])), 3) for t in S.TASKS})
ex_ = Counter(S.expression(v) for s in subs for v in events[(s, "emotions")].value)
print("Expressions per participant (paper: 80 happy, 40 angry, 40 fearful):", {k: v / len(subs) for k, v in ex_.items()})
soa = np.concatenate([np.diff(e["sample"]) / c.sampling_frequency[0] for (k, e), c in zip(events.items(), channels.values())])
print(f"Stimulus onset interval: median {np.median(soa):.2f} s, 1st to 99th percentile {np.percentile(soa, 1):.2f} to {np.percentile(soa, 99):.2f} s (README: 1 s and 0.5 to 0.7 s)")
print("Channels and rates:", Counter((len(c), float(c.sampling_frequency[0])) for c in channels.values()))
''','sanity'))
cells.append(code('''
o = osf.drop_duplicates("Subjects").set_index("Subjects")
people = pd.DataFrame({"sex": participants.sex, "hand": participants.hand}).join(o[["LQ", "EHI_group"]])
print("In the dataset but not in the authors' table:", list(people.index[people.LQ.isna()]))
print("Sex 'O' (diverse):", list(people.index[people.sex == "O"]))
people = people[people.LQ.notna() & (people.sex != "O")].copy()
people["g3"] = np.where(people.LQ > 60, "R", np.where(people.LQ < -60, "L", "M"))        # claims file, [H]
people["g3_paper"] = np.where(people.LQ >= 60, "R", np.where(people.LQ <= -60, "L", "M"))
people["g2"] = np.where(people.LQ > 0, "R", "L")
print(f"\\nSample: {len(people)} participants, {(people.sex == 'F').sum()} females and {(people.sex == 'M').sum()} males (paper: 98, 53 and 45)")
print("Two groups (paper: 54 right, 44 left):", people.g2.value_counts().to_dict())
''','sanity'))
cells.append(md('The table of the authors lacks one participant, sub-099, and one is of diverse gender, sub-100. Without them the sample has the paper\'s 98 participants, so sub-099 is taken as the one the paper excluded for bad data quality.'))
cells.append(code('''
edge = people[people.LQ.abs() == 60][["sex", "LQ", "g3", "g3_paper", "EHI_group"]]
print("Participants with an EHI score of exactly 60 or -60:")
print(edge.to_string())
six = lambda g: pd.crosstab(people.sex, people[g]).stack().to_dict()
print("\\nSizes, 60 and -60 counted as mixed:        ", six("g3"))
print("Sizes, 60 counted as right and -60 as left:", six("g3_paper"))
print("Paper: F 14 left, 21 mixed, 18 right; M 13 left, 10 mixed, 22 right")
print("Authors' own label EHI_group agrees with the second in", (people.g3_paper == people.EHI_group).sum(), "of", len(people))
''','finding-ehi-boundary'))
cells.append(code('''
print("Columns of participants.tsv:", ["participant_id", *participants.columns])
print("Values that are not n/a:", participants.notna().sum().to_dict())
print("Levels of hand:", participants.hand.value_counts().to_dict(), "(no EHI score, no mixed group)")
print("Files that name the EHI or handedness scores:", [f for f in files if "ehi" in f.lower() or "beh" in f.lower() or "phenotype" in f.lower()])
''','finding-no-ehi'))
cells.append(code('''
codes = Counter(v for e in events.values() for v in e.value)
print("Every stimulus code in the 300 event files, with its count:")
print(dict(sorted(codes.items())))
listed = {13, 14, 23, 24} | {h * 100 + s * 10 + k for h in (1, 2) for s in (1, 2) for k in (1, 2, 3, 4, 7, 8)}
print("Codes outside the README's list of stimuli:", sorted(set(codes) - listed))
print("Event columns:", list(events[("sub-001", "words")].columns))
''','finding-no-responses'))
cells.append(code('''
dup = pd.Series({f: v["id"] for f, v in files.items() if f.endswith(".eeg")})
print("Recordings with the same checksum:", [list(g.index) for _, g in dup.groupby(dup) if len(g) > 1])
''','finding-duplicate-recording'))
cells.append(code('''
c99 = channels[("sub-099", "words")]
print("sub-099:", len(c99), "channels at", c99.sampling_frequency[0], "Hz; the other 99 participants:",
      set((len(c), float(c.sampling_frequency[0])) for (s, t), c in channels.items() if s != "sub-099"))
print("Channels missing in sub-099:", sorted(set(channels[("sub-001", "words")].name) - set(c99.name)))
print("Electrode file for sub-099:", any("sub-099" in f and "electrodes" in f for f in files))
''','finding-sub-099'))
cells.append(code('''
print("sub-071, faces:", len(events[("sub-071", "faces")]), "of 160 stimuli; codes",
      dict(sorted(Counter(events[("sub-071", "faces")].value).items())))
raw_e = S.read_tsv(files, "sub-001/eeg/sub-001_task-words_events.tsv")
raw_e = raw_e[raw_e.value < 9999]
print("sub-001, words: rows", len(raw_e), ", distinct onsets", raw_e["sample"].nunique(), ", durations", raw_e.duration.value_counts().to_dict())
''','finding-events'))
cells.append(code('''
raw = S.load_raw(files, "sub-001", "words")
f, p = np.fft.rfftfreq(raw.n_times, 1 / raw.info["sfreq"]), (np.abs(np.fft.rfft(raw.get_data() * 1e6)) ** 2).mean(0)
band = lambda a, b: p[(f >= a) & (f < b)].mean()
print("sub-001, words, before any filter here. Mean power relative to 8 to 12 Hz:",
      {k: float(f"{band(*k) / band(8, 12):.2g}") for k in ((20, 30), (30, 38), (45, 49), (49, 51), (60, 100), (100, 250))})
print("channels.tsv cutoffs:", set(zip(channels[("sub-001", "words")].low_cutoff, channels[("sub-001", "words")].high_cutoff)))
print(f"Standard deviation per channel: {raw.get_data().std(1).min() * 1e6:.1f} to {raw.get_data().std(1).max() * 1e6:.1f} uV")
''','finding-already-filtered'))
cells.append(md('The deposited recordings hold almost no power above 40 Hz, so they were low-passed before deposit, as channels.tsv states. The filters of the paper are applied on top. The amplitudes are in microvolts, as stated.'))
if dev:
    cells.append(code('''
import pickle, os
amp, erps = pickle.load(open(os.environ["TMPDIR"] + "/res99.pkl", "rb"))
amp = amp[amp["sub"] != "sub-099"]
'''))
else:
    cells.append(code('''
t0 = time.time()
seeds = [S.seed_of("fig1-typical-most-common", k) for k in range(5)]
work = [(files, s, t, seeds) for s in people.index for t in S.TASKS]
with ProcessPoolExecutor(4) as ex:
    done = list(ex.map(S.process_job, work))
amp = pd.DataFrame([r for rows, _ in done for r in rows], columns=S.COLS)
erps = [e for _, e in done]
print(f"{len(work)} recordings, 5 seeds each, in {(time.time() - t0) / 60:.1f} min; recordings that failed:",
      int((amp.avg == "error").sum()))
'''))
cells.append(code('''
cnt = amp[amp.avg == "count"]
main_ = cnt[(cnt.seed == 0) & (cnt.trials == "all")].pivot_table(index=["sub", "task"], columns=["rule", "measure"], values="value")
for rule in ("pipeline", "literal"):
    e = main_[(rule, "epochs")].unstack()
    print(f"Valid epochs, rejection '{rule}': median {e.median().to_dict()}, minimum {e.min().to_dict()}")
    low = e[(e <= 100).any(axis=1)]
    print(f"   participants without more than 100 in every task: {len(low)} {list(low.index[:12])}")
nt = cnt[(cnt.seed == 0) & (cnt.trials == "nontarget") & (cnt.rule == "pipeline")].groupby("task").value.agg(["median", "min"])
print("Non-target epochs, 'pipeline':", nt.to_dict("index"))
ic = main_[("pipeline", "ics_removed")]
print("Components removed per recording:", dict(sorted(Counter(ic.astype(int)).items())))
inter = main_[("pipeline", "interpolated")] / (32 * main_[("pipeline", "epochs")])
print(f"Share of channel-epochs interpolated: median {100 * inter.median():.1f}%, maximum {100 * inter.max():.1f}%")
''','sanity'))
cells.append(md('@@EPOCHS@@'))
cells.append(code(open(T+'/evalcell.py').read()))
cells.append(md('''
## How the amplitudes compare with the authors'

The clock of the events is checked by the evoked responses. The comparison with the authors' table shows how closely the
preprocessing here comes to theirs, for the quantity every claim rests on, the side with the larger amplitude.'''))
cells.append(code('''
ours, rows = CLASSES[(MAIN, 0)], []
pairs = {"Wm": ("words", "n1mean"), "Fp": ("faces", "p2p_extreme"), "Ep": ("emotions", "p2p_extreme"), "Wp": ("words", "p2p_extreme"),
         "Fm": ("faces", "n1mean"), "Em": ("emotions", "n1mean"), "W1": ("words", "p1mean"), "F1": ("faces", "p1mean"), "E1": ("emotions", "p1mean")}
DIFF = {}
for key, (t, m) in pairs.items():
    a = wide[(0, "pipeline", t, m, "all", "pooled")].reindex(people.index)
    b = osf[osf.Task == S.TASKS[t]].pivot(index="Subjects", columns="Channels", values=OSF_COL[m]).reindex(people.index)
    da, db = [x[S.RIGHT].mean(axis=1) - x[S.LEFT].mean(axis=1) for x in (a, b)]
    DIFF[key] = (da, db)
    same = ours[key] == D_osf[key]
    rows.append((t, m, np.corrcoef(a[S.POST].values.ravel(), b[S.POST].values.ravel())[0, 1], np.corrcoef(da, db)[0, 1],
                 int(same.sum()), int((~same).sum()), db.abs().median(), db.abs()[~same].median(), (da - db).abs().median()))
print(pd.DataFrame(rows, columns=["task", "measure", "r amplitudes", "r right-left", "same side", "other side", "median |R-L| (uV)",
                                  "median |R-L| of those that change", "median change of R-L"]).round(2).to_string(index=False))
P_ours, P_osf = S.patterns(ours), S.patterns(D_osf)
print("\\nParticipants with the same pattern of three sides as in the authors' amplitudes:", int((P_ours == P_osf).sum()), "of", len(people))
flips = pd.DataFrame({k: [(CLASSES[(MAIN, k)][c] != ours[c]).sum() for c in ("Wm", "Fp", "Ep")] for k in range(1, 5)}, index=["words", "faces", "emotions"])
print("Participants whose side changes with the seed of the preprocessing, seeds 2 to 5 against 1:")
print(flips.to_string())
''','sanity'))
cells.append(md('@@COMPARE@@'))
cells.append(code('''
BLUE, ORANGE, INK, GREY = "#257de0", "#f47230", "#191919", "#666666"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GREY, "text.color": INK,
                     "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": GREY, "font.size": 9})
fig, ax = plt.subplots(1, 3, figsize=(11, 3), sharey=True)
for a, t in zip(ax, S.TASKS):
    G = np.mean([e[2] for e in erps if e is not None and e[1] == t and e[0] in people.index], axis=0)
    tm = 1000 * next(e[3] for e in erps if e is not None and e[1] == t)
    for ix, col, lab in ((slice(0, 3), BLUE, "left (O1, P3, P7)"), (slice(3, 6), ORANGE, "right (O2, P4, P8)")):
        y = G[ix].mean(0)
        a.plot(tm, y, color=col, lw=2, label=lab)
        w1, w2 = (tm >= 90) & (tm <= 130), (tm >= 130) & (tm <= 220)
        print(f"{t}, {lab}: baseline sd {y[tm < 0].std():.2f}, P1 {y[w1].max():.2f} uV at {tm[w1][y[w1].argmax()]:.0f} ms, "
              f"N1 {y[w2].min():.2f} uV at {tm[w2][y[w2].argmin()]:.0f} ms, range {y.min():.2f} to {y.max():.2f}")
    a.axvspan(90, 130, color="#eeeeee", lw=0), a.axvspan(130, 220, color="#f7f7f7", lw=0)
    a.set(title=t, xlabel="time from stimulus (ms)")
ax[0].set_ylabel("amplitude (uV)")
ax[0].legend(frameon=False, fontsize=8)
fig.suptitle("Grand average over 98 participants (bands: P1 and N1 windows)", y=1.04)
plt.show()
''','sanity'))
cells.append(md('@@ERP@@'))
cells.append(md('''
## Link: are the participants of the authors' table those of the dataset?

> @@LINK@@'''))
cells.append(code('''
have = people.index
sex_ok = (participants.sex.reindex(have) == o.Sex.reindex(have)).sum()
hand_ok = (participants.hand.reindex(have) == o.Handedness.reindex(have)).sum()
A = pd.concat([wide[(0, "pipeline", t, "n1mean", "all", "pooled")][S.POST].add_prefix(t) for t in S.TASKS], axis=1).reindex(have)
B = pd.concat([osf[osf.Task == S.TASKS[t]].pivot(index="Subjects", columns="Channels", values="Mean_Amplitude_N170")[S.POST].add_prefix(t)
               for t in S.TASKS], axis=1).reindex(have)
z = lambda x: (x - x.mean()) / x.std()
Rm = np.corrcoef(z(A).values, z(B).values)[:len(have), len(have):]
rank1 = Rm.argmax(1) == np.arange(len(have))
off = Rm[~np.eye(len(have), dtype=bool)]
print(f"ids of the table found in the dataset: {o.index.isin(participants.index).sum()} of {len(o)}")
print(f"same sex: {sex_ok} of {len(have)}; same self-reported hand: {hand_ok} of {len(have)}")
print(f"own row is the best match of the 18 mean amplitudes: {rank1.sum()} of {len(have)} ({100 * rank1.mean():.1f}%)")
print(f"correlation with the own row: median {np.median(np.diag(Rm)):.3f}, minimum {np.diag(Rm).min():.3f}; with other rows: median {np.median(off):.3f}")
print("not matched first:", [(have[i], have[Rm[i].argmax()], round(Rm[i, i], 2), round(Rm[i].max(), 2)) for i in np.where(~rank1)[0]])
LINK = "reproduced" if sex_ok == hand_ok == len(have) and rank1.mean() >= 0.95 else "partially_reproduced" if rank1.mean() >= 0.8 else "not_reproduced"
print("link-osf-participants:", LINK)
''','claim:link-osf-participants'))
cells.append(md(RES.get('link-osf-participants','@@R:link@@')))
cells.append(md('''
## Overview figure

Shares of typical lateralization per group (Figure 1) and of the eight patterns (Figure 2), from the raw recordings and as
the paper prints them. The paper's values come from the authors' amplitudes, which give its counts exactly.'''))
cells.append(code('''
D0, Dp = as_paper(CLASSES[(MAIN, 0)]), as_paper(D_osf)
fig, ax = plt.subplots(1, 4, figsize=(13, 3.6), gridspec_kw={"width_ratios": [1, 1, 1, 1.5]})
names = [a + b for a, b in S.SIX]
for a, t in zip(ax, ("emotions", "faces", "words")):
    v, w = [[100 * S.typical(D)[t][S.six_label(D) == g].mean() for g in names] for D in (D0, Dp)]
    a.scatter(w, range(6), s=60, color=ORANGE, label="paper", zorder=2)
    a.scatter(v, range(6), s=60, color=BLUE, label="this attempt", zorder=3, edgecolor="white")
    a.axvline(50, color=GREY, lw=0.8)
    a.set(yticks=range(6), yticklabels=names if t == "emotions" else [], xlim=(0, 100), title=t, xlabel="typical (%)")
    a.invert_yaxis()
    print(t, "typical % (attempt / paper):", ", ".join(f"{g} {x:.1f}/{y:.1f}" for g, x, y in zip(names, v, w)))
v, w = C.shares8(D0), C.shares8(Dp)
ax[3].barh(np.arange(8) - 0.2, v, 0.36, color=BLUE, label="this attempt")
ax[3].barh(np.arange(8) + 0.2, w, 0.36, color=ORANGE, label="paper")
ax[3].set(yticks=range(8), yticklabels=[k if "TFS" in k else k + " reversed" for k in v.index], xlabel="participants (%)", title="patterns")
ax[3].invert_yaxis()
ax[3].legend(frameon=False)
print("patterns % (attempt / paper):", ", ".join(f"{k} {v[k]:.1f}/{w[k]:.1f}" for k in v.index))
fig.tight_layout()
plt.show()
''','sanity'))
cells.append(md('''
## The claims

Each cell applies the claim's criterion as the claims file words it, then repeats it under the other readings, under five
seeds, with the paper's group sizes, and on the authors' amplitudes.'''))
for i in ids:
    if i in('task-compliance','link-osf-participants'): continue
    c=by[i]
    cells.append(md(f"### {i}\n\n> {c['statement']}\n\n{c['source']}. Criterion: see `criteria.py` and claims/reinke-2026.yaml."))
    cells.append(code(f'show("{i}")',f'claim:{i}'))
    cells.append(md(RES.get(i,f'@@R:{i}@@')))
cells.append(md('## Summary\n\n@@SUMMARY@@'))
cells.append(code('''
tab = pd.DataFrame([(c, r["outcome"], dict(r["readings"]), "".join(LABEL[x] for x in r["seeds"]), r["paper_groups"][0], r["osf"][0])
                    for c, r in RESULT.items()], columns=["claim", "outcome", "16 readings", "seeds", "paper's groups", "authors' amplitudes"])
print(tab.to_string(index=False))
for col in ("outcome", "paper's groups", "authors' amplitudes"):
    print(col, dict(Counter(tab[col])))
print(f"runtime {(time.time() - started) / 60:.1f} min")
''','summary'))
ps=json.load(open(T+'/parts.json')) if os.path.exists(T+'/parts.json') else {}
nb=nbf.v4.new_notebook(cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}})
for k,c in enumerate(nb.cells):
    c['id']=f'c{k:03d}'
    if c.cell_type=='markdown':
        for a,b in ps.items(): c.source=c.source.replace(f'@@{a}@@',b)
nbf.write(nb,(T+'/dev.ipynb') if dev else 'entries/reinke-2026/reproduce_reinke_2026.ipynb')
left=[c.source[:60] for c in nb.cells if '@@' in c.source]; print(len(nb.cells),'unfilled',len(left))
E
$TMPDIR/v/bin/python $TMPDIR/build.py --dev; date -u; cat $TMPDIR/all.log; ps aux | grep -c "[r]unall.py 99"
```

```
Exit code 1
200 unfilled 62
Wed Dec 30 13:26:54 UTC 2026
0
```

**Agent calls Bash**

```bash
cat > $TMPDIR/runc.py <<'E'
import sys,os,pickle,time; sys.path.insert(0,'entries/reinke-2026')
import segregation as S, pandas as pd
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    files=S.list_files(); c=int(sys.argv[1]); subs=[f'sub-{i:03d}' for i in range(1,99)][c::3]; seeds=[S.seed_of('fig1-typical-most-common',k) for k in range(5)]
    t=time.time()
    with ProcessPoolExecutor(4) as ex: R=list(ex.map(S.process_job,[(files,s,k,seeds) for s in subs for k in S.TASKS]))
    d=pd.DataFrame([r for a,_ in R for r in a],columns=S.COLS); print(c,round(time.time()-t),len(R),d[d.avg=='error'].values.tolist(),flush=True)
    pickle.dump((d,[e for _,e in R]),open(os.environ['TMPDIR']+f'/part{c}.pkl','wb'))
E
for c in 0 1 2; do $TMPDIR/v/bin/python $TMPDIR/runc.py $c; done
$TMPDIR/v/bin/python -c "
import pickle,os,pandas as pd
T=os.environ['TMPDIR']; r=[pickle.load(open(T+f'/part{c}.pkl','rb')) for c in range(3)]
pickle.dump((pd.concat([x[0] for x in r]),sum([x[1] for x in r],[])),open(T+'/res99.pkl','wb'))"; date -u
```

**Agent calls Bash**

```bash
uv pip install -q --python $TMPDIR/v/bin/python nbconvert ipykernel; cd entries/reinke-2026 && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. $TMPDIR/v/bin/python - <<'E'
import json,os,re,io,contextlib,traceback,time
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T=os.environ['TMPDIR']; nb=json.load(open(T+'/dev.ipynb')); g={'__name__':'dev'}; out={}
t=time.time()
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=''.join(c['source']); s=s.replace('plt.show()',f'plt.savefig("{T}/fig{i}.png",dpi=80,bbox_inches="tight")')
    b=io.StringIO()
    try:
        with contextlib.redirect_stdout(b): exec(s,g)
    except Exception: b.write(traceback.format_exc()); 
    out[(c['metadata'].get('tags') or [str(i)])[0]+(f'#{i}' if not c['metadata'].get('tags') or 'claim' not in c['metadata']['tags'][0] else '')]=b.getvalue()
print('sec',time.time()-t); json.dump(out,open(T+'/out.json','w'))
import pickle; pickle.dump(g.get('RESULT'),open(T+'/result.pkl','wb'))
for k,v in out.items():
    if not k.startswith('claim:') or 'link' in k: print('=====',k); print(v[:3500])
E
cd ../..; date -u
```

```
0 502 99 []
1 539 99 []
2 531 96 []
Wed Dec 30 13:53:18 UTC 2026
```

```
sec 31.601348161697388
===== 2#2
3812 files in snapshot 1.0.0; read tables of 100 participants in 18 s

===== sanity#4
Files read: 901 ; SHA-256 of their ids: fb07e2db9a8fe30cbfd5f0a1a1d8289899389037ba62f33b2f6c665557314d9e

Sex and hand in participants.tsv:
hand   L   R
sex         
F     26  27
M     22  24
O      0   1

Stimuli per recording (paper: 160): {'words': {160: 100}, 'faces': {160: 99, 144: 1}, 'emotions': {160: 100}}
Target share (paper: 20%): {'words': 0.2, 'faces': 0.2, 'emotions': 0.35}
Expressions per participant (paper: 80 happy, 40 angry, 40 fearful): {'happy': 80.0, 'fearful': 40.0, 'angry': 40.0}
Stimulus onset interval: median 1.60 s, 1st to 99th percentile 1.50 to 1.74 s (README: 1 s and 0.5 to 0.7 s)
Channels and rates: Counter({(32, 500.0): 297, (29, 1000.0): 3})

[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/chk.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/reinke-2026')
import segregation as S, numpy as np, pandas as pd, mne
from concurrent.futures import ProcessPoolExecutor
def f(a):
    files,s=a; raw=S.load_raw(files,s,'emotions'); ev=S.read_events(files,s,'emotions'); raw.filter(.5,30); raw.set_eeg_reference('average')
    E=np.c_[ev['sample'],0*ev['sample'],ev['value']%100].astype(int)
    ep=mne.Epochs(raw,E,tmin=-.2,tmax=.8,baseline=(None,0),preload=True,reject=dict(eeg=150e-6),picks=['Pz','CP1','CP2'])
    d=ep.get_data().mean(1)[:,(ep.times>.35)&(ep.times<.65)].mean(1)*1e6
    return pd.Series(d).groupby(ep.events[:,2]).mean().rename(s)
if __name__=='__main__':
    files=S.list_files()
    with ProcessPoolExecutor(4) as ex: R=pd.concat(ex.map(f,[(files,f'sub-{i:03d}') for i in range(1,80,2)]),axis=1).T
    print(len(R)); print(pd.DataFrame({'mean':R.mean(),'se':R.std()/len(R)**.5}).round(2).T)
    male=R[[11,12,14]].mean(1); fem=R[[21,22,24]].mean(1)
    for c in (13,23): print(c,'closer to female codes in',((R[c]-fem).abs()<(R[c]-male).abs()).sum(),'minus male',(R[c]-male).mean().round(2),'t',((R[c]-male).mean()/((R[c]-male).std()/len(R)**.5)).round(1),'; minus female',(R[c]-fem).mean().round(2),'t',((R[c]-fem).mean()/((R[c]-fem).std()/len(R)**.5)).round(1))
E
cat > $TMPDIR/chk2.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/reinke-2026')
import segregation as S, numpy as np, pandas as pd
T=os.environ['TMPDIR']; amp,_=pickle.load(open(T+'/res99.pkl','rb')); o=pickle.load(open(T+'/osf.pkl','rb'))['Final_DF']
x=amp[(amp.seed==0)&(amp.rule=='pipeline')&(amp.trials=='all')&(amp.avg=='pooled')]
def vec(df,idx,col,val): return df.pivot_table(index=idx,columns=col,values=val)
A=x[x.measure!='p2p_local'].assign(k=x.measure+x.channel).pivot(index=['sub','task'],columns='k',values='value')
oo=o[o.Task.isin(S.TASKS.values())&o.Channels.isin(S.POST)].assign(task=o.Task.str.lower())
B=pd.concat([oo.assign(k=m+oo.Channels).set_index(['Subjects','task','k'])[c] for m,c in {'n1mean':'Mean_Amplitude_N170','p1mean':'Mean_Amplitude_P1','p2p_extreme':'Peak_to_Peak_Amplitude_N170'}.items()]).unstack()
B=B[A.columns]
err=(A-B.reindex(A.index)).abs().mean(axis=1).sort_values(ascending=False); print(err.head(14).round(2)); print('median',err.median())
for (s,t) in err.index[:10]:
    d=(B-A.loc[(s,t)]).abs().mean(axis=1).sort_values(); print(s,t,'own',round(err[(s,t)],2),'best',[(i,round(v,2)) for i,v in d.head(2).items()])
print('identical rows in OSF', B[B.round(6).duplicated(keep=False)].index.tolist())
E
$TMPDIR/v/bin/python $TMPDIR/chk2.py & $TMPDIR/v/bin/python $TMPDIR/chk.py; wait
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/chk2.py", line 6, in <module>
    A=x[x.measure!='p2p_local'].assign(k=x.measure+x.channel).pivot(index=['sub','task'],columns='k',values='value')
      ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/frame.py", line 6379, in assign
    data[key] = com.apply_if_callable(value, data)
    ~~~~^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/frame.py", line 4659, in __setitem__
    self._set_item(key, value)
    ~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/frame.py", line 4895, in _set_item
    value, refs = self._sanitize_column(value)
                  ~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/frame.py", line 6403, in _sanitize_column
    return _reindex_for_setitem(value, self.index)
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/frame.py", line 20421, in _reindex_for_setitem
    raise err
  File "/tmp/claude-1001/v/lib/python3.13/site-packages/pandas/core/frame.py", line 20416, in _reindex_for_setitem
    reindexed_value = value.reindex(index)._values
                      ~~~~~~~~~~~~~^^^^^^^
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i "s/^x=amp.*/&.reset_index(drop=True)/" $TMPDIR/chk2.py; $TMPDIR/v/bin/python $TMPDIR/chk2.py
```

```
sub      task    
sub-015  words       3.92
sub-060  emotions    2.59
sub-040  faces       2.22
sub-007  emotions    2.14
sub-003  emotions    1.96
         faces       1.67
sub-047  faces       1.63
sub-017  faces       1.50
sub-091  emotions    1.37
sub-096  emotions    1.19
sub-017  emotions    1.15
sub-096  faces       1.04
sub-064  emotions    0.99
sub-091  words       0.94
dtype: float64
median 0.3378766621820958
sub-015 words own 3.92 best [(('sub-057', 'words'), 1.01), (('sub-070', 'words'), 1.05)]
sub-060 emotions own 2.59 best [(('sub-060', 'faces'), 0.71), (('sub-078', 'words'), 1.14)]
sub-040 faces own 2.22 best [(('sub-084', 'emotions'), 0.92), (('sub-084', 'faces'), 0.94)]
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/chk2.py <<'E'
print('-----')
c=amp[(amp.seed==0)&(amp.rule=='pipeline')&(amp.avg=='count')]
for s,t in [('sub-015','words'),('sub-060','emotions')]:
    print(s,t,c[(c['sub']==s)&(c.task==t)&(c.trials=='all')].set_index('measure').value.to_dict())
    print(pd.DataFrame({'raw':A.loc[(s,t)],'osf':B.loc[(s,t)]}).round(1).T.to_string())
    print('seeds n1mean', x is not None and amp[(amp['sub']==s)&(amp.task==t)&(amp.measure=='n1mean')&(amp.trials=='all')&(amp.avg=='pooled')&(amp.channel=='O1')][['seed','rule','value']].round(1).values.tolist())
import requests
files=S.list_files()
for s,t in [('sub-015','words'),('sub-060','emotions')]:
    raw=S.load_raw(files,s,t); e=S.read_events(files,s,t); raw.filter(1,40); raw.set_eeg_reference('average')
    print(s,'dur',raw.times[-1],'gaps',np.sort(np.diff(e['sample']))[[0,1,-2,-1]])
    import mne
    ep=mne.Epochs(raw,np.c_[e['sample'],0*e['sample'],e['value']].astype(int),tmin=-.3,tmax=.8,baseline=(None,0),preload=True); d=ep.get_data(picks=['O1','O2']).mean(1)*1e6
    n=len(d)//4
    for i in range(4):
        m=d[i*n:(i+1)*n]; m=np.median(m,axis=0); tm=ep.times; w=(tm>0)&(tm<.35); print('  quarter',i,'max',m[w].max().round(1),'at',tm[w][m[w].argmax()].round(3),'min',m[w].min().round(1),'at',tm[w][m[w].argmin()].round(3))
E
$TMPDIR/v/bin/python $TMPDIR/chk2.py | sed -n '/-----/,$p'
```

```
-----
sub-015 words {'epochs': 153.0, 'presented': 160.0, 'ics_removed': 3.0, 'interpolated': 348.0}
k    n1meanO1  n1meanO2  n1meanP3  n1meanP4  n1meanP7  n1meanP8  p1meanO1  p1meanO2  p1meanP3  p1meanP4  p1meanP7  p1meanP8  p2p_extremeO1  p2p_extremeO2  p2p_extremeP3  p2p_extremeP4  p2p_extremeP7  p2p_extremeP8
raw      -0.2       1.1       0.1       1.6      -2.5       1.4      -1.5      -3.0       0.2      -0.4       0.7       1.3           -0.7           -0.5           -1.3           -0.1           -7.5           -3.1
osf      -5.1      -2.7      -1.0       0.2      -5.3      -1.3       0.2      -0.9       0.9       0.4       2.3       2.4          -15.5           -8.2           -5.0           -3.2          -17.8           -9.2
seeds n1mean [[0, 'pipeline', -0.2], [0, 'literal', -0.4], [1, 'pipeline', 0.3], [2, 'pipeline', -0.3], [3, 'pipeline', 0.1], [4, 'pipeline', -0.1]]
sub-060 emotions {'epochs': 149.0, 'presented': 160.0, 'ics_removed': 2.0, 'interpolated': 149.0}
k    n1meanO1  n1meanO2  n1meanP3  n1meanP4  n1meanP7  n1meanP8  p1meanO1  p1meanO2  p1meanP3  p1meanP4  p1meanP7  p1meanP8  p2p_extremeO1  p2p_extremeO2  p2p_extremeP3  p2p_extremeP4  p2p_extremeP7  p2p_extremeP8
raw       7.6       6.4       3.3       2.1       2.5       2.2       2.1       3.6       0.4       1.6       1.9       3.2           -1.2           -4.4            0.0           -1.9           -2.2           -4.6
osf       0.2      -1.3       0.1      -0.2      -1.5      -1.1      -0.4       0.8      -0.6       0.9       0.6       2.1           -0.9           -5.3           -1.9           -2.5           -4.7           -7.5
seeds n1mean [[0, 'pipeline', 7.6], [0, 'literal', 7.5], [1, 'pipeline', 7.2], [2, 'pipeline', 7.3], [3, 'pipeline', 7.5], [4, 'pipeline', 7.6]]
sub-015 dur 311.798 gaps [ 751  751  851 1609]
  quarter 0 max 5.0 at 0.13 min -10.0 at 0.162
  quarter 1 max 2.8 at 0.134 min -7.1 at 0.166
  quarter 2 max 5.8 at 0.13 min -7.2 at 0.162
  quarter 3 max 5.2 at 0.128 min -7.
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ed2.py <<'E'
import re,os,yaml
p='entries/reinke-2026/segregation.py'; s=open(p).read()
a=s.index('def is_target('); b=s.index('def expression(')
s=s[:a]+'''README_SEX = {1: "male", 2: "female"}  # tens digit of the face codes, README, Trigger description


def is_target(task, v):
    """Animal names (codes x3) and female faces. In the emotions task the README's labels of the
    open-mouth happy faces are swapped (113 and 213 are female, 123 and 223 male): with them 35% of the
    faces would be female, not the paper's 20%, and the target response follows the swapped labels
    (notebook, finding-swapped-codes)."""
    if task == "words":
        return v % 10 == 3
    if task == "emotions":
        return v % 100 in (13, 21, 22, 24)
    return (v // 10) % 10 == 2


'''+s[b:]
s=s.replace('''def process_job(a):''','''def target_response(a):
    """Mean of Pz, CP1 and CP2 at 350 to 650 ms (where a target evokes a P3) per emotions code, with
    the hand digit dropped. A check of the code labels only; no claim uses it."""
    files, sub = a
    raw, ev = load_raw(files, sub, "emotions"), read_events(files, sub, "emotions")
    raw.filter(0.5, 30)
    raw.set_eeg_reference("average")
    E = np.c_[ev["sample"], 0 * ev["sample"], ev["value"] % 100].astype(int)
    ep = mne.Epochs(raw, E, tmin=-0.2, tmax=0.8, baseline=(None, 0), preload=True,
                    reject=dict(eeg=150e-6), picks=["Pz", "CP1", "CP2"])
    d = ep.get_data()[:, :, (ep.times > 0.35) & (ep.times < 0.65)].mean((1, 2)) * 1e6
    return pd.Series(d).groupby(ep.events[:, 2]).mean().rename(sub)


def process_job(a):''')
open(p,'w').write(s)
p=os.environ['TMPDIR']+'/build.py'; s=open(p).read()
s=s.replace("# Reproducing Reinke and Ocklenburg's group (2026) from OpenNeuro ds007172","# Reproducing Reinke et al. (2026) from OpenNeuro ds007172")
s=s.replace("cells.append(code('''\ndup = pd","""cells.append(code('''
readme = S._get(files["README"]["url"]).decode("utf-8", "replace")
print("README:", [" ".join(x.split()) for x in readme.splitlines() if "mouth open" in x])
sex_ = lambda v: S.README_SEX[(v // 10) % 10]
ev_ = pd.concat([events[(s, "emotions")] for s in subs]).value
print("Female faces by the README's codes:", round(100 * np.mean([sex_(v) == "female" for v in ev_]), 1), "% (paper: 20%)")
with ProcessPoolExecutor(4) as ex:
    P3 = pd.concat(ex.map(S.target_response, [(files, s) for s in people.index[::3]]), axis=1).T
lab = {c: f"{c} {S.README_SEX[c // 10]} {S.expression(c)}" for c in P3}
print(f"Target response (Pz, CP1, CP2, 350 to 650 ms), {len(P3)} participants, by the README's label:")
print(pd.DataFrame({"mean uV": P3.mean(), "s.e.": P3.std() / np.sqrt(len(P3))}).rename(lab).round(2).to_string())
''','finding-swapped-codes'))
cells.append(code('''
dup = pd""",1)
s=s.replace('''print("\\\\nParticipants with the same pattern''','''big = pd.concat({k: (wide[(0, "pipeline", *pairs[k], "all", "pooled")].reindex(people.index)[S.POST] - osf[osf.Task == S.TASKS[pairs[k][0]]].pivot(
    index="Subjects", columns="Channels", values=OSF_COL[pairs[k][1]]).reindex(people.index)[S.POST]).abs().mean(axis=1) for k in ("Wm", "Fp", "Ep")})
print("\\\\nLargest mean absolute differences per recording (uV):", {f"{s} {pairs[k][0]}": round(v, 1) for (k, s), v in big.nlargest(4).items()}, "; median", round(big.median(), 2))
print("\\\\nParticipants with the same pattern''')
open(p,'w').write(s)
# claims file: link claim and depends_on
f='claims/reinke-2026.yaml'; t=open(f).read()
need=[c['id'] for c in yaml.safe_load(t)['claims'] if c['id'] not in ('task-compliance','fig1-typical-most-common','fig2-tfs-most-common','fig2-pattern-distribution','fig2-crowding-common','fig2-rtfs-not-rarest','fig2-two-reversals-not-rarer','disc-language-faces-same-hemisphere','disc-faces-emotional-faces-same-hemisphere','disc-emotional-faces-left','fig5-sex-no-difference','fig5-shares-by-sex','table3-females-pattern-difference','table3-males-pattern-difference','supa-p1-pattern-distribution','supb-p2p-pattern-distribution','supb-mean-pattern-distribution')]
head,rest=t.split('\nclaims:\n'); body,checks=rest.split('\nchecks:\n')
parts=re.split(r'(?m)^(?=- id: )',body)
o=[]
for q in parts:
    if not q.strip(): continue
    i=q.split('\n')[0][6:].strip(); q=q.rstrip('\n')
    if i in need: q+='\n  depends_on:\n  - link-osf-participants'
    o.append(q)
o.append('''- id: link-osf-participants
  kind: link
  statement: The participants of ds007172 are the participants of the authors' table on the OSF
    (osf.io/g74vq, 01_Data/Final_DF.xlsx), which supplies the EHI scores that the dataset lacks.
  source: Methods, Dataset
  quote: The preprocessed data, as well as the data on handedness can be found in the OSF
  criterion: Added by the author (protocol, Author, step 1.4). Participants are matched by their
    identifier (sub-001 and so on), which both sources use. Reproduced when all 98 analysed participants
    agree on sex and self-reported hand, and for at least 95% of them the row of the table with their own
    identifier is the best match, by correlation over the 98 rows, of the 18 mean amplitudes at 130 to
    220 ms (six electrodes by three tasks, each standardized over participants) measured from the raw
    recordings. Partially reproduced when the best match is the own row for at least 80%.''')
open(f,'w').write(head+'\nclaims:\n'+'\n'.join(o)+'\nchecks:\n'+checks)
E
cp claims/reinke-2026.yaml $TMPDIR/claims.bak; python3 $TMPDIR/ed2.py; git diff --stat; python3 - <<'E'
import yaml,os
a=yaml.safe_load(open(os.environ['TMPDIR']+'/claims.bak')); b=yaml.safe_load(open('claims/reinke-2026.yaml'))
B={c['id']:c for c in b['claims']}
print(all({k:v for k,v in B[c['id']].items() if k!='depends_on'}==c for c in a['claims']), len(B), sum('depends_on' in c for c in B.values()), a['checks']==b['checks'])
E
cd entries/reinke-2026
cat > entry.yaml <<'E'
schema_version: 1
name: reinke-2026
type: reproduction
title: Hemispheric segregation in early ERPs (Reinke et al. 2026)
description: Tests the findings of Reinke et al. (2026) on the lateralization of the N1/N170 and the P1
  for words, faces and emotional faces, and on patterns of hemispheric segregation by sex and
  handedness, from the raw EEG of OpenNeuro ds007172. The handedness scores come from the authors' OSF
  project, whose amplitudes are used for comparison.
license: Apache-2.0
notebooks:
- path: reproduce_reinke_2026.ipynb
  title: Reproducing Reinke et al. (2026) from OpenNeuro ds007172
  runtime_minutes: 30
helpers:
- segregation.py
- criteria.py
related:
- id: openneuro:ds007172/1.0.0
  relation: uses_data
- id: doi:10.3389/fpsyg.2026.1879495
  relation: reproduces
E
printf 'autoreject\nmatplotlib\nmne\nnumpy\nopenpyxl\npandas\npython-picard\nrequests\nscikit-learn\nscipy\n' > requirements.in
echo "# draft" > README.md; cd ../..
$TMPDIR/v/bin/python $TMPDIR/build.py; python tools/entry.py lock entries/reinke-2026 2>&1 | tail -4; python tools/entry.py check entries/reinke-2026; date -u
```

```
claims/reinke-2026.yaml | 92 +++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 92 insertions(+)
True 58 40 True
201 unfilled 62
wrote reinke-2026/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
Wed Dec 30 13:55:35 UTC 2026
```

**Agent**

Only `depends_on` lines and the link claim were added to the claims file. Now the first full run in the locked environment, about 27 minutes on all CPUs.

**Agent calls Bash**

```bash
python tools/entry.py run entries/reinke-2026 > $TMPDIR/run1.log 2>&1; tail -5 $TMPDIR/run1.log; date -u; ls executed/reinke-2026; cat > $TMPDIR/dump.py <<'E'
import json,sys,os,glob
n=json.load(open([f for f in glob.glob('executed/reinke-2026/*.ipynb')][0])); O={}
for c in n['cells']:
    if c['cell_type']=='code':
        O[(c['metadata'].get('tags') or ['x'])[0]+'|'+c['id']]=''.join(''.join(o.get('text',[])) if o['output_type']=='stream' else ('ERR '+o.get('evalue','')) if o['output_type']=='error' else '' for o in c['outputs'])
json.dump(O,open(os.environ['TMPDIR']+'/exec.json','w'))
for k,v in O.items():
    if not k.startswith('claim:') or 'link' in k: print('==',k,'\n'+v)
E
python3 $TMPDIR/dump.py | head -c 24000
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
O=json.load(open(os.environ['TMPDIR']+'/exec.json')); L=[(k,v) for k,v in O.items() if k.startswith('claim:') and 'link' not in k]
s='\n'.join(v for k,v in L[:28]); print(len(s)); print(s[:29500])
E
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
O=json.load(open(os.environ['TMPDIR']+'/exec.json')); L=[(k,v) for k,v in O.items() if k.startswith('claim:') and 'link' not in k]
s='\n'.join(v for k,v in L); i=s.find('\n'.join(v for k,v in L[:28])[29400:29500]); print(s[i:i+29500])
E
```

```
Exit code 143
Command timed out after 1h 0m 0s
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-1001/exec.json'
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: '/tmp/claude-1001/exec.json'
```

**Agent calls Bash**

```bash
date -u; ps aux | grep -E "ipykernel|nbconvert" | grep -v grep | wc -l; tail -3 $TMPDIR/run1.log
cat > $TMPDIR/kt.py <<'E'
import nbformat as nbf,sys,time,os
from nbconvert.preprocessors import ExecutePreprocessor
mode=sys.argv[1]
pre="import os\nfor v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v]='1'\n" if 'env' in mode else ''
ctx=", mp_context=multiprocessing.get_context('spawn')" if 'spawn' in mode else ''
src=pre+f'''import time,multiprocessing
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import criteria as C, segregation as S
files=S.list_files(); seeds=[1,2,3,4,5]
with ThreadPoolExecutor(12) as ex: list(ex.map(lambda s:S.read_events(files,s,'words'),['sub-001']*12))
S.load_raw(files,'sub-001','words').get_data().std()
t=time.time()
with ProcessPoolExecutor(4{ctx}) as ex: d=list(ex.map(S.process_job,[(files,s,'words',seeds) for s in ('sub-001','sub-002','sub-003','sub-004','sub-005','sub-006','sub-007','sub-008')]))
print({mode!r},round(time.time()-t),'s for 8 recordings',[r[0][0] for r in d if r[1] is None])'''
nb=nbf.v4.new_notebook(cells=[nbf.v4.new_code_cell(src)])
try:
    ExecutePreprocessor(timeout=150,kernel_name='python3').preprocess(nb,{'metadata':{'path':'entries/reinke-2026'}}); print(nb.cells[0].outputs[-1].get('text'))
except Exception as e: print(mode,'FAILED',type(e).__name__)
E
for m in fork env+spawn; do PYTHONDONTWRITEBYTECODE=1 $TMPDIR/v/bin/python $TMPDIR/kt.py $m; done
```

```
Wed Dec 30 14:55:54 UTC 2026
0
Installed kernelspec registry-reinke-2026 in executed/reinke-2026/.venv/share/jupyter/kernels/registry-reinke-2026
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
fork 106 s for 8 recordings []

[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
env+spawn 50 s for 8 recordings []
```

**Agent**

The cause was BLAS oversubscription, which halved the speed. I'm setting the thread limits before numpy loads and starting workers with `spawn`, then rerunning. That should take about 30 minutes.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/build.py'; s=open(p).read()
s=s.replace("cells.append(code('''\nimport hashlib\nimport itertools","cells.append(code('''\nimport os\n\nfor v in (\"OMP_NUM_THREADS\", \"OPENBLAS_NUM_THREADS\", \"MKL_NUM_THREADS\"):  # one thread each, set before numpy loads\n    os.environ[v] = \"1\"\n\nimport hashlib\nimport itertools")
s=s.replace("from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor","from concurrent.futures import ThreadPoolExecutor")
s=s.replace('''with ProcessPoolExecutor(4) as ex:
    P3 = pd.concat(ex.map(S.target_response, [(files, s) for s in people.index[::3]]), axis=1).T''','''P3 = pd.concat(S.pmap(S.target_response, [(files, s) for s in people.index[::3]]), axis=1).T''')
s=s.replace('''with ProcessPoolExecutor(4) as ex:
    done = list(ex.map(S.process_job, work))''','''done = S.pmap(S.process_job, work)''')
open(p,'w').write(s)
p='entries/reinke-2026/segregation.py'; s=open(p).read()
s=s.replace('''def process_job(a):''','''def pmap(fn, items, workers=4):
    """fn over items in worker processes started afresh, each with single-threaded linear algebra."""
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as ex:
        return list(ex.map(fn, items))


def process_job(a):''').replace("import json\nimport time\nimport zlib\n","import multiprocessing\nimport time\nimport zlib\nfrom concurrent.futures import ProcessPoolExecutor\n")
open(p,'w').write(s)
E
$TMPDIR/v/bin/python $TMPDIR/build.py; grep -c ProcessPool entries/reinke-2026/*.ipynb; python tools/entry.py check entries/reinke-2026 && timeout 3300 python tools/entry.py run entries/reinke-2026 > $TMPDIR/run1.log 2>&1; tail -4 $TMPDIR/run1.log; date -u; ls executed/reinke-2026
```

```
201 unfilled 62
0
0 error(s)
Installed kernelspec registry-reinke-2026 in executed/reinke-2026/.venv/share/jupyter/kernels/registry-reinke-2026
pass  reproduce_reinke_2026.ipynb  (1678 s)
Wed Dec 30 15:27:06 UTC 2026
reproduce_reinke_2026.ipynb
result.json
```

**Agent**

It passed in 28 minutes. Now I'm reading the outputs.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py 2>/dev/null | head -c 26000 || true; [ -f $TMPDIR/dump.py ] || echo nodump
```

```
nodump
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,os,glob
n=json.load(open('executed/reinke-2026/reproduce_reinke_2026.ipynb')); O={}
for c in n['cells']:
    if c['cell_type']=='code':
        O[(c['metadata'].get('tags') or ['x'])[0]+'|'+c['id']]=''.join(''.join(o.get('text',[])) if o['output_type']=='stream' else ('ERR '+o.get('evalue','')) if o['output_type']=='error' else '' for o in c['outputs'])
json.dump(O,open(os.environ['TMPDIR']+'/exec.json','w'))
E
python3 $TMPDIR/dump.py; cat > $TMPDIR/p.py <<'E'
import json,os,sys
O=json.load(open(os.environ['TMPDIR']+'/exec.json')); L=[(k,v) for k,v in O.items() if k.startswith('claim:') and 'link' not in k]
if sys.argv[1]=='o':
    for k,v in O.items():
        if (not k.startswith('claim:') or 'link' in k) and not any(x in k for x in ('ehi','no-resp','099','events|','filtered')): print('==',k,'\n'+v)
else:
    a,b=map(int,sys.argv[1:3])
    for k,v in L[a:b]: print(v)
E
python3 $TMPDIR/p.py o
```

```
== x|c002 
3812 files in snapshot 1.0.0; read tables of 100 participants in 18 s

== sanity|c004 
Files read: 901 ; SHA-256 of their ids: fb07e2db9a8fe30cbfd5f0a1a1d8289899389037ba62f33b2f6c665557314d9e

Sex and hand in participants.tsv:
hand   L   R
sex         
F     26  27
M     22  24
O      0   1

Stimuli per recording (paper: 160): {'words': {160: 100}, 'faces': {160: 99, 144: 1}, 'emotions': {160: 100}}
Target share (paper: 20%): {'words': 0.2, 'faces': 0.2, 'emotions': 0.2}
Expressions per participant (paper: 80 happy, 40 angry, 40 fearful): {'happy': 80.0, 'fearful': 40.0, 'angry': 40.0}
Stimulus onset interval: median 1.60 s, 1st to 99th percentile 1.50 to 1.74 s (README: 1 s and 0.5 to 0.7 s)
Channels and rates: Counter({(32, 500.0): 297, (29, 1000.0): 3})

== sanity|c005 
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/p.py 0 19
```

```
fig1-typical-most-common: reproduced  (raw recordings, main reading, claims file's handedness rule)
                                    quantity  paper  tolerance  measured  within
typical lateralization, emotional faces task   55.1       5.51     56.12    True
          typical lateralization, faces task   63.3       6.33     60.20    True
          typical lateralization, words task   74.5       7.45     73.47    True
   values within tolerance 3/3; conditions [True]
16 readings of the open details: {'reproduced': 16}
   only rejection changed to literal: reproduced; [57.1, 58.2, 74.5]
   only peak changed to local: reproduced; [53.1, 60.2, 73.5]
   only trials changed to nontarget: reproduced; [58.2, 61.2, 78.6]
   only emotional ERP changed to by_expression: reproduced; [57.1, 60.2, 73.5]
five seeds (preprocessing and simulated p): ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
   range of each value: 56.1 to 59.2; 59.2 to 60.2; 73.5 to 75.5
with the paper's group sizes: reproduced; [56.1, 60.2, 73.5] values within tolerance 3/3; conditions [True]
   16 readings with the paper's group sizes: {'reproduced': 16}
authors' own amplitudes (OSF): reproduced by the claims file's rule, reproduced with the paper's group sizes; [55.1, 63.3, 74.5] values within tolerance 3/3; conditions [True]

fig1-no-group-difference: reproduced  (raw recordings, main reading, claims file's handedness rule)
   emotions X2=5.68 p_adj=0.648 V=0.08; faces X2=7.13 p_adj=0.648 V=0.15; words X2=7.01 p_adj=0.648 V=0.14
16 readings of the open details: {'reproduced': 16}
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/p.py 19 38
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e990fb7e-bb62-4f72-9633-062f070a0225/tool-results/bfavjo004.txt

Preview (first 2KB):
table1-right-rtfs-rarer: reproduced  (raw recordings, main reading, claims file's handedness rule)
   counts {'TFS': 21, '1rFS': 15, '2rFS': 17, 'rTFS': 1} X2=16.81 p=0.0008; p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.001, 1rFS/2rFS 1.000, 1rFS/rTFS 0.002, 2rFS/rTFS 0.001
16 readings of the open details: {'reproduced': 13, 'partially_reproduced': 3}
   only rejection changed to literal: reproduced; counts {'TFS': 21, '1rFS': 15, '2rFS': 16, 'rTFS': 2} X2=14.59 p=0.0023; p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.001, 1rFS/2rFS 1.000, 1rFS/rTFS 0.009, 2rFS/rTFS 0.009
   only peak changed to local: reproduced; counts {'TFS': 21, '1rFS': 16, '2rFS': 16, 'rTFS': 1} X2=16.67 p=0.0009; p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.001, 1rFS/2rFS 1.000, 1rFS/rTFS 0.001, 2rFS/rTFS 0.002
   only trials changed to nontarget: reproduced; counts {'TFS': 25, '1rFS': 12, '2rFS': 15, 'rTFS': 2} X2=19.93 p=0.0004; p_adj TFS/1rFS 0.139, TFS/2rFS 0.315, TFS/rTFS 0.001, 1rFS/2rFS 0.708, 1rFS/rTFS 0.050, 2rFS/rTFS 0.014
   only emotional ERP changed to by_expression: reproduced; counts {'TFS': 21, '1rFS': 15, '2rFS': 17, 'rTFS': 1} X2=16.81 p=0.0008; p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.001, 1rFS/2rFS 1.000, 1rFS/rTFS 0.002, 2rFS/rTFS 0.001
five seeds (preprocessing and simulated p): ['reproduced', 'reproduced', 'reproduced', 'reproduced', 'reproduced']
   counts {'TFS': 23, '1rFS': 14, '2rFS': 15, 'rTFS': 2} X2=16.67 p=0.0009; p_adj TFS/1rFS 0.551, TFS/2rFS 0.551, TFS/rTFS 0.001, 1rFS/2rFS 1.000, 1rFS/rTFS 0.018, 2rFS/rTFS 0.010
   counts {'TFS': 23, '1rFS': 13, '2rFS': 17, 'rTFS': 1} X2=19.19 p=0.0004; p_adj TFS/1rFS 0.410, TFS/2rFS 0.859, TFS/rTFS 0.001, 1rFS/2rFS 0.859, 1rFS/rTFS 0.005, 2rFS/rTFS 0.001
   counts {'TFS': 22, '
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/p.py 38 60
```

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e990fb7e-bb62-4f72-9633-062f070a0225/tool-results/biymffi9w.txt

Preview (first 2KB):
table4-other-groups-no-pattern-difference: reproduced  (raw recordings, main reading, claims file's handedness rule)
   ML [2, 5, 5, 0] X2=6.00 p=0.128; MM [1, 3, 6, 2] X2=4.67 p=0.267; FR [5, 6, 6, 0] X2=5.82 p=0.129; FL [4, 4, 4, 2] X2=0.86 p=0.901
16 readings of the open details: {'reproduced': 11, 'not_reproduced': 5}
   only rejection changed to literal: not_reproduced; ML [2, 6, 4, 0] X2=6.67 p=0.084; MM [1, 3, 7, 1] X2=8.00 p=0.049; FR [6, 6, 5, 0] X2=5.82 p=0.129; FL [3, 5, 4, 2] X2=1.43 p=0.801
   only peak changed to local: reproduced; ML [1, 6, 4, 1] X2=6.00 p=0.128; MM [1, 3, 6, 2] X2=4.67 p=0.267; FR [5, 6, 6, 0] X2=5.82 p=0.129; FL [4, 4, 4, 2] X2=0.86 p=0.901
   only trials changed to nontarget: reproduced; ML [3, 5, 4, 0] X2=4.67 p=0.262; MM [1, 4, 6, 1] X2=6.00 p=0.137; FR [7, 5, 4, 1] X2=4.41 p=0.256; FL [4, 4, 4, 2] X2=0.86 p=0.901
   only emotional ERP changed to by_expression: reproduced; ML [2, 5, 5, 0] X2=6.00 p=0.128; MM [1, 3, 6, 2] X2=4.67 p=0.267; FR [5, 6, 6, 0] X2=5.82 p=0.129; FL [4, 5, 3, 2] X2=1.43 p=0.801
five seeds (preprocessing and simulated p): ['reproduced', 'not_reproduced', 'not_reproduced', 'reproduced', 'reproduced']
   ML [3, 4, 5, 0] X2=4.67 p=0.257; MM [1, 3, 7, 1] X2=8.00 p=0.050; FR [5, 6, 6, 0] X2=5.82 p=0.131; FL [4, 4, 4, 2] X2=0.86 p=0.905
   ML [3, 4, 5, 0] X2=4.67 p=0.261; MM [1, 2, 8, 1] X2=11.33 p=0.013; FR [6, 5, 6, 0] X2=5.82 p=0.124; FL [3, 5, 4, 2] X2=1.43 p=0.816
   ML [3, 3, 6, 0] X2=6.00 p=0.137; MM [1, 3, 6, 2] X2=4.67 p=0.267; FR [5, 6, 6, 0] X2=5.82 p=0.125; FL [3, 5, 4, 2] X2=1.43 p=0.806
   ML [3, 4, 5, 0] X2=4.67 p=0.255; MM [1, 2, 7, 2] X2=7.33 p=0.065; FR [6, 5, 6, 0] X2=5.82 p=0.128; FL [4, 5, 3, 2] X2=1.43 p=0.816
with the paper's group sizes: reproduced;  ML [2, 5,
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rd2.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/reinke-2026')
import segregation as S, pandas as pd, numpy as np, itertools, re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
T=os.environ['TMPDIR']; amp,_=pickle.load(open(T+'/res99.pkl','rb')); o=pickle.load(open(T+'/osf.pkl','rb'))['Final_DF']
OC={'n1mean':'Mean_Amplitude_N170','p2p':'Peak_to_Peak_Amplitude_N170'}
x=amp[(amp.seed==0)&(amp.avg!='count')]
for t in S.TASKS:
  for m in ('n1mean','p2p_extreme','p2p_local'):
    b=o[o.Task==S.TASKS[t]].pivot(index='Subjects',columns='Channels',values=OC[m.split('_')[0]])[S.POST]
    for k,g in x[(x.task==t)&(x.measure==m)].groupby(['rule','trials','avg']):
        a=g.pivot(index='sub',columns='channel',values='value')[S.POST]; d=(a-b.reindex(a.index)).abs(); print(t,m,*k,'median',round(d.stack().median(),3),'mean',round(d.stack().mean(),3))
files=S.list_files(); f=[k for k in files if k.endswith('.vmrk') and 'rest' not in k]
with ThreadPoolExecutor(16) as ex: r=list(ex.map(lambda k:S._get(files[k]['url']).decode('utf-8','replace'),f))
print(len(f),Counter(re.sub(r'\d+','#',m) for y in r for m in re.findall(r'(?m)^Mk\d+=([^,]*,[^,]*),',y)))
print(r[0][:700])
import json,base64
n=json.load(open('executed/reinke-2026/reproduce_reinke_2026.ipynb')); i=0
for c in n['cells']:
    for q in c.get('outputs',[]):
        if 'image/png' in q.get('data',{}): open(f'{T}/f{i}.png','wb').write(base64.b64decode(q['data']['image/png'])); i+=1
print(i)
E
$TMPDIR/v/bin/python $TMPDIR/rd2.py
```

**Agent calls Bash**

```bash
python3 $TMPDIR/p.py 19 60 | grep -v -E "^   (only|counts|X2|16 read)|^five|^   *range|^authors|^$|^16 read"
```

```
words n1mean literal all pooled median 0.169 mean 0.256
words n1mean literal nontarget pooled median 0.214 mean 0.305
words n1mean pipeline all pooled median 0.108 mean 0.187
words n1mean pipeline nontarget pooled median 0.152 mean 0.237
words p2p_extreme literal all pooled median 0.477 mean 0.7
words p2p_extreme literal nontarget pooled median 0.519 mean 0.749
words p2p_extreme pipeline all pooled median 0.404 mean 0.624
words p2p_extreme pipeline nontarget pooled median 0.442 mean 0.673
words p2p_local literal all pooled median 0.637 mean 1.166
words p2p_local literal nontarget pooled median 0.73 mean 1.202
words p2p_local pipeline all pooled median 0.585 mean 1.125
words p2p_local pipeline nontarget pooled median 0.612 mean 1.167
faces n1mean literal all pooled median 0.178 mean 0.273
faces n1mean literal nontarget pooled median 0.247 mean 0.35
faces n1mean pipeline all pooled median 0.162 mean 0.269
faces n1mean pipeline nontarget pooled median 0.269 mean 0.365
faces p2p_extreme literal all pooled median 0.423 mean 0.645
faces p2p_extreme literal nontarget pooled median 0.483 mean 0.718
faces p2p_extreme pipeline all pooled median 0.309 mean 0.532
faces p2p_extreme pipeline nontarget pooled median 0.412 mean 0.623
[... 50 more lines not kept]
```

```
table1-right-rtfs-rarer: reproduced  (raw recordings, main reading, claims file's handedness rule)
with the paper's group sizes: reproduced;  counts {'TFS': 21, '1rFS': 15, '2rFS': 17, 'rTFS': 1} X2=16.81 p=0.0008; p_adj TFS/1rFS 1.000, TFS/2rFS 1.000, TFS/rTFS 0.001, 1rFS/2rFS 1.000, 1rFS/rTFS 0.002, 2rFS/rTFS 0.001
fig4-three-handedness-no-difference: reproduced  (raw recordings, main reading, claims file's handedness rule)
with the paper's group sizes: reproduced;  X2=5.50 p=0.5031 V=0.00; largest |residual| 1.60
fig4-tfs-share-three-handedness: partially_reproduced  (raw recordings, main reading, claims file's handedness rule)
          quantity  paper  tolerance  measured  within
TFS, right-handers   40.0       4.00     39.47    True
TFS, mixed-handers   48.4       4.84     38.24   False
 TFS, left-handers   18.5       3.76     23.08   False
   values within tolerance 1/3; conditions [False]; residual of TFS in left-handers -1.45
with the paper's group sizes: partially_reproduced; [37.5, 41.9, 22.2] values within tolerance 2/3; conditions [False]; residual of TFS in left-handers -1.60
fig4-rtfs-least-common: partially_reproduced  (raw recordings, main reading, claims file's handedness rule)
           quantity  paper  tolerance  measured  within
rTFS, right-handers    2.5       2.50      2.63    True
 2rFS, left-handers   40.7       4.07     34.62   False
   values within tolerance 1/2; conditions [True, True, True] (rarest in ['L', 'M', 'R'])
with the paper's group sizes: reproduced; [2.5, 37.0] values within tolerance 2/2; conditions [True, True, True] (rarest in ['L', 'M', 'R'])
table2-left-no-pattern-difference: reproduced  (raw recordings, main reading, claims file's handedness rule)
with the paper's group sizes: reproduced;  counts {'TFS': 6, '1rFS': 9, '2rFS': 10, 'rTFS': 2} X2=5.74 p=0.1325
table2-right-rtfs-rarer: reproduced  (raw recordings, main reading, claims file's handedness rule)
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')); print(json.dumps(s['properties']['findings'])[:4500]); print(json.dumps(s['properties']['inputs']))
E
ls questions/README.md && head -40 questions/README.md
cat > $TMPDIR/ed3.py <<'E'
import os
p=os.environ['TMPDIR']+'/build.py'; s=open(p).read()
s=s.replace('''print("Event columns:", list(events[("sub-001", "words")].columns))''','''print("Event columns:", list(events[("sub-001", "words")].columns))
vm = [f"{s}/eeg/{s}_task-{t}_eeg.vmrk" for s, t in jobs]
with ThreadPoolExecutor(12) as ex:
    text = list(ex.map(lambda f: S._get(files[f]["url"]).decode("utf-8", "replace"), vm))
print("Marker types in the 300 .vmrk files:", dict(Counter(line.split("=")[1].split(",")[0] for x in text for line in x.splitlines() if line.startswith("Mk"))))
print("Columns of the authors' OSF table that hold errors or responses:", [c for c in osf.columns if any(w in c.lower() for w in ("error", "resp", "miss", "false"))])''')
s=s.replace('''print(f"Standard deviation per channel''','''side = json.loads(S._get(files["sub-001/eeg/sub-001_task-words_eeg.json"]["url"]))
print("eeg.json:", {k: side[k] for k in ("SoftwareFilters", "EEGReference", "EEGGround")})
print(f"Standard deviation per channel''').replace("import hashlib\\nimport itertools","import hashlib\\nimport itertools\\nimport json").replace("\nimport hashlib\nimport itertools\n","\nimport hashlib\nimport itertools\nimport json\n")
s=s.replace("cells.append(md('@@COMPARE@@'))","""cells.append(md('@@COMPARE@@'))
cells.append(code('''
rows = []
for t, m in (("words", "n1mean"), ("faces", "p2p"), ("emotions", "p2p")):
    b = osf[osf.Task == S.TASKS[t]].pivot(index="Subjects", columns="Channels", values=OSF_COL["n1mean" if m == "n1mean" else "p2p_extreme"])[S.POST]
    for rule, peak, trials, avg in itertools.product(RULES, PEAKS, TRIALS, AVGS):
        if (m == "n1mean" and peak != "extreme") or (t != "emotions" and avg != "pooled"):
            continue  # the reading does not change this measure
        a = wide[(0, rule, t, m if m == "n1mean" else f"p2p_{peak}", trials, avg)][S.POST]
        rows.append((t, m, rule, peak, trials, avg, (a - b.reindex(a.index)).abs().stack().median()))
near = pd.DataFrame(rows, columns=["task", "measure", *("rejection", "peak", "trials", "emotional ERP"), "median |difference| (uV)"])
print(near.sort_values(["task", "median |difference| (uV)"]).round(3).to_string(index=False))
''','sanity'))
cells.append(md('@@NEAR@@'))""")
s=s.replace("if i in('task-compliance','link-osf-participants'): continue","""if i=='link-osf-participants': continue
    if i=='task-compliance':
        cells.append(md('### task-compliance\\n\\n> '+by[i]['statement']+'\\n\\n'+by[i]['source']+'.\\n\\nNot tested. Blocked, `data_missing`: errors need the presses of the space bar, and no event or marker file holds a response (cell `finding-no-responses`). The authors\\' OSF table has no error counts either.')); continue""")
open(p,'w').write(s)
E
python3 $TMPDIR/ed3.py; $TMPDIR/v/bin/python $TMPDIR/build.py && python tools/entry.py check entries/reinke-2026 && grep -c "vmrk" entries/reinke-2026/reproduce_reinke_2026.ipynb; date -u
```

```
{"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).", "type": "array", "items": {"type": "object", "additionalProperties": false, "required": ["kind", "statement"], "properties": {"kind": {"enum": ["metadata_error", "data_missing", "identifier_missing", "metadata_insufficient", "selection_undocumented", "methods_unavailable", "format_error", "code_mismatch", "paper_inconsistency", "other"]}, "statement": {"type": "string", "minLength": 1}, "found": {"description": "How the finding was found. Unset: by the attempt itself. `on_prompt`: by the reconcile step of a repeat attempt, which checked a finding of the earlier attempt that this one, made blind, did not report (docs/protocol.md, \"Repeat attempts\").", "enum": ["on_prompt"]}, "about": {"description": "What the finding is about. `data`: the dataset's files or metadata, including where they differ from what the paper says they hold. `paper`: the paper, its methods or its published code, with nothing wrong in the files. Unset: by its kind (docs/protocol.md): `methods_unavailable`, `code_mismatch` and `paper_inconsistency` are about the paper, the other kinds about the data. `other` and `selection_undocumented` must say.", "enum": ["data", "paper"]}, "severity": {"description": "For a finding about the data: how much it harms someone who uses the dataset (docs/protocol.md, the attempt record). `critical`: the data are wrong and nothing shows it, so an analysis gives a wrong result. `major`: a main analysis is blocked or changed, and the user would notice. `minor`: evident from the values or easy to work around, a wrong unit label included. `none`: no problem, a check that passed, which attempts before pilot-20 could record and later ones may not (a check that passed is not a finding). Required from protocol pilot-18.", "enum": ["critical", "ma
[... 17 more lines not kept]
```

**Agent**

I already have every number the texts need, so I'm writing all the conclusions now. One final run then executes the finished notebook, and I'll check its numbers against the text.

**Agent calls Bash**

```bash
cat > $TMPDIR/texts.py <<'E'
import json,os,re,yaml
T=os.environ['TMPDIR']; O=json.load(open(T+'/exec.json'))
cl=yaml.safe_load(open('claims/reinke-2026.yaml'))['claims']; by={c['id']:c for c in cl}; ids=[c['id'] for c in cl]
out={k.split('|')[0][6:]:v for k,v in O.items() if k.startswith('claim:')}
NAME={'reproduced':'reproduced','partially_reproduced':'partially reproduced','not_reproduced':'not reproduced'}
def clean(s):
    s=re.sub(r"\{([^{}]*)\}",lambda m:', '.join(' '.join(x.replace("'",'').split(':')).replace('  ',' ').strip() for x in m[1].split(',')),s)
    s=re.sub(r"\('(\w+)', '(\w+)'\)",r"\1 \2",s).replace("'",'').replace('|residual|','absolute residual')
    s=re.sub(r'; conditions \[[^\]]*\]','',s); s=re.sub(r' ?\(rarest in [^)]*\)','',s); return re.sub(r':\s','  ',s).replace('  ',' ').strip(' ;')
def parse(i):
    t=out[i]; r={}
    r['o']=re.match(r'[\w-]+: (\w+)',t)[1]
    r['vals']=[(m[1].strip(),float(m[2]),float(m[3]),float(m[4]),m[5]=='True') for m in re.finditer(r'(?m)^\s*(.+?)\s+(-?[\d.]+)\s+([\d.]+)\s+(-?[\d.]+)\s+(True|False)$',t)]
    pre=t.split('16 readings of the open')[0].strip('\n').split('\n'); r['txt']=pre[-1].strip()
    r['conds']=re.search(r'conditions \[([^\]]*)\]',r['txt'])
    r['read']=eval(re.search(r'16 readings of the open details: (\{.*\})',t)[1])
    r['seeds']=eval(re.search(r'five seeds .*?: (\[.*\])',t)[1])
    m=re.search(r'range of each value: (.*)',t); r['rng']=m[1].split('; ') if m else []
    m=re.search(r"with the paper's group sizes: (\w+); (.*)",t); r['pg'],r['pgt']=m[1],m[2].strip()
    r['pread']=eval(re.search(r"16 readings with the paper's group sizes: (\{.*\})",t)[1])
    r['alt']=[(a,b) for a,b in re.findall(r'only ([\w ]+?) changed to \w+: (\w+);',t)]
    m=re.search(r"authors' own amplitudes \(OSF\): (\w+) by the claims file's rule, (\w+)",t); r['of'],r['op']=m[1],m[2]
    r['seedtxt']=re.findall(r'(?m)^   ((?:X2|counts|residuals|smallest|emotions X2|ML|M X2|p2p|all left).*)$',t.split('five seeds')[1].split('with the paper')[0])
    return r
RES={i:parse(i) for i in ids if i in out and i!='link-osf-participants'}
g3=[c['id'] for c in cl if 'link-osf-participants' in c.get('depends_on',[]) and not c['id'].startswith(('fig3','table1'))]
g2=[c['id'] for c in cl if c['id'].startswith(('fig3','table1'))]
EXTRA={
'fig1-words-no-residual':'The one residual beyond 2 is that of mixed-handed females, 2.10, and with the paper\'s group sizes it is 1.99. The outcome turns on one participant with an EHI score of exactly 60 (sub-066).',
'fig1-words-typical-two-groups':'Mixed-handed females are above chance. Right-handed males have the share the paper gives, within tolerance, but one participant fewer than in the authors\' amplitudes is typical, and the corrected p is above 0.05.',
'table1-left-no-pattern-difference':'The main reading has the paper\'s four counts exactly. Most other readings give a p below 0.05, so this absence is not robust.',
'disc-right-handers-model-order':'Every share is within tolerance, but 1rFS and 2rFS are tied in right-handers, and the paper\'s order rests on one participant.',
'fig6-males-2rfs-most-common':'In left-handed males 2rFS is tied with 1rFS. With the paper\'s group sizes it is the most common in both groups.',
'fig7-males-2rfs-left-crowding':'One right- or mixed-handed male shows another 2rFS pattern, where the paper has none.',
'fig7-females-2rfs-left-crowding':'The rare patterns rest on one or two participants. Emotional faces and language reversed also occurs once in mixed-handed females.',
'fig6-females-handedness-difference':'The effect of handedness among females is absent under every reading and seed. In the paper it has p = 0.036, and by the claims file\'s handedness rule it is absent even from the authors\' own amplitudes.',
'fig7-females-eight-patterns-difference':'The size of the effect is near the threshold. Some readings pass it and the main one does not.',
'supa-p1-mixed-females-emotional-faces':'The share is within tolerance, but the corrected p is not below 0.05 with two fewer participants to the right.',
'table4-other-groups-no-pattern-difference':'No left-handed male shows rTFS, as the paper says.',
'disc-faces-emotional-faces-same-hemisphere':'The two values are complements. The tolerance on the smaller one admits one participant, and four more participants split here.',
'fig2-pattern-distribution':'The two values outside are the rarest patterns, 4 participants each against the paper\'s 2.',
'fig1-emotional-faces-female-residuals':'The two shares go in the direction of the paper (fewer typical in left- than in mixed-handed females) but both are nearer to the overall share.',
'supb-tfs-reduced-by-group':'With peak-to-peak one group gains a participant with TFS, which is why the criterion does not hold in full.',
'fig1-typical-most-common':'The shares per group are printed in the overview figure\'s cell. They run from 30.0 to 90.5%.',
}
def values(r): return '; '.join(f"{q} {m:g} (paper {e:g}{'' if w else ', outside'})" for q,e,t,m,w in r['vals'])
def cnt(d):
    return ', '.join(f"{NAME[k]} under {v}" for k,v in sorted(d.items(),key=lambda x:-x[1]))
def body(i,r):
    s=[]
    if r['vals']:
        n=sum(v[4] for v in r['vals']); s.append(f"{n} of {len(r['vals'])} values are within tolerance. In percent, {values(r)}.")
        x=clean(re.sub(r'^values within tolerance \d+/\d+','',r['txt']))
        x=re.sub(r'^\d+ of \d+ values within tolerance;? ?','',x)
        if x: s.append(x[0].upper()+x[1:]+'.')
        if r['conds'] and r['conds'][1]:
            c=[z.strip()=='True' for z in r['conds'][1].split(',')]; s.append(f"{sum(c)} of the {len(c)} further conditions of the criterion hold." if len(c)>1 else f"The further condition of the criterion {'holds' if c[0] else 'does not hold'}.")
    else: s.append(clean(r['txt'])[0].upper()+clean(r['txt'])[1:]+'.')
    if i in EXTRA: s.append(EXTRA[i])
    s.append('All 16 readings of the open details give this outcome.' if len(r['read'])==1 else f"Of the 16 readings of the open details, it is {cnt(r['read'])}, and the main reading decides.")
    if len(set(r['seeds']))==1: s.append('All five seeds agree'+(f" (ranges {', '.join(r['rng'])})" if r['rng'] else '')+'.')
    else: s.append('By seed the outcome is '+', '.join(NAME[x] for x in r['seeds'])+(f" (ranges {', '.join(r['rng'])})" if r['rng'] else '')+'.')
    if i in g3:
        s.append(f"With the paper's group sizes (EHI scores of 60 and -60 not mixed) it is {NAME[r['pg']]}"+(f", {clean(re.sub(r'^.*?conditions .*?]','',r['pgt']) if r['vals'] else r['pgt'])}" if not r['vals'] else '')+'.')
        s.append(f"On the authors' own amplitudes it is {NAME[r['op']]} with the paper's group sizes and {NAME[r['of']]} by the claims file's rule.")
    else: s.append(f"On the authors' own amplitudes it is {NAME[r['op']]}.")
    if r['o']!='reproduced':
        s.append('So the difference comes from the assignment of three participants to handedness groups, and not from the tests.' if i in g3 and r['pg']=='reproduced' else 'So the difference comes from the preprocessing'+(' or the group boundary' if i in g3 else '')+', and not from the later steps.')
    return s
import textwrap
wrap=lambda s:'\n'.join(textwrap.wrap(s,110,break_long_words=False,break_on_hyphens=False))
MD={i:wrap(f"**Result: {NAME[r['o']]}.** "+' '.join(body(i,r))) for i,r in RES.items()}
MD['link-osf-participants']=wrap("**Result: reproduced.** All 98 analysed participants agree with the row of the same identifier on sex and self-reported hand. For 94 of 98 (95.9%, against the 95% asked for) that row is also the best match of the 18 amplitudes. The four others are sub-012, sub-015, sub-043 and sub-060. The median correlation with the own row is 0.992, against -0.011 with other rows. The margin over the criterion is one participant.")
json.dump(MD,open(T+'/results_md.json','w'))
from collections import Counter
cc=Counter(r['o'] for r in RES.values()); cp=Counter(r['pg'] for r in RES.values()); co=Counter(r['op'] for r in RES.values()); cf=Counter(r['of'] for r in RES.values())
print(cc,cp,co,cf)
S1='A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper\'s method.'
ALL={'link-osf-participants':'reproduced',**{i:RES[i]['o'] for i in RES},'task-compliance':'blocked'}
tab='| Claim | Outcome | With the paper\'s group sizes | On the authors\' amplitudes |\n|---|---|---|---|\n'+'\n'.join(
  f"| {i} | {'blocked, data missing' if i=='task-compliance' else NAME[ALL[i]]} | {NAME[RES[i]['pg']] if i in g3 else 'same'} | {NAME[RES[i]['op']]} |" if i in RES else f"| {i} | {'blocked, data missing' if i=='task-compliance' else 'reproduced'} | | |" for i in ids)
P={}
P['LINK']=by['link-osf-participants']['statement'].strip()+'\n\nAdded by this attempt. '+by['link-osf-participants']['criterion'].strip()
P['EPOCHS']=wrap("With the rejection as the pipeline runs it, everybody has more than 100 valid epochs in each task except sub-084, who has 87 in the words task. With the literal wording, 21 participants would fail the paper's rule, which speaks for the first reading. The paper reports no exclusion under this rule, so sub-084 is kept, which gives its sample of 98.")
P['COMPARE']=wrap("The amplitudes measured here follow the authors' closely (correlations of 0.96 to 0.99), and so does the difference between the sides (0.97 to 1.00). In the three tasks of the main measure, 1, 5 and 7 of 98 participants fall on the other side. They are those whose sides hardly differ (median difference of 0.03, 0.13 and 0.18 uV in the authors' amplitudes, against 1.11, 1.81 and 1.53 uV over everybody). Because three such classes are combined, 85 of 98 participants keep their pattern. A different random start of the same preprocessing moves up to 5 participants per task, about as many as separate this attempt from the authors. The classification has no threshold, so these participants are assigned by noise.")
P['NEAR']=wrap("In each task the main reading (pipeline rejection, extreme samples, all epochs, emotional faces pooled) is the one nearest to the authors' amplitudes. This supports it as the assumption that decides the outcomes. The comparison uses amplitudes only, not the outcomes of the claims.")
P['ERP']=wrap("A flat baseline is followed by a P1 and an N1 in the expected windows, so the events and the recordings share a clock. In the face tasks the N1 stays positive on both sides on average (0.60 to 1.15 uV), which is the large P1 the paper describes.")
P['SUMMARY']=S1+'\n\n'+tab+'\n\n'+wrap(f"Of the 56 tested findings of the paper, {cc['reproduced']} are reproduced, {cc['partially_reproduced']} partially and {cc['not_reproduced']} not. With the paper's group sizes these are {cp['reproduced']}, {cp['partially_reproduced']} and {cp['not_reproduced']}. On the authors' own amplitudes with the paper's group sizes all 56 are reproduced. One claim is blocked, and the added link claim is reproduced.")+'\n\n'+wrap("**What this says.** The printed results follow exactly from the authors' table of amplitudes. From the raw recordings the overall picture returns: typical segregation is the most common pattern, crowding in one hemisphere is second and third, and rTFS is the rarest of the four aggregated patterns in right-handers. The results on small groups of sex and handedness (10 to 22 people) often do not, because moving one or two participants changes a share by 5 to 10 points or a p-value across 0.05.")+'\n\n'+wrap("**Differences from the paper's method.** The recordings were preprocessed again. Ocular components were chosen automatically and peaks taken as extreme samples, where the authors did both semi-automatically. The EHI scores come from the authors' OSF table. The claims file's handedness rule puts three participants with scores of exactly 60 or -60 in the mixed group, against the paper's group sizes.")+'\n\n'+wrap("**About the dataset.** The README swaps the sex of two codes of the emotions task. The dataset has no EHI scores, no key presses and no ages. One recording is deposited twice, under a misspelled task name. sub-099 has 29 channels at 1000 Hz, sub-071 has 144 of 160 face stimuli, every event is listed twice, and the recordings are already band-passed.")
json.dump(P,open(T+'/parts.json','w'))
# ---------------- attempt
ICA="Assumption. The cited study removed ICA components \"semiautomatically\" and detected peaks \"semi-automatically using custom Python scripts\" (doi:10.31234/osf.io/mvpwj_v4, 2.5), and the manual part of neither is described. Only the automatic part is run, with Fp1 and Fp2 as EOG channels as there, the defaults of MNE-BIDS-Pipeline 1.10.1, and the extreme sample of each window as the peak. Of the readings run, this one is nearest to the authors' own amplitudes."
REJ="Epochs are repaired and rejected by autoreject local with at most four interpolated channels (same passage, \"maximally four\"). The text says that epochs with more than four bad channels were rejected, while the pipeline cross-validates that number. The pipeline's way is the main reading, and the literal one is run beside it."
OPEN="The paper does not say whether target trials enter the ERP or how the emotional faces are averaged. All valid epochs, pooled, are the main reading (the first the claims file lists), and the others are run."
EHI="The EHI scores come from the authors' OSF table, because the dataset has none."
EDGE="Scores of exactly 60 and -60 (three participants) are in the mixed group by the claims file's rule. The paper's group sizes need them in the right and left groups. A reader is asked, and both results are given."
outs=[]
for i in ids:
    if i=='link-osf-participants':
        outs.append(dict(claim=i,outcome='reproduced',notebook='reproduce_reinke_2026.ipynb',output='claim:'+i,notes=MD[i].replace('\n',' ').split('** ',1)[1],deviations=["The raw amplitudes used for the match rest on this attempt's preprocessing."])); continue
    if i=='task-compliance':
        outs.append(dict(claim=i,outcome='blocked',blocked_by='data_missing',notebook='reproduce_reinke_2026.ipynb',output='finding-no-responses',notes="Errors are missed or false presses of the space bar. The events and marker files of all 300 recordings of the three tasks hold stimulus codes only, and the authors' OSF table has no error counts or responses.")); continue
    r=RES[i]; d=dict(claim=i,outcome=r['o'],notebook='reproduce_reinke_2026.ipynb',output='claim:'+i)
    if r['vals']: d['measured']=[v[3] for v in r['vals']]
    q=" Open question for the paper's authors: which ICA components were removed by hand, how peaks were corrected, and which trials entered the ERP (see the methods finding)."
    d['notes']=' '.join(body(i,r))+q
    d['assumed']=True
    if len(set(r['seeds']))>1: d['seed_sensitive']=True
    d['deviations']=[ICA,REJ,OPEN]+([EHI] if i in g3+g2 else [])+([EDGE] if i in g3 else [])
    outs.append(d)
nb='reproduce_reinke_2026.ipynb'
F=[dict(kind='metadata_error',severity='critical',statement="The README swaps the sex of the open-mouth happy faces in the emotions task. It gives codes 113 and 213 as male and 123 and 223 as female. With these labels 35% of the faces are female, where the paper and the README's design have 20% female targets. The response to targets shows the labels are the wrong way round. At Pz, CP1 and CP2, 350 to 650 ms, code 13 evokes 3.98 uV, like the three other female codes (4.30 to 4.75), and code 23 evokes 0.53 uV, like the male ones (0.32 to 0.92), in 33 participants. An analysis of targets, or of the sex of the faces, by the README's labels is wrong.",notebook=nb,output='finding-swapped-codes'),
 dict(kind='data_missing',severity='major',statement="Key presses are not in the dataset. The events and marker files of the 300 recordings of the words, faces and emotions tasks hold stimulus codes only, although participants answered targets with the space bar. Errors, response times and the exclusion of error trials cannot be derived.",notebook=nb,output='finding-no-responses'),
 dict(kind='metadata_insufficient',severity='major',statement="The dataset has no EHI scores and no mixed-handed group, only a label R or L (self-report), so the three handedness groups of the paper cannot be formed from it. Age, weight and height are n/a for all 100 participants. The EHI scores and ages are in the authors' OSF table (osf.io/g74vq, 01_Data/Final_DF.xlsx), which the dataset does not mention.",notebook=nb,output='finding-no-ehi'),
 dict(kind='format_error',severity='minor',statement="sub-044 has the same emotions recording twice, as task-emotions and as task-emotios. The two .eeg files have the same checksum. The misspelled name and the shared participant make it evident, but software that lists tasks finds an extra one.",notebook=nb,output='finding-duplicate-recording'),
 dict(kind='metadata_insufficient',severity='minor',statement="sub-099 was recorded with 29 channels at 1000 Hz (no Fp1, FT9, FT10, TP9 or TP10), against 32 at 500 Hz in the 99 others, and has no electrodes file. The authors' OSF table leaves this participant out, probably as the one excluded for bad data quality. Nothing in the dataset says so.",notebook=nb,output='finding-sub-099'),
 dict(kind='data_missing',severity='minor',statement="The faces recording of sub-071 holds 144 of the 160 stimuli. All other recordings of the three tasks have 160.",notebook=nb,output='finding-events'),
 dict(kind='format_error',severity='minor',statement="Every event is listed twice at the same sample, once with duration 0 and once with 0.002 s (320 rows for 160 stimuli in sub-001, words). Counts of trials are doubled unless the copies are dropped.",notebook=nb,output='finding-events'),
 dict(kind='metadata_insufficient',severity='minor',statement="The recordings deposited as raw are already filtered. In the recording checked there is almost no power above 40 Hz, as the cutoffs of 0.1 and 40 Hz in channels.tsv say, while eeg.json gives SoftwareFilters as n/a. The reference and ground electrodes are n/a too.",notebook=nb,output='finding-already-filtered'),
 dict(kind='paper_inconsistency',statement="The Methods class EHI scores above 60 as right-handed, below -60 as left-handed and those between as mixed, and do not say where scores of exactly 60 and -60 go. The printed group sizes (females 14, 21, 18 and males 13, 10, 22) need the three participants with such scores (sub-042, sub-061, sub-066) in the left and right groups, as the authors' label EHI_group has them. With these three counted as mixed, 10 of the 56 tested claims come out differently on the authors' own amplitudes, the difference among females included (p above 0.05).",notebook=nb,output='finding-ehi-boundary'),
 dict(kind='methods_unavailable',statement="Questions for the paper's authors. (1) Which ICA components were removed by hand, and by what rule? (2) How were the P1 and N1 peaks corrected in the semi-automatic detection? (3) Were target trials part of the ERPs, and were the emotional faces averaged over all epochs? (4) Were epochs with more than four bad channels rejected, or was the number cross-validated by autoreject? The paper refers to Reinke et al. (2026), whose section 2.5 leaves (1) and (2) open and does not mention (3). The amplitudes nearest to the authors' come from all epochs, pooled, with the cross-validated rule and extreme samples as peaks. The choice of (1) and (2) moves participants whose sides hardly differ, 1 to 7 of 98 per task.",notebook=nb,output='sanity')]
A=dict(schema_version=3,id='reinke-2026-01',datasets=[dict(archive='openneuro',id='ds007172',version='1.0.0',doi='10.18112/openneuro.ds007172.v1.0.0',relation='primary')],paper='doi:10.3389/fpsyg.2026.1879495',date='2026-12-30',entry='reinke-2026',
 provenance=dict(kind='agent',accountable=dict(name='CatalystNeuro'),agent=dict(harness='Claude Code',model='claude-opus-5-6',protocol='pilot-20'),runner=dict(platform='GitHub Actions',url='https://github.com/encorescience/encore-registry/actions/runs/52753644494')),
 inputs=[dict(what="The authors' table of participants and amplitudes, 01_Data/Final_DF.xlsx (version 1, SHA-256 "+"299cf4fc59efa8568fd0e22cdaddde25d3ba5470789294e7b4fa33ecffd0434d). Its EHI scores (LQ) form the handedness groups. Its amplitudes per electrode are used for the link claim and for comparison, and decide no outcome.",source='https://osf.io/g74vq (OSF project of the paper\'s authors), file https://osf.io/download/67c0501a8ab6918545bd6443/?version=1'),
 dict(what='Details of the preprocessing (section 2.5, EEG Processing), from the accepted preprint of the study the paper refers to for them, Reinke, Deneke and Ocklenburg, doi:10.1080/1357650X.2025.2591660.',source='doi:10.31234/osf.io/mvpwj_v4')],outcomes=outs,findings=F)
class D(yaml.SafeDumper): pass
D.add_representer(str,lambda d,s:d.represent_scalar('tag:yaml.org,2002:str',s)); D.ignore_aliases=lambda *a:True
open('attempts/reinke-2026-01.yaml','w').write(yaml.dump(A,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
Q=dict(paper='doi:10.3389/fpsyg.2026.1879495',questions=[dict(claim='fig4-tfs-share-three-handedness',asked='2026-12-30',
 question="The shared method [H] of the claims file puts EHI scores from -60 to 60, the ends included, in the mixed group. The paper does not say where scores of exactly 60 and -60 go, and its group sizes exclude this rule. With the scores of the authors' OSF table it gives 26 left-, 34 mixed- and 38 right-handers, where the paper and the header of the claims file have 27, 31 and 40. Should [H] count scores of 60 or more as right and of -60 or less as left? The question holds for every claim on three handedness groups.",
 passage="Participants with scores above 60 are classified as being right-handed, between – 60 and + 60 as mixed-handed, and below −60 as left-handed. (Methods, Participants) ... 40 were right-handed (18 females and 22 males), 31 were mixed-handed (21 females and 10 males), and 27 were left-handed (14 females and 13 males) (same paragraph)",
 why="Three participants have such scores (sub-042 at -60, sub-061 and sub-066 at 60). The other rule gives the paper's six group sizes exactly and agrees with the authors' own label for all 98. From the raw recordings it changes the outcome of "+str(sum(RES[i]['pg']!=RES[i]['o'] for i in g3))+" claims ("+', '.join(i for i in g3 if RES[i]['pg']!=RES[i]['o'])+"). On the authors' own amplitudes every tested claim is reproduced with it, and 10 are not by the file's rule.")])
open('questions/reinke-2026.yaml','w').write(yaml.dump(Q,Dumper=D,sort_keys=False,allow_unicode=True,width=100))
open('entries/reinke-2026/README.md','w').write(f'''# Reinke et al. (2026) from OpenNeuro ds007172

Tests the findings of [Reinke et al. (2026)](https://doi.org/10.3389/fpsyg.2026.1879495) on early hemispheric
segregation from the raw EEG of [OPENNEURO:ds007172](https://openneuro.org/datasets/ds007172/versions/1.0.0)
(98 of 100 participants, words, faces and emotional faces tasks). The handedness scores come from the authors' project
[osf.io/g74vq](https://osf.io/g74vq).

{wrap(S1)}

{wrap(f"Of 56 tested findings, {cc['reproduced']} are reproduced, {cc['partially_reproduced']} partially and {cc['not_reproduced']} not. All 56 are reproduced from the authors' own amplitudes with the paper's group sizes.")}

{tab}

**Checks made on the data.** Numbers of stimuli, targets and expressions per recording, stimulus timing, sampling rates and
channels, units and filters, sex and hand against the authors' table, the evoked responses (which show that events and
recordings share a clock), and the amplitudes per electrode against the authors' own (r 0.96 to 0.99).

**Files.** `segregation.py` reads and preprocesses the recordings, classes the participants and holds the tests.
`criteria.py` holds the criterion of each claim. The notebook runs in about 30 minutes on 4 CPUs.
''')
for i in ('fig1-emotional-faces-female-residuals','table1-left-no-pattern-difference','fig6-females-handedness-difference','supb-mean-mixed-males-unchanged','supa-p1-mixed-females-emotional-faces'): print(MD[i],'\n')
print(sum(RES[i]['pg']!=RES[i]['o'] for i in g3))
E
$TMPDIR/v/bin/python $TMPDIR/texts.py && $TMPDIR/v/bin/python $TMPDIR/build.py && python tools/entry.py check entries/reinke-2026; grep -n -i -E "rather|—" attempts/reinke-2026-01.yaml questions/reinke-2026.yaml entries/reinke-2026/*.{md,py,ipynb} | cut -c1-160
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f0.png"
}
```

```
Counter({'reproduced': 31, 'partially_reproduced': 19, 'not_reproduced': 6}) Counter({'reproduced': 35, 'partially_reproduced': 16, 'not_reproduced': 5}) Counter({'reproduced': 56}) Counter({'reproduced': 46, 'partially_reproduced': 6, 'not_reproduced': 4})
**Result: not reproduced.** 0 of 2 values are within tolerance. In percent, typical, emotional faces,
left-handed females 42.86 (paper 28.6, outside); typical, emotional faces, mixed-handed females 63.64 (paper
76.2, outside). Residuals FL -1.08, FM 0.81. 0 of the 2 further conditions of the criterion hold. The two
shares go in the direction of the paper (fewer typical in left- than in mixed-handed females) but both are
nearer to the overall share. Of the 16 readings of the open details, it is not reproduced under 14, partially
reproduced under 2, and the main reading decides. By seed the outcome is not reproduced, partially reproduced,
partially reproduced, not reproduced, not reproduced (ranges 42.9 to 42.9, 63.6 to 72.7). With the paper's
group sizes (EHI scores of 60 and -60 not mixed) it is not reproduced. On the authors' own amplitudes it is
reproduced with the paper's group sizes and partially reproduced by the claims file's rule. So the difference
comes from the preprocessing or the group boundary, and not from the later steps. 

**Result: reproduced.** Counts TFS 13, 1rFS 11, 2rFS 15, rTFS 5 X2=5.09 p=0.1635. The main reading has the
paper's four counts exactly. Most other readings give a p below 0.05, so this absence is not robust. Of the 16
readings of the open details, it is not reproduced under 11, reproduced under 5, and the main reading decides.
All five seeds agree. On the authors' own amplitudes it is reproduced. 

**Result: not reproduced.** X2=7.15 p=0.3180 V=0.10; largest absolute residual 1.87. The effect of handedness
among females is absent under every reading and seed. In the paper it has p = 0.036, and by the claims file's
handedness rule it is absent even from the authors' own amplitudes
[... 31 more lines not kept]
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/ed4.py <<'E'
import os
T=os.environ['TMPDIR']
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert a in s,a; s=s.replace(a,b)
    open(p,'w').write(s)
sub(T+'/texts.py',[
("not below 0.05 with two fewer participants to the right.","above 0.05 in the main reading and under every seed."),
("The size of the effect is near the threshold. Some readings pass it and the main one does not.","The test passes the threshold under some readings of the open details and not under the main one."),
("With peak-to-peak one group gains a participant with TFS, which is why","With peak-to-peak TFS is more frequent than in the main analysis in one group, which is why"),
("but one participant fewer than in the authors\\' amplitudes is typical, and the corrected p is above 0.05.","but it is somewhat lower than in the authors\\' amplitudes, and the corrected p is above 0.05."),
("so these participants are assigned by noise.","so small differences in the preprocessing decide the class of these participants."),
("and decide no outcome.\"","and decide no outcome. It lacks sub-099, who is taken as the participant the paper excluded for bad data quality.\""),
])
sub(T+'/build.py',[
('a.scatter(w, range(6), s=60, color=ORANGE','a.scatter(w, range(6), s=130, color=ORANGE'),
('a.scatter(v, range(6), s=60, color=BLUE','a.scatter(v, range(6), s=45, color=BLUE'),
('"width_ratios": [1, 1, 1, 1.5]})','"width_ratios": [1, 1, 1, 1.5]}, layout="constrained")'),
('fig.tight_layout()\n',''),
('r["paper_groups"][0], r["osf"][0])','r["paper_groups"][0], r["osf"][0], r["osf_file_rule"])'),
('"paper\'s groups", "authors\' amplitudes"])','"paper\'s groups", "authors\' amplitudes", "authors\' amplitudes, file\'s rule"])'),
('for col in ("outcome", "paper\'s groups", "authors\' amplitudes"):','for col in ("outcome", "paper\'s groups", "authors\' amplitudes", "authors\' amplitudes, file\'s rule"):'),
])
E
python3 $TMPDIR/ed4.py && $TMPDIR/v/bin/python $TMPDIR/texts.py >/dev/null && $TMPDIR/v/bin/python $TMPDIR/build.py && cp $TMPDIR/exec.json $TMPDIR/exec1.json && date -u && timeout 3400 python tools/entry.py all entries/reinke-2026 > $TMPDIR/run2.log 2>&1; grep -v -i warning $TMPDIR/run2.log | tail -4; date -u
```

```
204 unfilled 0
Wed Dec 30 15:30:04 UTC 2026
Installed kernelspec registry-reinke-2026 in executed/reinke-2026/.venv/share/jupyter/kernels/registry-reinke-2026
0 error(s)
pass  reproduce_reinke_2026.ipynb  (1662 s)
Wed Dec 30 15:58:00 UTC 2026
```

**Agent**

The final run passed in 27.7 minutes. Now I'm confirming its numbers match the ones the text was written from, then building the handover.

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py; python3 - <<'E'
import json,os
T=os.environ['TMPDIR']; a,b=[json.load(open(T+f)) for f in('/exec1.json','/exec.json')]
A={k.split('|')[0]:v for k,v in a.items() if k.startswith('claim:')}; B={k.split('|')[0]:v for k,v in b.items() if k.startswith('claim:')}
print('claims compared',len(A),'different',[k for k in A if A[k]!=B[k]])
for k,v in b.items():
    if k.split('|')[0] in('finding-no-responses','finding-already-filtered','finding-swapped-codes') or 'median |difference|' in v: print('==',k,'\n'+v)
    if 'summary' in k: print(v[-520:])
import base64
n=json.load(open('executed/reinke-2026/reproduce_reinke_2026.ipynb')); i=0
for c in n['cells']:
    for q in c.get('outputs',[]):
        if 'image/png' in q.get('data',{}): open(f'{T}/f{i}.png','wb').write(base64.b64decode(q['data']['image/png'])); i+=1
        if q.get('name')=='stderr': print('STDERR',''.join(q['text'])[:300])
E
python tools/entry.py handover entries/reinke-2026; python tools/entry.py check entries/reinke-2026
ls tests | head -40; $TMPDIR/v/bin/python tools/claims_check.py --help 2>&1 | head -8; git status --short | grep -v -E "^\?\? \.[a-z]"; git check-ignore executed
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

```
claims compared 57 different []
== finding-no-responses|c009 
Every stimulus code in the 300 event files, with its count:
{13: 1600, 14: 6400, 23: 1600, 24: 6400, 111: 1600, 112: 1600, 113: 400, 114: 1600, 117: 3200, 118: 3200, 121: 400, 122: 400, 123: 1600, 124: 400, 127: 800, 128: 800, 211: 1600, 212: 1600, 213: 400, 214: 1600, 217: 3192, 218: 3196, 221: 400, 222: 400, 223: 1600, 224: 400, 227: 799, 228: 797}
Codes outside the README's list of stimuli: []
Event columns: ['onset', 'duration', 'trial_type', 'value', 'sample']
Marker types in the 300 .vmrk files: {'Stimulus': 97240}
Columns of the authors' OSF table that hold errors or responses: []

== finding-swapped-codes|c010 
README: ['Right Hand – Male – Happy (mouth open): 113', 'Right Hand – Female – Happy (mouth open): 123', 'Left Hand – Male – Happy (mouth open): 213', 'Left Hand – Female – Happy (mouth open): 223']
Female faces by the README's codes: 35.0 % (paper: 20%)
Target response (Pz, CP1, CP2, 350 to 650 ms), 33 participants, by the README's label:
                   mean uV  s.e.
11 male angry         0.44  0.25
12 male fearful       0.92  0.26
13 male happy         3.98  0.50
14 male happy         0.32  0.25
21 female angry       4.30  0.49
22 female fearful     4.45  0.47
[... 76 more lines not kept]
```

Result: no output.

**Agent**

Every claim output is identical across the two full runs. Last checks are the quote checker on the claims file with my added link claim, and the stray `scripts` path.

**Agent calls Bash**

```bash
ls -la scripts | head -5; git log --oneline -1 -- scripts; $TMPDIR/v/bin/python $TMPDIR/rd.py > $TMPDIR/supp.txt; uv pip install -q --python $TMPDIR/v/bin/python jsonschema; $TMPDIR/v/bin/python tools/claims_check.py claims/reinke-2026.yaml paper/*.txt $TMPDIR/supp.txt 2>&1 | tail -5; git diff claims | grep '^[-+]' | sort | uniq -c | sort -rn | head -8; sed -n 1,75p attempts/reinke-2026-01.yaml; ls executed/reinke-2026/handover; date -u
```

Result: not kept, because it reads the paper's text.

**Agent**

The attempt is finished: of the paper's 57 claims, 31 are reproduced, 19 partially reproduced, 6 not reproduced and 1 blocked. The link claim I added is also reproduced. The entry passes its checks, the final locked run passed, and the handover package is built. I have not verified my own work.

## 1. Outcomes
Outcomes come from the raw recordings, which I preprocessed again. Two comparisons sit beside every claim:

| Basis | Reproduced | Partial | Not |
|---|---|---|---|
| **Raw recordings, claims file's handedness rule (recorded)** | 31 | 19 | 6 |
| Raw recordings, paper's group sizes | 35 | 16 | 5 |
| Authors' own amplitudes, paper's group sizes | 56 | 0 | 0 |

| Outcome | Claims |
|---|---|
| Reproduced | `link-osf-participants` (added), `fig1-typical-most-common`, `fig1-no-group-difference`, `fig1-faces-mixed-male-residual`, `fig1-no-other-group-above-chance`, `fig2-tfs-most-common`, `fig2-crowding-common`, `fig2-rtfs-not-rarest`, `fig2-two-reversals-not-rarer`, `disc-language-faces-same-hemisphere`, `disc-emotional-faces-left`, `fig3-two-handedness-no-difference`, `fig3-tfs-share-two-handedness`, `table1-left-no-pattern-difference`, `table1-right-rtfs-rarer`, `fig4-three-handedness-no-difference`, `table2-left-no-pattern-difference`, `table2-right-rtfs-rarer`, `fig5-sex-no-difference`, `fig5-shares-by-sex`, `table3-females-pattern-difference`, `table3-males-pattern-difference`, `fig6-males-handedness-no-difference`, `fig6-males-tfs-by-handedness`, `table4-mixed-females-tfs-over-rtfs`, `table4-other-groups-no-pattern-difference`, `fig7-language-reversal-most-common-1rfs`, `fig7-males-eight-patterns-no-difference`, `supa-p1-handedness-no-difference`, `supb-p2p-words-no-lateralization`, `supb-mean-faces-reversal`, `supb-mean-mixed-males-unchanged` |
| Partially reproduced | `fig1-words-typical-two-groups`, `disc-atypical-majority-groups`, `fig2-pattern-distribution`, `disc-faces-emotional-faces-same-hemisphere`, `fig4-tfs-share-three-handedness`, `fig4-rtfs-least-common`, `table2-mixed-tfs-over-rtfs`, `disc-right-handers-model-order`, `fig6-mixed-females-tfs`, `fig6-males-2rfs-most-common`, `table4-right-males-tfs-over-rtfs`, `fig7-males-2rfs-left-crowding`, `fig7-females-2rfs-left-crowding`, `fig7-females-eight-patterns-residuals`, `supa-p1-right-handers-right`, `supa-p1-pattern-distribution`, `supb-p2p-pattern-distribution`, `supb-mean-pattern-distribution`, `supb-tfs-reduced-by-group` |
| Not reproduced | `fig1-emotional-faces-female-residuals`, `fig1-words-no-residual`, `fig6-females-handedness-difference`, `fig7-females-eight-patterns-difference`, `supa-p1-mixed-females-emotional-faces`, `supa-p1-males-all-right` |
| Blocked (`data_missing`) | `task-compliance` |

- **Overall picture:** it returns from the raw data. My amplitudes correlate at 0.96 to 0.99 with the authors', and 85 of 98 participants keep the same pattern.
- **Small groups:** many results on groups of 10 to 22 people are fragile, because one or two participants decide them. Outcomes that change with the random seed are flagged `seed_sensitive`.

## 2. Dataset, assumptions and questions
**Findings about the data**
- **Critical:** the README swaps the sex of the open-mouth happy faces (codes 113/213 and 123/223). Target counts and the brain response to targets both show it.
- **Major:** there are no key presses.
- **Major:** there are no EHI (handedness) scores, and age, weight and height are empty.
- **Minor:**
  - The sub-044 emotions recording is deposited twice.
  - sub-099 has 29 channels at 1000 Hz.
  - The sub-071 faces recording has 144 of 160 stimuli.
  - Every event is listed twice.
  - The "raw" recordings are already filtered.

**Assumption.** All 56 tested findings are marked `assumed`. The authors chose ICA components and corrected peaks partly by hand, and I ran only the automatic part. Of the 16 readings I ran, the main one is closest to the authors' own amplitudes.

**Questions for the paper's authors**
1. Which ICA components were removed by hand?
2. How were the peaks corrected?
3. Which trials entered the averages?
4. Which rejection rule was used?

**Question for a reader.** The claims file puts EHI scores of exactly ±60 in the mixed group, which contradicts the paper's group sizes. It affects three participants and changes 6 outcomes. I tested the file's rule as written.

**Missing dataset link.** The paper should also be listed on **OSF:g74vq**, which holds its EHI scores and amplitudes.

## 3. Protocol points
1. **Is the authors' OSF project a dataset of the paper or outside data?** The claims file and step 1.4 point different ways. I used it for EHI scores, the link claim, comparison, and to identify the excluded participant. I left each claim's `data` field unchanged.
2. **A claims-file rule that contradicts the group sizes in the same file.** The protocol doesn't cover this. I applied the rule, showed the alternative and asked. I had already seen the effect on the authors' amplitudes, but not on the raw data.
3. **Preprocessing shared by all claims has no seed rule.** I used the seed of the first claim that rests on it.
4. **Five seeds for a whole preprocessing pipeline take most of the runtime.** I ran them for the main reading only.
5. **It is unclear whether a cited study's preprint counts as "the paper" for method details.** I used it and listed it under `inputs`.
6. **The `critical` example "one recording deposited as two" doesn't fit an evident duplicate.** I rated the sub-044 case minor.
7. **There is no schema for questions files.** I followed `questions/README.md`.

## 4. Runtime and failures
- The final run took 28 minutes on 4 CPUs. Two complete runs gave identical claim outputs.
- One earlier run hit the 1-hour command limit because of thread oversubscription, which I fixed. A background job was also lost and rerun.
- Nothing is committed. New or changed files are `entries/reinke-2026/`, `attempts/reinke-2026-01.yaml`, `questions/reinke-2026.yaml` and `claims/reinke-2026.yaml` (only the link claim and `depends_on` lines).
- `git status` also lists `scripts` and several dotfiles. `scripts` is an empty sandbox placeholder and the dotfiles look the same, so none of them should be committed.

## End of run

63 turns, 167 minutes, $6.55 at API prices, result: success.
