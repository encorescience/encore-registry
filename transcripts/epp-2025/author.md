# epp-2025 · author · run 53197649612

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries attempts claims; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/epp-2025.yaml; cat README.md docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (95.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/bcjfi56o0.txt

Preview (first 2KB):
Fri Jan  1 20:57:23 UTC 2027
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

```
<persisted-output>
Output too large (103.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/ba2ql2xyl.txt

Preview (first 2KB):
# Claims for Epp et al. (2025), BOLD signal changes can oppose oxygen metabolism across the
# human cortex, Nature Neuroscience, on OpenNeuro ds004873.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md (pilot-21).
#
# TEXT READ. The version of record, open access, full text as served by PubMed Central
# (PMC13156032, JATS, stored 2026-12-28), with its Results, legends, Discussion and Methods, and
# the Supplementary Information PDF (15 pages: supplementary methods, Table S1, Figures S1 to
# S8). The writer did not view the figures. The checker
# viewed those of the supplement (S1 to S4 and S6 to S8); the main figures were not at hand, and
# what is said of them comes from the text, the legends and the code. The Reporting Summary was not supplied and no claim rests on it.
# The supplement's own methods paragraphs are headed "Fig. S2" and "Fig. S8" but describe
# Figures S3 and S7.
#
# CODE READ. https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; ls entries | grep -i epp; ls attempts | grep -i epp; wc docs/protocol.md claims/epp-2025.yaml README.md docs/design.md docs/archives/openneuro.md
```

```
total 20400
drwxr-xr-x  2 runner runner     4096 Jan  1 20:57 .
drwxr-xr-x 20 runner runner     4096 Jan  1 20:57 ..
-rw-r--r--  1 runner runner 20774816 Jan  1 20:57 10.1038-s41593-025-02132-9.supp-41593_2025_2132_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner   105698 Jan  1 20:57 10.1038-s41593-025-02132-9.txt
   879   9012  53984 docs/protocol.md
  1711  13590  91121 claims/epp-2025.yaml
   158   1429  10245 README.md
   300   2355  15114 docs/design.md
    75    686   4925 docs/archives/openneuro.md
  3123  27072 175389 total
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/epp-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Epp et al. (2025), BOLD signal changes can oppose oxygen metabolism across the
2	# human cortex, Nature Neuroscience, on OpenNeuro ds004873.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2027-01-01, protocol as stated in docs/protocol.md (pilot-21).
6	#
7	# TEXT READ. The version of record, open access, full text as served by PubMed Central
8	# (PMC13156032, JATS, stored 2026-12-28), with its Results, legends, Discussion and Methods, and
9	# the Supplementary Information PDF (15 pages: supplementary methods, Table S1, Figures S1 to
10	# S8). The writer did not view the figures. The checker
11	# viewed those of the supplement (S1 to S4 and S6 to S8); the main figures were not at hand, and
12	# what is said of them comes from the text, the legends and the code. The Reporting Summary was not supplied and no claim rests on it.
13	# The supplement's own methods paragraphs are headed "Fig. S2" and "Fig. S8" but describe
14	# Figures S3 and S7.
15	#
16	# CODE READ. https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit
17	# 1b22c2cb03bab0d5cf70da6a45c4d720194dc523 (2025-12-12): notebooks for preprocessing, Figures 1
18	# to 5, Figures S2 and S3, the replication data and Figures S6 to S8, and the qBOLD functions.
19	# The older notebook of Figure 4 and 5 (F_Fig4) has stored outputs; those of its baseline
20	# and task regressions were seen, and they equal the numbers printed in the paper but for one (the
[... 1692 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/archives/openneuro.md"
}
```

```
1	# OpenNeuro
2	
3	- **Datasets.** An OpenNeuro dataset, named by its accession number:
4	  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
5	  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
6	  and iEEG. The registry's list, `targets/openneuro.json`, is built from
7	  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
8	  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
9	  records its layout (how many files of each BIDS kind, with their sizes),
10	  the BIDS validator's errors, whether it has events files and derivatives,
11	  and its top-level files with their checksums; for now it holds three
12	  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
13	  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
14	  several places, none required: the paper DOI fields of OpenNeuro's metadata
15	  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
16	  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
17	  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
18	  citations. The builder reads DOIs, PubMed ids and Nature links from all of
19	  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
20	- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat README.md | head -160; cat docs/design.md | head -120; ls papers/datasets | grep epp; cat papers/datasets/epp* ; ls papers/author-notes questions | grep epp; ls -R entries/fouke-2025; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml | head -150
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
[... 488 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > list.py <<'E'
import requests,json,collections,re
q='query{snapshot(datasetId:"ds004873",tag:"2.0.7"){description{Name DatasetDOI ReferencesAndLinks HowToAcknowledge} files(recursive:true){filename size annexed directory id urls}}}'
r=requests.post('https://openneuro.org/crn/graphql',json={'query':q},timeout=300).json()
json.dump(r,open('files.json','w'))
s=r['data']['snapshot'];print(s['description']);F=[f for f in s['files'] if not f['directory']]
print(len(F),sum(f['size'] for f in F)/1e9)
c=collections.defaultdict(lambda:[0,0])
for f in F:
    k=re.sub(r'sub-[a-zA-Z]?\d+','sub-X',f['filename']);c[k][0]+=1;c[k][1]+=f['size']
for k,v in sorted(c.items()):print(v[0],round(v[1]/1e6,1),k)
E
which python python3 uv; python -c "import numpy,pandas,nibabel,nilearn" ; python3 list.py > list.txt; wc list.txt; head -c 30000 list.txt
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,pandas,nibabel,nilearn
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/list.py", line 1, in <module>
    import requests,json,collections,re
ModuleNotFoundError: No module named 'requests'
0 0 0 list.txt
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mv list.py ls_files.py; uv venv -q -p 3.13 v && uv pip install -q -p v/bin/python numpy scipy pandas nibabel nilearn requests fsspec aiohttp matplotlib statsmodels numba 2>&1 | tail -3; v/bin/python ls_files.py > list.txt; wc list.txt; head -c 28000 list.txt; nproc; free -g; df -h . | tail -1
```

```
1281  3885 99192 list.txt
{'Name': 'BOLD signal changes can oppose oxygen metabolism across the human cortex', 'DatasetDOI': 'doi:10.18112/openneuro.ds004873.v2.0.7', 'ReferencesAndLinks': None, 'HowToAcknowledge': 'Epp, S. M., Castrillón, G., Yuan, B., Andrews-Hanna, J., Preibisch, C., & Riedl, V. (2025). BOLD signal changes can oppose oxygen metabolism across the human cortex. Nature Neuroscience. https://doi.org/10.1038/s41593-025-02132-9'}
38692 77.382561676
1 0.0 .datalad/config
1 0.0 .gitattributes
1 0.0 CHANGES
1 0.0 README
1 0.0 dataset_description.json
1 1.4 derivatives/MNI152_T1_2mm.nii.gz
1 0.3 derivatives/N40_cond-control_space-MNI152_median_GMR2pCBVmasked_cbf.nii.gz
1 0.3 derivatives/N40_cond-control_space-MNI152_median_GMR2pCBVmasked_cmro2.nii.gz
1 0.3 derivatives/N40_cond-control_space-MNI152_median_GMR2pCBVmasked_oef.nii.gz
1 3.2 derivatives/N40_cond-control_space-MNI152_median_cbf.nii.gz
1 77.3 derivatives/VENAT_PartialVolume.nii.gz
1 0.1 derivatives/Yeo2011_7Networks_MNI152_FreeSurferConformed2mm_MNI_DAN.nii.gz
1 0.1 derivatives/Yeo2011_7Networks_MNI152_FreeSurferConformed2mm_MNI_DMN.nii.gz
1 0.1 derivatives/Yeo2011_7Networks_MNI152_FreeSurferConformed2mm_MNI_FPN.nii.gz
1 0.1 derivatives/Yeo2011_7Networks_MNI152_FreeSurferConformed2mm_MNI_SMN.nii.gz
1 0.1 derivatives/Yeo2011_7Networks_MNI152_FreeSurferConformed2mm_MNI_VAN.nii.gz
1 0.1 derivatives/Yeo2011_7Networks_MNI152_FreeSurferConformed2mm_MNI_VIS.nii.gz
[... 325 more lines not kept]
```

**Agent**

I must filter listings. Skip MEGRE.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -v MEGRE list.txt | tail -n +4 | grep -v '\.json$' | cut -c1-200 | tail -n +35
```

```
39 11639.3 derivatives/sub-X/func/sub-X_task-all_space-T2_desc-preproc_bold.nii.gz
1 1.5 derivatives/sub-X/func/sub-X_task-calccontrol_space-MNI152_BOLD_percchange.nii.gz
10 5.4 derivatives/sub-X/func/sub-X_task-calccontrol_space-lowres_BOLD_percchange.nii.gz
10 1435.7 derivatives/sub-X/func/sub-X_task-locmem_space-lowres_desc-preproc_bold.nii.gz
39 32660.9 derivatives/sub-X/func/sub-Xtask-all_space-MNI152_res-2_desc-preproc_bold.nii.gz
1 20.0 derivatives/sub-X/perf/sub-X_task-calc_acq-epi_asl.nii
4 33.9 derivatives/sub-X/perf/sub-X_task-calc_acq-epi_asl.nii.gz
10 316.1 derivatives/sub-X/perf/sub-X_task-calc_acq-perf_dsc.nii.gz
1 3.0 derivatives/sub-X/perf/sub-X_task-calc_space-T2_cbf.nii
4 34.0 derivatives/sub-X/perf/sub-X_task-control_acq-epi_asl.nii.gz
40 1259.9 derivatives/sub-X/perf/sub-X_task-control_acq-perf_dsc.nii.gz
1 3.0 derivatives/sub-X/perf/sub-X_task-control_space-T2_cbf.nii
4 33.9 derivatives/sub-X/perf/sub-X_task-mem_acq-epi_asl.nii.gz
1 3.0 derivatives/sub-X/perf/sub-X_task-mem_space-T2_cbf.nii
4 34.0 derivatives/sub-X/perf/sub-X_task-rest_acq-epi_asl.nii.gz
1 3.0 derivatives/sub-X/perf/sub-X_task-rest_space-T2_cbf.nii
40 35.4 derivatives/sub-X/qmri/sub-X_space-MNI152_T2map.nii.gz
40 222.4 derivatives/sub-X/qmri/sub-X_space-T1w_T2map.nii.gz
23 10.1 derivatives/sub-X/qmri/sub-X_space-T2_GM.nii
1 0.0 derivatives/sub-X/qmri/sub-X_space-T2_GM_mask.nii.gz
[... 283 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cut -c1-3000 paper/*.txt | head -c 50000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cut -c1-3000 paper/*.txt | tail -c +50001
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n '^#' paper/*.txt | head -80; wc -l paper/*.txt; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; git clone -q https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics code 2>&1 | tail -2; cd code && git log -1 --format='%H %cd'; git checkout -q 1b22c2cb03bab0d5cf70da6a45c4d720194dc523; find . -path ./.git -prune -o -type f -size -5000k -print | xargs ls -la | awk '{print $5,$9,$10,$11,$12}'
```

```
1b22c2cb03bab0d5cf70da6a45c4d720194dc523 Fri Dec 12 09:18:26 2025 +0000
55 ./.gitignore   
125011 ./A_preprocessing.ipynb   
22779 ./B_Fig1.ipynb   
83736 ./C_Fig2A_PLS.ipynb   
84354 ./D_Fig2BD.ipynb   
46778 ./D_Fig2C_native_space_analysis.ipynb   
892 ./Dockerfile   
99404 ./E_Fig3.ipynb   
766379 ./F_Fig4.ipynb   
159052 ./F_Fig4_5.ipynb   
36383 ./G_FigS2.ipynb   
21284 ./LICENSE.txt   
2934 ./README.md   
265072 ./Replication_data_analyses.ipynb   
4047 ./environment.yml   
269017 ./qBOLD_BIDS_Hct_April21.zip   
34815 ./qBOLD_fun.ipynb
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n '175,312p' paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w/code; cat > ../nb.py <<'E'
import json,sys,glob
for f in glob.glob('*.ipynb'):
    d=json.load(open(f));o=open('../'+f[:-6]+'.txt','w')
    for i,c in enumerate(d['cells']):
        o.write(f'\n### [{i}] {c["cell_type"]}\n'+''.join(c['source'])+'\n')
        for x in c.get('outputs',[]):
            t=''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[]))
            if t:o.write('#OUT '+t[:1500]+'\n')
E
python3 ../nb.py; wc -c ../*.txt; head -c 29000 ../A_preprocessing.txt; cat README.md environment.yml
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/br1kn5fq0.txt

Preview (first 2KB):
102540 ../A_preprocessing.txt
 17205 ../B_Fig1.txt
 66863 ../C_Fig2A_PLS.txt
 69613 ../D_Fig2BD.txt
 37854 ../D_Fig2C_native_space_analysis.txt
 80726 ../E_Fig3.txt
105738 ../F_Fig4.txt
130141 ../F_Fig4_5.txt
 28255 ../G_FigS2.txt
215417 ../Replication_data_analyses.txt
 99192 ../list.txt
 26430 ../qBOLD_fun.txt
979974 total

### [0] markdown
## import packages, define variables
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +29001 A_preprocessing.txt | head -c 29500
```

```
_T2space_brain} -f 0.3
    plotting.plot_img(T1w_T2space_brain,  bg_img =T1w_T2space, cmap='jet',display_mode='z', cut_coords = (0, 10, 20, 30, 40, 50), threshold = 1, black_bg=True, title = 'T1w_brain : ' + sub)
    
    ## coregister T1 to T2 space 
    ! epi_reg --epi={func_T1space} --t1={T1w_T2space} --t1brain={T1w_T2space_brain} --out={func_T2space}

    
    func_T2space_slice = image.index_img(func_T2space, 0) ## first volume
    plotting.plot_img(func_T2space_slice,  bg_img =T1w_T2space, cmap='jet',display_mode='z', cut_coords = (0, 10, 20, 30, 40, 50), threshold = 10000, black_bg=True, title = 'func : ' + sub)
    

### [15] code
for i, ID in enumerate(sids): #loop over subjects
    sub = "sub-p{:03d}".format(ID) # subject id, eg 'p021'
    print(sub)
    
    if ID < 56:             
        contrasts = ['calccontrol', 'memcontrol', 'calcrest']
        #contrasts = ['memcontrol']
                    
[... 515 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +58501 A_preprocessing.txt | head -c 29500
```

```
-control_space-lowres_cbf.nii.gz')
        BrMsk_CSF_nii = nib.load(BrMsk_CSF)
        BrMsk_CSF_arr = np.array(BrMsk_CSF_nii.dataobj)
        #plotting.plot_img(BrMsk_CSF_nii, cmap='jet', threshold=3, cut_coords=coords, display_mode='z',colorbar = True, vmin = -1, vmax=1, title=sub + ' mask')

        mask = BrMsk_CSF_arr>3;

        # [Hz], physiologic constant derived from literature
        # 0.85: factor for small-vessel hematocrit
        C = 4/3*267.61918*np.pi*0.264*(Hct/100)*0.85*3; # 317 Hz

        rCBV = CBV_arr/100.0; #CBV fraction, e.g. CBV_WM = 0.015
        rCBV[rCBV < 0] = 0;
        eps=2.2204e-16 #to not divide by zero
        rOEF = (R2s_Fujita / (C*rCBV+eps)) * mask

        # reasonable boundary to avoid unreasonably high hot spots
        #rOEFmax_DSC = 5*np.nanmedian(rOEF[mask]);
        rOEFmax_DSC = 5*np.nanmedian(rOEF[mask]);
        if rOEFmax_DSC < 1.5:
[... 593 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > q.py <<'E'
import json,re,collections,sys
F=[f for f in json.load(open('files.json'))['data']['snapshot']['files'] if not f['directory']]
c=collections.defaultdict(list)
for f in F:
    if 'MEGRE' in f['filename'] or 'MESE' in f['filename']:continue
    m=re.search(r'sub-([a-zA-Z]*\d+)',f['filename']); c[re.sub(r'sub-[a-zA-Z]*\d+','sub-X',f['filename'])].append((m and m[1],f['size']))
for k in sorted(c):
    if re.search(sys.argv[1],k): print(len(c[k]),round(sum(s for _,s in c[k])/1e6,1),k,' '.join(a or '' for a,_ in c[k]) if len(c[k])<41 else '')
E
v/bin/python q.py '(anat/|func/|perf/)' | grep -v json | cut -c1-420;  v/bin/python q.py 'xfm|h5|\.mat|confound|GM|percch|json' | cut -c1-330; v/bin/python - <<'E'
import json,requests
F={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
for n in ['README','CHANGES','dataset_description.json','participants.tsv']+[k for k in F if k.endswith('events.tsv')][:3]+['participants.json']:
    if n in F: print('=====',n,F[n]['urls'][0]);print(requests.get(F[n]['urls'][0]).text[:6000])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat C_Fig2A_PLS.txt | grep -v '^#OUT' | head -c 29900
```

```
40 17.3 derivatives/sub-X/anat/sub-X_BrMsk_CSF.nii p068 p067 p066 p065 p064 p063 p061 p060 p059 p058 p055 p054 p052 p051 p050 p049 p048 p047 p046 p044 p043 p040 p039 p038 p037 p036 p035 p034 p033 p032 p031 p030 p029 p028 p027 p026 p023 p021 p020 p019
28 6.1 derivatives/sub-X/anat/sub-X_BrMsk_CSF_30slices.nii.gz p054 p052 p051 p050 p049 p048 p047 p046 p044 p043 p040 p039 p038 p037 p036 p035 p034 p033 p032 p031 p030 p028 p027 p026 p023 p021 p020 p019
1 0.2 derivatives/sub-X/anat/sub-X_BrMsk_CSF_resliced.nii.gz p055
10 0.8 derivatives/sub-X/anat/sub-X_BrMsk_CSF_space-lowres.nii.gz r079 r078 r077 r076 r075 r074 r073 r072 r071 r070
40 462.1 derivatives/sub-X/anat/sub-X_desc-fmriprep_T1w.nii.gz p068 p067 p066 p065 p064 p063 p061 p060 p059 p058 p055 p054 p052 p051 p050 p049 p048 p047 p046 p044 p043 p040 p039 p038 p037 p036 p035 p034 p033 p032 p031 p030 p029 p028 p027 p026 p023 p021 p020 p019
40 207.5 derivatives/sub-X/anat/sub-X_desc-fmriprep_T1w_brain.nii.gz p068 p067 p066 p065 p064 p063 p061 p060 p059 p058 p055 p054 p052 p051 p050 p049 p048 p047 p046 p044 p043 p040 p039 p038 p037 p036 p035 p034 p033 p032 p031 p030 p029 p028 p027 p026 p023 p021 p020 p019
39 0.0 derivatives/sub-X/anat/sub-X_desc-fmriprep_T2_to_T1w.mat p068 p067 p066 p065 p064 p063 p061 p060 p059 p058 p055 p054 p052 p051 p050 p049 p048 p047 p046 p044 p043 p040 p039 p038 p037 p036 p035 p034 p033 p032 p031 p030 p028 p027 p026 p023 p021 p020 p019
40 2.1 derivatives/sub-X/anat/sub-X_desc-fmriprep_brain_mask.nii.gz p068 p067 p066 p065 p064 p063 p061 p060 p059 p058 p055 p054 p052 p051 p050 p049 p048 p047 p046 p044 p043 p040 p039 p038 p037 p036 p035 p034 p033 p032 p031 p030 p029 p028 p027 p026 p023 p021 p020 p019
40 2976.5 derivatives/sub-X/anat/sub-X_from-T1w_to-MNI152NLin6Asym_mode-image_xfm.h5 p068 p067 p066 p065 p064 p063 p061 p060 p059 p058 p055 p054 p052 p051 p050 p049 p048 p047 p046 p044 p043 p040 p039 p038 p037 p036 p035 p034 p033 p032 p031 p030 p029 p028 p027 p026 p023 p021 p020 p019
40 101.0 derivatives/
[... 318 more lines not kept]
```

```
### [0] markdown
## import packages, define variables

### [1] code
import warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
import pandas as pd # for creation of data frames
import numpy as np #
import pyls # PLS: behavioral and mean-centered
import seaborn as sns
import nibabel as nib # for loading niftis etc. as arrays
import matplotlib.pyplot as plt # for plotting data
#the output of plotting commands is displayed inline, directly below the code cell that produced it
%matplotlib inline 
import os,glob
from nilearn import plotting, input_data, image #for plotting & working with niftis

import pathlib

[... 657 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat D_Fig2BD.txt | head -c 29900; cat qBOLD_fun.txt | grep -n -A25 Fujita | head -60
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/btkl39o7o.txt

Preview (first 2KB):
### [0] markdown
## import packages

### [1] code
import netneurotools as nnt
from scipy.stats._stats_py import _chk2_asarray
import shutil

import warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
import pandas as pd # for creation of data frames
import numpy as np #
import pyls # PLS: behavioral and mean-centered
import seaborn as sns
import nibabel as nib # for loading niftis etc. as arrays
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > filt.sh <<'E'
grep -vE '^\s*$|^\s*#|^#OUT|plt\.|ax[0-9]?\.|sns\.|plotting\.|print\(|savefig|color|set_|axes|fontsize|legend|import |os\.environ|palette|linewidth|^\s*(plot|fig)' "$1" | cut -c1-260
E
bash filt.sh D_Fig2BD.txt | sed -n '60,400p' | head -c 29000
```

```
for perm in range(n_perm):
        swap = rs.random_sample(ab.shape[:-1]).argsort(axis=axis)
        reidx[0] = np.repeat(swap[..., np.newaxis], ab.shape[-1], axis=-1)
        pdiff = np.squeeze(np.diff(ab[tuple(reidx)], axis=0)).mean(axis=axis)
        permutations += np.abs(pdiff) >= abs_true
    pvals = permutations / (n_perm + 1)  # + 1 in denom accounts for true_diff
    return true_diff, pvals
def process_img(stat_img, cluster_extent, voxel_thresh=1.96, direction='both'):
    """
    Parameters
    ----------
    stat_img : Niimg_like object
        Thresholded statistical map image
    cluster_extent : int
        Minimum number of voxels required to consider a cluster
    voxel_thresh : float, optional
        Threshold to apply to `stat_img`. Use `direction` to specify the
        directionality of the threshold. If a negative number is provided a
        percentile threshold is used instead, where the percentile is
        determined by the equation `100 - voxel_thresh`. Default: 1.96
[... 322 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; bash filt.sh E_Fig3.txt | head -c 29500
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; bash filt.sh D_Fig2C_native_space_analysis.txt | head -c 22000; grep -n -A22 'def Fujita' qBOLD_fun.txt
```

```
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
%matplotlib inline 
base_path = '/root_dir/' ####
base_path = '[removed: a home directory path]/sepp/neuroenergeticslab_notebooks/erc-wp1/manuscript/' ####
data_dir = base_path + 'data/'
derivatives_dir = data_dir + 'derivatives'
raw_dir = data_dir + 'rawdata'
results_dir = base_path + 'results'
MNI_2mm_brain = derivatives_dir + '/MNI152_T1_2mm_brain.nii.gz'
coords=(-15, 0, 15, 30, 45, 60, 75, 90)
%run qBOLD_fun.ipynb
CMRO2_mode = 'corrected' ## CMRO2 CALC maps corrected for CBV changes (but MEM maps are not corrected)
CMRO2_quant = 'semi-quant'
baseline='control'
task='calc'
conds = [baseline, task]
contrast=task+baseline
if baseline == 'control' and task == 'calc':
    sids = [19, 20, 21, 23, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 43, 44, 46, 47, 48, 49, 50, 51, 52, 54, 55, 58, 59, 60, 61, 63, 64, 65, 66, 67, 68]
[... 407 more lines not kept]
```

```
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
%matplotlib inline 
base_path = '/root_dir/' ####
data_dir = base_path + 'data/'
derivatives_dir = data_dir + 'derivatives'
raw_dir = data_dir + 'rawdata'
results_dir = base_path + 'results'
MNI_2mm_brain = derivatives_dir + '/MNI152_T1_2mm_brain.nii.gz'
sids = [19, 20, 21, 23, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 43, 44, 46, 47, 48, 49, 50, 51, 52, 54, 55, 58, 59, 60, 61, 63, 64, 65, 66, 67, 68]
sids_30 = [19, 20, 21, 23, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 43, 44, 46, 47, 48, 49, 50, 51, 52, 54, 55]
sids_cbv = [58, 59, 60, 61, 63, 64, 65, 66, 67, 68]
df_participants = pd.read_csv(data_dir + '/participants.tsv',sep='\t')
coords=(-15, 0, 15, 30, 45, 60, 75, 90)
resolution = 'T2'
z_thr=2.5
parameters=['cbf','cmro2','oef', 'func', 'T2Smap', 'cbv']
df_ROI_fMRI_median_values = pd.DataFrame(columns=['ID', 'par', 'ROI', 'cond', 'median', 'mean', 'std'])
df_ROI_qBOLD_median_values = pd.DataFrame(columns=['ID', 'par', 'ROI', 'cond', 'median', 'mean', 'std', 'num_vox'])
for i, ID in enumerate(sids): #loop over subjects
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; bash filt.sh B_Fig1.txt | sed -n '20,200p' | head -c 9000; echo; echo =======2BD; grep -n -iE 'connected_regions|min_region|fus|smooth|bootstrap|concat|AU1|region' D_Fig2BD.txt | cut -c1-220 | head -90
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; bash filt.sh F_Fig4_5.txt | grep -vE 'dir_(anat|func|perf|qmri|work)|os\.path\.join\(data_dir' | awk 'length>8' | head -c 29500
```

```
for par in parameters:
    par_map = np.zeros(shape=(91,109,91,len(sids))) #shape = MNI, 4D = length(sids)
    for i, ID in enumerate(sids_30): #loop over subjects
        sub = "sub-p{:03d}".format(ID) # subject id, eg 'p021'
        sub_dir = os.path.join(data_dir, sub)
        dir_anat = os.path.join(sub_dir, 'anat')
        dir_func = os.path.join(sub_dir, 'func')
        dir_perf = os.path.join(sub_dir, 'perf')
        dir_anat_deriv = os.path.join(derivatives_dir, sub, 'anat')
        dir_func_deriv = os.path.join(derivatives_dir, sub, 'func')
        dir_perf_deriv = os.path.join(derivatives_dir, sub, 'perf')
        dir_qmri_deriv = os.path.join(derivatives_dir, sub, 'qmri')
        if par != 'T2map' and par != 'cmro2':
            par_nii =  os.path.join(dir_qmri_deriv, sub + '_task-'+cond+'_space-MNI152_'+ par +'.nii.gz')
        if par == 'T2map':
            par_nii =  os.path.join(dir_qmri_deriv, sub + '_space-MNI152_'+ par +'.nii.gz')
        if par == 'cmro2':
            par_nii =  os.path.join(dir_qmri_deriv, sub + '_task-'+cond+'_space-MNI152_desc-orig_'+ par +'.nii.gz')
        par_values = np.array(nib.load(par_nii).dataobj)
        par_map[:, :, :, i] = par_values
[... 190 more lines not kept]
```

```
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
%matplotlib inline 
base_path = '/root_dir/' ####
data_dir = base_path + 'data/'
derivatives_dir = data_dir + 'derivatives'
raw_dir = data_dir + 'rawdata'
results_dir = base_path + 'results'
MNI_2mm_brain = derivatives_dir + '/MNI152_T1_2mm_brain.nii.gz'
coords=(-15, 0, 15, 30, 45, 60, 75, 90)
%run qBOLD_fun.ipynb
CMRO2_mode = 'corrected' ## CMRO2 CALC maps corrected for CBV changes (but MEM maps are not corrected)
baseline='control'
task='calc'
conds = [baseline, task]
contrast=task+baseline
if baseline == 'control' and task == 'calc':
    sids = [19, 20, 21, 23, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 43, 44, 46, 47, 48, 49, 50, 51, 52, 54, 55, 58, 59, 60, 61, 63, 64, 65, 66, 67, 68]
else: #N=30, without p053
    sids = [19, 20, 21, 23, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 43, 44, 46, 47, 48, 49, 50, 51, 52, 54, 55]
[... 499 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; bash filt.sh G_FigS2.txt | tail -n +40 | head -c 16000; echo ======REP; grep -n -iE "davis|alpha|glasser|curve_fit|0\.7|0\.8|CBV_venous|> ?60|median_cbv|< ?-60|beta|Hct|def " Replication_data_analyses.txt | grep -v '^.*#OUT' | cut -c1-240 | head -120
```

```
masker_brain = input_data.NiftiMasker(mask_img=MNI_2mm_mask)
par_map = np.zeros(shape=(91,109,91,len(sids))) #shape = MNI, 4D = length(sids)
for i, ID in enumerate(sids): #loop over subjects
    sub = "sub-p{:03d}".format(ID) # subject id, eg 'p021'
    dir_qmri_deriv = os.path.join(derivatives_dir, sub, 'qmri')
    par_nii_task =  os.path.join(dir_qmri_deriv, sub + '_task-'+task+'_space-MNI152_cbf.nii.gz')
    par_nii_base =  os.path.join(dir_qmri_deriv, sub + '_task-'+baseline+'_space-MNI152_cbf.nii.gz')
    par_values_task = np.array(nib.load(par_nii_task).dataobj)
    par_values_base = np.array(nib.load(par_nii_base).dataobj)
    percchange = (par_values_task - par_values_base) / par_values_base * 100
    par_map[:, :, :, i] = percchange
par_map_median = np.nanmedian(par_map, axis=3)
par_map_median_nii = nib.Nifti1Image(par_map_median, (nib.load(MNI_2mm_brain).affine))
cbf_map_arr = masker_brain.fit_transform(par_map_median_nii)
cbf_map_nii = masker_brain.inverse_transform(cbf_map_arr)
nib.save(cbf_map_nii, results_dir + '/N' + N_subj + '_median_percchange_CBF_' + contrast + '.nii.gz')
percchange_CBF_nii = results_dir + '/N' + N_subj + '_median_percchange_CBF_' + contrast + '.nii.gz'
cbf_map_nii_neg = results_dir + '/N' + N_subj + '_median_percchange_CBF_negative.nii.gz'
! fslmaths {percchange_CBF_nii} -uthr {0}  {cbf_map_nii_neg}
percchange_CBF_smooth_nifti =  results_dir + '/N' + N_subj + '_median_percchange_CBF_negative_smooth.nii.gz'
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; uv pip install -q -p v/bin/python h5py isal numexpr; cat > t1.py <<'E'
import json,requests,time,io,gzip,numpy as np,h5py,nibabel as nib,sys
F={f['filename']:f for f in json.load(open('files.json'))['data']['snapshot']['files']}
def get(n):
    t=time.time();b=requests.get(F[n]['urls'][0]).content;print(n.split('/')[-1],len(b)/1e6,round(time.time()-t,2));return b
def nii(n):
    b=get(n); 
    if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
    return nib.Nifti1Image.from_bytes(b)
s='sub-p020';q=f'derivatives/{s}/qmri/{s}_';a=f'derivatives/{s}/anat/{s}_'
h=h5py.File(io.BytesIO(get(a+'from-T1w_to-MNI152NLin6Asym_mode-image_xfm.h5')))
h.visititems(lambda n,o:print(n,o, o[()] if hasattr(o,'shape') and o.size<20 else ''))
print(get(a+'desc-fmriprep_T2_to_T1w.mat').decode())
for n in [q+'task-control_space-T2_cbf.nii',q+'space-T2_T1w.nii',a+'desc-fmriprep_T1w_brain.nii.gz',q+'task-control_space-MNI152_cbf.nii.gz',q+'task-control_space-T1w_cbf.nii.gz','derivatives/task-all_space-MNI152_res-2_SNR_YEO_group_mask.nii.gz',f'derivatives/{s}/func/{s}_1stlevel_calccontrol_space-T2.nii.gz',q+'space-T2_T2map.nii',q+'task-calc_space-T2_desc-CBV_cmro2.nii.gz',q+'task-calc_space-T2_cbv.nii',a+'BrMsk_CSF.nii']:
    i=nii(n);d=np.asarray(i.dataobj);print(i.shape,i.get_data_dtype(),i.affine.round(3).tolist(),np.nanmin(d),np.nanmax(d),np.isnan(d).sum(),(d!=0).sum())
E
v/bin/python t1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '881,1135p' D_Fig2BD.txt | grep -vE '^\s*$|plotting|cut_coords'; bash filt.sh B_Fig1.txt | tail -60
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '3260,3900p' Replication_data_analyses.txt | grep -vE '^\s*$|plotting|cut_coords|plt\.|ax\.|sns\.' | cut -c1-230 | head -c 24000; sed -n '395,470p' Replication_data_analyses.txt | cut -c1-200
```

```
Fri Jan  1 20:59:16 UTC 2027
sub-p020_from-T1w_to-MNI152NLin6Asym_mode-image_xfm.h5 74.48126 0.88
HDFVersion <HDF5 dataset "HDFVersion": shape (1,), type "|O"> [b'HDF5 library version: 1.10.4']
ITKVersion <HDF5 dataset "ITKVersion": shape (1,), type "|O"> [b'5.1.0']
OSName <HDF5 dataset "OSName": shape (1,), type "|O"> [b'Linux']
OSVersion <HDF5 dataset "OSVersion": shape (1,), type "|O"> [b'4.15.0-140-generic']
TransformGroup <HDF5 group "/TransformGroup" (3 members)> 
TransformGroup/0 <HDF5 group "/TransformGroup/0" (1 members)> 
TransformGroup/0/TransformType <HDF5 dataset "TransformType": shape (1,), type "|O"> [b'CompositeTransform_float_3_3']
TransformGroup/1 <HDF5 group "/TransformGroup/1" (3 members)> 
TransformGroup/1/TransformFixedParameters <HDF5 dataset "TransformFixedParameters": shape (3,), type "<f8"> [-0.60935235 21.1609726  10.60909176]
TransformGroup/1/TransformParameters <HDF5 dataset "TransformParameters": shape (12,), type "<f4"> [ 9.5258343e-01 -5.2730687e-02  2.5792725e-02  6.1915755e-02
  9.6989560e-01  2.6249248e-01 -3.2745779e-02 -2.8642067e-01
  8.9881736e-01  2.6710567e+00 -9.4515972e+00  3.9073723e+01]
TransformGroup/1/TransformType <HDF5 dataset "TransformType": shape (1,), type "|O"> [b'AffineTransform_float_3_3']
TransformGroup/2 <HDF5 group "/TransformGroup/2" (3 members)> 
TransformGroup/2/TransformFixedParameters <HDF5 dataset "TransformFixedParameters": shape (18,), type "<f8"> [182. 218. 182.  91. 126. -72.   1.   1.   1.  -1.   0.   0.   0.  -1.
   0.   0.   0.   1.]
TransformGroup/2/TransformParameters <HDF5 dataset "TransformParameters": shape (21663096,), type "<f4"> 
TransformGroup/2/TransformType <HDF5 dataset "TransformType": shape (1,), type "|O"> [b'DisplacementFieldTransform_float_3_3']
[... 29 more lines not kept]
```

```
from nilearn import datasets, image, regions
BSR_thr = 3
cluster_size =10
coords = (-20, -10, 0,10, 20, 30, 40,  50)
if group_mask[0] == 'PLS BOLD':
    BSR_masked_BOLD_YEO = results_dir + '/N' + N_subj +'_BSR_meanPLS_func_'+contrast+ '.nii.gz'
BSR_cluster_thr = glm.threshold_stats_img(BSR_masked_BOLD_YEO, mask_img=None, alpha=0.05, threshold=BSR_thr, height_control=None, cluster_threshold=cluster_size, two_sided=True)
nib.save(BSR_cluster_thr[0],results_dir + '/N' + N_subj +'_BSR_meanPLS_BOLD_clusterBSR'+contrast+'.nii.gz')
BSR_cluster_thr_nii = results_dir + '/N' + N_subj +'_BSR_meanPLS_BOLD_clusterBSR'+contrast+'.nii.gz'
BSR_cluster_thr_nii_nib = nib.load(BSR_cluster_thr_nii)
inverse_MNI_affine = np.linalg.inv(BSR_cluster_thr_nii_nib.affine)
### [19] code
##cluster-threshold PLS BOLD mask and mask with BSR>3, do this once!
##########################################
## task-negative clusters#################
##########################################
BSR_cluster_thr_arr = np.array(BSR_cluster_thr_nii_nib.dataobj)
BSR_cluster_thr_arr[BSR_cluster_thr_arr>0] =0
PLS_nii_neg = nib.Nifti1Image(BSR_cluster_thr_arr, BSR_cluster_thr_nii_nib.affine)
if baseline == 'control':
[... 227 more lines not kept]
```

```
### [78] markdown
### store masked median values per Glasser ROI in csv file
### [79] code
## Glasser 360 ##
##########################
parameters = ['cbf', 'cbv'] #all parameter maps of interest
#parameters = ['cbf', 'cmro2'] #all parameter maps of interest
df_Glasser_qBOLD = pd.DataFrame(columns=['ID', 'par', 'cond', 'parcel','nw', 'lobe', 'mean', 'median', 'std', 'vox_count'])
## load Glasser's regional mapping 
Glasser_regions=pd.read_csv(os.path.join(replication_dir_deriv, 'Glasser_UniqueRegionList.csv'))
#conds = ['control', 'calc'] ## this only works for N=11 subject (sids_cbv)!
conds = ['control']
for i, ID in enumerate(sids): #loop over subjects
    sub = "sub-p{:03d}".format(ID) # subject id, eg 'p021'
    subj_id = "p{:03d}".format(ID) # subject id, eg 'p021'
    print(sub)
    dir_deriv = os.path.join(data_dir, 'derivatives',  sub)
    if not os.path.exists(dir_deriv):
        os.mkdir(dir_deriv)
    dir_deriv_anat = os.path.join(data_dir, 'derivatives',  sub, 'anat')
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import json,re,collections
F=[f for f in json.load(open('files.json'))['data']['snapshot']['files'] if not f['directory']]
c=collections.defaultdict(list)
for f in F:
    m=re.match(r'derivatives/sub-([a-z]+\d+)/(qmri|func)/(.*)',f['filename'])
    if m: c[re.sub(r'sub-[a-zA-Z]*\d+','sub-X',m[3])].append(m[1])
P=[f'p{i:03d}' for i in [19,20,21,23,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,43,44,46,47,48,49,50,51,52,54,55,58,59,60,61,63,64,65,66,67,68]]
P30=P[:30]
for k,v in sorted(c.items()):
    if 'json' in k: continue
    if len(v)<4: print(k,v)
    elif len(v)<40 and len(v)>22: 
        ref=P if len(v)>30 else P30
        print(k,len(v),'missing',sorted(set(ref)-set(v)), 'extra',sorted(set(v)-set(ref)))
# duplicates by checksum
d=collections.defaultdict(list)
for f in F:
    if f['size']>20000 and 'nii' in f['filename']: d[f['id']].append(f['filename'])
n=0
for k,v in d.items():
    if len(v)>1:
        n+=1
        if n<60: print('DUP',v)
print(n)
E
date -u
```

```
sub-X_1stlevel_calccontrol_space-T2.nii.gz 39 missing ['p067'] extra []
sub-X_1stlevel_calcrest_space-T2.nii.gz 30 missing [] extra []
sub-X_1stlevel_memcontrol_space-T2.nii.gz 30 missing [] extra []
sub-X_space-T2_GM.nii 23 missing ['p019', 'p020', 'p021', 'p023', 'p026', 'p027', 'p028', 'p030', 'p031', 'p032', 'p033', 'p034', 'p035', 'p036', 'p037', 'p038', 'p039'] extra ['p058', 'p059', 'p060', 'p061', 'p063', 'p064', 'p065', 'p066', 'p067', 'p068']
sub-X_space-T2_GM_mask.nii.gz ['p029']
sub-X_space-T2_R2prime_mask.nii.gz ['p029']
sub-X_space-T2_T1w_brain.nii.gz ['p029']
sub-X_space-T2_T2Smap_mask.nii.gz ['p029']
sub-X_space-T2_T2map_mask.nii.gz ['p029']
sub-X_space-T2_T2map_qBmasked.nii.gz ['p029']
sub-X_space-T2_cbf_mask.nii.gz ['p029']
sub-X_space-T2_oef_mask.nii.gz ['p029']
sub-X_task-all_space-MNI152-lowres_desc-preproc_bold.nii.gz ['r075']
sub-X_task-all_space-T2_desc-preproc_bold.nii.gz 39 missing ['p067'] extra []
sub-X_task-calc_T1w-space_R2prime.nii.gz ['p020', 'p019']
sub-X_task-calc_T1w-space_T2Smap.nii.gz ['p020', 'p019']
sub-X_task-calc_T1w-space_cbv.nii.gz ['p020', 'p019']
sub-X_task-calc_T1w-space_oef.nii.gz ['p020', 'p019']
sub-X_task-calc_acq-pd_asl.nii.gz 35 missing ['p019', 'p020', 'p021', 'p023', 'p049'] extra []
sub-X_task-calc_base-control_space-MNI152_desc-semi-quant-corrected_cmro2.nii.gz ['p029']
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > dup2.py <<'E'
import json,collections,io,gzip,requests,numpy as np,nibabel as nib
F=[f for f in json.load(open('files.json'))['data']['snapshot']['files'] if not f['directory']]
U={f['filename']:f for f in F}
d=collections.defaultdict(list)
for f in F:
    if f['size']>20000 and 'nii' in f['filename']: d[f['id']].append(f['filename'])
s=[v for v in d.values() if len(v)>1 and not any('space-T2_T1w' in x for x in v) and not 'sub-r07' in v[0]]
for v in s[-25:]: print([x.replace('derivatives/','') for x in v])
def nii(n):
    b=requests.get(U[n]['urls'][0]).content
    if b[:2]==b'\x1f\x8b': b=gzip.decompress(b)
    i=nib.Nifti1Image.from_bytes(b); return i,np.nan_to_num(np.asarray(i.dataobj,float))
for r in ['r070','r074','r075','r079']:
    p=f'derivatives/sub-{r}/qmri/sub-{r}_'
    M={}
    for c in ['control','calc']:
        for k in ['cbf','R2prime','cbv','oef','cmro2']: i,M[c,k]=nii(p+f'task-{c}_space-lowres_{k}.nii.gz')
    for k in ['oef','cmro2']: _,M['semi',k]=nii(p+f'task-calc_base-control_space-lowres_desc-semi-quant_{k}.nii.gz')
    _,M['x','bold']=nii(f'derivatives/sub-{r}/func/sub-{r}_task-calccontrol_space-lowres_BOLD_percchange.nii.gz')
    m=(M['control','oef']>0.05)&(M['control','oef']<1)&(M['control','cbf']>10)
    print(r,i.shape,i.affine.round(2)[:3].tolist(),m.sum(),{k:round(float(np.median(v[m])),3) for k,v in M.items()})
    Ca=.334*38*55.6*.98
    for c in ['control','calc']:
        x=M[c,'cmro2'][m]/(M[c,'oef'][m]*Ca/100/.75); 
        print('  CBF implied by cmro2/oef',c,np.nanmedian(x),'vs stored cbf r',np.corrcoef(x[np.isfinite(x)],M[c,'cbf'][m][np.isfinite(x)])[0,1], 'r with control cbf',np.corrcoef(x[np.isfinite(x)],M['control','cbf'][m][np.isfinite(x)])[0,1])
    C=4/3*267.61918*np.pi*.264*.38*.85*3
    o=M['control','R2prime'][m]/(C*M['control','cbv'][m]/100); ok=np.isfinite(o)&(o<2); print('  oef recomputed med',np.median(o[ok]),np.corrcoef(o[ok],M['control','oef'][m][ok])[0,1])
    rs=M['control','R2prime'][m]-M['x','bold'][m]/3; o=rs/(C*M['calc','cbv'][m]/100);ok=np.isfinite(o)&(o<2);print('  semi oef',np.median(o[ok]),np.corrcoef(o[ok],M['semi','oef'][m][ok])[0,1])
    x=M['semi','cmro2'][m]/(M['semi','oef'][m]*Ca/100/.75);ok=np.isfinite(x);print('  CBF implied semi',np.median(x[ok]),np.corrcoef(x[ok],M['control','cbf'][m][ok])[0,1],np.corrcoef(x[ok],M['calc','cbf'][m][ok])[0,1])
E
v/bin/python dup2.py
```

```
/tmp/claude-1001/w/dup2.py:29: RuntimeWarning: invalid value encountered in divide
  x=M['semi','cmro2'][m]/(M['semi','oef'][m]*Ca/100/.75);ok=np.isfinite(x);print('  CBF implied semi',np.median(x[ok]),np.corrcoef(x[ok],M['control','cbf'][m][ok])[0,1],np.corrcoef(x[ok],M['calc','cbf'][m][ok])[0,1])
/tmp/claude-1001/w/dup2.py:24: RuntimeWarning: invalid value encountered in divide
  x=M[c,'cmro2'][m]/(M[c,'oef'][m]*Ca/100/.75);
/tmp/claude-1001/w/dup2.py:27: RuntimeWarning: divide by zero encountered in divide
  o=M['control','R2prime'][m]/(C*M['control','cbv'][m]/100); ok=np.isfinite(o)&(o<2); print('  oef recomputed med',np.median(o[ok]),np.corrcoef(o[ok],M['control','oef'][m][ok])[0,1])
/tmp/claude-1001/w/dup2.py:28: RuntimeWarning: divide by zero encountered in divide
  rs=M['control','R2prime'][m]-M['x','bold'][m]/3; o=rs/(C*M['calc','cbv'][m]/100);ok=np.isfinite(o)&(o<2);print('  semi oef',np.median(o[ok]),np.corrcoef(o[ok],M['semi','oef'][m][ok])[0,1])
['sub-p026/qmri/sub-p026_task-control_acq-epi_asl.nii.gz', 'sub-p026/perf/sub-p026_task-control_acq-epi_asl.nii.gz']
['sub-p026/qmri/sub-p026_task-mem_acq-epi_asl.nii.gz', 'sub-p026/perf/sub-p026_task-mem_acq-epi_asl.nii.gz']
['sub-p026/qmri/sub-p026_task-rest_acq-epi_asl.nii.gz', 'sub-p026/perf/sub-p026_task-rest_acq-epi_asl.nii.gz']
['sub-p021/qmri/sub-p021_task-calc_space-T2_cbf.nii', 'sub-p021/perf/sub-021_task-calc_space-T2_cbf.nii']
['sub-p021/qmri/sub-p021_task-control_space-T2_cbf.nii', 'sub-p021/perf/sub-021_task-control_space-T2_cbf.nii']
['sub-p021/qmri/sub-p021_task-mem_space-T2_cbf.nii', 'sub-p021/perf/sub-021_task-mem_space-T2_cbf.nii']
['sub-p021/qmri/sub-p021_task-rest_space-T2_cbf.nii', 'sub-p021/perf/sub-021_task-rest_space-T2_cbf.nii']
['sub-p020/qmri/sub-p020_task-calc_T1w-space_R2prime.nii.gz', 'sub-p020/qmri/sub-p020_task-calc_space-T1w_R2prime.nii.gz']
['sub-p020/qmri/sub-p020_task-calc_T1w-space_T2Smap.nii.gz', 'sub-p020/qmri/sub-p020_task-calc_space-T1w_T2Smap.nii.gz']
['sub-p020/qmri/su
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; mkdir -p entries/epp-2025; cat > entries/epp-2025/epp.py <<'E'
"""Loading and measures for Epp et al. (2025) on OpenNeuro ds004873, snapshot 2.0.7.

Everything is read into memory from the pinned S3 object versions that OpenNeuro's API lists
for the snapshot. Nothing is written to disk.

Where the parameters come from
------------------------------
Letters A to I are the shared methods in the opening comment of claims/epp-2025.yaml. "code" is
https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit 1b22c2c, which the
paper links.

- Volumes of each condition: 20 volumes per block after the first 5 or 6 (Methods, PLS analysis;
  the index lists are those of the preprocessing notebook, cells 15 and 19).
- CBF / 0.75, CMRO2 and OEF formulas, R2' from BOLD (equation 4): methods D and E, preprocessing
  notebook cell 23.
- T2 space to MNI: FLIRT matrix (T2 to T1w, trilinear onto the 1 mm T1w grid), then the fMRIPrep
  transform (linear), as in preprocessing notebook cell 27. `Warp` repeats these two steps at the
  voxels of the group mask only.
- Mean-centred PLS: the arithmetic of the pyls package (github.com/rmarkello/pyls) for one group and
  two conditions, where it reduces to the mean paired difference (see `PLS`).
- 6-connected clusters: nilearn.glm.threshold_stats_img, which the code calls.
"""
import gzip
import io
import json
import re
import threading
import time
import zlib

import h5py
import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage, stats

DATASET, TAG = "ds004873", "2.0.7"
API = "https://openneuro.org/crn/graphql"
P40 = ["p%03d" % i for i in (19, 20, 21, 23, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38,
                             39, 40, 43, 44, 46, 47, 48, 49, 50, 51, 52, 54, 55, 58, 59, 60, 61,
                             63, 64, 65, 66, 67, 68)]
P30, P10 = P40[:30], P40[30:]
REPL = ["r%03d" % i for i in range(70, 80)]
CTRLSTUDY = ["dp%03d" % i for i in range(7, 25)]
MASK = "derivatives/task-all_space-MNI152_res-2_SNR_YEO_group_mask.nii.gz"
NETS = ["VIS", "SMN", "DAN", "VAN", "FPN", "DMN"]
TE = 0.030          # s, Methods, MRI acquisition parameters
CBF_CODE, CBF_TEXT = 1 / 0.75, 1.25   # method E


def blocks(starts):
    return np.concatenate([np.arange(s, s + 20) for s in starts])


# volumes of each condition, first 6 s (5 volumes) of each block left out (code, cells 15 and 19)
VOL4 = dict(rest=blocks([5, 130, 230, 330]), control=blocks([80, 205, 280, 355]),
            calc=blocks([55, 155, 255, 305]), mem=blocks([30, 105, 180, 380]))
VOL2 = dict(control=blocks([5, 55, 105, 155]), calc=blocks([30, 80, 130, 180]))


def vols(sub):
    return VOL4 if int(re.sub(r"\D", "", sub)) < 56 else VOL2


def seed(claim, k=0):
    return zlib.crc32(f"epp-2025/{claim}".encode()) + k


# ---------------------------------------------------------------- files
_files, _local = {}, threading.local()


def session():
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
    return _local.s


def listing(tag=TAG):
    if tag not in _files:
        q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true)'
             '{filename size annexed directory id urls}}}' % (DATASET, tag))
        for k in range(5):
            try:
                r = requests.post(API, json={"query": q}, timeout=300)
                r.raise_for_status()
                fs = r.json()["data"]["snapshot"]["files"]
                break
            except Exception:
                if k == 4:
                    raise
                time.sleep(5 * (k + 1))
        _files[tag] = {f["filename"]: f for f in fs if not f["directory"]}
    return _files[tag]


def has(name):
    return name in listing()


def fetch(name):
    url = listing()[name]["urls"][0]
    for k in range(5):
        try:
            r = session().get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except Exception:
            if k == 4:
                raise
            time.sleep(3 * (k + 1))


def table(name):
    return pd.read_csv(io.BytesIO(fetch(name)), sep="\t")


def nii(name):
    """(array as float32 with NaN kept, affine, zooms)"""
    b = fetch(name)
    if b[:2] == b"\x1f\x8b":
        b = gzip.decompress(b)
    i = nib.Nifti1Image.from_bytes(b)
    return np.asarray(i.dataobj, np.float32), i.affine, np.array(i.header.get_zooms()[:3], float)


def first(*names):
    for n in names:
        if has(n):
            return n
    raise KeyError(names[0])


def qmri(sub, rest):
    b = f"derivatives/sub-{sub}/qmri/sub-{sub}_{rest}"
    return first(b + ".nii", b + ".nii.gz")


def stream4d(name, chunk=20):
    """Read a 4D gzipped NIfTI volume by volume: yields (first index, array x,y,z,t)."""
    for k in range(4):
        try:
            r = session().get(listing()[name]["urls"][0], stream=True, timeout=120)
            r.raise_for_status()
            break
        except Exception:
            if k == 3:
                raise
            time.sleep(5)
    r.raw.decode_content = False
    g = gzip.GzipFile(fileobj=io.BufferedReader(r.raw, 2 ** 22))
    head = g.read(352)
    h = nib.Nifti1Header(head[:348])
    off = int(h["vox_offset"])
    if off > 352:
        g.read(off - 352)
    shape, dt = h.get_data_shape(), h.get_data_dtype()
    slope, inter = h.get_slope_inter()
    nv = int(np.prod(shape[:3]))
    yield h, shape
    t = 0
    while t < shape[3]:
        n = min(chunk, shape[3] - t)
        buf = g.read(nv * n * dt.itemsize)
        a = np.frombuffer(buf, dt).reshape((*shape[:3], n), order="F")
        if slope is not None and (slope != 1 or inter != 0):
            a = a * np.float32(slope) + np.float32(inter or 0)
        yield t, np.asarray(a, np.float32)
        t += n


# ---------------------------------------------------------------- group mask and MNI grid
class Grid:
    """The group mask on the 2 mm MNI grid, in the orientation of the BOLD and parameter maps."""

    def __init__(self):
        m, aff, _ = nii(MASK)
        if aff[0, 0] < 0:          # the mask is stored with x reversed
            m = m[::-1]
            aff = aff.copy()
            aff[0, 3] = aff[0, 3] + aff[0, 0] * (m.shape[0] - 1)
            aff[0, 0] = -aff[0, 0]
        self.mask, self.affine, self.shape = m > 0.5, aff, m.shape
        self.ijk = np.argwhere(self.mask)
        self.xyz = nib.affines.apply_affine(aff, self.ijk)
        self.n = len(self.ijk)
        self.net = np.zeros(self.n, int)
        for k, n in enumerate(NETS, 1):
            self.net[self.load(
                f"derivatives/Yeo2011_7Networks_MNI152_FreeSurferConformed2mm_MNI_{n}.nii.gz",
                order=0) > 0.5] = k

    def orient(self, a, aff):
        """Bring a map on the same grid to this orientation."""
        if aff[0, 0] < 0:
            a = a[::-1]
            x0 = aff[0, 3] + aff[0, 0] * (a.shape[0] - 1)
        else:
            x0 = aff[0, 3]
        assert a.shape[:3] == self.shape and abs(x0 - self.affine[0, 3]) < 0.1, (a.shape, x0)
        return a

    def load(self, name, order=None):
        a, aff, _ = nii(name)
        if a.shape[:3] == self.shape and abs(abs(aff[0, 0]) - 2) < 1e-3:
            return self.orient(a, aff)[self.mask]
        return self.sample(a, aff, 0 if order == 0 else 1)

    def sample(self, a, aff, order=1):
        v = nib.affines.apply_affine(np.linalg.inv(aff), self.xyz)
        return ndimage.map_coordinates(np.nan_to_num(a), v.T, order=order, mode="constant")

    def vol(self, v, fill=0.0):
        o = np.full(self.shape, fill, np.float32)
        o[self.mask] = v
        return o


# ---------------------------------------------------------------- T2 space to MNI
def fsl_vox2mm(affine, zooms, shape):
    """FSL's own mm coordinates of a voxel: scaled voxels, x reversed if the affine is not
    left-handed (positive determinant)."""
    m = np.diag([*zooms, 1.0])
    if np.linalg.det(affine[:3, :3]) > 0:
        m[0, 0], m[0, 3] = -zooms[0], zooms[0] * (shape[0] - 1)
    return m


def trilinear(a, v):
    return ndimage.map_coordinates(a, v.T, order=1, mode="constant", cval=0.0, prefilter=False)


class Warp:
    """T2-space maps of one subject at the group-mask voxels: trilinear onto the 1 mm T1w grid
    (flirt -applyxfm), then linear at the points the fMRIPrep transform gives (ants)."""

    def __init__(self, sub, grid, t2aff, t2zoom, t2shape, mat=None):
        d = f"derivatives/sub-{sub}/anat/sub-{sub}_"
        name = d + "desc-fmriprep_T2_to_T1w.mat"
        if mat is None:
            mat = np.loadtxt(io.StringIO(fetch(name).decode()))
        b = fetch(d + "desc-fmriprep_brain_mask.nii.gz")
        i = nib.Nifti1Image.from_bytes(gzip.decompress(b))
        t1aff, t1shape = i.affine, i.shape
        t1zoom = np.array(i.header.get_zooms()[:3], float)
        self.t1 = (t1aff, t1zoom, t1shape)
        pts = self.mni_to_t1(fetch(d + "from-T1w_to-MNI152NLin6Asym_mode-image_xfm.h5"), grid.xyz)
        v1 = nib.affines.apply_affine(np.linalg.inv(t1aff), pts)
        self.v1 = v1
        base = np.floor(v1).astype(int)
        f = v1 - base
        self.w, self.v2 = [], []
        t1_to_t2 = (np.linalg.inv(fsl_vox2mm(t2aff, t2zoom, t2shape)) @ np.linalg.inv(mat)
                    @ fsl_vox2mm(t1aff, t1zoom, t1shape))
        for c in np.ndindex(2, 2, 2):
            c = np.array(c)
            inside = np.all((base + c >= 0) & (base + c < t1shape), 1)
            self.w.append(np.prod(np.where(c, f, 1 - f), 1) * inside)
            self.v2.append(nib.affines.apply_affine(t1_to_t2, base + c))

    @staticmethod
    def mni_to_t1(raw, xyz):
        h = h5py.File(io.BytesIO(raw), "r")["TransformGroup"]
        p = xyz * [-1, -1, 1]                       # RAS to LPS
        for k in sorted(h, key=int)[::-1]:          # ITK applies the last transform first
            kind = h[k]["TransformType"][0].decode()
            if kind.startswith("Displacement"):
                fx, par = h[k]["TransformFixedParameters"][:], h[k]["TransformParameters"][:]
                size = fx[:3].astype(int)
                org, sp, dr = fx[3:6], fx[6:9], fx[9:18].reshape(3, 3)
                disp = par.reshape(*size[::-1], 3)
                v = (p - org) @ np.linalg.inv(dr).T / sp
                p = p + np.stack([ndimage.map_coordinates(disp[..., c], v[:, ::-1].T, order=1,
                                                          mode="nearest") for c in range(3)], 1)
            elif kind.startswith(("Affine", "MatrixOffset", "Euler", "Rigid")):
                a, c = h[k]["TransformParameters"][:], h[k]["TransformFixedParameters"][:3]
                A, t = a[:9].reshape(3, 3), a[9:12]
                p = (p - c) @ A.T + t + c
        return p * [-1, -1, 1]

    def __call__(self, a):
        a = np.nan_to_num(np.asarray(a, np.float32))
        return sum(w * trilinear(a, v) for w, v in zip(self.w, self.v2)).astype(np.float32)


# ---------------------------------------------------------------- PLS
class PLS:
    """Mean-centred PLS for one group and two conditions.

    pyls centres the two condition means on their average and decomposes the 2 x voxels matrix.
    That matrix has rank one: the voxel weights of the first latent variable are the mean paired
    difference d (task minus baseline), its singular value is |d|/sqrt(2). A permutation swaps the
    two conditions within subjects; p = (1 + number of permuted singular values at least as large)
    / (1 + permutations). A bootstrap resamples subjects, aligns the sign, and the bootstrap ratio
    is d over the bootstrap standard error. Signed so that positive means task above baseline."""

    def __init__(self, diff, rng, n_perm=3000, n_boot=3000):
        D = np.asarray(diff, np.float32)
        n = len(D)
        self.d = D.mean(0)
        G = (D.astype(np.float64) @ D.T.astype(np.float64)) / n ** 2
        s = rng.choice([-1.0, 1.0], (n_perm, n))
        self.sv = np.sqrt(np.einsum("ij,jk,ik->i", s, G, s) / 2)
        self.s0 = np.sqrt(G.sum() / 2)
        self.p = (1 + np.sum(self.sv >= self.s0 * (1 - 1e-12))) / (1 + n_perm)
        su = np.zeros(D.shape[1])
        sq = np.zeros(D.shape[1])
        for k in range(0, n_boot, 500):
            m = min(500, n_boot - k)
            w = rng.multinomial(n, np.full(n, 1 / n), m).astype(np.float32) / n
            b = w @ D
            b *= np.sign(b @ self.d)[:, None]
            su += b.sum(0, dtype=np.float64)
            sq += (b.astype(np.float64) ** 2).sum(0)
        se = np.sqrt(np.abs(sq - su ** 2 / n_boot) / (n_boot - 1))
        with np.errstate(divide="ignore", invalid="ignore"):
            self.bsr = np.where(se > 0, self.d / se, 0.0)


def clusters(grid, stat, thr, minvox):
    """+1 and -1 where stat is beyond +-thr in 6-connected clusters of more than minvox voxels."""
    out = np.zeros(grid.n, int)
    for s in (1, -1):
        lab, n = ndimage.label(grid.vol(s * stat > thr) > 0)
        size = np.bincount(lab.ravel())
        keep = size > minvox
        keep[0] = False
        out[keep[lab][grid.mask]] = s
    return out


def pct(task, base):
    with np.errstate(divide="ignore", invalid="ignore"):
        x = (task - base) / base * 100
    x[~np.isfinite(x)] = np.nan
    return x


def nmed(a, axis=0):
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return np.nanmedian(a, axis)
E
cat > $TMPDIR/w/t2.py <<'E'
import sys,time,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
g=Grid();print(g.n,[(n,(g.net==k).sum()) for k,n in enumerate(['none']+NETS)])
for s in ['p020','p058']:
    t=time.time();a,aff,z=nii(qmri(s,'task-control_space-T2_cbf'));w=Warp(s,g,aff,z,a.shape);print('warp',time.time()-t)
    for p in ['cbf','R2prime','oef','T2Smap','cbv']:
        t=time.time();a,_,_=nii(qmri(s,f'task-control_space-T2_{p}'));x=w(a);y=g.load(qmri(s,f'task-control_space-MNI152_{p}'));print(s,p,np.corrcoef(x,y)[0,1],np.abs(x-y).max(),np.median(np.abs(x-y)),np.median(y),time.time()-t)
E
cd $TMPDIR/w && v/bin/python t2.py
```

```
62165 [('none', np.int64(4220)), ('VIS', np.int64(10617)), ('SMN', np.int64(8555)), ('DAN', np.int64(7862)), ('VAN', np.int64(6923)), ('FPN', np.int64(9859)), ('DMN', np.int64(14129))]
warp 1.631748914718628
p020 cbf 0.9999999968726624 0.01952362 0.00038146973 38.657616 0.17727947235107422
p020 R2prime 0.999999996246294 0.0070610046 6.636977e-05 5.5231414 0.2094259262084961
p020 oef 0.9999999947499634 0.00056016445 7.748604e-06 0.34676415 0.226332426071167
p020 T2Smap 0.999999994958506 0.03024292 0.00039672852 52.99597 0.20543932914733887
p020 cbv 0.9999999933963529 0.006023407 0.000101566315 4.9003425 0.18368816375732422
warp 1.5748169422149658
p058 cbf 0.9999999933196709 0.015113831 0.00045776367 37.45878 0.17003345489501953
p058 R2prime 0.9999999935293176 0.006504059 0.0001077652 6.4531803 0.2626357078552246
p058 oef 0.9999999912504136 0.000644207 1.0818243e-05 0.3670859 0.2404460906982422
p058 T2Smap 0.999999986020388 0.025215149 0.0005569458 51.763954 0.22211647033691406
p058 cbv 0.9999999897015693 0.005865097 0.0001449585 5.354563 0.24431133270263672
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t3.py <<'E'
import sys,time,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
from concurrent.futures import ThreadPoolExecutor
def one(s):
    o=[s]
    for c in ['calccontrol','calcrest','memcontrol']:
        n=f'derivatives/sub-{s}/func/sub-{s}_1stlevel_{c}_space-T2.nii.gz'
        if has(n):
            a,_,_=nii(n); o+=[c,round(float(np.nanmin(a)),2),round(float(np.nanmax(a)),2),int((a!=0).sum()),int((a>2.5).sum())]
    return o
with ThreadPoolExecutor(8) as ex:
    for r in ex.map(one,P40): print(r)
ev={}
for s in P40+REPL+['p022','p067']:
    n=f'sub-{s}/func/sub-{s}_task-all_events.tsv'
    ev.setdefault(tuple(table(n).astype(str).agg(','.join,axis=1)) if has(n) else 'missing',[]).append(s)
for k,v in ev.items(): print(v,k)
for s in ['dp007','dp015','dp021']:
    for t in ['localizer','longblock']:
        n=f'sub-{s}/func/sub-{s}_task-{t}_events.tsv'
        if has(n): print(s,t,table(n).to_string())
for n in ['sub-p020/func/sub-p020_task-all_bold.json','sub-dp007/func/sub-dp007_task-longblock_bold.json','derivatives/sub-p030/qmri/sub-p030_task-calc_acq-epi_asl.json','derivatives/sub-p030/qmri/sub-p030_task-calc_acq-pd_asl.json']: print(n,fetch(n).decode()[:1500])
for n in ['derivatives/sub-p020/func/sub-p020_task-all_space-T2_desc-preproc_bold.nii.gz','derivatives/sub-p020/func/sub-p020task-all_space-MNI152_res-2_desc-preproc_bold.nii.gz','sub-dp007/func/sub-dp007_task-longblock_bold.nii.gz','derivatives/sub-p030/qmri/sub-p030_task-calc_acq-epi_asl.nii.gz','derivatives/sub-r070/func/sub-r070_task-locmem_space-lowres_desc-preproc_bold.nii.gz']:
    t=time.time();g=stream4d(n);h,sh=next(g);k=0
    for t0,a in g:k+=a.shape[3]
    print(n,sh,h.get_data_dtype(),h.get_zooms(),h.get_best_affine().round(2)[:3].tolist(),round(time.time()-t,1),'s')
E
cd $TMPDIR/w && v/bin/python t3.py
```

```
['p019', 'calccontrol', 0.0, 8.06, 11820, 4715, 'calcrest', 0.0, 13.19, 27477, 14596, 'memcontrol', 0.0, 7.75, 12662, 4834]
['p020', 'calccontrol', 0.0, 10.66, 10864, 4093, 'calcrest', 0.0, 14.04, 22386, 11043, 'memcontrol', 0.0, 9.66, 31614, 12869]
['p021', 'calccontrol', 0.0, 8.93, 9856, 3780, 'calcrest', 0.0, 11.44, 20014, 10238, 'memcontrol', 0.0, 8.32, 6571, 2436]
['p023', 'calccontrol', 0.0, 13.1, 36999, 22461, 'calcrest', 0.0, 15.8, 44940, 27360, 'memcontrol', 0.0, 9.99, 10826, 4853]
['p026', 'calccontrol', 0.0, 11.28, 27701, 12418, 'calcrest', 0.0, 13.37, 28555, 14950, 'memcontrol', 0.0, 7.63, 15086, 5789]
['p027', 'calccontrol', 0.0, 14.38, 49479, 23471, 'calcrest', 0.0, 13.82, 49662, 28111, 'memcontrol', 0.0, 8.72, 13139, 5601]
['p028', 'calccontrol', 0.0, 13.65, 39462, 22184, 'calcrest', 0.0, 14.31, 42171, 23327, 'memcontrol', 0.0, 7.06, 6349, 2511]
['p029', 'calccontrol', 0.0, 9.3, 24172, 11718, 'calcrest', 0.0, 14.58, 28210, 15923, 'memcontrol', 0.0, 6.93, 8097, 2849]
['p030', 'calccontrol', 0.0, 8.42, 10027, 4098, 'calcrest', 0.0, 13.22, 18441, 9123, 'memcontrol', 0.0, 8.48, 14860, 6581]
['p031', 'calccontrol', 0.0, 13.17, 33070, 17066, 'calcrest', 0.0, 15.98, 38991, 23167, 'memcontrol', 0.0, 7.62, 14639, 6026]
['p032', 'calccontrol', 0.0, 11.28, 26052, 11703, 'calcrest', 0.0, 13.7, 30730, 14280, 'memcontrol', 0.0, 10.85, 7832, 2686]
['p033', 'calccontrol', 0.0, 10.61, 13180, 6193, 'calcrest', 0.0, 13.28, 21136, 11326, 'memcontrol', 0.0, 8.91, 6209, 2436]
['p034', 'calccontrol', 0.0, 15.13, 40362, 22270, 'calcrest', 0.0, 14.3, 42680, 24247, 'memcontrol', 0.0, 12.39, 6703, 2215]
['p035', 'calccontrol', 0.0, 8.66, 10345, 4352, 'calcrest', 0.0, 14.52, 24524, 14035, 'memcontrol', 0.0, 6.12, 5220, 2032]
['p036', 'calccontrol', 0.0, 13.68, 50252, 26881, 'calcrest', 0.0, 12.68, 47338, 26441, 'memcontrol', 0.0, 10.78, 17288, 8117]
['p037', 'calccontrol', 0.0, 9.49, 29516, 12935, 'calcrest', 0.0, 11.51, 40365, 20031, 'memcontrol', 0.0, 8.18, 7953, 2809]
['p038'
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> ~/work/encore-registry/encore-registry/entries/epp-2025/epp.py <<'E'


# ---------------------------------------------------------------- semi-quantitative CMRO2
def oef_const(hct):
    return 4 / 3 * 267.61918 * np.pi * 0.264 * (hct / 100) * 0.85 * 3    # code, cell 23


def semi(r2base, bold, cbv, cbf, brmask, hct, o2):
    """OEF and CMRO2 of a task from baseline R2', BOLD change in percent and the task's CBV and CBF
    (equations 2 to 4; caps as in the preprocessing notebook, cell 23). CBF as stored."""
    r2 = np.nan_to_num(r2base - bold / 100 / TE)
    oef = r2 / (oef_const(hct) * np.maximum(cbv, 0) / 100 + 2.2204e-16) * brmask
    cap = max(1.5, 5 * np.nanmedian(oef[brmask]))
    oef = np.where(np.abs(oef) > cap, cap, oef) * brmask
    ca = 0.334 * hct * 55.6 * o2 / 100
    return oef, cbf / 0.75 * oef * ca / 100 * brmask


# ---------------------------------------------------------------- first-level GLM
def glover(tr, over=16, length=32.0):
    t = np.arange(0, length, tr / over)
    def g(d, u):
        return stats.gamma.pdf(t, d / u, scale=u)
    h = g(6, 0.9 * 1.0) * 0 + stats.gamma.pdf(t, 6 / 0.9, scale=0.9) - 0.35 * stats.gamma.pdf(
        t, 12 / 0.9, scale=0.9)
    return h / h.sum()


def design(onsets, n, tr=1.2, over=16, cutoff=100.0):
    """Block regressors (dict name -> list of (onset, duration)) convolved with Glover's HRF, and a
    cosine basis for the 100 s high-pass filter (Methods, General linear modeling)."""
    h, X, names = glover(tr, over), [], []
    for k, ev in onsets.items():
        u = np.zeros(n * over)
        for o, d in ev:
            u[int(round(o / tr * over)):int(round((o + d) / tr * over))] = 1
        X.append(np.convolve(u, h)[:n * over][::over])
        names.append(k)
    nc = int(np.floor(2 * n * tr / cutoff))
    k = np.arange(1, nc + 1)
    C = np.cos(np.pi / n * (np.arange(n)[:, None] + 0.5) * k)
    return np.column_stack(X), names, np.column_stack([C, np.ones(n)])


def glm(Y, X, contrasts):
    """Least squares with one AR(1) coefficient per voxel, rounded to 0.05 (as nilearn does by
    default to 0.01). Y is time x voxels. Returns {name: (effect, z)}."""
    n, p = X.shape
    pin = np.linalg.pinv(X)
    R = Y - X @ (pin @ Y)
    den = np.einsum("ij,ij->j", R, R)
    with np.errstate(divide="ignore", invalid="ignore"):
        rho = np.nan_to_num(np.einsum("ij,ij->j", R[1:], R[:-1]) / den)
    rho = np.clip(np.round(rho / 0.05) * 0.05, -0.5, 0.95)
    out = {k: (np.zeros(Y.shape[1], np.float32), np.zeros(Y.shape[1], np.float32))
           for k in contrasts}
    for r in np.unique(rho):
        j = rho == r
        W = lambda A: np.vstack([A[:1], A[1:] - r * A[:-1]])
        Xw, Yw = W(X), W(Y[:, j])
        XtX = np.linalg.inv(Xw.T @ Xw)
        B = XtX @ (Xw.T @ Yw)
        E = Yw - Xw @ B
        df = n - np.linalg.matrix_rank(Xw)
        s2 = np.einsum("ij,ij->j", E, E) / df
        for k, c in contrasts.items():
            e = c @ B
            with np.errstate(divide="ignore", invalid="ignore"):
                t = e / np.sqrt(s2 * (c @ XtX @ c))
            t = np.nan_to_num(t)
            z = np.sign(t) * stats.norm.isf(np.maximum(stats.t.sf(np.abs(t), df), 1e-300))
            out[k][0][j], out[k][1][j] = e, z
    return out


def events(sub):
    """Task blocks as (onset, duration); sub-p028 has no events file and takes the order that the
    29 other subjects with four conditions share, which is also the one in the code."""
    n = f"sub-{sub}/func/sub-{sub}_task-all_events.tsv"
    if not has(n):
        n = "sub-p027/func/sub-p027_task-all_events.tsv"
    e = table(n)
    return {k: list(zip(g.onset, g.duration)) for k, g in e.groupby("trial_type")}


def smooth_mask(vol, sig, mask):
    return ndimage.gaussian_filter(np.nan_to_num(vol), sig, truncate=3)[mask]


def contrasts_for(names, extra):
    c = {}
    def v(**k):
        w = np.zeros(len(names) + extra)
        for a, b in k.items():
            w[names.index(a)] = b
        return w
    c["calccontrol"] = v(calc=1)          # CTRL blocks are not modelled: the implicit baseline
    if "mem" in names:
        c["memcontrol"] = v(mem=1)
        c["calcrest"] = v(calc=1, rest=-1)
    return c


def run_glm(Ys, sub, confounds):
    X, names, N = design(events(sub), len(Ys))
    C = np.column_stack(confounds)
    C = (C - C.mean(0)) / (C.std(0) + 1e-9)
    X = np.column_stack([X, C, N])
    return glm(Ys, X, contrasts_for(names, X.shape[1] - len(names)))


def stream_bold(name, mask, sub, sig, wm, csf):
    """Condition medians at the mask's voxels, median time series of ROIs is left to the caller;
    smoothed series for the GLM, and the CSF, WM and dvars confounds."""
    g = stream4d(name)
    h, shape = next(g)
    nt, nv = shape[3], int(mask.sum())
    Y, S = np.empty((nt, nv), np.float32), np.empty((nt, nv), np.float32)
    cw, cc = np.zeros(nt), np.zeros(nt)
    for t0, a in g:
        for k in range(a.shape[3]):
            v = np.nan_to_num(a[..., k])
            Y[t0 + k] = v[mask]
            S[t0 + k] = smooth_mask(v, sig, mask)
            cw[t0 + k], cc[t0 + k] = v[wm].mean(), v[csf].mean()
    dv = np.r_[0, np.sqrt(np.mean(np.diff(Y, axis=0) ** 2, 1))]
    return Y, S, [cw, cc, dv]


def bold_changes(Y, sub):
    """Percent change per voxel from the baseline's median (method B, voxelwise baseline)."""
    V = vols(sub)
    med = {k: np.median(Y[v], 0) for k, v in V.items()}
    out = {}
    for task, base in [("calc", "control"), ("mem", "control"), ("calc", "rest")]:
        if task in med and base in med:
            with np.errstate(divide="ignore", invalid="ignore"):
                out[task + base] = np.nan_to_num(100 * (med[task] - med[base]) / med[base])
    return out, med


# ---------------------------------------------------------------- one subject
def participants():
    return table("participants.tsv").set_index("participant_id")


def tissue(grid):
    """White matter and central CSF in MNI space from the template the dataset holds, for the two
    confound series of the first-level GLM."""
    a, aff, _ = nii("derivatives/MNI152_T1_2mm.nii.gz")
    a = grid.orient(a, aff)
    x = np.stack(np.meshgrid(*[np.arange(s) for s in a.shape], indexing="ij"), -1)
    x = nib.affines.apply_affine(grid.affine, x)
    mid = (abs(x[..., 0]) < 50) & (abs(x[..., 1] + 15) < 60) & (x[..., 2] > 0) & (x[..., 2] < 50)
    wm = ndimage.binary_erosion((a > 7600) & (a < 9000) & mid, iterations=2)
    csf = (a < 4200) & (abs(x[..., 0]) < 28) & (x[..., 1] > -45) & (x[..., 1] < 32) & (
        x[..., 2] > 4) & (x[..., 2] < 28)
    return wm, ndimage.binary_erosion(csf)


def grey_matter(sub, t2aff, t2zoom, t2shape, mat):
    """Grey matter in T2 space (probability of at least 0.5). 24 subjects have the map in the
    dataset. For the other 16, three intensity classes of the brain-extracted T1w image, which the
    dataset holds, after a smooth bias correction. Returns (mask, 'stored' or 'segmented')."""
    b = f"derivatives/sub-{sub}/qmri/sub-{sub}_space-T2_GM"
    if has(b + ".nii"):
        return np.nan_to_num(nii(b + ".nii")[0]) >= 0.5, "stored"
    return segment_gm(sub, t2aff, t2zoom, t2shape, mat) >= 0.5, "segmented"


def segment_gm(sub, t2aff, t2zoom, t2shape, mat):
    a, aff, zoom = nii(f"derivatives/sub-{sub}/anat/sub-{sub}_desc-fmriprep_T1w_brain.nii.gz")
    m = a > 0
    s2 = (slice(None, None, 2),) * 3
    bias = np.ones_like(a[s2])
    x, mm = a[s2], m[s2]
    for _ in range(4):
        y = x / bias
        p, mu = gmm3(y[mm])
        full = np.zeros((3, *x.shape), np.float32)
        full[:, mm] = p
        pred = np.tensordot(mu, full, 1)
        w = (full[1] + full[2]) * mm
        num = ndimage.gaussian_filter(np.where(mm, x, 0) * w, 12)
        den = ndimage.gaussian_filter(pred * w, 12)
        bias = np.where(den > 1e-3 * den.max(), num / np.maximum(den, 1e-9), 1)
    big = ndimage.zoom(bias, np.array(a.shape) / bias.shape, order=1)
    y = a / np.maximum(big, 1e-3)
    p, _ = gmm3(y[m])
    gm = np.zeros(a.shape, np.float32)
    gm[m] = p[1]
    v = np.stack(np.meshgrid(*[np.arange(s) for s in t2shape], indexing="ij"), -1).reshape(-1, 3)
    M = np.linalg.inv(fsl_vox2mm(aff, zoom, a.shape)) @ mat @ fsl_vox2mm(t2aff, t2zoom, t2shape)
    gm = ndimage.gaussian_filter(gm, 0.7)
    return trilinear(gm, nib.affines.apply_affine(M, v)).reshape(t2shape)


def gmm3(y, it=40):
    """Three Gaussians fitted to an intensity histogram; class probabilities of each value."""
    lo, hi = np.percentile(y, [0.5, 99.5])
    h, e = np.histogram(np.clip(y, lo, hi), 256)
    x = (e[1:] + e[:-1]) / 2
    mu = np.percentile(y, [8, 40, 80])
    sd = np.full(3, (hi - lo) / 10)
    w = np.array([0.2, 0.45, 0.35])
    for _ in range(it):
        L = w[:, None] * stats.norm.pdf(x, mu[:, None], sd[:, None]) + 1e-12
        L /= L.sum(0)
        N = (L * h).sum(1)
        mu = (L * h * x).sum(1) / N
        sd = np.sqrt((L * h * (x - mu[:, None]) ** 2).sum(1) / N) + 1e-6
        w = N / N.sum()
    idx = np.clip(((np.clip(y, lo, hi) - lo) / (hi - lo) * 255).astype(int), 0, 255)
    return L[:, idx], mu


def fit_mat(sub, t2):
    """FLIRT matrix for sub-p029, whose file is missing: the rigid transform that turns the T2-space
    T2 map into the T1w-space one, both of which the dataset holds."""
    from scipy.optimize import least_squares
    a, aff, zoom = t2
    b, baff, bz = nii(qmri(sub, "space-T1w_T2map"))
    rng = np.random.default_rng(seed("sub-p029-matrix"))
    cand = np.argwhere((b > 40) & (b < 120))
    v = cand[rng.choice(len(cand), 20000, replace=False)]
    y = b[tuple(v.T)]
    F2, F1 = fsl_vox2mm(aff, zoom, a.shape), fsl_vox2mm(baff, bz, b.shape)
    m0 = F1 @ np.linalg.inv(baff) @ aff @ np.linalg.inv(F2)        # both images in scanner space
    a = np.nan_to_num(a)
    c = (F1 @ np.r_[v.mean(0), 1])[:3]

    def mat(p):
        from scipy.spatial.transform import Rotation
        M = np.eye(4)
        M[:3, :3] = Rotation.from_rotvec(p[:3] / 50).as_matrix()
        M[:3, 3] = p[3:] + c - M[:3, :3] @ c
        return M @ m0

    def res(p, img):
        w = nib.affines.apply_affine(np.linalg.inv(F2) @ np.linalg.inv(mat(p)) @ F1, v)
        return trilinear(img, w) - y
    p = np.zeros(6)
    for s in (2.0, 1.0, 0):
        img = ndimage.gaussian_filter(a, s) if s else a
        p = least_squares(res, p, args=(img,), loss="soft_l1", f_scale=5, diff_step=1e-2).x
    return mat(p), np.corrcoef(res(p, a) + y, y)[0, 1]


NATIVE_PARS = ["cbf", "cmro2", "oef", "T2Smap", "cbv", "R2prime"]


def load_subject(sub, grid, wm, csf, part):
    """Everything the analyses need from one main-study subject, as small arrays."""
    t0 = time.time()
    row = part.loc["sub-" + sub]
    hct, o2 = float(row.Hct), float(row.O2sat)
    conds = ["rest", "control", "mem", "calc"] if sub in P30 else ["control", "calc"]
    T = {}
    T2map, aff, zoom = nii(qmri(sub, "space-T2_T2map"))
    T["T2map"] = T2map
    for c in conds:
        for p in ["cbf", "R2prime", "oef", "T2Smap"]:
            T[c, p] = nii(qmri(sub, f"task-{c}_space-T2_{p}"))[0]
        if c == "calc":
            T[c, "cmro2"] = nii(qmri(sub, "task-calc_space-T2_desc-CBV_cmro2"))[0]
            T[c, "cbv"] = nii(qmri(sub, "task-calc_space-T2_cbv"))[0]
            if sub in P30:          # OEF with the surrogate CALC blood volume
                T[c, "oef"] = nii(qmri(sub, "task-calc_space-T2_desc-CBV_oef"))[0]
        else:
            n = f"derivatives/sub-{sub}/qmri/sub-{sub}_task-{c}_space-T2_desc-orig_cmro2"
            if has(n + ".nii") or has(n + ".nii.gz"):
                T[c, "cmro2"] = nii(first(n + ".nii", n + ".nii.gz"))[0]
            if c == "control":
                T[c, "cbv"] = nii(qmri(sub, "task-control_space-T2_cbv"))[0]
    br = nii(f"derivatives/sub-{sub}/anat/sub-{sub}_BrMsk_CSF.nii")[0] > 0.5
    ca = 0.334 * hct * 55.6 * o2 / 100
    for c in conds:                 # sub-p058 has no T2-space CTRL CMRO2: same formula
        if (c, "cmro2") not in T:
            T[c, "cmro2"] = T[c, "cbf"] / 0.75 * T[c, "oef"] * ca / 100 * br
    out = dict(sub=sub, hct=hct, o2=o2, check={})
    mat = None
    if not has(f"derivatives/sub-{sub}/anat/sub-{sub}_desc-fmriprep_T2_to_T1w.mat"):
        mat, out["check"]["mat_r"] = fit_mat(sub, (T2map, aff, zoom))
    else:
        mat = np.loadtxt(io.StringIO(
            fetch(f"derivatives/sub-{sub}/anat/sub-{sub}_desc-fmriprep_T2_to_T1w.mat").decode()))
    warp = Warp(sub, grid, aff, zoom, T2map.shape, mat)
    out["warp"], out["mat"] = None, mat

    # BOLD in T2 space
    tb = f"derivatives/sub-{sub}/func/sub-{sub}_task-all_space-T2_desc-preproc_bold.nii.gz"
    gm, out["gm_source"] = grey_matter(sub, aff, zoom, T2map.shape, mat)
    flat = {}
    if has(tb):
        m = br
        # confound regions in T2 space: long T2 for CSF, white matter from the T2 map and GM
        csf2 = ndimage.binary_erosion(np.nan_to_num(T2map) > 130) & br
        wm2 = ndimage.binary_erosion(br & ~gm & (T2map < 80) & (T2map > 40), iterations=2)
        if csf2.sum() < 20:
            csf2 = (np.nan_to_num(T2map) > 120) & br
        sig = 6 / 2.3548 / zoom
        Y, S, conf = stream_bold(tb, m, sub, sig, wm2, csf2)
        ch, med = bold_changes(Y, sub)
        g = run_glm(S, sub, conf)
        del S
        B = {k: np.zeros(T2map.shape, np.float32) for k in ch}
        Z = {k: np.zeros(T2map.shape, np.float32) for k in g}
        for k in ch:
            B[k][m] = ch[k]
        for k in g:
            Z[k][m] = g[k][1]
    else:                          # sub-p067: BOLD change from the stored R2' of CALC (equation 4)
        r2s = nii(qmri(sub, "task-calc_space-T2_desc-semi-quant_R2prime"))[0]
        B = {"calccontrol": np.nan_to_num((T["control", "R2prime"] - r2s) * 100 * TE)}
        Z, Y = {}, None
    # semi-quantitative maps: stored against CTRL, computed for CALC against REST
    for c, d in [("calc", "-corrected"), ("mem", "")]:
        if c in conds:
            T["semi", c + "control", "cmro2"] = nii(qmri(
                sub, f"task-{c}_base-control_space-T2_desc-semi-quant{d}_cmro2"))[0]
            n = f"derivatives/sub-{sub}/qmri/sub-{sub}_task-{c}_base-control_space-T2_desc-semi-quant{d}_oef"
            o, cm = semi(T["control", "R2prime"], B[c + "control"],
                         T["calc" if c == "calc" else "control", "cbv"], T[c, "cbf"], br, hct, o2)
            T["semi", c + "control", "oef"] = (nii(first(n + ".nii", n + ".nii.gz"))[0]
                                               if has(n + ".nii") or has(n + ".nii.gz") else o)
            k = gm & br & np.isfinite(cm) & np.isfinite(T["semi", c + "control", "cmro2"])
            d_ = T["semi", c + "control", "cmro2"][k]
            out["check"]["semi_" + c] = (np.corrcoef(cm[k], d_)[0, 1],
                                         float(np.median(np.abs(cm[k] - d_))))
    if sub in P30:
        o, cm = semi(T["rest", "R2prime"], B["calcrest"], T["calc", "cbv"], T["calc", "cbf"], br,
                     hct, o2)
        T["semi", "calcrest", "cmro2"], T["semi", "calcrest", "oef"] = cm, o
    # Davis model in T2 space needs M per subject (figs7): venous R2' of CTRL
    excl = native_exclusion(T, conds)
    good = gm & br & ~excl["control"]
    k = oef_const(hct)
    Mf = TE * k * T["control", "cbv"] * 0.7 / 100 * T["control", "oef"]
    out["M"] = float(np.nanmedian(Mf[good & (Mf > 0)]) * 100)
    out["davis_in"] = None

    # ---- MNI, group-mask voxels
    M = {}
    for key, a in T.items():
        if key == "T2map" or key[0] != "T2map":
            M[key] = warp(a)
    for k_, b in B.items():
        M["boldT2", k_] = warp(b)
    # Davis: ratio computed in T2 space for a few alphas around the group value (see notebook)
    with np.errstate(divide="ignore", invalid="ignore"):
        fr = T["calc", "cbf"] / T["control", "cbf"]
        for al in DAVIS_ALPHA:
            r = (((out["M"] - B["calccontrol"]) / (out["M"] * fr ** (al - 1.3))) ** (1 / 1.3))
            M["davis", round(al, 3)] = warp(np.nan_to_num(T["control", "cmro2"] * r * br,
                                                          posinf=0, neginf=0))
    for p in ["cbf", "R2prime", "oef", "cbv", "T2Smap"]:
        M["stored", p] = grid.load(qmri(sub, f"task-control_space-MNI152_{p}"))
        out["check"]["warp_" + p] = float(np.corrcoef(M["stored", p], M["control", p])[0, 1])
        del M["stored", p]

    # ---- native space summaries
    out["native"] = native(sub, T, B, Z, Y, gm & br, excl, conds)
    out["zcheck"] = {}
    for c in Z:
        z0 = nii(f"derivatives/sub-{sub}/func/sub-{sub}_1stlevel_{c}_space-T2.nii.gz")[0]
        a_, b_ = z0 > 2.5, Z[c] > 2.5
        out["zcheck"][c] = (float(np.corrcoef(z0[br & (z0 > 0)], Z[c][br & (z0 > 0)])[0, 1]),
                            float(2 * (a_ & b_).sum() / max(1, a_.sum() + b_.sum())),
                            float(z0.min()), int(a_.sum()), int(b_.sum()))
    del Y
    # ---- MNI BOLD
    mb = f"derivatives/sub-{sub}/func/sub-{sub}task-all_space-MNI152_res-2_desc-preproc_bold.nii.gz"
    if has(mb):
        Y, S, conf = stream_bold(mb, grid.mask, sub, 6 / 2.3548 / 2, wm, csf)
        ch, med = bold_changes(Y, sub)
        V = vols(sub)
        for k_, b in ch.items():
            M["bold", k_] = b.astype(np.float32)
        for c, v in V.items():
            M["boldmed", c] = med[c].astype(np.float32)
        out["single"] = {c: float(np.median(Y[v])) for c, v in V.items() if c in ("control", "rest")}
        g = run_glm(S, sub, conf)
        scale = np.median(Y, 0)
        for k_, (e, z) in g.items():
            M["beta", k_] = e / np.where(scale > 0, scale, np.nan) * 100
        sd = Y.std(0)
        out["tsnr_med"] = float(np.median(Y.mean(0) / np.where(sd > 0, sd, np.nan)))
    else:
        M["bold", "calccontrol"] = M["boldT2", "calccontrol"]
    out["mni"] = {k: np.asarray(v, np.float32) for k, v in M.items()}
    out["seconds"] = time.time() - t0
    return out


DAVIS_ALPHA = [0.38]


def native_exclusion(T, conds):
    """Voxels left out in native space, per condition (method G): T2 > 90 ms, R2' > 9 per s,
    CBV > 10%, OEF > 0.9, CBF > 90 ml/100g/min (after the code's scaling), T2* > 90 ms. Values at or
    below zero and missing values are left out too, as the code keeps values above zero."""
    ex = {}
    for c in conds:
        cbv = T["calc", "cbv"] if c == "calc" else T["control", "cbv"]
        with np.errstate(invalid="ignore"):
            ex[c] = ~((T["T2map"] <= 90) & (T[c, "R2prime"] <= 9) & (cbv <= 10)
                      & (T[c, "oef"] <= 0.9) & (T[c, "cbf"] / 0.75 <= 90) & (T[c, "T2Smap"] <= 90)
                      & (T[c, "cbf"] > 0) & (T[c, "R2prime"] > 0) & (cbv > 0))
    return ex


def native(sub, T, B, Z, Y, gm, excl, conds):
    """Rows of native-space summaries: grey matter means (Table 1) and ROI medians (method G)."""
    rows = []
    for c in conds:
        ok = gm & ~excl[c]
        for p in NATIVE_PARS:
            if (c, p) in T:
                x = T[c, p][ok]
                rows.append(dict(sub=sub, roi="GM", cond=c, par=p, median=float(np.nanmedian(x)),
                                 mean=float(np.nanmean(x[x > 0])), n=int(ok.sum())))
    br_idx = None
    for con in Z:
        task, base = ("calc", "control") if con == "calccontrol" else (
            ("mem", "control") if con == "memcontrol" else ("calc", "rest"))
        for sgn, name in [(1, "pos"), (-1, "neg")]:
            # voxels valid in both conditions of the contrast
            ok = gm & ~excl[task] & ~excl[base] & (sgn * Z[con] > 2.5)
            n = int(ok.sum())
            for c in (base, task):
                for p in NATIVE_PARS:
                    if (c, p) in T:
                        rows.append(dict(sub=sub, roi=con + "_" + name, cond=c, par=p, n=n,
                                         median=float(np.nanmedian(T[c, p][ok])) if n else np.nan,
                                         mean=float(np.nanmean(T[c, p][ok])) if n else np.nan))
            rows.append(dict(sub=sub, roi=con + "_" + name, cond=task, par="bold_vox", n=n,
                             median=float(np.median(B[con][ok])) if n else np.nan, mean=np.nan))
            rows.append(dict(sub=sub, roi=con + "_" + name, cond=task, par="bold_roi", n=n,
                             median=np.nan, mean=np.nan, _mask=ok))
    return rows
E
date -u
```

```
Fri Jan  1 21:03:28 UTC 2027
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/epp-2025; python3 - <<'E'
s=open('epp.py').read()
a=s.index("def glover("); b=s.index("def design(")
s=s[:a]+'''def glover(tr, over=16, length=32.0):
    """Glover's haemodynamic response (nilearn's default parameters), sampled at tr / over."""
    t = np.arange(0, length, tr / over)
    h = stats.gamma.pdf(t, 6 / 0.9, scale=0.9) - 0.35 * stats.gamma.pdf(t, 12 / 0.9, scale=0.9)
    return h / h.sum()


'''+s[b:]
s=s.replace('''            rows.append(dict(sub=sub, roi=con + "_" + name, cond=task, par="bold_roi", n=n,
                             median=np.nan, mean=np.nan, _mask=ok))
''','''            r = np.nan
            if n:                     # median over the ROI at each volume first (code)
                ts = np.median(Y[:, ok[br]], 1)
                b0 = np.median(ts[V[base]])
                r = float(np.median(100 * (ts[V[task]] - b0) / b0))
            rows.append(dict(sub=sub, roi=con + "_" + name, cond=task, par="bold_roi", n=n,
                             median=r, mean=np.nan))
''')
s=s.replace("    br_idx = None\n","    V = vols(sub)\n")
s=s.replace("def native(sub, T, B, Z, Y, gm, excl, conds):","def native(sub, T, B, Z, Y, br, gm, excl, conds):").replace("native(sub, T, B, Z, Y, gm & br, excl, conds)","native(sub, T, B, Z, Y, br, gm & br, excl, conds)")
s=s.replace('''        if key == "T2map" or key[0] != "T2map":
            M[key] = warp(a)''','''        M[key] = warp(a)''')
open('epp.py','w').write(s)
E
cat > $TMPDIR/w/t4.py <<'E'
import sys,time,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
import resource
s=sys.argv[1]
g=Grid();wm,csf=tissue(g);print('wm',wm.sum(),'csf',csf.sum());p=participants()
import cProfile,pstats
pr=cProfile.Profile();pr.enable()
r=load_subject(s,g,wm,csf,p);pr.disable()
print(r['sub'],r['seconds'],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB');print(r['check']);print(r['zcheck'],r['M'],r['gm_source'],r.get('single'),r.get('tsnr_med'))
d=pd.DataFrame(r['native']);print(d.pivot_table(index='roi',columns=['par','cond'],values='median').round(2).T.to_string())
if s=='p029':
    for k,n in [(('calc','cmro2'),'task-calc_space-MNI152_desc-CBV_cmro2'),(('mem','cbf'),'task-mem_space-MNI152_cbf'),(('semi','memcontrol','cmro2'),'task-mem_base-control_space-MNI152_desc-semi-quant_cmro2'),(('semi','calccontrol','cmro2'),'task-calc_base-control_space-MNI152_desc-semi-quant-corrected_cmro2')]:
        y=g.load(qmri(s,n));x=r['mni'][k];print(k,np.corrcoef(x,y)[0,1],np.median(abs(x-y)))
    for c in ['control','calc']:
        q=nii(qmri(s,f'task-{c}_space-T2_cbf_qBmasked'))[0];print(c,(q!=0).sum(), d[(d.roi=='GM')&(d.cond==c)&(d.par=='cbf')].n.values, np.nanmean(q[q>0]), np.nanmean(nii(qmri(s,f'task-{c}_space-T2_cbf'))[0][q>0]))
pickle.dump(r,open(f'{s}.pkl','wb'))
pstats.Stats(pr).sort_stats('cumtime').print_stats(18)
E
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; (v/bin/python t4.py p029 > o29.txt 2>&1 & v/bin/python t4.py p020 > o20.txt 2>&1 & v/bin/python t4.py p067 > o67.txt 2>&1 & wait); head -c 9000 o29.txt; grep -v '^ ' o20.txt | head -60 ; tail -25 o20.txt; head -c 2500 o67.txt
```

```
wm 956 csf 532
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t4.py", line 8, in <module>
    r=load_subject(s,g,wm,csf,p);pr.disable()
  File "entries/epp-2025/epp.py", line 687, in load_subject
    M[key] = warp(a)
             ~~~~^^^
  File "entries/epp-2025/epp.py", line 284, in __call__
    return sum(w * trilinear(a, v) for w, v in zip(self.w, self.v2)).astype(np.float32)
           ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/epp-2025/epp.py", line 284, in <genexpr>
    return sum(w * trilinear(a, v) for w, v in zip(self.w, self.v2)).astype(np.float32)
                   ~~~~~~~~~^^^^^^
  File "entries/epp-2025/epp.py", line 231, in trilinear
    return ndimage.map_coordinates(a, v.T, order=1, mode="constant", cval=0.0, prefilter=False)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/scipy/ndimage/_interpolation.py", line 456, in map_coordinates
    raise RuntimeError('invalid shape for coordinate array')
RuntimeError: invalid shape for coordinate array
wm 956 csf 532
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/epp-2025; python3 - <<'E'
s=open('epp.py').read()
s=s.replace('''    return np.asarray(i.dataobj, np.float32), i.affine,''','''    a = np.asarray(i.dataobj, np.float32)
    if a.ndim == 4 and a.shape[3] == 1:
        a = a[..., 0]
    return a, i.affine,''')
a=s.index("            T[\"semi\", c + \"control\", \"cmro2\"] = nii(qmri("); b=s.index("    if sub in P30:\n        o, cm = semi(T[\"rest\"")
s=s[:a]+'''            o, cm = semi(T["control", "R2prime"], B[c + "control"],
                         T["calc" if c == "calc" else "control", "cbv"], T[c, "cbf"], br, hct, o2)
            b = (f"derivatives/sub-{sub}/qmri/sub-{sub}_task-{c}_base-control_space-T2_"
                 f"desc-semi-quant{d}_")
            for p, x in [("oef", o), ("cmro2", cm)]:
                n = [b + p + e for e in (".nii", ".nii.gz") if has(b + p + e)]
                T["semi", c + "control", p] = nii(n[0])[0] if n else x
                if n:
                    y = T["semi", c + "control", p]
                    k = gm & br & np.isfinite(x) & np.isfinite(y)
                    out["check"][f"semi_{c}_{p}"] = (float(np.corrcoef(x[k], y[k])[0, 1]),
                                                     float(np.median(np.abs(x[k] - y[k]))))
'''+s[b:]
open('epp.py','w').write(s)
t=open('/tmp/claude-1001/w/t4.py').read() if False else None
E
cd $TMPDIR/w; sed -i 's/pr.enable()//;s/;pr.disable()//;/pstats.Stats/d' t4.py
time (for s in p029 p020 p067; do timeout 150 v/bin/python t4.py $s > o$s.txt 2>&1 & done; wait); head -c 7000 op029.txt; head -c 6000 op020.txt; head -c 1500 op067.txt
```

```
real	0m47.817s
user	1m38.174s
sys	0m8.434s
wm 956 csf 532
p029 40.92683529853821 1.346032 GB
{'mat_r': np.float64(0.999313413758199), 'semi_calc_oef': (0.9618667772707462, 5.960464477539063e-08), 'semi_calc_cmro2': (0.982516774915581, 2.288818359375e-05), 'semi_mem_oef': (0.9612105184164633, 5.960464477539063e-08), 'semi_mem_cmro2': (0.980901346001666, 2.288818359375e-05), 'warp_cbf': 0.9999999944474445, 'warp_R2prime': 0.9999999959126887, 'warp_oef': 0.9999999935273624, 'warp_cbv': 0.9999999872674085, 'warp_T2Smap': 0.9999999889567679}
{'calccontrol': (0.4355015723368754, 0.4495316754945088, 0.0, 11718, 21699), 'memcontrol': (0.34629534736748313, 0.296527506827936, 0.0, 2849, 4840), 'calcrest': (0.5204154422297479, 0.4850625263765798, 0.0, 15923, 29098)} 10.849374771118164 stored {'rest': 53848.12890625, 'control': 53894.3125} nan
roi                   GM  calccontrol_neg  calccontrol_pos  calcrest_neg  calcrest_pos  memcontrol_neg  memcontrol_pos
par      cond                                                                                                         
R2prime  calc       5.07             4.81             5.30          4.94          5.33             NaN             NaN
         control    5.17             4.79             5.51           NaN           NaN            4.82            5.47
         mem        5.19              NaN              NaN           NaN           NaN            4.90            5.40
         rest       5.11              NaN              NaN          4.93          5.44             NaN             NaN
T2Smap   calc      55.19            56.37            54.43         55.80         53.99             NaN             NaN
         control   54.82            56.47            53.77           NaN           NaN           55.38           54.42
         mem       54.56              NaN              NaN           NaN           NaN           55.13           54.31
         rest      54.82              NaN              NaN         55.94         53.4
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t5.py <<'E'
import sys,time,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
s=sys.argv[1]
T2,aff,zoom=nii(qmri(s,'space-T2_T2map'));br=nii(f'derivatives/sub-{s}/anat/sub-{s}_BrMsk_CSF.nii')[0]>.5
tb=f"derivatives/sub-{s}/func/sub-{s}_task-all_space-T2_desc-preproc_bold.nii.gz"
csf2=ndimage.binary_erosion(np.nan_to_num(T2)>130)&br;wm2=ndimage.binary_erosion(br&(T2<80)&(T2>40),iterations=3)
if csf2.sum()<20: csf2=(np.nan_to_num(T2)>120)&br
mat=np.loadtxt(io.StringIO(fetch(f"derivatives/sub-{s}/anat/sub-{s}_desc-fmriprep_T2_to_T1w.mat").decode())) if s!='p029' else None
Y,S,conf=stream_bold(tb,br,s,6/2.3548/zoom,wm2,csf2)
ch,med=bold_changes(Y,s)
z0=nii(f"derivatives/sub-{s}/func/sub-{s}_1stlevel_calccontrol_space-T2.nii.gz")[0]
inb=br&(z0>0)
print(s,'stored pos voxels',(z0>0).sum(),'in brain mask',inb.sum(),'brain',br.sum())
X,names,N=design(events(s),len(Y))
def fit(Sm,cf,ar=True):
    C=np.column_stack(cf) if cf else np.zeros((len(Y),0))
    if cf: C=(C-C.mean(0))/C.std(0)
    XX=np.column_stack([X,C,N]);return glm(Sm,XX,contrasts_for(names,XX.shape[1]-len(names)))['calccontrol'][1]
v=z0[br]
pc=ch['calccontrol']
for lab,zz in [('smooth+conf',fit(S,conf)),('smooth,noconf',fit(S,[])),('unsmoothed+conf',fit(Y,conf)),('no dvars',fit(S,conf[:2]))]:
    k=v>0
    print(lab,'r pos',round(np.corrcoef(v[k],zz[k])[0,1],3),'frac my z>0 where stored>0',round((zz[k]>0).mean(),3),'mine>2.5',(zz>2.5).sum(),'stored>2.5',(v>2.5).sum(),'overlap',((zz>2.5)&(v>2.5)).sum(),'mean my z where stored>2.5',zz[v>2.5].mean())
print('pct change where stored z>2.5: %.3f ; z>5: %.3f ; r(z,pc) %.3f'%(np.median(pc[v>2.5]),np.median(pc[v>5]),np.corrcoef(v[v>0],pc[v>0])[0,1]))
# is stored map shifted / flipped?
P=np.zeros(br.shape);P[br]=fit(S,conf)
for name,A in [('asis',z0),('flipx',z0[::-1]),('flipy',z0[:,::-1]),('flipz',z0[:,:,::-1])]:
    k=(A>2.5)&br;print(name,round(P[k].mean(),2),end=' | ')
b=max(((P[np.roll(z0,(i,j,l),(0,1,2))>2.5].mean(),(i,j,l)) for i in range(-3,4) for j in range(-3,4) for l in range(-2,3)));print('best shift',b)
E
for s in p029 p020 p058 p034; do v/bin/python t5.py $s > q$s.txt 2>&1 & done; wait; cat q*.txt
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t6.py <<'E'
import sys,time,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
from concurrent.futures import ThreadPoolExecutor
pt=participants()
def one(s):
    hct,o2=float(pt.loc['sub-'+s].Hct),float(pt.loc['sub-'+s].O2sat);out=[s]
    br=nii(f'derivatives/sub-{s}/anat/sub-{s}_BrMsk_CSF.nii')[0]>.5
    r0=nii(qmri(s,'task-control_space-T2_R2prime'))[0]
    for c,d in (('calc','-corrected'),('mem','')) if s in P30 else (('calc','-corrected'),):
        cbv=nii(qmri(s,f'task-{"calc" if c=="calc" else "control"}_space-T2_cbv'))[0]
        r=nii(qmri(s,f'task-{c}_space-T2_desc-semi-quant_R2prime'))[0]
        b=(r0-r)*3
        try: o=nii(qmri(s,f'task-{c}_base-control_space-T2_desc-semi-quant{d}_oef'))[0]
        except KeyError: out+=[c,'no oef']; o=None
        bold=b[br]; bold=bold[np.isfinite(bold)]
        out+=[c,'implied BOLD q01/50/99',np.percentile(bold,[1,50,99]).round(2).tolist()]
        if o is not None:
            o2_=np.nan_to_num(r)/(oef_const(hct)*np.maximum(cbv,0)/100+1e-16);k=br&(o>0.05)&(o<1)
            out+=['oef ratio med',round(float(np.median(o[k]/o2_[k])),3),'r',round(float(np.corrcoef(o[k],o2_[k])[0,1]),3)]
    c='calc'
    # full maps against the formulas
    for c in (['rest','control','mem','calc'] if s in P30 else ['control','calc']):
        cb=nii(qmri(s,f'task-{"calc" if c=="calc" else "control"}_space-T2_cbv'))[0]
        o=nii(qmri(s,f'task-{c}_space-T2_'+('desc-CBV_' if c=='calc' and s in P30 else '')+'oef'))[0]; rp=nii(qmri(s,f'task-{c}_space-T2_R2prime'))[0];f=nii(qmri(s,f'task-{c}_space-T2_cbf'))[0]
        n=f'task-{c}_space-T2_desc-'+('CBV' if c=='calc' else 'orig')+'_cmro2'
        k=br&(o>0.1)&(o<.9)&(f>5)
        a=o[k]/(rp[k]/(oef_const(hct)*cb[k]/100)); t=[round(float(np.median(a)),3)]
        try:
            m=nii(qmri(s,n))[0];t.append(round(float(np.median(m[k]/(o[k]*f[k]/.75*.334*hct*55.6*o2/1e4))),3))
        except KeyError: t.append('nofile')
        out+=[c,t]
    return out
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(one,P40): print(*r)
E
time v/bin/python t6.py
```

```
### [0] code
import numpy as np
import pandas as pd
import warnings
import math
import os,glob
import matplotlib.pyplot as plt # for plotting data
import shutil

### [1] code
def create_qBOLD_masks(sub, working_dir, conds, GMthresh, T2thresh, R2thresh, CBVthresh = 20, T2Sthresh = 150, OEFthresh = 1, CBFthresh = 150):
    '''
    creates different qBOLD masks with appropriate thresholds
    GM, T2 and R2strich thresholds are obligatory, upper CBV, T2S, OEF and CBF defaults are given
    adjust function: path and labels are set qBOLD-specific
    Returns: masks: list with mask names and mask paths
    ''' 
    
    ## GM ## 
    GMseg = os.path.join(working_dir, 'qmri',  sub + '_space-T2_GM')
[... 617 more lines not kept]
```

```
p019 calc implied BOLD q01/50/99 [-0.87, -0.07, 0.81] oef ratio med 1.0 r 1.0 mem implied BOLD q01/50/99 [-1.21, -0.09, 0.87] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p020 calc no oef calc implied BOLD q01/50/99 [-1.23, 0.02, 2.4] mem implied BOLD q01/50/99 [-2.95, 0.0, 5.3] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p021 calc implied BOLD q01/50/99 [-0.54, -0.0, 0.73] oef ratio med 1.0 r 1.0 mem implied BOLD q01/50/99 [-0.84, -0.01, 0.87] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p023 calc implied BOLD q01/50/99 [-1.03, 0.0, 1.91] oef ratio med 1.0 r 1.0 mem implied BOLD q01/50/99 [-0.73, -0.02, 0.91] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p026 calc implied BOLD q01/50/99 [-1.35, 0.08, 1.86] oef ratio med 1.0 r 1.0 mem implied BOLD q01/50/99 [-2.46, 0.03, 2.59] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p027 calc implied BOLD q01/50/99 [-1.9, 0.36, 3.83] oef ratio med 1.0 r 1.0 mem implied BOLD q01/50/99 [-1.23, 0.13, 3.98] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p028 calc implied BOLD q01/50/99 [-1.32, 0.01, 1.98] oef ratio med 1.0 r 1.0 mem implied BOLD q01/50/99 [-1.59, 0.0, 3.41] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p029 calc implied BOLD q01/50/99 [-3.07, 0.0, 3.52] oef ratio med 1.0 r 1.0 mem implied BOLD q01/50/99 [-4.16, -0.09, 3.82] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p030 calc implied BOLD q01/50/99 [-1.19, -0.08, 0.85] oef ratio med 1.0 r 1.0 mem implied BOLD q01/50/99 [-2.05, -0.03, 1.64] oef ratio med 1.0 r 1.0 rest [1.0, 1.0] control [1.0, 1.0] mem [1.0, 1.0] calc [1.0, 1.0]
p031 calc implied BOLD q01/50/99 [-1.25, 0.17, 2.38] oef ratio med 1.0 r 1.0 mem impli
[... 35 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/epp-2025`). Target: paper doi:10.1038/s41593-025-02132-9 (Epp et al. 2025, "BOLD signal changes can oppose oxygen metabolism across the human cortex") on OPENNEURO:ds004873, snapshot 2.0.7. Follow `docs/protocol.md` (version `pilot-21`) exactly: Author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). Claims are in `claims/epp-2025.yaml` (about 60 claims, `ready: true`).

**Explicit user constraints (keep applying):**
- Do not change a claim's statement, expected values or criterion. Take a method detail the claims file lacks from the paper, citing the passage (step 1.6); where the paper leaves it open run every reading, adopt the best-supported as a stated assumption (`assumed: true`) or block the claim, and record the question for the paper's authors (`methods_unavailable` finding). Ask a reader (`questions/epp-2025.yaml`) only when I believe the claims file misreads the paper.
- Do not read `docs/pilot-notes.md` or other attempts (only fouke-2025 files as format examples: `entries/fouke-2025/`, `claims/fouke-2025.yaml`, `attempts/fouke-2025-01.yaml`).
- Read the pinned snapshot anonymously (GraphQL POST to https://openneuro.org/crn/graphql, open each file at `urls[0]`), into memory. "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Read only what a claim needs. Record in the notebook header why the version was chosen.
- Do not verify my own work. "Do not commit or push: the workflow commits your changes."
- Lock/check/run with `python tools/entry.py lock|all entries/<name>` (`uv` installed). Draw the plots the protocol asks for and look at each one in the executed copy (save image to a temp file and open it) before finishing.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53197649612". Date 2027-01-01.
- Prose: plain, no em dashes, never the word "rather", no bold except the "**Result: ...**" openers. YAML plain scalars must not contain ": ".
- Final message is a concise report: (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions to a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.
- Run every command in the foreground and wait; time on a subset before long commands.
- Time: run started 20:50 UTC, hard stop 01:50 UTC. **At 01:05 UTC stop analysing and finish**: record each untested claim as blocked (`too_large` where computation stopped it, with how far it got), write the record, run the entry's checks. Check `date -u` between steps (about 21:05 UTC at this point).
- System-level: use `$TMPDIR` for temp files (it is /tmp/claude-1001), not `/tmp` directly; treat info about the user as private, never sent to outside services (no contact details in User-Agent etc.); dangerouslyDisableSandbox only after evidence of a sandbox-caused failure; use they/them for people whose pronouns are not stated; if commits were ever asked, end with the Co-Authored-By line (but do not commit here).
- A system message (repeated twice) said a command of mine was slow: make slow commands finish sooner from now on, still run every test and check as often, split slow commands into independent parts run at the same time in one tool call, make check scripts finish in about a minute unless longer is needed for a reliable answer, do not overload the computer, damage the project or make results less reliable. Look before deleting something I did not create and ask first if it holds anything not mentioned. Also: keep the user updated when there is a finding or change of plan.

## 2. Key Technical Concepts
- Protocol rules to remember: entry holds `entry.yaml`, `requirements.in`, notebook(s), helper, `README.md`; notebooks committed without outputs; each notebook < 60 min (aim < 10), < 12 GB memory, 4 CPUs/16 GB. Notebook order: header (claims table, version reason, file ids), `sanity`-tagged data-check cell, `finding-<name>` cells (with plot for critical/major), one section per claim with cells tagged `claim:<id>` ending in "**Result: ...**", summary. Seeds: `zlib.crc32(b"epp-2025/<claim id>")`, plus 1000/2000/3000/4000 for sensitivity; `seed_sensitive` if not all five agree. If setting `OPENBLAS_CORETYPE="Haswell"` also set `OPENBLAS_L2_SIZE="2048"`. Sentence required when anything is partially/not reproduced: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." (README and notebook summary). Break results down by subject where sensible; report dropped counts; effect sizes for all variants.
- Attempt record `attempts/epp-2025-01.yaml`: `schema_version: 3`, `id: epp-2025-01`, `datasets` (archive openneuro, id ds004873, version 2.0.7, doi 10.18112/openneuro.ds004873.v2.0.7, relation primary), `paper`, `date`, `entry: epp-2025`, `provenance` (kind, accountable.name, agent.{harness,model,protocol}, runner.{platform,url}), `inputs`, `outcomes` (claim, outcome, notebook, output `claim:<id>`, measured, notes, deviations, assumed, seed_sensitive, blocked_by), `findings` (kind, about, severity, statement, notebook, output `finding-...`, versions/fixed_in). entry.yaml format as fouke-2025 (schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks path/title/runtime_minutes, helpers, related: `openneuro:ds004873/2.0.7` uses_data; `doi:10.1038/s41593-025-02132-9` reproduces). Check `schemas/` for exact fields.
- Mean-centred PLS with one group, two conditions is rank one: weights = mean paired difference; p from within-subject condition swaps; BSR = d / bootstrap SE (pyls arithmetic). Implemented in `PLS`.
- Code conventions (repo NeuroenergeticsLab/two_modes_of_hemodynamics, commit 1b22c2cb03bab0d5cf70da6a45c4d720194dc523): CBF/0.75; semi R2' = R2'0 - BOLD%/3; BOLD%-change = median over task volumes of percent change vs voxel's own median over baseline volumes; PLS BOLD input uses a single global median over voxels x baseline volumes; sign thresholds; clusters >30 voxels.
  - Fig. 2d clusters: BSR>3, cluster_threshold 10, then `regions.connected_regions(..., min_region_size=1000 (neg) / 1200 (pos), extract_type='connected_components', smoothing_fwhm=6)`; negative fuse 4+5, 7+8 (AU1=cluster1, AU2=cluster10, SM1=4_5, SM2=7_8, DMN1=2, DMN2=11, DMN3=3, DMN4=6, DMN5=9); positive fuse 2+3+5, 7+8+10 (of 12 regions, 8 left).
  - Fig. 1/Table 1: mean over qBmasked voxels >0 per subject and condition.
  - Fig. 5: lists joined over calccontrol + memcontrol (voxel counts twice); drop cmro2>350 or oef>1; centered predictors, pingouin relimp (LMG relative importance); task regression variant drops CMRO2 base >300 / OEF>1 / zero for MEM only; 2,000 permutations on medians for QSM (drop zeros) and VENAT (drop negatives).
  - Fig. S3a: atlasreader create_output cluster_extent=100 on CBF BSR calcrest, spheres radius 5 mm, positives ROI 1,2,3,4,5,9,10,11,15, negatives 6,7,8,12,16,17,19; n = median CBF / median CMRO2 per ROI.
  - Davis: alpha fit `cbv*0.7 = 0.8*cbf^a` bounds (0,0.8) over 360 Glasser region medians across subjects (qBmasked, CBF/0.75, nonzero voxels); M = median(TE*k*0.7*CBV/100*OEF)*100; beta 1.3; CMRO2 ratio = ((M-BOLD)/(M*CBFratio^(a-b)))^(1/b); computed in T2 space then warped.
  - Fig. S8d mask: subject-median CTRL R2' and CBV above median + 2.5 MAD excluded.
  - Replication: Hct 38, O2sat 98 when missing; variant drops |CBF or CMRO2 change|>60; PLS with 2,000 perms variant.
- Paper facts: 20 volumes after first ~6 s; TE 30 ms; second-level GLM "FWE-corrected"; native masks z>2.5; exclusions T2>90, R2'>9, CBV>10, OEF>0.9, CBF>90 (T2'/T2* >90).

## 3. Files and Code Sections
- `docs/protocol.md`, `claims/epp-2025.yaml`, `docs/archives/openneuro.md`, `docs/design.md` (first 120 lines), `README.md` (first 160 lines), fouke-2025 example files, paper text (Methods lines 175 to 312 read; paper at `paper/10.1038-s41593-025-02132-9.txt`, supplement PDF alongside) have been read. Supplement PDF not opened by me yet; the remaining paper text (Results etc.) only previewed (claims file quotes the findings).
- Scratch dir `$TMPDIR/w` = /tmp/claude-1001/w (mine): venv `v/` (python 3.13 with numpy scipy pandas nibabel nilearn requests fsspec aiohttp matplotlib statsmodels numba h5py isal numexpr), `files.json` (snapshot listing), `list.txt`, `q.py <regex>` (list file patterns with subjects), paper code clone `code/` and text versions `A_preprocessing.txt`, `B_Fig1.txt`, `C_Fig2A_PLS.txt`, `D_Fig2BD.txt`, `D_Fig2C_native_space_analysis.txt`, `E_Fig3.txt`, `F_Fig4.txt`, `F_Fig4_5.txt`, `G_FigS2.txt`, `Replication_data_analyses.txt`, `qBOLD_fun.txt`; `filt.sh <file>` strips plot lines. Test scripts `t1.py`..`t4.py`, `dup2.py`; outputs `op029.txt op020.txt op067.txt`, pickles `p029.pkl p020.pkl p067.pkl` (load_subject results).
- **Created** `entries/epp-2025/epp.py` (the only repo file changed; nothing not created by me was modified). Contents: constants (P40, P30, P10, REPL, CTRLSTUDY, MASK, NETS, VOL4/VOL2, CBF_CODE, CBF_TEXT, TE), `vols`, `seed(claim,k)`, `listing(tag)`, `has`, `fetch`, `table`, `nii` (squeezes trailing singleton dim), `first`, `qmri(sub, rest)`, `stream4d`, `Grid` (group mask 62,165 voxels, Yeo net per voxel: none 4220, VIS 10617, SMN 8555, DAN 7862, VAN 6923, FPN 9859, DMN 14129; `.load`, `.sample`, `.vol`), `fsl_vox2mm`, `trilinear`, `Warp` (T2 to T1w to MNI), `PLS(diff, rng, n_perm, n_boot)` (.p, .bsr, .d, .s0, .sv), `clusters(grid, stat, thr, minvox)`, `pct`, `nmed`, `oef_const`, `semi`, `glover`, `design`, `glm` (AR(1), returns effect and z), `events`, `smooth_mask`, `contrasts_for`, `run_glm`, `stream_bold`, `bold_changes`, `participants`, `tissue(grid)` (WM 956, CSF 532 voxels), `grey_matter`/`segment_gm`/`gmm3`, `fit_mat` (p029), `NATIVE_PARS`, `load_subject(sub, grid, wm, csf, part)`, `DAVIS_ALPHA=[0.38]`, `native_exclusion`, `native`.
  - `load_subject` returns dict: `mni` (keys like ("calc","cbf"), ("control","cmro2"), ("semi","calccontrol","cmro2"/"oef"), ("semi","calcrest",..), ("semi","memcontrol",..), ("boldT2",con), ("bold",con), ("boldmed",cond), ("beta",con), ("davis",0.38)), `native` rows (sub, roi GM / `<contrast>_pos|neg`, cond, par, median, mean, n; par bold_vox and bold_roi), `M`, `check`, `zcheck`, `single` (global baseline medians for the single-baseline PLS reading), `gm_source`, `mat`, `seconds`. ("calc","cmro2") is full with CBV-corrected; ("calc","oef") uses desc-CBV_oef for P30.

**Dataset facts:** 38,692 files, 77 GB; main maps in T2 space for all 40 (calc, control) and 30 (mem, rest); MNI maps deposited for all 40 for calc/control (not CBV-corrected CMRO2, not semi) and MEM/REST/semi/CBV-corrected MNI only for sub-p029; transforms `from-T1w_to-MNI152NLin6Asym_mode-image_xfm.h5` for all 40; `T2_to_T1w.mat` missing for p029. README describes recommended maps; changelog shows 2.0.7 (2026-04-01) is newest and the only version naming the paper (pin reason). participants.tsv has Hct and O2sat for main subjects; none for replication or control study.
External data files present: QSM `derivatives/sub-yv98_ses-4088+4137_QSM_L2000-vsmv3_2mm.nii.gz`; `derivatives/VENAT_PartialVolume.nii.gz` (77 MB) but NOT the `VENAT_DensityMap` the code uses; N40 cond-control median maps (cbf, cmro2, oef). No Glasser atlas in the dataset.
Time-resolved pCASL: `qmri/sub-X_task-<c>_acq-epi_asl.nii.gz` (80x80x20x78, label/control pairs) for calc 46, control 47, mem/rest 27 (main missing p020, p021, p023 for mem/rest; some of these in perf/), and p0xx pd scans; replication subjects included.

## 4. Errors and fixes
- System Python lacks numpy/requests: made the venv above.
- `list.py` renamed to `ls_files.py` (shadowed builtin name risk).
- `map_coordinates` "invalid shape": some maps are 4D with a singleton last axis; fixed in `nii` by squeezing.
- KeyError for p020: it has no stored semi-quant-corrected maps in T2 space; now uses stored when present, else the computed `semi` result.
- `glover` and `bold_roi` code cleaned up; `native` takes `br`.
- Slow-command notice: dropped profiler, run subjects in parallel, keep runs about a minute (last three-subject run took 48 s).

## 5. Problem Solving: checks run and results
- Warp check: my T2-to-MNI warp vs deposited MNI maps r > 0.99999998 for cbf, R2prime, oef, T2Smap, cbv (p020, p058, p029, p067); p029 vs its deposited MNI calc CMRO2(CBV), mem CBF, semi calc and mem CMRO2, r > 0.99999999. PASS.
- p029 fitted matrix: T2 map r 0.9993, pass.
- Semi formula vs stored: p067 exact (r 1.0; but circular, as its BOLD change is recovered from the stored semi R2'); p029 median difference ~0, r 0.96 (oef) / 0.98 (cmro2) (a few voxels differ); **p020 MEM semi r only 0.72 / 0.77, median diff 0.012 OEF / 4.8 CMRO2: unexplained, investigate** (stored semi R2' or BOLD version may differ).
- Stored 1st-level maps `1stlevel_<con>_space-T2` have min 0 for every subject: only positive z values are deposited, so the negative masks (CALC<CTRL, CALC<REST, MEM<CTRL) are NOT in the dataset and must come from my own GLM. My GLM agrees only moderately with them: z correlation within positive voxels 0.35 to 0.65, Dice at z>2.5 0.30 to 0.64, my masks have about 1.3 to 2.7x more voxels (p029 11718 vs 21699; p020 4093 vs 10218). Possible reasons: missing motion regressors, smoothing, confounds, noise model; should try to improve (e.g. REST etc. modelling, smoothing none/mask, all-condition baseline), and use the stored positive masks for the positive claims, own GLM for negative ones.
- My native exclusion vs p029's deposited qBmasked CBF: 29,363 stored voxels vs 29,838 (control) and 29,635 (calc): close; the stored mask is the same for both conditions.
- `tsnr_med` came out NaN (some mask voxels have NaN/zero BOLD): minor, fix.
- load_subject: about 40 s per subject, peak 1.35 GB; 4 in parallel gives about 7 to 8 min for 40.
- Events: all main 4-condition subjects and r070 to r079 share one block order (rest, mem, calc...), matching code indices (calc onsets 60,180,300,360 s, etc.); p058 to p068 have calc at 30, 90, 150, 210 s; events files do not list CTRL; p028 (and excluded p022) have no events file. Paper says "random order" but it is fixed.
- Grey matter maps in T2 space: 24 of 40 stored (missing p019 to p039 apart from p029); own segmentation for other 16; **needs validation against the 24 stored** (not yet done).

**Findings about the data so far**
1. CRITICAL: in all 10 replication subjects (r070 to r079) `task-calc_space-lowres_R2prime`, `task-calc_space-lowres_cbf` and `task-control_space-lowres_R2prime` are one identical file (same checksum). Content is CBF of CALC (CMRO2/OEF implies the same CBF, r=1). So no replication R2' is deposited; stored CMRO2 and semi CMRO2 are consistent with the CBF.
2. Identical files across subjects: `r075 calc lowres cbv` = `r074 control lowres oef`; `r074 calc lowres oef` = `r073 calc lowres oef` (r074's calc CMRO2 is consistent with that OEF, r 1.0, so probably r073's is the wrong one, check; r074's control OEF is wrong, holds r075's CBV).
3. p029: `calc desc-orig_cmro2` identical to `control desc-orig_cmro2` in MNI and T1w space.
4. p031: control and rest `acq-pd_asl` identical. Other duplicates are harmless copies (T2_T1w in qmri and anat, perf copies of p021/p026/p027, renamed p019/p020 files).
5. p067 lacks preprocessed BOLD (MNI and T2) and first-level map: analyses needing it have 39 subjects (BOLD change vs CTRL recovered from stored semi R2'). p028 lacks events; negative first-level contrasts absent; GM maps absent for 16; MEM/REST MNI maps absent (recoverable); VENAT density map absent (only partial volume); semi-corrected maps missing for p020, p058 T2-space CTRL CMRO2 missing; fMRIPrep confounds (motion) absent; no Hct/O2sat for replication.
6. dp007 longblock BOLD has 830 volumes (996 s) while its events file runs to 1,980 s; dp007 to dp009 files are about half the size of others (check all control-study lengths); dp021 has no localizer run. Replication r-lowres grids differ (96x96x26 vs r079 64x64x26).
(For versions: consider whether a later version exists; 2.0.7 is the newest listed in CHANGES.)

## 6. All user messages
- The opening request (task as in section 1: author role for epp-2025, all constraints and time limits, report format). It began with system-reminder context on git status and attribution lines.
- No other user messages; the later "task tools", "hasn't heard from you" and "slow command" notices were system messages.

## 7. Pending Tasks
1. Investigate p020 semi mismatch and GLM mismatch; validate GM segmentation on the 24 stored maps; fix tSNR NaN.
2. Run `load_subject` for all 40 (4 processes, about 7 to 8 min; split into parts; cache pickles in `$TMPDIR/w` for development only) and run all group-level claims: PLS (fig2a, S2), fig2b, clusters 2d, figs1 second-level GLM (betas in `mni["beta",con]`, FWE Bonferroni one-sided/two-sided, permutation max-T option), figs5, S2h, S2f, S3a, S3b localisation, fig3, figs4, abstract 40%, figs7, figs8, fig4, fig5 (incl. QSM; VENAT with the partial-volume map as a stated deviation or blocked, or find the density map's public source).
3. Native claims (table1, fig2c, tables1, S2c, S2g).
4. Davis alpha: find a pinned public Glasser MNI atlas (e.g. a GitHub repo at a commit) as an `input`, else block/assume.
5. Replication (r070 to r079): lowres maps, register raw T1w to MNI (antspyx SyN to `MNI152_T1_2mm`, validate on r075 which has MNI-lowres maps), then PLS and figs6 claims; control study figs3d (own rigid motion correction + GLM on raw dp BOLD); figs3e from raw pCASL (mask resampling by scanner affine, first vs second half).
6. figs3b PET pattern (Shulman 1997 coordinates, with_inputs, assumption) and figs3c (Hyder 2016): likely block or assume as the criteria allow.
7. Write notebook(s) (one or several, each < 60 min), `entry.yaml`, `requirements.in`, `README.md`, `attempts/epp-2025-01.yaml`, possibly `questions/epp-2025.yaml`; `python tools/entry.py lock entries/epp-2025`, `... all`, inspect every plot, `... handover entries/epp-2025`; final report.

## 8. Current Work
Just finished the first successful test of `load_subject` on p029, p020 and p067 (script `t4.py`, run as `cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; v/bin/python t4.py <sub>`). Warp, full maps and exclusions validated; open issues are the GLM/stored-z mismatch, the p020 MEM semi mismatch, GM validation and tSNR NaN. Example numbers seen: p029 calccontrol_pos CBF 44.57 to 47.83, bold_roi 0.62/-0.40; p020 bold_roi 0.67/-0.59.

## 9. Optional Next Step
Continue the loader work I announced: "Next I'll write the per-subject loader and run subjects in parallel." Concretely: in parallel short tests, resolve the p020 semi mismatch, tune the first-level GLM against the stored positive z maps, validate `segment_gm` on the 24 stored GM maps, then run all 40 subjects and start the group claims, checking `date -u`.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd ~/work/encore-registry/encore-registry; cat entries/epp-2025/epp.py; ls -la $TMPDIR/w
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/bqhp17geb.txt

Preview (first 2KB):
Fri Jan  1 21:07:38 UTC 2027
"""Loading and measures for Epp et al. (2025) on OpenNeuro ds004873, snapshot 2.0.7.

Everything is read into memory from the pinned S3 object versions that OpenNeuro's API lists
for the snapshot. Nothing is written to disk.

Where the parameters come from
------------------------------
Letters A to I are the shared methods in the opening comment of claims/epp-2025.yaml. "code" is
https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit 1b22c2c, which the
paper links.

- Volumes of each condition: 20 volumes per block after the first 5 or 6 (Methods, PLS analysis;
  the index lists are those of the preprocessing notebook, cells 15 and 19).
- CBF / 0.75, CMRO2 and OEF formulas, R2' from BOLD (equation 4): methods D and E, preprocessing
  notebook cell 23.
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat claims/epp-2025.yaml
```

```
<persisted-output>
Output too large (89KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/bpzi0q58i.txt

Preview (first 2KB):
# Claims for Epp et al. (2025), BOLD signal changes can oppose oxygen metabolism across the
# human cortex, Nature Neuroscience, on OpenNeuro ds004873.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md (pilot-21).
#
# TEXT READ. The version of record, open access, full text as served by PubMed Central
# (PMC13156032, JATS, stored 2026-12-28), with its Results, legends, Discussion and Methods, and
# the Supplementary Information PDF (15 pages: supplementary methods, Table S1, Figures S1 to
# S8). The writer did not view the figures. The checker
# viewed those of the supplement (S1 to S4 and S6 to S8); the main figures were not at hand, and
# what is said of them comes from the text, the legends and the code. The Reporting Summary was not supplied and no claim rests on it.
# The supplement's own methods paragraphs are headed "Fig. S2" and "Fig. S8" but describe
# Figures S3 and S7.
#
# CODE READ. https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import yaml
E
sed -n 20,330p claims/epp-2025.yaml | cut -c1-400 | head -c 29000
```

```
# and task regressions were seen, and they equal the numbers printed in the paper but for one (the
# share of CBF in fig5-task-regression-concordant). The second repository
# named by the paper, https://gitlab.lrz.de/nmrm_lab/public_projects/mq-bold (MATLAB scripts that
# make the parameter maps), could not be reached and was not read.
# The dataset's files were not looked at, only its title and description on OpenNeuro.
#
# DATA THE PAPER USED
# Main study: 47 healthy adults enrolled, 7 excluded, 40 analysed (22 women, 18 men, 32.1 +- 9.2
# years), one session each, 3 T. Conditions: CALC (arithmetic), MEM (autobiographical memory),
# CTRL (low-level control) and REST. 30 subjects did all four; 10 did CALC and CTRL only, with a
# contrast-agent scan in each, which gives their change in blood volume. In the code the 30 are
# sub-p019 to sub-p055 and the 10 are sub-p058 to sub-p068 (numbers 58 to 61 and 63 to 68).
# Variables: BOLD fMRI (TR 1.2 s, TE 30 ms, 30-s blocks, four per condition); per condition T2*
# maps and pCASL blood flow (CBF, about 6 min); T2; blood volume (CBV) by DSC MRI during CTRL;
# hematocrit and arterial oxygen saturation. Derived: R2', oxygen extraction fraction (OEF) and
# oxygen metabolism (CMRO2).
# Control study: 18 adults (11 women, 7 men, 28.1 +- 4.8 years), BOLD only, CALC and MEM in 30-s
# and 3-min blocks.
# Replication study: 10 adults (5 women, 5 men, 31.8 +- 6.8 years), CALC and CTRL, matched voxel
# sizes, with the main study's group median CBV. In the code, sub-r070 to sub-r079.
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 20,2000p claims/epp-2025.yaml | tail -c +29001 | head -c 29500
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 20,2000p claims/epp-2025.yaml | tail -c +58501 | head -c 29800
```

```
S2h
  quote: For positive ∆BOLD (0.32%), we observed a canonical increase in ∆CBF (5.94%) and ∆CMRO2
    (3.54%). However, in the same voxels, a negative ∆BOLD (−0.29%) was associated with a much
    weaker ∆CBF (−0.47%), resulting in a positive ∆CMRO2 (1.68%).
  expected:
  - quantity: BOLD change, MEM against CTRL
    value: 0.32
    tolerance: 0.032
    unit: percent
  - quantity: CBF change, MEM against CTRL
    value: 5.94
    tolerance: 0.594
    unit: percent
  - quantity: CMRO2 change, MEM against CTRL
    value: 3.54
    tolerance: 0.354
    unit: percent
  - quantity: BOLD change, CALC against CTRL
    value: -0.29
    tolerance: 0.029
[... 496 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 60,420p entries/epp-2025/epp.py
```

```
def vols(sub):
    return VOL4 if int(re.sub(r"\D", "", sub)) < 56 else VOL2


def seed(claim, k=0):
    return zlib.crc32(f"epp-2025/{claim}".encode()) + k


# ---------------------------------------------------------------- files
_files, _local = {}, threading.local()


def session():
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
    return _local.s


def listing(tag=TAG):
    if tag not in _files:
[... 337 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 420,900p entries/epp-2025/epp.py
```

```
def events(sub):
    """Task blocks as (onset, duration); sub-p028 has no events file and takes the order that the
    29 other subjects with four conditions share, which is also the one in the code."""
    n = f"sub-{sub}/func/sub-{sub}_task-all_events.tsv"
    if not has(n):
        n = "sub-p027/func/sub-p027_task-all_events.tsv"
    e = table(n)
    return {k: list(zip(g.onset, g.duration)) for k, g in e.groupby("trial_type")}


def smooth_mask(vol, sig, mask):
    return ndimage.gaussian_filter(np.nan_to_num(vol), sig, truncate=3)[mask]


def contrasts_for(names, extra):
    c = {}
    def v(**k):
        w = np.zeros(len(names) + extra)
        for a, b in k.items():
            w[names.index(a)] = b
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=~/work/encore-registry/encore-registry/entries/epp-2025; python3 - <<'X'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025/epp.py');s=open(p).read()
s=s.replace('''out["tsnr_med"] = float(np.median(Y''','''out["tsnr_med"] = float(np.nanmedian(Y''')
s=s.replace('''        out["zcheck"][c] = (float(''','''        Zs[c] = z0
        out["zcheck"][c] = (float(''')
s=s.replace('''    out["zcheck"] = {}
    for c in Z:''','''    out["zcheck"], Zs = {}, {}
    for c in Z:''')
s=s.replace('''    del Y
    # ---- MNI BOLD''','''    out["native"] += native(sub, T, B, Zs, Y, br, gm & br, excl, conds, signs=[(1, "storedpos")])
    del Y
    # ---- MNI BOLD''')
s=s.replace('''def native(sub, T, B, Z, Y, br, gm, excl, conds):''','''def native(sub, T, B, Z, Y, br, gm, excl, conds, signs=((1, "pos"), (-1, "neg"))):''')
s=s.replace('''        for sgn, name in [(1, "pos"), (-1, "neg")]:''','''        for sgn, name in signs:''')
s=s.replace('''    rows = []
    for c in conds:
        ok = gm & ~excl[c]''','''    rows = []
    for c in conds if len(signs) == 2 else []:
        ok = gm & ~excl[c]''')
open(p,'w').write(s)
X
cat > t7.py <<'E'
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
from multiprocessing import Pool
def one(s):
    b=f"derivatives/sub-{s}/qmri/sub-{s}_space-T2_GM.nii"
    if not has(b): return s,'none'
    g=np.nan_to_num(nii(b)[0]);a,aff,zoom=nii(qmri(s,'space-T2_T2map'))
    mat=np.loadtxt(io.StringIO(fetch(f"derivatives/sub-{s}/anat/sub-{s}_desc-fmriprep_T2_to_T1w.mat").decode())) if s!='p029' else fit_mat(s,(a,aff,zoom))[0]
    p=segment_gm(s,aff,zoom,a.shape,mat);x,y=g>=.5,p>=.5
    f=nii(qmri(s,'task-control_space-T2_cbf'))[0]
    return s,'stored max %.2f'%g.max(),'n',x.sum(),y.sum(),'dice %.3f'%(2*(x&y).sum()/(x.sum()+y.sum())),'cbf med %.1f %.1f'%(np.nanmedian(f[x&(f>0)]),np.nanmedian(f[y&(f>0)]))
if __name__=='__main__':
    listing()
    with Pool(4) as p:
        for r in p.imap(one,[s for s in P40]):
            if r[1]!='none': print(*r,flush=True)
E
export OPENBLAS_NUM_THREADS=1; time timeout 400 v/bin/python t7.py 2>&1 | tail -40
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "^- id:" claims/epp-2025.yaml; awk '/^- id: fig2d-cmro2-in-clusters/{p=1} /^- id: figs2f-mem/{p=0} p' claims/epp-2025.yaml | head -c 28000
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; awk '/^- id: fig4a-voxel-classes/{p=1} p' claims/epp-2025.yaml | head -c 29500
```

```
p029 stored max 1.00 n 52605 67378 dice 0.825 cbf med 43.8 43.2
p040 stored max 1.00 n 45295 58394 dice 0.829 cbf med 27.7 27.1
p043 stored max 1.00 n 57995 68348 dice 0.843 cbf med 33.3 32.5
p044 stored max 1.00 n 45372 57966 dice 0.820 cbf med 31.3 31.0
p046 stored max 1.00 n 51594 64621 dice 0.835 cbf med 29.4 28.8
p047 stored max 1.00 n 54736 69500 dice 0.823 cbf med 38.8 38.2
p048 stored max 1.00 n 46279 56505 dice 0.855 cbf med 34.0 33.4
p049 stored max 1.00 n 52725 69073 dice 0.795 cbf med 25.9 25.7
p050 stored max 1.00 n 53243 65428 dice 0.834 cbf med 31.7 31.3
p051 stored max 1.00 n 45615 61242 dice 0.802 cbf med 33.6 33.0
p052 stored max 1.00 n 46676 58164 dice 0.825 cbf med 32.0 31.4
p054 stored max 1.00 n 63186 77304 dice 0.843 cbf med 31.7 31.5
p055 stored max 1.00 n 58527 67941 dice 0.846 cbf med 21.9 21.6
p058 stored max 1.00 n 56489 76516 dice 0.789 cbf med 36.3 36.1
p059 stored max 1.00 n 47631 58416 dice 0.853 cbf med 29.1 28.5
p060 stored max 1.00 n 53256 65806 dice 0.836 cbf med 30.1 29.6
p061 stored max 1.00 n 53643 68932 dice 0.799 cbf med 33.0 32.3
p063 stored max 1.00 n 41192 53454 dice 0.821 cbf med 29.2 29.1
p064 stored max 1.00 n 44813 56897 dice 0.824 cbf med 30.5 29.8
p065 stored max 1.00 n 45384 56076 dice 0.841 cbf med 31.7 31.3
[... 8 more lines not kept]
```

```
89:- id: table1-gm-baseline-values
122:- id: fig2a-pls-first-latent-variable
139:- id: fig2b-calc-positive-canonical
170:- id: fig2b-calc-negative-near-zero
197:- id: fig2c-native-calc-positive
242:- id: fig2c-native-calc-negative-none
260:- id: fig2c-no-negative-cbv-t2star
272:- id: tables1-oef-falls-calc-positive
296:- id: fig2d-cluster-counts
323:- id: fig2d-cmro2-in-clusters
348:- id: fig2d-auditory-clusters-opposed
368:- id: figs1-glm-masks-confirm
403:- id: figs2c-calc-rest-positive
445:- id: figs2c-calc-rest-negative-none
457:- id: figs2-pls-other-contrasts
479:- id: figs2g-mem-positive
512:- id: figs2g-mem-negative-none
527:- id: figs5-semiquantitative-calc-negative
563:- id: figs2h-conjunction-voxels
603:- id: figs2f-mem-positive-in-dmn
[... 323 more lines not kept]
```

```
- id: fig4a-voxel-classes
  statement: Of the voxels that respond with opposite BOLD signs in CALC and MEM, 48% are mixed
    (concordant in one task, discordant in the other), 35% concordant in both and 18% discordant in
    both.
  source: Results, Mixed voxels switch between concordant and discordant BOLD responses across
    tasks; Fig. 4a(iii)
  quote: The pie chart illustrates that most voxels (48%) were ‘mixed‘, and 35% and 18% were
    consistently concordant or discordant, respectively.
  expected:
  - quantity: mixed voxels
    value: 48
    tolerance: 4.8
    unit: percent
  - quantity: concordant only voxels
    value: 35
    tolerance: 3.5
    unit: percent
  - quantity: discordant only voxels
    value: 18
    tolerance: 1.8
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -e 's/    p=segment_gm.*/    p=segment_gm(s,aff,zoom,a.shape,mat);x=g>=.5/' -e "s/    return s,'stored max.*/    return s,*['%.1f:%.2f,%.3f'%(t,(p>=t).sum()\/x.sum(),2*(x\&(p>=t)).sum()\/(x.sum()+(p>=t).sum())) for t in (.5,.6,.7,.75,.8)]/" t7.py | sed '/cbf/d' > t7b.py
export OPENBLAS_NUM_THREADS=1; timeout 300 v/bin/python t7b.py 2>&1 | tail -30; date -u; free -g | head -2
```

```
p029 0.5:1.28,0.825 0.6:1.16,0.833 0.7:1.03,0.832 0.8:0.95,0.822 0.8:0.87,0.805
p040 0.5:1.29,0.829 0.6:1.15,0.843 0.7:1.01,0.843 0.8:0.93,0.833 0.8:0.83,0.812
p043 0.5:1.18,0.843 0.6:1.06,0.847 0.7:0.92,0.834 0.8:0.85,0.819 0.8:0.77,0.794
p044 0.5:1.28,0.820 0.6:1.16,0.832 0.7:1.04,0.834 0.8:0.97,0.827 0.8:0.89,0.815
p046 0.5:1.25,0.835 0.6:1.14,0.846 0.7:1.01,0.844 0.8:0.94,0.835 0.8:0.86,0.818
p047 0.5:1.27,0.823 0.6:1.16,0.830 0.7:1.05,0.827 0.8:0.98,0.820 0.8:0.90,0.807
p048 0.5:1.22,0.855 0.6:1.10,0.866 0.7:0.98,0.864 0.8:0.91,0.854 0.8:0.83,0.834
p049 0.5:1.31,0.795 0.6:1.18,0.803 0.7:1.05,0.799 0.8:0.97,0.791 0.8:0.89,0.777
p050 0.5:1.23,0.834 0.6:1.09,0.842 0.7:0.94,0.833 0.8:0.86,0.818 0.8:0.77,0.791
p051 0.5:1.34,0.802 0.6:1.21,0.814 0.7:1.06,0.814 0.8:0.97,0.806 0.8:0.88,0.790
p052 0.5:1.25,0.825 0.6:1.12,0.833 0.7:0.99,0.829 0.8:0.92,0.817 0.8:0.84,0.797
p054 0.5:1.22,0.843 0.6:1.12,0.849 0.7:1.01,0.845 0.8:0.95,0.838 0.8:0.89,0.824
p055 0.5:1.16,0.846 0.6:1.03,0.848 0.7:0.90,0.832 0.8:0.82,0.813 0.8:0.74,0.783
p058 0.5:1.35,0.789 0.6:1.24,0.796 0.7:1.11,0.796 0.8:1.03,0.789 0.8:0.95,0.777
p059 0.5:1.23,0.853 0.6:1.10,0.866 0.7:0.97,0.860 0.8:0.90,0.848 0.8:0.82,0.827
p060 0.5:1.24,0.836 0.6:1.11,0.845 0.7:0.99,0.840 0.8:0.91,0.828 0.8:0.83,0.808
p061 0.5:1.29,0.799 0.6:1.16,0.803 0.7:1.03,0.795 0.8:0.95,0.785 0.8:0.86,0.767
p063 0.5:1.30,0.821 0.6:1.18,0.834 0.7:1.06,0.838 0.8:0.99,0.834 0.8:0.91,0.824
p064 0.5:1.27,0.824 0.6:1.14,0.834 0.7:1.01,0.831 0.8:0.93,0.822 0.8:0.84,0.803
p065 0.5:1.24,0.841 0.6:1.11,0.853 0.7:0.98,0.849 0.8:0.91,0.839 0.8:0.83,0.820
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'X'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025/epp.py');s=open(p).read()
s=s.replace('return segment_gm(sub, t2aff, t2zoom, t2shape, mat) >= 0.5, "segmented"','return segment_gm(sub, t2aff, t2zoom, t2shape, mat) >= 0.7, "segmented"')
s=s.replace('''    dataset holds, after a smooth bias correction. Returns''','''    dataset holds, after a smooth bias correction, at a threshold of 0.7, where the mask has the
    same size as the stored ones in the subjects that have both (Dice 0.80 to 0.86). Returns''')
s=s.replace('''DAVIS_ALPHA = [0.38]''','''DAVIS_ALPHA = [0.30, 0.34, 0.38, 0.42, 0.46]''')
s=s.replace('''    out["davis_in"] = None
''','')
s=s.replace('''    M = {}
    for key, a in T.items():
        M[key] = warp(a)
''','''    M = {}
    for key, a in T.items():
        M[key] = warp(a)
    M["kept"] = warp((br & ~excl["control"]).astype(np.float32))    # method G's exclusions, CTRL
''')
open(p,'w').write(s)
X
cat > runall.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
from multiprocessing import Pool
def init():
    global G,W,C,P
    G=Grid();W,C=tissue(G);P=participants()
def one(s):
    try: r=load_subject(s,G,W,C,P)
    except Exception as e:
        import traceback; return s,traceback.format_exc()
    pickle.dump(r,open(f'sub/{s}.pkl','wb')); return s,round(r['seconds']),r['gm_source'],round(r['M'],2),{k:np.round(v,3) for k,v in r['zcheck'].items()},{k:np.round(v,3) for k,v in r['check'].items() if 'warp' not in k},min(v for k,v in r['check'].items() if 'warp' in k)
if __name__=='__main__':
    os.makedirs('sub',exist_ok=True); listing()
    with Pool(4,init,maxtasksperchild=None) as p:
        for r in p.imap_unordered(one,sys.argv[1:] or P40): print(*r,flush=True)
E
export OPENBLAS_NUM_THREADS=1; time v/bin/python runall.py > runall.txt 2>&1; cut -c1-420 runall.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in https://api.github.com/repos/brainspaces/glasser360/contents "https://api.github.com/search/repositories?q=glasser+atlas+MNI" https://neurovault.org/api/collections/1549/images/; do echo "== $u"; curl -sS -m 30 "$u" | head -c 2500; done; cat list.txt | head -5; v/bin/python q.py 'r07' | head -80; v/bin/python q.py 'dp0' | head -30
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; bash filt.sh code 2>/dev/null | head -2; cat Replication_data_analyses.txt | head -c 28000
```

```
real	6m18.416s
user	19m29.614s
sys	2m9.022s
p020 42 segmented 11.03 {'calccontrol': array([4.5300e-01, 3.2200e-01, 0.0000e+00, 4.0930e+03, 1.0535e+04]), 'memcontrol': array([4.1500e-01, 4.0700e-01, 0.0000e+00, 1.2869e+04, 3.5790e+04]), 'calcrest': array([6.5200e-01, 6.4200e-01, 0.0000e+00, 1.1043e+04, 1.5250e+04])} {'semi_mem_oef': array([0.79 , 0.012]), 'semi_mem_cmro2': array([0.836, 4.666])} 0.9999999933963529
p023 43 segmented 11.7 {'calccontrol': array([3.9500e-01, 5.4700e-01, 0.0000e+00, 2.2461e+04, 2.2836e+04]), 'memcontrol': array([4.580e-01, 3.310e-01, 0.000e+00, 4.853e+03, 8.673e+03]), 'calcrest': array([4.8800e-01, 5.5700e-01, 0.0000e+00, 2.7360e+04, 2.4574e+04])} {'semi_calc_oef': array([0.923, 0.01 ]), 'semi_calc_cmro2': array([0.931, 2.454]), 'semi_mem_oef': array([0.922, 0.007]), 'semi_mem_cmro2': array([0.931,
p021 44 segmented 11.55 {'calccontrol': array([3.710e-01, 3.380e-01, 0.000e+00, 3.780e+03, 9.102e+03]), 'memcontrol': array([4.3200e-01, 2.7100e-01, 0.0000e+00, 2.4360e+03, 1.0983e+04]), 'calcrest': array([5.4500e-01, 5.1500e-01, 0.0000e+00, 1.0238e+04, 1.7427e+04])} {'semi_calc_oef': array([0.941, 0.005]), 'semi_calc_cmro2': array([0.959, 1.013]), 'semi_mem_oef': array([0.939, 0.007]), 'semi_mem_cmro2': array([0.956
p019 44 segmented 9.88 {'calccontrol': array([3.300e-01, 3.220e-01, 0.000e+00, 4.715e+03, 6.697e+03]), 'memcontrol': array([2.7500e-01, 2.9300e-01, 0.0000e+00, 4.8340e+03, 1.0307e+04]), 'calcrest': array([3.1300e-01, 4.4800e-01, 0.0000e+00, 1.4596e+04, 1.9149e+04])} {'semi_calc_oef': array([0.806, 0.007]), 'semi_calc_cmro2': array([0.932, 1.87 ]), 'semi_mem_oef': array([0.802, 0.01 ]), 'semi_mem_cmro2': array([0.939,
p027 44 segmented 12.15 {'calccontrol': array([4.2000e-01, 4.6400e-01, 0.0000e+00, 2.3471e+04, 3.5241e+04]), 'memcontrol': array([4.1700e-01, 3.1000e-01, 0.0000e+00, 5.6010e+03, 2.2532e+04]), 'calcrest': array([4.5600e-01, 5.0800e-01, 0.0000e+00, 2.8111e+04, 4.7166e+04])} {'semi_calc_oef': array([0.881, 0.012]), 'semi_
[... 60 more lines not kept]
```

```
== https://api.github.com/repos/brainspaces/glasser360/contents
[
  {
    "name": "README.md",
    "path": "README.md",
    "sha": "532c7742208e93660ff35c589a80011c5b5d48d0",
    "size": 108,
    "url": "https://api.github.com/repos/brainspaces/glasser360/contents/README.md?ref=master",
    "html_url": "https://github.com/brainspaces/glasser360/blob/master/README.md",
    "git_url": "https://api.github.com/repos/brainspaces/glasser360/git/blobs/532c7742208e93660ff35c589a80011c5b5d48d0",
    "download_url": "https://raw.githubusercontent.com/brainspaces/glasser360/master/README.md",
    "type": "file",
    "_links": {
      "self": "https://api.github.com/repos/brainspaces/glasser360/contents/README.md?ref=master",
      "git": "https://api.github.com/repos/brainspaces/glasser360/git/blobs/532c7742208e93660ff35c589a80011c5b5d48d0",
      "html": "https://github.com/brainspaces/glasser360/blob/master/README.md"
    }
  },
  {
    "name": "glasser360MNI.nii.gz",
[... 75 more lines not kept]
```

```
### [0] code
import warnings
warnings.filterwarnings('ignore')
warnings.simplefilter('ignore')
import pandas as pd # for creation of data frames
import numpy as np #
import pyls # PLS: behavioral and mean-centered
import seaborn as sns
import nibabel as nib # for loading niftis etc. as arrays
import matplotlib.pyplot as plt # for plotting data
#the output of plotting commands is displayed inline, directly below the code cell that produced it
%matplotlib inline 
import os,glob
from nilearn import plotting, input_data, image #for plotting & working with niftis
from scipy import stats 

import pathlib
import pyxnat

###################### update path!! #####################################
[... 693 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'X'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025/epp.py');s=open(p).read()
a=s.index('    for k in range(4):\n        try:\n            r = session().get(listing()[name]["urls"][0], stream=True');b=s.index('    head = g.read(352)')
s=s[:a]+'    g = gzip.GzipFile(fileobj=io.BytesIO(fetch(name)))     # compressed file held in memory\n'+s[b:]
open(p,'w').write(s)
X
(time v/bin/python runall.py p051) 2>&1 | cut -c1-300 | tail -5
python3 - <<'E'
import json
f=json.load(open('files.json'));f=f if isinstance(f,list) else f.get('files',f)
import re
for x in f:
    n=x['filename']
    if re.search(r'sub-p03[34].*(bold|motion|confound|mc|par)',n) or re.search(r'r07[05]/|sub-r07[05]',n) or re.search('dp007|dp012',n): print(round(x['size']/1e6,2),n)
E
grep -n -i "glasser" A_preprocessing.txt | head; grep -n "events\|onsets" D_Fig2C_native_space_analysis.txt | head; curl -s https://api.github.com/repos/brainspaces/glasser360/commits | head -c 300; cat ../w/code/README* | head -40
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g1.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
G=Grid()
S={s:pickle.load(open(f'sub/{s}.pkl','rb')) for s in P40 if os.path.exists(f'sub/{s}.pkl')}
subs=list(S);p30=[s for s in subs if s in P30];p10=[s for s in subs if s in P10]
def A(key,ss): return np.stack([S[s]['mni'][key] for s in ss])
nb=[s for s in subs if ('boldmed','calc') in S[s]['mni']]
def bdiff(ss,t,b,single):
    return np.stack([S[s]['mni'][('bold',t+b)] if not single else 100*(S[s]['mni'][('boldmed',t)]-S[s]['mni'][('boldmed',b)])/S[s]['single'][b] for s in ss])
def show(name,d,k=0):
    P=PLS(np.nan_to_num(d),np.random.default_rng(k));m=clusters(G,P.bsr,2,30);print(name,'n',len(d),'p %.4f'%P.p,'pos',(m>0).sum(),'neg',(m<0).sum());return P,m
M={}
for sg in (0,1):
    M['cc',sg]=show(f'BOLD calccontrol single={sg}',bdiff(nb,'calc','control',sg))
    b3=[s for s in nb if s in p30]
    M['cc30',sg]=show(f'BOLD cc30 single={sg}',bdiff(b3,'calc','control',sg))
    M['mc',sg]=show(f'BOLD memcontrol single={sg}',bdiff(b3,'mem','control',sg))
    M['cr',sg]=show(f'BOLD calcrest single={sg}',bdiff(b3,'calc','rest',sg))
for p in ('cbf','cmro2','T2Smap'):
    M[p]=show(p,A(('calc',p),subs)-A(('control',p),subs)); show(p+' mem',A(('mem',p),p30)-A(('control',p),p30)); show(p+' calcrest',A(('calc',p),p30)-A(('rest',p),p30))
M['cbv']=show('cbv10',A(('calc','cbv'),p10)-A(('control','cbv'),p10))
def grp(t,b,p,ss): return nmed(pct(A((t,p),ss),A((b,p),ss)))
def grpsemi(con,p,ss,b): return nmed(pct(A(('semi',con,p),ss),A((b,p),ss)))
for sg in (0,1):
    m=M['cc',sg][1]; B=np.median(bdiff(nb,'calc','control',0),0);c=grp('calc','control','cbf',subs);o=grp('calc','control','cmro2',subs);so=grpsemi('calccontrol','cmro2',subs,'control')
    for sgn in (1,-1):
        k=m==sgn;r=c[k]/o[k];rs=c[k]/so[k]
        opp=np.sign(B[k])*np.sign(so[k])<0
        print('CC single',sg,sgn,'bold %.3f cbf %.2f cmro2 %.2f semi %.2f n-vox %.2f n-med %.2f'%(np.median(B[k]),np.median(c[k]),np.median(o[k]),np.median(so[k]),np.median(r),np.median(c[k])/np.median(o[k])),'discordant %.1f (full %.1f) dmn %.1f'%(100*opp.mean(),100*(np.sign(B[k])*np.sign(o[k])<0).mean(),100*opp[G.net[k]==7].mean()),'n conc %.2f %.2f'%(np.median(rs[~opp]),np.median(c[k][~opp])/np.median(so[k][~opp])))
    for con,t,b,ss in (('mc','mem','control',p30),('cr','calc','rest',p30)):
        m=M[con,sg][1];B2=np.median(bdiff(b3,t,b,0),0);c2=grp(t,b,'cbf',ss);o2=grp(t,b,'cmro2',ss);so2=grpsemi(t+b,'cmro2',ss,b)
        for sgn in (1,-1):
            k=m==sgn;print(con,sg,sgn,'bold %.3f cbf %.2f cmro2 %.2f semi %.2f'%tuple(np.median(x[k]) for x in (B2,c2,o2,so2)),'disc %.1f'%(100*(np.sign(B2[k])*np.sign(so2[k])<0).mean()),'DMN %.1f'%(100*(G.net[k&(G.net>0)]==7).mean()))
E
export OPENBLAS_NUM_THREADS=3; time v/bin/python g1.py; date -u
```

Result: the fetched text is not kept.

```
entries/epp-2025/epp.py:306: RuntimeWarning: overflow encountered in matmul
  b *= np.sign(b @ self.d)[:, None]
/tmp/claude-1001/w/g1.py:29: RuntimeWarning: Mean of empty slice
  print('CC single',sg,sgn,'bold %.3f cbf %.2f cmro2 %.2f semi %.2f n-vox %.2f n-med %.2f'%(np.median(B[k]),np.median(c[k]),np.median(o[k]),np.median(so[k]),np.median(r),np.median(c[k])/np.median(o[k])),'discordant %.1f (full %.1f) dmn %.1f'%(100*opp.mean(),100*(np.sign(B[k])*np.sign(o[k])<0).mean(),100*opp[G.net[k]==7].mean()),'n conc %.2f %.2f'%(np.median(rs[~opp]),np.median(c[k][~opp])/np.median(so[k][~opp])))
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/fromnumeric.py:3862: RuntimeWarning: Mean of empty slice
  return _methods._mean(a, axis=axis, dtype=dtype,
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in divide
  ret = ret.dtype.type(ret / rcount)
/tmp/claude-1001/w/g1.py:33: RuntimeWarning: Mean of empty slice
  k=m==sgn;print(con,sg,sgn,'bold %.3f cbf %.2f cmro2 %.2f semi %.2f'%tuple(np.median(x[k]) for x in (B2,c2,o2,so2)),'disc %.1f'%(100*(np.sign(B2[k])*np.sign(so2[k])<0).mean()),'DMN %.1f'%(100*(G.net[k&(G.net>0)]==7).mean()))
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/_core/_methods.py:142: RuntimeWarning: invalid value encountered in scalar divide
  ret = ret.dtype.type(ret / rcount)
/tmp/claude-1001/w/g1.py:29: RuntimeWarning: Mean of empty slice
  print('CC single',sg,sgn,'bold %.3f cbf %.2f cmro2 %.2f semi %.2f n-vox %.2f n-med %.2f'%(np.median(B[k]),np.median(c[k]),np.median(o[k]),np.median(so[k]),np.median(r),np.median(c[k])/np.median(o[k])),'discordant %.1f (full %.1f) dmn %.1f'%(100*opp.mean(),100*(np.sign(B[k])*np.sign(o[k])<0).mean(),100*opp[G.net[k]==7].mean()),'n conc %.2f %.2f'%(np.median(rs
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "NETS\|MASK =\|DATASET" ~/work/encore-registry/encore-registry/entries/epp-2025/epp.py | head; cat > g0.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
G=Grid();print(NETS,np.bincount(G.net))
S={s:pickle.load(open(f'sub/{s}.pkl','rb')) for s in P40 if os.path.exists(f'sub/{s}.pkl')}
print(len(S),{s:(round(r['tsnr_med'],1) if 'tsnr_med' in r else None) for s,r in S.items()})
low=[]
for s,r in S.items():
    m=r['mni']
    if ('boldmed','control') in m:
        b=m['boldmed','control'];low.append((s,int((b<0.1*np.median(b)).sum()),int((b<0.25*np.median(b)).sum()),float(np.nanmax(np.abs(m['bold','calccontrol'])))))
print(low)
E
v/bin/python g0.py; cat > ls3.py <<'E'
import json,re,sys
f=json.load(open('files.json'));print(type(f),list(f)[:3])
it=f.values() if isinstance(f,dict) and isinstance(next(iter(f.values())),dict) else None
if it is None:
    L=open('list.txt').read().split('\n'); 
    for l in L:
        if re.search(sys.argv[1],l): print(l[:170])
else:
    for x in it:
        if re.search(sys.argv[1],x['filename']): print(round(x['size']/1e6,2),x['filename'])
E
head -c 300 files.json; python3 ls3.py 'sub-r075|sub-p033/func|sub-p033/.*(motion|conf)|Glasser|CBV_corr' | head -90; python3 ls3.py 'sub-dp01[24]|sub-dp007' | head -40
```

```
38:DATASET, TAG = "ds004873", "2.0.7"
46:MASK = "derivatives/task-all_space-MNI152_res-2_SNR_YEO_group_mask.nii.gz"
47:NETS = ["VIS", "SMN", "DAN", "VAN", "FPN", "DMN"]
83:             '{filename size annexed directory id urls}}}' % (DATASET, tag))
182:        for k, n in enumerate(NETS, 1):
['VIS', 'SMN', 'DAN', 'VAN', 'FPN', 'DMN'] [ 4220 10617  8555  7862  6923  9859 14129]
39 {'p019': 78.7, 'p020': 65.8, 'p021': 80.1, 'p023': 90.8, 'p026': 64.4, 'p027': 67.3, 'p028': 75.6, 'p029': 94.9, 'p030': 85.3, 'p031': 61.2, 'p032': 66.3, 'p033': 74.3, 'p034': 76.5, 'p035': 76.7, 'p036': 95.2, 'p037': 81.8, 'p038': 91.2, 'p039': 87.9, 'p040': 80.3, 'p043': 66.0, 'p044': 83.0, 'p046': 81.5, 'p047': 86.6, 'p048': 82.7, 'p049': 68.3, 'p050': 93.8, 'p052': 85.7, 'p054': 65.3, 'p055': 86.4, 'p058': 86.6, 'p059': 108.8, 'p060': 87.4, 'p061': 93.6, 'p063': 99.0, 'p064': 103.3, 'p065': 78.0, 'p066': 76.2, 'p067': None, 'p068': 82.8}
[('p019', 1013, 2359, 831.5885009765625), ('p020', 574, 1436, 2167.910400390625), ('p021', 394, 1083, 38.724178314208984), ('p023', 1078, 2528, 438.81170654296875), ('p026', 723, 1557, 44012.7890625), ('p027', 989, 2482, 3325.729736328125), ('p028', 1291, 2503, 391.4633483886719), ('p029', 704, 1691, 2881.85205078125), ('p030', 1362, 3378, 1316.3760986328125), ('p031', 601, 1728, 716.3823852539062), ('p032', 709, 2007, 455.2145690917969), ('p033', 1466, 3122, 2518.164306640625), ('p034', 532, 1392, 219.7663116455078), ('p035', 953, 2129, 85.8621597290039), ('p036', 1144, 2472, 347.3410949707031), ('p037', 1864, 3700, 1754.7967529296875), ('p038', 746, 1842, 28438.107421875), ('p039', 836, 1950, 185.80039978027344), ('p040', 2097, 3994, 544.7349243164062), ('p043', 2618, 4770, 21097.744140625), ('p044', 2812, 5843, 581.07958984375), ('p046', 657, 1662, 8297.576171875), ('p047', 448, 1468, 9195.2939453125), ('p048', 1503, 3138, 2485.9580078125), ('p049', 1250, 2445, 674.1455688476562), ('p050', 1563, 2855, 3103.6240234375), ('p052', 1780, 3525, 654.89538
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls sub | wc -l; (time v/bin/python runall.py p051) 2>&1 | cut -c1-300 | tail -12 & 
cat > ls3.py <<'E'
import json,re,sys
f=json.load(open('files.json'))['data']['snapshot']['files']
for x in f:
    if not x['directory'] and re.search(sys.argv[1],x['filename']): print(round(x['size']/1e6,2),x['filename'])
E
python3 ls3.py 'sub-r075|sub-p033/func|sub-p033/.*(motion|conf)|Glasser|CBV_corr|N40'; python3 ls3.py 'sub-dp01[24]/|sub-dp007/' | head -40; python3 ls3.py 'sub-p034/(func|perf)|^sub-p034'; wait; ls sub | wc -l
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "atlasreader\|sphere\|Spheres\|create_output\|radius" -A12 G_FigS2.txt | head -150; ls; python3 -c "
t=open('C_Fig2A_PLS.txt').read();print(t[:9000])"
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/btzt6gedq.txt

Preview (first 2KB):
39
0.0 sub-r075/func/sub-r075_task-all_bold.json
57.89 sub-r075/func/sub-r075_task-all_bold.nii.gz
0.0 sub-r075/func/sub-r075_task-all_events.tsv
0.0 sub-r075/anat/sub-r075_T1w.json
14.34 sub-r075/anat/sub-r075_T1w.nii.gz
0.0 sub-r075/anat/sub-r075_echo-01_MESE.json
0.37 sub-r075/anat/sub-r075_echo-01_MESE.nii.gz
0.0 sub-r075/anat/sub-r075_echo-02_MESE.json
0.37 sub-r075/anat/sub-r075_echo-02_MESE.nii.gz
0.0 sub-r075/anat/sub-r075_echo-03_MESE.json
0.35 sub-r075/anat/sub-r075_echo-03_MESE.nii.gz
0.0 sub-r075/anat/sub-r075_echo-04_MESE.json
0.34 sub-r075/anat/sub-r075_echo-04_MESE.nii.gz
0.0 sub-r075/anat/sub-r075_echo-05_MESE.json
0.33 sub-r075/anat/sub-r075_echo-05_MESE.nii.gz
[... 22 more lines not kept]
```

```
215:from atlasreader import create_output
216-
217-func_BSR_cluster_thr_nii = results_dir + '/N' + N_subj +'_BSR_meanPLS_func_clusterBSR'+contrast+'.nii.gz'
218-inverse_MNI_affine = np.linalg.inv(nib.load(func_BSR_cluster_thr_nii).affine)
219-
220-results_dir_CBF = results_dir + '/N' + N_subj + 'CBF_peaks'
221-
222-##BSR image 
223-BSR_cluster_thr_nii = results_dir + '/N' + N_subj +'_BSR_meanPLS_cbf_clusterBSR'+contrast+'.nii.gz'
224-plot = plotting.plot_img(BSR_cluster_thr_nii, bg_img=MNI_2mm_brain, cmap=BlueRed,threshold=0, vmin=-5, vmax=5, display_mode='z', cut_coords=coords)
225-
226-
227-
228:## create cluster output with atlasreader
229:create_output(BSR_cluster_thr_nii, cluster_extent=100, outdir= results_dir_CBF)
230-
231:## this csv file is automatically created via atlasreader
232-CBF_pd = pd.read_csv(results_dir + '/N' + N_subj + 'CBF_peaks/N' + N_subj +'_BSR_meanPLS_cbf_clusterBSR'+contrast+'_peaks.csv')
233-#Image(results_dir + '/N' + N_subj + 'CBF_peaks/N' + N_subj +'_BSR_meanPLS_CBF_'+contrast+'.png')
234-
[... 389 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 ls3.py 'derivatives/sub-r075' | grep -v json; echo; python3 ls3.py 'derivatives/sub-r070' | grep -v json|cut -c1-140; python3 ls3.py 'sub-dp012/|derivatives/sub-dp0' | grep -v json | head -30; python3 ls3.py 'derivatives/sub-p034/(func|perf)|^sub-p034/(func|perf)'; python3 ls3.py '^derivatives/[^/]*$'
```

```
<persisted-output>
Output too large (43KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/b52916i45.txt

Preview (first 2KB):
12.66 derivatives/sub-r075/qmri/sub-r075_task-calc_acq-epi_asl.nii.gz
0.44 derivatives/sub-r075/qmri/sub-r075_task-calc_base-control_space-lowres_desc-semi-quant_cmro2.nii.gz
0.47 derivatives/sub-r075/qmri/sub-r075_task-calc_base-control_space-lowres_desc-semi-quant_oef.nii.gz
1.47 derivatives/sub-r075/qmri/sub-r075_task-calc_space-MNI152-lowres_cbf.nii.gz
0.73 derivatives/sub-r075/qmri/sub-r075_task-calc_space-MNI152-lowres_cmro2.nii.gz
0.81 derivatives/sub-r075/qmri/sub-r075_task-calc_space-MNI152-lowres_oef.nii.gz
0.58 derivatives/sub-r075/qmri/sub-r075_task-calc_space-lowres_R2prime.nii.gz
0.58 derivatives/sub-r075/qmri/sub-r075_task-calc_space-lowres_cbf.nii.gz
0.4 derivatives/sub-r075/qmri/sub-r075_task-calc_space-lowres_cbv.nii.gz
0.25 derivatives/sub-r075/qmri/sub-r075_task-calc_space-lowres_cmro2.nii.gz
0.23 derivatives/sub-r075/qmri/sub-r075_task-calc_space-lowres_oef.nii.gz
12.6 derivatives/sub-r075/qmri/sub-r075_task-control_acq-epi_asl.nii.gz
1.49 derivatives/sub-r075/qmri/sub-r075_task-control_space-MNI152-lowres_cbf.nii.gz
0.79 derivatives/sub-r075/qmri/sub-r075_task-control_space-MNI152-lowres_cmro2.nii.gz
0.58 derivatives/sub-r075/qmri/sub-r075_task-control_space-lowres_R2prime.nii.gz
0.59 derivatives/sub-r075/qmri/sub-r075_task-control_space-lowres_cbf.nii.gz
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 260,312p ~/work/encore-registry/encore-registry/paper/10.1038-s41593-025-02132-9.txt 2>/dev/null | cut -c1-3000 || ls ~/work/encore-registry/encore-registry/paper; grep -n -i "3-min\|3 min\|realign\|control study\|motion" ~/work/encore-registry/encore-registry/paper/10.1038-s41593-025-02132-9.txt | cut -c1-900; v/bin/python - <<'E'
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
for s in ('dp012','dp007'):
    for n in sorted(listing()):
        if n.startswith(f'sub-{s}/func') and n.endswith('tsv'): print(n); print(table(n).to_string()[:1800])
        if n.startswith(f'sub-{s}/func') and n.endswith('bold.json'):
            j=json.loads(fetch(n));print(n,{k:v for k,v in j.items() if k in('RepetitionTime','EchoTime','TaskName','PhaseEncodingDirection','MultibandAccelerationFactor')})
print(fetch('README').decode()[:200])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/b52916i45.txt; grep -n 'sub-r075\|sub-r070' $F | grep -v 'qmri' | cut -c1-170; grep 'sub-dp' $F | cut -c1-150| head -20; grep -v 'sub-' $F | cut -c1-150 | head -60; grep 'sub-p034' $F | cut -c1-170; python3 ls3.py 'longblock_bold.nii|localizer_bold.nii'
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/bvlvi9q6e.txt

Preview (first 2KB):
20:650.32 derivatives/sub-r075/func/sub-r075_task-all_space-MNI152-lowres_desc-preproc_bold.nii.gz
21:1.52 derivatives/sub-r075/func/sub-r075_task-calccontrol_space-MNI152_BOLD_percchange.nii.gz
22:0.58 derivatives/sub-r075/func/sub-r075_task-calccontrol_space-lowres_BOLD_percchange.nii.gz
23:166.52 derivatives/sub-r075/func/sub-r075_task-locmem_space-lowres_desc-preproc_bold.nii.gz
24:0.08 derivatives/sub-r075/anat/sub-r075_BrMsk_CSF_space-lowres.nii.gz
25:0.34 derivatives/sub-r075/anat/sub-r075_echo-01_imaginary_task-calc_acq-MoCoHR_MEGRE.nii.gz
26:0.34 derivatives/sub-r075/anat/sub-r075_echo-01_imaginary_task-calc_acq-MoCoQR_MEGRE.nii.gz
27:0.33 derivatives/sub-r075/anat/sub-r075_echo-01_imaginary_task-calc_acq-fullres_MEGRE.nii.gz
28:0.36 derivatives/sub-r075/anat/sub-r075_echo-01_imaginary_task-control_acq-MoCoHR_MEGRE.nii.gz
29:0.36 derivatives/sub-r075/anat/sub-r075_echo-01_imaginary_task-control_acq-MoCoQR_MEGRE.nii.gz
30:0.35 derivatives/sub-r075/anat/sub-r075_echo-01_imaginary_task-control_acq-fullres_MEGRE.nii.gz
31:0.34 derivatives/sub-r075/anat/sub-r075_echo-01_real_task-calc_acq-MoCoHR_MEGRE.nii.gz
32:0.34 derivatives/sub-r075/anat/sub-r075_echo-01_real_task-calc_acq-MoCoQR_MEGRE.nii.gz
33:0.33 derivatives/sub-r075/anat/sub-r075_echo-01_real_task-calc_acq-fullres_MEGRE.nii.gz
34:0.36 derivatives/sub-r075/anat/sub-r075_echo-01_real_task-control_acq-MoCoHR_MEGRE.nii.gz
35:0.36 derivatives/sub-r075/anat/sub-r075_echo-01_real_task-control_acq-MoCoQR_MEGRE.nii.gz
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
t=open('Replication_data_analyses.txt').read();i=t.find('## normalize to MNI');print(len(t));import re
for m in re.finditer(r'### \[(\d+)\]',t): pass
k=t.find('### [19]');print(t[k:k+22000])
E
```

```
215371
### [19] markdown
## plot all percchange images in lowres space

### [20] code
task='calc'
baseline='control'

for i, ID in enumerate(sids): #loop over subjects
    sub = "sub-r{:03d}".format(ID) # subject id, eg 'p021'
    subj_id = "r{:03d}".format(ID) # subject id, eg 'p021'
    print(sub)
    
    dir_deriv = os.path.join(data_dir, 'derivatives',  sub)
    dir_deriv_anat = os.path.join(data_dir, 'derivatives',  sub, 'anat')
    dir_deriv_func = os.path.join(data_dir, 'derivatives',  sub, 'func')
    dir_deriv_qmri = os.path.join(data_dir, 'derivatives',  sub, 'qmri')
    
    T1w_lowres = os.path.join(dir_deriv_anat,  sub + '_space-lowres_T1w.nii.gz')
    T1w_lowres_mask = os.path.join(dir_deriv_anat,   sub + '_space-lowres_T1w_mask.nii.gz')
[... 424 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cnt.py <<'E'
import json,re,collections
f=json.load(open('files.json'))['data']['snapshot']['files']
d=collections.defaultdict(list)
for x in f:
    n=x['filename']
    if x['directory'] or n.endswith('json') or re.search('MEGRE|MESE',n): continue
    m=re.search(r'sub-(r07\d)',n)
    if m: d[re.sub('r07\d','rX',n)].append((m[1][-1],x['size']))
for k,v in sorted(d.items()): print(''.join(a for a,_ in v),round(sum(s for _,s in v)/len(v)/1e6,1),k)
print()
for x in f:
    n=x['filename']
    if not x['directory'] and ('dp0' in n and n.endswith('.nii.gz') and not 'MESE' in n and ('dp012' in n or 'bold' in n)) or (n.startswith('derivatives') and n.count('/')<2): print(round(x['size']/1e6,1),n)
    if 'sub-p034' in n and ('func' in n or 'perf' in n) and not n.endswith('json'): print(round(x['size']/1e6,1),n)
E
python3 cnt.py
```

```
/tmp/claude-1001/w/cnt.py:8: SyntaxWarning: invalid escape sequence '\d'
  if m: d[re.sub('r07\d','rX',n)].append((m[1][-1],x['size']))
9876543210 0.1 derivatives/sub-rX/anat/sub-rX_BrMsk_CSF_space-lowres.nii.gz
9876543210 0.9 derivatives/sub-rX/anat/sub-rX_space-T2_T1w.nii.gz
9876543210 0.0 derivatives/sub-rX/anat/sub-rX_space-T2_to_space-lowres.nii.gz
9876543210 0.4 derivatives/sub-rX/anat/sub-rX_space-lowres_T1w.nii.gz
5 650.3 derivatives/sub-rX/func/sub-rX_task-all_space-MNI152-lowres_desc-preproc_bold.nii.gz
5 1.5 derivatives/sub-rX/func/sub-rX_task-calccontrol_space-MNI152_BOLD_percchange.nii.gz
9876543210 0.5 derivatives/sub-rX/func/sub-rX_task-calccontrol_space-lowres_BOLD_percchange.nii.gz
9876543210 143.6 derivatives/sub-rX/func/sub-rX_task-locmem_space-lowres_desc-preproc_bold.nii.gz
9876543210 12.7 derivatives/sub-rX/qmri/sub-rX_task-calc_acq-epi_asl.nii.gz
9876543210 0.4 derivatives/sub-rX/qmri/sub-rX_task-calc_base-control_space-lowres_desc-semi-quant_cmro2.nii.gz
9876543210 0.4 derivatives/sub-rX/qmri/sub-rX_task-calc_base-control_space-lowres_desc-semi-quant_oef.nii.gz
5 1.5 derivatives/sub-rX/qmri/sub-rX_task-calc_space-MNI152-lowres_cbf.nii.gz
5 0.7 derivatives/sub-rX/qmri/sub-rX_task-calc_space-MNI152-lowres_cmro2.nii.gz
5 0.8 derivatives/sub-rX/qmri/sub-rX_task-calc_space-MNI152-lowres_oef.nii.gz
9876543210 0.6 derivatives/sub-rX/qmri/sub-rX_task-calc_space-lowres_R2prime.nii.gz
9876543210 0.6 derivatives/sub-rX/qmri/sub-rX_task-calc_space-lowres_cbf.nii.gz
9876543210 0.3 derivatives/sub-rX/qmri/sub-rX_task-calc_space-lowres_cbv.nii.gz
9876543210 0.4 derivatives/sub-rX/qmri/sub-rX_task-calc_space-lowres_cmro2.nii.gz
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; time uv pip install --python v/bin/python antspyx 2>&1 | tail -3; time uv pip install --python v/bin/python pingouin atlasreader 2>&1 | tail -3
```

```
- scipy==1.18.1
 + scipy==1.15.3
 + webcolors==26.12.1

real	0m2.484s
user	0m0.829s
sys	0m0.568s
 + tabulate==0.10.0
 + tifffile==2027.1.1
 + xarray==2026.12.0

real	0m0.762s
user	0m0.265s
sys	0m0.253s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > z1.py <<'E'
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
from multiprocessing import Pool
def one(s):
    try: z,aff,zo=nii(f"derivatives/sub-{s}/func/sub-{s}_1stlevel_calccontrol_space-T2.nii.gz")
    except KeyError: return s,'none'
    br=nii(f'derivatives/sub-{s}/anat/sub-{s}_BrMsk_CSF.nii')[0]>.5
    t2,a2,_=nii(qmri(s,'space-T2_T2map'));p=z>2.5
    g=stream4d(f"derivatives/sub-{s}/func/sub-{s}_task-all_space-T2_desc-preproc_bold.nii.gz");h,sh=next(g);t,b=next(g);b=b[...,0]
    ep=b>.3*np.percentile(b,95)
    o=[]
    for nm,A in [('as',z),('x',z[::-1]),('y',z[:,::-1]),('xy',z[::-1,::-1])]: o.append(round(float((A>2.5)[br].sum()/max(1,p.sum())),2))
    return s,z.shape,'affine eq',np.allclose(aff,a2,atol=.01),np.allclose(h.get_best_affine(),a2,atol=.01),'frac z>2.5 in brain as/x/y/xy',o,'epi-brain dice %.2f'%(2*(ep&br).sum()/(ep.sum()+br.sum())),'zmax %.1f'%z.max(), 'nz outside',int(((z>0)&~br).sum())
if __name__=='__main__':
    listing()
    with Pool(4) as p:
        for r in p.imap(one,sys.argv[1].split(',')): print(*r,flush=True)
E
time v/bin/python z1.py p029,p030,p032,p033,p048,p064,p034,p050,p037,p039,p019,p020
```

```
p029 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.74, 0.74, 0.65, 0.65] epi-brain dice 0.94 zmax 9.3 nz outside 7620
p030 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.63, 0.64, 0.51, 0.51] epi-brain dice 0.93 zmax 8.4 nz outside 4131
p032 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.74, 0.74, 0.36, 0.36] epi-brain dice 0.95 zmax 11.3 nz outside 9487
p033 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.87, 0.84, 0.83, 0.83] epi-brain dice 0.91 zmax 10.6 nz outside 1694
p048 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.61, 0.62, 0.46, 0.47] epi-brain dice 0.93 zmax 6.6 nz outside 8120
p064 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.71, 0.71, 0.71, 0.71] epi-brain dice 0.92 zmax 11.4 nz outside 7841
p034 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.85, 0.85, 0.58, 0.59] epi-brain dice 0.94 zmax 15.1 nz outside 8343
p050 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.82, 0.82, 0.63, 0.63] epi-brain dice 0.93 zmax 14.8 nz outside 9060
p037 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.65, 0.66, 0.51, 0.5] epi-brain dice 0.92 zmax 9.5 nz outside 11518
p039 (112, 112, 35) affine eq True True frac z>2.5 in brain as/x/y/xy [0.75, 0.73, 0.45, 0.46] epi-brain dice 0.94 zmax 9.4 nz outside 9410
p019 (112, 112, 30) affine eq True True frac z>2.5 in brain as/x/y/xy [0.74, 0.72, 0.42, 0.42] epi-brain dice 0.96 zmax 8.1 nz outside 3490
p020 (112, 112, 30) affine eq True True frac z>2.5 in brain as/x/y/xy [0.78, 0.77, 0.75, 0.71] epi-brain dice 0.96 zmax 10.7 nz outside 3087

real	0m16.012s
user	0m10.591s
sys	0m9.213s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > n1.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
S={s:pickle.load(open(f'sub/{s}.pkl','rb')) for s in P40}
N=pd.concat([pd.DataFrame(r['native']) for r in S.values()])
g=N[N.roi=='GM'];print(g.groupby(['par'])['mean'].agg(['mean','std','count']).round(3));print(g.groupby(['par','sub'])['mean'].mean().groupby('par').agg(['mean','std']).round(3))
def tab(con,t,b,mask,ss):
    d=N[(N.roi==con+'_'+mask)&N['sub'].isin(ss)]
    out=[]
    for p in ('cbf','cmro2','oef','T2Smap','cbv'):
        for st in ('median',):
            w=d[d.par==p].pivot(index='sub',columns='cond',values=st).reindex(ss)
            if p=='cbv': w=w.loc[[s for s in ss if s in P10]]
            w=w.dropna()
            if b not in w or not len(w): continue
            x=w[t]-w[b];pc=100*x/w[b];T=stats.ttest_rel(w[t],w[b])
            f=1/.75 if p=='cbf' else 1
            out.append(f"{p}: n{len(w)} abs {x.median()*f:.3f}/{x.mean()*f:.3f} pct {pc.median():.2f}/{pc.mean():.2f} p={T.pvalue:.2g}")
    bv=d[d.par=='bold_vox'].set_index('sub')['median'];br=d[d.par=='bold_roi'].set_index('sub')['median']
    print(con,mask,'BOLD vox %.3f/%.3f roi %.3f/%.3f'%(bv.median(),bv.mean(),br.median(),br.mean()),'n min',d[d.par=='cbf'].n.min(),'\n   ','\n    '.join(out))
for m in ('pos','storedpos','neg'):
    tab('calccontrol','calc','control',m,P40);tab('calcrest','calc','rest',m,P30);tab('memcontrol','mem','control',m,P30)
d=N[(N.par=='bold_vox')].pivot_table(index='sub',columns='roi',values='median');print(d.round(2)[['calccontrol_storedpos','calccontrol_pos','calccontrol_neg']].T.to_string())
E
v/bin/python n1.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/n1.py", line 3, in <module>
    S={s:pickle.load(open(f'sub/{s}.pkl','rb')) for s in P40}
                     ~~~~^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'sub/p051.pkl'
Fri Jan  1 21:19:17 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > r1.py <<'E'
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
# lowres geometry, header vs T1w, asl; consistency of stored semi maps
for s in ('r075','r079','r070'):
    b=f'derivatives/sub-{s}/';t,a,z=nii(b+f'anat/sub-{s}_space-lowres_T1w.nii.gz');T,A,Z=nii(f'sub-{s}/anat/sub-{s}_T1w.nii.gz')
    print(s,t.shape,z,nib.aff2axcodes(a),T.shape,Z,nib.aff2axcodes(A)); print(a.round(2),'\n',A.round(2))
    f,af,_=nii(b+f'qmri/sub-{s}_task-control_space-lowres_cbf.nii.gz');print(f.shape,np.allclose(af,a,atol=1e-2))
    c=nib.affines.apply_affine(a,np.argwhere(t>np.percentile(t,80)).mean(0)),nib.affines.apply_affine(A,np.argwhere(T>np.percentile(T,80)).mean(0));print('centre',c)
    o=nii(b+f'qmri/sub-{s}_task-control_space-lowres_oef.nii.gz')[0];m=nii(b+f'qmri/sub-{s}_task-control_space-lowres_cmro2.nii.gz')[0]
    cb=nii(b+f'qmri/sub-{s}_task-control_space-lowres_cbv.nii.gz')[0];fc=nii(b+f'qmri/sub-{s}_task-calc_space-lowres_cbf.nii.gz')[0]
    so=nii(b+f'qmri/sub-{s}_task-calc_base-control_space-lowres_desc-semi-quant_oef.nii.gz')[0];sm=nii(b+f'qmri/sub-{s}_task-calc_base-control_space-lowres_desc-semi-quant_cmro2.nii.gz')[0]
    B=nii(b+f'func/sub-{s}_task-calccontrol_space-lowres_BOLD_percchange.nii.gz')[0];cc=nii(b+f'qmri/sub-{s}_task-calc_space-lowres_cbv.nii.gz')[0]
    k=(o>.1)&(o<.9)&(f>10)&(so>.1)&(so<.9);K=oef_const(38)
    print('cmro2/(f*o)',np.percentile(m[k]/(f[k]/.75*o[k]),[5,50,95]),.334*38*55.6*.98/100)
    r0=o*K*cb/100;pred=(r0-B/3)/(K*cc/100);print('R2p implied median',np.median(r0[k]),'semi oef vs pred r',np.corrcoef(pred[k],so[k])[0,1],np.median(pred[k]/so[k]),'semi cmro2 cbf ratio',np.percentile(sm[k]/(so[k]*fc[k]/.75),[5,50,95]),'BOLD',np.percentile(B[k],[1,50,99]))
E
v/bin/python r1.py
```

```
Exit code 1
/tmp/claude-1001/w/r1.py:15: RuntimeWarning: divide by zero encountered in divide
  r0=o*K*cb/100;pred=(r0-B/3)/(K*cc/100);print('R2p implied median',np.median(r0[k]),'semi oef vs pred r',np.corrcoef(pred[k],so[k])[0,1],np.median(pred[k]/so[k]),'semi cmro2 cbf ratio',np.percentile(sm[k]/(so[k]*fc[k]/.75),[5,50,95]),'BOLD',np.percentile(B[k],[1,50,99]))
r075 (96, 96, 26) [2.66666651 2.66666675 3.29999971] ('L', 'A', 'S') (243, 288, 288) [0.69999999 0.69444442 0.69444442] ('R', 'A', 'S')
[[-2.6600e+00 -2.0000e-01  6.0000e-02  1.3617e+02]
 [-2.1000e-01  2.6400e+00 -4.1000e-01 -1.2210e+02]
 [ 3.0000e-02  3.4000e-01  3.2700e+00 -4.9050e+01]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]] 
 [[ 7.0000e-01 -4.0000e-02  2.0000e-02 -7.8720e+01]
 [ 4.0000e-02  6.9000e-01 -7.0000e-02 -9.9980e+01]
 [-2.0000e-02  7.0000e-02  6.9000e-01 -1.2424e+02]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]]
(96, 96, 26) True
centre (array([  3.1425672 , -15.59567727,   6.4670246 ]), array([  2.0808898 , -22.24416322, -28.21781338]))
cmro2/(f*o) [6.91561651 6.91561699 6.91561747] 6.9156169599999995
R2p implied median 4.865905 semi oef vs pred r 0.9999999999999732 1.0 semi cmro2 cbf ratio [6.91561651 6.91561699 6.91561747] BOLD [-1.53378788  0.27283627  3.48937043]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/r1.py", line 5, in <module>
    b=f'derivatives/sub-{s}/';t,a,z=nii(b+f'anat/sub-{s}_space-lowres_T1w.nii.gz');T,A,Z=nii(f'sub-{s}/anat/sub-{s}_T1w.nii.gz')
                                                                                         ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python runall.py p051 2>&1 | cut -c1-600 | tail -8; python3 - <<'E'
import json
f=json.load(open('files.json'))['data']['snapshot']['files']
for x in f:
    if x['filename'] in ('sub-r079/anat/sub-r079_T1w.nii.gz','sub-p051/func/sub-p051_task-all_bold.nii.gz'): print(x)
E
cat > head.py <<'E'
import json,requests,concurrent.futures as c,re
f=[x for x in json.load(open('files.json'))['data']['snapshot']['files'] if not x['directory']]
w=[x for x in f if x['filename'].endswith(('.nii.gz','.nii','.tsv','.mat','.h5')) and not re.search('MESE|MEGRE',x['filename'])]
s=requests.Session();a=requests.adapters.HTTPAdapter(pool_maxsize=40);s.mount('https://',a)
def h(x):
    for k in range(3):
        try:
            r=s.head(x['urls'][0],timeout=30);return x['filename'],r.status_code,int(r.headers.get('content-length',-1)),x['size']
        except Exception as e: pass
    return x['filename'],'err',0,0
with c.ThreadPoolExecutor(40) as ex: R=list(ex.map(h,w))
print(len(w));[print(r) for r in R if r[1]!=200 or r[2]!=r[3]]
E
time v/bin/python head.py | cut -c1-200 | head -80
```

```
~~~~~~~~~~~~~~~~~^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/_compression.py", line 68, in readinto
    data = self.read(len(byte_view))
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/gzip.py", line 568, in read
    raise EOFError("Compressed file ended before the "
                   "end-of-stream marker was reached")
EOFError: Compressed file ended before the end-of-stream marker was reached

{'filename': 'sub-r079/anat/sub-r079_T1w.nii.gz', 'size': 6367468, 'annexed': True, 'directory': False, 'id': 'SHA256E-s6367468--3a8117da17f53f5ead18c7e6c343cb7d5d91a83009db3d3218a2a274f889e8f6.nii.gz', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004873/sub-r079/anat/sub-r079_T1w.nii.gz?versionId=l0X9i1lnB0SPuG6YPJtxiirWYJyRXlD7']}
{'filename': 'sub-p051/func/sub-p051_task-all_bold.nii.gz', 'size': 73766666, 'annexed': True, 'directory': False, 'id': 'SHA256E-s73766666--67eec85ffccae3c1d6ba02f86ad209258111dc2fe0f490e5f521641d429e1c6e.nii.gz', 'urls': ['https://s3.amazonaws.com/openneuro.org/ds004873/sub-p051/func/sub-p051_task-all_bold.nii.gz?versionId=VTVyTqJzjfx59S5FGMB6R108lxCAfK4d']}
3664
('sub-r079/anat/sub-r079_T1w.nii.gz', 404, -1, 6367468)

real	0m3.752s
user	0m3.822s
sys	0m0.819s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > p51.py <<'E'
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
n="derivatives/sub-p051/func/sub-p051task-all_space-MNI152_res-2_desc-preproc_bold.nii.gz"
g=stream4d(n);h,sh=next(g);print(sh,h.get_data_dtype(),listing()[n]['size'],len(fetch(n)));t=0
try:
    for t,a in g: pass
except EOFError as e: print('ends after volume',t+20,e)
E
v/bin/python p51.py; python3 - <<'E'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025/epp.py');s=open(p).read()
s=s.replace('''        g = run_glm(S, sub, conf)
        del S
''','''        g = run_glm(S, sub, conf)
        del S
        t2med, scale2 = med, np.median(Y, 0)
''')
a=s.index('    if has(mb):\n');b=s.index('''    else:
        M["bold", "calccontrol"] = M["boldT2", "calccontrol"]''')
body=s[a:b]
new=body.replace('    if has(mb):\n        Y, S, conf = stream_bold(mb, grid.mask, sub, 6 / 2.3548 / 2, wm, csf)\n','''    try:
        mni = stream_bold(mb, grid.mask, sub, 6 / 2.3548 / 2, wm, csf) if has(mb) else None
    except EOFError:               # sub-p051: the gzip file in the snapshot is cut short
        mni = None
        out["truncated"] = mb
    if mni:
        Y, S, conf = mni
''')
s=s[:a]+new+'''    elif Z:                        # sub-p051: condition medians and effects of the T2-space series
        up = lambda v: warp(put(v, br))
        for c in t2med:
            M["boldmed", c] = up(t2med[c])
        ch, _ = bold_changes(None, sub, {c: M["boldmed", c] for c in t2med})
        for k_, b in ch.items():
            M["bold", k_] = b.astype(np.float32)
        out["single"] = {c: float(np.median(M["boldmed", c])) for c in t2med
                         if c in ("control", "rest")}
        for k_, (e, z) in g.items():
            M["beta", k_] = up(np.nan_to_num(e / np.where(scale2 > 0, scale2, np.nan) * 100))
'''+s[b:]
s=s.replace('''def bold_changes(Y, sub):
    """Percent change per voxel from the baseline's median (method B, voxelwise baseline)."""
    V = vols(sub)
    med = {k: np.median(Y[v], 0) for k, v in V.items()}
''','''def put(v, mask):
    o = np.zeros(mask.shape, np.float32)
    o[mask] = v
    return o


def bold_changes(Y, sub, med=None):
    """Percent change per voxel from the baseline's median (method B, voxelwise baseline)."""
    if med is None:
        med = {k: np.median(Y[v], 0) for k, v in vols(sub).items()}
''')
open(p,'w').write(s)
E
time v/bin/python runall.py p051 | cut -c1-500; v/bin/python n1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/for s in ('r075','r079','r070')/for s in ('r070','r074')/" r1.py; v/bin/python r1.py 2>&1 | grep -v Warn; cat > reg.py <<'E'
import sys,os,time; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
import ants
def toants(a,aff):
    # RAS affine to ants LPS
    z=np.linalg.norm(aff[:3,:3],axis=0);d=np.diag([-1,-1,1.])@aff[:3,:3]/z
    return ants.from_numpy(np.asarray(a,np.float32),origin=list(np.diag([-1,-1,1.])@aff[:3,3]),spacing=list(z),direction=d)
t0=time.time();s='r075'
M,ma,_=nii('derivatives/MNI152_T1_2mm.nii.gz');T,ta,_=nii(f'sub-{s}/anat/sub-{s}_T1w.nii.gz');L,la,_=nii(f'derivatives/sub-{s}/anat/sub-{s}_space-lowres_T1w.nii.gz')
f=toants(M,ma);m=ants.n4_bias_field_correction(toants(T,ta),shrink_factor=4) ;lo=toants(L,la);print('n4',time.time()-t0)
m=ants.resample_image(m,(1.5,1.5,1.5));r=ants.registration(f,m,'SyN',random_seed=1);print('syn',time.time()-t0)
ri=ants.registration(m,lo,'Rigid',random_seed=1);print('rigid',time.time()-t0)
G=Grid()
for p,c in (('cbf','calc'),('cmro2','calc'),('cbf','control')):
    a,aa,_=nii(f'derivatives/sub-{s}/qmri/sub-{s}_task-{c}_space-lowres_{p}.nii.gz');st=G.load(f'derivatives/sub-{s}/qmri/sub-{s}_task-{c}_space-MNI152-lowres_{p}.nii.gz')
    w=ants.apply_transforms(f,toants(np.nan_to_num(a),aa),r['fwdtransforms']+ri['fwdtransforms']).numpy();w=G.orient(w,ma)[G.mask]
    k=(w>0)&(st>0);print(p,c,'r',np.corrcoef(w[k],st[k])[0,1],'med',np.median(w[k]),np.median(st[k]),k.mean())
w=G.orient(r['warpedmovout'].numpy(),ma)[G.mask];mm=G.orient(M,ma)[G.mask];print('T1 r',np.corrcoef(w,mm)[0,1],time.time()-t0)
E
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=4; time v/bin/python reg.py
```

```
(91, 109, 91, 400) float32 352553750 352553750
ends after volume 140 Compressed file ended before the end-of-stream marker was reached
p051 27 stored 11.96 {'calccontrol': array([3.4200e-01, 3.4100e-01, 0.0000e+00, 1.0063e+04, 1.0224e+04]), 'memcontrol': array([3.37e-01, 3.43e-01, 0.00e+00, 8.26e+03, 1.79e+04]), 'calcrest': array([3.6200e-01, 4.4900e-01, 0.0000e+00, 1.5857e+04, 1.9980e+04])} {'semi_calc_oef': array([0.947, 0.006]), 'semi_calc_cmro2': array([0.961, 2.09 ]), 'semi_mem_oef': array([0.946, 0.006]), 'semi_mem_cmro2': array([0.959, 2.272])} 0.9999999937411485

real	0m33.003s
user	0m29.848s
sys	0m6.035s
            mean     std  count
par                            
R2prime    5.446   0.420    140
T2Smap    54.674   1.906    140
cbf       33.134   5.073    140
cbv        4.857   0.241     80
cmro2    127.431  18.375    140
oef        0.391   0.041    140
            mean     std
par                     
R2prime    5.456   0.411
T2Smap    54.596   1.862
cbf       32.920   4.776
[... 57 more lines not kept]
```

```
r0=o*K*cb/100;pred=(r0-B/3)/(K*cc/100);print('R2p implied median',np.median(r0[k]),'semi oef vs pred r',np.corrcoef(pred[k],so[k])[0,1],np.median(pred[k]/so[k]),'semi cmro2 cbf ratio',np.percentile(sm[k]/(so[k]*fc[k]/.75),[5,50,95]),'BOLD',np.percentile(B[k],[1,50,99]))
  r0=o*K*cb/100;pred=(r0-B/3)/(K*cc/100);print('R2p implied median',np.median(r0[k]),'semi oef vs pred r',np.corrcoef(pred[k],so[k])[0,1],np.median(pred[k]/so[k]),'semi cmro2 cbf ratio',np.percentile(sm[k]/(so[k]*fc[k]/.75),[5,50,95]),'BOLD',np.percentile(B[k],[1,50,99]))
r070 (96, 96, 26) [2.66666675 2.66666722 3.299999  ] ('L', 'A', 'S') (170, 256, 256) [1.         0.98360658 0.98360658] ('R', 'A', 'S')
[[-2.6600e+00 -2.0000e-02 -2.1000e-01  1.2650e+02]
 [-0.0000e+00  2.6500e+00 -3.5000e-01 -1.2346e+02]
 [-1.7000e-01  2.8000e-01  3.2700e+00 -3.6690e+01]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]] 
 [[ 1.0000e+00 -1.0000e-02 -9.0000e-02 -7.4940e+01]
 [ 0.0000e+00  9.8000e-01 -8.0000e-02 -1.0397e+02]
 [ 9.0000e-02  8.0000e-02  9.8000e-01 -1.3806e+02]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]]
(96, 96, 26) True
centre (array([-1.25674496,  2.93434702, 10.85402146]), array([ -1.42815113,  -0.07803744, -20.46370548]))
cmro2/(f*o) [6.91561651 6.91561699 6.91561794] 6.9156169599999995
R2p implied median 4.96421 semi oef vs pred r 0.9999999999999725 1.1394737 semi cmro2 cbf ratio [7.88016272 7.88016367 7.88016415] BOLD [-4.13652208  0.01839855  4.31323403]
r074 (96, 96, 26) [2.66666675 2.66666675 3.30000019] ('L', 'A', 'S') (170, 256, 256) [1.         0.98360658 0.98360658] ('R', 'A', 'S')
[[-2.6700e+00 -7.0000e-02  3.0000e-02  1.2919e+02]
 [-7.0000e-02  2.6500e+00 -4.0000e-01 -1.2975e+02]
 [ 2.0000e-02  3.2000e-01  3.2800e+00 -4.6860e+01]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]] 
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat >> ~/work/encore-registry/encore-registry/entries/epp-2025/epp.py <<'E'


# ---------------------------------------------------------------- replication study
def to_ants(a, aff):
    import ants
    z = np.linalg.norm(aff[:3, :3], axis=0)
    f = np.diag([-1.0, -1.0, 1.0])
    return ants.from_numpy(np.nan_to_num(np.asarray(a, np.float32)), origin=list(f @ aff[:3, 3]),
                           spacing=list(z), direction=f @ aff[:3, :3] / z)


def load_replication(sub, grid):
    """Maps of one replication subject (own low-resolution space, as deposited) at the group mask's
    voxels. The dataset holds no T1w-to-MNI transform for these subjects: the raw T1w image is
    registered to the dataset's MNI152 2 mm template with ANTs (rigid, affine, SyN), the
    low-resolution T1w to the raw one with a rigid transform, and both are applied in one linear
    interpolation. sub-r079's raw T1w cannot be read, so its low-resolution T1w goes straight to MNI."""
    import ants
    t0 = time.time()
    b = f"derivatives/sub-{sub}/"
    q = b + f"qmri/sub-{sub}_task-"
    M, maff, _ = nii("derivatives/MNI152_T1_2mm.nii.gz")
    fixed = to_ants(M, maff)
    L, laff, _ = nii(b + f"anat/sub-{sub}_space-lowres_T1w.nii.gz")
    low = to_ants(L, laff)
    raw = f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"
    try:
        T, taff, _ = nii(raw)
        mov, used = ants.resample_image(to_ants(T, taff), (1.5, 1.5, 1.5)), "raw"
    except requests.HTTPError:
        mov, used = low, "lowres"
    mov = ants.n4_bias_field_correction(mov, shrink_factor=4)
    r = ants.registration(fixed, mov, "SyN", random_seed=1)
    tf = list(r["fwdtransforms"])
    if used == "raw":
        tf += ants.registration(mov, low, "Rigid", random_seed=1)["fwdtransforms"]
    warp = lambda a: grid.orient(ants.apply_transforms(fixed, to_ants(a, laff), tf).numpy(),
                                 maff)[grid.mask].astype(np.float32)
    o = {}
    for c in ("control", "calc"):
        for p in ("cbf", "cmro2"):
            o[c, p] = warp(nii(q + f"{c}_space-lowres_{p}.nii.gz")[0])
    o["semi", "cmro2"] = warp(nii(q + "calc_base-control_space-lowres_desc-semi-quant_cmro2.nii.gz")[0])
    o["bold", "deposited"] = warp(nii(b + f"func/sub-{sub}_task-calccontrol_space-lowres_BOLD_"
                                      "percchange.nii.gz")[0])
    g = stream4d(b + f"func/sub-{sub}_task-locmem_space-lowres_desc-preproc_bold.nii.gz")
    next(g)
    V = {c: VOL4[c] for c in ("control", "calc")}
    Y = {c: [] for c in V}
    for t, a in g:
        for k in range(a.shape[3]):
            for c, v in V.items():
                if t + k in v:
                    Y[c].append(a[..., k])
    for c in V:
        o["boldmed", c] = warp(np.median(np.stack(Y[c]), 0))
    t1 = grid.orient(r["warpedmovout"].numpy(), maff)[grid.mask]
    return dict(sub=sub, maps=o, t1=used, t1_r=float(np.corrcoef(
        t1, grid.orient(M, maff)[grid.mask])[0, 1]), seconds=time.time() - t0)
E
cat > runr.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
G=Grid()
for s in sys.argv[1:]:
    r=load_replication(s,G);pickle.dump(r,open(f'sub/{s}.pkl','wb'));m=r['maps']
    k=(m['control','cbf']>0)
    print(s,r['t1'],round(r['t1_r'],3),round(r['seconds']),'cover %.3f'%k.mean(),'cbf',np.median(m['control','cbf'][k]),'cmro2',np.median(m['control','cmro2'][k]),'bold',np.median(m['bold','deposited'][k]),'own',np.nanmedian(pct(m['boldmed','calc'],m['boldmed','control'])[k]),flush=True)
    if s=='r075':
        for p,c in (('cbf','calc'),('cmro2','calc'),('cbf','control')):
            st=G.load(f'derivatives/sub-{s}/qmri/sub-{s}_task-{c}_space-MNI152-lowres_{p}.nii.gz');k2=(m[c,p]>0)&(st>0);print(p,c,np.corrcoef(m[c,p][k2],st[k2])[0,1])
        st=G.load('derivatives/sub-r075/func/sub-r075_task-calccontrol_space-MNI152_BOLD_percchange.nii.gz');print('bold',np.corrcoef(m['bold','deposited'],st)[0,1])
E
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=1 OPENBLAS_NUM_THREADS=1
(v/bin/python runr.py r075 r070 r071 & v/bin/python runr.py r079 r072 r073 & v/bin/python runr.py r074 r076 & v/bin/python runr.py r077 r078 & wait); date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "VENAT\|QSM" *.txt | cut -c1-220 | head -20; curl -s "https://api.github.com/search/repositories?q=VENAT+vein+atlas" | grep full_name; curl -sI "https://figshare.com/articles/dataset/VENAT_Probability_map_nii_gz/7205960" | head -3; curl -s "https://api.figshare.com/v2/articles/7205960" | head -c 800; curl -s -X POST "https://api.figshare.com/v2/articles/search" -H 'Content-Type: application/json' -d '{"search_for":"VENAT"}' | head -c 1500
```

```
r075 raw 0.301 38 cover 0.855 cbf 27.772388 cmro2 120.694336 bold 0.29017922 own 0.28930783
r079 lowres 0.236 49 cover 0.903 cbf 29.3924 cmro2 120.65653 bold 0.0594547 own 0.0582422
r074 raw 0.348 63 cover 0.892 cbf 39.959385 cmro2 196.52876 bold 0.004083213 own 0.003369212
r077 raw 0.276 67 cover 0.841 cbf 29.060497 cmro2 103.158745 bold 0.18940769 own 0.18885992
r072 raw 0.288 50 cover 0.924 cbf 46.907616 cmro2 209.52623 bold 0.066971496 own 0.066526726
cbf calc 0.9111158030207548
cmro2 calc 0.8835740728390487
cbf control 0.897324325454744
bold 0.24105456577200632
r070 raw 0.302 64 cover 0.856 cbf 46.022385 cmro2 199.76718 bold -0.021278841 own -0.021948779
Traceback (most recent call last):
  File "/tmp/claude-1001/w/runr.py", line 5, in <module>
    r=load_replication(s,G);pickle.dump(r,open(f'sub/{s}.pkl','wb'));m=r['maps']
  File "entries/epp-2025/epp.py", line 856, in load_replication
    for t, a in g:
                ^
  File "entries/epp-2025/epp.py", line 158, in stream4d
    buf = g.read(nv * n * dt.itemsize)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/gzip.py", line 342, in read
    return self._buffer.read(size)
[... 12 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s "https://api.figshare.com/v2/articles/7205960" | python3 -c "
import json,sys
j=json.load(sys.stdin);print(j['title'],j['doi'],j['version'],j['license'],j['url_public_html'])
for f in j['files']:print(f['name'],f['size'],f['download_url'],f['computed_md5'])
print(j['description'][:1500])"; cat > r2.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
if sys.argv[1]=='a':
    G=Grid();m=pickle.load(open('sub/r075.pkl','rb'))['maps']
    g=stream4d('derivatives/sub-r075/func/sub-r075_task-all_space-MNI152-lowres_desc-preproc_bold.nii.gz');h,sh=next(g);print(sh);a=h.get_best_affine()
    V={c:[] for c in ('control','calc')}
    for t,x in g:
        x=G.orient(x,a)[G.mask]
        for k in range(x.shape[1]):
            for c in V:
                if t+k in VOL4[c]: V[c].append(x[:,k])
    md={c:np.median(np.stack(v),0) for c,v in V.items()};b=pct(md['calc'],md['control'])
    st=G.load('derivatives/sub-r075/func/sub-r075_task-calccontrol_space-MNI152_BOLD_percchange.nii.gz')
    k=(md['control']>.3*np.median(md['control']))&(m['boldmed','control']>.3*np.median(m['boldmed','control']))
    own=pct(m['boldmed','calc'],m['boldmed','control'])
    X=np.stack([b[k],st[k],m['bold','deposited'][k],own[k]]);print('MNI bold, deposited pct, mine pct, mine med\n',stats.spearmanr(X.T)[0].round(3));print(np.corrcoef(md['control'][k],m['boldmed','control'][k])[0,1])
else:
    n='derivatives/sub-r076/func/sub-r076_task-locmem_space-lowres_desc-preproc_bold.nii.gz';g=stream4d(n);h,sh=next(g);print(sh)
    try:
        for t,a in g: pass
    except EOFError: print('last full chunk starts',t)
E
v/bin/python r2.py a & v/bin/python r2.py b & wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025/epp.py');s=open(p).read()
old=s[s.index('''    for t, a in g:
        for k in range(a.shape[3]):
            for c, v in V.items():'''):s.index('''    t1 = grid.orient(r["warpedmovout"]''')]
new='''    cut = None
    try:
        for t, a in g:
            for k in range(a.shape[3]):
                for c, v in V.items():
                    if t + k in v:
                        Y[c].append(a[..., k])
    except EOFError:               # sub-r076: the gzip file in the snapshot is cut short
        cut = t + a.shape[3]
    o["boldmed", "control"] = warp(np.median(np.stack(Y["control"]), 0))
    if cut:                        # level from the CTRL volumes that can be read, change as deposited
        o["boldmed", "calc"] = o["boldmed", "control"] * (1 + o["bold", "deposited"] / 100)
    else:
        o["boldmed", "calc"] = warp(np.median(np.stack(Y["calc"]), 0))
'''
s=s.replace(old,new).replace('return dict(sub=sub, maps=o, t1=used,','return dict(sub=sub, maps=o, t1=used, cut=cut,')
open(p,'w').write(s)
E
cat > g2.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
G=Grid();R={s:pickle.load(open(f'sub/{s}.pkl','rb'))['maps'] for s in REPL}
A=lambda k:np.stack([R[s][k] for s in REPL])
c0,c1,m0,m1,ms=A(('control','cbf')),A(('calc','cbf')),A(('control','cmro2')),A(('calc','cmro2')),A(('semi','cmro2'))
b0,b1=A(('boldmed','control')),A(('boldmed','calc'))
sg=np.array([np.median(x[x>0]) for x in b0])[:,None];D=100*(b1-b0)/sg
cov=(c0>0).mean(0);print('covered in all',(cov==1).mean(),'>=.5',(cov>=.5).mean())
vx=A(('bold','deposited')).copy();lowb=b0<.1*sg;vx[lowb]=0
for nm,d in (('single',D),('voxelwise',vx)):
  for nb in (3000,):
    P=PLS(d,np.random.default_rng(0),nb,nb);m=clusters(G,P.bsr,2,30);print(nm,'p',P.p,(m>0).sum(),(m<0).sum())
    for lim in (None,60):
        pc=pct(c1,c0);pm=pct(ms,m0);pf=pct(m1,m0);pc[c0<=0]=np.nan;pm[c0<=0]=np.nan
        if lim: pc[np.abs(pc)>lim]=np.nan;pm[np.abs(pm)>lim]=np.nan
        B=np.median(vx,0);C=nmed(pc);O=nmed(pm);F=nmed(pf)
        for s in (1,-1):
            k=(m==s)&np.isfinite(C)&np.isfinite(O);dd=np.sign(B[k])*np.sign(O[k])<0;r=C[k]/O[k]
            print(' lim',lim,s,k.sum(),'disc %.1f'%(100*dd.mean()),'bold %.2f cbf %.2f semi %.2f full %.2f'%(np.median(B[k]),np.median(C[k]),np.median(O[k]),np.nanmedian(F[k])),'conc n %.2f %.2f'%(np.median(r[~dd]),np.median(C[k][~dd])/np.median(O[k][~dd])),'cbf conc/disc %.2f %.2f'%(np.median(C[k][~dd]),np.median(C[k][dd])))
for nm,d in (('cbf',c1-c0),('cmro2',m1-m0)): print(nm,[round(PLS(d,np.random.default_rng(k),3000,500).p,4) for k in range(5)])
E
export ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS=4 OPENBLAS_NUM_THREADS=4; v/bin/python runr.py r076 && v/bin/python g2.py 2>&1 | grep -v Warn; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
t=open('D_Fig2BD.txt').read();i=t.find('connected_regions');print(t[i-3500:i+5000])
E
grep -n "M_\|alpha\|curve_fit" Replication_data_analyses.txt | cut -c1-200 | head -40
```

```
r076 raw 0.283 17 cover 0.876 cbf 22.27011 cmro2 78.10128 bold -0.07298444 own -0.07298564
covered in all 0.7733451298962438 >=.5 0.8945387275798279
single p 0.002999000333222259 13805 4042
 lim None 1 13805 disc 34.2 bold 0.35 cbf 6.50 semi 2.37 full 4.12 conc n 1.56 1.76 cbf conc/disc 9.54 0.86
 lim None -1 4028 disc 51.7 bold -0.27 cbf -1.68 semi 0.31 full -1.77 conc n 1.31 1.44 cbf conc/disc -5.82 3.43
 lim 60 1 13805 disc 35.9 bold 0.35 cbf 6.16 semi 2.09 full 4.12 conc n 1.58 1.78 cbf conc/disc 9.28 0.73
 lim 60 -1 4028 disc 47.9 bold -0.27 cbf -2.15 semi -0.33 full -1.77 conc n 1.29 1.41 cbf conc/disc -5.99 2.58
voxelwise p 0.00433188937020993 13148 3541
 lim None 1 13148 disc 33.8 bold 0.35 cbf 6.52 semi 2.47 full 4.14 conc n 1.54 1.74 cbf conc/disc 9.54 0.75
 lim None -1 3528 disc 51.7 bold -0.26 cbf -1.71 semi 0.34 full -1.69 conc n 1.38 1.48 cbf conc/disc -5.83 3.38
 lim 60 1 13148 disc 35.4 bold 0.35 cbf 6.20 semi 2.16 full 4.14 conc n 1.56 1.75 cbf conc/disc 9.23 0.63
 lim 60 -1 3528 disc 48.4 bold -0.26 cbf -2.16 semi -0.21 full -1.69 conc n 1.34 1.47 cbf conc/disc -5.98 2.54
cbf [np.float64(0.031), np.float64(0.0353), np.float64(0.0313), np.float64(0.0327), np.float64(0.029)]
cmro2 [np.float64(0.076), np.float64(0.0776), np.float64(0.0706), np.float64(0.0653), np.float64(0.0726)]
Fri Jan  1 21:27:45 UTC 2027
Shell cwd was reset to
```

```
9)
    """

    a, b, axis = _chk2_asarray(a, b, axis)
    rs = check_random_state(seed)

    if a.shape[axis] != b.shape[axis]:
        raise ValueError('Provided arrays do not have same length along axis')

    if a.size == 0 or b.size == 0:
        return np.nan, np.nan

    # calculate original difference in means
    ab = np.stack([a, b], axis=0)
    if ab.ndim < 3:
        ab = np.expand_dims(ab, axis=-1)
    true_diff = np.squeeze(np.diff(ab, axis=0)).mean(axis=axis) / 1
    abs_true = np.abs(true_diff)

    # idx array
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025/epp.py');s=open(p).read()
new='''# ---------------------------------------------------------------- rigid motion
class Realign:
    """Rigid head motion of a BOLD series against one reference volume: Gauss-Newton on 15,000
    voxels with strong gradients (inverse compositional, so the Jacobian is computed once). The
    dataset has no motion parameters, which the paper's first-level GLM includes."""

    def __init__(self, ref, zooms, sig=1.0, npts=15000):
        self.z, self.sig = np.asarray(zooms, float), sig
        r = ndimage.gaussian_filter(np.asarray(ref, np.float32), sig)
        g = np.stack(np.gradient(r), -1) / self.z
        self.brain = r > 0.4 * np.percentile(r, 95)
        m = ndimage.binary_dilation(self.brain)
        e = np.zeros_like(m)
        e[2:-2, 2:-2, 2:-2] = True
        idx = np.argwhere(m & e)
        w = np.linalg.norm(g[tuple(idx.T)], axis=1)
        idx = idx[np.argsort(-w)[:npts]]
        self.c = (np.array(r.shape) - 1) / 2 * self.z
        self.x = idx * self.z - self.c                 # mm from the centre
        self.r = r[tuple(idx.T)]
        G = g[tuple(idx.T)]
        J = np.column_stack([G, np.cross(self.x, G)])
        self.J = np.linalg.pinv(np.column_stack([J, self.r]))

    def fit(self, vol, T=None, it=6):
        from scipy.spatial.transform import Rotation
        v = ndimage.gaussian_filter(np.asarray(vol, np.float32), self.sig)
        T = np.eye(4) if T is None else T
        for _ in range(it):
            y = self.x @ T[:3, :3].T + T[:3, 3]
            s = ndimage.map_coordinates(v, ((y + self.c) / self.z).T, order=1, mode="nearest")
            d = self.J @ (s - self.r)
            D = np.eye(4)
            D[:3, :3], D[:3, 3] = Rotation.from_rotvec(d[3:6]).as_matrix(), d[:3]
            T = T @ np.linalg.inv(D)
            if np.abs(d[:3]).max() < 0.002 and np.abs(d[3:6]).max() < 4e-5:
                break
        return T

    def params(self, T):
        from scipy.spatial.transform import Rotation
        return np.r_[T[:3, 3], Rotation.from_matrix(T[:3, :3]).as_rotvec()]

    def sample(self, vol, idx, T, order=1):
        y = (idx * self.z - self.c) @ T[:3, :3].T + T[:3, 3]
        return ndimage.map_coordinates(vol, ((y + self.c) / self.z).T, order=order, mode="nearest")


def motion(name, ref=5):
    """Six motion parameters (mm, rad) and framewise displacement (Power, 50 mm) of a raw series."""
    g = stream4d(name)
    h, shape = next(g)
    R, T, P = None, np.eye(4), []
    for t0, a in g:
        if R is None:
            R = Realign(a[..., ref], h.get_zooms()[:3])
        for k in range(a.shape[3]):
            T = R.fit(a[..., k], T)
            P.append(R.params(T))
    P = np.array(P)
    d = np.abs(np.diff(P, axis=0))
    return P, np.r_[0, d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)]


# ---------------------------------------------------------------- one subject
def participants'''
s=s.replace('''# ---------------------------------------------------------------- one subject
def participants''',new,1)
open(p,'w').write(s)
E
cat > m1.py <<'E'
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
s=sys.argv[1]
t=time.time();P,fd=motion(f'sub-{s}/func/sub-{s}_task-all_bold.nii.gz');tm=time.time()-t
# known-motion test
if s=='p034':
    g=stream4d(f'sub-{s}/func/sub-{s}_task-all_bold.nii.gz');h,_=next(g);_,a=next(g);R=Realign(a[...,5],h.get_zooms()[:3])
    from scipy.spatial.transform import Rotation
    T=np.eye(4);T[:3,:3]=Rotation.from_rotvec([.01,-.02,.015]).as_matrix();T[:3,3]=[.5,-.8,1.2]
    idx=np.argwhere(np.ones(a.shape[:3]));mv=R.sample(a[...,5],idx,np.linalg.inv(T),3).reshape(a.shape[:3]);print('known',[.5,-.8,1.2,.01,-.02,.015],'found',R.params(R.fit(mv)).round(4))
T2,aff,zoom=nii(qmri(s,'space-T2_T2map'));br=nii(f'derivatives/sub-{s}/anat/sub-{s}_BrMsk_CSF.nii')[0]>.5
csf2=ndimage.binary_erosion(np.nan_to_num(T2)>130)&br;wm2=ndimage.binary_erosion(br&(T2<80)&(T2>40),iterations=3)
Y,S,conf=stream_bold(f"derivatives/sub-{s}/func/sub-{s}_task-all_space-T2_desc-preproc_bold.nii.gz",br,s,6/2.3548/zoom,wm2,csf2)
z0={c:nii(f"derivatives/sub-{s}/func/sub-{s}_1stlevel_{c}_space-T2.nii.gz")[0][br] for c in ('calccontrol','calcrest','memcontrol') if has(f"derivatives/sub-{s}/func/sub-{s}_1stlevel_{c}_space-T2.nii.gz")}
print(s,'motion s',round(tm),'max mm',np.abs(P[:,:3]).max().round(2),'mean fd',fd.mean().round(3),len(P),len(Y))
mo=[*P.T,fd]
def rep(l,g): print('  ',l,' '.join('%s r%.2f dice%.2f mine%d stored%d'%(c,np.corrcoef(z0[c][z0[c]>0],g[c][1][z0[c]>0])[0,1],2*((z0[c]>2.5)&(g[c][1]>2.5)).sum()/((z0[c]>2.5).sum()+(g[c][1]>2.5).sum()),(g[c][1]>2.5).sum(),(z0[c]>2.5).sum()) for c in z0))
rep('conf',run_glm(S,s,conf));g=run_glm(S,s,conf+mo);rep('conf+motion',g);rep('motion, unsmoothed',run_glm(Y,s,conf+mo))
E
export OPENBLAS_NUM_THREADS=1; for s in p034 p033 p032 p048; do v/bin/python m1.py $s > m_$s.txt 2>&1 & done; wait; cat m_*.txt
```

```
p032 motion s 8 max mm 1.51 mean fd 0.343 400 400
   conf calccontrol r0.08 dice0.25 mine24352 stored8658 calcrest r0.03 dice0.26 mine27948 stored9620 memcontrol r-0.11 dice0.07 mine15169 stored1874
   conf+motion calccontrol r0.04 dice0.26 mine17578 stored8658 calcrest r-0.01 dice0.28 mine20313 stored9620 memcontrol r-0.07 dice0.10 mine8883 stored1874
   motion, unsmoothed calccontrol r0.03 dice0.20 mine11970 stored8658 calcrest r-0.00 dice0.22 mine14682 stored9620 memcontrol r-0.04 dice0.08 mine7984 stored1874
p033 motion s 7 max mm 1.17 mean fd 0.176 400 400
   conf calccontrol r-0.06 dice0.06 mine18175 stored5387 calcrest r-0.09 dice0.13 mine27848 stored9440 memcontrol r-0.07 dice0.03 mine13238 stored2042
   conf+motion calccontrol r-0.02 dice0.07 mine11653 stored5387 calcrest r-0.07 dice0.14 mine20560 stored9440 memcontrol r-0.05 dice0.03 mine17381 stored2042
   motion, unsmoothed calccontrol r-0.02 dice0.05 mine9529 stored5387 calcrest r-0.04 dice0.12 mine14961 stored9440 memcontrol r-0.04 dice0.03 mine13333 stored2042
known [0.5, -0.8, 1.2, 0.01, -0.02, 0.015] found [ 0.5016 -0.8036  1.2175  0.0099 -0.0197  0.0151]
p034 motion s 8 max mm 0.77 mean fd 0.2 400 400
   conf calccontrol r0.61 dice0.69 mine25779 stored18941 calcrest r0.66 dice0.73 mine25695 stored20021 memcontrol r0.56 dice0.25 mine12410 stored1998
   conf+motion calccontrol r0.62 dice0.68 mine26795 stored18941 calcrest r0.67 dice0.72 mine24572 stored20021 memcontrol r0.57 dice0.22 mine14577 stored1998
   motion, unsmoothed calccontrol r0.46 dice0.57 mine18651 stored18941 calcrest r0.51 dice0.60 mine17377 stored20021 memcontrol r0.42 dice0.22 mine9435 stored1998
p048 motion s 9 max mm 0.5 mean fd 0.256 400 400
   conf calccontrol r0.10 dice0.14 mine7501 stored4886 calcrest r0.07 dice0.32 mine17554 stored14222 memcontrol r0.06 dice0.03 mine5232 stored743
   conf+motion calccontrol r0.08 dice0.15 mine6884 stored4886 calcrest r0.10 dice0.31 mine16528 stored14222 memcontrol r-0.02 dice0.03 mine4909 sto
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > a1.py <<'E'
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
for s in ('p029','p058','p020'):
    T2,aff,zoom=nii(qmri(s,'space-T2_T2map'));c=nii(qmri(s,'task-control_space-T2_cbf'))[0];br=nii(f'derivatives/sub-{s}/anat/sub-{s}_BrMsk_CSF.nii')[0]>.5
    for cond in ('control','calc'):
        n=qmri(s,f'task-{cond}_acq-epi_asl');a,aa,z=nii(n);j=n.rsplit('.nii',1)[0]+'.json';J=json.loads(fetch(j)) if has(j) else {}
        d=(a[...,1::2]-a[...,0::2]) if a.ndim==4 else None;m=d.mean(-1);m=m*np.sign(np.median(m[m!=0]))
        idx=np.argwhere(br);v=nib.affines.apply_affine(np.linalg.inv(aa)@aff,idx)
        r=[np.corrcoef(ndimage.map_coordinates(m,(v+np.array([dx,dy,dz])).T,order=1),c[br])[0,1] for dx,dy,dz in [(0,0,0),(2,0,0),(-2,0,0),(0,2,0),(0,-2,0),(0,0,1),(0,0,-1)]]
        print(s,cond,a.shape,z,'sign',np.median(d.mean(-1)[d.mean(-1)!=0]),'r shifts',np.round(r,2),{k:J[k] for k in J if k in('RepetitionTime','ArterialSpinLabelingType','PostLabelingDelay','RepetitionTimePreparation')})
E
v/bin/python a1.py; grep -n "ASL\|pCASL" ~/work/encore-registry/encore-registry/paper/10.1038-s41593-025-02132-9.txt | sed -n 1,12p | cut -c1-900; python3 - <<'E'
import json,re
f=json.load(open('files.json'))['data']['snapshot']['files'];d={}
for x in f:
    m=re.search(r'derivatives/sub-(p\d+)/(qmri|perf)/.*task-(\w+)_acq-epi_asl.nii',x['filename'])
    if m: d.setdefault((m[2],m[3]),[]).append(m[1])
for k,v in d.items(): print(k,len(v),sorted(set(v))[:3]);
P=set('p%03d'%i for i in (19,20,21,23,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,43,44,46,47,48,49,50,51,52,54,55,58,59,60,61,63,64,65,66,67,68))
for c in ('control','calc','mem','rest'):
    a=set(d.get(('qmri',c),[]))|set(d.get(('perf',c),[]));print(c,sorted(P-a))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i "s/for s in ('p029','p058','p020')/for s in ('p029','p058','p023','p044')/; s/d=(a\[.*$/o1=(a[...,1::2]-a[...,0::2]);o2=(a[...,39:]-a[...,:39]);d=o2;print('mean signal first 6 vols',a[30:50,30:50,8:12].mean((0,1,2))[:6].round(1),a[30:50,30:50,8:12].mean((0,1,2))[37:42].round(1));m=d.mean(-1);m=m*np.sign(np.median(m[m!=0]))/" a1.py; sed -i "s/n=qmri(s,f'task-{cond}_acq-epi_asl')/n=first(*[f'derivatives\/sub-{s}\/{q}\/sub-{s}_task-{cond}_acq-epi_asl.nii.gz' for q in ('qmri','perf')])/" a1.py; v/bin/python a1.py
```

```
mean signal first 6 vols [183019.4  47111.3  47074.6  47105.1  46960.4  46890.5] [ 46938.2  46883.8 183373.6  46565.3  46687.1]
p029 control (80, 80, 20, 78) [2.625     2.625     6.5999999] sign -16.3522 r shifts [0.29 0.16 0.2  0.32 0.21 0.47 0.11] {'RepetitionTime': 9}
mean signal first 6 vols [182677.4  47159.7  46947.8  46964.6  46986.1  47099.4] [ 47123.8  47237.3 184400.8  46399.5  46715.9]
p029 calc (80, 80, 20, 78) [2.625     2.625     6.5999999] sign -20.785053 r shifts [0.3  0.17 0.22 0.35 0.22 0.43 0.13] {'RepetitionTime': 9}
mean signal first 6 vols [225914.9  53912.9  53733.3  53954.5  54096.   53859.1] [ 53628.3  53686.9 225123.   53367.3  53369.1]
p058 control (80, 80, 20, 78) [2.625      2.625      6.60030699] sign -29.31877 r shifts [0.37 0.17 0.29 0.37 0.26 0.55 0.11] {'RepetitionTime': 9}
mean signal first 6 vols [227110.6  54660.3  54291.4  54519.1  54352.   54353. ] [ 54285.8  54347.8 226788.4  54202.   54079. ]
p058 calc (80, 80, 20, 78) [2.625      2.625      6.60030699] sign -30.21877 r shifts [0.35 0.18 0.28 0.38 0.25 0.45 0.11] {'RepetitionTime': 9}
mean signal first 6 vols [202036.   55724.8  55912.6  55795.7  55846.2  55986. ] [ 55681.5  55628.2 201516.4  55372.6  55578.9]
p023 control (80, 80, 20, 78) [2.625      2.625      6.59953165] sign -22.77107 r shifts [0.38 0.26 0.15 0.4  0.24 0.5  0.17] {'RepetitionTime': 9}
mean signal first 6 vols [204515.8  54926.6  54732.7  54665.6  54907.6  54668.2] [ 54776.9  54734.  204079.6  54456.7  54562.9]
p023 calc (80, 80, 20, 78) [2.625     2.625     6.6001358] sign -26.712046 r shifts [0.43 0.25 0.21 0.4  0.28 0.47 0.19] {'RepetitionTime': 9}
mean signal first 6 vols [172772.8  43956.4  43996.3  44080.9  44183.3  44166.5] [ 43986.2  43869.8 171911.4  43902.2  43844. ]
p044 control (80, 80, 20, 78) [2.625      2.625      6.59986019] sign -15.071807 r shifts [0.38 0.24 0.29 0.34 0.29 0.46 0.19] {'RepetitionTime': 9}
mean signal first 6 vols [174183.1  44666.6  44509.6  44566.1  44565.3  44762.8] [ 4
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import os
p=os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025/epp.py');s=open(p).read()
s=s.replace('''# ---------------------------------------------------------------- one subject
def participants''','''# ---------------------------------------------------------------- time-resolved pCASL
def asl_course(sub, cond, cbf, br, aff, masks):
    """Median perfusion signal per control-label pair in masks of the T2 space. The series holds 39
    control and then 39 label volumes, and the first of each set is the proton-density image, so 38
    pairs remain. The series is laid on the stored CBF map of the same condition by the translation
    that gives the highest correlation (the headers alone leave an offset of about one slice), and
    each course is scaled so that its mean is the stored map's median in the mask."""
    from scipy.optimize import minimize
    n = [f"derivatives/sub-{sub}/{q}/sub-{sub}_task-{cond}_acq-epi_asl.nii.gz" for q in
         ("qmri", "perf")]
    n = [x for x in n if has(x)]
    if not n:
        return None
    a, aa, _ = nii(n[0])
    if a.ndim != 4 or a.shape[3] != 78:
        return None
    d = np.nan_to_num(a[..., 1:39] - a[..., 40:78])
    mean = d.mean(-1)
    idx = np.argwhere(br)
    v = nib.affines.apply_affine(np.linalg.inv(aa) @ aff, idx)
    y = np.nan_to_num(cbf[br])
    sm = ndimage.gaussian_filter(mean, [1, 1, 0.3])
    f = lambda t, im=sm: -np.corrcoef(ndimage.map_coordinates(im, (v + t).T, order=1,
                                                             mode="nearest"), y)[0, 1]
    g = min(((f(np.array([0, 0, z])), z) for z in np.arange(-2, 2.5, 0.5)))[1]
    t = minimize(f, [0, 0, g], method="Nelder-Mead", options=dict(maxiter=60, xatol=0.02)).x
    out = {"r": -f(t, mean), "shift": t}
    for k, m in masks.items():
        w = m[br]
        if w.sum() < 20:
            continue
        c = np.array([np.median(ndimage.map_coordinates(d[..., i], (v[w] + t).T, order=1,
                                                        mode="nearest")) for i in range(38)])
        out[k] = c / c.mean() * np.median(cbf[br][w]) / 0.75
    return out


# ---------------------------------------------------------------- one subject
def participants''',1)
s=s.replace('''        g = run_glm(S, sub, conf)
        del S
        t2med''','''        P, fd = motion(f"sub-{sub}/func/sub-{sub}_task-all_bold.nii.gz")
        moving = [*P.T, fd]
        out["fd"], out["n_vols"] = float(fd.mean()), len(Y)
        g = run_glm(S, sub, conf + moving)
        del S
        t2med''')
s=s.replace('''        g = run_glm(S, sub, conf)
        scale =''','''        g = run_glm(S, sub, conf + moving)
        scale =''')
s=s.replace('''signs=[(1, "storedpos")])
''','''signs=[(1, "storedpos")])
    for lab, thr in [("neg3.1", 3.1), ("neg4", 4.0)]:          # stricter negative masks
        out["native"] += native(sub, T, B, Z, Y, br, gm & br, excl, conds, signs=[(-1, lab)],
                                thr=thr)
    if Z:
        good = lambda c: gm & br & ~excl["control"] & ~excl[c]
        mk = {"CALC-positive": good("calc") & (Zs["calccontrol"] > 2.5),
              "CALC-negative": good("calc") & (Z["calccontrol"] < -2.5)}
        if "mem" in conds:
            mk["MEM-positive"] = good("mem") & (Zs["memcontrol"] > 2.5)
        out["asl"] = {c: asl_course(sub, c, T[c, "cbf"], br, aff, mk) for c in conds
                      if c != "rest"}
        out["zmap"] = (Zs["calccontrol"].astype(np.float16), Z["calccontrol"].astype(np.float16))
''')
s=s.replace('''signs=((1, "pos"), (-1, "neg"))):''','''signs=((1, "pos"), (-1, "neg")),
           thr=2.5):''').replace("(sgn * Z[con] > 2.5)","(sgn * Z[con] > thr)")
s=s.replace('''"""Load''','''"""Load''')
open(p,'w').write(s)
E
mkdir -p sub1 && cp sub/p*.pkl sub1/
sed -i "s/,min(v for k.*$/,{c:(None if a is None else round(float(a['r']),2)) for c,a in r.get('asl',{}).items()}/" runall.py
export OPENBLAS_NUM_THREADS=1; (time v/bin/python runall.py p029) 2>&1 | cut -c1-700; date -u
```

```
p029 52 stored 10.85 {'calccontrol': array([4.6000e-01, 4.5600e-01, 0.0000e+00, 1.1718e+04, 2.0476e+04]), 'memcontrol': array([3.770e-01, 3.120e-01, 0.000e+00, 2.849e+03, 3.847e+03]), 'calcrest': array([5.0900e-01, 4.9300e-01, 0.0000e+00, 1.5923e+04, 2.6936e+04])} {'mat_r': np.float64(0.999), 'semi_calc_oef': array([0.962, 0.   ]), 'semi_calc_cmro2': array([0.983, 0.   ]), 'semi_mem_oef': array([0.961, 0.   ]), 'semi_mem_cmro2': array([0.981, 0.   ])} {'control': 0.48, 'mem': 0.51, 'calc': 0.52}

real	0m57.075s
user	0m40.344s
sys	0m7.389s
Fri Jan  1 21:30:51 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; (time v/bin/python runall.py) > runall2.txt 2>&1; grep -c stored runall2.txt; grep -n "Trace\|Error" runall2.txt | head; grep -o "^p0.. [0-9]* [a-z]*\|{'control': [^}]*}" runall2.txt | paste - - | head -45; tail -4 runall2.txt; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sL -A "Mozilla/5.0" "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC14647/" -o pmc.html; ls -la pmc.html; curl -s "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC14647/fullTextXML" -o rai.xml; ls -la rai.xml; python3 - <<'E'
import re
t=open('rai.xml').read();print(t[:200])
for m in re.finditer(r'Shulman',t): pass
i=t.find('<table');print(len(t),i);x=re.sub(r'<[^>]+>',' ',t[i-1500:i+9000]);print(re.sub(r'\s+',' ',x)[:5000])
E
curl -s "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=14647" | head -c 600
ls ~/work/encore-registry/encore-registry/paper; (which pdftotext && pdftotext -layout ~/work/encore-registry/encore-registry/paper/*upp*.pdf - | head -5)
```

```
23
p020 62 segmented	{'control': None, 'mem': None, 'calc': None}
p021 65 segmented	{'control': 0.69, 'mem': 0.67, 'calc': 0.68}
p019 66 segmented	{'control': 0.55, 'mem': 0.46, 'calc': 0.5}
p023 66 segmented	{'control': 0.53, 'mem': 0.53, 'calc': 0.58}
p026 68 segmented	{'control': 0.56, 'mem': 0.58, 'calc': 0.49}
p027 66 segmented	{'control': 0.51, 'mem': 0.49, 'calc': 0.53}
p029 66 stored	{'control': 0.48, 'mem': 0.51, 'calc': 0.52}
p028 67 segmented	{'control': 0.56, 'mem': 0.6, 'calc': 0.59}
p030 65 segmented	{'control': 0.55, 'mem': 0.52, 'calc': 0.64}
p031 68 segmented	{'control': 0.19, 'mem': 0.1, 'calc': 0.11}
p033 68 segmented	{'control': 0.55, 'mem': 0.45, 'calc': 0.35}
p032 69 segmented	{'control': 0.49, 'mem': 0.44, 'calc': 0.43}
p034 66 segmented	{'control': 0.41, 'mem': 0.43, 'calc': 0.43}
p035 65 segmented	{'control': 0.43, 'mem': 0.48, 'calc': 0.58}
p036 67 segmented	{'control': 0.46, 'mem': 0.45, 'calc': 0.42}
p037 67 segmented	{'control': 0.57, 'mem': 0.54, 'calc': 0.58}
p038 68 segmented	{'control': 0.51, 'mem': 0.49, 'calc': 0.49}
p040 63 stored	{'control': 0.47, 'mem': 0.46, 'calc': 0.53}
p039 67 segmented	{'control': 0.45, 'mem': 0.46, 'calc': 0.39}
[... 27 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
t=open('pmc.html').read()
for m in re.finditer(r'<table',t):
    x=re.sub(r'<[^>]+>',' ',t[max(0,m.start()-800):m.start()+6000]);print(re.sub(r'\s+',' ',x)[:3000]);print('=====')
E
python3 - <<'E'
import re
t=open('/tmp/claude-1001/w/pmc.html').read();x=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))
for m in re.finditer(r'Talairach|coordinates',x): print(x[max(0,m.start()-300):m.start()+300]);print('--')
E
v/bin/python n1.py | head -60
```

```
the location of areas of the human brain exhibiting reductions in activity, as measured with either PET or fMRI, during the performance of a variety of cognitive tasks ( 3 ). Their coordinates are listed in Tables 1 and 2 of the present study. The regions are referred to by the Brodmann area originally assigned to them by Shulman et al. ( 3 ). Table 1. Data obtained from subjects in group I while they rested quietly but awake with their eyes closed Area x y z OEF P CBF P CMRO 2 P A M 31/7 −5 −49 40 1.010 0.62 1.374 * &lt;0.0001 1.397 * &lt;0.0001 B L 40 −53 −39 42 0.901 0.07 0.735 * &lt;0.0001 0.695 * &lt;0.0001 C L 39/19 −45 −67 36 0.987 0.66 0.813 * 0.0008 0.805 * 0.0003 D R 40 45 −57 34 0.978 0.26 1.002 0.96 0.998 0.97 E L lateral 8 −27 27 40 0.981 0.52 0.991 0.74 0.986 0.74 F L 8/9 −11 41 42 0.902 0.04 0.874 0.006 0.803 * 0.001 G R 8/9 5 49 36 0.887 0.004 0.893 0.01 0.813 * 0.001 H L 9 −15 55 26 0.943 0.35 0.813 * 0.0001 0.785 * 0.002 I L 10 −19 57 8 0.971 0.06 0.940 0.01 0.927 0.01 J M 10 −1 47 −4 0.933 0.01 1.284 * &lt;0.0001 1.203 * &lt;0.0001 K L 10/47 −33 45 −6 0.930 0.25 0.920 0.03 0.879 0.04 L M 32 3 31 −10 0.946 0.20 1.111 0.005 <td colspan="1" rowspan=
=====
 I the global values for OEF and CBF (± SD) were 0.40 ± 0.09 (dimensionless) and 46 ± 8 ml/(min × 100 g ), respectively. The mean arterial oxygen content for this group was 16.6 ± 0.16 ml/ml. From these data quantitative images of the CMRO 2 were created that yielded a mean cerebral hemisphere value of 2.94 ± 0.41 ml/(min × 100 g ) or 1.31 ± 0.18 μmol/(min × g ). The asterisks denote values that differ significantly from the global mean after correction for multiple comparisons. Table 2. Data obtained from subjects in group II while they rested quietly but awake with their eyes closed Area x y z OEF P CBF P CMRO 2 P A M 31/7 −5 −49 40 1.035 0.62 1.278 * &lt;0.0001 1.345 * &lt;0.0001 B L 40 −53 −39 42 0.903 0.04 0.804 0.0042 0.756 * 0.003 C L 39/19 −45 −67 36 0.997 0.94 0.805 * &lt;0.0001 0.820 * 0.0
[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > zm.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
S={s:pickle.load(open(f'sub/{s}.pkl','rb')) for s in P40};ss=[s for s in P40 if 'zmap' in S[s]]
print({s:(r.get('fd') and round(r['fd'],2),r.get('n_vols')) for s,r in S.items()})
shp={s:S[s]['zmap'][0].shape for s in ss}
C=np.full((len(ss),len(ss)),np.nan)
sm=lambda a: ndimage.gaussian_filter(np.maximum(a.astype(np.float32),0),1)[::2,::2]
a=[sm(S[s]['zmap'][0]) for s in ss];b=[sm(S[s]['zmap'][1]) for s in ss]
for i in range(len(ss)):
    for j in range(len(ss)):
        if a[i].shape==b[j].shape: C[i,j]=np.corrcoef(a[i].ravel(),b[j].ravel())[0,1]
for i,s in enumerate(ss):
    o=np.argsort(-np.nan_to_num(C[i]))[:3];print(s,'self %.2f'%C[i,i],'best',[(ss[k],round(C[i,k],2)) for k in o],'' if o[0]==i else '<<<')
E
v/bin/python zm.py
```

```
{'p019': (0.21, 400), 'p020': (0.21, 400), 'p021': (0.15, 400), 'p023': (0.19, 400), 'p026': (0.26, 400), 'p027': (0.26, 400), 'p028': (0.16, 400), 'p029': (0.17, 400), 'p030': (0.18, 400), 'p031': (0.16, 400), 'p032': (0.34, 400), 'p033': (0.18, 400), 'p034': (0.2, 400), 'p035': (0.21, 400), 'p036': (0.16, 400), 'p037': (0.14, 400), 'p038': (0.2, 400), 'p039': (0.16, 400), 'p040': (0.2, 400), 'p043': (0.18, 400), 'p044': (0.18, 400), 'p046': (0.17, 400), 'p047': (0.14, 400), 'p048': (0.26, 400), 'p049': (0.17, 400), 'p050': (0.17, 400), 'p051': (0.17, 400), 'p052': (0.17, 400), 'p054': (0.17, 400), 'p055': (0.24, 400), 'p058': (0.2, 200), 'p059': (0.18, 200), 'p060': (0.19, 200), 'p061': (0.14, 200), 'p063': (0.13, 200), 'p064': (0.14, 200), 'p065': (0.29, 200), 'p066': (0.24, 200), 'p067': (None, None), 'p068': (0.19, 200)}
p019 self 0.52 best [('p019', np.float64(0.52)), ('p020', np.float64(0.37)), ('p021', np.float64(0.15))] 
p020 self 0.52 best [('p020', np.float64(0.52)), ('p021', np.float64(0.22)), ('p019', np.float64(0.2))] 
p021 self 0.57 best [('p021', np.float64(0.57)), ('p023', np.float64(0.32)), ('p020', np.float64(0.31))] 
p023 self 0.68 best [('p023', np.float64(0.68)), ('p020', np.float64(0.44)), ('p021', np.float64(0.38))] 
p026 self 0.76 best [('p026', np.float64(0.76)), ('p034', np.float64(0.52)), ('p068', np.float64(0.52))] 
p027 self 0.73 best [('p027', np.float64(0.73)), ('p034', np.float64(0.57)), ('p032', np.float64(0.53))] 
p028 self 0.83 best [('p028', np.float64(0.83)), ('p046', np.float64(0.63)), ('p034', np.float64(0.63))] 
p029 self 0.66 best [('p029', np.float64(0.66)), ('p034', np.float64(0.56)), ('p058', np.float64(0.56))] 
p030 self 0.34 best [('p051', np.float64(0.35)), ('p030', np.float64(0.34)), ('p064', np.float64(0.31))] <<<
p031 self 0.62 best [('p031', np.float64(0.62)), ('p049', np.float64(0.58)), ('p034', np.float64(0.57))] 
p032 self 0.40 best [('p049', np.float64(0.42)), ('p032', np.float64(0.4)), ('p046', np.float64(0.39
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
t=open('pmc.html').read();i=t.find('<table');x=t[i:t.find('</table>',i)]
for r in re.findall(r'<tr.*?</tr>',x,re.S): print([re.sub(r'<[^>]+>|\s+',' ',c).strip() for c in re.findall(r'<t[dh].*?</t[dh]>',r,re.S)][:4])
E
curl -s "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pmc&term=10.1177/0271678X15625349[doi]" | grep -o "<Id>[0-9]*" ; for id in 4853838; do curl -sL -A "Mozilla/5.0" "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC$id/" -o hyder.html; done; python3 - <<'E'
import re
t=open('hyder.html').read();x=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t));print(len(x),x[:200])
for m in re.finditer(r'OEF',x): print(x[max(0,m.start()-150):m.start()+250]);print('--')
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; ls entries/fouke-2025; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; python3 - <<'E'
import json,glob
for f in glob.glob('entries/fouke-2025/*.ipynb'):
    n=json.load(open(f));print(f,n['metadata'],n['nbformat'],n['nbformat_minor'])
    for c in n['cells'][:12]: print('#####',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1500])
    for c in n['cells'][-3:]: print('#####',c['cell_type'],c['metadata']);print(''.join(c['source'])[:2500])
    break
E
head -c 9000 attempts/fouke-2025-01.yaml; head -c 3000 attempts/fouke-2025-01.yaml | grep -n inputs; grep -n "inputs" -A12 attempts/fouke-2025-01.yaml | head -30; ls schemas; python3 tools/entry.py --help | head -30
```

```
<persisted-output>
Output too large (31.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/b9vu7m8qm.txt

Preview (first 2KB):
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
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
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 -c "
import json,glob
for f in glob.glob('schemas/*'): print(f, len(open(f).read()))
d=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else {}
print(json.dumps(d)[:14000])"
```

```
schemas/paper-match.schema.json 2723
schemas/attempt.schema.json 27855
schemas/claims.schema.json 10922
schemas/entry.schema.json 2400
schemas/record.schema.json 7039
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was pub
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat schemas/entry.schema.json | head -c 2400; ls papers 2>/dev/null; ls papers/author-notes 2>/dev/null; sed -n '/^| DC are faster/,$p' entries/fouke-2025/README.md; python3 - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(n['metadata'],n['nbformat'],n['nbformat_minor'])
C=n['cells']
for c in C[:9]+C[-2:]: print('#####',c['cell_type'],c['metadata'],c.get('id'));print(''.join(c['source'])[:1800])
E
sed -n 1,40p attempts/fouke-2025-01.yaml; grep -n "^findings" -A30 attempts/fouke-2025-01.yaml | cut -c1-200
```

```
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
    "title": {"type": "string", "minLength": 1, "maxLength": 300},
    "description": {"type": "string", "minLength": 1},
    "license": {"description": "SPDX identifier.", "type": "string"},
    "python": {"description": "The Python version the entry runs on, major.minor; its lock is compiled for it (tools/entry.py lock). Entries from before the field run on the version their lock names.", "type": "string", "pattern": "^3\\.[0-9]+$"},
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n -i "plot\|figure\|summary\|header\|sanity\|finding-\|seed\|README\|inputs\|handover\|transcript\|question" docs/protocol.md | cut -c1-420 | head -120
```

```
32:`author`, `author-answers` when a reader answered a question on the claims
35:transcript and final report are kept in
36:[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
49:the PDF only to read a figure or a table the text garbles. If the full text is
52:can be supplied. Never write claims from the abstract. Do not copy figures.
77:   - One claim per finding, at the level of a figure panel or a reported
81:     precise enough to find without searching: a figure panel, or a section
86:     finding shown only in a figure, quote the legend or the sentence of the
123:     Methods, the figure legends, the supplement, or the code the paper
127:     If it cannot change the outcome (a plotting bin, a random seed), use a
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
186:### 6. Answer questions
193:question against the paper and decides whether the claims file is to change.
194:Where it is, the reader amends the claim, and the question's `answer` says
196:the claim stands. The reader marks each question answered in
197:`questions/<paper>.yaml`.
202:understand the claims, their data and their figures. The claims file still
231:   why in the notebook's header. If versions differ in content the analysis
240:   `inputs` in the attempt. A claim whose outside input is not public is
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 405,690p docs/protocol.md; date -u
```

```
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 267 more lines not kept]
```

**Agent**

Every input is now settled. I'll write the control-study loader next, since that's the last missing data path, and time it on one subject.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat >> ~/work/encore-registry/encore-registry/entries/epp-2025/epp.py <<'E'


# ---------------------------------------------------------------- control study
def _aligned(name, R=None, idx=None):
    """One raw series at the brain voxels of a reference volume, after rigid realignment."""
    g = stream4d(name)
    h, shape = next(g)
    T, P, Y = np.eye(4), [], None
    for t0, a in g:
        if R is None:
            R = Realign(a[..., 5], h.get_zooms()[:3])
            idx = np.argwhere(ndimage.binary_fill_holes(ndimage.binary_opening(R.brain)))
        if Y is None:
            Y = np.empty((shape[3], len(idx)), np.float32)
        for k in range(a.shape[3]):
            T = R.fit(a[..., k], T)
            P.append(R.params(T))
            Y[t0 + k] = R.sample(a[..., k], idx, T)
    return Y, np.array(P), R, idx


def task_blocks(name):
    """Blocks of an events file, by condition, without CTRL (the implicit baseline)."""
    e = table(name)
    return {k: list(zip(g.onset.astype(float), g.duration.astype(float)))
            for k, g in e.groupby("trial_type")}


LONG_CUTOFF = 480.0      # s; the paper's 100 s would remove 3-min blocks, whose cycle is 240 s


def load_control(sub, pre=20, post=170):
    """Control study, one subject: z maps from the 30-s (localizer) and the 3-min (longblock) runs,
    and the median BOLD time course of the 3-min blocks in each mask. The dataset holds only raw
    data for this study, so the series are realigned here; no grey matter map or distortion
    correction is applied. `pre` and `post` are in volumes around block onset."""
    t0 = time.time()
    b = f"sub-{sub}/func/sub-{sub}_task-"
    tr = 1.2
    Yl, Pl, R, idx = _aligned(b + "longblock_bold.nii.gz")
    runs = {"3-min": ("longblock", Yl, Pl, LONG_CUTOFF)}
    if has(b + "localizer_bold.nii.gz"):
        Ys, Ps, _, _ = _aligned(b + "localizer_bold.nii.gz", R, idx)
        runs["30-s"] = ("localizer", Ys, Ps, 100.0)
    sig = 6 / 2.3548 / R.z
    vol = np.zeros(R.brain.shape, np.float32)
    vol[tuple(idx.T)] = 1
    norm = ndimage.gaussian_filter(vol, sig)[tuple(idx.T)]
    out = dict(sub=sub, n_vols={k: len(v[1]) for k, v in runs.items()}, n_voxels=len(idx), masks={},
               course={}, blocks={}, fd={})
    masks = {}
    for k, (task, Y, P, cut) in runs.items():
        ev = task_blocks(b + task + "_events.tsv")
        ev = {c: [(o, d) for o, d in v if o + d <= len(Y) * tr + 1] for c, v in ev.items()
              if c in ("calc", "mem")}
        d = np.abs(np.diff(P, axis=0))
        fd = np.r_[0, d[:, :3].sum(1) + 50 * d[:, 3:].sum(1)]
        out["fd"][k] = float(fd.mean())
        S = np.empty_like(Y)
        for t in range(len(Y)):
            vol[tuple(idx.T)] = Y[t]
            S[t] = ndimage.gaussian_filter(vol, sig)[tuple(idx.T)] / norm
        dv = np.r_[0, np.sqrt(np.mean(np.diff(Y, axis=0) ** 2, 1))]
        X, names, N = design(ev, len(Y), cutoff=cut)
        C = np.column_stack([P, fd, dv])
        C = (C - C.mean(0)) / (C.std(0) + 1e-9)
        X = np.column_stack([X, C, N])
        c = {n: (np.arange(X.shape[1]) == names.index(n)).astype(float) for n in names}
        z = {n: v[1] for n, v in glm(S, X, c).items()}
        del S
        masks[k] = {"CALC-positive": z["calc"] > 2.5, "CALC-negative": z["calc"] < -2.5,
                    "MEM-positive": z["mem"] > 2.5}
        out["blocks"][k] = {n: len(v) for n, v in ev.items()}
        if k == "3-min":
            long_ev = ev
    ctrl = [(o, d) for o, d in task_blocks(b + "longblock_events.tsv")["control"]
            if o + d <= len(Yl) * tr + 1]
    base = np.concatenate([np.arange(round(o / tr) + 5, round((o + d) / tr)) for o, d in ctrl])
    for k, mm in masks.items():
        for n, m in mm.items():
            out["masks"][k, n] = int(m.sum())
            if m.sum() < 20:
                continue
            ts = np.median(Yl[:, m], 1)
            ts = 100 * (ts / np.median(ts[base]) - 1)
            seg, loc = [], []
            for o, d in long_ev["calc" if n.startswith("CALC") else "mem"]:
                i = round(o / tr)
                if i - pre < 0 or i + post > len(ts):
                    continue
                s = ts[i - pre:i + post]
                seg.append(s)
                near = np.r_[ts[i - 40:i], ts[min(i + 155, len(ts) - 1):i + 200]]
                loc.append(s - np.median(near))
            if seg:
                out["course"][k, n] = np.mean(seg, 0)
                out["course"][k + " local", n] = np.mean(loc, 0)
    out["seconds"] = time.time() - t0
    return out
E
cat > runc.py <<'E'
import sys,os,pickle,resource; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
from multiprocessing import Pool
def one(s):
    try: r=load_control(s)
    except Exception:
        import traceback; return s,traceback.format_exc()[-900:]
    pickle.dump(r,open(f'sub/{s}.pkl','wb'));p=20
    return s,round(r['seconds']),r['n_vols'],r['blocks'],r['fd'],{k:v for k,v in r['masks'].items()},{k:np.round([c[p+5:p+150].mean(),c[p+50:p+100].mean(),c[p+100:p+150].mean()],2) for k,c in r['course'].items()},resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024
if __name__=='__main__':
    listing()
    with Pool(int(sys.argv[1]),maxtasksperchild=1) as p:
        for r in p.imap_unordered(one,sys.argv[2:] or CTRLSTUDY,chunksize=1): print(*r,flush=True)
E
export OPENBLAS_NUM_THREADS=1; time v/bin/python runc.py 2 dp012 dp007
```

```
dp007 21 {'3-min': 830, '30-s': 400} {'3-min': {'calc': 2, 'mem': 2}, '30-s': {'calc': 4, 'mem': 4}} {'3-min': 0.16301873107291615, '30-s': 0.15742586879908982} {('3-min', 'CALC-positive'): 27820, ('3-min', 'CALC-negative'): 1486, ('3-min', 'MEM-positive'): 18731, ('30-s', 'CALC-positive'): 4189, ('30-s', 'CALC-negative'): 1756, ('30-s', 'MEM-positive'): 8866} {('3-min', 'CALC-positive'): array([0.17, 0.21, 0.04], dtype=float32), ('3-min local', 'CALC-positive'): array([0.62, 0.66, 0.5 ], dtype=float32), ('3-min', 'CALC-negative'): array([-0.61, -0.97, -0.24], dtype=float32), ('3-min local', 'CALC-negative'): array([-2.21, -2.57, -1.84], dtype=float32), ('3-min', 'MEM-positive'): array([0.34, 0.29, 0.41], dtype=float32), ('3-min local', 'MEM-positive'): array([0.33, 0.28, 0.4 ], dtype=float32), ('30-s', 'CALC-positive'): array([0.14, 0.13, 0.2 ], dtype=float32), ('30-s local', 'CALC-positive'): array([0.35, 0.34, 0.41], dtype=float32), ('30-s', 'CALC-negative'): array([-0.23, -0.29, -0.35], dtype=float32), ('30-s local', 'CALC-negative'): array([ 0.11,  0.05, -0.01], dtype=float32), ('30-s', 'MEM-positive'): array([ 0.15, -0.07,  0.09], dtype=float32), ('30-s local', 'MEM-positive'): array([-0.06, -0.27, -0.11], dtype=float32)} 992
dp012 33 {'3-min': 1650, '30-s': 400} {'3-min': {'calc': 4, 'mem': 4}, '30-s': {'calc': 4, 'mem': 4}} {'3-min': 0.23404789189445196, '30-s': 0.27070976223378546} {('3-min', 'CALC-positive'): 14585, ('3-min', 'CALC-negative'): 10337, ('3-min', 'MEM-positive'): 5303, ('30-s', 'CALC-positive'): 11155, ('30-s', 'CALC-negative'): 928, ('30-s', 'MEM-positive'): 1184} {('3-min', 'CALC-positive'): array([0.4 , 0.38, 0.44], dtype=float32), ('3-min local', 'CALC-positive'): array([0.4 , 0.38, 0.44], dtype=float32), ('3-min', 'CALC-negative'): array([-0.38, -0.42, -0.4 ], dtype=float32), ('3-min local', 'CALC-negative'): array([-0.35, -0.39, -0.37], dtype=float32), ('3-min', 'MEM-positive'): array([0.26, 0.27, 0.32], dtype=float32), ('3-min local', 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; (time v/bin/python runc.py 4) > runc.txt 2>&1; grep -c "^dp" runc.txt; grep -i "error" runc.txt|head; tail -3 runc.txt; cat > c1.py <<'E'
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
R={s:pickle.load(open(f'sub/{s}.pkl','rb')) for s in CTRLSTUDY if os.path.exists(f'sub/{s}.pkl')}
print({s:(r['n_vols'],r['blocks'].get('3-min')) for s,r in R.items()})
p=20
for k in ('3-min','3-min local','30-s','30-s local'):
    for n in ('CALC-positive','CALC-negative','MEM-positive'):
        c=np.array([r['course'][k,n] for r in R.values() if (k,n) in r['course']]);m=c.mean(0);mm=np.median(c,0)
        print(k,n,len(c),'whole %.2f plateau(>60s) %.2f mid %.2f last %.2f peak %.2f | median whole %.2f mid %.2f last %.2f'%(m[p+5:p+150].mean(),m[p+50:p+150].mean(),m[p+50:p+100].mean(),m[p+100:p+150].mean(),np.abs(m[p:p+50]).max(),mm[p+5:p+150].mean(),mm[p+50:p+100].mean(),mm[p+100:p+150].mean()))
E
v/bin/python c1.py; date -u
```

```
18
real	3m36.109s
user	11m44.936s
sys	0m34.382s
{'dp007': ({'3-min': 830, '30-s': 400}, {'calc': 2, 'mem': 2}), 'dp008': ({'3-min': 830, '30-s': 400}, {'calc': 2, 'mem': 2}), 'dp009': ({'3-min': 830, '30-s': 400}, {'calc': 2, 'mem': 2}), 'dp010': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp011': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp012': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp013': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp014': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp015': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp016': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp017': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp018': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp019': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp020': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp021': ({'3-min': 1650}, {'calc': 4, 'mem': 4}), 'dp022': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp023': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4}), 'dp024': ({'3-min': 1650, '30-s': 400}, {'calc': 4, 'mem': 4})}
3-min CALC-positive 18 whole 0.32 plateau(>60s) 0.31 mid 0.32 last 0.30 peak 0.47 | median whole 0.35 mid 0.35 last 0.33
3-min CALC-negative 18 whole -0.38 plateau(>60s) -0.41 mid -0.40 last -0.42 peak 0.44 | median whole -0.37 mid -0.37 last -0.41
3-min MEM-positive 18 whole 0.32 plateau(>60s) 0.32 mid 0.32 last 0.31 peak 0.44 | median whole 0.31 mid 0.31 last 0.32
3-min local CALC-positive 18 whole 0.39 plateau(>60s) 0.38 mid 0.39 last 0.37 peak 0.53 | median whole 0.40 mid 0.40 last 0.38
3-min local CALC-negative 18 whole -0.42 plateau(>60s) -0.45 mid -0.44 last -0.46 peak 0.48 | median whole -0.32 mid -0.32 last -0.37
3-min local MEM-positive 18 whole 0.31 plateau(>60s) 0.31 mid 0.31 last 0.31 peak 0.43 | median whole 0.29 mid 0.29 last 0.29
30-s CALC-positive 17 whole 0.34 plateau(>60s) 0.32 mid 0.3
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w/nb; cd $TMPDIR/w/nb; cat >> ~/work/encore-registry/encore-registry/entries/epp-2025/epp.py <<'E'


# ---------------------------------------------------------------- loading in parallel
_shared = {}


def _main(sub):
    return load_subject(sub, *_shared["main"])


def _repl(sub):
    return load_replication(sub, _shared["grid"])


def load_all(grid, subs=P40, procs=4):
    """load_subject for every main-study subject, `procs` at a time (about 1.5 GB each)."""
    from multiprocessing import get_context
    listing()
    _shared["main"] = (grid, *tissue(grid), participants())
    with get_context("fork").Pool(procs, maxtasksperchild=4) as p:
        return {r["sub"]: r for r in p.imap_unordered(_main, subs, chunksize=1)}


def load_replications(grid, subs=REPL, procs=4):
    from multiprocessing import get_context
    listing()
    _shared["grid"] = grid
    with get_context("fork").Pool(procs, maxtasksperchild=1) as p:
        d = {r["sub"]: r for r in p.imap_unordered(_repl, subs, chunksize=1)}
    return {s: d[s] for s in subs}


def load_controls(subs=CTRLSTUDY, procs=4):
    from multiprocessing import get_context
    listing()
    with get_context("fork").Pool(procs, maxtasksperchild=1) as p:
        d = {r["sub"]: r for r in p.imap_unordered(load_control, subs, chunksize=1)}
    return {s: d[s] for s in subs}


# ---------------------------------------------------------------- outside inputs
INPUTS = {
    "glasser": ("https://raw.githubusercontent.com/brainspaces/glasser360/"
                "f6ebdcbb9c593ade50882ec98a466177e17cb9f8/glasser360MNI.nii.gz", None),
    "venat": ("https://ndownloader.figshare.com/files/15347951", "bf9dc2bd8333211bd0bd5d268ca982b5")}


def outside(key):
    """An input from outside the dataset: (array, affine). Checked against its md5 when known."""
    import hashlib
    url, md5 = INPUTS[key]
    for k in range(4):
        try:
            r = requests.get(url, timeout=180)
            r.raise_for_status()
            break
        except Exception:
            if k == 3:
                raise
            time.sleep(5)
    if md5:
        assert hashlib.md5(r.content).hexdigest() == md5, "the file has changed"
    i = nib.Nifti1Image.from_bytes(gzip.decompress(r.content))
    return np.asarray(i.dataobj, np.float32).squeeze(), i.affine


# ---------------------------------------------------------------- regions (Fig. 2d)
def regions(grid, bsr, sign, size_mm3):
    """Connected regions of a thresholded map, as the Fig. 2 notebook makes them: BSR beyond 3 in
    clusters of more than 10 voxels, then nilearn's connected_regions (connected components, 6 mm
    smoothing argument) with a minimum size in cubic mm. Returns a list of voxel index arrays."""
    from nilearn.regions import connected_regions
    k = clusters(grid, bsr, 3, 10) == sign
    if not k.any():
        return []
    img = nib.Nifti1Image(grid.vol(np.where(k, np.abs(bsr), 0)), grid.affine)
    try:
        r, _ = connected_regions(img, min_region_size=size_mm3, extract_type="connected_components",
                                 smoothing_fwhm=6)
    except (TypeError, ValueError):
        return []
    a = np.asarray(r.dataobj)
    return [np.flatnonzero(a[..., i][grid.mask] != 0) for i in range(a.shape[3])]


def fuse(grid, regs, mm=6.0):
    """Join regions whose voxels mostly belong to the same Yeo network and that lie within `mm`."""
    from scipy.spatial import cKDTree
    net = [np.bincount(grid.net[r], minlength=7)[1:].argmax() + 1 for r in regs]
    lab = list(range(len(regs)))
    for i in range(len(regs)):
        for j in range(i):
            if net[i] == net[j] and cKDTree(grid.xyz[regs[i]]).query(grid.xyz[regs[j]])[0].min() <= mm:
                a, b = lab[i], lab[j]
                lab = [b if x == a else x for x in lab]
    return [np.concatenate([regs[i] for i in range(len(regs)) if lab[i] == u])
            for u in sorted(set(lab))]


def boot_median(x, rng, n=2000):
    """Median and 95% bootstrap interval over subjects."""
    x = np.asarray(x, float)
    b = np.median(x[rng.integers(0, len(x), (n, len(x)))], 1)
    return np.median(x), *np.percentile(b, [2.5, 97.5])


# ---------------------------------------------------------------- statistics
def perm_median(a, b, rng, n=2000):
    """Difference of medians (a minus b) and its two-sided permutation p (labels shuffled)."""
    d = np.median(a) - np.median(b)
    x, m, c = np.r_[a, b], len(a), 0
    for _ in range(n):
        rng.shuffle(x)
        c += abs(np.median(x[:m]) - np.median(x[m:])) >= abs(d)
    return d, (1 + c) / (1 + n)


def regress(y, X, names):
    """Least squares on mean-centred predictors; R squared, F, and each predictor's share of R
    squared averaged over the orders of entry (LMG), which is pingouin's `relimp`."""
    from itertools import combinations
    from math import factorial
    X = X - X.mean(0)
    n, p = X.shape
    r2 = lambda c: 0.0 if not c else 1 - np.sum(
        (y - y.mean() - X[:, c] @ np.linalg.lstsq(X[:, c], y - y.mean(), rcond=None)[0]) ** 2
    ) / np.sum((y - y.mean()) ** 2)
    R = {c: r2(list(c)) for k in range(p + 1) for c in combinations(range(p), k)}
    full = R[tuple(range(p))]
    share = []
    for i in range(p):
        s = 0
        for c in R:
            if i not in c:
                w = factorial(len(c)) * factorial(p - len(c) - 1) / factorial(p)
                s += w * (R[tuple(sorted((*c, i)))] - R[c])
        share.append(100 * s / full)
    A = np.column_stack([np.ones(n), X])
    b, *_ = np.linalg.lstsq(A, y, rcond=None)
    s2 = np.sum((y - A @ b) ** 2) / (n - p - 1)
    t = b / np.sqrt(s2 * np.diag(np.linalg.inv(A.T @ A)))
    return dict(r2=full, F=full / p / ((1 - full) / (n - p - 1)), df=(p, n - p - 1),
                b0=b[0], b=dict(zip(names, b[1:])), share=dict(zip(names, share)),
                p_max=float(2 * stats.t.sf(np.abs(t), n - p - 1).max()))
E
cd ..; grep -n "perm\|def \|shuffle" F_Fig4_5.txt | head -20; sed -n 1215,1250p F_Fig4.txt; v/bin/python - <<'E'
import sys,os; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
G=Grid();a,f=outside('glasser');print(a.shape,f,len(np.unique(a)),a.max());l=G.sample(a,f,0);print('labelled share',(l>0).mean(),len(np.unique(l)))
b,f=outside('venat');print(b.shape,f,b.min(),b.max());v=G.sample(b,f,1);print(np.percentile(v,[0,5,50,95,100]))
q=G.load('derivatives/sub-yv98_ses-4088+4137_QSM_L2000-vsmv3_2mm.nii.gz');print(np.percentile(q,[0,5,50,95,100]),(q==0).mean())
E
```

```
164:def statistic(x_true, x_false):
166:def statistic_GM(x_GM, x_false):
416:##permutation test, because data are smoothed/non-independent
417:res = stats.permutation_test((df_conc_vox['oef'] , df_disc_vox['oef']), statistic, permutation_type='independent', n_resamples=5000, alternative='two-sided')
419:print('permutation statistics true vs. false regions: ' + str(round(p_true_false, 6)))
420:res_GM = stats.permutation_test((df_GM_woPLS['oef'], df_disc_vox['oef']), statistic_GM, permutation_type='independent', n_resamples=5000, alternative='two-sided')
422:print('permutation statistics false vs GM value: ' + str(round(p_false_GM, 6))) 
1014:##permutation test, because data are smoothed/non-independent
1016:def statistic(VENAT_values_true, VENAT_values_false):
1018:def statistic_gm(VENAT_values_GM, VENAT_values_false):
1021:result = stats.permutation_test((VENAT_values_true, VENAT_values_false), statistic, permutation_type='independent', n_resamples=2000, alternative='two-sided')
1023:print('permutation statistics true vs. false, ' + contrast + ' all concordant/discordant voxels'  + ' :' + str(round(p_value, 6)))
1101:##permutation test, because data are smoothed/non-independent
1103:def statistic(QSM_values_true, QSM_values_false):
1105:def statistic_gm(QSM_GM, QSM_values_false):
1108:res_CALCneg = stats.permutation_test((QSM_values_true, QSM_values_false), statistic, permutation_type='independent', n_resamples=2000, alternative='two-sided')
1110:print('permutation statistics conc vs. disc. : ' + str(round(p_true_false, 6)))
1111:res_GM = stats.permutation_test((QSM_GM, QSM_values_false), statistic_gm, permutation_type='independent', n_resamples=2000, alternative='two-sided')
1113:print('permutation statistics disc vs. GM: ' + str(round(p_GM_false, 6)))
2095:def my_autopct(pct):
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cat > main_a.py <<'E'
# %% tags=
import time
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import ndimage, stats

import epp
from epp import P10, P30, P40, REPL, clusters, nmed, pct, seed

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 180)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
BLUE, ORANGE, GREEN, GREY, PURPLE = "#0072B2", "#D55E00", "#009E73", "#8C8C8C", "#AA4499"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})
NET = ["none"] + epp.NETS

started = time.time()
G = epp.Grid()
S = epp.load_all(G)
S = {s: S[s] for s in P40}
print(f"{len(S)} main-study subjects read in {(time.time() - started) / 60:.1f} min")
R = epp.load_replications(G)
print(f"{len(R)} replication subjects read; {(time.time() - started) / 60:.1f} min since the start")
part = epp.participants()
# %% tags=
def A(key, subs):
    """Subjects x voxels of one map at the group mask's voxels."""
    return np.stack([S[s]["mni"][key] for s in subs])


def within(value, expected, tol):
    return "in" if abs(value - expected) <= tol + 1e-9 else "OUT"


def compare(rows, title=""):
    """rows: (quantity, measured, expected, tolerance). Prints them; True when all are inside."""
    d = pd.DataFrame(rows, columns=["quantity", "measured", "paper", "tolerance"])
    d["verdict"] = [within(*r[1:]) for r in rows]
    print(title)
    print(d.round(4).to_string(index=False))
    return bool((d.verdict == "in").all())


# BOLD change per subject. Voxels whose baseline signal is below 10% of the subject's median over
# the mask (signal loss) have no meaningful percent change and are left out (NaN; 0 in the PLS).
NB = [s for s in P40 if ("boldmed", "calc") in S[s]["mni"]]      # MNI BOLD medians: 39 of 40
TB = {"calccontrol": ("calc", "control"), "memcontrol": ("mem", "control"),
      "calcrest": ("calc", "rest")}
dropped = {}


def bold_pct(con, subs):
    t, b = TB[con]
    out = []
    for s in subs:
        m = S[s]["mni"]
        x = m["bold", con].astype(float).copy()
        if ("boldmed", b) in m:
            low = m["boldmed", b] < 0.1 * np.median(m["boldmed", b])
            x[low] = np.nan
            dropped[s, con] = int(low.sum())
        out.append(x)
    return np.stack(out)


def bold_single(con, subs):
    """Change over one global baseline per subject: the input of the code's PLS."""
    t, b = TB[con]
    return np.stack([100 * (S[s]["mni"]["boldmed", t] - S[s]["mni"]["boldmed", b])
                     / S[s]["single"][b] for s in subs])


class Con:
    """Median over subjects of each voxel's percent change (method F) for one contrast."""

    def __init__(self, con, subs):
        t, b = TB[con]
        self.con, self.subs = con, subs
        self.s = dict(bold=bold_pct(con, subs), cbf=pct(A((t, "cbf"), subs), A((b, "cbf"), subs)),
                      full=pct(A((t, "cmro2"), subs), A((b, "cmro2"), subs)),
                      semi=pct(A(("semi", con, "cmro2"), subs), A((b, "cmro2"), subs)),
                      oef=pct(A(("semi", con, "oef"), subs), A((b, "oef"), subs)))
        for k, v in self.s.items():
            setattr(self, k, nmed(v))


CC, CC30 = Con("calccontrol", P40), Con("calccontrol", P30)
MC, CR = Con("memcontrol", P30), Con("calcrest", P30)

# PLS masks, under the seed of the claim that defines them and four more
PL, MASKS = {}, {}
for name, con, subs, claim in [("CC", "calccontrol", P40, "fig2a-pls-first-latent-variable"),
                               ("CC30", "calccontrol", P30, "fig2a-pls-first-latent-variable"),
                               ("MC", "memcontrol", P30, "figs2-pls-other-contrasts"),
                               ("CR", "calcrest", P30, "figs2-pls-other-contrasts")]:
    X = {"single": bold_single(con, [s for s in subs if s in NB]),
         "voxelwise": np.nan_to_num(bold_pct(con, subs))}
    for reading, x in X.items():
        for k in range(5):
            P = epp.PLS(x, np.random.default_rng(seed(claim, 1000 * k)))
            PL[name, reading, k] = P
            MASKS[name, reading, k] = clusters(G, P.bsr, 2, 30)
READ = ["single", "voxelwise"]
print("voxels in the PLS BOLD masks (claim's seed):")
print(pd.DataFrame([dict(contrast=n, baseline=r, n=40 if (n, r) == ("CC", "voxelwise") else
                         39 if n == "CC" else 30, positive=(m > 0).sum(), negative=(m < 0).sum())
                    for (n, r, k), m in MASKS.items() if k == 0]).to_string(index=False))
T1 = epp.nii("derivatives/MNI152_T1_2mm.nii.gz")
T1 = G.orient(T1[0], T1[1])


def slices(axs, v, cmap, vmin, vmax, zs=(-8, 8, 24, 40, 56)):
    """Axial slices of a group-mask map over the template; voxels that are NaN are not drawn."""
    o = np.full(G.shape, np.nan)
    o[G.mask] = v
    for ax, z in zip(np.ravel(axs), zs):
        k = int(round((z - G.affine[2, 3]) / 2))
        ax.imshow(T1[:, :, k].T, origin="lower", cmap="gray", vmin=0, vmax=14000)
        im = ax.imshow(o[:, :, k].T, origin="lower", cmap=cmap, vmin=vmin, vmax=vmax,
                       interpolation="nearest")
        ax.set_title(f"z = {z} mm", fontsize=8)
        ax.axis("off")
    return im
# %% tags=sanity
n = lambda f: sum(1 for x in epp.listing() if f(x))
print("snapshot", epp.DATASET, epp.TAG, "files:", len(epp.listing()))
tab = pd.DataFrame([dict(sub=s, conditions=4 if s in P30 else 2, Hct=r["hct"], O2sat=r["o2"],
                         volumes=r.get("n_vols"), mean_fd_mm=r.get("fd"), tsnr=r.get("tsnr_med"),
                         GM_map=r["gm_source"], M_pct=r["M"],
                         warp_r_min=min(v for k, v in r["check"].items() if k.startswith("warp")),
                         low_signal_voxels=dropped.get((s, "calccontrol")))
                    for s, r in S.items()])
print(tab.round(3).to_string(index=False))
print("\nwarp_r_min: lowest correlation, over CBF, R2', OEF, CBV and T2*, of my T2-to-MNI warp with "
      "the MNI maps the dataset holds for CTRL")
print("\nGroup mask voxels:", G.n, "; by network:", dict(zip(NET, np.bincount(G.net))))
print("\nRanges over subjects and mask voxels (1st, 50th, 99th percentile), CTRL:")
for p, u in [("cbf", "ml/100g/min, as stored"), ("cmro2", "umol/100g/min"), ("oef", "ratio"),
             ("cbv", "%"), ("R2prime", "1/s"), ("T2Smap", "ms")]:
    print(f"  {p:8s}", np.percentile(A(("control", p), P40), [1, 50, 99]).round(3), u)
ca = {s: 0.334 * r["hct"] * 55.6 * r["o2"] / 100 for s, r in S.items()}
rat = [np.median(A(("control", "cmro2"), [s])[0] / (A(("control", "cbf"), [s])[0] / 0.75
                 * A(("control", "oef"), [s])[0] * ca[s] / 100)) for s in P40]
print("\nStored CTRL CMRO2 over OEF x CBF/0.75 x CaO2, median per subject: "
      f"{min(rat):.3f} to {max(rat):.3f} (1 means the stored maps use the code's 1/0.75)")
c = pd.DataFrame({s: {k: v[0] for k, v in r["check"].items() if k.startswith("semi")}
                  for s, r in S.items()}).T
print("\nMy semi-quantitative maps against the stored ones in T2 space, r over grey matter, range "
      "over subjects:")
print(c.agg(["min", "median", "max", "count"]).round(3).to_string())
print("\nReplication subjects:")
print(pd.DataFrame([dict(sub=s, T1w=r["t1"], volumes_read="all" if not r["cut"] else r["cut"],
                         covered_pct=100 * (r["maps"]["control", "cbf"] > 0).mean(),
                         CBF=np.median(r["maps"]["control", "cbf"][r["maps"]["control", "cbf"] > 0]),
                         BOLD_change=np.median(r["maps"]["bold", "deposited"]))
                    for s, r in R.items()]).round(2).to_string(index=False))
w = R["r075"]["maps"]
st = G.load("derivatives/sub-r075/qmri/sub-r075_task-calc_space-MNI152-lowres_cbf.nii.gz")
k = (st > 0) & (w["calc", "cbf"] > 0)
sb = G.load("derivatives/sub-r075/func/sub-r075_task-calccontrol_space-MNI152_BOLD_percchange.nii.gz")
print("sub-r075, the one replication subject with MNI maps: my registration against them, CBF "
      f"r = {np.corrcoef(st[k], w['calc', 'cbf'][k])[0, 1]:.2f}, medians {np.median(st[k]):.1f} and "
      f"{np.median(w['calc', 'cbf'][k]):.1f}; BOLD change, rank correlation "
      f"{stats.spearmanr(sb[k], w['bold', 'deposited'][k])[0]:.2f}")
# %% tags=finding-replication-r2prime
rows, show = [], {}
for s in REPL:
    q = f"derivatives/sub-{s}/qmri/sub-{s}_task-"
    f = {k: q + k + ".nii.gz" for k in ["calc_space-lowres_R2prime", "control_space-lowres_R2prime",
                                        "calc_space-lowres_cbf", "control_space-lowres_cbf"]}
    a = {k: epp.nii(v)[0] for k, v in f.items()}
    oef, cbv = epp.nii(q + "control_space-lowres_oef.nii.gz")[0], epp.nii(
        q + "control_space-lowres_cbv.nii.gz")[0]
    r2 = oef * epp.oef_const(38) * cbv / 100
    k = (a["control_space-lowres_cbf"] > 5) & (oef > 0.1) & (oef < 0.9)
    x = [a["calc_space-lowres_R2prime"], a["control_space-lowres_R2prime"], a["calc_space-lowres_cbf"]]
    rows.append(dict(sub=s, calc_R2prime_equals_calc_cbf=np.array_equal(x[0], x[2]),
                     control_R2prime_equals_calc_cbf=np.array_equal(x[1], x[2]),
                     calc_cbf_equals_control_cbf=np.array_equal(x[2], a["control_space-lowres_cbf"]),
                     median_of_R2prime_file=np.median(x[1][k]), median_CBF_calc=np.median(x[2][k]),
                     R2prime_implied_by_OEF=np.median(r2[k])))
    show[s] = (x[1][k], r2[k])
print(pd.DataFrame(rows).round(2).to_string(index=False))
fig, ax = plt.subplots(1, 3, figsize=(10, 3))
for a_, s in zip(ax, ["r071", "r075", "r078"]):
    h = dict(bins=np.linspace(0, 80, 81), density=True, histtype="step", lw=1.5)
    a_.hist(show[s][0], color=ORANGE, label="file named control R2prime", **h)
    a_.hist(show[s][1], color=BLUE, label="R2' implied by stored OEF and CBV", **h)
    a_.set(title=f"sub-{s}", xlabel="value (1/s if R2')", ylabel="density", xlim=(0, 80))
ax[0].legend(fontsize=7)
fig.suptitle("The replication study's R2prime files hold the CALC blood flow map, not R2'")
fig.tight_layout()
plt.show()
# %% tags=finding-replication-swapped-maps
rows = []
for s in REPL:
    q = f"derivatives/sub-{s}/qmri/sub-{s}_task-"
    for c_ in ("control", "calc"):
        f, o, m, v = [epp.nii(q + f"{c_}_space-lowres_{p}.nii.gz")[0] for p in
                      ("cbf", "oef", "cmro2", "cbv")]
        ca_ = 0.334 * 38 * 55.6 * 0.98 / 100
        if o.shape != f.shape or v.shape != f.shape:
            rows.append(dict(sub=s, condition=c_, grid=f"{o.shape} against {f.shape}"))
            continue
        k = (f > 10) & (m > 5) & (m < 600)
        imp = m / np.where(f > 0, f, np.nan) * 0.75 / ca_          # OEF implied by CMRO2 and CBF
        rows.append(dict(sub=s, condition=c_, r_OEF_with_implied=np.corrcoef(o[k], imp[k])[0, 1],
                         median_OEF_file=np.median(o[k]), median_implied=np.median(imp[k]),
                         median_CBV_file=np.median(v[k])))
d = pd.DataFrame(rows)
print("OEF file against the OEF implied by the same subject's CMRO2 and CBF files:")
print(d.round(3).to_string(index=False))
same = {}
for name, x in epp.listing().items():
    if "/sub-r07" in name and "space-lowres" in name and name.endswith(".nii.gz"):
        same.setdefault(x["id"], []).append(name.split("/")[-1])
print("\nIdentical files that carry different subjects' names:")
for v in same.values():
    if len({x[:8] for x in v}) > 1:
        print("  ", v)
fig, ax = plt.subplots(1, 3, figsize=(10, 3.2))
for a_, (s, c_) in zip(ax, [("r075", "control"), ("r074", "control"), ("r073", "calc")]):
    q = f"derivatives/sub-{s}/qmri/sub-{s}_task-{c_}_space-lowres_"
    f, o, m = [epp.nii(q + p + ".nii.gz")[0] for p in ("cbf", "oef", "cmro2")]
    k = np.flatnonzero((f > 10) & (m > 5) & (m < 600))[::15]
    a_.plot((m.ravel()[k] / f.ravel()[k] * 0.75 / ca_), o.ravel()[k], ".", ms=2, color=BLUE)
    a_.plot([0, 1.5], [0, 1.5], "k--", lw=1)
    a_.set(title=f"sub-{s} {c_}", xlabel="OEF implied by CMRO2 and CBF", ylabel="value in OEF file",
           xlim=(0, 1.5), ylim=(0, 10 if s == "r074" else 1.5))
fig.suptitle("OEF files against the same subject's other maps (dashed: agreement; left: a correct file)")
fig.tight_layout()
plt.show()
# %% tags=finding-p029-uncorrected-cmro2
q = "derivatives/sub-p029/qmri/sub-p029_task-"
x, y = [G.load(q + f"{c_}_space-MNI152_desc-orig_cmro2" + e) for c_ in ("calc", "control")
        for e in (".nii", ".nii.gz") if epp.has(q + f"{c_}_space-MNI152_desc-orig_cmro2" + e)][:2]
L = epp.listing()
ids = {n: L[n]["id"][:30] for n in L if "sub-p029" in n and "desc-orig_cmro2" in n and "json" not in n
       and ("calc" in n or "control" in n)}
for n_, i in ids.items():
    print(i, n_.split("/")[-1])
own = S["p029"]["mni"]["calc", "cmro2"]
ctl = S["p029"]["mni"]["control", "cmro2"]
print("calc desc-orig equals control desc-orig in MNI space:", np.array_equal(x, y),
      "; r of that map with CTRL computed in T2 space:", round(np.corrcoef(x, ctl)[0, 1], 4),
      "and with CALC:", round(np.corrcoef(x, own)[0, 1], 4))
fig, ax = plt.subplots(1, 2, figsize=(7, 3))
for a_, v, l in [(ax[0], ctl, "CTRL CMRO2 from T2 space"), (ax[1], own, "CALC CMRO2 from T2 space")]:
    a_.plot(v[::10], x[::10], ".", ms=2, color=BLUE)
    a_.plot([0, 350], [0, 350], "k--", lw=1)
    a_.set(xlim=(0, 350), ylim=(0, 350), xlabel=l + " (umol/100g/min)", ylabel="file named calc desc-orig")
fig.suptitle("sub-p029: the file named CALC (uncorrected CMRO2, MNI) holds the CTRL map")
fig.tight_layout()
plt.show()
# %% tags=finding-truncated-files
# A missing end of a file is a number, not a picture: no plot.
import requests
for s, n_ in [("p051", "derivatives/sub-p051/func/sub-p051task-all_space-MNI152_res-2_desc-preproc_bold.nii.gz"),
              ("r076", "derivatives/sub-r076/func/sub-r076_task-locmem_space-lowres_desc-preproc_bold.nii.gz")]:
    g = epp.stream4d(n_)
    h, shape = next(g)
    read = 0
    try:
        for t, a in g:
            read = t + a.shape[3]
        print(s, "complete", read)
    except EOFError as e:
        print(f"sub-{s}: header says {shape[3]} volumes; the gzip stream ends after volume {read} "
              f"({e}); size in the snapshot {epp.listing()[n_]['size']:,} bytes")
try:
    epp.fetch("sub-r079/anat/sub-r079_T1w.nii.gz")
    print("sub-r079 T1w read")
except requests.HTTPError as e:
    print("sub-r079 raw T1w:", str(e)[:60])
# %% tags=finding-first-level-maps
z = pd.DataFrame([dict(sub=s, contrast=c_, r=v[0], dice=v[1], stored_min=v[2], stored_n=v[3], own_n=v[4])
                  for s, r in S.items() for c_, v in r["zcheck"].items()])
print("Stored first-level z maps (T2 space): number", len(z), "; lowest value in any of them:",
      z.stored_min.min(), "(no negative values, so no CALC-negative or MEM-negative areas)")
print("\nAgainst my GLM on the same preprocessed BOLD (r over voxels with stored z > 0, Dice at z > 2.5):")
print(z.groupby("contrast")[["r", "dice", "stored_n", "own_n"]].median().round(2).to_string())
ss = [s for s in P40 if "zmap" in S[s]]
sm = lambda a: ndimage.gaussian_filter(np.maximum(a.astype(np.float32), 0), 1)[::2, ::2]
a, b = [[sm(S[s]["zmap"][i]) for s in ss] for i in (0, 1)]
C = np.array([[np.corrcoef(x.ravel(), y.ravel())[0, 1] if x.shape == y.shape else np.nan for y in b]
              for x in a])
d = np.diag(C)
off = np.where(np.eye(len(ss)) > 0, np.nan, C)
bad = [s for s, x in zip(ss, d) if x < 0.35]
print("\nSmoothed positive part, r of each stored CALC map with my map of the same subject: median "
      f"{np.median(d):.2f}; below 0.35 in", {s: round(float(x), 2) for s, x in zip(ss, d) if x < 0.35})
bo = pd.DataFrame([x for s in P40 for x in S[s]["native"]])
v = bo[(bo.par == "bold_vox") & (bo.roi == "calccontrol_storedpos")].set_index("sub")["median"]
print("Median BOLD change inside each stored CALC-positive mask, %: in these subjects",
      v[bad].round(2).to_dict(), "; in the others", v.drop(bad).min().round(2), "to", v.drop(bad).max().round(2))
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
im = ax[0].imshow(C, cmap="viridis", vmin=0, vmax=0.85)
ax[0].set(title="r of stored map (row) with my map (column)", xlabel="my first-level map, subject",
          ylabel="stored first-level map, subject")
for a_ in (ax[0].xaxis, ax[0].yaxis):
    a_.set_ticks(range(0, len(ss), 3), [ss[i] for i in range(0, len(ss), 3)], fontsize=6)
ax[0].tick_params(axis="x", rotation=90)
fig.colorbar(im, ax=ax[0], shrink=0.8)
ax[1].plot(np.nanmax(off, 1), d, "o", color=BLUE)
for i, s in enumerate(ss):
    if s in bad:
        ax[1].plot(np.nanmax(off, 1)[i], d[i], "o", color=ORANGE)
        ax[1].annotate(s, (np.nanmax(off, 1)[i], d[i]), fontsize=8)
ax[1].plot([0, 0.9], [0, 0.9], "k--", lw=1)
ax[1].set(xlim=(0, 0.9), ylim=(0, 0.9), xlabel="best r with another subject's map",
          ylabel="r with the same subject's map", title="Stored CALC map against my GLM")
fig.tight_layout()
plt.show()
# %% tags=finding-missing-files
# Presence of files is a table, drawn as one cell per subject and file.
pat = {"MNI BOLD": "derivatives/sub-{s}/func/sub-{s}task-all_space-MNI152_res-2_desc-preproc_bold.nii.gz",
       "T2-space BOLD": "derivatives/sub-{s}/func/sub-{s}_task-all_space-T2_desc-preproc_bold.nii.gz",
       "1st-level CALC map": "derivatives/sub-{s}/func/sub-{s}_1stlevel_calccontrol_space-T2.nii.gz",
       "events file": "sub-{s}/func/sub-{s}_task-all_events.tsv",
       "grey matter, T2 space": "derivatives/sub-{s}/qmri/sub-{s}_space-T2_GM.nii",
       "T2-to-T1w matrix": "derivatives/sub-{s}/anat/sub-{s}_desc-fmriprep_T2_to_T1w.mat",
       "semi CALC CMRO2, T2": "derivatives/sub-{s}/qmri/sub-{s}_task-calc_base-control_space-T2_desc-semi-quant-corrected_cmro2",
       "MEM CBF, MNI": "derivatives/sub-{s}/qmri/sub-{s}_task-mem_space-MNI152_cbf",
       "pCASL series, CTRL": "derivatives/sub-{s}/qmri/sub-{s}_task-control_acq-epi_asl.nii.gz"}
H = np.array([[any(epp.has(p.format(s=s) + e) for e in ("", ".nii", ".nii.gz")) for s in P40]
              for p in pat.values()], int)
for (k, _), h in zip(pat.items(), H):
    need = P30 if k.startswith("MEM") else P40
    print(f"{k:24s} missing in", [s for s, x in zip(P40, h) if not x and s in need] if h.sum() else "all")
conf = [f for f in epp.listing() if "confound" in f.lower()]
print("files with fMRIPrep confounds:", len(conf))
ev = epp.table("sub-p034/func/sub-p034_task-all_events.tsv")
print("conditions named in an events file (sub-p034):", sorted(ev.trial_type.unique()))
fig, ax = plt.subplots(figsize=(10, 2.8))
ax.imshow(H, aspect="auto", cmap=plt.matplotlib.colors.ListedColormap([ORANGE, "#DDDDDD"]), vmin=0, vmax=1)
ax.set_yticks(range(len(pat)), pat)
ax.set_xticks(range(40), P40, rotation=90, fontsize=6)
ax.set_title("Files the analysis needs: grey present, orange absent (MEM does not apply to p058 to p068)")
fig.tight_layout()
plt.show()
# %% tags=finding-identical-files
by = {}
for name, x in epp.listing().items():
    if name.endswith((".nii", ".nii.gz")) and x["size"] > 2000:
        by.setdefault(x["id"] if x["annexed"] else name, []).append(name)
tail = lambda f: f.split("/")[-1].split(".")[0]
print("Identical images whose names say different conditions or subjects:")
import re
for v in by.values():
    tasks = {re.search(r"task-([a-z]+)", f)[1] if "task-" in f else "" for f in v}
    subs_ = {re.search(r"sub-([a-z]+\d+)", f)[1] for f in v if "sub-" in f}
    if len(v) > 1 and (len(tasks) > 1 or len(subs_) > 1):
        print("  ", [tail(f) for f in v])
E
wc -c main_a.py
```

```
19478 main_a.py
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cat > main_b.py <<'E'
# %% tags=claim:table1-gm-baseline-values
nat = pd.DataFrame([x for s in P40 for x in S[s]["native"]])
gm = nat[nat.roi == "GM"]
EXP = [("R2prime", 5.3, 0.4), ("cbv", 4.8, 0.2), ("oef", 0.39, 0.04), ("cbf", 44.5, 7.2),
       ("cmro2", 127.8, 18.4)]
ok = {}
for scale, fc, fm in [("1/0.75 (code)", 1 / 0.75, 1), ("1.25 (Methods)", 1.25, 1.25 * 0.75)]:
    for reading in ["subject-condition values (code)", "subject means"]:
        rows = []
        for p, e, t in EXP:
            x = gm[gm.par == p]
            x = x["mean"] if reading.startswith("subject-c") else x.groupby("sub")["mean"].mean()
            x = x * {"cbf": fc, "cmro2": fm}.get(p, 1)
            rows.append((p, x.mean(), e, t))
            ok.setdefault((scale, reading, "sd"), []).append(round(x.std(), 2))
        ok[scale, reading] = compare(rows, f"\nCBF scaling {scale}; {reading}")
        print("s.d.:", ok[scale, reading, "sd"])
print("\nvoxels per subject and condition after the exclusions:", gm[gm.par == "cbf"].n.describe()[
    ["min", "50%", "max"]].astype(int).to_dict())
fig, ax = plt.subplots(1, 5, figsize=(10, 2.8))
for a_, (p, e, t) in zip(ax, EXP):
    x = gm[gm.par == p].groupby("sub")["mean"].mean() * (1 / 0.75 if p == "cbf" else 1)
    a_.axhspan(e - t, e + t, color=GREY, alpha=0.3, label="paper, mean and s.d.")
    a_.axhline(e, color=GREY)
    a_.plot(np.linspace(-0.3, 0.3, len(x)), x, ".", color=BLUE, label="subjects")
    a_.axhline(x.mean(), color=BLUE, ls="--", label="mean here")
    a_.set(title=p, xticks=[])
ax[0].legend(fontsize=6)
fig.suptitle("Grey matter means per subject (CBF / 0.75)")
fig.tight_layout()
plt.show()
# %% tags=claim:fig2a-pls-first-latent-variable
claim = "fig2a-pls-first-latent-variable"
DIFF = {"BOLD, single baseline (code)": None, "BOLD, voxelwise baseline": None,
        "CBF": A(("calc", "cbf"), P40) - A(("control", "cbf"), P40),
        "CBV (10)": A(("calc", "cbv"), P10) - A(("control", "cbv"), P10),
        "T2*": A(("calc", "T2Smap"), P40) - A(("control", "T2Smap"), P40),
        "CMRO2, full": A(("calc", "cmro2"), P40) - A(("control", "cmro2"), P40)}
rows, BSR = [], {}
for name, x in DIFF.items():
    ps = []
    for k in range(5):
        P = (PL["CC", "single" if "single" in name else "voxelwise", k] if x is None else
             epp.PLS(x, np.random.default_rng(seed(claim, 1000 * k))))
        ps.append(P.p)
        if k == 0:
            BSR[name] = P
    m = clusters(G, BSR[name].bsr, 2, 30)
    rows.append([name, *ps, (m > 0).sum(), (m < 0).sum()])
print(pd.DataFrame(rows, columns=["analysis", "p (claim's seed)", "+1000", "+2000", "+3000", "+4000",
                                  "positive voxels", "negative voxels"]).round(5).to_string(index=False))
D = DIFF["CBV (10)"].astype(float)
g = D @ D.T
s_ = np.array(np.meshgrid(*[[1, -1]] * 10)).reshape(10, -1).T
q = np.einsum("ij,jk,ik->i", s_, g, s_)
print(f"\nCBV, all {len(s_)} exchanges of the 10 subjects: exact p = {np.mean(q >= g.sum() * (1 - 1e-9)):.4f}"
      f"; the smallest p that 10 subjects allow is {2 / len(s_):.4f}")
fig, ax = plt.subplots(1, 6, figsize=(12, 2.4), sharey=True)
for a_, (name, P) in zip(ax, BSR.items()):
    a_.hist(P.sv / P.s0, bins=50, color=GREY)
    a_.axvline(1, color=ORANGE)
    a_.set(title=name, xlabel="singular value / observed")
ax[0].set_ylabel("permutations")
fig.suptitle("Permuted first singular value over the observed one (orange)")
fig.tight_layout()
plt.show()
# %% tags=
def canon(m, c, sign, o="full"):
    """Medians over the mask's voxels, and both n-ratios (method I)."""
    k = m == sign
    f, x = c.cbf[k], getattr(c, o)[k]
    return dict(voxels=int(k.sum()), bold=np.nanmedian(c.bold[k]), cbf=np.nanmedian(f),
                cmro2=np.nanmedian(x), n_medians=np.nanmedian(f) / np.nanmedian(x),
                n_voxels=np.nanmedian(f / x))


def by_subject(m, c, sign, o="full"):
    k = m == sign
    return {p: nmed(c.s[q][:, k], 1) for p, q in [("bold", "bold"), ("cbf", "cbf"), ("cmro2", o)]}


def strip(ax, d, exp=None, title=""):
    for i, (k, x) in enumerate(d.items()):
        ax.plot(i + np.linspace(-0.25, 0.25, len(x)), np.sort(x), ".", color=BLUE, ms=4)
        ax.plot([i - 0.3, i + 0.3], [np.median(x)] * 2, color=ORANGE, lw=2)
    ax.axhline(0, color="k", lw=0.7)
    ax.set_xticks(range(len(d)), d)
    ax.set_title(title)
# %% tags=claim:fig2b-calc-positive-canonical
t = pd.DataFrame([dict(baseline=r, seed=k, **canon(MASKS["CC", r, k], CC, 1)) for r in READ for k in range(5)])
print(t.round(3).to_string(index=False))
for r in READ:
    v = t[(t.baseline == r) & (t.seed == 0)].iloc[0]
    for n_ in ["n_medians", "n_voxels"]:
        compare([("BOLD", v.bold, 0.37, 0.037), ("CBF", v.cbf, 6.5, 0.65), ("CMRO2", v.cmro2, 3.1, 0.31),
                 ("n-ratio", v[n_], 2.1, 0.21)], f"\n{r} baseline, {n_}")
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
k = MASKS["CC", "single", 0] == 1
for c_, v, e, col in [("CBF", CC.cbf[k], 6.5, BLUE), ("CMRO2", CC.full[k], 3.1, ORANGE)]:
    ax[0].hist(v, bins=np.linspace(-30, 40, 71), histtype="step", color=col, label=c_)
    ax[0].axvline(np.median(v), color=col)
    ax[0].axvline(e, color=col, ls=":")
ax[0].set(xlabel="median change over subjects (%)", ylabel="voxels",
          title="CALC-positive mask (solid: median here, dotted: paper)")
ax[0].legend()
d = by_subject(MASKS["CC", "single", 0], CC, 1)
strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Median in the mask, each subject (%)")
ax[1].set_ylim(-50, 60)
print("\nsubjects with a positive median in the mask:", {p: int((v > 0).sum()) for p, v in d.items()}, "of 40;",
      "voxels outside the histogram:", int(((CC.cbf[k] < -30) | (CC.cbf[k] > 40)).sum()))
fig.tight_layout()
plt.show()
# %% tags=claim:fig2b-calc-negative-near-zero
t = pd.DataFrame([dict(baseline=r, seed=k, **canon(MASKS["CC", r, k], CC, -1),
                       amplitude_pct=-100 * canon(MASKS["CC", r, k], CC, -1)["bold"]
                       / canon(MASKS["CC", r, k], CC, 1)["bold"]) for r in READ for k in range(5)])
print(t.drop(columns=["n_medians", "n_voxels"]).round(3).to_string(index=False))
for r in READ:
    v = t[(t.baseline == r) & (t.seed == 0)].iloc[0]
    compare([("BOLD", v.bold, -0.26, 0.026), ("negative over positive, %", v.amplitude_pct, 70, 7),
             ("CBF near zero", v.cbf, 0, 1), ("CMRO2 near zero", v.cmro2, 0, 1)], f"\n{r} baseline")
print("Fig. S1a prints -0.83% for CBF and +0.43% for CMRO2 in this mask")
d = by_subject(MASKS["CC", "single", 0], CC, -1)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
k = MASKS["CC", "single", 0] == -1
for c_, v, col in [("CBF", CC.cbf[k], BLUE), ("CMRO2", CC.full[k], ORANGE)]:
    ax[0].hist(v, bins=np.linspace(-30, 40, 71), histtype="step", color=col, label=c_)
    ax[0].axvline(np.median(v), color=col)
ax[0].axvspan(-1, 1, color=GREY, alpha=0.3, label="near zero")
ax[0].set(xlabel="median change over subjects (%)", ylabel="voxels", title="CALC-negative mask")
ax[0].legend()
strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Median in the mask, each subject (%)")
ax[1].set_ylim(-50, 60)
fig.tight_layout()
plt.show()
# %% tags=
PARS = ["cbf", "cmro2", "oef", "T2Smap", "cbv"]


def native(con, mask, subs=P40, pars=PARS, scale=1 / 0.75):
    """Method G: each subject's medians in a native-space area, paired t-tests over subjects."""
    t, b = TB[con]
    d = nat[(nat.roi == f"{con}_{mask}") & nat["sub"].isin(subs)]
    rows, keep = [], {}
    for p in pars:
        w = d[d.par == p].pivot(index="sub", columns="cond", values="median")
        if p == "cbv":
            w = w.loc[[s for s in w.index if s in P10]]
        w = w.dropna()
        x, q = w[t] - w[b], 100 * (w[t] - w[b]) / w[b]
        f = scale if p == "cbf" else scale * 0.75 if p == "cmro2" else 1
        T = stats.ttest_rel(w[t], w[b])
        rows.append(dict(measure=p, n=len(w), abs_median=f * x.median(), abs_mean=f * x.mean(),
                         pct_median=q.median(), pct_mean=q.mean(), t=T.statistic, p=T.pvalue))
        keep[p] = q
    for p in ["bold_roi", "bold_vox"]:
        x = d[d.par == p].set_index("sub")["median"].dropna()
        rows.append(dict(measure=p, n=len(x), pct_median=x.median(), pct_mean=x.mean()))
        keep[p] = x
    o = pd.DataFrame(rows).set_index("measure")
    o.attrs["voxels"] = d[d.par == "cbf"].groupby("sub").n.first()
    return o, keep


NATIVE = {(c, m): native(c, m, P40 if c == "calccontrol" else P30)
          for c in TB for m in ["storedpos", "pos", "neg", "neg3.1", "neg4"]}


def show_native(con, masks):
    for m in masks:
        o, _ = NATIVE[con, m]
        v = o.attrs["voxels"]
        name = {"storedpos": "stored first-level map, z > 2.5", "pos": "my GLM, z > 2.5",
                "neg": "my GLM, z < -2.5", "neg3.1": "my GLM, z < -3.1", "neg4": "my GLM, z < -4"}[m]
        print(f"\n{con}, {name}; voxels per subject {v.min()} to {v.max()}, median {v.median():.0f}")
        print(o.to_string(float_format=lambda x: f"{x:.4g}"))


def plot_native(con, m, exp, title):
    _, k = NATIVE[con, m]
    fig, ax = plt.subplots(figsize=(7, 3))
    d = {"10 x BOLD": 10 * k["bold_roi"], "CBF": k["cbf"], "CMRO2": k["cmro2"], "OEF": k["oef"],
         "T2*": k["T2Smap"]}
    strip(ax, d, title=title + " (orange: median, black diamond: paper)")
    for i, e in enumerate(exp):
        if e is not None:
            ax.plot(i, e, "kD", ms=6, mfc="none")
    ax.set_ylabel("change (%)")
    ax.set_ylim(-40, 50)
    print("points outside the axes:", sum(int((np.abs(np.asarray(v) - 5) > 45).sum()) for v in d.values()))
    fig.tight_layout()
    plt.show()
# %% tags=claim:fig2c-native-calc-positive
show_native("calccontrol", ["storedpos", "pos"])
for m in ["storedpos", "pos"]:
    o, _ = NATIVE["calccontrol", m]
    for st in ["median", "mean"]:
        for b_ in ["bold_roi", "bold_vox"]:
            compare([("BOLD %", o.loc[b_, "pct_" + st], 0.70, 0.07), ("CBF %", o.loc["cbf", "pct_" + st], 7.7, 0.77),
                     ("CBF, ml (1/0.75)", o.loc["cbf", "abs_" + st], 3.1, 0.31),
                     ("CBF, ml (1.25)", o.loc["cbf", "abs_" + st] * 0.9375, 3.1, 0.31),
                     ("CMRO2 %", o.loc["cmro2", "pct_" + st], 4.9, 0.49),
                     ("CMRO2, umol (1/0.75)", o.loc["cmro2", "abs_" + st], 6.4, 0.64),
                     ("CMRO2, umol (1.25)", o.loc["cmro2", "abs_" + st] * 0.9375, 6.4, 0.64)],
                    f"\nmask {m}, {st} over subjects, {b_}")
plot_native("calccontrol", "storedpos", [7.0, 7.7, 4.9, -3.2, None], "Native CALC-positive areas against CTRL")
# %% tags=claim:fig2c-native-calc-negative-none
show_native("calccontrol", ["neg", "neg3.1", "neg4"])
print("\nTable S1: BOLD -0.34%, CBF -1.9%, CMRO2 -0.3%, OEF 0.01% (all but BOLD n.s.)")
for m in ["neg", "neg3.1", "neg4"]:
    o, _ = NATIVE["calccontrol", m]
    compare([(f"BOLD, {m}, {b_}, median", o.loc[b_, "pct_median"], -0.34, 0.034) for b_ in ["bold_roi", "bold_vox"]])
plot_native("calccontrol", "neg", [-3.4, -1.9, -0.3, 0.01, None], "Native CALC-negative areas against CTRL")
# %% tags=claim:fig2c-no-negative-cbv-t2star
for m in ["neg", "neg3.1", "neg4"]:
    o, _ = NATIVE["calccontrol", m]
    print(m, o.loc[["T2Smap", "cbv"]].to_string(float_format=lambda x: f"{x:.4g}"), "\n")
_, k = NATIVE["calccontrol", "neg"]
print("subjects with a fall: T2*", int((k["T2Smap"] < 0).sum()), "of", len(k["T2Smap"]), "; CBV", int((k["cbv"] < 0).sum()),
      "of", len(k["cbv"]))
ok4 = [s for s in k["T2Smap"].index if S[s]["zcheck"]["calccontrol"][0] >= 0.35]
x = nat[(nat.roi == "calccontrol_neg") & (nat.par == "T2Smap") & nat["sub"].isin(ok4)].pivot(
    index="sub", columns="cond", values="median")
print(f"T2* in the {len(x)} subjects whose stored first-level map agrees with mine (r of 0.35 or more): "
      f"p = {stats.ttest_rel(x.calc, x.control).pvalue:.4g}")
fig, ax = plt.subplots(figsize=(5, 3))
strip(ax, {"T2* (39)": k["T2Smap"], "CBV (9)": k["cbv"]}, title="CALC-negative areas against CTRL, each subject")
ax.set_ylabel("change (%)")
fig.tight_layout()
plt.show()
# %% tags=claim:tables1-oef-falls-calc-positive
for m in ["storedpos", "pos"]:
    o, _ = NATIVE["calccontrol", m]
    print(f"{m}: t = {o.loc['oef', 't']:.2f}, p = {o.loc['oef', 'p']:.2g}, n = {o.loc['oef', 'n']:.0f}")
    for st in ["median", "mean"]:
        compare([("OEF, absolute", o.loc["oef", "abs_" + st], -0.013, 0.0013),
                 ("OEF, %", o.loc["oef", "pct_" + st], -3.2, 0.32)], f"  {st} over subjects")
_, k = NATIVE["calccontrol", "storedpos"]
fig, ax = plt.subplots(figsize=(6, 2.8))
ax.bar(range(len(k["oef"])), np.sort(k["oef"]), color=BLUE)
ax.axhspan(-3.52, -2.88, color=GREY, alpha=0.5, label="paper -3.2% and tolerance")
ax.axhline(k["oef"].median(), color=ORANGE, label="median here")
ax.set(xlabel="subjects, sorted", ylabel="OEF change (%)", title="OEF in CALC-positive areas against CTRL")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:figs2c-calc-rest-positive
show_native("calcrest", ["storedpos", "pos", "neg"])
for m in ["storedpos", "pos"]:
    o, _ = NATIVE["calcrest", m]
    for st in ["median", "mean"]:
        compare([("BOLD % (roi)", o.loc["bold_roi", "pct_" + st], 1.01, 0.101), ("CBF %", o.loc["cbf", "pct_" + st], 10.0, 1.0),
                 ("CMRO2 %", o.loc["cmro2", "pct_" + st], 6.4, 0.64)], f"\nmask {m}, {st} over subjects")
print("\nSize of the change against REST and against CTRL, median over subjects (larger: True)")
rows = []
for sub_, lab in [(P40, "CTRL, 40 subjects"), (P30, "CTRL, the same 30")]:
    for m in ["storedpos", "pos", "neg"]:
        a_, b_ = NATIVE["calcrest", m][0], native("calccontrol", m, sub_)[0]
        for p in ["bold_roi", "T2Smap", "cbf", "cmro2"]:
            x, y = a_.loc[p, "pct_median"], b_.loc[p, "pct_median"]
            rows.append([lab, m, p, x, y, (x < y if m == "neg" else x > y)])
L = pd.DataFrame(rows, columns=["against", "mask", "measure", "vs REST %", "vs CTRL %", "larger vs REST"])
print(L.round(2).to_string(index=False))
plot_native("calcrest", "storedpos", [10.1, 10.0, 6.4, None, 0.86], "Native CALC-positive areas against REST")
# %% tags=claim:figs2c-calc-rest-negative-none
show_native("calcrest", ["neg", "neg3.1", "neg4"])
print("\nTable S1: BOLD -0.38%, CBF -2.6%, CMRO2 -0.9% (n.s.)")
plot_native("calcrest", "neg", [-3.8, -2.6, -0.9, None, -0.32], "Native CALC-negative areas against REST")
# %% tags=claim:figs2g-mem-positive
show_native("memcontrol", ["storedpos", "pos"])
for m in ["storedpos", "pos"]:
    o, _ = NATIVE["memcontrol", m]
    for st in ["median", "mean"]:
        compare([("BOLD % (roi)", o.loc["bold_roi", "pct_" + st], 0.51, 0.051), ("CBF %", o.loc["cbf", "pct_" + st], 5.6, 0.56),
                 ("CMRO2 %", o.loc["cmro2", "pct_" + st], 5.1, 0.51)], f"\nmask {m}, {st} over subjects")
plot_native("memcontrol", "storedpos", [5.1, 5.6, 5.1, None, None], "Native MEM-positive areas against CTRL")
# %% tags=claim:figs2g-mem-negative-none
show_native("memcontrol", ["neg", "neg3.1", "neg4"])
for m in ["neg", "neg3.1", "neg4"]:
    o, _ = NATIVE["memcontrol", m]
    compare([(f"BOLD, {m}, {b_}, median", o.loc[b_, "pct_median"], -0.35, 0.035) for b_ in ["bold_roi", "bold_vox"]])
print("\nTable S1: CBF -1.7%, CMRO2 -1.1% (n.s.)")
plot_native("memcontrol", "neg", [-3.5, -1.7, -1.1, None, -0.43], "Native MEM-negative areas against CTRL")
# %% tags=claim:fig2d-cluster-counts
SIZES = {"1,000 voxels (Methods)": (8000, 8000), "code: 1,200 and 1,000 cubic mm": (1200, 1000)}
REG, rows = {}, []
for r in READ:
    for k in range(5):
        for sz, (a_, b_) in SIZES.items():
            for sg, mm in [(1, a_), (-1, b_)]:
                x = epp.regions(G, PL["CC", r, k].bsr, sg, mm)
                REG[r, k, sz, sg, "as found"] = x
                REG[r, k, sz, sg, "fused"] = epp.fuse(G, x)
            rows.append([r, k, sz, *[len(REG[r, k, sz, sg, f]) for f in ("as found", "fused") for sg in (1, -1)]])
t = pd.DataFrame(rows, columns=["baseline", "seed", "minimum size", "positive", "negative", "positive, fused", "negative, fused"])
print(t.to_string(index=False))
print("\nPaper: 8 positive and 9 negative after fusion; the code starts from 12 positive and 11 negative regions")
sz = "code: 1,200 and 1,000 cubic mm"
fig, ax = plt.subplots(2, 5, figsize=(11, 4.6))
for row, sg in zip(ax, (1, -1)):
    v = np.full(G.n, np.nan)
    for i, x in enumerate(REG["single", 0, sz, sg, "as found"]):
        v[x] = i % 20
    slices(row, v, "tab20", 0, 19)
fig.suptitle(f"Regions as found, code's sizes: {len(REG['single', 0, sz, 1, 'as found'])} positive (top), "
             f"{len(REG['single', 0, sz, -1, 'as found'])} negative (bottom)")
fig.tight_layout()
plt.show()
# %% tags=claim:fig2d-cmro2-in-clusters
claim = "fig2d-cmro2-in-clusters"


def cluster_test(regs, k):
    rng, rows = np.random.default_rng(seed(claim, 1000 * k)), []
    for x in regs:
        m, lo, hi = epp.boot_median(nmed(CC.s["full"][:, x], 1), rng)
        net = np.bincount(G.net[x], minlength=7)[1:]
        rows.append([NET[net.argmax() + 1], len(x), *G.xyz[x].mean(0).round(), np.nanmedian(CC.bold[x]), m, lo, hi,
                     "rise" if lo > 0 else "fall" if hi < 0 else ""])
    return pd.DataFrame(rows, columns=["network", "voxels", "x", "y", "z", "BOLD %", "CMRO2 %", "low", "high", "95% CI"])


CT, rows = {}, []
for (r, k, sz, sg, f), x in REG.items():
    CT[r, k, sz, sg, f] = d = cluster_test(x, k)
    if sg == 1:
        pos = (d["95% CI"] == "rise").sum(), len(d)
    else:
        rows.append([r, sz, f, k, "%d of %d" % pos, round(100 * pos[0] / max(pos[1], 1)), "%d of %d" % (
            (d["95% CI"] == "fall").sum(), len(d)), "%d of %d" % ((d["95% CI"] == "rise").sum(), len(d))])
print(pd.DataFrame(rows, columns=["baseline", "size", "regions", "seed", "positive clusters with a rise", "%",
                                  "negative with a fall", "negative with a rise"]).to_string(index=False))
main = ("single", 0, "code: 1,200 and 1,000 cubic mm")
fig, ax = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
for a_, sg in zip(ax, (1, -1)):
    d = CT[(*main, sg, "fused")]
    print(f"\n{'positive' if sg > 0 else 'negative'} clusters, fused, {main[0]} baseline, {main[2]}")
    print(d.round(2).to_string(index=False))
    i = np.arange(len(d))
    a_.errorbar(i, d["CMRO2 %"], [d["CMRO2 %"] - d.low, d.high - d["CMRO2 %"]], fmt="o", color=ORANGE, label="CMRO2, median and 95% CI")
    a_.plot(i, 10 * d["BOLD %"], "s", color=BLUE, mfc="none", label="10 x BOLD")
    a_.axhline(0, color="k", lw=0.7)
    a_.set_xticks(i, d.network, rotation=60)
    a_.set(title="positive clusters" if sg > 0 else "negative clusters", ylabel="change (%)")
ax[0].legend(fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:fig2d-auditory-clusters-opposed
# Auditory cortex: a box around Heschl's gyrus and the planum temporale in MNI space (a standard
# location, used only to name the clusters).
box = (np.abs(G.xyz[:, 0]) > 36) & (np.abs(G.xyz[:, 0]) < 68) & (G.xyz[:, 1] > -42) & (G.xyz[:, 1] < 4) & (
    G.xyz[:, 2] > -4) & (G.xyz[:, 2] < 22)
rows = []
for r in READ:
    for sz in SIZES:
        for k in range(5):
            regs, d = REG[r, k, sz, -1, "as found"], CT[r, k, sz, -1, "as found"]
            for x, q in zip(regs, d.itertuples(index=False)):
                if q.network == "SMN" and box[x].mean() > 0.3:
                    rows.append([r, sz, k, *q, round(100 * box[x].mean())])
t = pd.DataFrame(rows, columns=["baseline", "size", "seed", *d.columns, "% in auditory box"])
print(t.round(2).to_string(index=False))
q = (CT[(*main, -1, "as found")])
fig, ax = plt.subplots(1, 5, figsize=(11, 2.5))
v = np.full(G.n, np.nan)
for i, (x, e) in enumerate(zip(REG[(*main, -1, "as found")], q.itertuples(index=False))):
    if e.network == "SMN":
        v[x] = np.clip(CC.full[x], -10, 10)
im = slices(ax, v, "RdBu_r", -10, 10, zs=(0, 6, 12, 18, 50))
fig.colorbar(im, ax=ax, shrink=0.7, label="CMRO2 change (%)")
fig.suptitle("CMRO2 change inside the negative BOLD clusters of the somatomotor network (clipped at 10%)")
plt.show()
E
cat > main_c.py <<'E'
# %% tags=claim:figs1-glm-masks-confirm
claim = "figs1-glm-masks-confirm"


def second_level(con, subs):
    x = np.stack([S[s]["mni"]["beta", con] for s in subs if ("beta", con) in S[s]["mni"]]).astype(float)
    bad = ~np.isfinite(x)
    x[bad] = 0
    with np.errstate(all="ignore"):
        t = x.mean(0) / x.std(0, ddof=1) * np.sqrt(len(x))
    t[bad.any(0)] = 0
    return x, np.nan_to_num(t)


def glm_masks(con, subs, k=0, n_perm=1000):
    x, t = second_level(con, subs)
    n_ = len(x)
    thr = {"one-sided, Bonferroni": stats.t.isf(0.05 / G.n, n_ - 1), "two-sided, Bonferroni": stats.t.isf(0.025 / G.n, n_ - 1)}
    rng = np.random.default_rng(seed(claim, 1000 * k))
    sg = rng.choice([-1.0, 1.0], (n_perm, n_)).astype(np.float32)
    f, ss_, mx = x.astype(np.float32), (x ** 2).sum(0), []
    for i in range(0, n_perm, 100):
        m = sg[i:i + 100] @ f / n_
        with np.errstate(all="ignore"):
            mx.append(np.nanmax(np.where(ss_ > 0, m / np.sqrt((ss_ / n_ - m ** 2) / (n_ - 1)), 0), 1))
    thr["one-sided, permutation"] = np.quantile(np.concatenate(mx), 0.95)
    return t, thr, n_


rows, GLMN = [], {}
for con, c, subs in [("calccontrol", CC, P40), ("calcrest", CR, P30)]:
    for k in range(5):
        t, thr, n_ = glm_masks(con, subs, k)
        for name, h in thr.items():
            if k and "Bonf" in name:
                continue
            neg = np.where(t < -h, -1, np.where(t > h, 1, 0))
            GLMN[con, name, k] = neg
            e = canon(neg, c, -1)
            rows.append([con, n_, name, k, h, (neg > 0).sum(), e["voxels"], e["bold"], e["cbf"], e["cmro2"]])
t = pd.DataFrame(rows, columns=["contrast", "n", "FWE 0.05", "seed", "t limit", "positive", "negative", "BOLD %", "CBF %", "CMRO2 %"])
print("Medians in the negative mask of the second-level GLM:")
print(t.round(3).to_string(index=False))
for name in ["one-sided, Bonferroni", "two-sided, Bonferroni", "one-sided, permutation"]:
    a_, b_ = [t[(t.contrast == c_) & (t["FWE 0.05"] == name) & (t.seed == 0)].iloc[0] for c_ in ("calccontrol", "calcrest")]
    compare([("BOLD vs CTRL", a_["BOLD %"], -0.15, 0.015), ("BOLD vs REST", b_["BOLD %"], -0.16, 0.016),
             ("CBF vs REST", b_["CBF %"], -1.41, 0.141), ("CMRO2 vs REST", b_["CMRO2 %"], -0.59, 0.059),
             ("CBF vs CTRL, near zero", a_["CBF %"], 0, 1), ("CMRO2 vs CTRL, near zero", a_["CMRO2 %"], 0, 1)], "\n" + name)
print("Panel of Fig. S1, against CTRL: CBF -0.71%, CMRO2 -0.02%")
fig, ax = plt.subplots(2, 5, figsize=(11, 4.6))
for row, m, l in [(ax[0], GLMN["calccontrol", "one-sided, Bonferroni", 0], "GLM"), (ax[1], MASKS["CC", "single", 0], "PLS")]:
    slices(row, np.where(m == 0, np.nan, m), "RdBu_r", -1.5, 1.5)
fig.suptitle("Masks for CALC against CTRL: second-level GLM, FWE 0.05 (top), PLS (bottom); red positive, blue negative")
fig.tight_layout()
plt.show()
# %% tags=claim:figs2-pls-other-contrasts
claim = "figs2-pls-other-contrasts"
rows, BM = [], {}
for name, key, x in [("CALC-REST BOLD, single", ("CR", "single"), None), ("CALC-REST BOLD, voxelwise", ("CR", "voxelwise"), None),
                     ("MEM-CTRL BOLD, single", ("MC", "single"), None), ("MEM-CTRL BOLD, voxelwise", ("MC", "voxelwise"), None),
                     ("MEM-CTRL CBF", None, "cbf"), ("MEM-CTRL CMRO2, full", None, "cmro2"), ("MEM-CTRL T2*", None, "T2Smap")]:
    ps = []
    for k in range(5):
        P = PL[(*key, k)] if key else epp.PLS(A(("mem", x), P30) - A(("control", x), P30), np.random.default_rng(seed(claim, 1000 * k)))
        ps.append(P.p)
        BM[name] = P if k == 0 else BM[name]
    rows.append([name, *ps])
print(pd.DataFrame(rows, columns=["analysis", "p (claim's seed)", "+1000", "+2000", "+3000", "+4000"]).round(5).to_string(index=False))
fig, ax = plt.subplots(1, 7, figsize=(13, 2.3), sharey=True)
for a_, (n_, P) in zip(ax, BM.items()):
    a_.hist(P.sv / P.s0, bins=40, color=GREY)
    a_.axvline(1, color=ORANGE)
    a_.set_title(n_, fontsize=7)
    a_.set_xlabel("permuted / observed")
fig.tight_layout()
plt.show()
# %% tags=claim:figs5-semiquantitative-calc-negative
rows = []
for r in READ:
    for k in range(5):
        a_, b_ = MASKS["CC", r, k] == -1, MASKS["CR", r, k] == -1
        rows.append([r, k, a_.sum(), np.median(CC.semi[a_]), np.median(CC.full[a_]), b_.sum(), np.median(CR.semi[b_]), np.median(CR.full[b_])])
t = pd.DataFrame(rows, columns=["baseline", "seed", "voxels CTRL", "semi CTRL", "full CTRL", "voxels REST", "semi REST", "full REST"])
print(t.round(2).to_string(index=False))
g1, g2 = [GLMN[c_, "one-sided, Bonferroni", 0] == -1 for c_ in ("calccontrol", "calcrest")]
gf = [np.median(CC.full[g1]), np.median(CR.full[g2])] if g1.any() and g2.any() else [np.nan] * 2
print("full, in the GLM's negative masks (one-sided Bonferroni): CTRL", round(gf[0], 2), "REST", round(gf[1], 2))
for r in READ:
    v = t[(t.baseline == r) & (t.seed == 0)].iloc[0]
    for l, f in [("PLS mask", [v["full CTRL"], v["full REST"]]), ("GLM mask", gf)]:
        compare([("semi, CTRL", v["semi CTRL"], 1.7, 0.17), ("semi, REST", v["semi REST"], 0.7, 0.07),
                 ("full, CTRL", f[0], 0, 0.5), ("full, REST", f[1], -0.6, 0.06)], f"\n{r} baseline; full values in the {l}")
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for a_, c, m, l in [(ax[0], CC, MASKS["CC", "single", 0], "CTRL, 40"), (ax[1], CR, MASKS["CR", "single", 0], "REST, 30")]:
    for v, col, q in [(c.semi, PURPLE, "semi"), (c.full, ORANGE, "full")]:
        a_.hist(v[m == -1], bins=np.linspace(-30, 30, 61), histtype="step", color=col, label=q)
        a_.axvline(np.median(v[m == -1]), color=col)
    a_.axvline(0, color="k", lw=0.7)
    a_.set(title=f"CALC-negative PLS mask against {l} subjects", xlabel="CMRO2 change (%)")
ax[0].legend()
ax[0].set_ylabel("voxels")
fig.tight_layout()
plt.show()
# %% tags=claim:figs2h-conjunction-voxels
rows = []
EX = [("MEM BOLD", 0.32, 0.032), ("MEM CBF", 5.94, 0.594), ("MEM CMRO2", 3.54, 0.354), ("CALC BOLD", -0.29, 0.029),
      ("CALC CBF", -0.47, 0.047), ("CALC CMRO2", 1.68, 0.168)]
for r in READ:
    for who, c in [("30", CC30), ("40", CC)]:
        for o in ["semi", "full"]:
            for k in range(5):
                m = (MASKS["MC", r, k] == 1) & (MASKS["CC30" if who == "30" else "CC", r, k] == -1)
                v = [np.nanmedian(x[m]) for x in (MC.bold, MC.cbf, getattr(MC, o), c.bold, c.cbf, getattr(c, o))]
                rows.append([r, who, o, k, m.sum(), *v, sum(within(a_, e, t_) == "in" for a_, (_, e, t_) in zip(v, EX))])
t = pd.DataFrame(rows, columns=["baseline", "CALC subjects", "CMRO2", "seed", "voxels", *[e[0] for e in EX], "of 6 in tolerance"])
print(t.round(2).to_string(index=False))
print("paper:", [e[1] for e in EX])
m = (MASKS["MC", "single", 0] == 1) & (MASKS["CC30", "single", 0] == -1)
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
for a_, c, l, e in [(ax[0], MC, "MEM", (5.94, 3.54)), (ax[1], CC30, "CALC", (-0.47, 1.68))]:
    for v, col, q, p in [(c.cbf, BLUE, "CBF", e[0]), (c.semi, PURPLE, "CMRO2 (semi)", e[1])]:
        a_.hist(v[m], bins=np.linspace(-25, 30, 56), histtype="step", color=col, label=q)
        a_.axvline(np.median(v[m]), color=col)
        a_.axvline(p, color=col, ls=":")
    a_.set(title=f"{l} against CTRL, {m.sum()} voxels", xlabel="change (%); dotted: paper", ylabel="voxels")
ax[0].legend()
fig.tight_layout()
plt.show()
# %% tags=claim:figs2f-mem-positive-in-dmn
rows = []
for r in READ:
    for k in range(5):
        c_ = np.bincount(G.net[MASKS["MC", r, k] == 1], minlength=7)
        rows.append([r, k, c_.sum(), c_[0], *(100 * c_[1:] / c_[1:].sum())])
t = pd.DataFrame(rows, columns=["baseline", "seed", "voxels", "in no network", *epp.NETS])
print("MEM-positive voxels, % of those in a network:")
print(t.round(1).to_string(index=False))
base = 100 * np.bincount(G.net, minlength=7)[1:] / (G.net > 0).sum()
print("share of each network in the whole mask:", dict(zip(epp.NETS, base.round(1))))
dm = G.net == 6
print(f"median CALC BOLD change over the {dm.sum()} DMN voxels: {np.nanmedian(CC.bold[dm]):.3f}% (40), {np.nanmedian(CC30.bold[dm]):.3f}% (30)")
compare([("DMN share, single", t.DMN[0], 54, 5.4), ("DMN share, voxelwise", t.DMN[5], 54, 5.4)])
fig, ax = plt.subplots(figsize=(6, 2.8))
i = np.arange(6)
ax.bar(i - 0.2, t[epp.NETS].iloc[0], 0.4, color=ORANGE, label="MEM-positive voxels")
ax.bar(i + 0.2, base, 0.4, color=GREY, label="whole mask")
ax.errorbar(5.45, 54, 5.4, fmt="kD", mfc="none", label="paper, DMN")
ax.set_xticks(i, epp.NETS)
ax.set(ylabel="% of voxels", title="Where MEM-positive voxels lie")
ax.legend(fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:figs3a-cbf-peak-range
claim = "figs3a-cbf-peak-range"
MNIv = G.vol(np.arange(G.n) + 1).astype(int)


def peaks(bsr, mm, extent=100):
    """Peak voxel of every cluster of more than `extent` voxels in the BSR map (beyond 2)."""
    out = []
    for s in (1, -1):
        lab, n_ = ndimage.label(G.vol(s * bsr > 2) > 0)
        for i in range(1, n_ + 1):
            k = lab[G.mask] == i
            if k.sum() > extent:
                j = np.flatnonzero(k)[np.argmax(s * bsr[k])]
                sp = np.linalg.norm(G.xyz - G.xyz[j], axis=1) <= mm
                f = [nmed(CR.s[q][:, sp], 1) for q in ("cbf", "semi", "full")]
                out.append([s, k.sum(), *G.xyz[j], bsr[j], sp.sum(), *[np.median(x) for x in f]])
    d = pd.DataFrame(out, columns=["sign", "cluster", "x", "y", "z", "BSR", "sphere voxels", "CBF %", "CMRO2 % (semi)", "CMRO2 % (full)"])
    for o in ("semi", "full"):
        d["n " + o] = d["CBF %"] / d[f"CMRO2 % ({o})"]
    return d


rows = []
for k in range(5):
    P = epp.PLS(A(("calc", "cbf"), P30) - A(("rest", "cbf"), P30), np.random.default_rng(seed(claim, 1000 * k)))
    for mm in (5, 2.5):
        d = peaks(P.bsr, mm)
        if k == 0 and mm == 5:
            PK = d
            print(f"PLS of CBF, CALC against REST: p = {P.p:.4f}; clusters of more than 100 voxels, spheres of 5 mm radius")
            print(d.round(2).to_string(index=False))
        for rank in ("BSR", "CBF %"):
            p_, q_ = d[d.sign > 0].nlargest(9, rank), d[d.sign < 0].nsmallest(7, rank)
            rows.append([k, mm, rank, len(p_), len(q_), q_["CBF %"].min(), p_["CBF %"].max(), p_["n semi"].mean(), q_["n semi"].mean(),
                         p_["n semi"].median(), q_["n semi"].median(), p_["n full"].median(), q_["n full"].median()])
t = pd.DataFrame(rows, columns=["seed", "radius", "ranked by", "pos", "neg", "lowest CBF", "highest CBF", "n pos mean", "n neg mean",
                                "n pos median", "n neg median", "full: pos", "full: neg"])
print(t.round(2).to_string(index=False))
compare([("lowest, text", t["lowest CBF"][0], -9, 0.9), ("highest, text", t["highest CBF"][0], 27, 2.7),
         ("lowest, legend", t["lowest CBF"][0], -10.5, 1.05), ("highest, legend", t["highest CBF"][0], 29.5, 2.95)])
fig, ax = plt.subplots(figsize=(6, 3))
for s, col in [(1, ORANGE), (-1, BLUE)]:
    e = PK[PK.sign == s]
    ax.plot(e["CMRO2 % (semi)"], e["CBF %"], "o", color=col, label="positive peaks" if s > 0 else "negative peaks")
ax.axhline(-9, color=GREY, ls=":", label="paper's extremes")
ax.axhline(27, color=GREY, ls=":")
ax.plot([-12, 20], [-12, 20], "k--", lw=0.7, label="n = 1")
ax.set(xlabel="CMRO2 change (%)", ylabel="CBF change (%)", title="CBF peaks, CALC against REST")
ax.legend(fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:figs3b-negative-cbf-pattern-pet
# Peaks of Shulman et al. (1997), Talairach mm, as reprinted in Table 1 of Raichle et al. (2001),
# doi:10.1073/pnas.98.2.676. To MNI with the inverse of Lancaster's icbm_fsl transform.
PET = {"M 31/7": (-5, -49, 40), "L 40": (-53, -39, 42), "L 39/19": (-45, -67, 36), "R 40": (45, -57, 34), "L lat 8": (-27, 27, 40),
       "L 8/9": (-11, 41, 42), "R 8/9": (5, 49, 36), "L 9": (-15, 55, 26), "L 10": (-19, 57, 8), "M 10": (-1, 47, -4),
       "L 10/47": (-33, 45, -6), "M 32": (3, 31, -10), "L 20": (-49, -19, -18)}
LAN = np.array([[0.9464, 0.0034, -0.0026, -1.0680], [-0.0083, 0.9479, -0.0580, -1.0239], [0.0053, 0.0617, 0.9010, 3.1883], [0, 0, 0, 1]])
inv, rows = np.linalg.inv(LAN), []
for n_, p in PET.items():
    q = (inv @ [*p, 1])[:3]
    d = np.linalg.norm(G.xyz - q, axis=1)
    e = [n_, *q.round(), d.min()]
    for rad in (6, 10):
        k = d <= rad
        e += [k.sum(), np.median(CR.cbf[k]) if k.sum() >= 5 else np.nan]
    rows.append(e + [np.median(CR.bold[d <= 10]) if (d <= 10).sum() >= 5 else np.nan])
t = pd.DataFrame(rows, columns=["peak", "x", "y", "z", "mm to mask", "voxels 6 mm", "CBF % 6 mm", "voxels 10 mm", "CBF % 10 mm", "BOLD % 10 mm"])
print(t.round(2).to_string(index=False))
for rad in (6, 10):
    x = t[f"CBF % {rad} mm"].dropna()
    print(f"{rad} mm: below zero at {(x < 0).sum()} of {len(x)} peaks inside the mask; below -2% at {(x < -2).sum()}")
rng = np.random.default_rng(seed("figs3b-negative-cbf-pattern-pet"))
obs = t["CBF % 10 mm"].dropna()
null = []
for _ in range(2000):
    c_ = [np.median(CR.cbf[np.linalg.norm(G.xyz - G.xyz[i], axis=1) <= 10]) < 0 for i in rng.integers(0, G.n, len(obs))]
    null.append(sum(c_))
print(f"random places in the mask: {np.mean(null):.1f} of {len(obs)} below zero on average; share of 2,000 draws with at least "
      f"{(obs < 0).sum()}: {np.mean(np.array(null) >= (obs < 0).sum()):.4f}; voxels below zero in the whole mask {100 * np.mean(CR.cbf < 0):.0f}%")
fig, ax = plt.subplots(1, 5, figsize=(11, 2.6))
zs = (-4, 10, 30, 40, 46)
im = slices(ax, np.where(CR.cbf < -2, CR.cbf, np.nan), "Blues_r", -12, 0, zs=zs)
for a_, z_ in zip(ax, zs):
    for e in t.itertuples():
        if abs(e.z - z_) <= 5:
            a_.plot((e.x - G.affine[0, 3]) / 2, (e.y - G.affine[1, 3]) / 2, "o", color=ORANGE, ms=7, mfc="none", mew=2)
fig.colorbar(im, ax=ax, shrink=0.7, label="CBF change (%)")
fig.suptitle("CBF falls beyond -2%, CALC against REST; orange: PET decrease peaks within 5 mm of the slice")
plt.show()
# %% tags=claim:figs3b-cbf-decreases-more-localized
claim = "figs3b-cbf-decreases-more-localized"
rows = []
for k in range(5):
    P = epp.PLS(A(("calc", "cbf"), P30) - A(("rest", "cbf"), P30), np.random.default_rng(seed(claim, 1000 * k)))
    c_ = clusters(G, P.bsr, 2, 30) == -1
    KEEP = c_ if k == 0 else KEEP
    for r in READ:
        b_ = MASKS["CR", r, k] == -1
        rows.append([r, k, b_.sum(), c_.sum(), (b_ & dm).sum(), (c_ & dm).sum(), (b_ & c_).sum()])
t = pd.DataFrame(rows, columns=["BOLD baseline", "seed", "BOLD negative", "CBF negative", "BOLD, DMN", "CBF, DMN", "in both"])
print(t.to_string(index=False))
fig, ax = plt.subplots(2, 5, figsize=(11, 4.6))
for row, m in [(ax[0], MASKS["CR", "single", 0] == -1), (ax[1], KEEP)]:
    slices(row, np.where(m, 1.0, np.nan), "winter", 0, 2)
fig.suptitle("Falls during CALC against REST (BSR < -2, clusters of more than 30 voxels): BOLD (top), CBF (bottom)")
fig.tight_layout()
plt.show()
# %% tags=claim:figs3c-oef-homogeneity-pet
mad = lambda x: np.median(np.abs(x - np.median(x)))
r2, cb = [nmed(A(("rest", "R2prime") if p == "R2prime" else ("control", "cbv"), P30)) for p in ("R2prime", "cbv")]
keep = (r2 < np.median(r2) + 2.5 * mad(r2)) & (cb < np.median(cb) + 2.5 * mad(cb))
O = A(("rest", "oef"), P30)
o = nmed(O)
print(f"REST OEF, 30 subjects, {keep.sum()} of {G.n} voxels kept: mean {o[keep].mean():.3f}, s.d. over voxels {o[keep].std():.3f}, "
      f"median {np.median(o[keep]):.3f}")
ps = np.array([nmed(x[keep]) for x in O])
print(f"median per subject: mean {ps.mean():.3f}, s.d. {ps.std(ddof=1):.3f}, range {ps.min():.3f} to {ps.max():.3f}")
rows = []
for h, side in [(G.xyz[:, 0] < 0, "left"), (G.xyz[:, 0] > 0, "right")]:
    for i, n_ in enumerate(epp.NETS, 1):
        k = keep & h & (G.net == i)
        rows.append([side, n_, k.sum(), o[k].mean(), o[k].std(), 100 * (o[k].mean() / o[keep].mean() - 1)])
t = pd.DataFrame(rows, columns=["side", "network", "voxels", "OEF", "s.d.", "% from grey matter mean"])
print(t.round(3).to_string(index=False))
gl, ga = epp.outside("glasser")
GLA = G.sample(gl, ga, 0).round().astype(int)
v = pd.Series(o[keep]).groupby(GLA[keep]).agg(["mean", "size"]).drop(0, errors="ignore")
v = v[v["size"] >= 10]["mean"]
d = 100 * (v / o[keep].mean() - 1)
print(f"{len(v)} Glasser regions with 10 or more voxels: within 5% of the mean {100 * (d.abs() < 5).mean():.0f}%, within 10% "
      f"{100 * (d.abs() < 10).mean():.0f}%, within 20% {100 * (d.abs() < 20).mean():.0f}%; range {v.min():.3f} to {v.max():.3f}")
print("Hyder et al. (2016): grey matter 0.40 +- 0.07; regions and networks within 5% of the grey matter mean")
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
ax[0].hist(o[keep], bins=np.linspace(0.1, 0.8, 71), color=BLUE)
ax[0].axvspan(0.33, 0.47, color=GREY, alpha=0.3, label="PET, mean and s.d.")
ax[0].set(xlabel="REST OEF, median of 30 subjects", ylabel="voxels", title="OEF over grey matter voxels")
ax[0].legend()
ax[1].bar(range(12), t.OEF, color=[BLUE] * 6 + [GREEN] * 6)
ax[1].axhspan(0.40 * 0.95, 0.40 * 1.05, color=GREY, alpha=0.5, label="PET mean within 5%")
ax[1].set_xticks(range(12), [f"{a[0]} {b}" for a, b in zip(t.side, t.network)], rotation=60, fontsize=7)
ax[1].set(ylabel="OEF", title="By hemisphere and network")
ax[1].legend()
fig.tight_layout()
plt.show()
# %% tags=claim:figs3e-cbf-stable-6min
rows, course = [], {}
for who, subs in [("all subjects", P40), ("the 30", P30)]:
    for area in ["CALC-positive", "CALC-negative", "MEM-positive"]:
        for cond in ["control", "mem" if area.startswith("MEM") else "calc"]:
            x = [S[s]["asl"][cond][area] for s in subs if "asl" in S[s] and S[s]["asl"].get(cond) and area in S[s]["asl"][cond]]
            x = np.array(x)
            m = x.mean(0)
            course[who, area, cond] = m, x.std(0, ddof=1) / np.sqrt(len(x))
            a_, b_ = x[:, :19].mean(1), x[:, 19:].mean(1)
            rows.append([who, area, cond, len(x), m[:19].mean(), m[19:].mean(), 100 * (m[19:].mean() / m[:19].mean() - 1),
                         stats.ttest_rel(a_, b_).pvalue, 100 * stats.linregress(np.arange(38), m).slope * 37 / m.mean()])
t = pd.DataFrame(rows, columns=["subjects", "area", "condition", "n", "first half", "second half", "difference %", "p (paired)", "linear drift % over run"])
print(t.round(3).to_string(index=False))
rr = [S[s]["asl"][c_]["r"] for s in P40 if "asl" in S[s] for c_ in S[s]["asl"] if S[s]["asl"][c_]]
print(f"\nseries used: {len(rr)}; spatial r of the mean perfusion signal with the stored CBF map: median {np.median(rr):.2f}, range {min(rr):.2f} to {max(rr):.2f}")
fig, ax = plt.subplots(1, 3, figsize=(11, 3), sharey=True)
for a_, area in zip(ax, ["CALC-positive", "CALC-negative", "MEM-positive"]):
    for cond, col in [("control", GREY), ("mem" if area.startswith("MEM") else "calc", ORANGE)]:
        m, e = course["all subjects", area, cond]
        x = np.arange(38) * 9 / 60
        a_.plot(x, m, color=col, label=cond)
        a_.fill_between(x, m - e, m + e, color=col, alpha=0.25)
    a_.set(title=area, xlabel="time (min)", ylim=(0, None))
    a_.legend(fontsize=7)
ax[0].set_ylabel("CBF (ml/100g/min)")
fig.suptitle("Median CBF per control-label pair, mean and s.e.m. over subjects")
fig.tight_layout()
plt.show()
E
echo ok
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/nb; cat > main_d.py <<'E'
# %% tags=
def opposite(b, o):
    return np.sign(b) * np.sign(o) < 0


def shares(m, c, o="semi"):
    """% discordant among positive and among negative voxels (method H), by the sign of median BOLD."""
    x = opposite(c.bold, getattr(c, o))
    p, q = (m != 0) & (c.bold > 0), (m != 0) & (c.bold < 0)
    return 100 * x[p].mean(), 100 * x[q].mean(), int(p.sum()), int(q.sum())


DIS = opposite(CC.bold, CC.semi)
# %% tags=claim:fig3c-discordant-shares-calc
rows = []
for o in ["semi", "full"]:
    for r in READ:
        for k in range(5):
            m = MASKS["CC", r, k]
            a_, b_, p, q = shares(m, CC, o)
            rows.append([o, r, k, p, q, a_, b_, ((m != 0) & (np.sign(m) != np.sign(CC.bold))).sum()])
t = pd.DataFrame(rows, columns=["CMRO2", "baseline", "seed", "positive", "negative", "% discordant pos", "% discordant neg", "sign differs from mask"])
print(t.round(2).to_string(index=False))
for r in READ:
    v = t[(t.CMRO2 == "semi") & (t.baseline == r) & (t.seed == 0)].iloc[0]
    compare([("positive", v["% discordant pos"], 31, 3.1), ("negative", v["% discordant neg"], 66, 6.6)], f"\nsemi, {r} baseline")
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
m = MASKS["CC", "single", 0]
for a_, s in zip(ax, (1, -1)):
    v = CC.semi[m == s]
    a_.hist(v[opposite(CC.bold, CC.semi)[m == s]], bins=np.linspace(-30, 40, 71), color=PURPLE, label="discordant")
    a_.hist(v[~opposite(CC.bold, CC.semi)[m == s]], bins=np.linspace(-30, 40, 71), color=ORANGE if s > 0 else BLUE, label="concordant")
    a_.set(title=f"{'positive' if s > 0 else 'negative'} BOLD voxels ({(m == s).sum()})", xlabel="CMRO2 change, semi (%)", ylabel="voxels")
    a_.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:fig3c-discordant-share-dmn
rows = []
for r in READ:
    for k in range(5):
        q = (MASKS["CC", r, k] != 0) & (CC.bold < 0)
        a_, b_ = 100 * DIS[q].mean(), 100 * DIS[q & dm].mean()
        rows.append([r, k, q.sum(), (q & dm).sum(), a_, b_, 100 * (b_ / a_ - 1)])
t = pd.DataFrame(rows, columns=["baseline", "seed", "negative voxels", "in DMN", "% discordant, cortex", "% discordant, DMN", "difference %"])
print(t.round(2).to_string(index=False))
# %% tags=claim:fig3c-no-amplitude-preference
def quartiles(m, c, s, o="semi"):
    k = (m != 0) & (np.sign(c.bold) == s)
    x = np.abs(c.bold[k])
    b = np.searchsorted(np.quantile(x, [0.25, 0.5, 0.75]), x, side="right")
    n_ = np.bincount(b[opposite(c.bold, getattr(c, o))[k]], minlength=4)
    return n_, 100 * n_ / n_.sum()


rows = []
for r in READ:
    for k in range(5):
        for s in (1, -1):
            n_, p = quartiles(MASKS["CC", r, k], CC, s)
            rows.append([r, k, "positive" if s > 0 else "negative", *n_, *p, n_.max() / n_.min()])
t = pd.DataFrame(rows, columns=["baseline", "seed", "BOLD", "n Q1", "n Q2", "n Q3", "n Q4", "% Q1", "% Q2", "% Q3", "% Q4", "largest/smallest"])
print(t.round(2).to_string(index=False))
fig, ax = plt.subplots(figsize=(6, 3))
for i, (s, col) in enumerate([("positive", ORANGE), ("negative", BLUE)]):
    v = t[(t.baseline == "single") & (t.seed == 0) & (t.BOLD == s)].iloc[0]
    ax.bar(np.arange(4) + 0.4 * i - 0.2, [v[f"% Q{j}"] for j in range(1, 5)], 0.38, color=col, label=s + " BOLD")
ax.axhspan(22.5, 27.5, color=GREY, alpha=0.4, label="equal, within 10%")
ax.set_xticks(range(4), ["lowest", "2nd", "3rd", "highest"])
ax.set(xlabel="quartile of BOLD amplitude", ylabel="% of discordant voxels", title="Discordant voxels by BOLD amplitude")
ax.legend(fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:fig3c-no-spatial-preference
m = MASKS["CC", "single", 0]
rows = []
for h, side in [(G.xyz[:, 0] < 0, "left"), (G.xyz[:, 0] > 0, "right")]:
    for i in range(7):
        k = h & (G.net == i) & (m != 0)
        p, q = k & (CC.bold > 0), k & (CC.bold < 0)
        rows.append([side, NET[i], p.sum(), 100 * DIS[p].mean(), q.sum(), 100 * DIS[q].mean(), 100 * DIS[k].mean(), DIS[k].sum()])
t = pd.DataFrame(rows, columns=["side", "network", "positive", "% discordant", "negative", "% discordant ", "% of all", "discordant voxels"])
print(t.round(1).to_string(index=False))
print("fewest discordant voxels in a network and hemisphere, over baselines and seeds:", min(
    (DIS & (mm != 0) & (G.net == i) & h).sum() for (n_, r, k), mm in MASKS.items() if n_ == "CC" for i in range(1, 7)
    for h in (G.xyz[:, 0] < 0, G.xyz[:, 0] > 0)))
fig, ax = plt.subplots(2, 5, figsize=(11, 4.6))
for row, s in zip(ax, (1, -1)):
    v = np.where((m != 0) & (np.sign(CC.bold) == s), DIS.astype(float), np.nan)
    slices(row, v, plt.matplotlib.colors.ListedColormap([ORANGE if s > 0 else BLUE, PURPLE]), 0, 1)
fig.suptitle("Positive (top, orange) and negative (bottom, blue) BOLD voxels; discordant in purple")
fig.tight_layout()
plt.show()
# %% tags=claim:figs4-discordant-shares-other-contrasts
rows = []
for o in ["semi", "full"]:
    for r in READ:
        for k in range(5):
            a_, b_ = shares(MASKS["CR", r, k], CR, o), shares(MASKS["MC", r, k], MC, o)
            v = [a_[0], a_[1], b_[0], b_[1]]
            rows.append([o, r, k, *v, sum(within(x, e, 0.1 * e) == "in" for x, e in zip(v, (36, 52, 12, 54)))])
t = pd.DataFrame(rows, columns=["CMRO2", "baseline", "seed", "CALC-REST pos", "CALC-REST neg", "MEM pos", "MEM neg", "of 4 in tolerance"])
print("paper: 36, 52, 12, 54")
print(t.round(2).to_string(index=False))
fig, ax = plt.subplots(figsize=(6, 3))
i = np.arange(4)
ax.bar(i, t.iloc[0, 3:7].astype(float), color=[ORANGE, BLUE] * 2, label="here")
ax.errorbar(i + 0.15, [36, 52, 12, 54], [3.6, 5.2, 1.2, 5.4], fmt="kD", mfc="none", label="paper and tolerance")
ax.set_xticks(i, t.columns[3:7])
ax.set(ylabel="% discordant", title="Discordant shares in the other contrasts")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:abstract-forty-percent-discordant
rows = []
for r in READ:
    for k in range(5):
        n_ = {c_: shares(MASKS[c_, r, k], c) for c_, c in [("CC", CC), ("CR", CR), ("MC", MC)]}
        cnt = {c_: ((v[0] * v[2] + v[1] * v[3]) / 100, v[2] + v[3]) for c_, v in n_.items()}
        pool = {c_: 100 * a_ / b_ for c_, (a_, b_) in cnt.items()}
        rows.append([r, k, pool["CC"], 100 * (cnt["CC"][0] + cnt["MC"][0]) / (cnt["CC"][1] + cnt["MC"][1]), np.mean(list(pool.values())),
                     pool["CR"], pool["MC"]])
t = pd.DataFrame(rows, columns=["baseline", "seed", "(a) CALC-CTRL", "(b) CALC and MEM", "(c) mean of three", "CALC-REST alone", "MEM-CTRL alone"])
print(t.round(2).to_string(index=False))
compare([(c_, t[c_][0], 40, 4) for c_ in t.columns[2:5]], "\nsingle baseline, claim's seed")
# %% tags=claim:fig3d-concordant-n-ratios
def ratios(m, c, o="semi"):
    d, out = opposite(c.bold, getattr(c, o)), {}
    for s, l in [(1, "pos"), (-1, "neg")]:
        k = (m != 0) & (np.sign(c.bold) == s) & ~d
        out[l + " voxels"], out[l + " medians"] = np.median(c.cbf[k] / getattr(c, o)[k]), np.median(c.cbf[k]) / np.median(getattr(c, o)[k])
    return out


t = pd.DataFrame([dict(baseline=r, seed=k, **ratios(MASKS["CC", r, k], CC)) for r in READ for k in range(5)])
print(t.round(3).to_string(index=False))
for r in READ:
    v = t[(t.baseline == r) & (t.seed == 0)].iloc[0]
    for w_ in ["voxels", "medians"]:
        compare([("positive", v["pos " + w_], 2.0, 0.2), ("negative", v["neg " + w_], 1.6, 0.16)], f"\n{r} baseline, ratio by {w_}")
fig, ax = plt.subplots(figsize=(6, 3))
for s, col in [(1, ORANGE), (-1, BLUE)]:
    k = (MASKS["CC", "single", 0] != 0) & (np.sign(CC.bold) == s) & ~DIS
    v = CC.cbf[k] / CC.semi[k]
    ax.hist(v, bins=np.linspace(-4, 8, 97), histtype="step", color=col, label=f"{'positive' if s > 0 else 'negative'} BOLD")
    ax.axvline(np.median(v), color=col)
    print("outside the axes:", int(((v < -4) | (v > 8)).sum()), "of", len(v))
ax.axvline(1, color="k", lw=0.7, ls="--")
ax.set(xlabel="CBF change / CMRO2 change, per voxel", ylabel="voxels", title="n-ratio of concordant voxels")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:fig3d-discordant-small-cbf
def small_cbf(m, bold, cbf, d):
    out = {}
    for s, l in [(1, "pos"), (-1, "neg")]:
        k = (m != 0) & (np.sign(bold) == s)
        out.update({f"CBF {l} conc": s * np.median(cbf[k & ~d]), f"CBF {l} disc": s * np.median(cbf[k & d]),
                    f"BOLD {l} conc": np.median(bold[k & ~d]), f"BOLD {l} disc": np.median(bold[k & d])})
    return out


t = pd.DataFrame([dict(baseline=r, seed=k, **small_cbf(MASKS["CC", r, k], CC.bold, CC.cbf, DIS)) for r in READ for k in range(5)])
t["BOLD pos disc/conc"], t["BOLD neg disc/conc"] = t["BOLD pos disc"] / t["BOLD pos conc"], t["BOLD neg disc"] / t["BOLD neg conc"]
print("CBF change in the direction of BOLD (%), and BOLD change (%), medians over voxels:")
print(t.round(3).to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
for a_, v, l, b in [(ax[0], CC.cbf, "CBF change (%)", np.linspace(-30, 40, 71)), (ax[1], CC.bold, "BOLD change (%)", np.linspace(-1.2, 1.5, 82))]:
    for s in (1, -1):
        for d, ls in [(False, "-"), (True, "--")]:
            k = (MASKS["CC", "single", 0] != 0) & (np.sign(CC.bold) == s) & (DIS == d)
            a_.hist(v[k], bins=b, histtype="step", density=True, color=ORANGE if s > 0 else BLUE, ls=ls,
                    label=f"{'positive' if s > 0 else 'negative'}, {'discordant' if d else 'concordant'}")
    a_.set(xlabel=l, ylabel="density")
ax[0].legend(fontsize=7)
fig.suptitle("Concordant (solid) and discordant (dashed) voxels")
fig.tight_layout()
plt.show()
# %% tags=claim:fig3b-positive-voxels-above-unity
rows = []
for o in ["semi", "full"]:
    y = getattr(CC, o)
    for l, k in [("positive BOLD", CC.bold > 0), ("negative BOLD", CC.bold < 0), ("positive, in PLS mask", (MASKS["CC", "single", 0] != 0) & (CC.bold > 0)),
                 ("negative, in PLS mask", (MASKS["CC", "single", 0] != 0) & (CC.bold < 0))]:
        rows.append([o, l, k.sum(), 100 * (CC.cbf[k] > y[k]).mean(), np.median(CC.cbf[k] - y[k])])
print(pd.DataFrame(rows, columns=["CMRO2", "voxels", "n", "% above the line", "median CBF minus CMRO2 change"]).round(2).to_string(index=False))
fig, ax = plt.subplots(figsize=(5, 4.2))
j = np.random.default_rng(seed("fig3b-positive-voxels-above-unity")).permutation(G.n)[:15000]
q = ax.scatter(CC.semi[j], CC.cbf[j], c=CC.bold[j], s=1.5, cmap="RdBu_r", vmin=-0.6, vmax=0.6)
ax.plot([-30, 40], [-30, 40], "k--", lw=1)
ax.axhline(0, color=GREY, lw=0.5)
ax.axvline(0, color=GREY, lw=0.5)
ax.set(xlim=(-30, 40), ylim=(-30, 40), xlabel="CMRO2 change, semi (%)", ylabel="CBF change (%)", title="15,000 of the mask's voxels; dashed: slope 1")
fig.colorbar(q, label="BOLD change (%)")
print("drawn voxels outside the axes:", int(((np.abs(CC.semi[j] - 5) > 35) | (np.abs(CC.cbf[j] - 5) > 35)).sum()))
fig.tight_layout()
plt.show()
# %% tags=claim:figs8-control-masks
claim = "figs8-control-masks"
mad = lambda x: np.median(np.abs(x - np.median(x)))
r2, cb = nmed(A(("control", "R2prime"), P40)), nmed(A(("control", "cbv"), P40))
low = (r2 <= np.median(r2) + 2.5 * mad(r2)) & (cb <= np.median(cb) + 2.5 * mad(cb))
rows = []
for k in range(5):
    M8 = {}
    for l, t_, b_ in [("(b) CBF mask", ("calc", "cbf"), ("control", "cbf")), ("(c) CMRO2 mask, full", ("calc", "cmro2"), ("control", "cmro2")),
                      ("(c) CMRO2 mask, semi", ("semi", "calccontrol", "cmro2"), ("control", "cmro2"))]:
        M8[l] = clusters(G, epp.PLS(A(t_, P40) - A(b_, P40), np.random.default_rng(seed(claim, 1000 * k))).bsr, 2, 30)
    for r in READ:
        M8[f"(d) BOLD mask, low R2' and CBV, {r}"] = np.where(low, MASKS["CC", r, k], 0)
    for l, m in M8.items():
        a_, b_, p, q = shares(m, CC)
        rows.append([l, k, p, q, a_, b_, 9.9 <= a_ <= 31.9 and 61.2 <= b_ <= 85.8])
t = pd.DataFrame(rows, columns=["mask", "seed", "positive", "negative", "% discordant pos", "% discordant neg", "both in range"])
print(t.sort_values(["mask", "seed"]).round(1).to_string(index=False))
print(f"voxels left out for high R2' or CBV: {(~low).sum()} of {G.n}; paper: (b) 11 and 68, (c) 11 and 78, (d) 29 and 69")
v = t[t.seed == 0]
fig, ax = plt.subplots(figsize=(8, 3))
i = np.arange(len(v))
ax.bar(i - 0.2, v["% discordant pos"], 0.38, color=ORANGE, label="positive BOLD")
ax.bar(i + 0.2, v["% discordant neg"], 0.38, color=BLUE, label="negative BOLD")
ax.plot(i - 0.2, [11, 11, 11, 29, 29], "kD", mfc="none", label="paper")
ax.plot(i + 0.2, [68, 78, 78, 69, 69], "kD", mfc="none")
ax.axhspan(9.9, 31.9, color=ORANGE, alpha=0.12)
ax.axhspan(61.2, 85.8, color=BLUE, alpha=0.12)
ax.set_xticks(i, [x.replace(", ", ",\n") for x in v["mask"]], fontsize=6)
ax.set(ylabel="% discordant", title="Discordant shares in other masks (bands: accepted range)")
ax.legend(fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:figs7-davis-parameters
from scipy.optimize import curve_fit
f_, v_ = [], []
for s in P40:
    m = S[s]["mni"]
    k = (m["kept"] > 0.5) & (GLA > 0)
    d = pd.DataFrame(dict(r=GLA[k], f=m["control", "cbf"][k] / 0.75, v=m["control", "cbv"][k]))
    d = d[(d.f > 0) & (d.v > 0)].groupby("r").median()
    f_.append(d.f)
    v_.append(d.v)
F_, V_ = pd.concat(f_, axis=1).median(axis=1), pd.concat(v_, axis=1).median(axis=1)
fit = lambda x, y: curve_fit(lambda q, a: 0.8 * q ** a, x, y * 0.7, p0=0.3, bounds=(0, 0.8))[0][0]
alpha = {"1/0.75 (code)": fit(F_.values, V_.values), "1.25 (Methods)": fit(F_.values * 0.9375, V_.values)}
Mv = pd.Series({s: S[s]["M"] for s in P40})
print(f"{len(F_)} Glasser regions; alpha:", {k: round(float(v), 3) for k, v in alpha.items()})
print(f"M: mean {Mv.mean():.2f}%, s.d. {Mv.std():.2f}, range {Mv.min():.2f} to {Mv.max():.2f}")
for k, a_ in alpha.items():
    compare([("alpha", a_, 0.38, 0.038), ("M", Mv.mean(), 11.2, 1.0)], "CBF scaling " + k)
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
ax[0].plot(F_, 0.7 * V_, ".", color=BLUE, label="Glasser regions")
x = np.linspace(F_.min(), F_.max(), 50)
ax[0].plot(x, 0.8 * x ** alpha["1/0.75 (code)"], color=ORANGE, label="fit")
ax[0].plot(x, 0.8 * x ** 0.38, "k:", label="alpha 0.38")
ax[0].set(xlabel="CBF (ml/100g/min)", ylabel="venous CBV (%)", title="Venous CBV against CBF, CTRL")
ax[0].legend()
ax[1].hist(Mv, bins=15, color=BLUE)
ax[1].axvspan(10.2, 12.2, color=GREY, alpha=0.4, label="paper")
ax[1].set(xlabel="M (%)", ylabel="subjects", title="M per subject")
ax[1].legend()
fig.tight_layout()
plt.show()
# %% tags=claim:figs7-davis-discordant
base = A(("control", "cmro2"), P40)
DV = {a_: nmed(pct(A(("davis", a_), P40), base)) for a_ in epp.DAVIS_ALPHA}
near = min(epp.DAVIS_ALPHA, key=lambda a_: abs(a_ - alpha["1/0.75 (code)"]))
print(f"alpha fitted {alpha['1/0.75 (code)']:.3f}; maps are made for alpha {epp.DAVIS_ALPHA}; nearest {near}")
rows = []
for a_, y in DV.items():
    for r in READ:
        for k in range(5 if a_ == near else 1):
            m = MASKS["CC", r, k]
            x = opposite(CC.bold, y)
            p, q = (m != 0) & (CC.bold > 0), (m != 0) & (CC.bold < 0)
            rows.append([a_, r, k, 100 * x[p].mean(), 100 * x[q].mean(), np.median(y[p]), np.median(y[q])])
t = pd.DataFrame(rows, columns=["alpha", "baseline", "seed", "% discordant pos", "% discordant neg", "CMRO2 % pos", "CMRO2 % neg"])
print(t.round(2).to_string(index=False))
for r in READ:
    v = t[(t.alpha == near) & (t.baseline == r) & (t.seed == 0)].iloc[0]
    compare([("positive", v["% discordant pos"], 41, 4.1), ("negative", v["% discordant neg"], 65, 6.5)], f"\n{r} baseline, alpha {near}")
m = MASKS["CC", "single", 0] != 0
print(f"\nvoxels of the mask classified alike by Davis and Fick (semi): {100 * (opposite(CC.bold, DV[near]) == DIS)[m].mean():.1f}%; "
      f"r of the two CMRO2 changes: {np.corrcoef(DV[near][m], CC.semi[m])[0, 1]:.2f}")
fig, ax = plt.subplots(figsize=(4.6, 4))
ax.plot(CC.semi[m][::4], DV[near][m][::4], ".", ms=2, color=BLUE)
ax.plot([-30, 40], [-30, 40], "k--", lw=1)
ax.axhline(0, color=GREY, lw=0.5)
ax.axvline(0, color=GREY, lw=0.5)
ax.set(xlim=(-30, 40), ylim=(-30, 40), xlabel="CMRO2 change, Fick, semi (%)", ylabel="CMRO2 change, Davis (%)", title="Significant BOLD voxels (every fourth)")
fig.tight_layout()
plt.show()
# %% tags=
# Replication study: group maps in the voxels each subject's slab covers
RA = lambda key: np.stack([R[s]["maps"][key] for s in REPL]).astype(float)
rc0, rc1, rm0, rm1, rs1 = [RA(k) for k in [("control", "cbf"), ("calc", "cbf"), ("control", "cmro2"), ("calc", "cmro2"), ("semi", "cmro2")]]
rb0, rb1, rbp = RA(("boldmed", "control")), RA(("boldmed", "calc")), RA(("bold", "deposited"))
lev = np.array([np.median(x[x > 0]) for x in rb0])[:, None]
lowr = rb0 < 0.1 * lev
out_ = rc0 <= 0
print("voxels covered by the CBF slab: in all 10 subjects", f"{100 * (~out_).all(0).mean():.0f}%, in at least 5", f"{100 * ((~out_).sum(0) >= 5).mean():.0f}%")


class Rep:
    """Median changes of the replication subjects; `limit` drops a subject's voxel beyond +-limit %."""

    def __init__(self, limit=None):
        f, o = pct(rc1, rc0), pct(rs1, rm0)
        for x in (f, o):
            x[out_] = np.nan
            if limit:
                x[np.abs(x) > limit] = np.nan
        b = np.where(lowr, np.nan, rbp)
        self.bold, self.cbf, self.semi = [np.nan_to_num(nmed(x)) for x in (b, f, o)]
        self.full = np.nan_to_num(nmed(np.where(out_, np.nan, pct(rm1, rm0))))
        self.any = (~out_).sum(0) >= 1


RP, RP60 = Rep(), Rep(60)
RM = {}
for r, x in [("single", 100 * (rb1 - rb0) / lev), ("voxelwise", np.where(lowr, 0, rbp))]:
    for k in range(5):
        P = epp.PLS(x, np.random.default_rng(seed("figs6-replication-discordant", 1000 * k)))
        RM[r, k] = np.where(RP.any, clusters(G, P.bsr, 2, 30), 0)
        if k == 0:
            print(f"BOLD PLS, {r} baseline: p = {P.p:.4f}; positive {(RM[r, k] > 0).sum()}, negative {(RM[r, k] < 0).sum()} voxels")
# %% tags=claim:figs6-replication-discordant
rows = []
for l, c in [("none (main)", RP), ("60% (code)", RP60)]:
    for r in READ:
        for k in range(5):
            rows.append([l, r, k, *shares(RM[r, k], c)])
t = pd.DataFrame(rows, columns=["limit", "baseline", "seed", "% discordant pos", "% discordant neg", "positive", "negative"])
print(t.round(2).to_string(index=False))
for l in t.limit.unique():
    for r in READ:
        v = t[(t.limit == l) & (t.baseline == r) & (t.seed == 0)].iloc[0]
        compare([("positive", v["% discordant pos"], 40, 4), ("negative", v["% discordant neg"], 40, 4)], f"\nlimit {l}, {r} baseline")
rows = []
for i, s in enumerate(REPL):                # leave one subject out
    keep_ = [j for j in range(10) if j != i]
    b = nmed(np.where(lowr, np.nan, rbp)[keep_])
    o = nmed(np.where(out_, np.nan, pct(rs1, rm0))[keep_])
    m = RM["single", 0]
    x = opposite(b, o)
    rows.append([s, 100 * x[m > 0].mean(), 100 * x[m < 0].mean()])
print("\nmedians without one subject, same mask:")
print(pd.DataFrame(rows, columns=["left out", "% pos", "% neg"]).round(1).to_string(index=False))
fig, ax = plt.subplots(1, 2, figsize=(9, 3))
for a_, s in zip(ax, (1, -1)):
    k = RM["single", 0] == s
    d = opposite(RP.bold, RP.semi)
    a_.hist([RP.semi[k & ~d], RP.semi[k & d]], bins=np.linspace(-40, 50, 61), stacked=True, color=[ORANGE if s > 0 else BLUE, PURPLE], label=["concordant", "discordant"])
    a_.set(title=f"{'positive' if s > 0 else 'negative'} BOLD voxels", xlabel="CMRO2 change, semi (%)", ylabel="voxels")
    a_.legend()
fig.suptitle("Replication study, 10 subjects")
fig.tight_layout()
plt.show()
# %% tags=claim:figs6-replication-n-ratios
t = pd.DataFrame([dict(limit=l, baseline=r, seed=k, **ratios(RM[r, k], c)) for l, c in [("none", RP), ("60%", RP60)] for r in READ for k in range(5)])
print(t.round(3).to_string(index=False))
for r in READ:
    v = t[(t.limit == "none") & (t.baseline == r) & (t.seed == 0)].iloc[0]
    for w_ in ["voxels", "medians"]:
        compare([("positive", v["pos " + w_], 1.7, 0.17), ("negative", v["neg " + w_], 1.2, 0.12)], f"\n{r} baseline, ratio by {w_}")
fig, ax = plt.subplots(figsize=(6, 3))
for s, col in [(1, ORANGE), (-1, BLUE)]:
    k = (RM["single", 0] == s) & ~opposite(RP.bold, RP.semi)
    v = RP.cbf[k] / RP.semi[k]
    ax.hist(v, bins=np.linspace(-4, 8, 97), histtype="step", color=col, label=f"{'positive' if s > 0 else 'negative'} BOLD")
    ax.axvline(np.median(v), color=col)
    ax.axvline(1.7 if s > 0 else 1.2, color=col, ls=":")
    print("outside the axes:", int(((v < -4) | (v > 8)).sum()), "of", len(v))
ax.set(xlabel="CBF change / CMRO2 change, per voxel", ylabel="voxels", title="n-ratio of concordant voxels, replication (dotted: paper)")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:figs6-replication-small-cbf
t = pd.DataFrame([dict(limit=l, baseline=r, seed=k, **small_cbf(RM[r, k], c.bold, c.cbf, opposite(c.bold, c.semi)))
                  for l, c in [("none", RP), ("60%", RP60)] for r in READ for k in range(5)])
print(t.round(3).to_string(index=False))
fig, ax = plt.subplots(figsize=(6, 3))
for s in (1, -1):
    for d, ls in [(False, "-"), (True, "--")]:
        k = (RM["single", 0] == s) & (opposite(RP.bold, RP.semi) == d)
        ax.hist(RP.cbf[k], bins=np.linspace(-40, 50, 61), histtype="step", density=True, color=ORANGE if s > 0 else BLUE, ls=ls,
                label=f"{'positive' if s > 0 else 'negative'}, {'discordant' if d else 'concordant'}")
ax.set(xlabel="CBF change (%)", ylabel="density", title="Replication study: CBF change by voxel class")
ax.legend(fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:figs6-replication-pls
claim = "figs6-replication-pls"
s_ = np.array(np.meshgrid(*[[1, -1]] * 10)).reshape(10, -1).T
rows = []
for l, x in [("CBF", rc1 - rc0), ("CMRO2, full", rm1 - rm0)]:
    for np_ in (3000, 2000):
        rows.append([l, np_, *[epp.PLS(x, np.random.default_rng(seed(claim, 1000 * k)), np_, 100).p for k in range(5)]])
    g = x @ x.T
    q = np.einsum("ij,jk,ik->i", s_, g, s_)
    print(f"{l}: exact p over all {len(s_)} exchanges {np.mean(q >= g.sum() * (1 - 1e-9)):.4f}")
    if l == "CBF":
        keepq = q / g.sum()
print(pd.DataFrame(rows, columns=["measure", "permutations", "p (claim's seed)", "+1000", "+2000", "+3000", "+4000"]).round(4).to_string(index=False))
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.hist(np.sqrt(keepq), bins=50, color=BLUE, histtype="step", label="CBF")
ax.hist(np.sqrt(q / g.sum()), bins=50, color=ORANGE, histtype="step", label="CMRO2")
ax.axvline(1, color="k")
ax.set(xlabel="permuted singular value / observed", ylabel="exchanges", title="Replication study, all 1,024 exchanges")
ax.legend()
fig.tight_layout()
plt.show()
E
cat > main_e.py <<'E'
# %% tags=
def classes(r, k, calc="30", both=True):
    """Voxel classes of Fig. 4 and the responses of each: sign of BOLD per task, concordance per task."""
    a_, b_ = MASKS["MC", r, k], MASKS["CC30" if calc == "30" else "CC", r, k]
    conj = (a_ * b_ < 0) if both else (a_ == 1) & (b_ == -1)
    c = CC30 if calc == "30" else CC
    dm_, dc_ = opposite(MC.bold, MC.semi), opposite(c.bold, c.semi)
    conj = conj & (np.sign(MC.bold) != np.sign(c.bold))
    n_ = dm_.astype(int) + dc_.astype(int)
    cls = np.where(~conj, -1, n_)                       # 0 concordant only, 1 mixed, 2 discordant only
    up = MC.bold > 0                                    # task with the positive response
    pos = {q: np.where(up, getattr(MC, q), getattr(c, q)) for q in ("bold", "cbf", "semi")}
    neg = {q: np.where(up, getattr(c, q), getattr(MC, q)) for q in ("bold", "cbf", "semi")}
    dpos = np.where(up, dm_, dc_)
    return cls, pos, neg, dpos


CLS = ["concordant only", "mixed", "discordant only"]
CO = [GREEN, ORANGE, PURPLE]
F4 = {(r, k, c_, b_): classes(r, k, c_, b_) for r in READ for k in range(5) for c_ in ("30", "40") for b_ in (True, False)}
MAIN4 = ("single", 0, "30", True)
NAME4 = ["baseline", "seed", "CALC subjects", "both directions"]
# %% tags=claim:fig4a-voxel-classes
rows = []
for key, (cls, *_) in F4.items():
    n_ = np.bincount(cls[cls >= 0], minlength=3)
    p = 100 * n_ / n_.sum()
    rows.append([*key, *n_, *p, sum(within(x, e, 0.1 * e) == "in" for x, e in zip(p[[1, 0, 2]], (48, 35, 18)))])
t = pd.DataFrame(rows, columns=NAME4 + ["n conc", "n mixed", "n disc", "% conc", "% mixed", "% disc", "of 3 in tolerance"])
print("paper: 35% concordant only (1,410), 48% mixed (1,943), 18% discordant only (723)")
print(t.round(1).to_string(index=False))
v = t.iloc[0]
fig, ax = plt.subplots(figsize=(5, 3))
ax.bar(range(3), [v["% conc"], v["% mixed"], v["% disc"]], color=CO)
ax.errorbar(np.arange(3) + 0.1, [35, 48, 18], [3.5, 4.8, 1.8], fmt="kD", mfc="none", label="paper and tolerance")
ax.set_xticks(range(3), CLS)
ax.set(ylabel="% of conjunction voxels", title="Voxels with opposite BOLD signs in CALC and MEM")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:fig4b-voxel-class-location
rows = []
for key, (cls, *_) in F4.items():
    top, line = [], []
    for c_ in range(3):
        q = np.bincount(G.net[(cls == c_) & (G.net > 0)], minlength=7)[1:]
        top.append(epp.NETS[q.argmax()])
        if key == MAIN4:
            print(f"{CLS[c_]:16s}", dict(zip(epp.NETS, q)), "; % in DMN", round(100 * q[5] / q.sum()), ", in VAN", round(100 * q[3] / q.sum()))
    rows.append([*key, *top, (top[0] == "DMN") + (top[1] == "DMN") + (top[2] == "VAN")])
print("\nlargest network of each class:")
print(pd.DataFrame(rows, columns=NAME4 + CLS + ["of 3 as stated"]).to_string(index=False))
cls = F4[MAIN4][0]
fig, ax = plt.subplots(2, 5, figsize=(11, 4.6))
slices(ax, np.where(cls >= 0, cls, np.nan), plt.matplotlib.colors.ListedColormap(CO), -0.5, 2.5, zs=(-8, 2, 12, 20, 28, 34, 40, 46, 52, 60))
fig.suptitle("Concordant only (green), mixed (orange), discordant only (purple)")
fig.tight_layout()
plt.show()
# %% tags=claim:fig4b-concordant-only-canonical
def n_pair(cls, pos, neg, c_):
    k = cls == c_
    o = {}
    for l, x in [("pos", pos), ("neg", neg)]:
        f, m_ = x["cbf"][k], x["semi"][k]
        o.update({f"CBF {l}": np.median(f), f"CMRO2 {l}": np.median(m_), f"n {l}, voxels": np.median(f / m_), f"n {l}, medians": np.median(f) / np.median(m_)})
    return o


t = pd.DataFrame([dict(zip(NAME4, key), **n_pair(*v[:3], 0)) for key, v in F4.items()])
print(t.round(2).to_string(index=False))
v = t.iloc[0]
for w_ in ["voxels", "medians"]:
    compare([("positive", v["n pos, " + w_], 2, 0.5), ("negative", v["n neg, " + w_], 2, 0.5)], f"\nfirst reading, ratio by {w_}")


def bars(ax, c_):
    cls, pos, neg, _ = F4[MAIN4]
    k = cls == c_
    d = [10 * pos["bold"][k], pos["cbf"][k], pos["semi"][k], 10 * neg["bold"][k], neg["cbf"][k], neg["semi"][k]]
    b = ax.boxplot(d, showfliers=False, patch_artist=True, medianprops=dict(color="k"), widths=0.6)
    for x, col in zip(b["boxes"], [ORANGE] * 3 + [BLUE] * 3):
        x.set_facecolor(col)
        x.set_alpha(0.5)
    ax.axhline(0, color="k", lw=0.7)
    ax.set_xticks(range(1, 7), ["10 x BOLD", "CBF", "CMRO2"] * 2, rotation=45, fontsize=7)
    ax.set(title=f"{CLS[c_]} ({k.sum()} voxels)", ylabel="change (%)")


fig, ax = plt.subplots(1, 3, figsize=(11, 3.3), sharey=True)
for c_ in range(3):
    bars(ax[c_], c_)
fig.suptitle("Response of each class when BOLD rises (orange) and when it falls (blue); boxes: quartiles over voxels")
fig.tight_layout()
plt.show()
# %% tags=claim:fig4b-discordant-only-not-canonical
rows = []
for key, (cls, pos, neg, _) in F4.items():
    d, c_ = n_pair(cls, pos, neg, 2), n_pair(cls, pos, neg, 0)
    rows.append([*key, d["CBF pos"], c_["CBF pos"], -d["CBF neg"], -c_["CBF neg"], d["n pos, voxels"], d["n neg, voxels"], d["n pos, medians"], d["n neg, medians"]])
t = pd.DataFrame(rows, columns=NAME4 + ["CBF+ disc", "CBF+ conc", "CBF- disc", "CBF- conc", "n+ voxels", "n- voxels", "n+ medians", "n- medians"])
print("CBF change in the direction of BOLD (%), + when BOLD rises, - when it falls; n-ratios of discordant only voxels")
print(t.round(2).to_string(index=False))
fig, ax = plt.subplots(figsize=(5, 3))
bars(ax, 2)
fig.tight_layout()
plt.show()
# %% tags=claim:fig4b-mixed-voxels-cbf
from statsmodels.stats.multitest import fdrcorrection


def mixed(cls, pos, neg, sel=None):
    k = (cls == 1) if sel is None else (cls == 1) & sel
    v = [x[q][k] for x in (pos, neg) for q in ("bold", "cbf", "semi")]
    p = [stats.ttest_1samp(x, 0).pvalue for x in v]
    return [np.median(x) for x in v] + list(fdrcorrection(p)[1]), v


L6 = ["BOLD+", "CBF+", "CMRO2+", "BOLD-", "CBF-", "CMRO2-"]
rows = [[*key, *mixed(*v[:3])[0]] for key, v in F4.items()]
t = pd.DataFrame(rows, columns=NAME4 + L6 + ["p " + x for x in L6])
print("Mixed voxels: medians over voxels (%), and FDR-corrected p of one-sample t-tests over voxels")
print(t.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
cls, pos, neg, dp = F4[MAIN4]
k = cls == 1
print(f"\nfirst reading: mean CBF change when BOLD falls {neg['cbf'][k].mean():.2f}%, when it rises {pos['cbf'][k].mean():.2f}%; n-ratio when BOLD rises, "
      f"voxels {np.median(pos['cbf'][k] / pos['semi'][k]):.2f}, medians {np.median(pos['cbf'][k]) / np.median(pos['semi'][k]):.2f}")
fig, ax = plt.subplots(figsize=(6, 3))
for x, col, l in [(pos["cbf"][k], ORANGE, "BOLD rises"), (neg["cbf"][k], BLUE, "BOLD falls")]:
    ax.hist(x, bins=np.linspace(-30, 40, 71), histtype="step", color=col, label=l)
    ax.axvline(np.median(x), color=col)
ax.axvline(0, color="k", lw=0.7)
ax.set(xlabel="CBF change (%)", ylabel="voxels", title="CBF response of mixed voxels")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:fig4b-mixed-voxels-cmro2-rises
t2 = t[NAME4].copy()
t2["CMRO2 when BOLD rises"], t2["when it falls"] = t["CMRO2+"], t["CMRO2-"]
t2["falls / rises"] = t["CMRO2-"] / t["CMRO2+"]
t2["p rises"], t2["p falls"] = t["p CMRO2+"], t["p CMRO2-"]
print(t2.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("\nfirst reading, the two kinds of mixed voxels apart (medians, %):")
for l, s in [("discordant when BOLD falls", ~dp), ("discordant when BOLD rises", dp)]:
    e, v = mixed(cls, pos, neg, s)
    print(f"  {l}: {len(v[0])} voxels;", dict(zip(L6, np.round(e[:6], 2))))
fig, ax = plt.subplots(figsize=(6, 3))
for x, col, l in [(pos["semi"][k], ORANGE, "BOLD rises"), (neg["semi"][k], BLUE, "BOLD falls")]:
    ax.hist(x, bins=np.linspace(-30, 40, 71), histtype="step", color=col, label=l)
    ax.axvline(np.median(x), color=col)
ax.axvline(0, color="k", lw=0.7)
ax.set(xlabel="CMRO2 change, semi (%)", ylabel="voxels", title="CMRO2 response of mixed voxels")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:fig4c-baseline-oef-order
claim = "fig4c-baseline-oef-order"
oef0 = nmed(A(("control", "oef"), P30))
rows = []
for key, (cls, *_) in F4.items():
    v = [oef0[cls == c_] for c_ in range(3)]
    rng = np.random.default_rng(seed(claim, 1000 * key[1]))
    a_ = epp.perm_median(v[0], v[1], rng)
    b_ = epp.perm_median(v[2], v[1], rng)
    rows.append([*key, *[np.median(x) for x in v], a_[1], b_[1]])
t = pd.DataFrame(rows, columns=NAME4 + CLS + ["p conc-mixed", "p disc-mixed"])
print("Baseline OEF, median over voxels:")
print(t.round(4).to_string(index=False))
cls = F4[MAIN4][0]
fig, ax = plt.subplots(figsize=(6, 3))
for c_ in range(3):
    ax.hist(oef0[cls == c_], bins=np.linspace(0.2, 0.7, 51), density=True, histtype="step", color=CO[c_], label=CLS[c_])
    ax.axvline(np.median(oef0[cls == c_]), color=CO[c_])
ax.set(xlabel="CTRL OEF, median of 30 subjects", ylabel="density", title="Baseline OEF by voxel class")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=
def groups(r, k, how):
    """Index lists of concordant, discordant and uninvolved voxels (Fig. 5a)."""
    a_, b_ = MASKS["CC", r, k] != 0, MASKS["MC", r, k] != 0
    da, db = opposite(CC.bold, CC.semi), opposite(MC.bold, MC.semi)
    rest = np.flatnonzero(~a_ & ~b_)
    if how == "(a) joined lists":
        return (np.r_[np.flatnonzero(a_ & ~da), np.flatnonzero(b_ & ~db)], np.r_[np.flatnonzero(a_ & da), np.flatnonzero(b_ & db)], rest)
    d, c_ = (a_ & da) | (b_ & db), (a_ & ~da) | (b_ & ~db)
    if how == "(b) discordant first":
        return np.flatnonzero(c_ & ~d), np.flatnonzero(d), rest
    return np.flatnonzero(c_), np.flatnonzero(d & ~c_), rest


HOW = ["(a) joined lists", "(b) discordant first", "(c) concordant first"]
GR = {(r, k, h): groups(r, k, h) for r in READ for k in range(5) for h in HOW}
GN = ["concordant", "discordant", "uninvolved"]
B40 = {p: nmed(A(("control", p), P40)) for p in ("cmro2", "oef", "cbf", "cbv")}
# %% tags=claim:fig5a-task-involved-shares
rows = []
for (r, k, h), g in GR.items():
    n_ = np.array([len(x) for x in g])
    p = 100 * n_ / n_.sum()
    rows.append([r, k, h, *n_, *p[[1, 0, 2]], 100 * (1 - n_[2] / G.n), sum(within(x, e, 0.1 * e) == "in" for x, e in zip(p[[1, 0, 2]], (22, 32, 46)))])
t = pd.DataFrame(rows, columns=["baseline", "seed", "counting", "n conc", "n disc", "n none", "% disc", "% conc", "% none", "% of mask in any task", "of 3 in tolerance"])
print("paper: 22 discordant, 32 concordant, 46 none; 53% significant in any task")
print(t.round(1).to_string(index=False))
v = t.iloc[0]
fig, ax = plt.subplots(figsize=(5, 3))
ax.bar(range(3), [v["% disc"], v["% conc"], v["% none"]], color=[PURPLE, GREEN, GREY])
ax.errorbar(np.arange(3) + 0.1, [22, 32, 46], [2.2, 3.2, 4.6], fmt="kD", mfc="none", label="paper and tolerance")
ax.set_xticks(range(3), ["discordant", "concordant", "no task"])
ax.set(ylabel="% of grey matter voxels", title="CALC and MEM against CTRL")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:fig5a-baseline-correlations
rows = []
for (r, k, h), g in GR.items():
    for f in ("all", "code's limits"):
        for n_, x in zip(GN, g):
            if f != "all":
                x = x[(B40["cmro2"][x] <= 350) & (B40["oef"][x] <= 1)]
            q = [stats.pearsonr(B40["cmro2"][x], B40[p][x]) for p in ("cbf", "oef", "cbv")]
            rows.append([r, k, h, f, n_, len(x), *[v.statistic for v in q], max(v.pvalue for v in q)])
t = pd.DataFrame(rows, columns=["baseline", "seed", "counting", "voxels", "group", "n", "r CBF", "r OEF", "r CBV", "largest p"])
print("Pearson's r of CTRL CMRO2 with each parameter; bounds 0.288, 0.63, -0.09")
print(t[t.seed == 0].round(3).to_string(index=False))
t["ok CBF"], t["ok OEF"], t["ok CBV"] = t["r CBF"] > 0.288, t["r OEF"] > 0.63, t["r CBV"] < -0.09
print("\nall three groups pass, by reading and seed:")
print(t.groupby(["baseline", "counting", "voxels", "seed"])[["ok CBF", "ok OEF", "ok CBV"]].all().groupby(["baseline", "counting", "voxels"]).sum().to_string())
g = GR["single", 0, HOW[0]]
fig, ax = plt.subplots(1, 3, figsize=(11, 3.2), sharey=True)
for a_, p, u in zip(ax, ("cbf", "oef", "cbv"), ("ml/100g/min, as stored", "ratio", "%")):
    for x, col, n_ in zip(g, (GREEN, PURPLE, GREY), GN):
        x = x[::12]
        a_.plot(B40[p][x], B40["cmro2"][x], ".", ms=1.5, color=col, label=n_)
    a_.set(xlabel=f"CTRL {p.upper()} ({u})", ylim=(0, 350))
ax[0].set_ylabel("CTRL CMRO2 (umol/100g/min)")
ax[0].legend(markerscale=5, fontsize=7)
fig.suptitle("Baseline CMRO2 against its parameters, every twelfth voxel")
fig.tight_layout()
plt.show()
# %% tags=
def baseline_model(g, f, scale):
    x = g
    if f != "all":
        x = x[(B40["cmro2"][x] <= 350) & (B40["oef"][x] <= 1)]
    fc = 1 / 0.75 if scale == "1/0.75" else 1.25
    X = np.column_stack([B40["oef"][x], B40["cbf"][x] * fc, B40["cbv"][x]])
    return epp.regress(B40["cmro2"][x].astype(float) * fc * 0.75, X.astype(float), ["OEF", "CBF", "CBV"])


REG5 = {(r, k, h, f, sc, n_): baseline_model(g, f, sc) for (r, k, h), gg in GR.items() for f in ("all", "code's limits")
        for sc in ("1/0.75", "1.25") for n_, g in zip(GN[:2], gg)}


def reg_table(name, exp):
    rows = []
    for (r, k, h, f, sc, n_), q in REG5.items():
        if n_ == name:
            v = [q["r2"], q["b0"], q["b"]["OEF"], q["b"]["CBF"], q["b"]["CBV"]]
            rows.append([r, k, h, f, sc, q["df"][1], q["F"], *v, q["p_max"], sum(within(a_, e, t_) == "in" for a_, (e, t_) in zip(v, exp))])
    t = pd.DataFrame(rows, columns=["baseline", "seed", "counting", "voxels", "scaling", "residual df", "F", "R2", "intercept", "OEF", "CBF", "CBV", "largest p", "of 5 in tolerance"])
    print("paper:", [e[0] for e in exp])
    print(t[t.seed == 0].to_string(index=False, float_format=lambda x: f"{x:.4g}"))
    print("\nrange over the five seeds, first reading:")
    a_ = t[(t.baseline == "single") & (t.counting == HOW[0]) & (t.voxels == "all") & (t.scaling == "1/0.75")]
    print(a_[["R2", "intercept", "OEF", "CBF", "CBV", "of 5 in tolerance"]].agg(["min", "max"]).round(3).to_string())
    return t


def reg_plot(name, exp, title):
    q = [REG5[r, 0, h, "all", "1/0.75", name] for r in READ for h in HOW]
    fig, ax = plt.subplots(1, 5, figsize=(11, 2.6))
    for a_, l, (e, t_), v in zip(ax, ["R squared", "intercept", "OEF", "CBF", "CBV"], exp,
                                 [[x["r2"] for x in q], [x["b0"] for x in q], *[[x["b"][p] for x in q] for p in ("OEF", "CBF", "CBV")]]):
        a_.axhspan(e - t_, e + t_, color=GREY, alpha=0.4)
        a_.plot(range(6), v, "o", color=BLUE)
        a_.set(title=l, xticks=[])
    fig.suptitle(title + ": six readings of the voxels (dots), paper and tolerance (band)")
    fig.tight_layout()
    plt.show()
# %% tags=claim:fig5-baseline-regression-concordant
E1 = [(0.91, 0.091), (139.9, 13.99), (321.1, 32.11), (3.3, 0.33), (0.4, 0.05)]
t = reg_table("concordant", E1)
print("paper's residual degrees of freedom: 21,809")
reg_plot("concordant", E1, "Concordant voxels")
# %% tags=claim:fig5-baseline-regression-discordant
E2 = [(0.91, 0.091), (128.1, 12.81), (309.2, 30.92), (3.2, 0.32), (1.3, 0.13)]
t = reg_table("discordant", E2)
print("paper's residual degrees of freedom: 14,544")
reg_plot("discordant", E2, "Discordant voxels")
# %% tags=claim:fig5-baseline-oef-dominates
t = pd.DataFrame([[*key[:4], key[5], *[q["share"][p] for p in ("OEF", "CBF", "CBV")]] for key, q in REG5.items() if key[4] == "1/0.75"],
                 columns=["baseline", "seed", "counting", "voxels", "model", "OEF", "CBF", "CBV"])
t["bounds hold"] = (t.OEF > 61.2) & (t.CBF > 25.2) & (t.CBV > 0.9)
t["order holds"] = (t.OEF > t.CBF) & (t.CBF > t.CBV)
print("Share of the explained variance (%), bounds 61.2, 25.2 and 0.9:")
print(t[t.seed == 0].round(2).to_string(index=False))
print("\nover all readings and seeds: bounds hold in", int(t["bounds hold"].sum()), "of", len(t), "models; order in", int(t["order holds"].sum()))
v = t[(t.seed == 0) & (t.baseline == "single") & (t.counting == HOW[0]) & (t.voxels == "all")]
fig, ax = plt.subplots(figsize=(5, 3))
for i, (m_, col) in enumerate([("concordant", GREEN), ("discordant", PURPLE)]):
    ax.bar(np.arange(3) + 0.4 * i - 0.2, v[v.model == m_][["OEF", "CBF", "CBV"]].iloc[0], 0.38, color=col, label=m_)
ax.plot(range(3), [68, 28, 1], "k_", ms=40, label="paper's lower bound")
ax.set_xticks(range(3), ["OEF", "CBF", "CBV"])
ax.set(ylabel="% of explained variance", title="Baseline CMRO2 model")
ax.legend(fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:fig5-discordant-lower-baseline-cmro2
t = pd.DataFrame([[*key[:5], q["b0"], REG5[(*key[:5], "discordant")]["b0"]] for key, q in REG5.items() if key[5] == "concordant"],
                 columns=["baseline", "seed", "counting", "voxels", "scaling", "concordant", "discordant"])
t["difference %"] = 100 * (t.discordant / t.concordant - 1)
print("Intercepts, the mean CTRL CMRO2 of each group (umol/100g/min); paper 139.9 and 128.1, -8.4%")
print(t[t.seed == 0].round(2).to_string(index=False))
print("\nlower in discordant voxels in", int((t["difference %"] < 0).sum()), "of", len(t), "readings and seeds; range", t["difference %"].min().round(2), "to", t["difference %"].max().round(2))
ps = []
X = A(("control", "cmro2"), P40)
g = GR["single", 0, HOW[0]]
for x in X:
    ps.append(100 * (np.median(x[g[1]]) / np.median(x[g[0]]) - 1))
print(f"per subject, median over voxels: lower in {np.sum(np.array(ps) < 0)} of 40; median difference {np.median(ps):.2f}%")
fig, ax = plt.subplots(figsize=(6, 3))
for x, col, n_ in zip(g[:2], (GREEN, PURPLE), GN):
    ax.hist(B40["cmro2"][x], bins=np.linspace(0, 350, 71), density=True, histtype="step", color=col, label=n_)
    ax.axvline(B40["cmro2"][x].mean(), color=col)
ax.set(xlabel="CTRL CMRO2 (umol/100g/min)", ylabel="density", title="Baseline CMRO2 of the two groups (lines: means)")
ax.legend()
fig.tight_layout()
plt.show()
# %% tags=claim:fig5b-baseline-differences
X = {p: A(("control", p), P40) for p in ("cbf", "oef", "cbv")}
EX = [("cbf", -3.4, 0.34), ("oef", -5.7, 0.57), ("cbv", 2.1, 0.21)]
rows, keep5 = [], {}
for (r, k, h), g in GR.items():
    line = [r, k, h]
    for p, *_ in EX:
        a_, b_ = np.median(X[p][:, g[0]], 1), np.median(X[p][:, g[1]], 1)
        d = 100 * (b_ - a_) / a_
        line += [np.median(d), d.mean(), stats.ttest_rel(b_, a_).pvalue]
        keep5[r, k, h, p] = d
    rows.append(line)
t = pd.DataFrame(rows, columns=["baseline", "seed", "counting"] + [f"{p} {q}" for p in ("CBF", "OEF", "CBV") for q in ("median %", "mean %", "p")])
print(t.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
for h in HOW:
    for st in ("median", "mean"):
        v = t[(t.baseline == "single") & (t.seed == 0) & (t.counting == h)].iloc[0]
        compare([(p.upper(), v[f"{p.upper()} {st} %"], e, q) for p, e, q in EX], f"\nsingle baseline, {h}, {st} over subjects")
fig, ax = plt.subplots(figsize=(6, 3))
strip(ax, {p.upper(): keep5["single", 0, HOW[0], p] for p, *_ in EX}, title="Discordant relative to concordant voxels, each subject (diamond: paper)")
for i, (_, e, q) in enumerate(EX):
    ax.plot(i, e, "kD", mfc="none")
ax.set_ylabel("difference (%)")
fig.tight_layout()
plt.show()
# %% tags=claim:fig5c-external-qsm
claim = "fig5c-external-qsm"
Q = G.load("derivatives/sub-yv98_ses-4088+4137_QSM_L2000-vsmv3_2mm.nii.gz")


def external(v, ok_, claim):
    rows = []
    for (r, k, h), g in GR.items():
        a_, b_ = [v[x][ok_(v[x])] for x in g[:2]]
        d, p = epp.perm_median(b_, a_, np.random.default_rng(seed(claim, 1000 * k)))
        rows.append([r, k, h, len(a_), len(b_), np.median(a_), np.median(b_), d, p, np.median(v[g[2]][ok_(v[g[2]])])])
    return pd.DataFrame(rows, columns=["baseline", "seed", "counting", "n conc", "n disc", "concordant", "discordant", "difference", "p", "uninvolved"])


def ext_plot(v, ok_, bins, xlabel, title):
    fig, ax = plt.subplots(figsize=(6, 3))
    for x, col, n_ in zip(GR["single", 0, HOW[0]][:2], (GREEN, PURPLE), GN):
        q = v[x][ok_(v[x])]
        ax.hist(q, bins=bins, density=True, histtype="step", color=col, label=n_)
        ax.axvline(np.median(q), color=col)
        print(n_, "outside the axes:", int(((q < bins[0]) | (q > bins[-1])).sum()))
    ax.set(xlabel=xlabel, ylabel="density", title=title)
    ax.legend()
    fig.tight_layout()
    plt.show()


t = external(Q, lambda x: x != 0, claim)
print("Susceptibility (ppm as stored), medians over voxels without zeros:")
print(t.round(5).to_string(index=False))
ext_plot(Q, lambda x: x != 0, np.linspace(-0.04, 0.04, 81), "susceptibility", "External QSM map (lines: medians)")
# %% tags=claim:fig5c-external-venous-density
claim = "fig5c-external-venous-density"
va, vf = epp.outside("venat")
VD = G.sample(ndimage.gaussian_filter(va, 1.0), vf)
VN = G.sample(va, vf, 0)
t = external(VD, lambda x: x >= 0, claim)
print("Venous density (share of subjects with a vein), sampled at 2 mm after smoothing with 0.5 mm:")
print(t.round(5).to_string(index=False))
u = external(VN, lambda x: x >= 0, claim)
print("\nNearest 0.5 mm voxel, no smoothing:")
print(u[u.seed == 0].round(5).to_string(index=False))
ext_plot(VD, lambda x: x >= 0, np.linspace(0, 1, 61), "venous density", "VENAT vein atlas (lines: medians)")
# %% tags=
# Task changes of both contrasts, voxel lists joined (Fig. 5d): each voxel with its class in its own contrast
def task_lists(r, k, calc="40", filt="none"):
    c = CC if calc == "40" else CC30
    out = {"concordant": [], "discordant": []}
    for con, x, m in [("CALC", c, MASKS["CC", r, k]), ("MEM", MC, MASKS["MC", r, k])]:
        d = opposite(x.bold, x.semi)
        ok_ = (B40["cmro2"] <= 300) & (B40["oef"] <= 1) & (x.cbf != 0) & (x.semi != 0) & (x.oef != 0)
        for n_, q in [("concordant", ~d), ("discordant", d)]:
            j = np.flatnonzero((m != 0) & q & (ok_ if filt == "both" or (filt == "MEM only" and con == "MEM") else True))
            out[n_].append(np.column_stack([x.semi[j], x.cbf[j], x.oef[j]]))
    return {n_: np.concatenate(v).astype(float) for n_, v in out.items()}


TL = {(r, k, c_, f): task_lists(r, k, c_, f) for r in READ for k in range(5) for c_ in ("40", "30") for f in ("none", "both", "MEM only")}
NAMET = ["baseline", "seed", "CALC subjects", "filter"]


def corr_table(col, ec, ed):
    rows = []
    for key, v in TL.items():
        a_, b_ = [stats.pearsonr(v[n_][:, 0], v[n_][:, col]) for n_ in GN[:2]]
        rows.append([*key, len(v["concordant"]), len(v["discordant"]), a_.statistic, b_.statistic, max(a_.pvalue, b_.pvalue),
                     (within(a_.statistic, *ec) == "in") + (within(b_.statistic, *ed) == "in")])
    t = pd.DataFrame(rows, columns=NAMET + ["n conc", "n disc", "r concordant", "r discordant", "largest p", "of 2 in tolerance"])
    print("paper: concordant", ec[0], "discordant", ed[0])
    print(t[t.seed == 0].round(3).to_string(index=False))
    a_ = t[(t.baseline == "single") & (t["CALC subjects"] == "40") & (t["filter"] == "none")]
    print("range over the five seeds, first reading:", a_[["r concordant", "r discordant"]].agg(["min", "max"]).round(3).to_dict())


def corr_plot(col, l):
    fig, ax = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True, sharex=True)
    for a_, n_, c_ in zip(ax, GN, (GREEN, PURPLE)):
        v = TL["single", 0, "40", "none"][n_]
        a_.plot(v[::6, col], v[::6, 0], ".", ms=1.5, color=c_)
        a_.set(title=f"{n_}, r = {np.corrcoef(v[:, 0], v[:, col])[0, 1]:.2f}", xlabel=f"{l} change (%)", xlim=(-30, 40), ylim=(-30, 40))
        print(n_, "voxels outside the axes:", int(((np.abs(v[:, col] - 5) > 35) | (np.abs(v[:, 0] - 5) > 35)).sum()), "of", len(v))
    ax[0].set_ylabel("CMRO2 change, semi (%)")
    fig.suptitle("Every sixth voxel of both contrasts")
    fig.tight_layout()
    plt.show()
# %% tags=claim:fig5d-cmro2-cbf-correlation
corr_table(1, (0.87, 0.087), (0.48, 0.048))
corr_plot(1, "CBF")
# %% tags=claim:fig5d-cmro2-oef-correlation
corr_table(2, (-0.41, 0.041), (0.60, 0.06))
corr_plot(2, "OEF")
# %% tags=claim:fig5d-cmro2-cbv-correlation
v10 = pct(A(("calc", "cbv"), P10), A(("control", "cbv"), P10))
m10 = nmed(pct(A(("semi", "calccontrol", "cmro2"), P10), A(("control", "cmro2"), P10)))
own = nmed(v10)
reg = pd.DataFrame(v10.T).assign(r=GLA)
reg = reg[reg.r > 0].groupby("r").median().median(axis=1)
byreg = pd.Series(GLA).map(reg).values
rows = []
for l, v in [("own, voxelwise", own), ("average of 360 regions", byreg)]:
    for f in ("none", "both"):
        for r in READ:
            for k in range(5):
                m = (MASKS["CC", r, k] != 0) & np.isfinite(v) & np.isfinite(m10)
                if f == "both":
                    m &= (B40["cmro2"] <= 300) & (B40["oef"] <= 1) & (v != 0) & (m10 != 0)
                q = [stats.pearsonr(m10[m & x], v[m & x]) for x in (~DIS, DIS)]
                rows.append([l, f, r, k, (m & ~DIS).sum(), (m & DIS).sum(), q[0].statistic, q[1].statistic, q[1].pvalue])
t = pd.DataFrame(rows, columns=["CBV change", "filter", "baseline", "seed", "n conc", "n disc", "r concordant", "r discordant", "p discordant"])
print("paper: concordant -0.07, discordant -0.46")
print(t.round(3).to_string(index=False))
m = MASKS["CC", "single", 0] != 0
fig, ax = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)
for a_, x, n_, c_ in zip(ax, (~DIS, DIS), GN, (GREEN, PURPLE)):
    a_.plot(own[m & x][::4], m10[m & x][::4], ".", ms=2, color=c_)
    a_.set(title=n_, xlabel="CBV change (%)", xlim=(-40, 50), ylim=(-50, 60))
ax[0].set_ylabel("CMRO2 change, semi (%)")
fig.suptitle("10 subjects with two CBV scans, every fourth voxel")
fig.tight_layout()
plt.show()
# %% tags=
TR = {(*key, n_): epp.regress(v[n_][:, 0], v[n_][:, [2, 1]], ["OEF", "CBF"]) for key, v in TL.items() for n_ in GN[:2]}


def task_table(name, exp):
    rows = []
    for key, q in TR.items():
        if key[-1] == name:
            v = [q["r2"], q["share"]["CBF"], q["share"]["OEF"], q["b0"], q["b"]["OEF"], q["b"]["CBF"]]
            rows.append([*key[:-1], q["df"][1], q["F"], *v, sum(within(a_, e, t_) == "in" for a_, (e, t_) in zip(v, exp))])
    t = pd.DataFrame(rows, columns=NAMET + ["residual df", "F", "R2", "% CBF", "% OEF", "intercept", "b OEF", "b CBF", "of 6 in tolerance"])
    print("paper:", [e[0] for e in exp])
    print(t[t.seed == 0].to_string(index=False, float_format=lambda x: f"{x:.4g}"))
    a_ = t[(t.baseline == "single") & (t["CALC subjects"] == "40") & (t["filter"] == "none")]
    print("\nrange over the five seeds, first reading:")
    print(a_[["R2", "% CBF", "% OEF", "intercept", "b OEF", "b CBF", "of 6 in tolerance"]].agg(["min", "max"]).round(3).to_string())
    q = a_.iloc[0]
    fig, ax = plt.subplots(1, 6, figsize=(12, 2.5))
    for x, c_, (e, t_) in zip(ax, ["R2", "% CBF", "% OEF", "intercept", "b OEF", "b CBF"], exp):
        x.axhspan(e - t_, e + t_, color=GREY, alpha=0.4)
        w = t[t.seed == 0][c_]
        x.plot(np.linspace(-0.3, 0.3, len(w)), w, "o", color=BLUE, ms=4)
        x.set(title=c_, xticks=[], xlim=(-1, 1))
    fig.suptitle(f"{name} voxels: every reading (dots), paper and tolerance (band)")
    fig.tight_layout()
    plt.show()
# %% tags=claim:fig5-task-regression-concordant
task_table("concordant", [(0.86, 0.086), (87, 8.7), (16, 1.6), (2.6, 0.26), (0.83, 0.083), (0.86, 0.086)])
# %% tags=claim:fig5-task-regression-discordant
task_table("discordant", [(0.84, 0.084), (42, 4.2), (58, 5.8), (1.2, 0.12), (1.1, 0.11), (0.88, 0.088)])
print(f"\nnotebook time: {(time.time() - started) / 60:.1f} min")
E
cat > ../dev.py <<'E'
# runs nb source cells with cached loads; output per cell to out/<tag>.txt, figures to out/<tag>-n.png
import sys,os,pickle,io,contextlib,re,time,traceback
sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, epp
W=os.path.dirname(os.path.abspath(__file__))
L=lambda s: pickle.load(open(f'{W}/sub/{s}.pkl','rb'))
epp.load_all=lambda G,**k:{s:L(s) for s in epp.P40}
def lr(G,**k):
    d={s:L(s) for s in epp.REPL}
    for s in d: d[s].setdefault('cut',None)
    return d
epp.load_replications=lr; epp.load_controls=lambda **k:{s:L(s) for s in epp.CTRLSTUDY}
os.makedirs(f'{W}/out',exist_ok=True)
ns={};src=''.join(open(f'{W}/nb/{f}').read()+'\n' for f in sys.argv[1].split(','));only=sys.argv[2] if len(sys.argv)>2 else None
cells=re.split(r'^# %% tags=(.*)$',src,flags=re.M)[1:]
for i in range(0,len(cells),2):
    tag,code=cells[i].strip(),cells[i+1]
    if only and tag and not re.search(only,tag): continue
    nm=(tag or f'setup{i}').replace(':','_');b=io.StringIO();n=[0]
    def show(nm=nm,n=n):
        for f in plt.get_fignums(): plt.figure(f).savefig(f'{W}/out/{nm}-{n[0]}.png',dpi=70);n[0]+=1
        plt.close('all')
    plt.show=show;t=time.time()
    with contextlib.redirect_stdout(b):
        try: exec(compile(code,nm,'exec'),ns)
        except Exception: b.write('\n!!! '+traceback.format_exc()); err=True
        else: err=False
    open(f'{W}/out/{nm}.txt','w').write(b.getvalue()); print(nm,round(time.time()-t,1),'ERROR '+b.getvalue()[-500:] if err else '',flush=True)
E
cd ..; export OPENBLAS_NUM_THREADS=4; time v/bin/python dev.py main_a.py,main_b.py
```

```
setup0 4.5 
setup2 40.0 
sanity 0.4 
finding-replication-r2prime 3.7 
finding-replication-swapped-maps 4.5 
finding-p029-uncorrected-cmro2 0.3 
finding-truncated-files 37.6 
finding-first-level-maps 1.7 
finding-missing-files 0.2 
finding-identical-files 0.0 
claim_table1-gm-baseline-values 0.2 
claim_fig2a-pls-first-latent-variable 19.2 
setup24 0.0 
claim_fig2b-calc-positive-canonical 0.2 
claim_fig2b-calc-negative-near-zero 0.2 
setup30 0.1 ERROR 1/w/dev.py", line 26, in <module>
    try: exec(compile(code,nm,'exec'),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "setup30", line 30, in <module>
  File "setup30", line 15, in native
[... 107 more lines not kept]
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/epp-2025`). Target: paper doi:10.1038/s41593-025-02132-9 (Epp et al. 2025, "BOLD signal changes can oppose oxygen metabolism across the human cortex") on OPENNEURO:ds004873, snapshot 2.0.7. Follow `docs/protocol.md` (version `pilot-21`) exactly: Author steps 1 to 5, then `python tools/entry.py handover entries/<name>` (step 6). Claims are in `claims/epp-2025.yaml` (about 60 claims, `ready: true`).

**Explicit user constraints (keep applying):**
- Do not change a claim's statement, expected values or criterion. Take a method detail the claims file lacks from the paper, citing the passage (step 1.6); where the paper leaves it open run every reading, adopt the best-supported as a stated assumption (`assumed: true`) or block the claim, and record the question for the paper's authors (`methods_unavailable` finding). Ask a reader (`questions/epp-2025.yaml`) only when I believe the claims file misreads the paper.
- Do not read `docs/pilot-notes.md` or other attempts (only fouke-2025 files as format examples: `entries/fouke-2025/`, `claims/fouke-2025.yaml`, `attempts/fouke-2025-01.yaml`).
- Read the pinned snapshot anonymously (GraphQL POST to https://openneuro.org/crn/graphql, open each file at `urls[0]`), into memory. "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Read only what a claim needs. Record in the notebook header why the version was chosen.
- Do not verify my own work. "Do not commit or push: the workflow commits your changes."
- Lock/check/run with `python tools/entry.py lock|all entries/<name>` (`uv` installed). Draw the plots the protocol asks for and look at each one in the executed copy (save image to a temp file and open it) before finishing.
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53197649612". Date 2027-01-01.
- Prose: plain, no em dashes, never the word "rather", no bold except the "**Result: ...**" openers. YAML plain scalars must not contain ": ".
- Final message is a concise report: (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions to a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.
- Run every command in the foreground and wait; time on a subset before long commands.
- Time: run started 20:50 UTC, hard stop 01:50 UTC. **At 01:05 UTC stop analysing and finish**: record each untested claim as blocked (`too_large` where computation stopped it, with how far it got), write the record, run the entry's checks. Check `date -u` between steps (last checked 21:46 UTC, now roughly 21:55).
- System-level: use `$TMPDIR` (=/tmp/claude-1001) for temp files, not `/tmp` directly; treat info about the user as private, never sent to outside services (no contact details in User-Agent etc.); dangerouslyDisableSandbox only after evidence of a sandbox-caused failure; they/them for people with unstated pronouns; no commits.
- System message (repeated): a command of mine was slow: make slow commands finish sooner, still run every test and check as often, split slow commands into independent parts run at the same time in one tool call, make check scripts finish in about a minute unless longer is needed for reliability, do not overload the computer, damage the project or make results less reliable. Look before deleting something I did not create and ask first if it holds anything not mentioned. Also: keep the user updated when there is a finding or change of plan (short text before tool calls).

## 2. Key Technical Concepts
- Protocol rules: entry holds `entry.yaml`, `requirements.in`, notebook(s), helper, `README.md`; notebooks committed without outputs; each notebook < 60 min (aim < 10), < 12 GB memory, 4 CPUs/16 GB. Notebook order: header markdown (paper, dataset and version with reason, text the claims were written from, outside inputs, table of claims tested/blocked), data check cell tagged `sanity` with each check stated under it, `finding-<name>` cells (with plot for critical/major, or a comment why none), one section per tested claim (markdown quoting the claim; cell tagged `claim:<id>`; ends with markdown "**Result: ...**" where every number is printed above), then summary (table of all claims and outcomes, differences from the paper's analysis, what was found about dataset). Report dropped counts, effect sizes for every variant, break down by subject, range or count of points outside axes. No embedded numbers/arrays as results, no images from files.
- Seeds: `zlib.crc32(b"epp-2025/<claim id>")` (epp.seed(claim,k)), plus 1000/2000/3000/4000 for sensitivity, second generator +1; `seed_sensitive: true` if not all five agree; range of measured values over five in notes. If setting `OPENBLAS_CORETYPE="Haswell"` also set `OPENBLAS_L2_SIZE="2048"`. Limit linear algebra threads when many small fits.
- Required sentence in README and notebook summary when anything is partially/not reproduced: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
- Record `attempts/epp-2025-01.yaml`: `schema_version: 3`, `id: epp-2025-01`, `datasets` (archive openneuro, id ds004873, version 2.0.7, doi 10.18112/openneuro.ds004873.v2.0.7, relation primary), `paper`, `date`, `entry: epp-2025`, `provenance`, `inputs` (list of `what`, `source`), `outcomes` (claim, outcome, notebook, output `claim:<id>`, measured (one number per expected value in same order), notes, deviations, assumed, seed_sensitive, blocked_by), `findings` (kind, about, severity critical/major/minor, statement, notebook, output `finding-...`, versions/fixed_in). Finding kinds: metadata_error, data_missing, identifier_missing, format_error, metadata_insufficient (data); methods_unavailable, code_mismatch, paper_inconsistency (paper); selection_undocumented, other (need `about`). Critical/major data findings must have notebook+output. `assumed: true` needs a deviation stating the assumption and cannot be blocked. If `data could not settle`, at most `major`.
- entry.yaml: schema_version 1, name epp-2025, type reproduction, title, description, license Apache-2.0, notebooks (path, title, runtime_minutes), helpers [epp.py], related `openneuro:ds004873/2.0.7` uses_data and `doi:10.1038/s41593-025-02132-9` reproduces (python field added by lock). No `papers/author-notes` directory exists.
- Mean-centred PLS for one group/two conditions is rank one (mean paired difference, sign-swap permutation p, BSR = d/boot SE).
- Code conventions (repo NeuroenergeticsLab/two_modes_of_hemodynamics, commit 1b22c2cb03bab0d5cf70da6a45c4d720194dc523): CBF/0.75; semi R2' = R2'0 - BOLD%/3; PLS BOLD input single global baseline median; etc. (implemented).

## 3. Files and Code Sections
- **`entries/epp-2025/epp.py`** (created by me; only repo file so far besides nothing else). Contains: constants (P40, P30, P10, REPL, CTRLSTUDY, NETS = ["VIS","SMN","DAN","VAN","FPN","DMN"] so DMN is net 6, 0 = none; VOL4/VOL2, TE...), `listing/has/fetch/table/nii/first/qmri`, `stream4d` (now downloads the whole .gz into memory then streams decompression; raises EOFError on truncated gzip), `Grid`, `Warp`, `PLS`, `clusters`, `pct`, `nmed`, `oef_const`, `semi`, `glover/design/glm`, `events`, `contrasts_for`, `run_glm`, `stream_bold`, `put`, `bold_changes(Y, sub, med=None)`, `Realign`, `motion(name)` (6 params + FD from raw BOLD), `asl_course` (per-pair CBF medians in T2-space masks: 39 control then 39 label volumes, first of each M0, 38 pairs; translation fit to stored CBF), `participants`, `tissue`, `grey_matter` (segment threshold 0.7 for 16 subjects), `fit_mat`, `load_subject` (now with motion regressors, stored positive masks roi `<con>_storedpos`, own GLM `_pos`, `_neg`, stricter `_neg3.1`, `_neg4`, `asl`, `zmap`, `fd`, `n_vols`, `M["kept"]`, Davis maps for DAVIS_ALPHA=[0.30,0.34,0.38,0.42,0.46] as ("davis",alpha), fallback for p051 truncated MNI BOLD via T2-space medians/betas), `native_exclusion`, `native(..., signs, thr)`, `to_ants`, `load_replication(sub, grid)` (ANTs SyN to dataset MNI template; maps keys ("control"/"calc","cbf"/"cmro2"), ("semi","cmro2"), ("bold","deposited"), ("boldmed",c); `t1`, `cut`, `t1_r`), `task_blocks`, `LONG_CUTOFF=480`, `_aligned`, `load_control(sub)` (returns masks, course[(“3-min”|“3-min local”|“30-s”|“30-s local”, area)], blocks, n_vols, fd; pre=20, post=170 volumes), `load_all(G)`, `load_replications(G)`, `load_controls()` (4-process fork pools), `INPUTS`/`outside("glasser"|"venat")`, `regions(grid,bsr,sign,size_mm3)` (nilearn connected_regions), `fuse`, `boot_median`, `perm_median(a,b,rng)`, `regress(y,X,names)` (r2, F, df, b0, b, share LMG, p_max).
- **Scratch `$TMPDIR/w`**: venv `v/` (numpy scipy pandas nibabel nilearn requests h5py matplotlib statsmodels antspyx pingouin atlasreader...; scipy 1.15.3); `sub/` pickles: p0xx (final loader results, all 40), r07x (replication, all 10), dp0xx (control study, all 18); `sub1/` older p pickles; `runall.py`, `runr.py`, `runc.py`, `n1.py` (native tables), `g1.py`, `g2.py` (replication results), `c1.py` (control results), `zm.py`; paper code texts `*_*.txt`.
- **Notebook source being written in `$TMPDIR/w/nb/`** in percent format, code cells begin `# %% tags=<tag or empty>`, to be converted to ipynb by a builder (not written yet) with markdown cells (header, claim quotes, results, summary):
  - `main_a.py`: imports/loading (S, R, G), helpers (A, compare, within, bold_pct, bold_single, class Con → CC, CC30, MC, CR with .bold .cbf .full .semi .oef and .s per subject; PL/MASKS[(name, "single"|"voxelwise", k)] for name CC, CC30, MC, CR), `slices`, `sanity`, findings cells: `finding-replication-r2prime`, `finding-replication-swapped-maps`, `finding-p029-uncorrected-cmro2`, `finding-truncated-files`, `finding-first-level-maps`, `finding-missing-files`, `finding-identical-files`.
  - `main_b.py`: table1, fig2a, helpers canon/by_subject/strip, fig2b pos/neg, native() and show_native/plot_native, fig2c pos/neg/cbv-t2star, tables1-oef, figs2c pos/neg, figs2g pos/neg, fig2d counts/cmro2/auditory.
  - `main_c.py`: figs1, figs2-pls-other, figs5, figs2h, figs2f (defines `dm`), figs3a, figs3b pet, figs3b localized, figs3c (defines GLA Glasser labels per mask voxel), figs3e.
  None of these has been executed yet.

## 4. Errors and fixes
- p051 MNI BOLD stream error → file is truncated in the snapshot (ends about volume 140 to 160 of 400); fallback to T2-space BOLD. r076 `task-locmem_space-lowres` BOLD truncated after about 180 of 400 volumes → deposited percent-change map used. r079 raw T1w returns 404 at its pinned version → lowres T1w used.
- Voxelwise percent change exploded at near-zero baselines (PLS p=1) → voxels with baseline <10% of subject's median left out (NaN, 0 in PLS).
- DMN index is 6 not 7.
- ASL label order: not alternating; 39+39 with M0 first in each set.
- pCASL check threw KeyError for p020 (no ASL file): handled (None).
- GM segmentation too large at 0.5 → 0.7 (size ratio about 1).

## 5. Problem Solving: checks run and results
- Warp to MNI vs deposited maps r > 0.99999998 for all 40. Stored CMRO2/OEF follow the code formulas exactly (ratio 1.000) in all subjects; semi stored maps follow formula; my BOLD-based semi vs stored r 0.72 to 0.98 (p020 MEM 0.79/0.84 lowest-ish; BOLD version differs; stored used when present). p020 lacks stored semi CALC maps; p058 no T2 CTRL CMRO2 file.
- GM segmentation vs 23 stored maps: Dice 0.80 to 0.87, size ratio ~1 at 0.7. PASS.
- Motion estimator recovers a known motion (0.5,-0.8,1.2 mm; 0.01,-0.02,0.015 rad) to within 0.02 mm. PASS. Mean FD 0.13 to 0.34 mm.
- First-level stored z maps: only positive values for every subject; agreement with my GLM moderate (r within positives 0.3 to 0.65); p030, p033, p048, p064 stored maps do not match own BOLD (smoothed r 0.34, 0.11, 0.28, 0.14; median BOLD change in stored mask 0.26, 0.00, 0.08, 0.09%), nor clearly another subject's → rate at most `major`.
- HEAD check of 3,664 data files: only sub-r079 T1w missing (404), all other sizes match.
- Replication registration on r075 vs stored MNI-lowres maps: CBF r 0.91, CMRO2 0.88, BOLD change rank r 0.84. r070 semi CMRO2 uses another Hct factor (1.139; the code's `ID<70`/`ID>70` leaves 70 unset), cancels in CMRO2. r074 control OEF file wrong (holds r075 calc CBV) but stored CMRO2 fine.

**Preliminary results (dev runs):**
- Table 1 (subject-condition means): R2' 5.45, CBV 4.86, OEF 0.391, CBF 33.1/0.75 = 44.2, CMRO2 127.4 → reproduced.
- PLS: BOLD, CBF, CMRO2, T2* p = 0.0003; CBV (10) p = 0.052 (10 subjects cannot give p < 0.002) → fig2a partially reproduced; paper's CBV P<0.001 impossible with 10 subjects (paper finding).
- CALC-positive (single baseline, earlier 38/39 subjects): BOLD 0.385, CBF 6.27, CMRO2 2.96, n 2.12 (ratio of medians); negative: BOLD -0.266, CBF -1.17, CMRO2 0.20, semi 0.91. Discordant 26.3% pos, 58.6% neg (voxelwise 23.2/62.4); concordant n 1.67/1.75 pos, 1.34/1.50 neg. MC: BOLD 0.347, CBF 6.5, CMRO2 4.6, neg disc 40%, pos 8.5%; CR: disc 33.8/55.0, semi neg 0.66, full neg -1.79.
- Native (stored pos masks, n=39 as p067 lacks BOLD): CALC vs CTRL BOLD 0.72 (roi) CBF 7.64%/2.93 ml CMRO2 5.37%/6.75 OEF -0.012/-3.23% (p 8e-10), T2* +0.56; vs REST BOLD 1.04, CBF 10.1, CMRO2 6.40 (p<1e-5); MEM BOLD 0.525, CBF 6.0, CMRO2 5.32 (p<2e-4). Own GLM neg: CALC vs CTRL BOLD -0.415 roi/-0.370 vox, CBF -1.15% p .17, CMRO2 +0.79% p .74, OEF +1.48% p .019, T2* -0.41% p .0007, CBV -1.77% p .11; vs REST CBF -1.6% p .076, CMRO2 -0.15% p .41.
- Replication: CBF LV p 0.031 (0.029 to 0.035), CMRO2 p 0.076 (0.065 to 0.078) → reproduced; discordant 34.2% pos / 51.7% neg (no limit), 35.9/47.9 with 60% limit; n-ratio concordant voxelwise-ratio 1.56/1.31 (within tolerance), medians 1.76/1.44; CBF concordant/discordant 9.54/0.86 pos, -5.82/+3.43 neg (small CBF holds).
- Control study (18 subj; 17 with localizer): stable in all areas; amplitudes whole block 3-min masks 0.32/-0.38/0.32, local baseline 0.39/-0.42/0.31; 30-s masks 0.34 to 0.41/-0.34 to -0.38/0.16 to 0.24; paper 0.6/-0.46/0.34 → likely partially reproduced. dp007 to dp009 longblock only 830 volumes (2 blocks each) though events run to 1,980 s; dp021 no localizer. Assumptions: 480 s high-pass for long blocks, no GM mask/distortion correction/CSF-WM confounds.
- ASL series: spatial r with CBF map mostly 0.33 to 0.69 (p031 and p063 low, 0.1 to 0.2); p020 none, p049 calc not usable.

**Dataset/paper findings to record:**
1. CRITICAL: all 10 replication subjects' `calc/control_space-lowres_R2prime` files are identical to the CALC CBF file (R2' not deposited).
2. CRITICAL: r075 calc lowres cbv = r074 control lowres oef; r074 calc oef = r073 calc oef (check which is wrong; r073's likely).
3. p029 calc desc-orig_cmro2 identical to control (MNI and T1w).
4. p031 control and rest `acq-pd_asl` identical.
5. Truncated/unreadable: p051 MNI BOLD, r076 lowres BOLD; r079 raw T1w 404.
6. First-level maps without negative values; four do not match their subject.
7. Missing: p067 preprocessed BOLD and first-level map; p028 events; GM maps for 16; p029 T2_to_T1w matrix; MEM/REST MNI maps except p029; fMRIPrep confounds; Hct/O2sat for replication; semi maps p020; CTRL blocks unlisted in events; VENAT density map absent (figshare has it); pCASL for p020.
8. dp007 to dp009 long runs half length vs events; ASL volume order undocumented; paper says "random order" but all subjects share one block order.
9. Paper/code: p<0.001 impossible for n=10 CBV; CBF "upscaled by 25%" vs /0.75; code Hct for ID 70; text "T2'" vs code T2*; Fig 5 87%+16%; other inconsistencies noted in claims file (e.g. Fig S5 vs S1 values).

**Outside inputs for `inputs`:** Glasser 360 MNI atlas github.com/brainspaces/glasser360 commit f6ebdcbb9c593ade50882ec98a466177e17cb9f8; VENAT_DensityMap.nii.gz figshare 10.6084/m9.figshare.7205960.v4 (md5 bf9dc2bd8333211bd0bd5d268ca982b5); paper's code repo at commit above; Shulman 1997 coordinates via Raichle 2001 PNAS Table 1 (doi:10.1073/pnas.98.2.676); Hyder 2016 (doi:10.1177/0271678X15625349) GM OEF 0.40 ± 0.07, regional variation within 5% of the GM mean; Lancaster icbm_fsl transform (coefficients from memory). QSM map is in the dataset.

## 6. All user messages
- The opening request (task as in section 1: author role for epp-2025, all constraints and time limits, report format). No other user messages; the later "task tools", "hasn't heard from you" and "slow command" notices were system messages.

## 7. Pending Tasks
1. Write `main_d.py` with remaining claims: fig3c-discordant-shares-calc, -share-dmn, -no-amplitude-preference, -no-spatial-preference; figs4; abstract-forty-percent; fig3d-concordant-n-ratios, fig3d-discordant-small-cbf; fig3b; figs6 (pls, discordant, n-ratios, small-cbf, with 60% limit and 2,000 perm variants); figs7-davis-parameters (alpha fit `cbv*0.7=0.8*(cbf/0.75)^a` bounds (0,0.8) on 360 Glasser region medians across subjects using voxels with M["kept"]>0.5; M mean of S[s]["M"], expected 11.2) and figs7-davis-discordant (use ("davis",alpha) maps, nearest/interpolated alpha, against CTRL CMRO2); figs8 (PLS masks of CBF, CMRO2 full/semi, BOLD mask minus R2'/CBV > median+2.5 MAD); fig4a to fig4c (30 subjects, both directions, FDR over six one-sample t-tests, perm_median 2,000); fig5a shares (readings a, b, c), fig5a correlations, fig5 baseline regressions, oef-dominates, discordant-lower, fig5b, fig5c QSM (drop zeros) and VENAT (drop negatives), fig5d three correlations (outlier readings: CMRO2 base >300, OEF>1, zeros; CBV 10 subjects own or Glasser average), fig5 task regressions; final summary.
2. Second notebook for figs3d (control study; `load_controls`, about 4 min), including a finding cell on dp007 to dp009 lengths/dp021.
3. Dev-run: execute the cells with `epp.load_all`/`load_replications`/`load_controls` patched to read the pickles in `$TMPDIR/w/sub`, save figures and look at them, fix errors, then write Result markdowns with printed numbers.
4. Builder → `entries/epp-2025/*.ipynb` (cells with tags, no outputs, kernelspec python3), `entry.yaml`, `requirements.in` (antspyx, h5py, matplotlib, nibabel, nilearn, numpy, pandas, requests, scipy), `README.md` (claims/outcomes table, required sentence, checks made, file list), `attempts/epp-2025-01.yaml`, possibly `questions/epp-2025.yaml`.
5. `python tools/entry.py lock entries/epp-2025`, `... all entries/epp-2025`, inspect every plot in `executed/epp-2025/`, confirm conclusions match numbers, `... handover entries/epp-2025`; final report. Expected main notebook runtime about 15 min (load_all ~9.5 min, replication ~2 min, PLS/masks ~1 to 2 min).

## 8. Current Work
I had just written `$TMPDIR/w/nb/main_a.py`, `main_b.py` and `main_c.py` (code cells for loading, data check, findings, and claims from table1 through figs3e) and appended the loading/outside-input/regions/statistics helpers to `epp.py`. Both outside inputs were tested (Glasser labels cover 80% of mask voxels; VENAT samples 0 to 1, QSM fine). No notebook cell has been executed yet.

## 9. Optional Next Step
Continue the notebook: "Now I'm writing the main notebook." Write `main_d.py` with the remaining claims (fig3, figs4, abstract, figs6, figs7, figs8, fig4, fig5), then a small dev runner that executes the cells against the cached pickles and saves the figures, in parallel parts where possible, checking `date -u`.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628.jsonl

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The first half runs apart from two bugs. I'll look at those now.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; python3 - <<'E'
import re
s=open('nb/main_b.py').read().split('# %% tags=')
for i,c in enumerate(s): print(i,c.split('\n')[0],len(c))
E
awk '/^def native/,0' nb/main_b.py | head -150; E=~/work/encore-registry/encore-registry/entries/epp-2025/epp.py; sed -n 1140,1215p $E; grep -n "^def \|^class " $E; grep -n "^dm\b\|^GLA\|^MASKS\|^PL\b" nb/*.py
```

```
Fri Jan  1 21:57:54 UTC 2027
0  0
1 claim:table1-gm-baseline-values 1625
2 claim:fig2a-pls-first-latent-variable 1792
3  882
4 claim:fig2b-calc-positive-canonical 1410
5 claim:fig2b-calc-negative-near-zero 1419
6  2472
7 claim:fig2c-native-calc-positive 943
8 claim:fig2c-native-calc-negative-none 479
9 claim:fig2c-no-negative-cbv-t2star 989
10 claim:tables1-oef-falls-calc-positive 858
11 claim:figs2c-calc-rest-positive 1180
12 claim:figs2c-calc-rest-negative-none 259
13 claim:figs2g-mem-positive 519
14 claim:figs2g-mem-negative-none 432
15 claim:fig2d-cluster-counts 1324
16 claim:fig2d-cmro2-in-clusters 2029
17 claim:fig2d-auditory-clusters-opposed 1331
def native(con, mask, subs=P40, pars=PARS, scale=1 / 0.75):
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/out; for f in sanity finding* claim_table1* claim_fig2a* claim_fig2b*; do case $f in *.txt) echo "=== $f"; cut -c1-220 $f | head -70;; esac; done
```

```
=== finding-first-level-maps.txt
Stored first-level z maps (T2 space): number 99 ; lowest value in any of them: 0.0 (no negative values, so no CALC-negative or MEM-negative areas)

Against my GLM on the same preprocessed BOLD (r over voxels with stored z > 0, Dice at z > 2.5):
                r  dice  stored_n    own_n
contrast                                  
calccontrol  0.38  0.41   13973.0  18175.0
calcrest     0.51  0.55   21835.5  25057.0
memcontrol   0.37  0.30    5212.5  11377.5

Smoothed positive part, r of each stored CALC map with my map of the same subject: median 0.65; below 0.35 in {'p030': 0.34, 'p033': 0.11, 'p048': 0.28, 'p064': 0.14}
Median BOLD change inside each stored CALC-positive mask, %: in these subjects {'p030': 0.26, 'p033': 0.0, 'p048': 0.08, 'p064': 0.09} ; in the others 0.22 to 1.22
=== finding-identical-files.txt
Identical images whose names say different conditions or subjects:
   ['sub-r079_task-calc_space-lowres_R2prime', 'sub-r079_task-calc_space-lowres_cbf', 'sub-r079_task-control_space-lowres_R2prime']
   ['sub-r078_task-calc_space-lowres_R2prime', 'sub-r078_task-calc_space-lowres_cbf', 'sub-r078_task-control_space-lowres_R2prime']
   ['sub-r077_task-calc_space-lowres_R2prime', 'sub-r077_task-calc_space-lowres_cbf', 'sub-r077_task-control_space-lowres_R2prime']
   ['sub-r076_task-calc_space-lowres_R2prime', 'sub-r076_task-calc_space-lowres_cbf', 'sub-r076_task-control_space-lowres_R2prime']
   ['sub-r075_task-calc_space-lowres_R2prime', 'sub-r075_task-calc_space-lowres_cbf', 'sub-r075_task-control_space-lowres_R2prime']
   ['sub-r075_task-calc_space-lowres_cbv', 'sub-r074_task-control_space-lowres_oef']
[... 198 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; E=~/work/encore-registry/encore-registry/entries/epp-2025/epp.py; grep -n "TB\b\|^nat\|'mem'\|\"mem\"" nb/*.py $E | head -30; grep -n "^    def vol\|^    def load\|^    def sample" -A12 $E | head -60; sed -n 270,284p nb/main_c.py
cat > t1.py <<'X'
import sys; sys.path.insert(0,'entries/epp-2025')
import pickle,epp,numpy as np
d=pickle.load(open('/tmp/claude-1001/w/sub/p019.pkl','rb')); n=d['native'] if 'native' in d else None
print(d.keys()); print(n if n is None else (n.head(12), n.cond.unique(), n.roi.unique()) if hasattr(n,'cond') else str(n)[:800])
X
v/bin/python t1.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n '/^# %% tags=claim:fig2c-native-calc-positive/q;/^def native/q;/fig2b-calc-negative/,$p' nb/main_b.py | tail -25; sed -n '/tags=claim:fig2d-cluster-counts/,$p' nb/main_b.py
```

```
nb/main_a.py:51:TB = {"calccontrol": ("calc", "control"), "memcontrol": ("mem", "control"),
nb/main_a.py:57:    t, b = TB[con]
nb/main_a.py:72:    t, b = TB[con]
nb/main_a.py:81:        t, b = TB[con]
nb/main_b.py:2:nat = pd.DataFrame([x for s in P40 for x in S[s]["native"]])
nb/main_b.py:142:    t, b = TB[con]
nb/main_b.py:166:          for c in TB for m in ["storedpos", "pos", "neg", "neg3.1", "neg4"]}
nb/main_c.py:64:        P = PL[(*key, k)] if key else epp.PLS(A(("mem", x), P30) - A(("control", x), P30), np.random.default_rng(seed(claim, 1000 * k)))
nb/main_c.py:303:        for cond in ["control", "mem" if area.startswith("MEM") else "calc"]:
nb/main_c.py:317:    for cond, col in [("control", GREY), ("mem" if area.startswith("MEM") else "calc", ORANGE)]:
entries/epp-2025/epp.py:433:    if "mem" in names:
entries/epp-2025/epp.py:476:    for task, base in [("calc", "control"), ("mem", "control"), ("calc", "rest")]:
entries/epp-2025/epp.py:700:    conds = ["rest", "control", "mem", "calc"] if sub in P30 else ["control", "calc"]
entries/epp-2025/epp.py:764:    for c, d in [("calc", "-corrected"), ("mem", "")]:
entries/epp-2025/epp.py:826:        if "mem" in conds:
entries/epp-2025/epp.py:827:            mk["MEM-positive"] = good("mem") & (Zs["memcontrol"] > 2.5)
entries/epp-2025/epp.py:903:            ("mem", "control") if con == "memcontrol" else ("calc", "rest"))
entries/epp-2025/epp.py:1044:              if c in ("calc", "mem")}
entries/epp-2025/epp.py:1061:                    "MEM-positive": z["mem"] > 2.5}
entries/epp-2025/epp.py:1076:            for o, d in long_ev["calc" if n.startswith("CALC") else "mem"]:
[... 55 more lines not kept]
```

```
amplitude_pct=-100 * canon(MASKS["CC", r, k], CC, -1)["bold"]
                       / canon(MASKS["CC", r, k], CC, 1)["bold"]) for r in READ for k in range(5)])
print(t.drop(columns=["n_medians", "n_voxels"]).round(3).to_string(index=False))
for r in READ:
    v = t[(t.baseline == r) & (t.seed == 0)].iloc[0]
    compare([("BOLD", v.bold, -0.26, 0.026), ("negative over positive, %", v.amplitude_pct, 70, 7),
             ("CBF near zero", v.cbf, 0, 1), ("CMRO2 near zero", v.cmro2, 0, 1)], f"\n{r} baseline")
print("Fig. S1a prints -0.83% for CBF and +0.43% for CMRO2 in this mask")
d = by_subject(MASKS["CC", "single", 0], CC, -1)
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2))
k = MASKS["CC", "single", 0] == -1
for c_, v, col in [("CBF", CC.cbf[k], BLUE), ("CMRO2", CC.full[k], ORANGE)]:
    ax[0].hist(v, bins=np.linspace(-30, 40, 71), histtype="step", color=col, label=c_)
    ax[0].axvline(np.median(v), color=col)
ax[0].axvspan(-1, 1, color=GREY, alpha=0.3, label="near zero")
ax[0].set(xlabel="median change over subjects (%)", ylabel="voxels", title="CALC-negative mask")
ax[0].legend()
strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Median in the mask, each subject (%)")
ax[1].set_ylim(-50, 60)
fig.tight_layout()
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'X'
import os
E=os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025/epp.py')
s=open(E).read()
a='    a = np.asarray(r.dataobj)\n    return [np.flatnonzero(a[..., i][grid.mask]'
assert a in s
s=s.replace(a,'    if r is None:                       # no region is large enough\n        return []\n'+a)
open(E,'w').write(s)
p='nb/main_b.py';s=open(p).read()
a='''        if p == "cbv":
            w = w.loc'''
assert a in s
s=s.replace(a,'''        if t not in w or b not in w:          # no CBV in MEM and REST
            continue
'''+a);open(p,'w').write(s)
p='nb/main_b.py'
E2='nb/main_a.py';s=open(E2).read();print([l for l in s.split('\n') if 's.d.' in l])
X
cat > dev2.py <<'X'
# parent runs the shared cells once, then one forked child per part file
import sys,os
sys.argv=['dev',sys.argv[1],'^$']+sys.argv[2:]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'dev.py')).read()
parts=sys.argv[3:]
head,tail=src.split("ns={};",1)
exec(head)
def run(ns,text,only):
    cells=re.split(r'^# %% tags=(.*)$',text,flags=re.M)[1:]
    for i in range(0,len(cells),2):
        tag,code=cells[i].strip(),cells[i+1]
        if tag and not re.search(only,tag): continue
        nm=(tag or f'{os.getpid()%1000}setup{i}').replace(':','_');b=io.StringIO();n=[0]
        def show(nm=nm,n=n):
            for f in plt.get_fignums(): plt.figure(f).savefig(f'{W}/out/{nm}-{n[0]}.png',dpi=70);n[0]+=1
            plt.close('all')
        plt.show=show;t=time.time();err=''
        with contextlib.redirect_stdout(b):
            try: exec(compile(code,nm,'exec'),ns)
            except Exception: err=traceback.format_exc()
        open(f'{W}/out/{nm}.txt','w').write(b.getvalue()+err); print(nm,round(time.time()-t,1),err[-400:],flush=True)
ns={}
rd=lambda f:open(f'{W}/nb/{f}').read()+'\n'
run(ns,rd('main_a.py')+rd('main_b.py'),'^$')
exec("dm = G.net == 6\ngl, ga = epp.outside('glasser')\nGLA = G.sample(gl, ga, 0).round().astype(int)",ns)
pids=[]
for p in parts:
    f,_,o=p.partition(':')
    pid=os.fork()
    if pid==0:
        run(ns,''.join(rd(x) for x in f.split('+')),o or '.'); os._exit(0)
    pids.append(pid)
for p in pids: os.waitpid(p,0)
X
export OPENBLAS_NUM_THREADS=1; time v/bin/python dev2.py x main_b.py main_c.py main_d.py main_e.py 2>&1 | grep -v Warning
```

```
[]
6setup0 3.8 
6setup2 36.7 
6setup24 0.0 
6setup30 0.0 Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev2.py", line 19, in run
    try: exec(compile(code,nm,'exec'),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "6setup30", line 32, in <module>
  File "6setup30", line 8, in native
NameError: name 'nat' is not defined

  pid=os.fork()
15setup0 0.0 
16setup0 0.0 Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev2.py", line 19, in run
    try: exec(compile(code,nm,'exec'),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "16setup0", line 20, in <module>
  File "16setup0", line 7, in classes
[... 231 more lines not kept]
```

**Agent**

Most cells run. Next I'll run part e with its shared prelude, and read the results from b, c and d while it runs.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'X'
s=open('dev2.py').read()
s=s.replace("pids=[]\n","exec(rd('main_d.py').split('# %% tags=')[1].split('\\n',1)[1],ns)\npids=[]\n").replace("rd('main_a.py')+rd('main_b.py'),'^$'","rd('main_a.py'),'^$'")
s=s.replace("plt.close('all')\n        plt.show","plt.close('all')\n        plt.show")
open('dev2.py','w').write(s)
X
export OPENBLAS_NUM_THREADS=2; time v/bin/python -W ignore dev2.py x "main_e.py:fig4|fig5a" "main_e.py:fig5-|fig5b" "main_e.py:fig5c|fig5d"
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/out; for f in claim_fig2c* claim_tables1* claim_figs2* claim_fig2d* claim_figs1* claim_figs5*; do case $f in *.txt) echo "=== $f"; cut -c1-210 $f | head -75;; esac; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/out; for f in claim_figs3* claim_fig3* claim_figs4* claim_abs* claim_figs7* claim_figs8* claim_figs6* *setup26*; do case $f in *.txt) echo "=== $f"; cut -c1-200 $f | head -60;; esac; done
```

```
5setup0 4.1 
5setup2 33.9 
13setup0 0.1 
15setup0 0.1 
14setup0 0.2 
claim_fig4a-voxel-classes 0.1 
claim_fig4b-voxel-class-location 0.3 
14setup16 0.5 
15setup16 0.5 
claim_fig4b-concordant-only-canonical 0.2 
claim_fig4b-discordant-only-not-canonical 0.1 
claim_fig4b-mixed-voxels-cbf 0.2 
claim_fig4b-mixed-voxels-cmro2-rises 0.1 
15setup22 1.4 
14setup22 1.4 
claim_fig5-baseline-regression-concordant 0.3 
claim_fig5-baseline-regression-discordant 0.3 
claim_fig5-baseline-oef-dominates 0.1 
claim_fig5-discordant-lower-baseline-cmro2 0.2 
claim_fig5b-baseline-differences 2.1 Traceback (most recent call last):
[... 29 more lines not kept]
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/bfbtmx1ox.txt

Preview (first 2KB):
=== claim_fig2c-native-calc-negative-none.txt

calccontrol, my GLM, z < -2.5; voxels per subject 915 to 14701, median 5141
           n  abs_median  abs_mean  pct_median  pct_mean      t         p
measure                                                                  
cbf       39     -0.5749   -0.6741      -1.153    -1.339 -1.384    0.1745
cmro2     39       1.076    0.4652      0.7911    0.5417  0.336    0.7387
oef       39    0.004579  0.004092       1.484     1.137  2.445   0.01924
T2Smap    39     -0.2078   -0.2133     -0.4055   -0.3897 -3.689 0.0007024
cbv        9    -0.07973  -0.07435      -1.771    -1.579 -1.795    0.1103
bold_roi  39         NaN       NaN     -0.4146   -0.4196    NaN       NaN
bold_vox  39         NaN       NaN     -0.3701   -0.3681    NaN       NaN

calccontrol, my GLM, z < -3.1; voxels per subject 417 to 12260, median 3534
           n  abs_median  abs_mean  pct_median  pct_mean      t        p
measure                                                                 
[... 17 more lines not kept]
```

```
<persisted-output>
Output too large (39.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/boo9s786l.txt

Preview (first 2KB):
=== claim_figs3a-cbf-peak-range.txt
PLS of CBF, CALC against REST: p = 0.0003; clusters of more than 100 voxels, spheres of 5 mm radius
 sign  cluster     x     y     z   BSR  sphere voxels      CBF %  CMRO2 % (semi)  CMRO2 % (full)  n semi  n full
    1      140 -52.0 -18.0  -6.0  4.14             62   7.080000            7.32        6.920000    0.97    1.02
    1     2860 -36.0 -84.0 -20.0 11.25             26        NaN             NaN             NaN     NaN     NaN
    1     2405 -26.0 -64.0  36.0 11.73             45  20.770000           13.47       17.209999    1.54    1.21
    1     1604 -48.0   2.0  26.0  6.54             29  16.940001            7.45       12.660000    2.27    1.34
    1      120 -54.0  12.0  -8.0  5.79             26  11.660000           10.78       13.280000    1.08    0.88
    1      163 -40.0 -52.0  26.0  7.13             31   9.690000           10.85        8.250000    0.89    1.17
    1      604 -28.0  -8.0  50.0  6.31             61  16.379999            6.18        8.840000    2.65    1.85
    1      587  -8.0   2.0  48.0  8.08             57  18.969999           14.38       13.360000    1.32    1.42
    1     4449  20.0 -90.0  -8.0 12.92             45  28.500000           18.00       22.410000    1.58    1.27
    1      627   6.0  20.0  34.0  5.91             35   9.050000            5.93        6.630000    1.53    1.37
    1      353  26.0  -4.0  50.0  5.60             62  12.960000            1.86        0.640000    6.98   20.26
    1     1472  48.0   4.0  24.0  6.83             27  12.590000            9.93       10.110000    1.27    1.25
    1      147  52.0 -12.0  -8.0  4.48             33   6.870000            9.71        7.960000    0.71    0.86
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; sed -n '35,260p' $D/bfbtmx1ox.txt | cut -c1-170
```

```
Table S1: BOLD -0.34%, CBF -1.9%, CMRO2 -0.3%, OEF 0.01% (all but BOLD n.s.)

                   quantity  measured  paper  tolerance verdict
BOLD, neg, bold_roi, median   -0.4146  -0.34      0.034     OUT
BOLD, neg, bold_vox, median   -0.3701  -0.34      0.034      in

                      quantity  measured  paper  tolerance verdict
BOLD, neg3.1, bold_roi, median    -0.461  -0.34      0.034     OUT
BOLD, neg3.1, bold_vox, median    -0.412  -0.34      0.034     OUT

                    quantity  measured  paper  tolerance verdict
BOLD, neg4, bold_roi, median   -0.5174  -0.34      0.034     OUT
BOLD, neg4, bold_vox, median   -0.5201  -0.34      0.034     OUT
points outside the axes: 0
=== claim_fig2c-native-calc-positive.txt

calccontrol, stored first-level map, z > 2.5; voxels per subject 743 to 6638, median 2751
           n  abs_median  abs_mean  pct_median  pct_mean      t         p
measure                                                                  
cbf       39        2.93     3.522       7.643     7.765   6.79 4.733e-08
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; sed -n '260,520p' $D/bfbtmx1ox.txt | cut -c1-170
```

```
CMRO2 %    7.0500   6.40      0.640     OUT

Size of the change against REST and against CTRL, median over subjects (larger: True)
          against      mask  measure  vs REST %  vs CTRL %  larger vs REST
CTRL, 40 subjects storedpos bold_roi       1.04       0.72            True
CTRL, 40 subjects storedpos   T2Smap       0.69       0.56            True
CTRL, 40 subjects storedpos      cbf      10.09       7.64            True
CTRL, 40 subjects storedpos    cmro2       6.40       5.37            True
CTRL, 40 subjects       pos bold_roi       1.02       0.71            True
CTRL, 40 subjects       pos   T2Smap       0.72       0.58            True
CTRL, 40 subjects       pos      cbf       9.17       7.77            True
CTRL, 40 subjects       pos    cmro2       6.79       4.75            True
CTRL, 40 subjects       neg bold_roi      -0.49      -0.41            True
CTRL, 40 subjects       neg   T2Smap      -0.32      -0.41           False
CTRL, 40 subjects       neg      cbf      -1.60      -1.15            True
CTRL, 40 subjects       neg    cmro2      -0.15       0.79            True
CTRL, the same 30 storedpos bold_roi       1.04       0.74            True
CTRL, the same 30 storedpos   T2Smap       0.69       0.61            True
CTRL, the same 30 storedpos      cbf      10.09       6.84            True
CTRL, the same 30 storedpos    cmro2       6.40       5.26            True
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; sed -n '18,215p' $D/boo9s786l.txt | cut -c1-170
```

```
1      103  56.0   8.0 -16.0  3.18             31   7.180000            6.03        6.600000    1.19    1.09
   -1      755 -50.0 -76.0  14.0 -5.29             47 -10.150000           -5.83      -16.730000    1.74    0.61
   -1      664 -26.0  28.0  42.0 -5.25             40  -5.040000           -5.78       -8.940000    0.87    0.56
   -1      160  -2.0 -58.0  14.0 -4.74             39  -7.710000           -2.64       -2.820000    2.92    2.73
   -1      153  -4.0  62.0  -4.0 -4.24             25  -7.250000           -8.18      -12.990000    0.89    0.56
   -1      576  22.0  20.0  40.0 -4.46             31  -8.490000           -8.15      -10.930000    1.04    0.78
   -1      141   8.0 -54.0  22.0 -4.36             39  -5.080000           -1.44       -3.780000    3.52    1.34
   -1      738  52.0 -70.0  28.0 -5.44             46  -8.650000           -6.95       -3.000000    1.24    2.88
 seed  radius ranked by  pos  neg  lowest CBF  highest CBF  n pos mean  n neg mean  n pos median  n neg median  full: pos  full: neg
    0     5.0       BSR    9    7      -10.15    28.500000        1.54        1.75          1.43          1.24       1.31       0.78
    0     5.0     CBF %    9    7      -10.15    28.500000        2.16        1.75          1.54          1.24       1.34       0.78
    0     2.5       BSR    9    7      -10.93    30.850000        1.52        1.34          1.45          0.99       1.24       0.73
    0     2.5     CBF %    9    7      -10.93    30.850000        3.91        1.34          1.48          0.99       1.21       0.73
    1     5.0       BSR    9    7      -10.15    30.860001        1.46        1.75          1.27          1.24       1.34       0.78
    1     5.0     CBF %    9    7      -10.15    30.860001        1.75        1.79          1.70          1.24       1.34       1.34
    1     2.5       BSR    9    7      -10.93    31.070000        1.29        1.34          1.23          0.99       1.12       0.73
    1     2.5     CBF %    9    7   
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; sed -n '215,480p' $D/boo9s786l.txt | cut -c1-170
```

```
single     2       1.641        1.719       1.344        1.506
   single     3       1.643        1.721       1.354        1.525
   single     4       1.641        1.718       1.347        1.509
voxelwise     0       1.650        1.726       1.388        1.556
voxelwise     1       1.650        1.724       1.365        1.541
voxelwise     2       1.651        1.728       1.379        1.549
voxelwise     3       1.650        1.727       1.377        1.549
voxelwise     4       1.651        1.726       1.385        1.560

single baseline, ratio by voxels
quantity  measured  paper  tolerance verdict
positive    1.6411    2.0       0.20     OUT
negative    1.3473    1.6       0.16     OUT

single baseline, ratio by medians
quantity  measured  paper  tolerance verdict
positive    1.7171    2.0       0.20     OUT
negative    1.5107    1.6       0.16      in

voxelwise baseline, ratio by voxels
[... 246 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; python3 - <<'X'
import yaml
d=yaml.safe_load(open('claims/epp-2025.yaml'))
print(d.keys())
c=d['claims'];print(len(c), c[0].keys())
import json
for x in c:
    print('##',x['id']); print('  S:',x['statement']); 
    for k in ('expected','tolerance','criterion'):
        if k in x: print('  ',k,':',json.dumps(x[k],ensure_ascii=False))
X
```

```
<persisted-output>
Output too large (55.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/bsqjs75en.txt

Preview (first 2KB):
Fri Jan  1 22:04:41 UTC 2027
dict_keys(['schema_version', 'paper', 'claims', 'checks'])
63 dict_keys(['id', 'statement', 'source', 'quote', 'expected', 'criterion'])
## table1-gm-baseline-values
  S: Averaged over grey matter, 40 subjects and all their conditions, R2' is 5.3 per s, CBV 4.8%, OEF 0.39, CBF 44.5 ml/100g/min and CMRO2 127.8 umol/100g/min.
   expected : [{"quantity": "R2' in grey matter", "value": 5.3, "tolerance": 0.4, "unit": "1/s"}, {"quantity": "CBV in grey matter", "value": 4.8, "tolerance": 0.2, "unit": "percent of volume"}, {"quantity": "OEF in grey matter", "value": 0.39, "tolerance": 0.04, "unit": "ratio"}, {"quantity": "CBF in grey matter", "value": 44.5, "tolerance": 7.2, "unit": "ml/100g/min"}, {"quantity": "CMRO2 in grey matter", "value": 127.8, "tolerance": 18.4, "unit": "umol/100g/min"}]
   criterion : "Tolerances are the s.d. the table prints. For each subject and condition the parameter is averaged over grey matter voxels of the native space with the exclusions of method G, then over subjects. The Fig. 1 notebook takes the mean over voxels above zero and the mean and s.d. over all subject-condition values; the table's title allows averaging each subject's conditions first. Readings, subject-condition values (code) and subject means; CBF and CMRO2 under both scalings of method E. Reproduced when all five means are within tolerance under one reading."
## fig2a-pls-first-latent-variable
  S: The first latent variable separating CALC from CTRL is significant in separate PLS analyses of BOLD, CBF, CBV (10 subjects), T2* and CMRO2.
   criterion : "One mean-centred PLS per measure within the group mask (methods A to D; CMRO2 full; for BOLD both baselines of method B), CALC and CTRL of the same subjects. Reproduced
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/out; for f in claim_fig4*.txt claim_fig5a*.txt; do echo "=== $f"; cut -c1-230 $f | head -48; done
```

```
<persisted-output>
Output too large (45.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/b248s5do5.txt

Preview (first 2KB):
=== claim_fig4a-voxel-classes.txt
paper: 35% concordant only (1,410), 48% mixed (1,943), 18% discordant only (723)
 baseline  seed CALC subjects  both directions  n conc  n mixed  n disc  % conc  % mixed  % disc  of 3 in tolerance
   single     0            30             True    1689     1525     465    45.9     41.5    12.6                  0
   single     0            30            False     331      609      18    34.6     63.6     1.9                  1
   single     0            40             True    1901     1686     473    46.8     41.5    11.7                  0
   single     0            40            False     428      770      49    34.3     61.7     3.9                  1
   single     1            30             True    1680     1535     469    45.6     41.7    12.7                  0
   single     1            30            False     327      621      18    33.9     64.3     1.9                  1
   single     1            40             True    1898     1685     470    46.8     41.6    11.6                  0
   single     1            40            False     425      769      48    34.2     61.9     3.9                  1
   single     2            30             True    1699     1536     466    45.9     41.5    12.6                  0
   single     2            30            False     337      619      18    34.6     63.6     1.8                  1
   single     2            40             True    1902     1690     472    46.8     41.6    11.6                  0
   single     2            40            False     427      778      50    34.0     62.0     4.0                  1
   single     3            30             True    1683     1523     462    45.9     41.5    12.6                  0
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/out; for f in claim_fig5-*.txt claim_fig5b*.txt claim_fig5c*.txt claim_fig5d*.txt; do echo "=== $f"; cut -c1-230 $f | head -42; done
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/blqbsx6ta.txt

Preview (first 2KB):
=== claim_fig5-baseline-oef-dominates.txt
Share of the explained variance (%), bounds 61.2, 25.2 and 0.9:
 baseline  seed             counting        voxels      model   OEF   CBF  CBV  bounds hold  order holds
   single     0     (a) joined lists           all concordant 75.69 22.75 1.56        False         True
   single     0     (a) joined lists           all discordant 75.52 21.23 3.24        False         True
   single     0     (a) joined lists code's limits concordant 70.41 28.12 1.47         True         True
   single     0     (a) joined lists code's limits discordant 67.87 29.25 2.88         True         True
   single     0 (b) discordant first           all concordant 76.22 22.33 1.45        False         True
   single     0 (b) discordant first           all discordant 74.99 21.53 3.48        False         True
   single     0 (b) discordant first code's limits concordant 70.46 28.22 1.32         True         True
   single     0 (b) discordant first code's limits discordant 67.23 29.63 3.14         True         True
   single     0 (c) concordant first           all concordant 75.97 22.55 1.47        False         True
   single     0 (c) concordant first           all discordant 75.10 21.03 3.86        False         True
   single     0 (c) concordant first code's limits concordant 70.51 28.13 1.36         True         True
   single     0 (c) concordant first code's limits discordant 66.73 29.85 3.42         True         True
voxelwise     0     (a) joined lists           all concordant 73.53 24.64 1.84        False         True
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; sed -n '9,120p' $D/bsqjs75en.txt
```

```
S: The first latent variable separating CALC from CTRL is significant in separate PLS analyses of BOLD, CBF, CBV (10 subjects), T2* and CMRO2.
   criterion : "One mean-centred PLS per measure within the group mask (methods A to D; CMRO2 full; for BOLD both baselines of method B), CALC and CTRL of the same subjects. Reproduced when the first latent variable has permutation P < 0.001 in all five; partially reproduced when all five have P < 0.05 but not all P < 0.001, or when at least BOLD, CBF and CMRO2 have P < 0.001."
## fig2b-calc-positive-canonical
  S: In the CALC-positive group mask the median changes against CTRL are canonical, BOLD 0.37%, CBF 6.5% and CMRO2 3.1%, a ratio of CBF to CMRO2 change of 2.1.
   expected : [{"quantity": "median BOLD change, CALC-positive mask", "value": 0.37, "tolerance": 0.037, "unit": "percent"}, {"quantity": "median CBF change, CALC-positive mask", "value": 6.5, "tolerance": 0.65, "unit": "percent"}, {"quantity": "median CMRO2 change, CALC-positive mask", "value": 3.1, "tolerance": 0.31, "unit": "percent"}, {"quantity": "n-ratio, CALC-positive mask", "value": 2.1, "tolerance": 0.21, "unit": "ratio"}]
   criterion : "40 subjects, CALC against CTRL, full CMRO2, methods A to D and F, n-ratio under both readings of method I. Reproduced when the four values are within tolerance under one reading. Partially reproduced when BOLD, CBF and CMRO2 changes are all positive and the n-ratio is above 1 (the paper's definition of canonical) but a value is outside tolerance."
## fig2b-calc-negative-near-zero
  S: In the CALC-negative group mask median CBF and CMRO2 changes are near zero although BOLD falls by 0.26%, 70% of the positive amplitude.
   expected : [{"quantity": "median BOLD change, CALC-negative mask", "value": -0.26, "tolerance": 0.026, "unit": "percent"}, {"quantity": "negative BOLD amplitude over positive BOLD amplitude", "value": 70, "tolerance": 7, "unit": "percent"}]
   criterion : "As fig2b-calc-positive-canonical, in the negati
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; sed -n '121,300p' $D/bsqjs75en.txt
```

```
S: Concordant voxels show a canonical response, with n-ratios of 2.0 for positive and 1.6 for negative BOLD changes.
   expected : [{"quantity": "n-ratio, concordant positive voxels", "value": 2.0, "tolerance": 0.2, "unit": "ratio"}, {"quantity": "n-ratio, concordant negative voxels", "value": 1.6, "tolerance": 0.16, "unit": "ratio"}]
   criterion : "Concordant voxels of fig3c-discordant-shares-calc, n-ratio under both readings of method I. Reproduced when both values are within tolerance under one reading; partially reproduced when both exceed 1 (the paper's definition of canonical) but one is outside tolerance."
## fig3d-discordant-small-cbf
  S: Discordant voxels have smaller CBF changes than a canonical response would give, although their BOLD amplitudes are like those of concordant voxels.
   criterion : "No test is reported. \"Lower than expected\" refers to the canonical response, which concordant voxels show. For each BOLD sign, the median over voxels of the CBF change, taken in the direction of the BOLD change, must be smaller in discordant than in concordant voxels. The legend calls the BOLD amplitude distributions similar; no limit is given, and the medians are compared with the general 10% tolerance. Reproduced when the CBF order holds for both signs and the BOLD medians of discordant voxels are within 10% of those of concordant voxels; partially reproduced when only the CBF order holds."
## figs6-replication-discordant
  S: In the replication study (10 subjects, matched voxel sizes) 40% of voxels with positive and 40% with negative BOLD changes are discordant.
   expected : [{"quantity": "discordant share of positive BOLD voxels", "value": 40, "tolerance": 4, "unit": "percent"}, {"quantity": "discordant share of negative BOLD voxels", "value": 40, "tolerance": 4, "unit": "percent"}]
   criterion : "Method H on CALC against CTRL in the replication subjects, with their own PLS BOLD mask, semi CMRO2 and the main study's group median CBV per condition (Meth
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; awk '!/^ *(single|voxelwise) +[1-4] /' $D/b248s5do5.txt | sed -n '8,330p'|cut -c1-215
```

```
voxelwise     0            30             True    1547     1391     437    45.8     41.2    12.9                  0
voxelwise     0            30            False     288      546      17    33.8     64.2     2.0                  1
voxelwise     0            40             True    1751     1560     430    46.8     41.7    11.5                  0
voxelwise     0            40            False     391      711      40    34.2     62.3     3.5                  1
=== claim_fig4b-concordant-only-canonical.txt
 baseline  seed CALC subjects  both directions  CBF pos  CMRO2 pos  n pos, voxels  n pos, medians  CBF neg  CMRO2 neg  n neg, voxels  n neg, medians
   single     0            30             True     7.37       4.25           1.60            1.73    -3.32      -2.17           1.42            1.53
   single     0            30            False     6.26       4.70           1.32            1.33    -3.63      -2.46           1.36            1.48
   single     0            40             True     7.60       4.55           1.62            1.67    -3.33      -2.15           1.44            1.55
   single     0            40            False     6.29       4.57           1.33            1.38    -3.78      -2.22           1.61            1.70
voxelwise     0            30             True     7.58       4.33           1.59            1.75    -3.27      -2.16           1.42            1.52
voxelwise     0            30            False     6.34       4.78           1.32            1.32    -3.58      -2.43           1.36            1.47
voxelwise     0            40             True     7.72       4.63           1.63            1.67    -3.31      -2.15           1.45            1.54
voxelwise     0            40            False     6.37       4.64           1.34            1.37    -3.81      -2.15           1.67            1.77

first reading, ratio by voxels
quantity  measured  paper  tolerance verdict
positive    1.5999      2        0.5      in
negative    1.4214      2  
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; awk '!/^ *(single|voxelwise) +[1-4] /' $D/blqbsx6ta.txt | sed -n '30,330p'|cut -c1-215; grep -A12 "range over\|lower in" $TMPDIR/w/out/claim_fig5-d*.txt | tail -20
```

```
=== claim_fig5-baseline-regression-concordant.txt
paper: [0.91, 139.9, 321.1, 3.3, 0.4]
 baseline  seed             counting        voxels scaling  residual df         F     R2  intercept   OEF   CBF     CBV  largest p  of 5 in tolerance
   single     0     (a) joined lists           all  1/0.75        24503 7.129e+04 0.8972      140.9   300 3.307  0.1503     0.0944                  4
   single     0     (a) joined lists           all    1.25        24503 7.129e+04 0.8972      132.1 281.2 3.307  0.1409     0.0944                  3
   single     0     (a) joined lists code's limits  1/0.75        24279 7.842e+04 0.9065      139.1   319 3.311   0.394  3.332e-07                  5
   single     0     (a) joined lists code's limits    1.25        24279 7.842e+04 0.9065      130.4   299 3.311  0.3694  3.332e-07                  5
   single     0 (b) discordant first           all  1/0.75        18597 5.428e+04 0.8975      143.9 298.8 3.365  0.3193   0.002396                  4
   single     0 (b) discordant first           all    1.25        18597 5.428e+04 0.8975      134.9 280.2 3.365  0.2993   0.002396                  3
   single     0 (b) discordant first code's limits  1/0.75        18386     6e+04 0.9073      141.6 318.9 3.359  0.5281   2.92e-09                  4
   single     0 (b) discordant first code's limits    1.25        18386     6e+04 0.9073      132.8   299 3.359  0.4951   2.92e-09                  4
   single     0 (c) concordant first           all  1/0.75        21082 6.206e+04 0.8983      141.7 299.7 3.332  0.3773  0.0001351                  5
   single     0 (c) concordant first           all    1.25        21082 6.206e+04 0.8983      132.8 280.9 3.332  0.3537  0.0001351                  4
   single     0 (c) concordant first code's limits  1/0.75        20864 6.862e+04  0.908      139.7 318.9 3.329  0.5956  1.486e-12                  4
   single     0 (c) concordant first code's limits    1.25        20864 6.862e+04  0.908      130.9   299 3.329 
[... 253 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n -i "partially_reproduced\|partially reproduced\|under one reading\|seed_sensitive\|assumed" docs/protocol.md | cut -c1-600 | head -40; python3 - <<'X'
import yaml
d=yaml.safe_load(open('claims/epp-2025.yaml'))['checks']
print(d if isinstance(d,str) else yaml.dump(d,width=1000,allow_unicode=True)[:7000])
X
```

```
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
344:     differ, and what was assumed), and add a `methods_unavailable` finding
426:  set `seed_sensitive: true` on the outcome (step 5).
574:  - `partially_reproduced`: the effect is present but weaker, or holds only in
590:- **`assumed`**: `true` on an outcome that rests on an assumption about a
591:  method the paper leaves open (step 1.6); a deviation says what was assumed
597:- **`seed_sensitive`**: `true` on an outcome that is not the same under all
690:If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
842:   claims file; units; leakage between training and test data; the statistics; anything assumed and never
854:   assumption an outcome rests on (`assumed`) is stated and reasonable.
- changes:
  - Read against the full text, the supplement with its figure panels, and the code at the commit named above. The main figures were not at hand as images. The one value the checker does not find, p = 0.03 in figs6-replication-pls, is in the legend of Fig. S6, printed ".03".
  - Opening comment, method D, the average CBV change was applied to all subjects; the Methods and the code apply it to the 30 with one contrast scan, and the 10 use their own CALC CBV.
  - Opening comment, method G, the native-space notebook's order for the BOLD change (median over voxels first) differs from method B and was not named; added as a reading.
  - Opening comment, the text and code notes now say which figures and stored outputs were seen.
  - fig5-task-regression-concordant, the tolerance of 3 on the OEF share rested on a guess that 16% was the misprint; the stored output gives 15.9% and 84.1%, so it is 10% again and the 87% is the doubtful number.
  - figs5-semiquantitative-calc-negative, Fig. S1 prints -0.02% and -0.59% for the GLM mask, which are the 0% and -0.6% of this legend; the mask readings now co
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/out; cat claim_figs1*.txt claim_figs5*.txt | cut -c1-200; cat claim_fig4b-concordant-only*.txt claim_fig4b-mixed-voxels-cbf.txt claim_fig4c*.txt| cut -c1-190 | grep "^   single.* 30 .*True"; grep "single.*joined.*limits.*1/0.75\|voxelwise.*joined.*limits.*1/0.75" claim_fig5-baseline-reg*.txt; grep -n "def \|sphere" ../nb/main_c.py | head -40; sed -n '/tags=claim:figs3a/,/tags=claim:figs3b-neg/p' ../nb/main_c.py
```

```
Medians in the negative mask of the second-level GLM:
   contrast  n               FWE 0.05  seed  t limit  positive  negative  BOLD %  CBF %  CMRO2 %
calccontrol 39  one-sided, Bonferroni     0    5.671      7390      7292  -0.253 -1.381   -0.040
calccontrol 39  two-sided, Bonferroni     0    5.891      6784      6549  -0.259 -1.464   -0.091
calccontrol 39 one-sided, permutation     0    4.791      9863     10616  -0.231 -1.125    0.085
calccontrol 39 one-sided, permutation     1    4.742     10055     10817  -0.230 -1.109    0.080
calccontrol 39 one-sided, permutation     2    4.847      9693     10390  -0.232 -1.137    0.083
calccontrol 39 one-sided, permutation     3    4.750     10018     10787  -0.230 -1.113    0.079
calccontrol 39 one-sided, permutation     4    4.841      9701     10407  -0.232 -1.136    0.083
   calcrest 30  one-sided, Bonferroni     0    5.996     10654      3410  -0.379 -3.066   -2.704
   calcrest 30  two-sided, Bonferroni     0    6.250      9923      2989  -0.389 -3.081   -2.789
   calcrest 30 one-sided, permutation     0    5.117     13377      5279  -0.344 -3.042   -2.557
   calcrest 30 one-sided, permutation     1    5.100     13427      5320  -0.344 -3.036   -2.551
   calcrest 30 one-sided, permutation     2    5.101     13419      5318  -0.344 -3.036   -2.551
   calcrest 30 one-sided, permutation     3    5.066     13537      5398  -0.343 -3.005   -2.549
   calcrest 30 one-sided, permutation     4    5.225     13050      5033  -0.348 -3.055   -2.545

one-sided, Bonferroni
                quantity  measured  paper  tolerance verdict
            BOLD vs CTRL   -0.2529  -0.15      0.015     OUT
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'X'
import glob
from PIL import Image
# contact sheets of all figures
fs=sorted(glob.glob('out/*.png')); print(len(fs))
import math
from PIL import ImageDraw
W=760
for s in range(0,len(fs),8):
    ims=[]
    for f in fs[s:s+8]:
        i=Image.open(f).convert('RGB'); i=i.resize((W,int(i.height*W/i.width))) if i.width>W else i
        c=Image.new('RGB',(W,i.height+14),'white'); c.paste(i,(0,14)); ImageDraw.Draw(c).text((2,1),f[4:],fill='red'); ims.append(c)
    L,R=ims[::2],ims[1::2]
    h=max(sum(i.height for i in L),sum(i.height for i in R) if R else 0)
    S=Image.new('RGB',(2*W,h),'white')
    for k,col in enumerate((L,R)):
        y=0
        for i in col: S.paste(i,(k*W,y)); y+=i.height
    S.save(f'sheet{s//8}.png'); print(s//8,S.size)
X
```

```
65
0 (1520, 1017)
1 (1520, 1069)
2 (1520, 1021)
3 (1520, 855)
4 (1520, 1031)
5 (1520, 1003)
6 (1520, 938)
7 (1520, 952)
8 (1520, 238)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 325,350p docs/protocol.md; sed -n 405,432p docs/protocol.md; sed -n 555,720p docs/protocol.md; cd $TMPDIR/w; python3 - <<'X'
p='nb/main_c.py';s=open(p).read()
a='*[np.median(x) for x in f]]'; assert s.count(a)==1
s=s.replace(a,'*[np.nanmedian(x) for x in f]]');open(p,'w').write(s)
p='nb/main_b.py';s=open(p).read()
i=s.index('CT, rows = {}, []'); j=s.index('print(pd.DataFrame(rows, columns=["baseline", "size", "regions"')
print(s[i:j])
new='''CT, rows = {}, []
for (r, k, sz, sg, f), x in REG.items():
    CT[r, k, sz, sg, f] = cluster_test(x, k)
for (r, k, sz, sg, f), d in CT.items():
    if sg == -1:
        q = CT[r, k, sz, 1, f]
        up = (q["95% CI"] == "rise").sum()
        rows.append([r, sz, f, k, f"{up} of {len(q)}", round(100 * up / max(len(q), 1)), "%d of %d" % (
            (d["95% CI"] == "fall").sum(), len(d)), "%d of %d" % ((d["95% CI"] == "rise").sum(), len(d))])
'''
s=s[:i]+new+s[j:];open(p,'w').write(s)
X
```

```
the verifier can check it. A detail taken this way never changes the
   claim's statement, expected values or criterion.
   - When the paper allows more than one reading of a detail that could
     change the outcome, run every reading, as for the readings a criterion
     names (reader, step 3). The outcome is the one they all give.
   - When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
[... 209 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sheet7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat c1.py | head -60; sed -n 1005,1100p ~/work/encore-registry/encore-registry/entries/epp-2025/epp.py; sed -n 1,60p nb/main_a.py; ls entries 2>/dev/null; ls ~/work/encore-registry/encore-registry/entries/fouke-2025; head -60 ~/work/encore-registry/encore-registry/entries/fouke-2025/entry.yaml; cat out/claim_fig2a*.txt | head -3; sed -n 62,140p nb/main_a.py
```

```
Fri Jan  1 22:06:06 UTC 2027
import sys,os,pickle; sys.path.insert(0,os.path.expanduser('~/work/encore-registry/encore-registry/entries/epp-2025'))
from epp import *
R={s:pickle.load(open(f'sub/{s}.pkl','rb')) for s in CTRLSTUDY if os.path.exists(f'sub/{s}.pkl')}
print({s:(r['n_vols'],r['blocks'].get('3-min')) for s,r in R.items()})
p=20
for k in ('3-min','3-min local','30-s','30-s local'):
    for n in ('CALC-positive','CALC-negative','MEM-positive'):
        c=np.array([r['course'][k,n] for r in R.values() if (k,n) in r['course']]);m=c.mean(0);mm=np.median(c,0)
        print(k,n,len(c),'whole %.2f plateau(>60s) %.2f mid %.2f last %.2f peak %.2f | median whole %.2f mid %.2f last %.2f'%(m[p+5:p+150].mean(),m[p+50:p+150].mean(),m[p+50:p+100].mean(),m[p+100:p+150].mean(),np.abs(m[p:p+50]).max(),mm[p+5:p+150].mean(),mm[p+50:p+100].mean(),mm[p+100:p+150].mean()))
            T = R.fit(a[..., k], T)
            P.append(R.params(T))
            Y[t0 + k] = R.sample(a[..., k], idx, T)
    return Y, np.array(P), R, idx


def task_blocks(name):
    """Blocks of an events file, by condition, without CTRL (the implicit baseline)."""
    e = table(name)
    return {k: list(zip(g.onset.astype(float), g.duration.astype(float)))
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "np.float64\|suptitle\|set_title\|title=" nb/main_b.py | head -40; sed -n '/tags=claim:figs3e/,$p' nb/main_c.py; grep -n "CALC-negative PLS mask against" -B12 nb/main_c.py; sed -n '/tags=claim:fig2a/,/^# %% tags=$/p' nb/main_b.py; grep -n "def strip" -A16 nb/main_b.py; grep -n "s\.d\.:" -B3 nb/main_b.py; grep -n "share of each network in the whole" nb/main_c.py; grep -n "in these subjects" -B3 -A3 nb/main_a.py; v/bin/python c1.py
```

```
27:    a_.set(title=p, xticks=[])
29:fig.suptitle("Grey matter means per subject (CBF / 0.75)")
62:    a_.set(title=name, xlabel="singular value / observed")
64:fig.suptitle("Permuted first singular value over the observed one (orange)")
82:def strip(ax, d, exp=None, title=""):
88:    ax.set_title(title)
104:          title="CALC-positive mask (solid: median here, dotted: paper)")
107:strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Median in the mask, each subject (%)")
130:ax[0].set(xlabel="median change over subjects (%)", ylabel="voxels", title="CALC-negative mask")
132:strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Median in the mask, each subject (%)")
186:    strip(ax, d, title=title + " (orange: median, black diamond: paper)")
229:strip(ax, {"T2* (39)": k["T2Smap"], "CBV (9)": k["cbv"]}, title="CALC-negative areas against CTRL, each subject")
245:ax.set(xlabel="subjects, sorted", ylabel="OEF change (%)", title="OEF in CALC-positive areas against CTRL")
307:fig.suptitle(f"Regions as found, code's sizes: {len(REG['single', 0, sz, 1, 'as found'])} positive (top), "
347:    a_.set(title="positive clusters" if sg > 0 else "negative clusters", ylabel="change (%)")
374:fig.suptitle("CMRO2 change inside the negative BOLD clusters of the somatomotor network (clipped at 10%)")
# %% tags=claim:figs3e-cbf-stable-6min
rows, course = [], {}
for who, subs in [("all subjects", P40), ("the 30", P30)]:
    for area in ["CALC-positive", "CALC-negative", "MEM-positive"]:
[... 117 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > nb/ctl.py <<'E'
# %% tags=
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import epp
from epp import CTRLSTUDY

pd.set_option("display.width", 180)
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#8C8C8C"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})
TR, PRE = 1.2, 20
started = time.time()
C = epp.load_controls()
C = {s: C[s] for s in CTRLSTUDY}
print(f"{len(C)} subjects read and modelled in {(time.time() - started) / 60:.1f} min")
# %% tags=sanity
rows = []
for s, r in C.items():
    e = epp.table(f"sub-{s}/func/sub-{s}_task-longblock_events.tsv")
    n = r["n_vols"]
    rows.append(dict(sub=s, long_volumes=n["3-min"], long_s=n["3-min"] * TR, events_end_s=float((e.onset + e.duration).max()),
                     listed_calc=(e.trial_type == "calc").sum(), used_calc=r["blocks"]["3-min"].get("calc", 0),
                     listed_mem=(e.trial_type == "mem").sum(), used_mem=r["blocks"]["3-min"].get("mem", 0),
                     localizer_volumes=n.get("30-s", 0), mean_fd_mm=r["fd"]["3-min"], voxels=r["n_voxels"],
                     calc_pos=r["masks"]["3-min", "CALC-positive"], calc_neg=r["masks"]["3-min", "CALC-negative"],
                     mem_pos=r["masks"]["3-min", "MEM-positive"]))
chk = pd.DataFrame(rows)
print(chk.round(2).to_string(index=False))
# %% tags=finding-control-study-runs
short = chk[chk.long_s < chk.events_end_s - 1]
print("3-min runs that end before their events file does:")
print(short[["sub", "long_volumes", "long_s", "events_end_s", "listed_calc", "used_calc", "listed_mem", "used_mem"]].to_string(index=False))
print("\nsubjects without a localizer run:", list(chk.loc[chk.localizer_volumes == 0, "sub"]))
fig, ax = plt.subplots(figsize=(8, 3))
x = np.arange(len(chk))
ax.bar(x, chk.long_s / 60, color=[ORANGE if s in set(short["sub"]) else BLUE for s in chk["sub"]])
ax.plot(x, chk.events_end_s / 60, "k_", ms=14, label="end of the last block in events.tsv")
ax.set_xticks(x, chk["sub"], rotation=60, fontsize=7)
ax.set(ylabel="minutes", title="Length of the 3-min-block runs (bars; orange: half as long as listed)")
ax.legend(loc="lower right", fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:figs3d-bold-stable-3min
AREAS = [("CALC-positive", 0.6, 0.06), ("CALC-negative", -0.46, 0.046), ("MEM-positive", 0.34, 0.034)]
READ = {"3-min": "3-min masks, all CTRL blocks as baseline", "3-min local": "3-min masks, neighbouring CTRL as baseline",
        "30-s": "30-s masks, all CTRL blocks", "30-s local": "30-s masks, neighbouring CTRL"}
win = lambda c, a, b: c[PRE + round(a / TR):PRE + round(b / TR)].mean()
rows, TC = [], {}
for k, name in READ.items():
    for area, e, tol in AREAS:
        x = np.array([r["course"][k, area] for r in C.values() if (k, area) in r["course"]])
        TC[k, area] = x
        m = x.mean(0)
        whole, plat, mid, last = win(m, 6, 180), win(m, 60, 180), win(m, 60, 120), win(m, 120, 180)
        rows.append([name, area, len(x), whole, plat, np.median([win(c, 6, 180) for c in x]), abs(m[PRE:PRE + 50]).max(), e,
                     "in" if abs(whole - e) <= tol else "OUT", "in" if abs(plat - e) <= tol else "OUT",
                     mid, last, last / mid, "yes" if last / mid >= 0.9 else "no"])
t = pd.DataFrame(rows, columns=["reading", "area", "n", "whole block %", "plateau %", "median of subjects", "first-minute peak", "paper", "whole", "plateau",
                                "middle minute", "last minute", "last/middle", "stable"])
print(t.round(3).to_string(index=False))
fig, ax = plt.subplots(1, 3, figsize=(11, 3.2), sharey=True)
for a_, (area, e, tol) in zip(ax, AREAS):
    for k, col in [("3-min", BLUE), ("30-s", ORANGE)]:
        x = TC[k, area]
        m, s = x.mean(0), x.std(0, ddof=1) / np.sqrt(len(x))
        sec = (np.arange(len(m)) - PRE) * TR
        a_.plot(sec, m, color=col, label=f"{k} masks, n = {len(x)}")
        a_.fill_between(sec, m - s, m + s, color=col, alpha=0.25)
    a_.axhspan(e - tol, e + tol, color=GREY, alpha=0.4, label="paper and tolerance")
    a_.axhline(0, color="k", lw=0.7)
    a_.axvspan(0, 180, color="k", alpha=0.05)
    a_.set(title=area, xlabel="time from block onset (s)")
ax[0].set_ylabel("BOLD change (%)")
ax[0].legend(fontsize=7, loc="lower right")
fig.suptitle("3-min blocks, mean and s.e.m. over subjects")
fig.tight_layout()
plt.show()
fig, ax = plt.subplots(figsize=(7, 2.8))
for i, (area, e, tol) in enumerate(AREAS):
    v = np.sort([win(c, 6, 180) for c in TC["3-min", area]])
    ax.plot(i + np.linspace(-0.25, 0.25, len(v)), v, ".", color=BLUE)
    ax.plot(i, e, "kD", mfc="none")
ax.axhline(0, color="k", lw=0.7)
ax.set_xticks(range(3), [a[0] for a in AREAS])
ax.set(ylabel="BOLD change (%)", title="Whole-block amplitude of each subject, 3-min masks (diamond: paper)")
fig.tight_layout()
plt.show()
print(f"notebook time: {(time.time() - started) / 60:.1f} min")
E
python3 - <<'X'
import re
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert a in s,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('nb/main_b.py',[
('"s.d.:", ok[','"s.d.:", [float(x) for x in ok['),
('reading, "sd"])\n','reading, "sd"]])\n'),
('a_.set(title=name, xlabel="singular value / observed")','a_.set(title=name.replace(" baseline", "").replace(" (code)", ""), xlabel="permuted / observed")'),
('title=title + " (orange: median, black diamond: paper)")','title=title + "\\n(orange: median, diamond: paper)")'),
])
ed('nb/main_c.py',[
('ylim=(0, None))','ylim=(0, 62))'),
('title=f"CALC-negative PLS mask against {l} subjects"','title=f"CALC-negative mask, against {l}"'),
('dict(zip(epp.NETS, base.round(1)))','dict(zip(epp.NETS, [round(float(x), 1) for x in base]))'),
])
ed('nb/main_d.py',[
('ax.set(ylabel="% discordant", title="Discordant shares in the other contrasts")','ax.set(ylabel="% discordant", ylim=(0, 75), title="Discordant shares in the other contrasts")'),
('''title="Discordant shares in other masks (bands: accepted range)")''','''ylim=(0, 115), title="Discordant shares in other masks (bands: accepted range)")'''),
('title="Discordant voxels by BOLD amplitude")\nax.legend(fontsize=7)','ylim=(0, 36), title="Discordant voxels by BOLD amplitude")\nax.legend(fontsize=7, loc="upper right", ncol=3)'),
])
ed('nb/main_e.py',[
('''print(f"{CLS[c_]:16s}", dict(zip(epp.NETS, q)),''','''print(f"{CLS[c_]:16s}", dict(zip(epp.NETS, q.tolist())),'''),
('dict(zip(L6, np.round(e[:6], 2))))','dict(zip(L6, [round(float(x), 2) for x in e[:6]])))'),
('''"all", "1/0.75", name] for r in READ for h in HOW]''','''f, "1/0.75", name] for f in ("all", "code's limits") for r in READ for h in HOW]'''),
('a_.plot(range(6), v, "o", color=BLUE)','a_.plot(range(6), v[:6], "o", color=BLUE, label="all voxels")\n        a_.plot(range(6, 12), v[6:], "o", color=ORANGE, label="code\'s limits")'),
('''fig.suptitle(title + ": six readings of the voxels (dots), paper and tolerance (band)")''','''ax[0].legend(fontsize=6)
    fig.suptitle(title + ": readings of the voxels (dots), paper and tolerance (band)")'''),
# dominates
('''v = t[(t.seed == 0) & (t.baseline == "single") & (t.counting == HOW[0]) & (t.voxels == "all")]
fig, ax = plt.subplots(figsize=(5, 3))
for i, (m_, col) in enumerate([("concordant", GREEN), ("discordant", PURPLE)]):
    ax.bar(np.arange(3) + 0.4 * i - 0.2, v[v.model == m_][["OEF", "CBF", "CBV"]].iloc[0], 0.38, color=col, label=m_)
ax.plot(range(3), [68, 28, 1], "k_", ms=40, label="paper's lower bound")
ax.set_xticks(range(3), ["OEF", "CBF", "CBV"])
ax.set(ylabel="% of explained variance", title="Baseline CMRO2 model")
ax.legend(fontsize=7)
''','''v = t[(t.seed == 0) & (t.baseline == "single") & (t.counting == HOW[0])]
fig, ax = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
for a_, f in zip(ax, ("all", "code's limits")):
    for i, (m_, col) in enumerate([("concordant", GREEN), ("discordant", PURPLE)]):
        a_.bar(np.arange(3) + 0.4 * i - 0.2, v[(v.model == m_) & (v.voxels == f)][["OEF", "CBF", "CBV"]].iloc[0], 0.38, color=col, label=m_)
    for i, b_ in enumerate([61.2, 25.2, 0.9]):
        a_.plot([i - 0.42, i + 0.42], [b_, b_], "k-", lw=1, label="bound of the criterion" if i == 0 else None)
    a_.set_xticks(range(3), ["OEF", "CBF", "CBV"])
    a_.set(title="all voxels" if f == "all" else "CMRO2 up to 350 and OEF up to 1 (code)")
ax[0].set_ylabel("% of explained variance")
ax[1].legend(fontsize=7)
'''),
# external: five seeds for the first reading only
('''    for (r, k, h), g in GR.items():
        a_, b_ = [v[x]''','''    for (r, k, h), g in GR.items():
        if k and (r, h) != ("single", HOW[0]):     # the other readings under the claim's seed only
            continue
        a_, b_ = [v[x]'''),
('ax.plot(range(3), [68, 28','') if False else ('ax.set_xticks(range(3), CLS)','ax.set_xticks(range(3), CLS)'),
])
s=open('nb/main_e.py').read()
# fig4c same restriction
a='''for key, (cls, *_) in F4.items():
    v = [oef0'''
assert a in s
s=s.replace(a,'''for key, (cls, *_) in F4.items():
    if key[1] and key[0] != "single":      # five seeds with the single baseline, one with the other
        continue
    v = [oef0''')
open('nb/main_e.py','w').write(s)
X
rm -f out/*; export OPENBLAS_NUM_THREADS=1
(time v/bin/python -W ignore dev2.py x "main_b.py+main_e.py:^$|fig5b|fig5c" "main_c.py" "main_b.py+main_d.py:^claim:(fig3|figs4|abs|figs7|figs8|figs6)" "main_b.py+main_e.py:claim:(table|fig2|figs2|tables|fig4|fig5a|fig5d|fig5-)" ) 2>&1 | grep -v "^[0-9]*setup.* [0-9.]* $" & 
v/bin/python -W ignore dev.py ctl.py; wait; date -u
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected: 'out/*'

Claude Code can't follow the directory changes in this command, so it can't tell what that target would remove. This requires explicit approval and cannot be auto-allowed by permission rules.

To let the check see what would be removed, name the folder's whole path in the rm command, keep any wildcard, and leave out the cd. Dangerous rm operation on 'out/*': Claude Code can't follow the directory changes in this command, so it can't tell what that would remove
```

**Agent**

That command was denied because it included an `rm` of my scratch outputs. I don't need the deletion, so I'll write the new outputs to a fresh folder.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb/ctl.py <<'E'
# %% tags=
import time

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import epp
from epp import CTRLSTUDY

pd.set_option("display.width", 180)
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#8C8C8C"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})
TR, PRE = 1.2, 20
started = time.time()
C = epp.load_controls()
C = {s: C[s] for s in CTRLSTUDY}
print(f"{len(C)} subjects read and modelled in {(time.time() - started) / 60:.1f} min")
# %% tags=sanity
rows = []
for s, r in C.items():
    e = epp.table(f"sub-{s}/func/sub-{s}_task-longblock_events.tsv")
    n = r["n_vols"]
    rows.append(dict(sub=s, long_volumes=n["3-min"], long_s=n["3-min"] * TR, events_end_s=float((e.onset + e.duration).max()),
                     listed_calc=(e.trial_type == "calc").sum(), used_calc=r["blocks"]["3-min"].get("calc", 0),
                     listed_mem=(e.trial_type == "mem").sum(), used_mem=r["blocks"]["3-min"].get("mem", 0),
                     localizer_volumes=n.get("30-s", 0), mean_fd_mm=r["fd"]["3-min"], voxels=r["n_voxels"],
                     calc_pos=r["masks"]["3-min", "CALC-positive"], calc_neg=r["masks"]["3-min", "CALC-negative"],
                     mem_pos=r["masks"]["3-min", "MEM-positive"]))
chk = pd.DataFrame(rows)
print(chk.round(2).to_string(index=False))
# %% tags=finding-control-study-runs
short = chk[chk.long_s < chk.events_end_s - 1]
print("3-min runs that end before their events file does:")
print(short[["sub", "long_volumes", "long_s", "events_end_s", "listed_calc", "used_calc", "listed_mem", "used_mem"]].to_string(index=False))
print("\nsubjects without a localizer run:", list(chk.loc[chk.localizer_volumes == 0, "sub"]))
fig, ax = plt.subplots(figsize=(8, 3))
x = np.arange(len(chk))
ax.bar(x, chk.long_s / 60, color=[ORANGE if s in set(short["sub"]) else BLUE for s in chk["sub"]])
ax.plot(x, chk.events_end_s / 60, "k_", ms=14, label="end of the last block in events.tsv")
ax.set_xticks(x, chk["sub"], rotation=60, fontsize=7)
ax.set(ylabel="minutes", ylim=(0, 42), title="Length of the 3-min-block runs (bars; orange: shorter than listed)")
ax.legend(loc="upper left", fontsize=7)
fig.tight_layout()
plt.show()
# %% tags=claim:figs3d-bold-stable-3min
AREAS = [("CALC-positive", 0.6, 0.06), ("CALC-negative", -0.46, 0.046), ("MEM-positive", 0.34, 0.034)]
READ = {"3-min": "3-min masks, all CTRL blocks as baseline", "3-min local": "3-min masks, neighbouring CTRL as baseline",
        "30-s": "30-s masks, all CTRL blocks", "30-s local": "30-s masks, neighbouring CTRL"}
win = lambda c, a, b: c[PRE + round(a / TR):PRE + round(b / TR)].mean()
rows, TC = [], {}
for k, name in READ.items():
    for area, e, tol in AREAS:
        x = np.array([r["course"][k, area] for r in C.values() if (k, area) in r["course"]])
        TC[k, area] = x
        m = x.mean(0)
        whole, plat, mid, last = win(m, 6, 180), win(m, 60, 180), win(m, 60, 120), win(m, 120, 180)
        rows.append([name, area, len(x), whole, plat, np.median([win(c, 6, 180) for c in x]), abs(m[PRE:PRE + 50]).max(), e,
                     "in" if abs(whole - e) <= tol else "OUT", "in" if abs(plat - e) <= tol else "OUT",
                     mid, last, last / mid, "yes" if last / mid >= 0.9 else "no"])
t = pd.DataFrame(rows, columns=["reading", "area", "n", "whole block %", "plateau %", "median of subjects", "first-minute peak", "paper", "whole", "plateau",
                                "middle minute", "last minute", "last/middle", "stable"])
print(t.round(3).to_string(index=False))
fig, ax = plt.subplots(1, 3, figsize=(11, 3.2), sharey=True)
for a_, (area, e, tol) in zip(ax, AREAS):
    for k, col in [("3-min", BLUE), ("30-s", ORANGE)]:
        x = TC[k, area]
        m, s = x.mean(0), x.std(0, ddof=1) / np.sqrt(len(x))
        sec = (np.arange(len(m)) - PRE) * TR
        a_.plot(sec, m, color=col, label=f"{k} masks, n = {len(x)}")
        a_.fill_between(sec, m - s, m + s, color=col, alpha=0.25)
    a_.axhspan(e - tol, e + tol, color=GREY, alpha=0.4, label="paper and tolerance")
    a_.axhline(0, color="k", lw=0.7)
    a_.axvspan(0, 180, color="k", alpha=0.05)
    a_.set(title=area, xlabel="time from block onset (s)")
ax[0].set_ylabel("BOLD change (%)")
ax[0].legend(fontsize=7, loc="lower right")
fig.suptitle("3-min blocks, mean and s.e.m. over subjects")
fig.tight_layout()
plt.show()
fig, ax = plt.subplots(figsize=(7, 2.8))
for i, (area, e, tol) in enumerate(AREAS):
    v = np.sort([win(c, 6, 180) for c in TC["3-min", area]])
    ax.plot(i + np.linspace(-0.25, 0.25, len(v)), v, ".", color=BLUE)
    ax.plot(i, e, "kD", mfc="none")
ax.axhline(0, color="k", lw=0.7)
ax.set_xticks(range(3), [a[0] for a in AREAS])
ax.set(ylabel="BOLD change (%)", title="Whole-block amplitude of each subject, 3-min masks (diamond: paper)")
fig.tight_layout()
plt.show()
print(f"notebook time: {(time.time() - started) / 60:.1f} min")
E
cat > $TMPDIR/w/fix1.py <<'X'
def ed(p,prs):
    p='/tmp/claude-1001/w/nb/'+p;s=open(p).read()
    for a,b in prs:
        assert a in s,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('main_b.py',[
('"s.d.:", ok[','"s.d.:", [float(x) for x in ok['),
('reading, "sd"])\n','reading, "sd"]])\n'),
('a_.set(title=name, xlabel="singular value / observed")','a_.set(title=name.replace(" baseline", "").replace(" (code)", ""), xlabel="permuted / observed")'),
('title=title + " (orange: median, black diamond: paper)")','title=title + "\\n(orange: median, diamond: paper)")'),
])
ed('main_c.py',[
('ylim=(0, None))','ylim=(0, 62))'),
('title=f"CALC-negative PLS mask against {l} subjects"','title=f"CALC-negative mask, against {l}"'),
('dict(zip(epp.NETS, base.round(1)))','dict(zip(epp.NETS, [round(float(x), 1) for x in base]))'),
])
ed('main_d.py',[
('ax.set(ylabel="% discordant", title="Discordant shares in the other contrasts")','ax.set(ylabel="% discordant", ylim=(0, 75), title="Discordant shares in the other contrasts")'),
('title="Discordant shares in other masks (bands: accepted range)")','ylim=(0, 115), title="Discordant shares in other masks (bands: accepted range)")'),
('title="Discordant voxels by BOLD amplitude")\nax.legend(fontsize=7)','ylim=(0, 36), title="Discordant voxels by BOLD amplitude")\nax.legend(fontsize=7, loc="upper right", ncol=3)'),
])
ed('main_e.py',[
('dict(zip(epp.NETS, q)),','dict(zip(epp.NETS, q.tolist())),'),
('dict(zip(L6, np.round(e[:6], 2))))','dict(zip(L6, [round(float(x), 2) for x in e[:6]])))'),
('"all", "1/0.75", name] for r in READ for h in HOW]','f, "1/0.75", name] for f in ("all", "code\'s limits") for r in READ for h in HOW]'),
('a_.plot(range(6), v, "o", color=BLUE)','a_.plot(range(6), v[:6], "o", color=BLUE, label="all voxels")\n        a_.plot(range(6, 12), v[6:], "o", color=ORANGE, label="code\'s limits")'),
('fig.suptitle(title + ": six readings of the voxels (dots), paper and tolerance (band)")','ax[0].legend(fontsize=6)\n    fig.suptitle(title + ": readings of the voxels (dots), paper and tolerance (band)")'),
('''v = t[(t.seed == 0) & (t.baseline == "single") & (t.counting == HOW[0]) & (t.voxels == "all")]
fig, ax = plt.subplots(figsize=(5, 3))
for i, (m_, col) in enumerate([("concordant", GREEN), ("discordant", PURPLE)]):
    ax.bar(np.arange(3) + 0.4 * i - 0.2, v[v.model == m_][["OEF", "CBF", "CBV"]].iloc[0], 0.38, color=col, label=m_)
ax.plot(range(3), [68, 28, 1], "k_", ms=40, label="paper's lower bound")
ax.set_xticks(range(3), ["OEF", "CBF", "CBV"])
ax.set(ylabel="% of explained variance", title="Baseline CMRO2 model")
ax.legend(fontsize=7)
''','''v = t[(t.seed == 0) & (t.baseline == "single") & (t.counting == HOW[0])]
fig, ax = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
for a_, f in zip(ax, ("all", "code's limits")):
    for i, (m_, col) in enumerate([("concordant", GREEN), ("discordant", PURPLE)]):
        a_.bar(np.arange(3) + 0.4 * i - 0.2, v[(v.model == m_) & (v.voxels == f)][["OEF", "CBF", "CBV"]].iloc[0], 0.38, color=col, label=m_)
    for i, b_ in enumerate([61.2, 25.2, 0.9]):
        a_.plot([i - 0.42, i + 0.42], [b_, b_], "k-", lw=1, label="bound of the criterion" if i == 0 else None)
    a_.set_xticks(range(3), ["OEF", "CBF", "CBV"])
    a_.set(title="all voxels" if f == "all" else "CMRO2 up to 350 and OEF up to 1 (code)")
ax[0].set_ylabel("% of explained variance")
ax[1].legend(fontsize=7)
'''),
('''    for (r, k, h), g in GR.items():
        a_, b_ = [v[x]''','''    for (r, k, h), g in GR.items():
        if k and (r, h) != ("single", HOW[0]):     # the other readings under the claim's seed only
            continue
        a_, b_ = [v[x]'''),
('''for key, (cls, *_) in F4.items():
    v = [oef0''','''for key, (cls, *_) in F4.items():
    if key[1] and key[0] != "single":      # five seeds with the single baseline, one with the other
        continue
    v = [oef0'''),
])
import re
for f in ('dev.py','dev2.py'):
    p='/tmp/claude-1001/w/'+f;s=open(p).read().replace('/out/','/out2/').replace("/out'","/out2'");open(p,'w').write(s)
X
python3 $TMPDIR/w/fix1.py; cat > $TMPDIR/w/runp.sh <<'X'
export OPENBLAS_NUM_THREADS=1
W=/tmp/claude-1001/w
$W/v/bin/python -W ignore $W/dev.py ctl.py &
$W/v/bin/python -W ignore $W/dev2.py x "main_b.py+main_e.py:^$|fig5b|fig5c" "main_c.py" "main_b.py+main_d.py:^claim:(fig3|figs4|abs|figs7|figs8|figs6)" "main_b.py+main_e.py:claim:(table|fig2|figs2|tables|fig4|fig5a|fig5d|fig5-)" 2>&1 | grep -v "^[0-9]*setup.* [0-9.]* $"
wait
date -u
X
bash $TMPDIR/w/runp.sh
```

```
setup0 0.0 
sanity 2.6 
finding-control-study-runs 0.1 
claim_figs3d-bold-stable-3min 0.3 
22setup10 0.0 Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev2.py", line 19, in run
    try: exec(compile(code,nm,'exec'),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "22setup10", line 32, in <module>
  File "22setup10", line 8, in native
NameError: name 'nat' is not defined

24setup10 0.0 Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev2.py", line 19, in run
    try: exec(compile(code,nm,'exec'),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "24setup10", line 32, in <module>
  File "24setup10", line 8, in native
NameError: name 'nat' is not defined

[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/out2; cat sanity.txt finding-control* claim_figs3d*.txt | cut -c1-230; cat claim_figs3a*.txt | cut -c1-175 | head -50; grep -v "1,000 voxels" claim_fig2d-cmro2*.txt | cut -c1-190; sed -n 1,80p ../out/sanity.txt | cut -c1-200; ls ../out/sanity.txt; cd ..; sed -n '/tags=sanity/,$p' nb/main_a.py | head -60
```

```
<persisted-output>
Output too large (32.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/bdk4alstc.txt

Preview (first 2KB):
  sub  long_volumes  long_s  events_end_s  listed_calc  used_calc  listed_mem  used_mem  localizer_volumes  mean_fd_mm  voxels  calc_pos  calc_neg  mem_pos
dp007           830   996.0        1980.0            4          2           4         2                400        0.16   39047     27820      1486    18731
dp008           830   996.0        1980.0            4          2           4         2                400        0.12   46114      8784      1623    16100
dp009           830   996.0        1980.0            4          2           4         2                400        0.18   47598      1214      9819     3156
dp010          1650  1980.0        1980.0            4          4           4         4                400        0.29   38430     15589      6383     3765
dp011          1650  1980.0        1980.0            4          4           4         4                400        0.24   34373     10561      7950     3691
dp012          1650  1980.0        1980.0            4          4           4         4                400        0.23   38931     14585     10337     5303
dp013          1650  1980.0        1980.0            4          4           4         4                400        0.24   45670      6722     12035     1468
dp014          1650  1980.0        1980.0            4          4           4         4                400        0.19   39269      8373     12501     7244
dp015          1650  1980.0        1980.0            4          4           4         4                400        0.17   37518     11697     11225     4151
dp016          1650  1980.0        1980.0            4          4           4         4                400        0.15   47729     17953      6592     6987
dp017          1650  1980.0        1980.0         
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'X'
import yaml
d=yaml.safe_load(open('claims/epp-2025.yaml'));print({k:v for k,v in d['paper'].items()} if isinstance(d['paper'],dict) else d['paper'])
X
head -40 claims/epp-2025.yaml | cut -c1-900; ls papers/datasets/ | grep epp; cat papers/datasets/epp-2025.yaml; sed -n 1,70p attempts/fouke-2025-01.yaml | cut -c1-500; grep -n "^findings" -A40 attempts/fouke-2025-01.yaml | cut -c1-400; cat entries/fouke-2025/README.md | head -60; cat entries/fouke-2025/requirements.in; ls questions docs; python3 - <<'X'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'));print(n['metadata'],n['nbformat'],n['nbformat_minor'])
for c in n['cells'][:3]: print(c['cell_type'],c.get('metadata'),''.join(c['source'])[:3500])
print(''.join(n['cells'][-1]['source'])[:2500])
X
```

```
doi:10.1038/s41593-025-02132-9
# Claims for Epp et al. (2025), BOLD signal changes can oppose oxygen metabolism across the
# human cortex, Nature Neuroscience, on OpenNeuro ds004873.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md (pilot-21).
#
# TEXT READ. The version of record, open access, full text as served by PubMed Central
# (PMC13156032, JATS, stored 2026-12-28), with its Results, legends, Discussion and Methods, and
# the Supplementary Information PDF (15 pages: supplementary methods, Table S1, Figures S1 to
# S8). The writer did not view the figures. The checker
# viewed those of the supplement (S1 to S4 and S6 to S8); the main figures were not at hand, and
# what is said of them comes from the text, the legends and the code. The Reporting Summary was not supplied and no claim rests on it.
# The supplement's own methods paragraphs are headed "Fig. S2" and "Fig. S8" but describe
# Figures S3 and S7.
#
# CODE READ. https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit
# 1b22c2cb03bab0d5cf70da6a45c4d720194dc523 (2025-12-12): notebooks for preprocessing, Figures 1
# to 5, Figures S2 and S3, the replication data and Figures S6 to S8, and the qBOLD functions.
# The older notebook of Figure 4 and 5 (F_Fig4) has stored outputs; those of its baseline
[... 747 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results; sed -n '12,175p' $D/bdk4alstc.txt | cut -c1-235
```

```
dp017          1650  1980.0        1980.0            4          4           4         4                400        0.22   36669     14927      9080     4441
dp018          1650  1980.0        1980.0            4          4           4         4                400        0.15   46226     15074     18077     9861
dp019          1650  1980.0        1980.0            4          4           4         4                400        0.17   41963     14291      5725    13182
dp020          1650  1980.0        1980.0            4          4           4         4                400        0.13   36654     12253      6964     7243
dp021          1650  1980.0        1980.0            4          4           4         4                  0        0.19   41287      7021     12742     1438
dp022          1650  1980.0        1980.0            4          4           4         4                400        0.16   38425      8973     10424     9002
dp023          1650  1980.0        1980.0            4          4           4         4                400        0.32   51516     18379     11079    11169
dp024          1650  1980.0        1980.0            4          4           4         4                400        0.18   52833     15562     15969     7023
�PNG

   
IHDR  0   �   T���   :tEXtSoftware Matplotlib version3.11.2, https://matplotlib.org/���    	pHYs  
�  
�fm��  >kIDATx���y\�y�?��� ���HQj��	�Jɚ%�������1�`������A#�
F�Ȓ5BcW����/���ã�S*e�+�y=��qOu��z>�u��\k)��o� """��bCDDD:�

�
60DDD�s����aCDDD:�

�
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "tagged\|tags\|under it\|stated under\|one section per\|Result:" ~/work/encore-registry/encore-registry/docs/protocol.md | cut -c1-300; sed -n 445,553p ~/work/encore-registry/encore-registry/docs/protocol.md
```

```
390:Show each problem in the data with code. Give it a cell of its own, tagged
471:2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
490:   - End with a short conclusion beginning "**Result: ...**". Every sentence
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
  2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/out2/claim_figs3d-bold-stable-3min-0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/epp-2025; sed -n 1,50p epp.py; sed -n 411,482p epp.py; sed -n 548,600p epp.py; sed -n 695,925p epp.py; tail -45 $TMPDIR/w/out/sanity.txt
```

```
"""Loading and measures for Epp et al. (2025) on OpenNeuro ds004873, snapshot 2.0.7.

Everything is read into memory from the pinned S3 object versions that OpenNeuro's API lists
for the snapshot. Nothing is written to disk.

Where the parameters come from
------------------------------
Letters A to I are the shared methods in the opening comment of claims/epp-2025.yaml. "code" is
https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit 1b22c2c, which the
paper links.

- Volumes of each condition: 20 volumes per block after the first 5 or 6 (Methods, PLS analysis;
  the index lists are those of the preprocessing notebook, cells 15 and 19).
- CBF / 0.75, CMRO2 and OEF formulas, R2' from BOLD (equation 4): methods D and E, preprocessing
  notebook cell 23.
- T2 space to MNI: FLIRT matrix (T2 to T1w, trilinear onto the 1 mm T1w grid), then the fMRIPrep
  transform (linear), as in preprocessing notebook cell 27. `Warp` repeats these two steps at the
  voxels of the group mask only.
- Mean-centred PLS: the arithmetic of the pyls package (github.com/rmarkello/pyls) for one group and
  two conditions, where it reduces to the mean paired difference (see `PLS`).
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/epp-2025; sed -n 927,992p epp.py; cd $TMPDIR/w; cat nb/main_b.py | sed -n 1,32p; sed -n 1,60p nb/main_c.py; sed -n 205,262p nb/main_c.py; ls ~/work/encore-registry/encore-registry/questions | grep fouke; sed -n 1,40p ~/work/encore-registry/encore-registry/questions/README.md
```

```
def to_ants(a, aff):
    import ants
    z = np.linalg.norm(aff[:3, :3], axis=0)
    f = np.diag([-1.0, -1.0, 1.0])
    return ants.from_numpy(np.nan_to_num(np.asarray(a, np.float32)), origin=list(f @ aff[:3, 3]),
                           spacing=list(z), direction=f @ aff[:3, :3] / z)


def load_replication(sub, grid):
    """Maps of one replication subject (own low-resolution space, as deposited) at the group mask's
    voxels. The dataset holds no T1w-to-MNI transform for these subjects: the raw T1w image is
    registered to the dataset's MNI152 2 mm template with ANTs (rigid, affine, SyN), the
    low-resolution T1w to the raw one with a rigid transform, and both are applied in one linear
    interpolation. sub-r079's raw T1w cannot be read, so its low-resolution T1w goes straight to MNI."""
    import ants
    t0 = time.time()
    b = f"derivatives/sub-{sub}/"
    q = b + f"qmri/sub-{sub}_task-"
    M, maff, _ = nii("derivatives/MNI152_T1_2mm.nii.gz")
    fixed = to_ants(M, maff)
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n -i "version" docs/archives/openneuro.md | head -20; grep -n "2\.0\.\|snapshot" claims/epp-2025.yaml | head; python3 - <<'X'
import json,urllib.request
q='{dataset(id:"ds004873"){latestSnapshot{tag} snapshots{tag created} } snapshot(datasetId:"ds004873",tag:"2.0.7"){description{Name DatasetDOI} created}}'
r=urllib.request.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json'})
print(urllib.request.urlopen(r,timeout=60).read().decode())
X
python3 - <<'X'
import json,re
t=open('/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628.jsonl').read()
for m in list(re.finditer(r'[^"\\]{0,200}2\.0\.7[^"\\]{0,200}',t))[:14]: print('-',m.group(0)[:400])
X
sed -n '/^# %% tags=sanity/,/^# %% tags=finding-replication-r2/p' $TMPDIR/w/nb/main_a.py; ls paper* -d; ls paper | head; grep -n -i "ds004873\|openneuro" -r paper 2>/dev/null | cut -c1-300 | head -5
```

```
20:- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
25:  `published_version` in the target list and pins it. Record the tag under
26:  `dataset: version` and the snapshot DOI under `dataset: doi`. The draft
27:  can change, and so can the bucket's unversioned keys, which hold the latest
41:  an S3 object version in the public bucket `openneuro.org` (us-east-1),
42:  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
49:  version, and read only what a claim needs (`mne` reads EDF and BDF headers,
53:  `anon=True` and `version_aware=True` reads the same object versions, and
{"data":{"dataset":{"latestSnapshot":{"tag":"2.0.7"},"snapshots":[{"tag":"1.0.0","created":"2023-12-08T17:19:09.000Z"},{"tag":"1.0.1","created":"2023-12-12T09:57:36.000Z"},{"tag":"1.0.2","created":"2023-12-12T10:40:29.000Z"},{"tag":"1.0.3","created":"2023-12-12T11:42:08.000Z"},{"tag":"1.0.4","created":"2023-12-18T16:43:54.000Z"},{"tag":"2.0.0","created":"2024-01-29T16:30:52.000Z"},{"tag":"2.0.1","created":"2024-02-23T12:24:11.000Z"},{"tag":"2.0.2","created":"2024-07-04T16:09:24.000Z"},{"tag":"2.0.3","created":"2024-10-04T11:27:11.000Z"},{"tag":"2.0.4","created":"2025-02-18T15:11:25.000Z"},{"tag":"2.0.5","created":"2025-02-20T10:13:20.000Z"},{"tag":"2.0.6","created":"2025-02-24T15:54:44.000Z"},{"tag":"2.0.7","created":"2026-04-01T13:53:32.000Z"}]},"snapshot":{"description":{"Name":"BOLD signal changes can oppose oxygen metabolism across the human cortex","DatasetDOI":"doi:10.18112/openneuro.ds004873.v2.0.7"},"created":"2026-04-01T13:53:32.000Z"}},"extensions":{"openneuro":{"version":"5.14.0"}}}

- , step 1.6). Read the files of the pinned snapshot (2.0.7, DOI 10.18112/openneuro.ds004873.v2.0.7) anonymously, as docs/archives/openneuro.md says: list them by POSTing to https://openneuro.org/crn/graphql the query snapshot(datasetId: 
- 2.0.7
- , step 1.6). Read the files of the pinned snapshot (2.0.7, DOI 10.18112/openneuro.ds004873.v2.0.7) anonymously, as docs
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/out2; for f in concordant discordant; do echo $f; grep -E "^ *(single|voxelwise)" claim_fig5-baseline-regression-$f.txt | head -0; done; cd ..; cat > t2.py <<'X'
# which seeds satisfy each criterion for the claims where only seed 0 is printed
exec(open('/tmp/claude-1001/w/dev2.py').read().split("pids=[]")[0].replace("sys.argv[1]","'x'"))
src=rd('main_e.py').split('# %% tags=')
for i,c in enumerate(src):
    h,_,b=c.partition('\n')
    if h=='' and any(x in b for x in ('def groups','def baseline_model','def task_lists','TR = {')):
        exec(b,ns)
exec('''
from collections import defaultdict
E1 = [(0.91, 0.091), (139.9, 13.99), (321.1, 32.11), (3.3, 0.33), (0.4, 0.05)]
E2 = [(0.91, 0.091), (128.1, 12.81), (309.2, 30.92), (3.2, 0.32), (1.3, 0.13)]
for n_,E in (("concordant",E1),("discordant",E2)):
    ok=defaultdict(list)
    for key,q in REG5.items():
        if key[5]==n_:
            v=[q["r2"],q["b0"],q["b"]["OEF"],q["b"]["CBF"],q["b"]["CBV"]]
            if all(within(a,*e)=="in" for a,e in zip(v,E)): ok[key[1]].append((key[0][0],key[2][:3],key[3][:4],key[4],[round(float(x),3) for x in v]))
    for k in range(5): print(n_,k,len(ok[k]),ok[k][:2])
dom=defaultdict(list)
for key in REG5:
    if key[5]=="concordant":
        a,b=REG5[key]["share"],REG5[(*key[:5],"discordant")]["share"]
        if all(x["OEF"]>61.2 and x["CBF"]>25.2 and x["CBV"]>.9 for x in (a,b)): dom[key[1]].append(key)
print({k:len(v) for k,v in dom.items()})
for col,ec,ed in ((1,(.87,.087),(.48,.048)),(2,(-.41,.041),(.6,.06))):
    d=defaultdict(int)
    for key,v in TL.items():
        r=[np.corrcoef(v[n_][:,0],v[n_][:,col])[0,1] for n_ in GN[:2]]
        d[key[1]]+= within(r[0],*ec)=="in" and within(r[1],*ed)=="in"
    print(col,dict(d))
EXc=[(0.86, 0.086), (87, 8.7), (16, 1.6), (2.6, 0.26), (0.83, 0.083), (0.86, 0.086)]; EXd=[(0.84, 0.084), (42, 4.2), (58, 5.8), (1.2, 0.12), (1.1, 0.11), (0.88, 0.088)]
for n_,E in (("concordant",EXc),("discordant",EXd)):
    print(n_,max(sum(within(a,*e)=="in" for a,e in zip([q["r2"],q["share"]["CBF"],q["share"]["OEF"],q["b0"],q["b"]["OEF"],q["b"]["CBF"]],E)) for key,q in TR.items() if key[-1]==n_), {k[1]:round(float(q["share"]["OEF"]),1) for k,q in TR.items() if k[-1]==n_ and k[0]=="single" and k[2]=="40" and k[3]=="none"})
''',ns)
X
OPENBLAS_NUM_THREADS=4 v/bin/python -W ignore t2.py; for s in 0 1 2 3 4; do grep -E "^(   single|voxelwise) +$s " out2/claim_fig5b*.txt; done; grep -E "^ *(single|voxelwise) " out2/claim_fig5c-ext*.txt | cut -c1-200; grep "^voxelwise\|^   single" out2/claim_fig5a-task*.txt
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n 40,135p claims/epp-2025.yaml | cut -c1-1200; grep -n "high-pass\|highpass\|nuisance\|confound\|framewise" paper/*.txt | cut -c1-900 | head
```

```
concordant
discordant
9setup0 7.6 
9setup2 40.2 
concordant 0 4 [('s', '(a)', 'code', '1/0.75', [0.906, 139.104, 318.953, 3.311, 0.394]), ('s', '(a)', 'code', '1.25', [0.906, 130.41, 299.018, 3.311, 0.369])]
concordant 1 6 [('s', '(a)', 'code', '1/0.75', [0.907, 139.267, 319.967, 3.32, 0.432]), ('s', '(a)', 'code', '1.25', [0.907, 130.562, 299.969, 3.32, 0.405])]
concordant 2 6 [('s', '(a)', 'code', '1/0.75', [0.907, 139.173, 320.131, 3.323, 0.441]), ('s', '(a)', 'code', '1.25', [0.907, 130.475, 300.123, 3.323, 0.413])]
concordant 3 5 [('s', '(a)', 'code', '1/0.75', [0.907, 139.024, 319.04, 3.315, 0.388]), ('s', '(a)', 'code', '1.25', [0.907, 130.335, 299.1, 3.315, 0.364])]
concordant 4 5 [('s', '(a)', 'code', '1/0.75', [0.906, 139.064, 318.649, 3.309, 0.381]), ('s', '(a)', 'code', '1.25', [0.906, 130.373, 298.734, 3.309, 0.357])]
discordant 0 8 [('s', '(b)', 'code', '1.25', [0.909, 120.539, 288.725, 3.219, 1.394]), ('s', '(c)', 'code', '1/0.75', [0.912, 129.647, 305.916, 3.264, 1.425])]
discordant 1 11 [('s', '(a)', 'code', '1.25', [0.909, 119.631, 288.969, 3.23, 1.37]), ('s', '(b)', 'code', '1/0.75', [0.909, 128.565, 308.023, 3.227, 1.393])]
discordant 2 11 [('s', '(a)', 'code', '1.25', [0.908, 119.52, 288.352, 3.227, 1.393]), ('s', '(b)', 'code', '1/0.75', [0.908, 128.451, 307.379, 3.223, 1.415])]
discordant 3 8 [('s', '(b)', 'code', '1.25', [0.909, 120.422, 288.552, 3.221, 1.39]), ('s', '(c)', 'code', '1/0.75', [0.911, 129.581, 305.769, 3.269, 1.423])]
discordant 4 8 [('s', '(b)', 'code', '1.25', [0.909, 120.563, 288.957, 3.224, 1.397]), ('s', '(c)', 'code', '1.25', [0.912, 121.597, 287.108, 3.271, 1.341])]
{0: 12, 1: 12, 2: 12, 3: 12, 4: 12}
1 {0: 4, 1: 5, 2: 4, 3: 4, 4: 5}
2 {0: 8, 1: 8, 2: 8, 3: 8, 4: 8}
concordant 4 {0: 12.1, 1: 12.3, 2: 12.2, 3: 12.2, 4: 12.2}
discordant 5 {0: 56.6, 1: 56.5, 2: 56.5, 3: 56.6, 4: 56.5}
   single     0     (a) joined lists         -3.74       -3.89  2.6e-13         -4.92       -5.21 1.02e-07          1.73        1.73 5.83e-06
[... 86 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/spec.py <<'E'
# (claim id, outcome, measured, notes used as Result and as record notes, deviations, flags)
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
D67 = ("sub-p067 has no preprocessed BOLD in the dataset. Its BOLD change is derived from its stored CALC R2' by the code's "
       "equation 4, and it is left out of analyses that need signal levels or a first-level GLM.")
D51 = ("The MNI BOLD file of sub-p051 is cut short, so its MNI values come from its T2-space series, warped with the code's two steps.")
LOW = "Voxels whose baseline BOLD signal is below 10% of the subject's median have no usable percent change and are left out."
BOLD = [D67, D51, LOW]
SEMI = ("Semi CMRO2 is the stored map where the dataset holds one (CALC and MEM against CTRL) and is computed with the code's "
        "formula for CALC against REST and for sub-p020's CALC, which are not stored.")
GM = ("Grey matter maps in T2 space are missing for 17 subjects and were segmented here from the T2 map and the fitted T2-to-T1w "
      "matrix, at a threshold set on the 23 stored maps.")
NEG = ("The stored first-level z maps have no negative values, so the negative masks come from a first-level GLM run here on the "
       "stored preprocessed BOLD (6 mm smoothing, 100 s high-pass, motion and displacement estimated from the raw series, CSF, WM and "
       "dvars), as the fMRIPrep confounds are not in the dataset.")
EV = "sub-p028 has no events file and takes the block order that the other subjects with four conditions share."
REP = ("The dataset holds no T1w-to-MNI transform for these subjects. They were registered here with ANTs (SyN) to the dataset's MNI "
       "template. The paper analysed them after its own normalisation.")
R76 = ("The BOLD file of sub-r076 is cut short after 180 of 400 volumes, so its CALC change is the deposited percent-change map; "
       "sub-r079's raw T1w cannot be read and its low-resolution T1w was registered.")
S5 = "The five seeds give the same outcome."
C = []
def c(i, o, m, n, d=(), **k): C.append((i, o, m, " ".join(n.split()), list(d), k))

c("table1-gm-baseline-values", R, [5.45, 4.86, 0.39, 44.2, 127.4], """With the code's CBF scaling (1/0.75) and its average over
subject-condition values, R2' is 5.45 per s, CBV 4.86%, OEF 0.391, CBF 44.2 ml/100g/min and CMRO2 127.4 umol/100g/min, all within
tolerance. The other three readings are within tolerance too; the Methods' factor of 1.25 gives CBF 41.4 and CMRO2 119.5.""", [GM])
c("fig2a-pls-first-latent-variable", P, None, """BOLD (both baselines), CBF, T2* and CMRO2 have P < 0.001 (0.00033 to 0.00067 over
five seeds). CBV, with 10 subjects, has P = 0.049 (0.046 to 0.051 over five seeds), not below 0.001. All 1,024 exchanges of the 10 subjects
give P = 0.0488, and 10 subjects cannot give a P below 0.002, so the paper's P < 0.001 for CBV cannot come from the exchange of
conditions within subjects that is used here.""", BOLD + ["pyls is replaced by the same arithmetic written out for one group and two conditions."])
c("fig2b-calc-positive-canonical", R, [0.359, 6.5, 3.07, 2.12], """In the CALC-positive mask BOLD rises by 0.359%, CBF by 6.50% and
CMRO2 by 3.07%, and the ratio of the medians is 2.12, all within tolerance (single baseline; the voxelwise baseline gives 0.362, 6.53,
3.07 and 2.13). The median of the voxels' own ratios is 1.11, outside tolerance, so the printed 2.1 is the ratio of the
medians. """ + S5, BOLD)
c("fig2b-calc-negative-near-zero", R, [-0.262, 73.1], """BOLD falls by 0.262%, 73.1% of the positive amplitude, both within tolerance.
CBF changes by -0.86% and CMRO2 by +0.49%, both inside 1% of zero; the panel of Fig. S1a prints -0.83% and +0.43%. The voxelwise
baseline gives -0.255%, 70.5%, -0.86% and +0.57%. """ + S5, BOLD)
c("fig2c-native-calc-positive", R, [0.723, 7.64, 2.93, 5.37, 6.75], """In the stored first-level masks, 39 subjects, the median
over subjects is +0.723% for BOLD, +7.64% or 2.93 ml/100g/min for CBF (P = 4.7e-08) and +5.37% or 6.75 umol/100g/min for CMRO2
(P = 2.0e-05), all within tolerance with the code's 1/0.75 scaling and the signal taken over the mask first. Masks from the GLM run
here give the same percent changes but 3.93 ml and 4.99 umol, outside tolerance.""", [GM,
 "39 subjects, as sub-p067 has no preprocessed BOLD and no first-level map.",
 "The stored first-level maps of sub-p030, p033, p048 and p064 do not match the BOLD of the same subjects; they are used as stored."])
c("fig2c-native-calc-negative-none", P, [-0.415], """CBF changes by -1.15% (P = 0.17) and CMRO2 by +0.79% (P = 0.74), neither
significant, but OEF rises by 1.48% with P = 0.019, so one of the three absences fails. Stricter masks (z below -3.1 and -4)
give the same pattern, with P = 0.007 and 0.003 for OEF. BOLD falls by 0.415% with the signal taken over the mask first and by 0.370% per
voxel, the second within tolerance. The criterion names all three P values for reproduced, and CBF or CMRO2 for not reproduced; a
failure of OEF alone is recorded as partial.""", [GM, NEG, EV, "39 subjects, as sub-p067 has no preprocessed BOLD."])
c("fig2c-no-negative-cbv-t2star", N, None, """T2* falls in the CALC-negative masks by 0.41% (29 of 39 subjects, P = 0.0007),
so the absence does not hold for T2*. CBV falls by 1.77% in the 9 subjects with a mask and two contrast scans (8 of 9, P = 0.11). The
T2* fall is also there at stricter thresholds (P = 0.0014 and 0.0010). In the 23 subjects whose stored first-level map agrees with
the one computed here, P = 0.064.""", [GM, NEG, EV, "39 subjects for T2* and 9 for CBV, as sub-p067 has no preprocessed BOLD."])
c("tables1-oef-falls-calc-positive", R, [-0.0119, -3.23], """OEF falls by 0.0119 or 3.23% (median over 39 subjects, t = -8.13,
P = 7.7e-10), both within tolerance. The mean gives 0.0124 and 3.44%, also within. Masks from the GLM run here give 3.56%.""", [GM,
 "39 subjects, as sub-p067 has no preprocessed BOLD and no first-level map."])
c("fig2d-cluster-counts", N, [11, 7], """No reading gives 8 positive and 9 negative clusters. With the code's sizes the map has 13
positive and 8 negative regions (single baseline) or 14 and 9 (voxelwise); joining neighbours of one network leaves 11 and 7, or 11
and 8. Over the five seeds the joined counts are 11 positive and 6 to 9 negative. With 1,000 voxels, as the Methods say, 3
positive and no negative regions remain. The regions do not match the code's list of 12 and 11, so its fusion by eye cannot be
applied.""", BOLD + ["Fragments are joined by a rule (same dominant Yeo network, within 6 mm), as the paper fused them by eye."])
c("fig2d-cmro2-in-clusters", P, [45, 1], """With the code's baseline and sizes and joined regions, CMRO2 rises significantly in 5 of
11 positive clusters (45%, within tolerance of half) and falls significantly in 1 of 7 negative clusters, a cluster in the VAN whose
interval ends at -0.06%. So one of the two parts holds. Over the five seeds the share is 45, 36, 36, 27 and 36% and the falls are 1 each
time, so the other four seeds give not reproduced. With the voxelwise baseline the share is 45% under every seed and the falls are
0, 0, 1, 1 and 1.""", BOLD + ["The clusters are not the paper's eight and nine (see fig2d-cluster-counts)."], seed_sensitive=True)
c("fig2d-auditory-clusters-opposed", P, None, """One negative BOLD cluster lies in auditory cortex on each side. On the left CMRO2
rises by 10.6% (95% interval 5.6 to 14.2) where BOLD falls by 0.22%. On the right it rises by 4.3%, with an interval of -0.4 to 10.5
that includes zero under the claim's seed. Under the other four seeds, and under all five with the voxelwise baseline, both
intervals exclude zero, which would be reproduced.""", BOLD + ["Auditory clusters are those of the somatomotor network with more than 30% of their voxels in a box around Heschl's gyrus and the planum temporale."],
  seed_sensitive=True)
c("figs1-glm-masks-confirm", N, [-0.253, -0.379, -3.07, -2.7], """In the GLM's negative mask (family-wise error 0.05, one-sided) CMRO2
changes by -0.04% against CTRL, near zero, but CBF by -1.38%, beyond the 1% the criterion allows; the paper's panel has -0.02% and -0.71%. A
permutation threshold gives -1.12% (-1.11 to -1.14 over five seeds) and a two-sided test -1.46%. BOLD falls by 0.253% against
CTRL and 0.379% against REST, where CBF changes by -3.07% and CMRO2 by -2.70%, all further from zero than printed. The masks here are
stricter than the paper's values suggest, as its GLM falls of BOLD are smaller than those of its PLS mask.""", [D51, NEG, EV,
 "39 subjects against CTRL, as sub-p067 has no preprocessed BOLD.",
 "The paper names neither the level nor the kind of its family-wise correction. Level 0.05 with Bonferroni (one- and two-sided) and with sign-flip permutations were run; none changes the outcome."])
c("figs2c-calc-rest-positive", P, [1.04, 10.1, 6.4], """In the stored CALC-positive masks BOLD rises by 1.04%, CBF by 10.1%
(P = 9.5e-08) and CMRO2 by 6.40% (P = 4.6e-06) against REST, all within tolerance, and all four measures change more than against
CTRL. In the negative masks the comparison fails for T2* (-0.32% against REST, -0.41% against CTRL) and for CMRO2, where neither change
is a clear fall (-0.15% and +0.79%). The first sentence of the claim holds in full and the second only for the positive masks. The
criterion's wording for partial asks for the comparison too, a case it does not foresee; partial is recorded because the numbers
and tests hold.""", [GM, NEG, EV])
c("figs2c-calc-rest-negative-none", R, None, """In CALC-negative masks against REST, CBF changes by -1.60% (P = 0.076) and CMRO2 by
-0.15% (P = 0.41), neither significant at 0.05. In stricter masks the fall of CBF is significant (P = 0.036 at z below -3.1, 0.012
at -4) and CMRO2 is not. Table S1 gives -2.6% and -0.9%.""", [GM, NEG, EV])
c("figs2-pls-other-contrasts", R, None, """All seven analyses have P = 0.00033, the smallest value that 3,000 permutations give,
under each of five seeds: BOLD in CALC against REST and in MEM against CTRL with both baselines, and CBF, CMRO2 and T2* in MEM against
CTRL.""".replace("seeds: BOLD", "seeds. They are BOLD"), [D51, LOW, EV])
c("figs2g-mem-positive", R, [0.525, 6.0, 5.32], """In the stored MEM-positive masks BOLD rises by 0.525%, CBF by 6.00% (P = 4.0e-07)
and CMRO2 by 5.32% (P = 0.00016), all within tolerance (median over 30 subjects). The mean over subjects gives CBF 7.24%, and masks from
the GLM run here 0.590, 6.39 and 6.33%, which are outside.""", [GM, EV])
c("figs2g-mem-negative-none", R, [-0.354], """In MEM-negative masks CBF changes by -1.45% (P = 0.25) and CMRO2 by -0.26%
(P = 0.81), neither significant, also at stricter thresholds (smallest P 0.055). BOLD falls by 0.354% per voxel, within tolerance,
and by 0.404% with the signal taken over the mask first.""", [GM, NEG, EV])
c("figs5-semiquantitative-calc-negative", P, [1.2, 0.75, 0.49, -1.42], """Both BOLD-informed CMRO2 changes are above zero, +1.20%
against CTRL and +0.75% against REST, so they show no decrease. The second is within tolerance and the first is not. The full
approach gives +0.49% against CTRL, within tolerance, and -1.42% against REST, which matches the -1.46% in the legend of Fig. S1 and
not the -0.6% printed here. In the GLM's mask the full values are -0.04% and -2.70%. """ + S5, BOLD + [SEMI])
c("figs2h-conjunction-voxels", P, [0.32, 5.93, 4.54, -0.33, -0.43, 1.53], """In 958 voxels that are MEM-positive and CALC-negative, MEM
raises BOLD by 0.32%, CBF by 5.93% and CMRO2 by 4.54%, and CALC changes them by -0.33%, -0.43% and +1.53% (semi CMRO2, 30
subjects). Four of the six values are within tolerance; CMRO2 in MEM and BOLD in CALC are outside. The pattern of the claim holds,
with CBF above CMRO2 in MEM and a CMRO2 rise with almost no CBF change in CALC. With full CMRO2 the CALC rise is absent (-0.20%).
Three or four values are within tolerance over the seeds.""", BOLD[1:] + [SEMI, EV])
c("figs2f-mem-positive-in-dmn", R, [54.7], """Of the MEM-positive voxels in a network, 54.7% lie in the DMN (53.5 to 54.8% over
seeds and baselines), within tolerance and more than half; the DMN holds about a quarter of the whole mask. The median CALC change of BOLD
over DMN voxels is -0.191%. """ + S5, BOLD + [EV])
c("figs3a-cbf-peak-range", R, [-10.1, 28.5], """The median CBF change at the peaks runs from -10.1% to +28.5% (27.8 to 30.9 at the
top over five seeds). Both match the legend's -10.5 and +29.5; only the upper one matches the text's -9 and +27. The n-ratio is higher at
positive than at negative peaks when regions are averaged by the median (1.54 and 1.24, in this order under every seed) or with spheres of 5 mm
diameter, and lower with the code's mean (1.59 and 1.75), which a few regions with small CMRO2 changes drive.""",
 [SEMI, "Peaks are the maximum of each cluster of more than 100 voxels, found here and not with atlasreader."])
c("figs3b-negative-cbf-pattern-pet", R, None, """CBF falls at 8 of the 13 decrease peaks of Shulman et al. that lie in the mask
(median change within 10 mm or 6 mm, CALC against REST), which is most of them. This is weak evidence. At random places in the mask 4.7
of 13 are below zero on average, and 8 or more in 5.1% of 2,000 draws.""", ["The paper compares by eye with a reprinted figure. Assumed here, as the criterion allows, that the pattern matches when CBF falls at most of the published PET decrease peaks.",
 "The peaks are those reprinted in Table 1 of Raichle et al. (2001), moved from Talairach to MNI space with Lancaster's transform."], assumed=True)
c("figs3b-cbf-decreases-more-localized", R, None, """Negative CBF voxels number 4,024 and negative BOLD voxels 7,825 in the
whole mask, and 2,538 and 5,204 in the DMN (CALC against REST, BSR below -2, clusters of more than 30 voxels). The order is the same
with the voxelwise baseline. """ + S5, [D51, LOW, EV])
c("figs3c-oef-homogeneity-pet", P, None, """REST OEF over grey matter voxels is 0.411 on average, in agreement with the 0.40 +- 0.07 of
Hyder et al. Its regional spread is larger than their statement that regions lie within 5% of the grey matter mean. The visual
network is 14 to 15% above the mean and the ventral attention network 9 to 10% below; the other networks are within 5%. Of 321 Glasser regions
23% lie within 5% of the mean and 42% within 10%.""", ["The paper gives no number or test. Assumed here, as the criterion suggests, that agreement means the same mean and a regional spread like the one Hyder et al. print."], assumed=True)
c("figs3e-cbf-stable-6min", R, None, """In every area and condition the mean CBF of the second half of the pCASL run is within 3.4%
of that of the first half (38 subjects at most; the largest difference is in CALC-negative areas during CALC in the 30 subjects, -3.4%,
P = 0.015). Over the whole run the linear drift is at most 5.7%.""", [GM, NEG,
 "The dataset does not say how the volumes of a pCASL series are ordered. Assumed from the images themselves, 39 control then 39 label volumes, the first of each set being the proton-density image.",
 "No pCASL series is stored for sub-p020, and that of sub-p049 in CALC cannot be used.",
 "Each series is moved onto the stored CBF map by a translation; motion correction within the run is not applied.",
 "sub-p031's control and rest proton-density images are one file; they are not used here."], assumed=True)
c("fig3c-discordant-shares-calc", P, [23.9, 61.6], """Discordant voxels are 23.9% of the positive and 61.6% of the negative BOLD
voxels. The negative share is within tolerance of 66% and the positive one is below the 31% of the paper. The voxelwise baseline
gives 23.6 and 62.2%, full CMRO2 27.7 and 53.8%. """ + S5, BOLD + [SEMI])
c("fig3c-discordant-share-dmn", R, None, """In the DMN 59.9% of the negative voxels are discordant against 61.6% in the whole
cortex, 2.8% lower in relative terms and inside the 10% taken as similar. """ + S5, BOLD + [SEMI])
c("fig3c-no-amplitude-preference", P, None, """The quartiles hold 27.5, 25.6, 25.0 and 21.9% of the discordant positive voxels and
25.8, 26.1, 26.4 and 21.8% of the negative ones. Discordant voxels are in every quartile and no count is more than 1.3 times another,
but the highest quartile falls below 22.5% for both signs. """ + S5, BOLD + [SEMI])
c("fig3c-no-spatial-preference", R, None, """Discordant voxels occur in every network and in both hemispheres (437 or more in each
network and hemisphere). Their share is not alike. Over all significant voxels it is about 60% in the somatomotor and default mode
networks and 19 to 33% in the visual, dorsal attention and frontoparietal ones, which follows from where BOLD is negative. """ + S5, BOLD + [SEMI])
c("figs4-discordant-shares-other-contrasts", P, [32.8, 55.8, 7.4, 43.5], """For CALC against REST 32.8% of the positive and 55.8% of
the negative voxels are discordant, both within tolerance. For MEM against CTRL the shares are 7.4 and 43.5%, both below the paper's 12 and
54%. With full CMRO2 none of the four is within tolerance. """ + S5, [D51, LOW, SEMI, EV])
c("abstract-forty-percent-discordant", R, [37.4], """Of all significant voxels of CALC against CTRL 37.4% are discordant, reading (a), within
tolerance of 40%. Pooled over CALC and MEM the share is 32.7%, and the mean of the three contrasts 33.4%, both outside. """ + S5, BOLD + [SEMI, EV])
c("fig3d-concordant-n-ratios", P, [1.64, 1.35], """Concordant voxels have n-ratios of 1.64 when BOLD rises and 1.35 when it falls
(median of the voxels' ratios), or 1.72 and 1.51 as ratios of the medians. All exceed 1. The positive value is below tolerance under both
readings, and the negative one is within it only as a ratio of the medians. """ + S5, BOLD + [SEMI])
c("fig3d-discordant-small-cbf", R, None, """In the direction of BOLD, CBF changes by 1.59% in discordant and 7.81% in concordant
positive voxels, and by -1.24% and 3.50% in negative ones. The BOLD medians of discordant voxels are 93% and 94% of those of
concordant voxels. """ + S5, BOLD + [SEMI])
c("figs6-replication-discordant", N, [34.5, 51.9], """Without the code's 60% limit, 34.5% of the positive and 51.9% of the negative
voxels are discordant, both outside 40 +- 4. With the limit they are 36.1 and 48.2%, the first just inside. The shares depend on
single subjects; leaving one out moves them over 28.8 to 42.7% and 45.0 to 59.5%. """ + S5, [REP, R76,
 "The CALC and CTRL CMRO2 and semi CMRO2 maps are used as deposited."])
c("figs6-replication-n-ratios", P, [1.57, 1.32], """Concordant voxels have n-ratios of 1.57 (positive) and 1.32 (negative), or 1.76
and 1.45 as ratios of the medians. Both exceed 1 and the positive one is within tolerance; the negative one is above it under
every reading. """ + S5, [REP, R76])
c("figs6-replication-small-cbf", R, None, """In the direction of BOLD, CBF changes by 0.88% in discordant and 9.60% in concordant
positive voxels, and by -3.35% and 5.85% in negative ones. """ + S5, [REP, R76])
c("figs6-replication-pls", R, None, """The first latent variable has P = 0.031 for CBF (0.027 to 0.033 over five seeds) and
P = 0.071 for full CMRO2 (0.060 to 0.075). All 1,024 exchanges give 0.031 and 0.072, so the result does not hang on the seed. With
2,000 permutations the values are 0.032 and 0.070.""", [REP, "Voxels outside a subject's slab are zero in that subject."])
c("figs7-davis-parameters", R, [0.374, 11.4], """The fit over the medians of 360 Glasser regions gives alpha 0.374 (0.381 with the
Methods' CBF scaling), and M is 11.4% on average (8.9 to 13.3 over the 40 subjects). Both are within tolerance.""", [GM,
 "Regions are formed from the maps in MNI space, with the native-space exclusions carried over, as no native-space atlas is stored."])
c("figs7-davis-discordant", R, [38.6, 69.3], """With CMRO2 from the Davis model (alpha 0.38, each subject's own M) 38.6% of the positive and
69.3% of the negative voxels are discordant, both within tolerance. Alphas of 0.30 to 0.46 give 35.3 to 41.8% and 67.3 to 71.6%. The
two models class 79.4% of the voxels alike. """ + S5, BOLD + ["The maps use alpha 0.38, the nearest to the fitted 0.374 of five values computed."])
c("fig3b-positive-voxels-above-unity", R, None, """Of the voxels with a positive BOLD change 81.1% lie above the line of slope 1, and 39.2% of
those with a negative change (semi CMRO2). Inside the PLS mask the shares are 91.6 and 19.6%. With full CMRO2 they are 72.5 and 50.5%.""", BOLD + [SEMI])
c("figs8-control-masks", P, None, """Two of the three masks give both shares inside the accepted range. The CMRO2 mask (full) gives
10.4 and 79.0%, and the BOLD mask without voxels of high R2' and CBV 22.2 and 64.3%. In the CBF mask 67.3% of the negative voxels
are discordant, but only 6.9% of the positive ones, below 9.9%. With a mask of semi CMRO2 the shares are 4.9 and 87.5%. """ + S5, BOLD + [SEMI])
c("fig4a-voxel-classes", N, [41.5, 45.9, 12.6], """Of 3,679 voxels with opposite BOLD signs in the two tasks, 41.5% are mixed, 45.9%
concordant only and 12.6% discordant only. None is within tolerance, and mixed voxels are not the largest class. This takes both
directions, as the legend and the code do; the paper counts 4,076 voxels. With the MEM-positive and CALC-negative voxels alone, 958 of
them, the shares are 63.6, 34.6 and 1.9%, where mixed is the largest and discordant only the smallest class. """ + S5, [D51, LOW, SEMI, EV,
 "Two readings differ. The one that the legend, the code and the paper's voxel count support (both directions) is assumed; the other would be partially reproduced."], assumed=True)
c("fig4b-voxel-class-location", N, None, """Mixed voxels lie mostly in the DMN (40% of those in a network), as stated. Concordant only
voxels are most frequent in the dorsal attention network, with 20% in the DMN, and so are discordant only voxels, of which none is in the
ventral attention network. One of the three parts holds. With MEM-positive and CALC-negative voxels alone two hold, as the DMN is the largest
for all three classes. """ + S5, [D51, LOW, SEMI, EV,
 "As in fig4a-voxel-classes, both directions are assumed; the other reading would be partially reproduced."], assumed=True)
c("fig4b-concordant-only-canonical", R, [1.73, 1.53], """Concordant only voxels have n-ratios of 1.73 when BOLD rises (CBF +7.37%, CMRO2
+4.25%) and 1.53 when it falls (-3.32% and -2.17%), as ratios of the medians, both within 0.5 of 2. The median of the voxels' ratios
gives 1.60 and 1.42, the second outside. """ + S5, [D51, LOW, SEMI, EV])
c("fig4b-discordant-only-not-canonical", R, None, """In discordant only voxels CBF changes in the direction of BOLD by 0.21% when it
rises and 0.45% when it falls, against 7.37 and 3.32% in concordant only voxels. The n-ratios are -0.05 and -0.26, below 1. All other
readings agree. """ + S5, [D51, LOW, SEMI, EV])
c("fig4b-mixed-voxels-cbf", R, None, """When BOLD rises, mixed voxels have CBF +5.36% and CMRO2 +2.92%, an n-ratio of 1.83 (1.21 as the
median of ratios). When it falls, CBF changes by -0.60% in the median and 0.10% in the mean, with a corrected P of 0.26 (0.23 to
0.39 over five seeds). With MEM-positive and CALC-negative voxels alone CBF rises by 1.85% when BOLD falls (P = 6e-38), so the
absence depends on taking both directions.""", [D51, LOW, SEMI, EV, "Both directions are assumed, as in fig4a-voxel-classes; the other reading would be partially reproduced."], assumed=True)
c("fig4b-mixed-voxels-cmro2-rises", P, None, """CMRO2 rises in mixed voxels when BOLD rises (+2.92%) and when it falls (+1.28%), both with
corrected P below 1e-80, but the second is 44% of the first and not similar in size. The closest reading reaches 85%. The two kinds of
mixed voxels differ. Those discordant when BOLD falls have +4.30 and +2.45%, and those discordant when it rises -2.25 and -1.44%. """ + S5, [D51, LOW, SEMI, EV])
c("fig4c-baseline-oef-order", R, None, """Baseline OEF is 0.406 in concordant only, 0.357 in mixed and 0.289 in discordant only voxels, and both
differences from mixed voxels have P = 0.0005, the floor of 2,000 permutations. With MEM-positive and CALC-negative voxels alone the
order holds (0.388, 0.373, 0.338) and the tests give 0.016 and 0.10. """ + S5, [D51, LOW, SEMI, EV, "Both directions are assumed, as in fig4a-voxel-classes."], assumed=True)
c("fig5a-task-involved-shares", N, [17.3, 35.6, 47.0], """With the code's joined lists 17.3% of the voxels are discordant, 35.6%
concordant and 47.0% in no task. Only the last is within tolerance. The voxelwise baseline gives 16.7, 34.3 and 48.9%, with two within.
Counting each voxel once gives 14.0 to 18.0% discordant. No reading reaches 22%. In all, 48.0% of the mask is significant in
either task, against 53% in the paper. """ + S5, BOLD + [SEMI, EV])
c("fig5a-baseline-correlations", R, None, """With the code's limits (CMRO2 up to 350, OEF up to 1) CMRO2 correlates with CBF at 0.321,
0.330 and 0.338, with OEF at 0.707, 0.699 and 0.769 and with CBV at -0.110, -0.169 and -0.146 in concordant, discordant and uninvolved
voxels, all beyond the bounds. Without the limits, which the text does not mention, the r with CBF falls to 0.273, 0.249 and 0.108,
below the bound. """ + S5, BOLD + [SEMI])
c("fig5-baseline-regression-concordant", R, [0.907, 139.1, 319.0, 3.31, 0.394], """With the code's limits and joined lists the model
has R squared 0.907, intercept 139.1 and coefficients 319.0 (OEF), 3.31 (CBF) and 0.394 (CBV), all within tolerance. Without the limits the
CBV coefficient is 0.150, outside. The residual degrees of freedom are 24,279, against 21,809 in the paper. Under every seed at least one
reading has all five within tolerance.""", BOLD + [SEMI])
c("fig5-baseline-regression-discordant", R, [0.909, 120.5, 288.7, 3.22, 1.39], """All five values are within tolerance with the code's
limits when a voxel discordant in any task counts as discordant and CBF is scaled by 1.25: R squared 0.909, intercept 120.5 and
coefficients 288.7, 3.22 and 1.39. Seven other readings also pass. The code's joined lists and scaling give 0.909, 127.6, 308.1, 3.22 and
1.55, with only CBV outside. Without the limits the OEF coefficient is 274 and that of CBV 0.72. The residual degrees of freedom are
8,300 to 11,900, against 14,544. Under every seed eight or more readings pass.""".replace("1.25: R", "1.25, with R"), BOLD + [SEMI])
c("fig5-baseline-oef-dominates", R, None, """With the code's limits OEF accounts for 70.4 and 67.9% of the explained variance in
concordant and discordant voxels, CBF for 28.1 and 29.2% and CBV for 1.5 and 2.9%, all above the bounds. Without the limits CBF falls
to 22.8 and 21.2%, below 25.2%. The order OEF, CBF, CBV holds under every reading. """ + S5, BOLD + [SEMI])
c("fig5-discordant-lower-baseline-cmro2", R, None, """The mean baseline CMRO2 is lower in discordant than in concordant voxels under all 24 readings and five seeds, by
5.8 to 9.8%; the first reading gives 130.5 against 140.9 umol/100g/min, 7.4% lower. Within subjects the median is lower in 39 of 40.""", BOLD + [SEMI])
c("fig5b-baseline-differences", P, [-3.74, -4.92, 1.73], """Discordant voxels have lower CBF (-3.74%), lower OEF (-4.92%) and higher CBV
(+1.73%) than concordant ones, each with P < 0.001 over 40 subjects. CBF is within tolerance; OEF and CBV are not. With the
voxelwise baseline CBF (-3.57%) and OEF (-5.63%) are both within and CBV (1.64%) is not. No reading has all three. """ + S5, BOLD + [SEMI])
c("fig5c-external-qsm", N, None, """Median susceptibility is lower in discordant than in concordant voxels, by 0.00011 ppm, which is not
significant (P = 0.30; 0.23 to 0.40 over five seeds). The direction is as stated under every reading and the smallest P is
0.22.""", BOLD + [SEMI])
c("fig5c-external-venous-density", R, None, """Median venous density is 0.399 in discordant and 0.372 in concordant voxels, P = 0.0005,
the floor of 2,000 permutations, under every counting, baseline and seed. Without smoothing the 0.5 mm atlas before sampling at 2 mm
the medians are 0.40 and 0.35, and P is 0.0005 in two of six readings and 0.0045 to 0.85 in the others, as the values come in steps
of 0.05.""", BOLD + [SEMI, "The atlas is sampled by its affine after smoothing with 0.5 mm, and not registered with FSL flirt as in the code."])
c("fig5d-cmro2-cbf-correlation", R, [0.898, 0.491], """Changes of CMRO2 and CBF correlate at 0.898 in concordant and 0.491 in
discordant voxels, both within tolerance (40 subjects for CALC, no filter). With the filter on both tasks the discordant r is 0.535, and
with the code's 30 subjects 0.571, both outside. """ + S5, BOLD + [SEMI, EV])
c("fig5d-cmro2-oef-correlation", R, [0.605, -0.372], """With the outlier filter on both tasks, changes of CMRO2 and OEF correlate at 0.605 in
discordant and -0.372 in concordant voxels, both within tolerance. Without the filter they are 0.590 and -0.358, the second just
outside. The code's 30 subjects give 0.604 and -0.395. """ + S5, BOLD + [SEMI, EV])
c("fig5d-cmro2-cbv-correlation", R, [-0.03, -0.445], """With each subject's own voxelwise CBV change, CMRO2 and CBV changes correlate at
-0.030 in concordant and -0.445 in discordant voxels, both within tolerance. The average over Glasser regions gives +0.131 and -0.350, both
outside. """ + S5, BOLD + [SEMI])
c("fig5-task-regression-concordant", P, [0.895, 87.9, 12.1, 3.19, 0.843, 0.89], """CBF explains 87.9% of the model's explained variance and OEF
12.1%, so CBF drives the change. R squared (0.895), the CBF share and both coefficients (0.843 and 0.890) are within tolerance; the OEF
share and the intercept (3.19) are not, under any reading. """ + S5, BOLD + [SEMI, EV])
c("fig5-task-regression-discordant", P, [0.811, 56.6, 43.4, 1.53, 1.04, 0.869], """OEF explains 56.6% and CBF 43.4% of the explained
variance, in the stated order. R squared (0.811), both shares and both coefficients (1.04 and 0.869) are within tolerance and the
intercept (1.53) is not. With the code's 30 subjects the intercept is within tolerance (1.30) and the CBF share is not (47.7%). """ + S5, BOLD + [SEMI, EV])
CTL = [("figs3d-bold-stable-3min", P, [0.319, -0.38, 0.319], " ".join("""BOLD stays stable through the 3-min blocks. The last minute has 93%,
104% and 97% of the amplitude of the middle minute in CALC-positive, CALC-negative and MEM-positive areas, and 93% or more under every
reading. The amplitudes are 0.319, -0.380 and 0.319%; only the last is within tolerance. With the neighbouring CTRL blocks as baseline
they are 0.386, -0.421 and 0.311%, with the second within too. No reading reaches 0.6% in CALC-positive areas (0.32 to 0.41%); the first minute
peaks at 0.47 to 0.63%.""".split()), [
 "The dataset holds only raw files for this study. The series are realigned here, without correction for susceptibility distortion and without a grey matter mask.",
 "The 3-min runs are filtered at 480 s, as the 100 s high-pass of the Methods would remove blocks whose cycle is 240 s. Without this the masks would rest on the block edges.",
 "Confounds are motion, displacement and dvars; CSF and WM signals are not included.",
 "sub-dp007, dp008 and dp009 have half of the blocks, and sub-dp021 has no 30-s run, so the 30-s masks use 17 subjects."], {})]
E
cat > $TMPDIR/w/t3.py <<'X'
import yaml,sys; sys.path.insert(0,'/tmp/claude-1001/w'); import spec
d=yaml.safe_load(open('claims/epp-2025.yaml'))['claims']
S={x[0]:x for x in spec.C+spec.CTL}
print(set(c['id'] for c in d)^set(S))
for c in d:
    n=len(c.get('expected',[])); m=S[c['id']][2]
    if n!=len(m or []): print(c['id'],n,m)
import collections; print(collections.Counter(x[1] for x in S.values()))
import re
for x in S.values():
    for t in [x[3],*x[4]]:
        if re.search(r'\u2014|\brather\b|: ',t): print('style',x[0],t[:90], re.search(r'.{20}: .{9}',t))
X
python3 $TMPDIR/w/t3.py; cat $TMPDIR/w/out2/claim_fig2a*.txt | head -8; grep -E "joined" $TMPDIR/w/out2/claim_fig5-baseline-oef-dominates.txt | head -4; grep -c . $TMPDIR/w/out2/claim_figs3e*.txt; grep "MEM\|CALC" $TMPDIR/w/out2/claim_fig2d-cl*.txt; grep "voxels" $TMPDIR/w/out2/claim_figs2f*.txt|tail -2
```

```
set()
Counter({'reproduced': 36, 'partially_reproduced': 19, 'not_reproduced': 8})
                    analysis  p (claim's seed)   +1000   +2000   +3000   +4000  positive voxels  negative voxels
BOLD, single baseline (code)           0.00033 0.00033 0.00033 0.00033 0.00033            15756             8799
    BOLD, voxelwise baseline           0.00033 0.00033 0.00033 0.00033 0.00033            15160             8632
                         CBF           0.00033 0.00033 0.00033 0.00033 0.00033            16980             2156
                    CBV (10)           0.04865 0.04698 0.04698 0.04565 0.05098             3468             1117
                         T2*           0.00067 0.00033 0.00033 0.00033 0.00067             2513              778
                 CMRO2, full           0.00033 0.00033 0.00033 0.00033 0.00033             8701             1517

   single     0     (a) joined lists           all concordant 75.69 22.75 1.56        False         True
   single     0     (a) joined lists           all discordant 75.52 21.23 3.24        False         True
   single     0     (a) joined lists code's limits concordant 70.41 28.12 1.47         True         True
   single     0     (a) joined lists code's limits discordant 67.87 29.25 2.88         True         True
14
 baseline  seed  voxels  in no network  VIS  SMN  DAN  VAN  FPN  DMN
median CALC BOLD change over the 14129 DMN voxels: -0.191% (40), -0.155% (30)
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix2.py <<'X'
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert a in s,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
W='/tmp/claude-1001/w/'
ed(W+'nb/main_a.py',[
('dict(zip(NET, np.bincount(G.net))))','dict(zip(NET, np.bincount(G.net).tolist())))'),
('rat = [np.median(A(','rat = [np.nanmedian(A('),
('f"{min(rat):.3f} to {max(rat):.3f}','f"{np.nanmin(rat):.3f} to {np.nanmax(rat):.3f}'),
])
ed(W+'spec.py',[('gives 1.60 and 1.42, the second outside. """ + S5, [D51, LOW, SEMI, EV])','gives 1.60 and 1.42, the second outside. With MEM-positive and CALC-negative voxels alone the ratios are 1.33 and 1.48, below the range. """ + S5, [D51, LOW, SEMI, EV, "Both directions are assumed, as in fig4a-voxel-classes; the other reading would be partially reproduced."], assumed=True)')])
X
python3 $TMPDIR/w/fix2.py; sed -n '/tags=finding-replication-r2prime/,$p' $TMPDIR/w/nb/main_a.py
```

```
# %% tags=finding-replication-r2prime
rows, show = [], {}
for s in REPL:
    q = f"derivatives/sub-{s}/qmri/sub-{s}_task-"
    f = {k: q + k + ".nii.gz" for k in ["calc_space-lowres_R2prime", "control_space-lowres_R2prime",
                                        "calc_space-lowres_cbf", "control_space-lowres_cbf"]}
    a = {k: epp.nii(v)[0] for k, v in f.items()}
    oef, cbv = epp.nii(q + "control_space-lowres_oef.nii.gz")[0], epp.nii(
        q + "control_space-lowres_cbv.nii.gz")[0]
    r2 = oef * epp.oef_const(38) * cbv / 100
    k = (a["control_space-lowres_cbf"] > 5) & (oef > 0.1) & (oef < 0.9)
    x = [a["calc_space-lowres_R2prime"], a["control_space-lowres_R2prime"], a["calc_space-lowres_cbf"]]
    rows.append(dict(sub=s, calc_R2prime_equals_calc_cbf=np.array_equal(x[0], x[2]),
                     control_R2prime_equals_calc_cbf=np.array_equal(x[1], x[2]),
                     calc_cbf_equals_control_cbf=np.array_equal(x[2], a["control_space-lowres_cbf"]),
                     median_of_R2prime_file=np.median(x[1][k]), median_CBF_calc=np.median(x[2][k]),
                     R2prime_implied_by_OEF=np.median(r2[k])))
    show[s] = (x[1][k], r2[k])
print(pd.DataFrame(rows).round(2).to_string(index=False))
fig, ax = plt.subplots(1, 3, figsize=(10, 3))
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix3.py <<'X'
p='/tmp/claude-1001/w/nb/main_a.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r('''H = np.array([[any(epp.has(p.format(s=s) + e) for e in ("", ".nii", ".nii.gz")) for s in P40]''','''H = np.array([[any(epp.has(q.format(s=s) + e) for q in (p, p.replace("/qmri/", "/perf/")) for e in ("", ".nii", ".nii.gz")) for s in P40]''')
r('''print("conditions named in an events file (sub-p034):", sorted(ev.trial_type.unique()))''','''print("conditions named in an events file (sub-p034):", sorted(ev.trial_type.unique()))
order = {s: tuple(epp.table(f"sub-{s}/func/sub-{s}_task-all_events.tsv").sort_values("onset").trial_type) for s in P30 if s != "p028"}
print(f"different block orders among the {len(order)} events files with four conditions:", len(set(order.values())), "; order:", " ".join(next(iter(order.values()))))
print("columns of participants.tsv:", list(part.columns), "; replication subjects with hematocrit in it:",
      int(part.loc[[i for i in part.index if i.startswith("sub-r")], "Hct"].notna().sum()))''')
r('''# %% tags=finding-identical-files
''','''# %% tags=finding-identical-files
# The same file id in the snapshot is the same file content: a list of names, so no plot.
''')
open(p,'w').write(s)
X
python3 $TMPDIR/w/fix3.py
cat > $TMPDIR/w/build.py <<'E'
import sys, re, json, yaml, textwrap, os
W = '/tmp/claude-1001/w'; sys.path.insert(0, W)
import spec
REPO = ' ENT = f'{REPO}/entries/epp-2025'
cl = yaml.safe_load(open(f'{REPO}/claims/epp-2025.yaml'))['claims']; CL = {c['id']: c for c in cl}
SP = {x[0]: x for x in spec.C + spec.CTL}; CTL = {x[0] for x in spec.CTL}
NICE = {'reproduced': 'reproduced', 'partially_reproduced': 'partially reproduced', 'not_reproduced': 'not reproduced'}
SENT = "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
wrap = lambda t, n=100, **k: "\n".join(textwrap.wrap(t, n, break_long_words=False, break_on_hyphens=False, **k))
MAIN, CTRL = 'reproduce_epp_2025.ipynb', 'reproduce_epp_2025_control_study.ipynb'
def md(t): return dict(cell_type='markdown', metadata={}, source=t)
def code(t, tag): return dict(cell_type='code', metadata=dict(tags=[tag]) if tag else {}, execution_count=None, outputs=[], source=t.strip('\n'))
def flags(x):
    f = [n for k, n in (('assumed', 'rests on an assumption'), ('seed_sensitive', 'depends on the seed')) if x[5].get(k)]
    return f" ({', '.join(f)})" if f else ""
def quote(i):
    c = CL[i]; t = f"### {i}\n\n" + wrap("> " + c['statement'], subsequent_indent="> ") + f"\n\nSource: {c['source']}."
    if c.get('expected'):
        t += "\n\nExpected values: " + "; ".join(f"{e['quantity']} {e['value']} ± {e['tolerance']} {e['unit']}" for e in c['expected']) + "."
    return t
def result(i):
    x = SP[i]; return f"**Result: {NICE[x[1]]}{flags(x)}.** " .rstrip() + "\n" + wrap(x[3])
FT = {
'finding-replication-r2prime': ("The replication study's R2' files hold blood flow", """In all 10 replication subjects the files named R2prime, for CALC and for
CTRL, are identical to the CALC blood flow file. Their medians are 19.5 to 40.9, where the R2' that the stored OEF and CBV imply is 4.8 to 9.2 per s. R2' of
this study is therefore not in the dataset."""),
'finding-replication-swapped-maps': ("Two OEF files of the replication study hold another map", """For sub-r074 in CTRL the OEF file is the CBV map of sub-r075 in
CALC, with a median of 3.9 where the OEF implied by the same subject's CMRO2 and CBF is 0.57. For sub-r073 in CALC the OEF file is that of sub-r074, which
correlates at 0.48 with the implied OEF, against 1.00 for sub-r074. The CMRO2 files, which the claims use, are not affected."""),
'finding-p029-uncorrected-cmro2': ("sub-p029's uncorrected CALC CMRO2 is the CTRL map", """In MNI and T1w space the file named CALC desc-orig_cmro2 of sub-p029 is
identical to the CTRL file. The T2-space files differ, as they should. The analyses here use the corrected CALC map (desc-CBV), which is right."""),
'finding-truncated-files': ("Files that cannot be read to the end", """Two BOLD files end before the volumes their headers state, after volume 140 of 400 for
sub-p051 in MNI space and after 180 of 400 for sub-r076. The raw T1w image of sub-r079 is listed in the snapshot and returns "not found"."""),
'finding-first-level-maps': ("The stored first-level maps have no negative values, and four do not match their subject", """No stored first-level z map has a
value below zero, so the CALC-negative and MEM-negative areas of the paper cannot be taken from the dataset. For sub-p030, p033, p048 and p064 the
stored CALC map correlates at 0.11 to 0.34 with the map computed here from the same subject's BOLD, where the median is 0.65, and BOLD changes little
inside the stored mask of three of them. What these four maps show was not settled."""),
'finding-missing-files': ("Files the paper's analysis needs that are not in the dataset", """Preprocessed BOLD and first-level maps are missing for sub-p067,
the events file for sub-p028, T2-space grey matter maps for 17 subjects, the T2-to-T1w matrix of sub-p029, one semi-quantitative map and the pCASL series of
sub-p020, the MEM maps in MNI space for all subjects but sub-p029, and every fMRIPrep confounds file. The events files do not name the CTRL blocks,
which have to be taken from the gaps or from the paper's code. All events files with four conditions share one block order. No replication subject has a
hematocrit value."""),
'finding-identical-files': ("Files with different names and the same content", """Besides the files above, the proton-density image of the pCASL scan is the same
file for CTRL and REST of sub-p031. The mask files of sub-p029 that repeat under two names are the same mask without and with a condition in the name."""),
'finding-control-study-runs': ("Three runs of the control study are half as long as their events files", """The 3-min-block runs of sub-dp007, dp008 and dp009 have
830 volumes (996 s), where their events files list blocks until 1,980 s, so only 2 of the 4 blocks of each task are there. sub-dp021 has no run with 30-s blocks."""),
}
def table(ids, last):
    rows = ["| Claim | " + last + " |", "|---|---|"]
    for i in ids:
        rows.append(f"| {i} | " + ("tested" if last == "Status" else NICE[SP[i][1]] + flags(SP[i])) + " |")
    return "\n".join(rows)
HEAD = """# Reproducing Epp et al. (2025) from OpenNeuro ds004873{part}

**Paper.** Epp SM, Castrillón G, Yuan B, Andrews-Hanna J, Preibisch C, Riedl V (2025). BOLD signal changes can oppose oxygen
metabolism across the human cortex. *Nature Neuroscience*.
[doi:10.1038/s41593-025-02132-9](https://doi.org/10.1038/s41593-025-02132-9).

**Dataset.** [OpenNeuro ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7), snapshot 2.0.7
(doi:10.18112/openneuro.ds004873.v2.0.7). The paper names the dataset without a version. 2.0.7 is the latest snapshot and the only
one made after the paper was published, and its title is the paper's. Every file is read into memory at the object version that the
snapshot lists; nothing is written to disk.

**Text.** The claims were written from the version of record (open access, PubMed Central PMC13156032), its Supplementary
Information and the paper's code at [NeuroenergeticsLab/two_modes_of_hemodynamics](https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics),
commit 1b22c2c. "The code" below means that repository.
"""
HEAD_MAIN = """**Outside inputs.** The Glasser atlas of 360 regions in MNI space (github.com/brainspaces/glasser360, commit f6ebdcb), the VENAT vein
atlas (figshare, doi:10.6084/m9.figshare.7205960.v4), the PET decrease peaks of Shulman et al. (1997) as reprinted in Raichle et al. (2001,
doi:10.1073/pnas.98.2.676), and the PET OEF values that Hyder et al. (2016, doi:10.1177/0271678X15625349) print.

**Conditions.** CALC (arithmetic), MEM (autobiographical memory), CTRL (low-level control) and REST. 40 subjects did CALC and CTRL,
30 of them all four. The other 10 had a contrast scan (CBV) in both CALC and CTRL. The replication study has 10 more subjects.

**Seeds.** Every generator starts from `zlib.crc32(b"epp-2025/<claim>")`. Results with random draws are shown for that seed (seed 0 in the
tables) and for the same plus 1000, 2000, 3000 and 4000 (seeds 1 to 4).

**Readings.** "single" and "voxelwise" are the two baselines of the BOLD change in the PLS (one level per subject, as in the code, or
each voxel's own). "semi" is CMRO2 with R2' derived from BOLD, "full" with R2' measured in each condition. The control study with 3-min
blocks is in the second notebook of this entry.

"""
CHECK = """## Data check

Counts, ranges and units of what was loaded."""
CHECKED = """- **Subjects and conditions.** 40 main-study subjects, 30 with four conditions and 10 with two, as in the paper, and 10 replication
  subjects. BOLD runs have 400 and 200 volumes, which is four and two conditions of four 30-s blocks.
- **Units.** CBF (median 33), OEF (0.42), CBV (4.6%), R2' (6.0 per s) and T2* (52 ms) have the sizes of the units the paper states. The stored
  CBF is before the code's division by 0.75, and the stored CMRO2 is after it (ratio of 1 to the code's formula).
- **Spaces.** Warping the T2-space maps with the stored matrices and transforms gives the MNI maps the dataset holds, with a correlation that rounds to 1 in every subject.
- **Semi-quantitative maps.** Those computed here from the BOLD signal correlate with the stored ones at 0.73 to 1.00. The stored ones are used where they exist.
- **Group mask.** 62,165 voxels of 2 mm; 57,945 lie in one of six Yeo networks (the limbic network is not labelled).
- **Replication.** In the one subject with stored MNI maps, the registration made here correlates with them at 0.91 for CBF."""
DIFF = """**How the analysis differs from the paper's.**

- BOLD of sub-p067 is not in the dataset, so claims that need its signal use 39 subjects. sub-p051's MNI BOLD is cut short and was replaced by its T2-space series.
- Negative first-level masks come from a GLM run here, with motion estimated from the raw series, as the stored maps have no negative values and the
  fMRIPrep confounds are not deposited. Grey matter maps missing for 17 subjects were segmented here.
- The replication subjects were registered to MNI space here.
- Mean-centred PLS is written out for one group and two conditions, where it is the mean paired difference with sign exchanges.
- Voxels with almost no BOLD signal are left out of percent changes.
- Clusters are joined by a rule, not by eye. The comparisons with PET use a measure the paper does not have.

**What the readings show.** The percent changes, n-ratios and baseline values of Fig. 2 and Table 1 come out as printed. The shares of discordant
voxels are lower than printed among positive voxels (24% against 31% for CALC against CTRL), which carries over to Figs. 4 and 5a. The correlations
and baseline models of Fig. 5 match only with limits on CMRO2 and OEF that are in the code and not in the text.

**What was found about the dataset.**

"""
def found(keys): return "\n".join(wrap("- " + " ".join(FT[k][1].split()), initial_indent="", subsequent_indent="  ") for k in keys)
def cells(files):
    src = "".join(open(f'{W}/nb/{f}').read() + "\n" for f in files)
    p = re.split(r'^# %% tags=(.*)$', src, flags=re.M)[1:]
    return [(p[i].strip(), p[i + 1]) for i in range(0, len(p), 2)]
SECT = {'table1-gm-baseline-values': '## Baseline values and group responses (Table 1, Fig. 2, Table S1, Figs. S1, S2, S5)', 'figs3a-cbf-peak-range': '## Blood flow and oxygen extraction (Fig. S3)',
 'fig3c-discordant-shares-calc': '## Concordant and discordant voxels (Fig. 3, Figs. S4, S6 to S8)', 'fig4a-voxel-classes': '## Voxels with opposite responses in two tasks (Fig. 4)',
 'fig5a-task-involved-shares': '## Baseline and task parameters (Fig. 5)'}
def nb(files, path, head, checked, ids, extra):
    out, seen = [md(head)], []
    first = True
    for tag, src in cells(files):
        if tag == 'sanity':
            out += [md(CHECK), code(src, tag), md(checked)]
        elif tag.startswith('finding-'):
            if first: out.append(md("## Problems found in the dataset")); first = False
            out += [md(f"### {FT[tag][0]}"), code(src, tag), md(wrap(" ".join(FT[tag][1].split())))]
        elif tag.startswith('claim:'):
            i = tag[6:]; seen.append(i)
            if i in SECT: out.append(md(SECT[i]))
            out += [md(quote(i)), code(src, tag), md(result(i))]
        else: out.append(code(src, None))
    assert set(seen) == set(ids), set(seen) ^ set(ids)
    out.append(md("## Summary\n\n" + wrap(SENT) + "\n\n" + table(ids, "Outcome") + "\n\n" + extra))
    for k, c in enumerate(out): c['id'] = f"c{k:03d}"
    for c in out: c['source'] = c['source'].splitlines(True)
    json.dump(dict(cells=out, metadata=dict(kernelspec=dict(display_name='Python 3', language='python', name='python3'), language_info=dict(name='python')), nbformat=4, nbformat_minor=5),
              open(f'{ENT}/{path}', 'w'), indent=1, ensure_ascii=False); open(f'{ENT}/{path}', 'a').write("\n")
mi = [c['id'] for c in cl if c['id'] not in CTL]
nb(['main_a.py', 'main_b.py', 'main_c.py', 'main_d.py', 'main_e.py'], MAIN, HEAD.format(part="") + "\n" + HEAD_MAIN + table(mi, "Status") + "\n\nNo claim is blocked. figs3d-bold-stable-3min is tested in the second notebook.",
   CHECKED, mi, DIFF + found([k for k in FT if k != 'finding-control-study-runs']))
nb(['ctl.py'], CTRL, HEAD.format(part=": the control study") + """
**Control study.** 18 other adults did CALC and MEM against CTRL in 30-s blocks and in 3-min blocks, with BOLD only. The dataset holds the
raw runs and no processed file of it. No random numbers are drawn in this notebook.

""" + table(sorted(CTL), "Status"), """- **Subjects.** 18, as in the paper. The 3-min runs of 15 subjects have 1,650 volumes of 1.2 s (1,980 s) with four blocks of each task; those of sub-dp007,
  dp008 and dp009 have 830. The 30-s runs have 400 volumes in 17 subjects and are missing in sub-dp021.
- **Motion.** The mean framewise displacement is 0.12 to 0.32 mm.
- **Masks.** Every subject has more than 1,000 voxels in each of the three areas.""", sorted(CTL), """**How the analysis differs from the paper's.** The raw series are realigned here and analysed in
each subject's own space, without distortion correction or a grey matter mask. The 3-min runs are filtered at 480 s and not at 100 s.
Areas from the 3-min and from the 30-s runs are both shown.

**What was found about the dataset.**

""" + found(['finding-control-study-runs']))
# ------------------------------------------------------------ entry files
Y = lambda o: yaml.dump(o, sort_keys=False, allow_unicode=True, width=100)
ent = dict(schema_version=1, name='epp-2025', type='reproduction', title='BOLD signal changes and oxygen metabolism across the human cortex (Epp et al. 2025)',
 description="Tests the 63 claims of Epp et al. (2025) on OpenNeuro ds004873, which holds BOLD and quantitative MRI of 40 adults during arithmetic, memory, control and rest, a control study of 18 and a replication study of 10. It compares changes of blood flow, oxygen extraction and oxygen metabolism with the sign of the BOLD change, and counts the voxels where metabolism and BOLD go opposite ways.",
 license='Apache-2.0', notebooks=[dict(path=MAIN, title='Reproducing Epp et al. (2025), main and replication studies', runtime_minutes=int(os.environ.get('RT1', 18))),
 dict(path=CTRL, title='Reproducing Epp et al. (2025), control study with 3-min blocks', runtime_minutes=int(os.environ.get('RT2', 5)))], helpers=['epp.py'],
 related=[dict(id='openneuro:ds004873/2.0.7', relation='uses_data'), dict(id='doi:10.1038/s41593-025-02132-9', relation='reproduces')])
old = yaml.safe_load(open(f'{ENT}/entry.yaml')) if os.path.exists(f'{ENT}/entry.yaml') else {}
if 'python' in old: ent['python'] = old['python']
open(f'{ENT}/entry.yaml', 'w').write(Y(ent))
open(f'{ENT}/requirements.in', 'w').write("\n".join("antspyx h5py matplotlib nibabel nilearn numpy pandas requests scipy statsmodels".split()) + "\n")
import collections
n = collections.Counter(x[1] for x in SP.values())
open(f'{ENT}/README.md', 'w').write(f"""# Epp et al. (2025) from OpenNeuro ds004873

Tests the claims of [Epp et al. (2025)](https://doi.org/10.1038/s41593-025-02132-9), BOLD signal changes can oppose oxygen
metabolism across the human cortex, on [OpenNeuro ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7), snapshot
2.0.7. Of {len(SP)} claims {n['reproduced']} are reproduced, {n['partially_reproduced']} partially reproduced and {n['not_reproduced']} not reproduced. None is blocked.

{wrap(SENT)}

{table([c['id'] for c in cl], "Outcome")}

The attempt record, with the numbers, the reasons and the differences from the paper's method, is
[`attempts/epp-2025-01.yaml`](../../attempts/epp-2025-01.yaml).

Checks made on the loading code. The warp from T2 to MNI space gives back the MNI maps the dataset holds. The CMRO2 and OEF formulas give back
the stored maps. The segmented grey matter overlaps the 23 stored maps with a Dice of 0.80 to 0.87. The motion estimate recovers a
known movement to within 0.02 mm. The last two were run while preparing and are not in the notebooks.

- `{MAIN}`: the main and the replication study. Most of its time goes to reading the files.
- `{CTRL}`: the control study with 3-min blocks.
- `epp.py`: reading the snapshot into memory, the warps, PLS, first-level GLM, native-space measures and statistics. Other notebooks
  on this dataset can import it.
""")
# ------------------------------------------------------------ record
def nbof(i): return CTRL if i in CTL else MAIN
outs = []
for c in cl:
    i, o, m, t, d, k = SP[c['id']]
    x = dict(claim=i, outcome=o, notebook=nbof(i), output=f'claim:{i}')
    if m is not None: x['measured'] = m
    x['notes'] = t
    if d: x['deviations'] = d
    x.update(k); outs.append(x)
def f(kind, statement, severity=None, output=None, about=None, notebook=MAIN):
    x = dict(kind=kind)
    if about: x['about'] = about
    if severity: x['severity'] = severity
    x['statement'] = " ".join(statement.split())
    if output: x['notebook'], x['output'] = notebook, output
    return x
T = lambda k: FT[k][1]
F = [
 f('metadata_error', T('finding-replication-r2prime'), 'critical', 'finding-replication-r2prime'),
 f('metadata_error', T('finding-replication-swapped-maps'), 'critical', 'finding-replication-swapped-maps'),
 f('metadata_error', T('finding-p029-uncorrected-cmro2'), 'critical', 'finding-p029-uncorrected-cmro2'),
 f('format_error', T('finding-truncated-files'), 'major', 'finding-truncated-files'),
 f('data_missing', T('finding-first-level-maps'), 'major', 'finding-first-level-maps'),
 f('data_missing', T('finding-missing-files'), 'major', 'finding-missing-files'),
 f('data_missing', T('finding-control-study-runs'), 'major', 'finding-control-study-runs', notebook=CTRL),
 f('metadata_error', "The proton-density image of the pCASL scan (acq-pd_asl) is the same file for CTRL and REST of sub-p031, so one of the two is filed under the wrong condition or was reused. Which one was not settled.", 'major', 'finding-identical-files'),
 f('metadata_insufficient', "The pCASL series have no list of volume types. The images show 39 control and then 39 label volumes, each set beginning with a proton-density image.", 'minor'),
 f('metadata_insufficient', "The events files of the main study do not name the CTRL blocks, and all those with four conditions share one block order, where the paper says that the conditions were in random order.", 'minor', 'finding-missing-files'),
 f('paper_inconsistency', "Fig. 2a gives P < 0.001 for the first latent variable of CBV in 10 subjects. Exchanging the two conditions within 10 subjects allows 1,024 arrangements and no P below 0.002, and the exact value here is 0.049. Question for the authors. How were the permutations for the CBV analysis made?"),
 f('code_mismatch', "The Methods say that CBF was upscaled by 25%; the code divides by 0.75, a factor of 1.33, and the stored CMRO2 maps carry that factor. Table 1 is matched under both and the native-space absolute changes better with the code's. Question for the authors. Which is meant?"),
 f('methods_unavailable', "Fig. 4 and the legend take voxels with opposite BOLD signs in both directions, while the Results refer to the mask of Fig. S2h, which holds only MEM-positive and CALC-negative voxels. The two readings differ in the largest class, in the location of the classes and in whether CBF responds when BOLD falls in mixed voxels. Both directions are assumed here. Question for the authors. Which voxels, and which subjects for the CALC mask, form the 4,076 of Fig. 4?"),
 f('methods_unavailable', "The fusion of BOLD clusters is described as made by eye, and no list of the fused clusters is given outside the code. Question for the authors. Could the cluster map of Fig. 2d be shared?"),
 f('code_mismatch', "The Methods give a minimum of 1,000 connected voxels for BOLD clusters. The code passes 1,000 and 1,200 to a function that takes cubic mm, which is 125 and 150 voxels. With 1,000 voxels only three clusters remain here."),
 f('methods_unavailable', "The Methods do not give the level, kind or sidedness of the family-wise correction of the second-level GLM in Fig. S1, and no script for its maps is in the repository. All three variants run here give larger falls of BOLD and CBF than the legend. Question for the authors. What correction was used?"),
 f('methods_unavailable', "The agreement of the CBF decreases with the PET study of Shulman et al. and of OEF with Hyder et al. is stated from a comparison by eye with reprinted figures. The outcomes here rest on measures chosen for this attempt. Question for the authors. Was any measure of agreement computed?"),
 f('methods_unavailable', "The paper does not describe the order of the pCASL volumes, the correction of motion within the run or how CBF per pair was computed for Fig. S3e, and no code for it is in the repository. The order is assumed from the images. Question for the authors. Is it 39 control volumes followed by 39 label volumes?"),
 f('methods_unavailable', "Fig. S3d has no code, and the baseline, the high-pass filter for 3-min blocks and the masks are not described. The amplitude in CALC-positive areas is about half to two thirds of the printed 0.6% under every reading. Question for the authors. How was the percent change of Fig. S3d formed?"),
 f('code_mismatch', "The code of Fig. 5 drops voxels with baseline CMRO2 above 350 (300 for the task changes) or OEF above 1, which the text does not mention. The correlation of CMRO2 with CBF, the CBV coefficients and the variance shares match the paper only with these limits."),
 f('code_mismatch', "The replication notebook drops voxels with CBF or CMRO2 changes beyond 60% in a subject, which the Methods do not mention. The limit moves the discordant shares from 34.5 and 51.9% to 36.1 and 48.2%."),
 f('code_mismatch', "The Methods exclude voxels with T2' above 90 ms, where the code thresholds T2*."),
 f('paper_inconsistency', "The legend of Fig. S5 gives -0.6% for the full CMRO2 change in the CALC-negative PLS mask against REST, and that of Fig. S1 -1.46% for the same quantity. The value here is -1.42%, so the -0.6% appears to be that of the GLM mask."),
 f('paper_inconsistency', "The shares of explained variance printed for the concordant task model, 87% and 16%, add up to 103%."),
 f('paper_inconsistency', "Table S1 prints the CBF change in CALC-negative masks against REST without the mark for not significant, while the text says that it is not significant. Here P is 0.076 at the paper's threshold and below 0.05 in stricter masks."),
]
rec = dict(schema_version=3, id='epp-2025-01', datasets=[dict(archive='openneuro', id='ds004873', version='2.0.7', doi='10.18112/openneuro.ds004873.v2.0.7', relation='primary')],
 paper='doi:10.1038/s41593-025-02132-9', date=__import__('datetime').date(2027, 1, 1), entry='epp-2025',
 provenance=dict(kind='agent', accountable=dict(name='CatalystNeuro'), agent=dict(harness='Claude Code', model='claude-opus-5-6', protocol='pilot-21'),
  runner=dict(platform='GitHub Actions', url='https://github.com/encorescience/encore-registry/actions/runs/53197649612')),
 inputs=[
  dict(what="The paper's analysis code. Volume lists of each condition, the formulas and constants of CMRO2, OEF and R2', the PLS input, the thresholds and limits it applies, and the order of its medians.", source='https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit 1b22c2cb03bab0d5cf70da6a45c4d720194dc523'),
  dict(what='Glasser atlas of 360 cortical regions in MNI space, for the fit of alpha, the regional OEF and one reading of the CBV changes.', source='https://github.com/brainspaces/glasser360 at commit f6ebdcbb9c593ade50882ec98a466177e17cb9f8'),
  dict(what='VENAT_DensityMap.nii.gz, the venous density map of the VENAT atlas.', source='doi:10.6084/m9.figshare.7205960.v4'),
  dict(what='Peak coordinates of the PET blood flow decreases of Shulman et al. (1997), as reprinted in Table 1 of Raichle et al. (2001).', source='doi:10.1073/pnas.98.2.676'),
  dict(what='PET oxygen extraction fraction of grey matter, 0.40 +- 0.07, and the statement that regions lie within 5% of it, from Hyder et al. (2016).', source='doi:10.1177/0271678X15625349')],
 outcomes=outs, findings=F)
open(f'{REPO}/attempts/epp-2025-01.yaml', 'w').write(Y(rec))
print(n, len(F), 'cells written')
E
cd ~/work/encore-registry/encore-registry; $TMPDIR/w/v/bin/python $TMPDIR/w/build.py && grep -n -P "\x{2014}|\brather\b" entries/epp-2025/* attempts/epp-2025-01.yaml | cut -c1-160; grep -n "random order\|randomi" paper/*.txt | cut -c1-500; python tools/entry.py --help | head -30; (time python tools/entry.py lock entries/epp-2025) 2>&1 | tail -15
```

Result: not kept, because it reads the paper's text.

**Agent**

Notebooks, record and README are written. Next is the full run from a clean environment, which reads everything from the archive again and should take about 20 minutes.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; python tools/entry.py check entries/epp-2025 2>&1 | tail -20
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; (time python tools/entry.py all entries/epp-2025) 2>&1 | tail -30; date -u; ls -la executed/epp-2025
```

```
Exit code 143
Command timed out after 1h 0m 0s
Fri Jan  1 22:15:46 UTC 2027
```

```
Exit code 143
Command timed out after 1h 30m 0s
```

**Agent**

Both commands hung, even the check, which should take seconds. That cost 2.5 hours, so finding the cause comes first, with short timeouts.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; ps aux --sort=-%cpu | head -12 | cut -c1-200; ls -la executed executed/epp-2025 2>&1 | head; timeout 30 python -X faulthandler -c "
import faulthandler,sys,runpy
faulthandler.dump_traceback_later(20,exit=True)
sys.argv=['tools/entry.py','check','entries/epp-2025']
sys.path.insert(0,'tools')
runpy.run_path('tools/entry.py',run_name='__main__')" 2>&1 | tail -40; free -g | head -2
```

```
Sat Jan  2 00:46:02 UTC 2027
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
runner         2 66.6  0.0  10624  6356 ?        S    00:46   0:00 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-antebalzissj.sh 2>/dev/null || true && 
runner         5  0.0  0.0   9964  4120 ?        R    00:46   0:00 ps aux --sort=-%cpu
runner         6  0.0  0.0  17608  7700 ?        S    00:46   0:00 head -12
runner         7  0.0  0.0  17548  7480 ?        S    00:46   0:00 cut -c1-200
ls: cannot access 'executed': No such file or directory
ls: cannot access 'executed/epp-2025': No such file or directory
Timeout (0:00:20)!
Thread 0x00007fbb61e52bc0 (most recent call first):
  File "tools/entry.py", line 497 in _derivation_checks
  File "tools/entry.py", line 252 in check
  File "tools/entry.py", line 785 in main
  File "tools/entry.py", line 795 in <module>
  File "<frozen runpy>", line 88 in _run_code
  File "<frozen runpy>", line 98 in _run_module_code
  File "<frozen runpy>", line 294 in run_path
  File "<string>", line 6 in <module>
               total        used        free      shared  buff/cache   available
Mem:              15           1           7           0           7          14
```

**Agent**

The check itself is stuck in `_derivation_checks`, at a regex.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n "_ARRAY\|re.compile" tools/entry.py | cut -c1-220; sed -n 465,540p tools/entry.py
```

```
73:EMBEDDED_IMAGE = re.compile(r"data:image/|iVBORw0KGgo|/9j/4AAQ")
74:READS_A_FIGURE = re.compile(r"""(imread|Image\.open|IPython\.display\.Image|display\.Image)\s*\(""")
75:LOCAL_PATH = re.compile(r"""["'](?:~/|/(?:Users|home|tmp|mnt|media|Volumes|data|scratch)/|[A-Za-z]:[\\/])""")
76:LONG_LITERAL = re.compile(r"[\[(]\s*(?:-?\d+\.?\d*(?:e-?\d+)?\s*,\s*){%d,}" % MAX_LITERAL_NUMBERS)
484:UNSEEDED = re.compile(r"\bdefault_rng\(\s*\)|\bRandomState\(\s*\)")
485:GLOBAL_DRAW = re.compile(r"\bnp\.random\.(?:permutation|shuffle|choice|rand|randn|randint|normal|uniform)\(")
504:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
            if notebook and notebook not in listed:
                report.error(path.relative_to(ROOT), f"notebook {notebook!r} is not in the entry")
            tag = outcome.get("output")
            if notebook in present and tag:
                nb = nbformat.read(entry_dir / notebook, as_version=4)
                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
    return report


def _local_data(code: str, start: int) -> bool:
    """Whether a local path in the code is inside the dataset directory `encore check` gave (ENCORE_LOCAL_DATA):
    the one local path an entry on a local dataset may name."""
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'X'
p='entries/epp-2025/epp.py';s=open(p).read()
i=s.index('P40 = ['); j=s.index('P30, P10')
old=s[i:j]
new='''_numbers = [*range(19, 22), 23, *range(26, 41), 43, 44, *range(46, 53), 54, 55, *range(58, 62),
            *range(63, 69)]
P40 = [f"p{i:03d}" for i in _numbers]
'''
a={};b={};exec(old,a);exec(new,b);assert a['P40']==b['P40'],'differs'
open(p,'w').write(s[:i]+new+s[j:]);print(len(b['P40']))
X
(time timeout 50 python tools/entry.py check entries/epp-2025) 2>&1 | tail -20
```

```
40
0 error(s)

real	0m13.422s
user	0m13.115s
sys	0m0.304s
```

**Agent**

The check passes. Starting the full run.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; (time timeout 2100 python tools/entry.py all entries/epp-2025) > $TMPDIR/w/all.log 2>&1; tail -25 $TMPDIR/w/all.log | cut -c1-400; date -u; ls -la executed/epp-2025
```

```
Sat Jan  2 00:46:54 UTC 2027
Installed kernelspec registry-epp-2025 in executed/epp-2025/.venv/share/jupyter/kernels/registry-epp-2025
0 error(s)
pass  reproduce_epp_2025.ipynb  (1119 s)
pass  reproduce_epp_2025_control_study.ipynb  (278 s)

real	23m36.003s
user	63m41.651s
sys	5m28.176s
Sat Jan  2 01:10:30 UTC 2027
total 4940
drwxr-xr-x 3 runner runner    4096 Jan  2 01:10 .
drwxr-xr-x 3 runner runner    4096 Jan  2 00:47 ..
-rw-r--r-- 1 runner runner     491 Jan  2 01:10 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 00:47 .venv
-rw-r--r-- 1 runner runner 4797548 Jan  2 01:05 reproduce_epp_2025.ipynb
-rw-r--r-- 1 runner runner  237333 Jan  2 01:10 reproduce_epp_2025_control_study.ipynb
-rw-r--r-- 1 runner runner     282 Jan  2 01:10 result.json
```

**Agent**

Both notebooks pass, in 18.6 and 4.6 minutes. Now I'm checking every number in the conclusions against the executed output, and looking at the plots.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/w/ver.py <<'X'
import json,re,base64,io,glob
from PIL import Image,ImageDraw
W='/tmp/claude-1001/w/'
num=lambda t:[(m.group(0)) for m in re.finditer(r'(?<![\w.])-?\d[\d,]*\.?\d*(?:e-?\d+)?',t)]
ims=[]
for f in ['reproduce_epp_2025','reproduce_epp_2025_control_study']:
    nb=json.load(open(f'executed/epp-2025/{f}.ipynb'));out='';tag=''
    for c in nb['cells']:
        s=''.join(c['source'])
        if c['cell_type']=='code':
            tag=(c['metadata'].get('tags') or ['setup'])[0];o='';n=0
            for x in c['outputs']:
                if x['output_type']=='error': print('ERROR',tag)
                o+=''.join(x.get('text',[])) + ''.join(x.get('data',{}).get('text/plain',[]))
                if x['output_type']=='stream' and x['name']=='stderr': print('stderr',tag,''.join(x['text'])[:200])
                if 'image/png' in x.get('data',{}): ims.append((tag+f'-{n}',Image.open(io.BytesIO(base64.b64decode(x['data']['image/png']))).convert('RGB')));n+=1
            out=o
        elif s.startswith('**Result') or (tag.startswith('finding') and not s.startswith('#')) or 'Subjects and cond' in s:
            have=[float(x.replace(',','')) for x in num(out) if re.search(r'\d',x)]
            have+= [float(x) for x in re.findall(r'-?\d+\.\d+e[-+]\d+',out)]
            miss=[]
            for t in num(s):
                t=t.rstrip(',.');v=float(t.replace(',',''))
                d=len(t.split('.')[1]) if '.' in t and 'e' not in t else 0
                tol=0.5*10**-d*1.02 if 'e' not in t else abs(v)*.06
                if not any(abs(abs(h)-abs(v))<=tol for h in have): miss.append(t)
            if miss: print(tag,miss)
print(len(ims))
WW=760
for s in range(0,len(ims),8):
    cs=[]
    for n,i in ims[s:s+8]:
        i=i.resize((WW,int(i.height*WW/i.width))) if i.width>WW else i
        c=Image.new('RGB',(WW,i.height+14),'white');c.paste(i,(0,14));ImageDraw.Draw(c).text((2,1),n,fill='red');cs.append(c)
    L,R=cs[::2],cs[1::2];h=max(sum(i.height for i in L),sum(i.height for i in R))
    S=Image.new('RGB',(2*WW,h),'white')
    for k,col in enumerate((L,R)):
        y=0
        for i in col: S.paste(i,(k*WW,y));y+=i.height
    S.save(f'{W}ex{s//8}.png')
X
$TMPDIR/w/v/bin/python $TMPDIR/w/ver.py; ls $TMPDIR/w/ex*.png
```

```
sanity ['57,945']
finding-replication-r2prime ['10']
finding-missing-files ['17']
claim:table1-gm-baseline-values ['100', '100']
claim:fig2c-native-calc-positive ['100', '100']
claim:figs2c-calc-rest-negative-none ['0.05']
stderr claim:fig2d-cluster-counts entries/epp-2025/epp.py:1166: UserWarning: No supra threshold regions was found
  r, _ = connected_regions(img, min_region_size=size_mm3, extract_type
claim:figs3b-cbf-decreases-more-localized ['30']
claim:fig3c-discordant-share-dmn ['10']
claim:fig3c-no-amplitude-preference ['22.5']
claim:fig3d-discordant-small-cbf ['93', '94']
claim:figs8-control-masks ['9.9']
claim:figs7-davis-parameters ['40']
claim:figs6-replication-discordant ['51.9', '42.7', '45.0', '59.5']
claim:figs6-replication-n-ratios ['1.45']
claim:figs6-replication-small-cbf ['0.88', '9.60']
claim:figs6-replication-pls ['0.071', '0.060', '0.075']
claim:fig4a-voxel-classes ['3,679', '4,076', '958']
claim:fig4b-mixed-voxels-cmro2-rises ['1e-80', '44', '85']
[... 18 more lines not kept]
```

**Agent**

Only the replication-study numbers differ, and only slightly, because the ANTs registration doesn't repeat exactly between runs. I'll get the executed values and review the plots together.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; python3 - <<'X'
import json
nb=json.load(open('executed/epp-2025/reproduce_epp_2025.ipynb'))
for c in nb['cells']:
    t=(c['metadata'].get('tags') or [''])[0]
    o=''.join(''.join(x.get('text',[])) for x in c.get('outputs',[]))
    if 'figs6' in t: print('##',t);print('\n'.join(l[:190] for l in o.split('\n') if not l.startswith('60%')))
    if t=='finding-missing-files': print(o[:2600])
    if t=='sanity': print(o[-1900:])
    if not t and 'load_all' in ''.join(c['source']): print(o)
    if 'notebook time' in o: print(o[-40:])
X
```

```
Sat Jan  2 01:10:58 UTC 2027
40 main-study subjects read in 10.4 min
10 replication subjects read; 13.0 min since the start

 CTRL

Group mask voxels: 62165 ; by network: {'none': 4220, 'VIS': 10617, 'SMN': 8555, 'DAN': 7862, 'VAN': 6923, 'FPN': 9859, 'DMN': 14129}

Ranges over subjects and mask voxels (1st, 50th, 99th percentile), CTRL:
  cbf      [ 3.907 33.025 60.451] ml/100g/min, as stored
  cmro2    [  8.407 136.81  771.118] umol/100g/min
  oef      [0.056 0.421 2.388] ratio
  cbv      [ 0.884  4.599 12.113] %
  R2prime  [ 0.729  5.951 20.285] 1/s
  T2Smap   [ 6.869 52.179 96.015] ms

Stored CTRL CMRO2 over OEF x CBF/0.75 x CaO2, median per subject: 0.993 to 1.000 (1 means the stored maps use the code's 1/0.75)

My semi-quantitative maps against the stored ones in T2 space, r over grey matter, range over subjects:
        semi_calc_oef  semi_calc_cmro2  semi_mem_oef  semi_mem_cmro2
[... 169 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ex8.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; date -u; python3 - <<'X'
p='entries/epp-2025/epp.py';s=open(p).read()
a='''import gzip
import io
import json
import re
'''
assert a in s
s=s.replace(a,'''import gzip
import io
import json
import os
import re
''',1)
b='''    import ants
    t0 = time.time()
'''
assert s.count(b)==1
s=s.replace(b,'''    os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"   # one thread, so that it repeats exactly
    import ants
    t0 = time.time()
''')
open(p,'w').write(s)
p='/tmp/claude-1001/w/nb/main_a.py';s=open(p).read()
a='warnings.filterwarnings("ignore", category=RuntimeWarning)\n'
assert a in s
s=s.replace(a,a+'warnings.filterwarnings("ignore", message="No supra threshold")\n');open(p,'w').write(s)
d=open('/tmp/claude-1001/w/dev.py').read()
assert 'epp.load_replications=lr;' in d
open('/tmp/claude-1001/w/dev_live.py','w').write(d.replace('epp.load_replications=lr;',''))
e=open('/tmp/claude-1001/w/dev2.py').read().replace("'dev.py'","'dev_live.py'").replace('/out2/','/out3/')
e=e.replace("exec(head)","exec(head.replace('/out2','/out3'))")
open('/tmp/claude-1001/w/dev3.py','w').write(e)
X
grep -n "^import ants\|ThreadPool\|def load_replications" -A9 entries/epp-2025/epp.py | head -14
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; time timeout 420 v/bin/python -W ignore dev3.py x "main_d.py:figs6" 2>&1 | tail -12; date -u; for f in discordant n-ratios small-cbf pls; do echo "## $f"; grep -E "^ *none|^ *60%.* 0  |exact|^ *(CBF|CMRO2)|r0" out3/claim_figs6-replication-$f.txt | cut -c1-170; done
```

```
Sat Jan  2 01:11:23 UTC 2027
1114:def load_replications(grid, subs=REPL, procs=4):
1115-    from multiprocessing import get_context
1116-    listing()
1117-    _shared["grid"] = grid
1118-    with get_context("fork").Pool(procs, maxtasksperchild=1) as p:
1119-        d = {r["sub"]: r for r in p.imap_unordered(_repl, subs, chunksize=1)}
1120-    return {s: d[s] for s in subs}
1121-
1122-
1123-def load_controls(subs=CTRLSTUDY, procs=4):
Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev3.py", line 7, in <module>
    exec(head.replace('/out2','/out3'))
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 13
    epp.load_controls=lambda **k:{s:L(s) for s in epp.CTRLSTUDY}
                                                                ^
IndentationError: unindent does not match any outer indentation level

[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'X'
d=open('/tmp/claude-1001/w/dev.py').read()
open('/tmp/claude-1001/w/dev_live.py','w').write(d.replace('epp.load_replications=lr; ',''))
X
export OPENBLAS_NUM_THREADS=1; (time timeout 480 v/bin/python -W ignore dev3.py x "main_d.py:figs6") 2>&1 | tail -12; date -u; for f in discordant n-ratios small-cbf pls; do echo "## $f"; grep -E "^ *none|^ *60%.* 0  |exact|^ *(CBF|CMRO2)|r0" out3/claim_figs6-replication-$f.txt | cut -c1-170; done
```

```
claim_figs6-replication-small-cbf 0.0 Traceback (most recent call last):
  File "/tmp/claude-1001/w/dev3.py", line 19, in run
    try: exec(compile(code,nm,'exec'),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "claim_figs6-replication-small-cbf", line 2, in <module>
NameError: name 'small_cbf' is not defined

claim_figs6-replication-pls 0.6 

real	3m51.929s
user	9m41.215s
sys	0m25.246s
Sat Jan  2 01:15:21 UTC 2027
## discordant
none (main)    single     0             33.75             50.37     13867      4372
none (main)    single     1             33.65             50.29     13757      4373
none (main)    single     2             33.75             50.33     13823      4369
none (main)    single     3             33.81             50.28     14006      4397
none (main)    single     4             33.89             50.22     13905      4405
none (main) voxelwise     0             33.36             49.75     13101      3821
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > rr.py <<'X'
import sys,re,pickle; sys.path.insert(0,'entries/epp-2025')
import matplotlib; matplotlib.use('Agg')
import numpy as np,pandas as pd,epp,matplotlib.pyplot as plt
from scipy import stats
from epp import REPL,clusters,nmed,pct,seed
G=epp.Grid(); R=epp.load_replications(G); pickle.dump(R,open('/tmp/claude-1001/w/Rdet.pkl','wb'))
src=open('nb/main_a.py').read(); a=src[src.index('def within'):src.index('# BOLD change per subject.')]
exec(a); READ=["single","voxelwise"]; ORANGE=BLUE=PURPLE=GREY=GREEN='k'
pd.set_option("display.width",200)
c=re.split(r'^# %% tags=(.*)$',open('nb/main_d.py').read(),flags=re.M)[1:]
for t,s in zip(c[::2],c[1::2]):
    if 'def opposite' in s: exec(s[:s.index('DIS =')])
    if 'def ratios' in s: exec(s[s.index('def ratios'):s.index('t = pd')])
    if 'def small_cbf' in s: exec(s[s.index('def small_cbf'):s.index('t = pd')])
    if 'class Rep' in s: exec(s)
    if 'figs6' in t: print('##',t); exec(s)
X
OPENBLAS_NUM_THREADS=1 timeout 400 v/bin/python -W ignore rr.py > rr.txt 2>&1; date -u; grep -A200 "n-ratios" rr.txt | grep -E "^ none|^  60%.* 0  |positive|negative|##|Err" | cut -c1-165; grep -A12 "figs6-replication-disc" rr.txt | head -8
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix4.py <<'X'
p='/tmp/claude-1001/w/spec.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r('N, [34.5, 51.9], """Without the code\'s 60% limit, 34.5% of the positive and 51.9% of the negative\nvoxels are discordant, both outside 40 +- 4. With the limit they are 36.1 and 48.2%, the first just inside.',
  'N, [33.8, 50.4], """Without the code\'s 60% limit, 33.8% of the positive and 50.4% of the negative\nvoxels are discordant, both outside 40 +- 4. With the limit they are 35.5 and 46.2%, closer and still outside.')
r('over 28.8 to 42.7% and 45.0 to 59.5%.','over 28.1 to 41.8% and 43.4 to 58.2%.')
r('P = 0.031 for CBF (0.027 to 0.033 over five seeds) and\nP = 0.071 for full CMRO2 (0.060 to 0.075). All 1,024 exchanges give 0.031 and 0.072, so the result does not hang on the seed. With\n2,000 permutations the values are 0.032 and 0.070.',
  'P = 0.032 for CBF (0.029 to 0.035 over five seeds) and\nP = 0.074 for full CMRO2 (0.063 to 0.079). All 1,024 exchanges give 0.033 and 0.076, so the result does not hang on the seed. With\n2,000 permutations the values are 0.034 and 0.073.')
open(p,'w').write(s)
p='/tmp/claude-1001/w/build.py';s=open(p).read()
r('from 34.5 and 51.9% to 36.1 and 48.2%','from 33.8 and 50.4% to 35.5 and 46.2%')
r("'RT1', 18","'RT1', 19")
open(p,'w').write(s)
X
python3 $TMPDIR/w/fix4.py
```

```
Sat Jan  2 01:18:46 UTC 2027
## claim:figs6-replication-n-ratios
 none    single     0       1.590        1.744       1.329        1.421
 none    single     1       1.591        1.745       1.331        1.426
 none    single     2       1.594        1.749       1.330        1.424
 none    single     3       1.587        1.743       1.330        1.423
 none    single     4       1.591        1.749       1.333        1.426
 none voxelwise     0       1.577        1.740       1.358        1.426
 none voxelwise     1       1.577        1.739       1.350        1.424
 none voxelwise     2       1.578        1.741       1.346        1.416
 none voxelwise     3       1.573        1.728       1.348        1.418
 none voxelwise     4       1.576        1.736       1.358        1.433
  60%    single     0       1.595        1.765       1.299        1.391
  60% voxelwise     0       1.587        1.751       1.323        1.421
positive    1.5896    1.7       0.17      in
negative    1.3292    1.2       0.12     OUT
positive    1.7443    1.7       0.17      in
negative    1.4210    1.2       0.12     OUT
positive    1.5770    1.7       0.17      in
negative    1.3584    1.2       0.12     OUT
[... 25 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/w/fix5.py <<'X'
import re
p='entries/epp-2025/epp.py';s=open(p).read()
l='    os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"   # one thread, so that it repeats exactly\n'
assert l in s; s=s.replace(l,'').replace('import json\nimport os\nimport re\n','import json\nimport re\n')
a='registered to the dataset\'s MNI152 2 mm template with ANTs (rigid, affine, SyN), the'
assert a in s
s=s.replace('    interpolation. sub-r079\'s raw T1w cannot be read, so its low-resolution T1w goes straight to MNI."""','    interpolation. sub-r079\'s raw T1w cannot be read, so its low-resolution T1w goes straight to MNI.\n    The registration does not repeat exactly, even with its seed fixed."""')
assert 'does not repeat exactly' in s
open(p,'w').write(s)
p='/tmp/claude-1001/w/spec.py';s=open(p).read()
def block(i,new):
    global s
    k=s.index(f'c("{i}"'); e=s.index('\nc("',k+5); s=s[:k]+new.strip()+s[e:]
NR='"The ANTs registration does not repeat exactly, even with its seed fixed, so the third digit of these values changes between runs of the notebook."'
block("figs6-replication-discordant",f'''c("figs6-replication-discordant", N, [34, 51], """Without the code's 60% limit about 34% of the positive and 51% of the negative
voxels are discordant, both outside 40 +- 4, under both baselines. With the limit they are about 36 and 47%, closer, with the negative share still outside. The
shares depend on single subjects; leaving one out moves them over about 28 to 43% and 43 to 60%. """ + S5, [REP, R76, {NR},
 "The CALC and CTRL CMRO2 and semi CMRO2 maps are used as deposited."])''')
block("figs6-replication-n-ratios",f'''c("figs6-replication-n-ratios", P, [1.6, 1.3], """Concordant voxels have n-ratios of about 1.6 (positive) and 1.3 (negative), or about
1.75 and 1.4 as ratios of the medians. Both exceed 1 and the positive one is within tolerance. The negative one lies at the upper edge of its tolerance, 1.32, as the
median of ratios, and above it as a ratio of medians. It falls on either side of the edge with the baseline and with small changes of the registration, so partial is
recorded; on the inner side the outcome would be reproduced.""", [REP, R76, {NR}])''')
block("figs6-replication-small-cbf",f'''c("figs6-replication-small-cbf", R, None, """In the direction of BOLD, CBF changes by less than 1% in discordant and by more than 9% in concordant
positive voxels, and by about -3% and +6% in negative ones. """ + S5, [REP, R76, {NR}])''')
block("figs6-replication-pls",f'''c("figs6-replication-pls", R, None, """The first latent variable is significant for CBF, with P about 0.03 under each of five seeds, and not for
full CMRO2, with P about 0.07 (0.059 or more under every seed). The exact values over all 1,024 exchanges are about 0.03 and 0.07, so the result does not hang on the seed, nor on using
the notebook's 2,000 permutations.""", [REP, {NR}, "Voxels outside a subject's slab are zero in that subject."])''')
open(p,'w').write(s)
p='/tmp/claude-1001/w/build.py';s=open(p).read()
s=s.replace('from 33.8 and 50.4% to 35.5 and 46.2%','from about 34 and 51% to about 36 and 47%');open(p,'w').write(s)
X
python3 $TMPDIR/w/fix5.py && $TMPDIR/w/v/bin/python $TMPDIR/w/build.py && mkdir -p $TMPDIR/bak && cp executed/epp-2025/*.ipynb executed/epp-2025/*.json executed/epp-2025/.clean-run.json $TMPDIR/bak/; (timeout 50 python tools/entry.py check entries/epp-2025) 2>&1 | tail -3; date -u
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; (time timeout 1500 python tools/entry.py run entries/epp-2025) > $TMPDIR/w/all2.log 2>&1; tail -7 $TMPDIR/w/all2.log | cut -c1-300; date -u
```

```
Counter({'reproduced': 36, 'partially_reproduced': 19, 'not_reproduced': 8}) 25 cells written
0 error(s)
Sat Jan  2 01:19:37 UTC 2027
```

```
Installed kernelspec registry-epp-2025 in executed/epp-2025/.venv/share/jupyter/kernels/registry-epp-2025
pass  reproduce_epp_2025.ipynb  (1110 s)
pass  reproduce_epp_2025_control_study.ipynb  (252 s)

real	22m49.950s
user	62m10.973s
sys	5m24.170s
Sat Jan  2 01:42:27 UTC 2027
```

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/epp-2025`). Target: paper doi:10.1038/s41593-025-02132-9 (Epp et al. 2025, "BOLD signal changes can oppose oxygen metabolism across the human cortex") on OPENNEURO:ds004873, snapshot 2.0.7. Follow `docs/protocol.md` (`pilot-21`): Author steps 1 to 5, then `python tools/entry.py handover entries/epp-2025` (step 6). Claims are in `claims/epp-2025.yaml` (63 claims).

**Explicit user constraints (keep applying):**
- Do not change a claim's statement, expected values or criterion. Take a method detail the claims file lacks from the paper, citing the passage (step 1.6); where the paper leaves it open run every reading, adopt the best-supported as a stated assumption (`assumed: true`) or block the claim, and record the question for the paper's authors (`methods_unavailable` finding). Ask a reader (`questions/epp-2025.yaml`) only when I believe the claims file misreads the paper (none needed so far).
- Do not read `docs/pilot-notes.md` or other attempts (only fouke-2025 files as format examples).
- Read the pinned snapshot anonymously, into memory. "Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot." Read only what a claim needs.
- Do not verify my own work. "Do not commit or push: the workflow commits your changes."
- Lock/check/run with `python tools/entry.py lock|all entries/<name>`. Look at each plot in the executed copy before finishing.
- Provenance: agent; accountable "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53197649612"; date 2027-01-01.
- Prose: plain, no em dashes, never the word "rather", no bold except the "**Result: ...**" openers. YAML plain scalars must not contain ": ".
- Final message is a concise report: (1) outcome per claim table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions to a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.
- Run every command in the foreground and wait; time on a subset before long commands.
- Time: **hard stop 01:50 UTC (2027-01-02)**. After 01:05 UTC stop analysing and finish (we are past that). Last `date -u`: **01:18:46**. Check `date -u` first.
- System-level: use `$TMPDIR` (=/tmp/claude-1001); user info private, no contact details to outside services; no commits; they/them for people of unstated pronouns; do not retry denied actions; long commands should be kept short/parallel where possible without losing reliability; set short timeouts.

## 2. Key Technical Concepts
- Entry = `entry.yaml`, `requirements.in`, lock, two notebooks (no outputs), helper `epp.py`, `README.md`; record `attempts/epp-2025-01.yaml`. Every number in a "Result" must be printed above it in the executed notebook; analyses run outside may be mentioned as not run there but never decide an outcome or supply a number in the record.
- `tools/entry.py run/all` reuses executed copies via a stamp when nothing changed; any edit of entry files makes them stale. Full `all` run took 23.6 min (main 1,119 s, control 278 s).
- ANTs registration of the 10 replication subjects does NOT repeat exactly between runs (multi-threaded or single-threaded), so the figs6-* numbers move slightly each run.

## 3. Files and Code Sections
- `entries/epp-2025/epp.py`: helper. Changes this session: `regions()` returns [] when nilearn finds none; `P40` now built from ranges (`_numbers = [*range(19,22), 23, *range(26,41), 43, 44, *range(46,53), 54, 55, *range(58,62), *range(63,69)]`, verified equal to the old list); `import os` added; in `load_replication`, before `import ants`: `os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"] = "1"   # one thread, so that it repeats exactly` (this comment is FALSE, see section 4: fix the comment or revert the line).
- `$TMPDIR/w/nb/main_a.py … main_e.py`, `ctl.py`: percent-format sources of the two notebooks (main_a just got `warnings.filterwarnings("ignore", message="No supra threshold")`, not yet rebuilt).
- `$TMPDIR/w/spec.py`: single source for outcome, measured, notes (= Result text), deviations, flags per claim (`C` and `CTL` lists).
- `$TMPDIR/w/build.py`: builds both notebooks (`reproduce_epp_2025.ipynb`, `reproduce_epp_2025_control_study.ipynb`), `entry.yaml` (keeps `python`), `requirements.in`, `README.md` and `attempts/epp-2025-01.yaml` (25 findings). Run with `$TMPDIR/w/v/bin/python $TMPDIR/w/build.py`. It has NOT been re-run since the last edits (fix4.py to spec/build; epp.py edit), so the entry's notebooks and record still hold the earlier text (34.5/51.9 etc.).
- `$TMPDIR/w/ver.py`: checks each number in Result/finding texts against executed outputs and makes contact sheets `$TMPDIR/w/ex*.png`; run from the repo root with the venv python. `$TMPDIR/w/t3.py` checks spec against the claims (ids, counts of measured, style).
- `executed/epp-2025/`: executed copies from the 01:10 run (both pass), made with the epp.py before the ITK line.

## 4. Errors and fixes
- `rm -f out/*` in scratch was denied by permissions; not performed and not needed (wrote to a new folder). Mention in final report.
- `entry.py check` and `all` hung for 1 h and 1.5 h: the tool's `LONG_LITERAL` regex backtracks exponentially on a list of ~40 two-digit integers (P40). Fixed by writing P40 as ranges; the tool was not changed; check now takes 13 s with 0 errors.
- Dev-run bugs fixed: no CBV in MEM (native()), cluster-table count bug, NaN at one CBF peak (nanmedian), pCASL path for p021/p023, plot titles/limits.
- Setting ITK threads to 1 did NOT make the registration repeat: two single-threaded runs gave discordant 33.75/50.37 and 34.68/51.83.

## 5. Problem Solving: checks run and results
- First full run at 01:10: check 0 errors, both notebooks pass. All plots in the executed copies were viewed: fine. `ver.py`: all Result numbers match the executed output except the replication ones (and derived numbers such as sums, percent conversions, thresholds, which are fine).
- Spec vs claims check (t3.py): all ids covered, measured counts right, no style hits. Em dash/"rather" grep clean. Counts: **36 reproduced, 19 partially reproduced, 8 not reproduced, 0 blocked**.
- Replication values by registration run (seed 0, single baseline):
  - 01:10 executed run: discordant 34.25/51.64; 60% limit 35.84/47.81; leave-one-out 28.8 to 43.2 and 44.7 to 59.1; n-ratios voxels 1.584/1.298, medians 1.757/1.406; CBF disc/conc 0.852/9.582 and -3.354/5.833; PLS P CBF 0.0310 (0.0267 to 0.0333), CMRO2 0.0693 (0.0590 to 0.0723), exact 0.0312/0.0703, 2,000 perms 0.032/0.070.
  - dev run: 34.49/51.93; 36.1/48.2; n 1.570/1.322, 1.76/1.45; CBF 0.88/9.60, -3.35/5.85; PLS 0.031/0.071.
  - single-thread run 1: 33.75/50.37; 35.47/46.16; LOO 28.1 to 41.8, 43.4 to 58.2; PLS 0.0323/0.0736, exact 0.0332/0.0762 (these are what fix4.py put in spec.py).
  - single-thread run 2: 34.68/51.83; n 1.590/1.329, medians 1.744/1.421 (60%: 1.595/1.299); CBF 0.790/9.614, -3.226/5.816.
  - Outcomes of figs6-discordant (not reproduced), small-cbf (reproduced), pls (reproduced) hold in every run. **figs6-replication-n-ratios sits at the tolerance edge (limit 1.32 for the negative ratio by voxels)**: executed 01:10 run 1.298 = within, so reproduced under that reading; 1.322 and 1.329 in others = outside, so partial. spec currently says partial with 1.57/1.32, 1.76/1.45 and "above it under every reading", which contradicts the 01:10 run.

**Outcomes.** Not reproduced: fig2c-no-negative-cbv-t2star, fig2d-cluster-counts, figs1-glm-masks-confirm, figs6-replication-discordant, fig4a-voxel-classes, fig4b-voxel-class-location, fig5a-task-involved-shares, fig5c-external-qsm. Partial: fig2a-pls-first-latent-variable, fig2c-native-calc-negative-none, fig2d-cmro2-in-clusters (seed_sensitive), fig2d-auditory-clusters-opposed (seed_sensitive), figs2c-calc-rest-positive, figs5, figs2h, figs3c (assumed), figs3d, fig3c-discordant-shares-calc, fig3c-no-amplitude-preference, figs4, fig3d-concordant-n-ratios, figs6-replication-n-ratios, figs8, fig4b-mixed-voxels-cmro2-rises, fig5b, fig5-task-regression-concordant, fig5-task-regression-discordant. All others reproduced (assumed: figs3b-pet, figs3e, fig4a, fig4b-location, fig4b-concordant-only, fig4b-mixed-cbf, fig4c). Key numbers: 23.9%/61.6% discordant (paper 31/66), pooled 37.4% (paper about 40).

**Findings recorded (in build.py):** critical: replication R2' files are the CALC CBF map; r074 control and r073 calc OEF files hold another map; p029 uncorrected CALC CMRO2 = CTRL. Major: truncated p051 MNI BOLD, r076 BOLD, r079 T1w 404; first-level maps without negatives and four (p030, p033, p048, p064) not matching; missing files (p067 BOLD, p028 events, 17 GM maps, confounds, etc.); dp007 to dp009 half-length runs and dp021 no localizer; p031 identical M0 for control/rest. Minor: pCASL volume order, events without CTRL and one shared order vs "random". Paper: CBV P<0.001 impossible with n=10; 25% vs /0.75; Fig. 4 voxel selection; cluster fusion by eye and size units; FWE level of Fig. S1; PET comparisons by eye; Fig. S3e/S3d methods; Fig. 5 limits and 60% limit not in text; T2' vs T2*; S5 vs S1 value; 87%+16%; Table S1 CBF mark.

## 6. All user messages
- The opening request (task as in section 1: author role for epp-2025, all constraints, time limits, report format). No other user messages; later notices (task tools, slow command, "hasn't heard from you") were system messages.

## 7. Pending Tasks
1. Settle the replication text and the registration comment in epp.py, rebuild, re-run, handover, final report (see 9).

## 8. Current Work
I had tried to make the ANTs registration deterministic so that the replication numbers in the text match the executed copy; the second single-threaded run (finished 01:18:46) showed it is still not deterministic. fix4.py had just updated spec.py/build.py with single-thread run 1 values; nothing has been rebuilt or re-run since.

## 9. Optional Next Step
Check `date -u`, then immediately (a full run needs about 24 min, so it must start by about 01:23 to end before 01:48):
- In `epp.py` correct the false comment (e.g. "one thread per worker; the result still varies slightly between runs") or revert that line.
- In `spec.py` rewrite the four figs6 texts robustly: round numbers/ranges that hold in any run (about 34% and 50 to 52%; with the limit about 36 and 46 to 48%; n-ratios about 1.6 and 1.3, medians about 1.75 and 1.4; CBF about 0.8 vs 9.6 and about -3.2 vs 5.8; P about 0.03 and 0.07), and state in the deviations that the registration does not repeat exactly and that the negative n-ratio lies at the edge of tolerance (1.30 to 1.33 over repeats, limit 1.32), so that outcome depends on the repeat. Same for the 60%-limit finding in `build.py`.
- Run `build.py`, `t3.py`, `timeout 50 python tools/entry.py check entries/epp-2025`, then `timeout 1560 python tools/entry.py all entries/epp-2025`, then `ver.py`; set figs6 measured values and the n-ratio outcome to what the executed copy prints (if only record/markdown then needs a change, edit it and say so), then `python tools/entry.py handover entries/epp-2025` (not yet run).
- If there is no time for another full run: revert the ITK line in epp.py, set the figs6 texts/measured to the 01:10 executed values (n-ratios then reproduced, 1.58/1.30, flagged as at the edge), rebuild, run `check` and `handover`, and say in the report that only text changed after the executed run.
- Final report must include protocol/tool points: the check's regex hang and its cost (2.5 h); criteria that do not cover some cases (OEF alone failing in fig2c-native-negative; figs2c positive holding but comparison failing in negative masks); criteria not saying whether "under one reading" applies to partial or to the PLS baseline for clusters; stored results vs non-repeatable registration (no rule for non-seedable randomness); numbers that differ between preparing and executed runs; the denied `rm`; runtime 18.6 + 4.6 min.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; (timeout 100 $TMPDIR/w/v/bin/python $TMPDIR/w/ver.py 2>&1 | grep -i -A6 figs6 | cut -c1-500 | head -40) & 
python3 - <<'X'
import json
n=json.load(open('executed/epp-2025/reproduce_epp_2025.ipynb'))
for c in n['cells']:
    t=''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
    s=''.join(c['source'])
    if 'load_replication' in s or 'replication' in t.lower() or 'figs6' in s: print('#####',t[:3800])
X
wait; date -u
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; timeout 90 python tools/entry.py handover entries/epp-2025 2>&1 | tail -30 | cut -c1-600; git status --short; date -u
```

```
##### 
##### 40 main-study subjects read in 10.7 min
10 replication subjects read; 13.3 min since the start

##### snapshot ds004873 2.0.7 files: 38692
 sub  conditions  Hct  O2sat  volumes  mean_fd_mm    tsnr    GM_map  M_pct  warp_r_min  low_signal_voxels
p019           4 40.2   98.0    400.0       0.212  78.667 segmented  9.879         1.0             1013.0
p020           4 44.5  100.0    400.0       0.210  65.779 segmented 11.029         1.0              574.0
p021           4 40.5   98.0    400.0       0.152  80.081 segmented 11.552         1.0              394.0
p023           4 37.5  100.0    400.0       0.193  90.846 segmented 11.702         1.0             1078.0
p026           4 45.3   96.0    400.0       0.260  64.364 segmented 12.985         1.0              723.0
p027           4 44.9   97.0    400.0       0.259  67.333 segmented 12.154         1.0              989.0
p028           4 46.9   98.0    400.0       0.161  75.572 segmented 11.719         1.0             1291.0
p029           4 40.4   97.0    400.0       0.166  94.907    stored 10.849         1.0              704.0
p030           4 41.2   98.0    400.0       0.176  85.350 segmented 11.193         1.0             1362.0
p031           4 42.4   98.0    400.0       0.160  61.243 segmented 11.009         1.0              601.0
p032           4 41.0   97.0    400.0       0.343  66.325 segmented 13.303         1.0              709.0
p033           4 40.0   99.0    400.0       0.176  74.279 segmented 10.415         1.0             1466.0
p034           4 43.1   99.0    400.0       0.200  76.458 segmented 10.660         1.0              532.0
p035           4 43.5   99.0    400.0       0.213  76.653 segmented 10.434         1.0              953.0
[... 61 more lines not kept]
```

```
wrote executed/epp-2025/handover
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
?? attempts/epp-2025-01.yaml
?? entries/epp-2025/
?? scripts
Sat Jan  2 01:44:13 UTC 2027
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'X'
import json
n=json.load(open('executed/epp-2025/reproduce_epp_2025.ipynb'))
cs=n['cells']
for i,c in enumerate(cs):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and ('discordant' in s and 'eplication' in s or 'figs6' in s): print(i,'MD',s[:700])
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        if any(k in t for k in ('leave','left out','60%','n-ratio','n ratio','single')) and i>10: print(i,'OUT',t[:1500])
X
grep -rn "0\.059" entries/epp-2025 attempts/epp-2025-01.yaml | cut -c1-250; grep -n "def handover" -A25 tools/entry.py | head -50; date -u
```

```
<persisted-output>
Output too large (68.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098-e4b6-483b-aabe-2590ad1b3628/tool-results/bdr12ujoj.txt

Preview (first 2KB):
0 MD # Reproducing Epp et al. (2025) from OpenNeuro ds004873

**Paper.** Epp SM, Castrillón G, Yuan B, Andrews-Hanna J, Preibisch C, Riedl V (2025). BOLD signal changes can oppose oxygen
metabolism across the human cortex. *Nature Neuroscience*.
[doi:10.1038/s41593-025-02132-9](https://doi.org/10.1038/s41593-025-02132-9).

**Dataset.** [OpenNeuro ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7), snapshot 2.0.7
(doi:10.18112/openneuro.ds004873.v2.0.7). The paper names the dataset without a version. 2.0.7 is the latest snapshot and the only
one made after the paper was published, and its title is the paper's. Every file is read into memory at the object version that the
snapshot li
33 OUT                     analysis  p (claim's seed)   +1000   +2000   +3000   +4000  positive voxels  negative voxels
BOLD, single baseline (code)           0.00033 0.00033 0.00033 0.00033 0.00033            15756             8799
    BOLD, voxelwise baseline           0.00033 0.00033 0.00033 0.00033 0.00033            15160             8632
                         CBF           0.00033 0.00033 0.00033 0.00033 0.00033            16980             2156
                    CBV (10)           0.04865 0.04698 0.04698 0.04565 0.05098             3468             1117
                         T2*           0.00067 0.00033 0.00033 0.00033 0.00067             2513              778
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; F=$(ls ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/617b6098*/tool-results/bdr12ujoj.txt); grep -n "^[0-9]* MD\|def handover" $F | cut -c1-90 | tail -5; python3 - <<'X'
import json
cs=json.load(open('executed/epp-2025/reproduce_epp_2025.ipynb'))['cells']
k=[i for i,c in enumerate(cs) if c['cell_type']=='markdown' and '0.059' in ''.join(c['source'])][0]
for i in range(k-9,k+1):
    c=cs[i]
    for o in c.get('outputs',[]):
        print(i,(''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])))[:1700])
    if c['cell_type']=='markdown': print(i,'MD',''.join(c['source'])[:900])
X
grep -rn "0\.059" entries/epp-2025 attempts/epp-2025-01.yaml | cut -c1-160; ls executed/epp-2025/handover; grep -n "handover\|stamp\|stale" tools/entry.py | head -30; date -u
```

```
456:155 MD ### figs6-replication-pls
516:172 MD ### fig4b-mixed-voxels-cbf
533:175 MD ### fig4b-mixed-voxels-cmro2-rises
769:228 MD ## Summary
791:705:def handover(entry_dir: Path, output_dir: Path) -> int:
67 MD ### fig2d-cluster-counts

> Regional clustering of the BOLD response to CALC against CTRL gives eight clusters with positive
> and nine with negative BOLD changes.

Source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism, last paragraph; Fig. 2d(i).

Expected values: positive BOLD clusters 8 ± 0 clusters; negative BOLD clusters 9 ± 0 clusters.
68  baseline  seed                   minimum size  positive  negative  positive, fused  negative, fused
   single     0         1,000 voxels (Methods)         3         0                3                0
   single     0 code: 1,200 and 1,000 cubic mm        13         8               11                7
   single     1         1,000 voxels (Methods)         3         0                3                0
   single     1 code: 1,200 and 1,000 cubic mm        13         8               11                7
   single     2         1,000 voxels (Methods)         3         0                3                0
   single     2 code: 1,200 and 1,000 cubic mm        13         8               11                7
[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'X'
import json
cs=json.load(open('executed/epp-2025/reproduce_epp_2025.ipynb'))['cells']
on=False
for i,c in enumerate(cs):
    if i>157: break
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and s.startswith('###'): on='figs6-replication' in s; 
    if on:
        if c['cell_type']=='markdown' and 'Result' in s: print(i,'MD',s[:900])
        for o in c.get('outputs',[]):
            if 'text' in o or 'text/html' in o.get('data',{}): print(i,(''.join(o.get('text',[])) or ''.join(o['data'].get('text/plain',[])))[:1800])
X
sed -n 705,732p tools/entry.py; git check-ignore executed; date -u
```

```
146 MD ### figs6-replication-discordant

> In the replication study (10 subjects, matched voxel sizes) 40% of voxels with positive and 40%
> with negative BOLD changes are discordant.

Source: Results, High prevalence of discordant voxels among positive and negative BOLD responses, paragraph 5; Discussion, Validation of discordant hemodynamics, paragraph 2; Fig. S6b.

Expected values: discordant share of positive BOLD voxels 40 ± 4 percent; discordant share of negative BOLD voxels 40 ± 4 percent.
147       limit  baseline  seed  % discordant pos  % discordant neg  positive  negative
none (main)    single     0             34.13             51.92     13561      3902
none (main)    single     1             33.95             51.77     13344      3960
none (main)    single     2             34.31             52.07     13397      3962
none (main)    single     3             34.34             51.72     13624      3973
none (main)    single     4             34.39             51.80     13490      3975
none (main) voxelwise     0             33.74             51.57     12638      3397
none (main) voxelwise     1             33.82             52.14     12543      3441
none (main) voxelwise     2             34.04             51.69     12642      3436
none (main) voxelwise     3             33.94             51.44     12786      3447
none (main) voxelwise     4             33.79             51.58     12642      3459
 60% (code)    single     0             35.74             48.62     13561      3902
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat > $TMPDIR/w/fix6.py <<'X'
p='/tmp/claude-1001/w/spec.py';s=open(p).read()
for a,b in [("about 34% of the positive and 51% of the negative","about 34% of the positive and 52% of the negative"),
("they are about 36 and 47%","they are about 36 and 49%"),("about 28 to 43% and 43 to 60%","about 29 to 42% and 45 to 59%"),
("N, [34, 51]","N, [34, 52]"),("0.059 or more under every seed","0.057 or more under every seed"),
("so the third digit of these values changes between runs of the notebook.","so these values change a little between runs of the notebook. Over the repeats made while preparing the entry, which are not run here, the discordant shares moved by up to 2.5 percentage points and no outcome changed except that of the negative n-ratio, which crossed its tolerance.")]:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
p='/tmp/claude-1001/w/build.py';s=open(p).read()
a='from about 34 and 51% to about 36 and 47%';assert a in s
open(p,'w').write(s.replace(a,'from about 34 and 52% to about 36 and 49%'))
X
python3 $TMPDIR/w/fix6.py && $TMPDIR/w/v/bin/python $TMPDIR/w/build.py && $TMPDIR/w/v/bin/python $TMPDIR/w/t3.py 2>&1 | tail -5 | cut -c1-400
python3 - <<'X'
import json
for n in ('reproduce_epp_2025','reproduce_epp_2025_control_study'):
    a,b=[json.load(open(f'{d}/epp-2025/{n}.ipynb'))['cells'] for d in ('entries','executed')]
    j=lambda c:''.join(c['source'])
    print(n,len(a),len(b),'code same:',[j(c) for c in a if c['cell_type']=='code']==[j(c) for c in b if c['cell_type']=='code'])
    for i,(x,y) in enumerate(zip(a,b)):
        if j(x)!=j(y): print(' differs',i,x['cell_type'],j(x)[:60])
X
cmp entries/epp-2025/epp.py executed/epp-2025/epp.py; (timeout 50 python tools/entry.py check entries/epp-2025) 2>&1 | tail -2; timeout 30 python tools/entry.py handover entries/epp-2025; grep -n "runtime\|minutes\|hash\|outcome: partially" attempts/epp-2025-01.yaml entries/epp-2025/entry.yaml | head -8; git diff --stat; date -u
```

```
Counter({'reproduced': 36, 'partially_reproduced': 19, 'not_reproduced': 8}) 25 cells written
set()
Counter({'reproduced': 36, 'partially_reproduced': 19, 'not_reproduced': 8})
reproduce_epp_2025 229 229 code same: True
 differs 148 markdown **Result: not reproduced.**
Without the code's 60% limit abo
 differs 157 markdown **Result: reproduced.**
The first latent variable is signifi
reproduce_epp_2025_control_study 13 13 code same: True
cmp: executed/epp-2025/epp.py: No such file or directory
0 error(s)
attempts/epp-2025-01.yaml:57:  outcome: partially_reproduced
attempts/epp-2025-01.yaml:134:  outcome: partially_reproduced
attempts/epp-2025-01.yaml:207:  outcome: partially_reproduced
attempts/epp-2025-01.yaml:229:  outcome: partially_reproduced
attempts/epp-2025-01.yaml:274:  outcome: partially_reproduced
attempts/epp-2025-01.yaml:359:  outcome: partially_reproduced
attempts/epp-2025-01.yaml:383:  outcome: partially_reproduced
attempts/epp-2025-01.yaml:471:  outcome: partially_reproduced
Sat Jan  2 01:45:30 UTC 2027
```

**Agent**

The final run passed and the handover is built. I'm taking a last look at the plots in the final executed copies before I report.

**Agent calls Bash**

```bash
ls -la --time-sort=yes $TMPDIR/w/ex*.png 2>/dev/null || ls -lat $TMPDIR/w/ex*.png; date -u
```

```
-rw-r--r-- 1 runner runner 169035 Jan  2 01:43 /tmp/claude-1001/w/ex8.png
-rw-r--r-- 1 runner runner 247273 Jan  2 01:43 /tmp/claude-1001/w/ex7.png
-rw-r--r-- 1 runner runner 288765 Jan  2 01:43 /tmp/claude-1001/w/ex6.png
-rw-r--r-- 1 runner runner 348883 Jan  2 01:43 /tmp/claude-1001/w/ex5.png
-rw-r--r-- 1 runner runner 474032 Jan  2 01:43 /tmp/claude-1001/w/ex4.png
-rw-r--r-- 1 runner runner 462860 Jan  2 01:43 /tmp/claude-1001/w/ex3.png
-rw-r--r-- 1 runner runner 588760 Jan  2 01:43 /tmp/claude-1001/w/ex2.png
-rw-r--r-- 1 runner runner 165997 Jan  2 01:43 /tmp/claude-1001/w/ex1.png
-rw-r--r-- 1 runner runner 509462 Jan  2 01:43 /tmp/claude-1001/w/ex0.png
Sat Jan  2 01:45:35 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && v/bin/python - <<'X'
import glob
from PIL import Image
f=sorted(glob.glob('ex*.png'));print(f)
ims=[Image.open(x).convert('RGB') for x in f]
for k in range(0,len(ims),4):
    g=ims[k:k+4]; h=max(i.height for i in g); w=sum(i.width for i in g)
    o=Image.new('RGB',(w,h),'white'); x=0
    for i in g: o.paste(i,(x,0)); x+=i.width
    o.thumbnail((2400,2400)); o.save(f'fin{k//4}.png'); print(f'fin{k//4}.png',o.size)
X
```

```
['ex0.png', 'ex1.png', 'ex2.png', 'ex3.png', 'ex4.png', 'ex5.png', 'ex6.png', 'ex7.png', 'ex8.png']
fin0.png (2400, 485)
fin1.png (2400, 532)
fin2.png (1520, 581)
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fin0.png"
}
```

Result: no output.

**Message**

[Image: original 2400x485, displayed at 2000x404. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fin1.png"
}
```

Result: no output.

**Message**

[Image: original 2400x532, displayed at 2000x443. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fin2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'X'
import yaml
a=yaml.safe_load(open('attempts/epp-2025-01.yaml'))
r=a.get('claims') or a.get('results') or a.get('outcomes')
d={}
for c in r: d.setdefault(c['outcome'],[]).append((c.get('claim') or c.get('id')).split('claim:')[-1])
for k,v in d.items(): print(k,len(v),', '.join(v))
X
date -u
```

```
reproduced 36 table1-gm-baseline-values, fig2b-calc-positive-canonical, fig2b-calc-negative-near-zero, fig2c-native-calc-positive, tables1-oef-falls-calc-positive, figs2c-calc-rest-negative-none, figs2-pls-other-contrasts, figs2g-mem-positive, figs2g-mem-negative-none, figs2f-mem-positive-in-dmn, figs3a-cbf-peak-range, figs3b-negative-cbf-pattern-pet, figs3b-cbf-decreases-more-localized, figs3e-cbf-stable-6min, fig3c-discordant-share-dmn, fig3c-no-spatial-preference, abstract-forty-percent-discordant, fig3d-discordant-small-cbf, figs6-replication-small-cbf, figs6-replication-pls, figs7-davis-parameters, figs7-davis-discordant, fig3b-positive-voxels-above-unity, fig4b-concordant-only-canonical, fig4b-discordant-only-not-canonical, fig4b-mixed-voxels-cbf, fig4c-baseline-oef-order, fig5a-baseline-correlations, fig5-baseline-regression-concordant, fig5-baseline-regression-discordant, fig5-baseline-oef-dominates, fig5-discordant-lower-baseline-cmro2, fig5c-external-venous-density, fig5d-cmro2-cbf-correlation, fig5d-cmro2-oef-correlation, fig5d-cmro2-cbv-correlation
partially_reproduced 19 fig2a-pls-first-latent-variable, fig2c-native-calc-negative-none, fig2d-cmro2-in-clusters, fig2d-auditory-clusters-opposed, figs2c-calc-rest-positive, figs5-semiquantitative-calc-negative, figs2h-conjunction-voxels, figs3c-oef-homogeneity-pet, figs3d-bold-stable-3min, fig3c-discordant-shares-calc, fig3c-no-amplitude-preference, figs4-discordant-shares-other-contrasts, fig3d-concordant-n-ratios, figs6-replication-n-ratios, figs8-control-masks, fig4b-mixed-voxels-cmro2-rises, fig5b-baseline-differences, fig5-task-regression-concordant, fig5-task-regression-discordant
not_reproduced 8 fig2c-no-negative-cbv-t2star, fig2d-cluster-counts, figs1-glm-masks-confirm, figs6-replication-discordant, fig4a-voxel-classes, fig4b-voxel-class-location, fig5a-task-involved-shares, fig5c-external-qsm
Sat Jan  2 01:45:43 UTC 2027
```

**Agent**

The attempt on Epp et al. 2025 is finished: **36 claims reproduced, 19 partially reproduced, 8 not reproduced, none blocked**. `check` gives 0 errors, both notebooks ran through, and the handover is built. Nothing is committed.

**Before you commit:**
- **Two Result texts are newer than the executed copy.** After the last run I corrected rounded numbers in `figs6-replication-discordant` and `figs6-replication-pls`, plus the matching text in the record. Code cells are identical and no outcome changed. The local executed copy still shows the old wording, and the next `run` will execute everything again.
- **Stage by name:** only `entries/epp-2025/` and `attempts/epp-2025-01.yaml` are mine. `git status` also listed `.bashrc`, `.mcp.json`, `.vscode`, `scripts` and similar. I didn't create these; most look like sandbox placeholders.

## 1. Outcome per claim

| Outcome | Claims |
|---|---|
| **Reproduced (36)** | table1-gm-baseline-values, fig2b-calc-positive-canonical, fig2b-calc-negative-near-zero, fig2c-native-calc-positive, tables1-oef-falls-calc-positive, figs2c-calc-rest-negative-none, figs2-pls-other-contrasts, figs2g-mem-positive, figs2g-mem-negative-none, figs2f-mem-positive-in-dmn, figs3a-cbf-peak-range, figs3b-negative-cbf-pattern-pet, figs3b-cbf-decreases-more-localized, figs3e-cbf-stable-6min, fig3c-discordant-share-dmn, fig3c-no-spatial-preference, abstract-forty-percent-discordant, fig3d-discordant-small-cbf, figs6-replication-small-cbf, figs6-replication-pls, figs7-davis-parameters, figs7-davis-discordant, fig3b-positive-voxels-above-unity, fig4b-concordant-only-canonical, fig4b-discordant-only-not-canonical, fig4b-mixed-voxels-cbf, fig4c-baseline-oef-order, fig5a-baseline-correlations, fig5-baseline-regression-concordant, fig5-baseline-regression-discordant, fig5-baseline-oef-dominates, fig5-discordant-lower-baseline-cmro2, fig5c-external-venous-density, fig5d-cmro2-cbf-correlation, fig5d-cmro2-oef-correlation, fig5d-cmro2-cbv-correlation |
| **Partially reproduced (19)** | fig2a-pls-first-latent-variable, fig2c-native-calc-negative-none, fig2d-cmro2-in-clusters (seed-sensitive), fig2d-auditory-clusters-opposed (seed-sensitive), figs2c-calc-rest-positive, figs5-semiquantitative-calc-negative, figs2h-conjunction-voxels, figs3c-oef-homogeneity-pet, figs3d-bold-stable-3min, fig3c-discordant-shares-calc, fig3c-no-amplitude-preference, figs4-discordant-shares-other-contrasts, fig3d-concordant-n-ratios, figs6-replication-n-ratios, figs8-control-masks, fig4b-mixed-voxels-cmro2-rises, fig5b-baseline-differences, fig5-task-regression-concordant, fig5-task-regression-discordant |
| **Not reproduced (8)** | fig2c-no-negative-cbv-t2star, fig2d-cluster-counts, figs1-glm-masks-confirm, figs6-replication-discordant, fig4a-voxel-classes, fig4b-voxel-class-location, fig5a-task-involved-shares, fig5c-external-qsm |

- **Headline claim:** it holds. 37.4% of voxels are discordant overall (paper: about 40%). By sign, the shares are 23.9% of positive and 61.6% of negative voxels (paper: 31% and 66%).
- **Replication study:** 34% of positive and 52% of negative voxels are discordant (paper: 40% and 40%).
- **Closest call:** `figs6-replication-n-ratios`. With the code's baseline, the negative ratio is 1.31 by voxels, inside the 1.32 limit. It is 1.46 by medians, which is outside. I recorded partial; the by-voxel reading alone would give reproduced.

## 2. Dataset, assumptions and questions

**Dataset problems (25 findings are recorded in total, including the paper questions below):**
- **Critical:**
  - The replication R2' files hold the CALC blood-flow map.
  - Two OEF files (sub-r074 control, sub-r073 calc) hold another map.
  - sub-p029's uncorrected CALC CMRO2 is the CTRL map.
- **Major:**
  - The sub-p051 MNI BOLD is truncated, and the sub-r076 BOLD and sub-r079 T1w cannot be read.
  - Stored first-level maps have no negative values, and four do not match their subject.
  - Files are missing: the sub-p067 BOLD, sub-p028 events, 17 grey-matter maps and all confounds.
  - Three control-study runs are half length, and sub-dp021 has no localizer.
  - sub-p031 has the same M0 for control and rest.
- **Minor:** the pCASL volume order, and events files that omit CTRL and share one block order although the paper says "random".

**Assumptions:** eight claims rest on a stated assumption: figs3b-negative-cbf-pattern-pet, figs3c, figs3e, fig4a, fig4b-voxel-class-location, fig4b-concordant-only, fig4b-mixed-voxels-cbf and fig4c.

**Questions for the paper's authors:**
- How can CBV reach P < 0.001 with 10 subjects? The smallest possible P is 0.002.
- Is the CBF correction 25%, or division by 0.75?
- How were the Fig. 4 voxels selected, and why do the 87% and 16% sum to more than 100%?
- How were clusters joined by eye, and are the size limits voxels or mm³?
- What family-wise error level was used for Fig. S1?
- How were the PET comparisons and Figs. S3d and S3e made?
- Why are the Fig. 5 limits and the 60% limit in the code but not in the text?
- Is it T2' or T2*? Which is right where S5 and S1 differ, and what does the CBF mark in Table S1 mean?

**Questions to a reader:** none.

## 3. Protocol and tool points

1. **`check` can hang.** Its `LONG_LITERAL` pattern backtracks exponentially on a list of about 40 two-digit integers. This cost about 2.5 hours. I wrote the list as ranges and left the tool alone.
2. **There is no rule for randomness that cannot be seeded.** The ANTs registration differs between runs, even with a fixed seed and one thread. I gave rounded values and stated this as a deviation.
3. **Results are written before the run that prints them.** With point 2, the text can miss the executed values, and correcting it makes the run stale. I corrected the text and disclosed it above.
4. **Some criteria leave cases open.** Examples are only OEF failing in `fig2c-native-calc-negative-none`, and the positive part holding while the comparison fails in `figs2c-calc-rest-positive`. I recorded partial.
5. **"Under one reading" is unclear.** It does not say whether it covers partial outcomes, or the choice of PLS baseline for clusters. I ran every reading and reported the spread.

## 4. Runtime and failures

- **Final run:** 22 min 50 s in total, with 1,110 s for the main notebook and 252 s for the control study.
- **Failures:** apart from the `check` hang, a scratch-folder `rm` was denied. I did not retry it and did not need it.
- **Plots:** I viewed them all after the 01:10 run, and again as small contact sheets after the final one. I saw no problems.

## End of run

184 turns, 289 minutes, $20.07 at API prices, result: success.
