# bierlich-2024 · author-revise-1 · run 50778505840

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/bierlich-2024/verifier-1-report.md; ls entries/bierlich-2024 entries/bierlich-2024/*
```

```
Mon Dec 21 10:32:03 UTC 2026
**A. Outcomes** (18 claims in the claims file; 15 tested by the notebooks, 3 blocked)

| claim id | my outcome | reason |
|---|---|---|
| sample-analysed | reproduced | NB1 cell 11: `sync.mat` has 25 TD and 26 ASD rows, and the group labels in the ratings file agree with every row (cell 3, agree = 1.0). Sex is not deposited, but the criterion only needs the counts. |
| table1-groups-matched-age-iq | blocked (data_missing) | I checked the OSF file tree through the API. Age, CFT-20-R and MWT-B appear in no file whose columns the notebook printed, and no file name suggests demographics. |
| table1-groups-differ-aq-adc | blocked (data_missing) | AQ is missing. The ADC half can be tested and passes: means 58.92 and 18.00, log BF10 25.513 against 25.115 ± 2.51 (NB1 cell 13). |
| roi-ips-modulation | reproduced | All 10 reported clusters are found with exactly the reported sizes, peak t and peaks (NB1 cell 16). In 2 of 5 seeds an 11th cluster appears (81 voxels, −52 −20 42, p ≈ 0.049; cell 17). |
| roi-ips-no-group-difference | reproduced | No cluster in either direction under any of the 5 seeds. Smallest corrected p: 1.0 for TD−ASD, ≥ 0.407 for ASD−TD (cell 19). |
| roi-task-nonautistic-greater | reproduced | Exactly 3 right-hemisphere clusters (174, 164, 105 voxels; t 5.08, 4.53, 4.54) at the reported peaks, in all seeds (cell 21). |
| roi-task-no-autistic-greater | reproduced | No cluster; smallest corrected p ≥ 0.886 (cell 23). |
| wb-ips-modulation | reproduced | 9 of 9 clusters, both SPL clusters among them, with exact sizes and t (NB2 cell 6). One seed adds a 10th cluster (180 voxels, p 0.049). |
| wb-task-nonautistic-greater-mfg | reproduced | The right MFG cluster is the only one (189 voxels, t 5.08) in every seed, with p between 0.043 and 0.049; ASD−TD has no cluster (p ≥ 0.44). The intersection-mask reading gives the same result (NB2 cells 8–9). |
| wb-ips-no-group-difference | reproduced | No cluster in either direction under either
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; grep -n "^#" docs/protocol.md
```

```
819 docs/protocol.md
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
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,215p docs/protocol.md; sed -n 300,374p docs/protocol.md; sed -n 483,819p docs/protocol.md
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested
   - `metadata_insufficient`: the data are there but cannot be interpreted or
     linked, for lack of a description, label, identifier or mapping.
   - `methods_underspecified`: neither the paper nor its code fixes the
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep bierlich; cat attempts/bierlich-2024-01.yaml; ls questions | grep bierlich; ls executed/bierlich-2024 2>/dev/null
```

```
bierlich-2024-01.yaml
schema_version: 3
id: bierlich-2024-01
datasets:
- archive: osf
  id: cw7n4
  version: "2026-11-05T08:54:19.121750"
  relation: primary
paper: doi:10.1002/hbm.70052
date: 2026-12-21
entry: bierlich-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 328 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/bierlich-2024/result.json | head -50; cat entries/bierlich-2024/entry.yaml; cat entries/bierlich-2024/requirements.in; wc -l entries/bierlich-2024/ips_fmri.py; ls claims* papers 2>/dev/null | head; ls paper
```

```
{
 "entry": "bierlich-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "01_sample_roi_ratings.ipynb",
   "ok": true,
   "seconds": 395,
   "error": null
  },
  {
   "notebook": "02_whole_brain.ipynb",
   "ok": true,
   "seconds": 800,
   "error": null
  },
  {
   "notebook": "03_dyad_composition.ipynb",
   "ok": true,
   "seconds": 1063,
[... 65 more lines not kept]
```

**Agent**

Full run takes about 48 min, so there's time for one rerun after edits. Next I'll read the claims file and the notebooks.

**Agent calls Bash**

```bash
grep -n "id:\|criterion\|p < 0.05\|p<0.05" claims/bierlich-2024.yaml | head -60; grep -n -A30 "id: dyad-composition-no-effect" claims/bierlich-2024.yaml
```

```
63:# Open details shared by the fMRI claims (each criterion says which it uses):
80:  id: cw7n4
83:- id: sample-analysed
97:  criterion: Counts of participants are exact, so the tolerance is zero. Reproduced when the
101:- id: table1-groups-matched-age-iq
127:  criterion: As in the Table 1 legend and Methods, a Bayesian Mann-Whitney U test for age and
134:- id: table1-groups-differ-aq-adc
160:  criterion: Tests as in table1-groups-matched-age-iq (Bayesian Mann-Whitney U for AQ, Bayesian
165:- id: roi-ips-modulation
202:  criterion: Subject-level cope1 (IPS modulator) of the 51 participants, one-sample test with
217:- id: roi-ips-no-group-difference
224:  criterion: A claim of absence, judged on the paper's test. Subject-level cope1, unpaired test
227:    when no cluster reaches corrected p < 0.05 in either contrast; not reproduced when one does.
230:- id: roi-task-nonautistic-greater
271:  criterion: Subject-level cope2 (the task regressor without modulator; the Methods' "effect of
273:    TD-ASD [1 -1], in the ROI mask, -C 3.1, 5000 permutations, corrected p < 0.05 (details C, S,
277:- id: roi-task-no-autistic-greater
283:  criterion: A claim of absence, judged on the paper's test. Subject-level cope2, contrast
285:    reaches corrected p < 0.05; not reproduced when one does. The maximum t and smallest
287:- id: wb-ips-modulation
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
ls questions | head; f=$(ls questions/*.yaml | head -1); cat $f | head -40; grep -n -i "cluster.mass\|cluster-mass\|TFCE" paper/10.1002-hbm.70052.txt | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/bierlich-2024; python - <<'EOF'
import json
for nb in ['01_sample_roi_ratings.ipynb','02_whole_brain.ipynb','03_dyad_composition.ipynb','04_tfce_summary.ipynb']:
    d=json.load(open(nb))
    print('=====',nb)
    for i,c in enumerate(d['cells']):
        src=''.join(c['source'])
        print(f'--- [{i}] {c["cell_type"]} tags={c.get("metadata",{}).get("tags")}')
        print(src[:600])
EOF
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc08a-0c91-4510-ac80-fe4aac101cbd/tool-results/b1yr508rb.txt

Preview (first 2KB):
===== 01_sample_roi_ratings.ipynb
--- [0] markdown tags=None
# Reproducing Bierlich et al. (2024): sample, ROI analysis, ratings (notebook 1 of 3)

Paper: Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner (2024),
"Neural Mechanisms of Social Interaction Perception: Observing Interpersonal Synchrony Modulates Action
Observation Network Activation and Is Spared in Autism", Human Brain Mapping, doi:10.1002/hbm.70052.

Dataset: OSF project cw7n4 ("Neural Processing of Interactional Synchrony in Autism Spectrum Disorder"),
folder "Interpersonal synchrony modulates neuronal processing in the Action Observation Network and is
--- [1] code tags=None
import time, resource
import numpy as np, pandas as pd
import ips_fmri as H
pd.set_option("display.width", 200); pd.set_option("display.max_colwidth", 80)
T0 = time.time()
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a16fc08a-0c91-4510-ac80-fe4aac101cbd/tool-results/b1yr508rb.txt"
}
```

```
1	===== 01_sample_roi_ratings.ipynb
2	--- [0] markdown tags=None
3	# Reproducing Bierlich et al. (2024): sample, ROI analysis, ratings (notebook 1 of 3)
4	
5	Paper: Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner (2024),
6	"Neural Mechanisms of Social Interaction Perception: Observing Interpersonal Synchrony Modulates Action
7	Observation Network Activation and Is Spared in Autism", Human Brain Mapping, doi:10.1002/hbm.70052.
8	
9	Dataset: OSF project cw7n4 ("Neural Processing of Interactional Synchrony in Autism Spectrum Disorder"),
10	folder "Interpersonal synchrony modulates neuronal processing in the Action Observation Network and is
11	--- [1] code tags=None
12	import time, resource
13	import numpy as np, pandas as pd
14	import ips_fmri as H
15	pd.set_option("display.width", 200); pd.set_option("display.max_colwidth", 80)
16	T0 = time.time()
17	man = pd.DataFrame(H.MANIFEST, columns=["path", "download", "version", "size", "sha256"])
18	print(len(man), "files pinned; versions:", man.version.value_counts().to_dict())
19	print(man[["path", "version", "sha256"]].to_string())
20	--- [2] markdown tags=None
[... 565 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "def \|0.05\|<= \|thr\b" ips_fmri.py | head -80; grep -n "rds\|conv_brms\|rapport\|perceived\|corrp\|cluster-summary\|cluster_summary" ips_fmri.py | head -40
```

```
33:  (p <= 0.05), multiplied by the raw t map, clusters of the non-zero voxels (FSL `cluster`,
215:    ('Data/fMRI/subj-level-stat-maps/dyad-type/cope4/sub-09_cope4.nii.gz', 'https://osf.io/download/98mhu/', 1, 758032, 'e567d9e708d49508fc1c9a11bc8da1a51a300a056b769369b19bcaa59ff24686'),
332:    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-27_cope1.nii.gz', 'https://osf.io/download/65c5fdc83280d80ce0a3ad18/', 1, 776295, '0d2e8d6e0b2582a01d357000513e1463bb8a2ff1a52cd6f6138c1f2a63cb675d'),
343:    ('Data/fMRI/subj-level-stat-maps/sync/cope1/sub-42_cope1.nii.gz', 'https://osf.io/download/65c5fdd41a30ef0d5fc33dcf/', 1, 775946, '424c6798fc3f70905c933524ffb161d250ca7c7f8cbdd454657b1b259d19dd2e'),
402:    ('Data/fMRI/subj-level-stat-maps/sync/cope2/sub-50_cope2.nii.gz', 'https://osf.io/download/65c5fe009b32ca0dac97ef1b/', 1, 838958, '0503418efe617397323a020eb1d142d1fc3906b030510d2cde67f813449da4af'),
416:    ('Data/fMRI/subj-level-stat-maps/sync/cope3/sub-05_cope3.nii.gz', 'https://osf.io/download/65c5fe413280d80cdaa3b21a/', 1, 813749, '25aad2d93a629d3337c9e71d0df39bd612829ac4868dc0c0519d921d29b20a0c'),
524:    ('Scripts/preproc_analysis/fMRIanalysis/group-level/ctrl/6b_concatenate-inputs.bash', 'https://osf.io/download/65c606793280d80ce6a3aa0b/', 1, 3167, '4111e8ce1243b8ba87e5dcba2592259dcacb944a0105c04cc9352c5a0d99a0af'),
566:def read_bytes(rel: str, tries: int = 10) -> bytes:
584:def file_info(rel: str) -> dict:
589:def read_csv(rel: str, **kw) -> pd.DataFrame:
593:def read_text(rel: str) -> str:
597:def read_nifti(rel: str) -> nib.Nifti1Image:
601:def paths(prefix: str) -> list[str]:
611:def subjects(model: str = "sync", cope: int = 1) -> list[str]:
617:def load_maps(model: str, kind: str, subs: list[str], workers: int = 2):
619:    def one(s):
633:def read_fsl_matrix(rel: str) -> np.ndarray:
638:def claim_seed(claim_id: str) -> int:
642:def vox_to_mni(ijk, affine) -> np.ndarray:
649:def t_one_sample(Y: np.ndarray, signs: np.ndarray | None = None) -> np.ndarray:
[... 63 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "offset": 1,
 "limit": 60
}
```

```
1	"""Loading and group-level statistics for the OSF project cw7n4 (Bierlich et al. 2024).
2	
3	Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner (2024),
4	Human Brain Mapping, doi:10.1002/hbm.70052. The project holds, for the 51 analysed participants,
5	the FSL FEAT subject-level contrast maps (copes) in MNI152NLin6Asym space on a 2 mm grid, the
6	subject brain masks, the paper's design files and ROI mask, the deposited randomise outputs, the
7	preprocessed naturalness ratings, and (in the folder of a companion study, Bierlich, Scheel, et
8	al.) the IPS each participant produced in a conversation task. No raw MRI, demographic or
9	questionnaire data are deposited (Data/README.txt).
10	
11	Every file is streamed from OSF Storage at the version pinned in `MANIFEST` (taken from the
12	registry's target list, targets/osf.json, built when the project was last modified
13	2026-11-05T08:54:19), read into memory with fsspec given the file's size, and its SHA-256 is
14	checked. Nothing is written to disk.
15	
16	Where the parameters come from:
17	
18	- Group-level tests reimplement FSL randomise as the paper's scripts call it
19	  (Scripts/.../group-level/hyp/3c_*, exp/sync/4c_*, ctrl/6c_*, exp/dyad-type/5c_*; claims
20	  file header): GLM t statistic, 5000 permutations (sign flips for a one-sample test, which is
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "offset": 540,
 "limit": 120
}
```

```
540	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4c_run_randomise_uptt.bash', 'https://osf.io/download/w7nfq/', 1, 839, '414cad098ffa099c06d16bd5c507da5a38018e74e757fa08915530e6e4bd8f7d'),
541	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4d_get_randomise_output_ostt.bash', 'https://osf.io/download/65c606cf1a30ef0d6dc33f52/', 1, 871, '073a82f0b375a1da45b2f7260aa4a97d6cfd314397aff9d7d5368e7fef1736fe'),
542	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/4d_get_randomise_output_uptt.bash', 'https://osf.io/download/65c606d31a30ef0d68c3422b/', 1, 1628, 'e7bbc381391114385d4dfd9152804b4aaa423c60db8066c3b30c57d453dcc844'),
543	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync.con', 'https://osf.io/download/65c606d235be200d77a5009e/', 1, 206, 'b1def6c521e69c4e5902de54e3c4fb3d060b2fe538bb785344fc34e8e565cd75'),
544	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync.mat', 'https://osf.io/download/65c606d335be200d68a50288/', 1, 1450, 'ca2ab7007a8fa57503c0f0f04692c08df5330b23473ed54e67a0bc904f74dfb4'),
545	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync_pooled.con', 'https://osf.io/download/65c606d53280d80ce7a3aacc/', 1, 126, '6b41575e78eee45ac35022fd5f47aebd2b5a61b4f346f12c2bec4951b6d40c8a'),
546	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/exp/sync/sync_pooled.mat', 'https://osf.io/download/65c606d6435c450ce4da7463/', 1, 774, 'ff22b71ddaef3811a6e5d52714d5c9ed171d22333aeef0528b30fb04b5590448'),
547	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/3a_group-level_hyp.bash', 'https://osf.io/download/9twb7/', 1, 97, '9c2d87b944b03705e5a4ebf976a7f5952484e0e72806d066dd23e46a9ac7a170'),
548	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/hyp/3b_concatenate-inputs.bash', 'https://osf.io/download/u8yc2/', 1, 3372, '2d403169548d80b86f724f45c262f224cf4edccd053167c831266ddb22169de5'),
549	    ('Scripts/preproc_analysis/fMRIanalysis/group-level/
[... 110 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "offset": 684,
 "limit": 130
}
```

```
684	def cluster_masses(vol: np.ndarray, thresh: float):
685	    lab, k = ndimage.label(vol > thresh, structure=S26)
686	    if k == 0:
687	        return lab, np.zeros(0)
688	    return lab, np.bincount(lab.ravel(), weights=vol.ravel())[1:]
689	
690	
691	_STATE: dict = {}
692	
693	
694	def _stat_chunk(P):
695	    """t maps (k, V) for permutations P under the design held in _STATE."""
696	    st = _STATE
697	    if st["kind"] == "signflip":
698	        return t_one_sample(st["Y"], P)
699	    # Freedman-Lane: residuals of Y on the nuisance Z permuted, t of the interest column x
700	    # (Frisch-Waugh: x_r = x residualised on Z; Rz = Y residualised on Z).
701	    inv = np.argsort(P, axis=1)
702	    W = st["xr"][inv]                       # (k, n)
703	    num = W @ st["Rz"]                      # x_r' Rz[perm]
[... 110 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "offset": 955,
 "limit": 165
}
```

```
955	
956	
957	# ---------------------------------------------------------------- cluster tables
958	
959	def cluster_table(tmap: np.ndarray, pmap: np.ndarray, affine, alpha=0.05, nmax=6) -> pd.DataFrame:
960	    """Clusters of the significant voxels (p <= alpha), as 4d_get_randomise_output does."""
961	    sig = (pmap <= alpha) & (tmap > 0)
962	    lab, k = ndimage.label(sig, structure=S26)
963	    rows = []
964	    mx = ndimage.maximum_filter(np.where(sig, tmap, -np.inf), footprint=S26, mode="constant",
965	                                cval=-np.inf)
966	    for c in range(1, k + 1):
967	        vox = lab == c
968	        tv = np.where(vox, tmap, -np.inf)
969	        peak = np.unravel_index(np.argmax(tv), tmap.shape)
970	        lm = np.argwhere(vox & (tmap >= mx))
971	        lm = lm[np.argsort(-tmap[tuple(lm.T)])][:nmax]
972	        rows.append({"size": int(vox.sum()), "max_t": float(tmap[peak]),
973	                     "peak_mni": tuple(np.round(vox_to_mni(peak, affine)[0]).astype(int)),
974	                     "p_corr": float(pmap[peak]),
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls targets | head; python - <<'EOF'
import json
d=json.load(open('targets/osf.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else len(d))
EOF
grep -o '"[^"]*\(mod_full_IDint\|conv_brms\|rapport_preprocessed\|perceived-synchrony_preprocessed\)[^"]*"' targets/osf.json | head
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
<class 'dict'> ['schema_version', 'archive', 'generated', 'source', 'note']
"Neural processing of social reciprocity in autism/Data/behavioral/perceived-synchrony_preprocessed.csv"
"Neural processing of social reciprocity in autism/Data/behavioral/rapport_preprocessed.csv"
"Interpersonal synchrony modulates neuronal processing in the Action Observation Network and is spared in autism/Data/behavioral/mod_full_IDint.rds"
"Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/conv_brms.R"
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
d=json.load(open('targets/osf.json'))
print({k:(v if not isinstance(v,(list,dict)) else type(v)) for k,v in d.items()})
s=json.dumps(d)
import re
for name in ['mod_full_IDint.rds','conv_brms.R','rapport_preprocessed.csv','perceived-synchrony_preprocessed.csv','data-for-analysis.csv']:
    i=s.find(name); print(s[i-300:i+400]); print('----')
EOF
grep -n "data-for-analysis\|CONVERSATION_CSV =" entries/bierlich-2024/ips_fmri.py | head
```

```
{'schema_version': 1, 'archive': 'osf', 'generated': '2026-12-08T08:59:54+00:00', 'source': 'https://api.osf.io/v2, chosen by hand (tools/build_osf_targets.py)', 'note': 'OSF projects chosen by hand: Haley et al. 2018 from the Kavli NCE list, and projects that hold the data of a published paper whose PsyArXiv preprint links to them.', 'counts': <class 'dict'>, 'targets': <class 'list'>}
56": "eea371785eee3e615cc22b8b6cff84219aa7cf0fbb2356cde94a3d14ab5218cb", "modified": "2024-02-09T10:18:17.790086", "download": "https://osf.io/download/ys8cq/"}, {"path": "Interpersonal synchrony modulates neuronal processing in the Action Observation Network and is spared in autism/Data/behavioral/mod_full_IDint.rds", "provider": "osfstorage", "size": 8074749, "file_id": "65c5fbea9b32ca0da697f2a7", "version": 1, "md5": "7d4fe791b531bf81f6ba71f1c894018f", "sha256": "9a1508422b0a407bbef047e08029be10234197c8bffc146f8b606a689403facd", "modified": "2024-02-09T10:18:18.256209", "download": "https://osf.io/download/65c5fbea9b32ca0da697f2a7/"}, {"path": "Interpersonal synchrony modulates neuronal p
----
c5c444b8d36368", "sha256": "e3016b141395925626da11f7e8fa10ddd37f60f7dbba6b53b5b289e480a3ee65", "modified": "2024-08-06T14:34:43.534907", "download": "https://osf.io/download/8ruv6/"}, {"path": "Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/conv_brms.R", "provider": "osfstorage", "size": 33727, "file_id": "66b234843c272e14ec519d53", "version": 1, "md5": "a7707a27916de2e933d9e938b1dd0be5", "sha256": "b94997f72d6639249741941ba940d7011122c45aec27d9f159c70778a04494fb", "modified": "2024-08-06T14:34:44.067915", "download": "https://osf.io/download/txgms/"}, {"path": "Attenuated behavioral interpersonal synchrony in autistic adults is not 
----
"version": 1, "md5": "5d42714fe68c3967c46cda8e75d44a4b", "sha256": "7549b5cbf85f65c77784beab2ef5a49eaa334ab34888be6f7f13c535b82b2bb1", "modified": "2023-12-01T13:44:36.510763", "download": "https://
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -o mod.rds "https://osf.io/download/65c5fbea9b32ca0da697f2a7/?version=1" && sha256sum mod.rds && curl -sL -o conv_brms.R "https://osf.io/download/txgms/?version=1" && curl -sL -o rapport.csv "https://osf.io/download/b2t37/?version=1" && curl -sL -o perc.csv "https://osf.io/download/zd6bk/?version=1" && sha256sum conv_brms.R rapport.csv perc.csv; head -3 rapport.csv perc.csv; which R Rscript; python -c "import rdata" 2>&1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv rv && rv/bin/pip -q install rdata pandas 2>&1 | tail -2; rv/bin/python - <<'EOF'
import rdata
try:
    p = rdata.parser.parse_file("mod.rds", extension=None)
    print("parsed", type(p.object))
    o = p.object
    # find attribute names
    attrs = o.attributes
    print(o.info.type, [ (a.tag.value.value if a.tag else None) for a in []])
except Exception as e:
    import traceback; traceback.print_exc()
EOF
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/rv/bin/python -m pip install --upgrade pip
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
  File "/tmp/claude-1001/rv/lib/python3.13/site-packages/rdata/parser/_parser.py", line 1146, in parse_file
    return parse_data(
        data,
    ...<2 lines>...
        extension=extension,
    )
  File "/tmp/claude-1001/rv/lib/python3.13/site-packages/rdata/parser/_parser.py", line 1287, in parse_data
    return parse_function(
        new_data,  # type: ignore [arg-type]
    ...<2 lines>...
        extension=extension,
    )
  File "/tmp/claude-1001/rv/lib/python3.13/site-packages/rdata/parser/_parser.py", line 1287, in parse_data
    return parse_function(
        new_data,  # type: ignore [arg-type]
    ...<2 lines>...
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import gzip, re, bz2, lzma
raw=open('mod.rds','rb').read()
print(raw[:4])
try: b=gzip.decompress(raw)
except Exception as e:
    try: b=bz2.decompress(raw)
    except Exception: b=lzma.decompress(raw)
print(len(b), b[:20])
ids=sorted({int(m) for m in re.findall(rb"r_ID\[(\d+),Intercept\]", b)})
print(len(ids), ids)
for pat in [rb"resp ~[^\x00]{0,200}", rb"b_group1:sync_cent", rb"Intercept\[1\]"]:
    m=re.search(pat,b); print(pat, m.group(0)[:200] if m else None)
EOF
```

```
b'\x1f\x8b\x08\x00'
11228247 b'X\n\x00\x00\x00\x03\x00\x04\x02\x02\x00\x03\x05\x00\x00\x00\x00\x05UT'
59 [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62]
b'resp ~[^\\x00]{0,200}' None
b'b_group1:sync_cent' b'b_group1:sync_cent'
b'Intercept\\[1\\]' b'Intercept[1]'
Shell cwd was reset to
```

**Agent**

The deposited ratings model (`mod_full_IDint.rds`) has random intercepts for 59 participants, IDs 4 to 62, so it settles the 59-versus-51 question in favour of reading i. Now I'll check conv_brms.R.

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n "sync_head\|brm(\|_h\b\|_m\b\|hobb\|movie\|# " conv_brms.R | head -60
```

```
2:# Title: Bayesian Linear Model Analysis with brms
3:# https://osf.io/cw7n4
21:# Initialize script -------------------------------------------------------
23:# clear environment
26:# setup stuff for cmdstanr
27:use_cmdstanr <- getOption("SBC.vignettes_cmdstanr", TRUE) # Set to false to use rstan instead
36:# Using parallel processing
40:# The fits are very fast,
41:# so we force a minimum chunk size to reduce overhead of
42:# paralellization and decrease computation time.
45:# Setup caching of results
55:# set cores automatically to maximize computational power
59:# Model - WITHOUT PST (n = 61) ---------------------------------------------
61:## if starting from here, remember to load the initalizing lines for
62:## paralellization of SBC and cache_dir generation
64:# load dir
70:  select(ID, group, PS_score, sync_head_h, sync_head_m,
71:         mq_head_m, ADC, thre, Confederate) %>%
72:  mutate(ADC_cent = scale(log(ADC), scale = T, center = T), # log-tr, scaled, cent
73:         thre_cent = scale(log(thre), scale = T, center = T), # log-tr, scaled, cent
[... 41 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "offset": 826,
 "limit": 32
}
```

```
826	
827	
828	@njit(cache=True)
829	def _max_cluster_mass_core(t, nbr, thresh):
830	    V = t.shape[0]
831	    parent = np.arange(V)
832	    mass = np.zeros(V)
833	    for v in range(V):
834	        if t[v] > thresh:
835	            for q in range(nbr.shape[1]):
836	                u = nbr[v, q]
837	                if u >= 0 and u < v and t[u] > thresh:
838	                    ru = _find(parent, u)
839	                    rv = _find(parent, v)
840	                    if ru != rv:
841	                        parent[rv] = ru
842	    best = 0.0
843	    for v in range(V):
844	        if t[v] > thresh:
845	            r = _find(parent, v)
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/bierlich-2024; python - <<'EOF'
import json
for nb,cells in [('01_sample_roi_ratings.ipynb',[17,18,24]),('02_whole_brain.ipynb',[6,9])]:
    d=json.load(open(nb))
    for i in cells:
        c=d['cells'][i]
        for o in c.get('outputs',[]):
            print(''.join(o.get('text',''))[:3500])
EOF
```

```
24 s
   size     max_t        peak_mni  p_corr
0  1917  5.945670    (46, -68, 6)  0.0002
1  1245  5.426690    (42, 16, 28)  0.0004
2   500  4.677119     (10, 2, 52)  0.0038
3   403  4.697140  (-20, -12, 64)  0.0064
4   389  5.281484   (-50, -70, 8)  0.0058
5   279  4.567160   (50, -16, -8)  0.0120
6   171  4.929525   (-36, 20, 26)  0.0218
7   163  4.323759   (32, -32, 46)  0.0256
8    92  3.834060  (-58, -40, 26)  0.0456
9    87  4.297978  (-42, -36, 50)  0.0472
                   region  size     t  found_a  found_b  match  nearest_local_max_mm  found  found_size  found_max_t      found_peak
0                   R LOC  1917  5.95     True     True      0                   0.0   True        1917         5.95    (46, -68, 6)
1  R IFG pars opercularis  1245  5.43     True     True      1                   0.0   True        1245         5.43    (42, 16, 28)
2                   L LOC   389  5.28     True     True      4                   0.0   True         389         5.28   (-50, -70, 8)
3                   L MFG   171  4.93     True     True      6                   0.0   True         171         4.93   (-36, 20, 26)
4            L precentral   403  4.70     True     True      3                   0.0   True         403         4.70  (-20, -12, 64)
5                   R SMA   500  4.68     True     True      2                   0.0   True         500         4.68     (10, 2, 52)
6                   R STG   279  4.57     True     True      5                   0.0   True         279         4.57   (50, -16, -8)
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/bierlich-2024; python - <<'EOF'
import json
d=json.load(open('02_whole_brain.ipynb'))
c=d['cells'][19]
print(''.join(c['source']))
for o in c.get('outputs',[]):
    print(''.join(o.get('text',''))[:5000])
EOF
```

```
gTD = X[:, 0]; gASD = X[:, 1]
def designs(v):
    v = v - v.mean()
    return {"a: pooled slope": dict(x=v, Z=np.ones((51, 1))),
            "a: slope TD - ASD": dict(x=v * gTD, Z=np.column_stack([gTD, gASD, v])),
            "b: pooled slope, group means": dict(x=v, Z=np.column_stack([gTD, gASD]))}
cols = {"sync_head_m": conv.loc[ids, "sync_head_m"].values, "sync_head_h": conv.loc[ids, "sync_head_h"].values,
        "mean of h and m": conv.loc[ids, ["sync_head_h", "sync_head_m"]].mean(axis=1).values}
seeds = H.seeds_for("wb-no-association-with-produced-ips")
rows = []
T_ = time.time()
for cname, v in cols.items():
    for dname, d in designs(v).items():
        if cname != "sync_head_m" and dname.startswith("b"):
            continue
        use = seeds if (cname == "sync_head_m" and dname.startswith("a")) else seeds[:1]
        _, r = H.run_test(Y1, nz1, aff, "fl", use, x=d["x"], Z=d["Z"], signs=(1.0, -1.0))
        for (s, sg), rr in r.items():
            rows.append({"IPS": cname, "design": dname, "sign": "+" if sg > 0 else "-", "seed": s,
                         "n_clusters": len(rr["table"]), "min_corr_p": round(rr["min_p"], 4), "max_t": round(rr["max_t"], 2),
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd entries/bierlich-2024; grep -n "_max_cluster_mass\|cluster_masses\|thresh=st\|st\[\"thresh\"\]" ips_fmri.py; sed -n 60,75p ips_fmri.py
```

```
Mon Dec 21 10:34:25 UTC 2026
684:def cluster_masses(vol: np.ndarray, thresh: float):
726:                out[j, s] = _max_cluster_mass(ts, st["nbr26"], st["thresh"])
801:    lab, mass = cluster_masses(np.where(mask, tmap, 0.0), thresh)
829:def _max_cluster_mass_core(t, nbr, thresh):
853:def _max_cluster_mass(t, nbr26, thresh):
855:    return _max_cluster_mass_core(np.ascontiguousarray(t, dtype=np.float64), nbr26, float(thresh))
from numba import njit
from scipy import ndimage

OSF_PROJECT = "cw7n4"
PUBLISHED_VERSION = "2026-11-05T08:54:19.121750"
PAPER_KEY = "bierlich-2024"
CONVERSATION_CSV = ("Attenuated behavioral interpersonal synchrony in autistic adults is not "
                    "explained by perception of timing/data-for-analysis.csv")

# (path below the paper's folder, download address, version, size in bytes, sha256)
MANIFEST = [
    ('Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/data-for-analysis.csv', 'https://osf.io/download/nzxuy/', 1, 8763, 'a62c334b84012f99fb776e32ceb7e6162e7f7b5f3bfef24bd94764d71da475ba'),
    ('Data/README.txt', 'https://osf.io/download/qjhuk/', 1, 276, '77cc6a2cb6128b76cf9aef2bd60098e9a5704c2bf166bc4aeab3ba6f8f0aaaa1'),
[... 3 more lines not kept]
```

**Agent**

Now the helper edits: manifest entries for the four files, an option for the cluster-mass definition, a strict p < 0.05, and a comparison with the deposited maps.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "old_string": "    ('Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/data-for-analysis.csv', 'https://osf.io/download/nzxuy/', 1, 8763, 'a62c334b84012f99fb776e32ceb7e6162e7f7b5f3bfef24bd94764d71da475ba'),\n    ('Data/README.txt',",
 "new_string": "    ('Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/data-for-analysis.csv', 'https://osf.io/download/nzxuy/', 1, 8763, 'a62c334b84012f99fb776e32ceb7e6162e7f7b5f3bfef24bd94764d71da475ba'),\n    ('Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/conv_brms.R', 'https://osf.io/download/txgms/', 1, 33727, 'b94997f72d6639249741941ba940d7011122c45aec27d9f159c70778a04494fb'),\n    ('Neural processing of social reciprocity in autism/Data/behavioral/rapport_preprocessed.csv', 'https://osf.io/download/b2t37/', 1, 4143, '9e3126cf0884b54785a1104182ab64808fe21e94fc4503ec4205fc3cca4b6b87'),\n    ('Neural processing of social reciprocity in autism/Data/behavioral/perceived-synchrony_preprocessed.csv', 'https://osf.io/download/zd6bk/', 1, 3698, '7549b5cbf85f65c77784beab2ef5a49eaa334ab34888be6f7f13c535b82b2bb1'),\n    ('Data/behavioral/mod_full_IDint.rds', 'https://osf.io/download/65c5fbea9b32ca0da697f2a7/', 1, 8074749, '9a1508422b0a407bbef047e08029be10234197c8bffc146f8b606a689403facd'),\n    ('Data/README.txt',"
}
```

```
The file entries/bierlich-2024/ips_fmri.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "old_string": "def cluster_masses(vol: np.ndarray, thresh: float):\n    lab, k = ndimage.label(vol > thresh, structure=S26)\n    if k == 0:\n        return lab, np.zeros(0)\n    return lab, np.bincount(lab.ravel(), weights=vol.ravel())[1:]",
 "new_string": "def cluster_masses(vol: np.ndarray, thresh: float, excess: bool = False):\n    \"\"\"Clusters of vol > thresh and their mass: the sum of the values, or with excess=True the\n    sum of the values minus thresh (the alternative definition, checked against the deposited\n    corrected-p maps in the notebooks).\"\"\"\n    lab, k = ndimage.label(vol > thresh, structure=S26)\n    if k == 0:\n        return lab, np.zeros(0)\n    w = vol - thresh if excess else vol\n    return lab, np.bincount(lab.ravel(), weights=np.where(lab > 0, w, 0.0).ravel())[1:]"
}
```

```
The file entries/bierlich-2024/ips_fmri.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "old_string": "                out[j, s] = _max_cluster_mass(ts, st[\"nbr26\"], st[\"thresh\"])",
 "new_string": "                out[j, s] = _max_cluster_mass(ts, st[\"nbr26\"], st[\"thresh\"], st.get(\"excess\", False))"
}
```

```
The file entries/bierlich-2024/ips_fmri.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "old_string": "def permutation_null(st, seed, n_perm=5000, signs=(1.0,), thresh=3.1, tfce=False,\n                     workers=4, chunk=50):\n    \"\"\"Null distribution of the maximum cluster mass (or TFCE) for each sign of the contrast,\n    from n_perm permutations drawn with `seed`, the first one the identity.\"\"\"",
 "new_string": "def permutation_null(st, seed, n_perm=5000, signs=(1.0,), thresh=3.1, tfce=False,\n                     workers=4, chunk=50, excess=False):\n    \"\"\"Null distribution of the maximum cluster mass (or TFCE) for each sign of the contrast,\n    from n_perm permutations drawn with `seed`, the first one the identity. excess=True uses\n    the sum of t - thresh as the mass (alternative definition, for the check only).\"\"\""
}
```

```
The file entries/bierlich-2024/ips_fmri.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "old_string": "    st = dict(st, P=P, signs=list(signs), thresh=thresh, tfce=tfce)",
 "new_string": "    st = dict(st, P=P, signs=list(signs), thresh=thresh, tfce=tfce, excess=excess)"
}
```

```
The file entries/bierlich-2024/ips_fmri.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "old_string": "@njit(cache=True)\ndef _max_cluster_mass_core(t, nbr, thresh):",
 "new_string": "@njit(cache=True)\ndef _max_cluster_mass_core(t, nbr, thresh, sub):"
}
```

```
The file entries/bierlich-2024/ips_fmri.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/bierlich-2024/ips_fmri.py",
 "old_string": "            mass[r] += t[v]\n    for v in range(V):\n        if mass[v] > best:\n            best = mass[v]\n    return best\n\n\ndef _max_cluster_mass(t, nbr26, thresh):\n    \"\"\"Largest cluster mass (sum of t over 26-connected voxels with t > thresh), in mask order.\"\"\"\n    return _max_cluster_mass_core(np.ascontiguousarray(t, dtype=np.float64), nbr26, float(thresh))",
 "new_string": "            mass[r] += t[v] - sub\n    for v in range(V):\n        if mass[v] > best:\n            best = mass[v]\n    return best\n\n\ndef _max_cluster_mass(t, nbr26, thresh, excess=False):\n    \"\"\"Largest cluster mass (sum of t over 26-connected voxels with t > thresh; with excess=True\n    the sum of t - thresh), in mask order.\"\"\"\n    return _max_cluster_mass_core(np.ascontiguousarray(t, dtype=np.float64), nbr26, float(thresh),\n                                  float(thresh) if excess else 0.0)"
}
```

```
The file entries/bierlich-2024/ips_fmri.py has been updated successfully.
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='ips_fmri.py'; s=open(p).read()
rep=[('''- Cluster tables follow 4d_get_randomise_output_*.bash: corrected p map thresholded at 0.95
  (p <= 0.05), multiplied''','''- Cluster tables follow 4d_get_randomise_output_*.bash: corrected p map thresholded, here
  at p < 0.05 as the claims' criteria say (the scripts' fslmaths -thr 0.95 keeps p <= 0.05;
  no corrected p in these tests equals 0.05 exactly), multiplied'''),
('''    """Clusters of the significant voxels (p <= alpha), as 4d_get_randomise_output does."""
    sig = (pmap <= alpha) & (tmap > 0)''','''    """Clusters of the significant voxels (p < alpha, the claims' criterion), as
    4d_get_randomise_output builds them."""
    sig = (pmap < alpha) & (tmap > 0)'''),
('''    """Observed t map and, per seed and sign, the cluster table of corrected p <= 0.05."""''',
 '''    """Observed t map and, per seed and sign, the cluster table of corrected p < 0.05."""'''),
]
for a,b in rep:
    assert s.count(a)==1, a; s=s.replace(a,b)
s=s.replace('''def summarize_seeds(''','''def compare_deposited(t, mask, null, deposited_corrp, affine, null_excess=None, thresh=3.1,
                      min_size=10):
    """Per cluster of t > thresh (26-connected, at least min_size voxels): size, maximum t and
    its MNI coordinate, the corrected p here (sum of t; null from run_test), the corrected p
    with the mass as the sum of t - thresh (null_excess, when given), and the p of randomise's
    deposited map (output_clusterm_corrp_tstat*, which holds 1 - p; the largest value in the
    cluster). randomise drew its own permutations, so its p differs from these by Monte Carlo
    error, about 0.003 at p = 0.05 with 5000 permutations."""
    dep = np.asarray(read_nifti(deposited_corrp).dataobj, dtype=float)
    vol = np.where(mask, t, 0.0)
    lab, mass = cluster_masses(vol, thresh)
    _, mass_x = cluster_masses(vol, thresh, excess=True)
    rows = []
    for k in range(1, len(mass) + 1):
        vox = lab == k
        if vox.sum() < min_size:
            continue
        peak = np.unravel_index(np.argmax(np.where(vox, t, -np.inf)), t.shape)
        r = {"size": int(vox.sum()), "max_t": round(float(t[peak]), 2),
             "peak_mni": tuple(int(v) for v in np.round(vox_to_mni(peak, affine)[0])),
             "p_sum_t": float((null >= mass[k - 1] - 1e-9).mean())}
        if null_excess is not None:
            r["p_excess"] = float((null_excess >= mass_x[k - 1] - 1e-9).mean())
        r["p_deposited"] = round(1.0 - float(dep[vox].max()), 4)
        rows.append(r)
    return pd.DataFrame(rows).sort_values("size", ascending=False).reset_index(drop=True)


def rds_random_intercepts(rel: str) -> list[int]:
    """Participant IDs with a random intercept in a deposited brms fit (.rds): the stanfit's
    parameter names r_ID[<id>,Intercept], read from the decompressed R serialization (R's
    strings are stored as plain bytes). Python has no reader for a full brmsfit object."""
    import re
    raw = gzip.decompress(read_bytes(rel))
    return sorted({int(m) for m in re.findall(rb"r_ID\\[(\\d+),Intercept\\]", raw)})


def summarize_seeds(''',1)
open(p,'w').write(s)
EOF
grep -n 'r_ID' ips_fmri.py
```

```
1087:    parameter names r_ID[<id>,Intercept], read from the decompressed R serialization (R's
1091:    return sorted({int(m) for m in re.findall(rb"r_ID\[(\d+),Intercept\]", raw)})
```

**Agent**

Quick test of the comparison on the ROI one-sample test before writing notebook cells.

**Agent calls Bash**

```bash
cd entries/bierlich-2024; ls ../../.venv* ~/.cache 2>/dev/null | head; python -c "import nibabel, numba, numpyro" 2>&1; grep -n "venv\|def run\b\|def _run\|python" ../../tools/entry.py | head -30
```

```
/home/runner/.cache:
pip
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import nibabel, numba, numpyro
ModuleNotFoundError: No module named 'nibabel'
3:    python tools/entry.py lock  entries/<name>   # pin the environment
4:    python tools/entry.py check entries/<name>   # validate metadata and conventions
5:    python tools/entry.py check entries/*/       # the same for every entry, in one process
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
7:    python tools/entry.py all   entries/<name>   # check, then run
8:    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies
209:        if entry.get("python") and locked_for and locked_for.group(1) != str(entry["python"]):
211:                         f"says {entry['python']}; run `tools/entry.py lock`")
504:LOCK_VERSION = re.compile(r"--python-version\s+(\d+\.\d+)")
507:def python_of(entry_dir: Path) -> str:
508:    """The Python version an entry runs on: its entry.yaml's `python`, else the version its lock was compiled for
511:    if entry.get("python"):
512:        return str(entry["python"])
521:def set_python(entry_dir: Path, version: str) -> None:
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q --python 3.13 ev && uv pip install -q --python ev/bin/python -r entries/bierlich-2024/requirements.lock.txt 2>&1 | tail -3; ev/bin/python -c "import nibabel, numba, numpyro; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/bierlich-2024 && time $TMPDIR/ev/bin/python - <<'EOF'
import numpy as np, pandas as pd, time
import ips_fmri as H
pd.set_option("display.width", 200)
subs = H.subjects("sync", 1)
C1, aff = H.load_maps("sync", "cope1", subs)
roi = np.asarray(H.read_nifti(H.ROI_MASK).dataobj) > 0
nz1 = (C1 != 0).any(0); m = roi & nz1
Y = C1.reshape(51, -1)[:, m.ravel()].astype(float)
s0 = H.seeds_for("roi-ips-modulation")[0]
T=time.time()
t, res = H.run_test(Y, m, aff, "signflip", [s0])
st = H.setup_design(Y, m, "signflip")
nx = H.permutation_null(st, s0, excess=True)[:, 0]
print(time.time()-T)
print(H.compare_deposited(t, m, res[(s0,1.0)]["null"], H.GROUP+"hyp/ostt/cope1/output_clusterm_corrp_tstat1.nii.gz", aff, nx).to_string())
print(H.read_text(H.GROUP+"hyp/ostt/cope1/group-mean_output-summary/cluster-summary_corrp1.txt"))
print(H.rds_random_intercepts("Data/behavioral/mod_full_IDint.rds"))
EOF
```

```
12.346367597579956
    size  max_t        peak_mni  p_sum_t  p_excess  p_deposited
0   1917   5.95    (46, -68, 6)   0.0002    0.0002       0.0002
1   1245   5.43    (42, 16, 28)   0.0004    0.0002       0.0010
2    500   4.68     (10, 2, 52)   0.0038    0.0066       0.0040
3    403   4.70  (-20, -12, 64)   0.0064    0.0054       0.0052
4    389   5.28   (-50, -70, 8)   0.0058    0.0026       0.0048
5    279   4.57   (50, -16, -8)   0.0120    0.0086       0.0078
6    171   4.93   (-36, 20, 26)   0.0218    0.0172       0.0184
7    163   4.32   (32, -32, 46)   0.0256    0.0266       0.0200
8     92   3.83  (-58, -40, 26)   0.0456    0.0556       0.0432
9     87   4.30  (-42, -36, 50)   0.0472    0.0480       0.0462
10    81   3.86  (-52, -20, 42)   0.0538    0.0842       0.0502
11    41   4.05   (-60, -44, 2)   0.1076    0.1198       0.1034
12    41   3.88     (42, 30, 6)   0.1076    0.1214       0.1034
13    40   3.83  (-38, -56, 56)   0.1100    0.1214       0.1056
14    40   3.56  (-30, -40, 58)   0.1128    0.1776       0.1070
15    33   3.85   (58, -14, 28)   0.1262    0.1310       0.1214
16    24   3.46   (-42, 20, 10)   0.1734    0.2290       0.1602
17    22   3.62  (-58, -16, 18)   0.1828    0.2082       0.1696
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
d=json.load(open('01_sample_roi_ratings.ipynb'))
for i in [0,9,19,29,30,32]:
    print(f'--- [{i}]'); print(''.join(d['cells'][i]['source']))
d=json.load(open('02_whole_brain.ipynb'))
for i in [0,16,18,20]:
    print(f'--- NB2 [{i}]'); print(''.join(d['cells'][i]['source']))
EOF
```

```
--- [0]
# Reproducing Bierlich et al. (2024): sample, ROI analysis, ratings (notebook 1 of 3)

Paper: Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner (2024),
"Neural Mechanisms of Social Interaction Perception: Observing Interpersonal Synchrony Modulates Action
Observation Network Activation and Is Spared in Autism", Human Brain Mapping, doi:10.1002/hbm.70052.

Dataset: OSF project cw7n4 ("Neural Processing of Interactional Synchrony in Autism Spectrum Disorder"),
folder "Interpersonal synchrony modulates neuronal processing in the Action Observation Network and is spared
in autism". OSF does not version a project as a whole; each file is pinned to its version and SHA-256 in
`ips_fmri.MANIFEST`, from the registry's target list, which dates the project at its last modification,
2026-11-05T08:54:19.121750. Why this version: the paper cites no version; every file used is at version 1
(none was ever replaced), so the current and only version of each file is the one the paper's authors
deposited. The table printed below gives the version and SHA-256 of every file the three notebooks read.

Claims file: `claims/bierlich-2024.yaml`, written from the version of record (Europe PMC PMC11502411) and the
Supporting Information (Data S1), with the paper's scripts on OSF.

What the project holds for this paper: the FSL FEAT subject-level contrast maps of the 51 analysed
participants (IPS model cope1 to cope3, dyad-composition model cope3 and cope4) and their brain masks, on the
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json, uuid
def src(s): 
    lines=s.split('\n'); return [l+'\n' for l in lines[:-1]]+[lines[-1]]
def md(s): return {"cell_type":"markdown","id":uuid.uuid4().hex[:8],"metadata":{},"source":src(s)}
def code(s,tags=None):
    m={"tags":tags} if tags else {}
    return {"cell_type":"code","id":uuid.uuid4().hex[:8],"metadata":m,"execution_count":None,"outputs":[],"source":src(s)}
def rep(c,a,b):
    s=''.join(c['source']); assert a in s,(a,s[:200]); c['source']=src(s.replace(a,b))

p='01_sample_roi_ratings.ipynb'; d=json.load(open(p)); C=d['cells']
rep(C[0],'(notebook 1 of 3)','(notebook 1 of 4)')
rep(C[0],'every file the three notebooks read','every file the four notebooks read')
rep(C[0],'| tfce-cluster-leakage | 3 | tested |','| tfce-cluster-leakage | 4 | tested |')
rep(C[9],'print([p for p in H.paths("")','''# The companion "social reciprocity" study's behavioural files (same participants) hold no demographics either.
for f in ["Neural processing of social reciprocity in autism/Data/behavioral/rapport_preprocessed.csv",
          "Neural processing of social reciprocity in autism/Data/behavioral/perceived-synchrony_preprocessed.csv"]:
    print(f.split("/")[-1], "columns:", list(H.read_csv(f).columns))
print([p for p in H.paths("")''')
rep(C[19],'at p 0.049 and 0.050.','at p 0.0486 and 0.0498.')
rep(C[29],'''Which
participants enter is open: the script reads the whole file (59 participants, reading i, the main one, which
the Methods' count of missed responses supports); the paper's analysed sample is 51 (reading ii, shown).''','''Which
participants enter: the script reads the whole file (59 participants, reading i), which the Methods' count of
missed responses supports, and the paper's deposited fitted model, `Data/behavioral/mod_full_IDint.rds`, has a
random intercept for each of the 59 (next cell). Reading i is therefore the paper's own; the paper's analysed
sample of 51 (reading ii) is shown for comparison.''')
rep(C[35],'end of notebook 3.','end of notebook 4.')
check_md=md('''## Check: corrected p against randomise's deposited maps

The corrected p here comes from a reimplementation of randomise. Its cluster mass is the sum of t over the
cluster (the definition the helper takes from randomise). For every cluster of t > 3.1 with at least 10 voxels,
the table gives the corrected p under that definition (claim's seed), under the other definition (sum of
t - 3.1, same seed), and the p of the paper's own deposited map (`output_clusterm_corrp_tstat1`, 1 - p).
randomise drew its own permutations, so agreement is up to Monte Carlo error (about 0.003 at p = 0.05).''')
check_code=code('''for name, Y_, kind, kw, res_, t_, dep in [
        ("ROI one-sample cope1 (roi-ips-modulation)", Yroi, "signflip", {}, res, t_roi1, "hyp/ostt/cope1/output_clusterm_corrp_tstat1.nii.gz"),
        ("ROI TD-ASD cope2 (roi-task-nonautistic-greater)", Yroi2, "fl", {"x": X[:, 0]}, res_c2, t_c2, "hyp/uptt/cope2/output_clusterm_corrp_tstat1.nii.gz")]:
    sd = sorted({s for s, _ in res_})[0]
    nx = H.permutation_null(H.setup_design(Y_, mroi, kind, **kw), sd, excess=True)[:, 0]
    cmp = H.compare_deposited(t_, mroi, res_[(sd, 1.0)]["null"], H.GROUP + dep, aff, nx)
    print(name); print(cmp.to_string())
    for c in ["p_sum_t", "p_excess"]:
        print(f"   largest |{c} - p_deposited|: {(cmp[c] - cmp.p_deposited).abs().max():.4f}; "
              f"same side of 0.05 as the deposited p: {int(((cmp[c] < 0.05) == (cmp.p_deposited < 0.05)).sum())} of {len(cmp)}")
    if "uptt" in dep:
        print(H.read_text(H.GROUP + "hyp/uptt/cope2/output-summary/TD-ASD/cluster-summary_corrp1.txt"))
    else:
        print(H.read_text(H.GROUP + "hyp/ostt/cope1/group-mean_output-summary/cluster-summary_corrp1.txt"))''',['check-deposited-p'])
rds_code=code('''# The paper's deposited fit of this model: which participants have a random intercept.
fit_ids = H.rds_random_intercepts("Data/behavioral/mod_full_IDint.rds")
print(H.file_info("Data/behavioral/mod_full_IDint.rds"))
print("participants in the deposited model:", len(fit_ids), "| IDs", fit_ids[0], "to", fit_ids[-1])
print("the 8 not in the fMRI sample are in it:", sorted(set(fit_ids) - fmri), "| the 51 all in it:", fmri <= set(fit_ids))''',
 ['claim:ratings-ips-effect','claim:ratings-group-effect','claim:ratings-interaction'])
i28=next(i for i,c in enumerate(C) if c['cell_type']=='markdown' and ''.join(c['source']).startswith('**Result: reproduced.** The ASD-TD test of cope2'))
C[i28+1:i28+1]=[check_md,check_code]
i29=next(i for i,c in enumerate(C) if ''.join(c['source']).startswith('## ratings-ips-effect'))
C[i29+1:i29+1]=[rds_code]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

p='02_whole_brain.ipynb'; d=json.load(open(p)); C=d['cells']
rep(C[0],'(notebook 2 of 3)','(notebook 2 of 4)')
rep(C[0],'The other claims are in notebooks 1 and 3; the summary of all claims is at the end of notebook 3.','The other claims are in notebooks 1, 3 and 4; the summary of all claims is at the end of notebook 4.')
rep(C[22],'end of notebook 3.','end of notebook 4.')
rep(C[18],'''are shown under reading (a) and the claim's seed.''','''are shown under reading (a). The lines of conv_brms.R that define the columns are printed below. Every reading runs under the five seeds.''')
rep(C[19],'''        use = seeds if (cname == "sync_head_m" and dname.startswith("a")) else seeds[:1]
        _, r = H.run_test(Y1, nz1, aff, "fl", use,''','''        _, r = H.run_test(Y1, nz1, aff, "fl", seeds,''')
rep(C[19],'''print(assoc.to_string())''','''print(assoc.to_string())
print(assoc.groupby(["IPS", "design", "sign"]).agg(n_sig_clusters=("n_clusters", "max"), min_p_low=("min_corr_p", "min"),
                                                  min_p_high=("min_corr_p", "max")).to_string())''')
conv_code=code('''# conv_brms.R of the companion study: which head-IPS column is its outcome and which the hobbies conversation.
lines = H.read_text("Attenuated behavioral interpersonal synchrony in autistic adults is not explained by perception of timing/conv_brms.R").splitlines()
for k in [69, 70, 73, 86, 87, 88, 249, 250]:
    print(k + 1, lines[k])''',['claim:wb-no-association-with-produced-ips'])
C[19:19]=[conv_code]
check_md2=md('''## Check: corrected p against randomise's deposited maps

As in notebook 1 (cell `check-deposited-p`): for every cluster of t > 3.1 with at least 10 voxels, the corrected
p here with the mass as the sum of t, with the mass as the sum of t - 3.1, and the p of the paper's deposited
`output_clusterm_corrp_tstat1` map, under the claim's seed. randomise drew its own permutations, so agreement is
up to Monte Carlo error (about 0.003 at p = 0.05).''')
check_code2=code('''for name, Y_, m_, kind, kw, res_, t_, dep, summ in [
        ("whole-brain one-sample cope1 (wb-ips-modulation)", Y1, nz1, "signflip", {}, res, t1, "exp/sync/ostt/cope1/output_clusterm_corrp_tstat1.nii.gz",
         "exp/sync/ostt/cope1/group-mean_output-summary/cluster-summary_corrp1.txt"),
        ("whole-brain TD-ASD cope2 (wb-task-nonautistic-greater-mfg)", Y2, mw, "fl", {"x": X[:, 0]}, res2, t2, "exp/sync/uptt/cope2/output_clusterm_corrp_tstat1.nii.gz",
         "exp/sync/uptt/cope2/output-summary/TD-ASD/cluster-summary_corrp1.txt"),
        ("whole-brain one-sample cope2 (task-effect-pooled)", Yc, nz2, "signflip", {}, resc, tc, "ctrl/cope2/output_clusterm_corrp_tstat1.nii.gz",
         "ctrl/cope2/group-mean_output-summary/cluster-summary_corrp1.txt")]:
    sd = sorted({s for s, _ in res_})[0]
    nx = H.permutation_null(H.setup_design(Y_, m_, kind, **kw), sd, excess=True)[:, 0]
    cmp = H.compare_deposited(t_, m_, res_[(sd, 1.0)]["null"], H.GROUP + dep, aff, nx)
    print(name); print(cmp.head(25).to_string())
    for c in ["p_sum_t", "p_excess"]:
        print(f"   largest |{c} - p_deposited|: {(cmp[c] - cmp.p_deposited).abs().max():.4f}; "
              f"same side of 0.05 as the deposited p: {int(((cmp[c] < 0.05) == (cmp.p_deposited < 0.05)).sum())} of {len(cmp)}")
    print("deposited cluster summary:"); print(H.read_text(H.GROUP + summ))''',['check-deposited-p'])
i17=next(i for i,c in enumerate(C) if ''.join(c['source']).startswith('**Result: reproduced.** The five Table S8.1'))
C[i17+1:i17+1]=[check_md2,check_code2]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat; head -c 300 01_sample_roi_ratings.ipynb; git show HEAD:entries/bierlich-2024/01_sample_roi_ratings.ipynb | head -c 300
```

```
entries/bierlich-2024/01_sample_roi_ratings.ipynb | 81 ++++++++++++++++++++--
 entries/bierlich-2024/02_whole_brain.ipynb        | 71 ++++++++++++++++++--
 entries/bierlich-2024/ips_fmri.py                 | 82 ++++++++++++++++++-----
 3 files changed, 205 insertions(+), 29 deletions(-)
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "54ecdd0f",
   "metadata": {},
   "source": [
    "# Reproducing Bierlich et al. (2024): sample, ROI analysis, ratings (notebook 1 of 4)\n",
    "\n",
    "Paper: Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagn{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "54ecdd0f",
   "metadata": {},
   "source": [
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "of 3\|notebook 3\|notebooks 1\|<= 0.05\|p <= \|0.050\b" *.ipynb README.md | head -20
```

```
01_sample_roi_ratings.ipynb:427:    "voxel above the cluster-forming threshold (maximum t 3.09), and ASD-TD has a maximum t of 3.98 and a smallest\n",
02_whole_brain.ipynb:23:    "The other claims are in notebooks 1, 3 and 4; the summary of all claims is at the end of notebook 4."
03_dyad_composition.ipynb:8:    "# Reproducing Bierlich et al. (2024): dyad composition (notebook 3 of 4)\n",
03_dyad_composition.ipynb:19:    "The other claims are in notebooks 1, 2 and 4; the summary of all claims is at the end of notebook 4."
03_dyad_composition.ipynb:182:    "## Summary (notebook 3)\n",
04_tfce_summary.ipynb:79:    "defaults), 5000 permutations, TFCE-corrected p <= 0.05, clusters of the thresholded t map (26-connectivity, as\n",
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p='04_tfce_summary.ipynb'; d=json.load(open(p))
for c in d['cells']:
    s=''.join(c['source'])
    if 'TFCE-corrected p <= 0.05' in s:
        s=s.replace('TFCE-corrected p <= 0.05','TFCE-corrected p < 0.05')
        L=s.split('\n'); c['source']=[l+'\n' for l in L[:-1]]+[L[-1]]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat 04_tfce_summary.ipynb; cat README.md | head -60
```

```
entries/bierlich-2024/04_tfce_summary.ipynb | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
# Bierlich et al. (2024) from OSF project cw7n4

Tests the findings of [Bierlich et al. (2024)](https://doi.org/10.1002/hbm.70052) that can be tested
on [OSF project cw7n4](https://osf.io/cw7n4/). For the 51 analysed participants it holds the
subject-level FSL contrast maps, the paper's group-level design files, ROI mask and randomise outputs,
and the naturalness ratings. The group-level permutation tests are rerun here from the subject maps,
and the Bayesian ratings model is refitted.

| Claim | Outcome |
|---|---|
| Analysed sample: 26 autistic, 25 non-autistic | Reproduced |
| Groups matched for age and IQ (Table 1) | Blocked: data missing |
| Groups differ in AQ and ADC (Table 1) | Blocked: data missing |
| ROI: observed IPS modulates AON activation, ten clusters | Reproduced |
| ROI: no group difference in IPS modulation | Reproduced |
| ROI: more task activation in non-autistic participants, three right clusters | Reproduced |
| ROI: no region with more task activation in autistic participants | Reproduced |
| Whole brain: IPS modulation, nine clusters | Reproduced |
[... 36 more lines not kept]
```

**Agent**

Notebooks are edited. Before the ~1 h rerun, I'll write the reader question and the record changes that don't depend on new numbers.

**Agent calls Bash**

```bash
cd  cat questions/README.md | head -40; grep -n "5c_run\|-T\b\|dyad" paper/10.1002-hbm.70052.txt | head; sed -n 1,80p claims/bierlich-2024.yaml | grep -n "5c\|TFCE\|detail"
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "questions/bierlich-2024.yaml",
 "content": "# Questions from attempt bierlich-2024-01 (author revision after verifier round 1, 2026-12-21) about\n# the claims file claims/bierlich-2024.yaml. Each is asked under docs/protocol.md, \"Hand over for\n# verification\", on a point the verifier reported. The attempt applied the criteria as written.\ndataset: osf:cw7n4\npaper: doi:10.1002/hbm.70052\nquestions:\n- claim: dyad-composition-no-effect\n  asked: 2026-12-21\n  question: The criterion judges the claim on cluster mass (-C 3.1), because the Methods say cluster\n    mass was used for the group analyses, and runs TFCE, which the paper's scripts use for this\n    analysis, only as a variant. Every deposited dyad-composition output of the paper is TFCE\n    (output_tfce_corrp_tstat*, from 5c_run_randomise_ostt.bash and 5c_run_randomise_uptt.bash with\n    -T), and there is no cluster-mass output for it. The reported null therefore most likely came\n    from TFCE. Should the claim be judged on TFCE, the test that produced the paper's result, with\n    cluster mass as the variant?\n  passage: Methods, fMRI analysis, \"Group-level analyses were conducted using a non-parametric\n    approach with FSL randomise (5000 permutations, p < 0.05). Using TFCE thresholding, cluster\n    leakage (Spisak et al. 2019) was observed (Supporting Information S4). Remaining in line with our\n    cluster-based approach, we opted for cluster mass thresholding\"; Results, Effects of Task and\n    Stimuli, paragraph 2; the scripts exp/dyad-type/5c_run_randomise_ostt.bash and\n    5c_run_randomise_uptt.bash (randomise -T) and the deposited outputs under\n    Data/fMRI/group-level-stat-maps/exp/dyad-type/.\n  why: The outcome depends on the test. Under cluster mass the pooled mixed > non-autistic test has a\n    significant cluster of 535 voxels (maximum t 5.49 at 54, -24, -2; corrected p 0.010 to 0.012\n    under the five seeds), so the claim is not reproduced. Under TFCE no test has a significant voxel\n    (smallest p 0.072, and 0.071 in the paper's deposited TFCE map, 1 - p = 0.929), so the claim would\n    be reproduced. The verifier reported this (round 1, problem 1) as needing a ruling on the claims\n    file, and gave not_reproduced under the criterion as written.\n"
}
```

```
File created successfully at: questions/bierlich-2024.yaml (file state is current in your context — no need to Read it back)
```

**Agent**

Now the full rerun (about an hour).

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/bierlich-2024 2>&1 | tail -30; date -u
```

```
Mon Dec 21 10:37:48 UTC 2026
Installed kernelspec registry-bierlich-2024 in executed/bierlich-2024/.venv/share/jupyter/kernels/registry-bierlich-2024
0 error(s)
pass  01_sample_roi_ratings.ipynb  (757 s)
pass  02_whole_brain.ipynb  (1592 s)
pass  03_dyad_composition.ipynb  (829 s)
pass  04_tfce_summary.ipynb  (700 s)
Mon Dec 21 11:42:43 UTC 2026
```

**Agent**

All four notebooks pass. Reading the new outputs.

**Agent calls Bash**

```bash
cd executed/bierlich-2024; python - <<'EOF'
import json
def show(nb, pred):
    d=json.load(open(nb))
    for i,c in enumerate(d['cells']):
        if c['cell_type']!='code': continue
        s=''.join(c['source'])
        if pred(s, c.get('metadata',{}).get('tags',[])):
            print(f'===== {nb} [{i}]')
            for o in c.get('outputs',[]):
                print((''.join(o.get('text','')) or str(o.get('data',{}).get('text/plain','')) or o.get('ename','')+o.get('evalue',''))[:6000])
show('01_sample_roi_ratings.ipynb', lambda s,t: 'check-deposited-p' in t or 'rds' in s or 'social reciprocity' in s or 'seed range' in s or 'rows = []' in s or "corrected p of the significant" in s)
EOF
```

```
===== 01_sample_roi_ratings.ipynb [9]

# Data overview: 

- The subject level cope files for each subj are included. 
- The group level randomise outputs are included. 
- The preprocessed behavioral ratings are included. 

The raw MRI and behavioral files are not included due personally identifying information. 


ratings columns: ['ID', 'group', '.thisN', 'movie', 'dyad_type', 'sync', 'sync_cent', 'mq_cent', 'resp', 'mq', 'place']

companion study (conversation task) columns: ['ID', 'group', 'Confederate', 'PS_score', 'ADC', 'thre', 'mq_head_h', 'mq_head_m', 'sync_head_h', 'sync_head_m', 'sync_body_h', 'sync_total_h', 'sync_body_m', 'sync_total_m']

rapport_preprocessed.csv columns: ['ID', 'condition', 'group', 'SAmean']

perceived-synchrony_preprocessed.csv columns: ['ID', 'group', 'Condition', 'rating_scale.response']
['Data/behavioral/mod_full_IDint.rds', 'Data/behavioral/obs_rating_preprocessed.csv', 'Supplementary Data File/S5_supplfile_grey-matter.csv', 'Supplementary Data File/S5_supplfile_white-matter.csv']

[... 109 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
d=json.load(open('02_whole_brain.ipynb'))
for i,c in enumerate(d['cells']):
    if c['cell_type']!='code': continue
    t=c.get('metadata',{}).get('tags',[])
    s=''.join(c['source'])
    if 'check-deposited-p' in t or 'produced-ips' in str(t):
        print(f'===== [{i}]')
        for o in c.get('outputs',[]):
            print((''.join(o.get('text','')))[:9000])
EOF
```

```
===== [19]
whole-brain one-sample cope1 (wb-ips-modulation)
    size  max_t        peak_mni  p_sum_t  p_excess  p_deposited
0   2142   5.95    (46, -68, 6)   0.0008    0.0004       0.0020
1   1862   5.43    (42, 16, 28)   0.0012    0.0008       0.0020
2   1031   6.29   (-40, -74, 4)   0.0042    0.0010       0.0034
3    789   5.57  (-18, -56, 66)   0.0058    0.0052       0.0054
4    592   4.68     (10, 2, 52)   0.0106    0.0132       0.0092
5    538   4.87  (-20, -10, 64)   0.0114    0.0090       0.0104
6    448   4.79    (52, 4, -16)   0.0142    0.0116       0.0120
7    392   4.47   (22, -54, 76)   0.0182    0.0240       0.0154
8    217   4.93   (-36, 20, 26)   0.0386    0.0254       0.0384
9    180   4.32   (32, -32, 46)   0.0520    0.0570       0.0524
10    92   3.83  (-58, -40, 26)   0.1190    0.1570       0.1196
11    87   4.30  (-42, -36, 50)   0.1248    0.1390       0.1252
12    86   3.86  (-52, -20, 42)   0.1330    0.2202       0.1300
13    62   3.87   (32, -58, 54)   0.1854    0.2800       0.1766
14    56   4.48   (-20, -30, 6)   0.1950    0.1734       0.1854
15    46   3.88     (42, 30, 6)   0.2450    0.3154       0.2302
16    41   4.05   (-60, -44, 2)   0.2706    0.3274       0.2566
[... 179 more lines not kept]
```

**Agent**

The comparison supports the sum-of-t definition everywhere, and all readings of the produced IPS give no cluster under all five seeds. Checking that the strict threshold left NB3 and NB4 unchanged.

**Agent calls Bash**

```bash
python - <<'EOF'
import json
for nb in ['03_dyad_composition.ipynb','04_tfce_summary.ipynb']:
    d=json.load(open(nb))
    for i,c in enumerate(d['cells']):
        if c['cell_type']=='code' and any(t.startswith('claim:') for t in c.get('metadata',{}).get('tags',[])):
            print(f'===== {nb} [{i}]')
            for o in c.get('outputs',[]):
                print((''.join(o.get('text','')))[:3000])
EOF
```

```
===== 03_dyad_composition.ipynb [5]
187 s
                                    test        seed  n_clusters  min_corr_p  max_t  sizes
0   pooled, cope3 (mixed > non-autistic)  4190979838           1      0.0118   5.49  [535]
1   pooled, cope4 (non-autistic > mixed)  4190979838           0      0.2626   3.70     []
2   pooled, cope3 (mixed > non-autistic)  4190980838           1      0.0104   5.49  [535]
3   pooled, cope4 (non-autistic > mixed)  4190980838           0      0.2612   3.70     []
4   pooled, cope3 (mixed > non-autistic)  4190981838           1      0.0108   5.49  [535]
5   pooled, cope4 (non-autistic > mixed)  4190981838           0      0.2642   3.70     []
6   pooled, cope3 (mixed > non-autistic)  4190982838           1      0.0110   5.49  [535]
7   pooled, cope4 (non-autistic > mixed)  4190982838           0      0.2576   3.70     []
8   pooled, cope3 (mixed > non-autistic)  4190983838           1      0.0104   5.49  [535]
9   pooled, cope4 (non-autistic > mixed)  4190983838           0      0.2626   3.70     []
10           cope3 TD-ASD = cope4 ASD-TD  4190979838           0      0.2018   4.10     []
11           cope3 ASD-TD = cope4 TD-ASD  4190979838           0      0.5136   3.78     []
12           cope3 TD-ASD = cope4 ASD-TD  4190980838           0      0.2024   4.10     []
13           cope3 ASD-TD = cope4 TD-ASD  4190980838           0      0.5110   3.78     []
14           cope3 TD-ASD = cope4 ASD-TD  4190981838           0      0.2142   4.10     []
15           cope3 ASD-TD = cope4 TD-ASD  4190981838           0      0.5234   3.78     []
16           cope3 TD-ASD = cope4 ASD-TD  4190982838           0      0.2086   4.10     []
[... 31 more lines not kept]
```

**Agent**

Numbers in NB3 and NB4 are unchanged under the strict threshold. Now updating the conclusion text.

**Agent calls Bash**

```bash
cd ../../entries/bierlich-2024; python - <<'EOF'
import json
for nb in ['04_tfce_summary.ipynb']:
    d=json.load(open(nb))
    print(''.join(d['cells'][8]['source']))
EOF
```

```
## Summary

| claim | outcome | notes |
|---|---|---|
| sample-analysed | reproduced | 26 autistic, 25 non-autistic; sex not deposited |
| table1-groups-matched-age-iq | blocked, data_missing | age, CFT-20-R, MWT-B not deposited |
| table1-groups-differ-aq-adc | blocked, data_missing | AQ not deposited (ADC is, in the companion study's file) |
| roi-ips-modulation | reproduced | 10 of 10 clusters, same sizes and peaks |
| roi-ips-no-group-difference | reproduced | no cluster either way |
| roi-task-nonautistic-greater | reproduced | 3 right-hemisphere clusters, same sizes |
| roi-task-no-autistic-greater | reproduced | no cluster |
| wb-ips-modulation | reproduced | 9 of 9 clusters |
| wb-task-nonautistic-greater-mfg | reproduced | right MFG 189 voxels, p 0.043 to 0.049 |
| wb-ips-no-group-difference | reproduced | no cluster |
| task-effect-pooled | reproduced | 5 of 5 clusters |
| wb-no-association-with-produced-ips | reproduced | no cluster; produced IPS from the companion study's folder of the project |
| dyad-composition-no-effect | not reproduced | cluster mass: a 535-voxel mixed > non-autistic cluster, p 0.010 to 0.012; TFCE (the paper's code): none |
| tfce-cluster-leakage | reproduced | 38018 voxels, maximum 6.29 |
| ratings-ips-effect | reproduced (assumption) | 0.259, P 0.767; on the 59 participants of the ratings file |
| ratings-group-effect | reproduced (assumption) | 0.149, P 0.950 |
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json, uuid
def src(s):
    L=s.split('\n'); return [l+'\n' for l in L[:-1]]+[L[-1]]
def md(s): return {"cell_type":"markdown","id":uuid.uuid4().hex[:8],"metadata":{},"source":src(s)}
def rep(c,a,b):
    s=''.join(c['source']); assert a in s,(a,s[:300]); c['source']=src(s.replace(a,b))
def find(C,start): return next(i for i,c in enumerate(C) if ''.join(c['source']).startswith(start))

# NB1
p='01_sample_roi_ratings.ipynb'; d=json.load(open(p)); C=d['cells']
i=find(C,"for name, Y_, kind, kw, res_, t_, dep in [")
C[i+1:i+1]=[md('''**Check result.** With the cluster mass as the sum of t, the corrected p of every cluster is within 0.017 of
the p in the paper's deposited map (ROI IPS test, 22 clusters) and within 0.008 (ROI task TD-ASD test, 10
clusters), and every cluster falls on the same side of 0.05 as in the deposited map. With the mass as the sum of
t - 3.1 the differences reach 0.11 and 0.18, and the 81-voxel cluster at -52, -20, 42 would move from p 0.054
to 0.084 (deposited 0.050). The deposited maps therefore support the sum of t, and the borderline clusters (ROI
parietal operculum and left postcentral, p 0.046 and 0.047 here against 0.043 and 0.046 deposited) agree with
randomise's own run. The deposited cluster summaries list the same ten and three clusters, with the same sizes.''')]
i=find(C,"**Result: reproduced, for all three claims")
rep(C[i],'''**Result: reproduced, for all three claims, under reading i (the 59 participants of the ratings file, as the
script reads it).**''','''**Result: reproduced, for all three claims, under reading i (the 59 participants of the ratings file, as the
script reads it and as the paper's deposited fitted model has them: 59 random intercepts, IDs 4 to 62, the 8
excluded participants among them).**''')
rep(C[i],'''all three estimates outside tolerance, so the outcome rests on reading i.''','''all three estimates outside tolerance. The outcome rests on reading i, which the deposited model shows to be
the paper's own.''')
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

# NB2
p='02_whole_brain.ipynb'; d=json.load(open(p)); C=d['cells']
i=find(C,"for name, Y_, m_, kind, kw, res_, t_, dep, summ in [")
C[i+1:i+1]=[md('''**Check result.** With the cluster mass as the sum of t, the corrected p of every cluster is within 0.022 of
the paper's deposited map for the whole-brain IPS test (43 clusters), within 0.032 for the whole-brain task TD-ASD
test (21 clusters) and within 0.013 for the pooled task test (10 clusters), and every cluster falls on the same side
of 0.05 as in the deposited map. With the mass as the sum of t - 3.1 the differences reach 0.21, 0.18 and 0.10,
and one cluster of the pooled task test (89 voxels, t 6.85) would become significant (p 0.028; deposited 0.090).
The right MFG cluster has p 0.046 here and 0.045 in the deposited map; the 180-voxel cluster that one seed makes
significant has p 0.052 under the claim's seed and 0.052 in the deposited map. The deposited cluster summaries
list the same nine, one and five clusters, with the same sizes.''')]
i=find(C,"**Result: reproduced.** No test finds a significant cluster. Under the main reading")
C[i]['source']=src('''**Result: reproduced.** No test finds a significant cluster, under any reading and any of the five seeds. Under
the main reading (`sync_head_m`, the outcome of the companion study's model in conv_brms.R, printed above,
design a) the smallest corrected p is 0.054 to 0.064 for a positive pooled slope (maximum t 4.17) and 0.168 to
0.187 for a negative one; the slope difference between groups has smallest p 0.496 to 0.526. Design b gives 0.561
to 0.855. The hobbies IPS (`sync_head_h`) gives no cluster either, the closest being a negative pooled slope at p
0.053 to 0.061; the mean of the two gives 0.451 or more. The closest results, at p 0.053 and 0.054, are near the
threshold.''')
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

# NB4
p='04_tfce_summary.ipynb'; d=json.load(open(p)); C=d['cells']
c=C[8]
for r in ['ratings-ips-effect','ratings-group-effect','ratings-interaction']:
    pass
rep(c,'| ratings-ips-effect | reproduced (assumption) | 0.259, P 0.767; on the 59 participants of the ratings file |',
      '| ratings-ips-effect | reproduced | 0.259, P 0.767; on the 59 participants of the ratings file, as in the paper\'s deposited model |')
rep(c,'| ratings-group-effect | reproduced (assumption) |','| ratings-group-effect | reproduced |')
rep(c,'| ratings-interaction | reproduced (assumption) |','| ratings-interaction | reproduced |')
rep(c,'''(cluster mass with t > 3.1,
26-connectivity;''','''(cluster mass as the sum of t over
voxels with t > 3.1, 26-connectivity, which the paper's deposited corrected-p maps confirm;''')
rep(c,'''holds 59 participants, including the 8 the paper excluded, and the paper's ratings model appears to use all 59.''',
      '''holds 59 participants, including the 8 the paper excluded, and the paper's deposited ratings model was fitted on
all 59, while the paper reports one analysed sample of 51.''')
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
EOF
git diff --stat
```

```
entries/bierlich-2024/01_sample_roi_ratings.ipynb | 101 ++++++++++++++++++++--
 entries/bierlich-2024/02_whole_brain.ipynb        |  98 ++++++++++++++++++---
 entries/bierlich-2024/04_tfce_summary.ipynb       |  15 ++--
 entries/bierlich-2024/ips_fmri.py                 |  82 ++++++++++++++----
 4 files changed, 253 insertions(+), 43 deletions(-)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='README.md'; s=open(p).read()
for a,b in [('| Reproduced (assumption) |','| Reproduced |'),
 ('''The ratings claims rest on fitting all 59 participants of the
ratings file, as the paper's script does; on the 51 of the fMRI analysis the three estimates
are outside tolerance.''','''The ratings claims rest on fitting all 59 participants of the
ratings file, as the paper's script does and as the paper's deposited fitted model shows; on the
51 of the fMRI analysis the three estimates are outside tolerance.'''),
 ('''the recomputed group t maps against the deposited ones;''','''the recomputed group t maps against the deposited ones; the recomputed
corrected cluster p against the paper's deposited corrected-p maps, cluster by cluster;''')]:
    assert a in s, a; s=s.replace(a,b)
open(p,'w').write(s)
p='entry.yaml'; s=open(p).read()
for a,b in [('runtime_minutes: 10','runtime_minutes: 13'),('''Whole-brain analyses, task effect and produced IPS
  runtime_minutes: 16''','''Whole-brain analyses, task effect and produced IPS
  runtime_minutes: 27'''),('''Dyad composition of the observed videos
  runtime_minutes: 16''','''Dyad composition of the observed videos
  runtime_minutes: 14'''),('runtime_minutes: 11','runtime_minutes: 12')]:
    assert a in s, a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "Reproduced\|runtime\|minutes" README.md entry.yaml
```

```
README.md:11:| Analysed sample: 26 autistic, 25 non-autistic | Reproduced |
README.md:14:| ROI: observed IPS modulates AON activation, ten clusters | Reproduced |
README.md:15:| ROI: no group difference in IPS modulation | Reproduced |
README.md:16:| ROI: more task activation in non-autistic participants, three right clusters | Reproduced |
README.md:17:| ROI: no region with more task activation in autistic participants | Reproduced |
README.md:18:| Whole brain: IPS modulation, nine clusters | Reproduced |
README.md:19:| Whole brain: right MFG, non-autistic > autistic | Reproduced |
README.md:20:| Whole brain: no group difference in IPS modulation | Reproduced |
README.md:21:| Task effect in the pooled sample, five clusters | Reproduced |
README.md:22:| No association with the IPS participants produced | Reproduced |
README.md:24:| TFCE gives one very large cluster (38018 voxels) | Reproduced |
README.md:25:| Ratings: IPS effect 0.26, not credible | Reproduced |
README.md:26:| Ratings: group effect 0.15, not credible | Reproduced |
README.md:27:| Ratings: no interaction | Reproduced |
README.md:55:Each notebook takes 10 to 16 minutes, most of it the 5000 permutations under five seeds.
entry.yaml:15:  runtime_minutes: 13
entry.yaml:18:  runtime_minutes: 27
entry.yaml:21:  runtime_minutes: 14
entry.yaml:24:  runtime_minutes: 12
```

**Agent calls Bash**

```bash
sed -i 's/Each notebook takes 10 to 16 minutes, most of it the 5000 permutations under five seeds./Each notebook takes 12 to 27 minutes, most of it the 5000 permutations under five seeds./' README.md; date -u; cd ../..; python tools/entry.py all entries/bierlich-2024 2>&1 | tail -8; date -u
```

```
Mon Dec 21 11:43:38 UTC 2026
Installed kernelspec registry-bierlich-2024 in executed/bierlich-2024/.venv/share/jupyter/kernels/registry-bierlich-2024
0 error(s)
pass  01_sample_roi_ratings.ipynb  (523 s)
pass  02_whole_brain.ipynb  (1612 s)
pass  03_dyad_composition.ipynb  (817 s)
pass  04_tfce_summary.ipynb  (707 s)
Mon Dec 21 12:44:53 UTC 2026
```

**Agent**

Second run passed. Quick check that the numbers are identical to the first run.

**Agent calls Bash**

```bash
cd executed/bierlich-2024; python - <<'EOF'
import json,re
for nb in ['01_sample_roi_ratings.ipynb','02_whole_brain.ipynb','03_dyad_composition.ipynb','04_tfce_summary.ipynb']:
    d=json.load(open(nb))
    for c in d['cells']:
        if c['cell_type']!='code': continue
        for o in c.get('outputs',[]):
            for l in ''.join(o.get('text','')).splitlines():
                if 'largest |' in l or 'seed range' in l or 'participants in the deposited' in l or 'min corrected p' in l: print(nb[:2], l)
EOF
```

```
01    largest |p_sum_t - p_deposited|: 0.0162; same side of 0.05 as the deposited p: 22 of 22
01    largest |p_excess - p_deposited|: 0.1124; same side of 0.05 as the deposited p: 21 of 22
01    largest |p_sum_t - p_deposited|: 0.0076; same side of 0.05 as the deposited p: 10 of 10
01    largest |p_excess - p_deposited|: 0.1754; same side of 0.05 as the deposited p: 10 of 10
01 participants in the deposited model: 59 | IDs 4 to 62
01 b_sync: seed range 0.2495 to 0.2599
01 P_sync>0: seed range 0.7504 to 0.7668
01 b_group1: seed range 0.1401 to 0.1499
01 P_group1>0: seed range 0.9386 to 0.9530
01 b_int: seed range -0.1535 to -0.1489
01 P_int>0: seed range 0.3049 to 0.3148
02    largest |p_sum_t - p_deposited|: 0.0214; same side of 0.05 as the deposited p: 43 of 43
02    largest |p_excess - p_deposited|: 0.2056; same side of 0.05 as the deposited p: 43 of 43
02    largest |p_sum_t - p_deposited|: 0.0314; same side of 0.05 as the deposited p: 21 of 21
02    largest |p_excess - p_deposited|: 0.1802; same side of 0.05 as the deposited p: 21 of 21
02    largest |p_sum_t - p_deposited|: 0.0128; same side of 0.05 as the deposited p: 10 of 10
02    largest |p_excess - p_deposited|: 0.0966; same side of 0.05 as the deposited p: 9 of 10
03 TFCE pooled, cope3 (mixed > non-autistic) | clusters 0 | min corrected p 0.072 | max t 5.49
03 TFCE pooled, cope4 (non-autistic > mixed) | clusters 0 | min corrected p 0.4768 | max t 3.7
03 TFCE cope3 TD-ASD = cope4 ASD-TD | clusters 0 | min corrected p 0.3808 | max t 4.1
[... 1 more lines not kept]
```

**Agent**

Identical. Now the attempt record; first I'll look at how another record formats `verifications`.

**Agent calls Bash**

```bash
cd  grep -l "^verifications:" attempts/*.yaml | head -3; f=$(grep -l "^verifications:" attempts/*.yaml | head -1); awk '/^verifications:/,0' $f | head -60; grep -n "verifications" -A40 docs/schema* 2>/dev/null | head -80; ls docs
```

```
attempts/adams-2017-01.yaml
attempts/aimon-2019-01.yaml
attempts/alasfour-2024-01.yaml
verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
    response: No change.
  - claim: table3-analysis-subset
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
f=attempts/adams-2017-01.yaml; awk '/^verifications:/,0' $f | grep -n "^  [a-z_]*:" ; awk '/^verifications:/,0' $f | tail -30
```

```
3:  kind: agent
4:  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
5:  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
10:  results:
168:  kind: agent
169:  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
170:  reviewed: Round 2. The full executed notebook after the round-1 revision, with its conclusion cells
191:  results:
      rows in 78 files).'
    response: The Group B data check (cell 54, now 55) now prints the press and release times of the
      dropped rows (press -1.46e9 to -1.40e9 s) and the median press time of the kept rows (396 s),
      from which the latency of about 1.4e9 s (1.4e12 ms) after each such row follows. The deviation
      now gives these values. Outcome unchanged.
  - claim: fig9-group-b-probabilities
    agrees: true
    outcome: reproduced
    reason: 'Cell 62: 9 matches, and 4 to 9 under every seed. The same caveat as for fig7 applies (cell
      63: 20 of 20 noise draws reach p < 0.01 grouped by predicted class). The matches also use 54 or
      61 subjects, not 50. Under the true-status grouping, the only one that is not circular, Group B
      never reaches p < 0.01 (cell 62).'
[... 18 more lines not kept]
```

**Agent**

Now editing the attempt record.

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/bierlich-2024-01.yaml'; s=open(p).read()
R=[
# roi-ips-modulation
('''(largest p 0.047); seeds +2000 and +3000 add an 81-voxel cluster (t 3.86 at -52, -20, 42) at
    p 0.049 and 0.050.''','''(largest p 0.047); seeds +2000 and +3000 add an 81-voxel cluster (t 3.86 at -52, -20, 42) at
    p 0.0486 and 0.0498 (0.054 under the claim's seed, 0.050 in the paper's deposited corrected-p
    map, where it is not significant). Cluster by cluster, the corrected p under the claim's seed is
    within 0.017 of the deposited map's for all 22 clusters of t > 3.1 with 10 voxels or more, each
    on the same side of 0.05 (cell check-deposited-p); the two borderline clusters have p 0.046 and
    0.047 here and 0.043 and 0.046 deposited.'''),
('''  - FSL randomise is reimplemented in Python (sign flipping, cluster mass as the sum of t over
    26-connected voxels with t > 3.1, the identity counted as the first permutation); the seeds
    are the registry's, randomise's own seed is not reproducible (claims file, detail S).''',
'''  - FSL randomise is reimplemented in Python (sign flipping, cluster mass as the sum of t over
    26-connected voxels with t > 3.1, the identity counted as the first permutation); the seeds
    are the registry's, randomise's own seed is not reproducible (claims file, detail S). The
    definition of cluster mass is checked against the paper's deposited corrected-p maps of five
    tests (notebooks 1 and 2, cells check-deposited-p); the sum of t matches them within Monte
    Carlo error, the sum of t - 3.1 does not (differences up to 0.21).
  - Significant clusters are those with corrected p < 0.05, as the criteria say; the paper's
    4d_get_randomise_output scripts keep p <= 0.05 (fslmaths -thr 0.95). No corrected p in any test
    equals 0.05.'''),
# MFG
('''the five seeds, so it lies close to the threshold.''','''the five seeds, so it lies close to the threshold; the paper's deposited corrected-p map gives it
    0.045 (cell check-deposited-p).'''),
# wb association
('''No test finds a significant cluster. Under the main
    reading (head IPS sync_head_m, the companion study's modelled outcome, design a) the smallest corrected p is 0.054 to
    0.064 over the five seeds for a positive pooled slope (maximum t 4.17), 0.168 to 0.187 for a
    negative one, and 0.496 to 0.526 for the slope difference between groups. Design b, and the
    hobbies IPS and the mean of the two under design a, give no cluster (smallest p 0.060). The
    readings all give the same outcome.''','''No test finds a significant cluster, under any reading and any
    of the five seeds. Under the main reading (head IPS sync_head_m, the outcome of the companion
    study's model in conv_brms.R, design a) the smallest corrected p is 0.054 to 0.064 over the five
    seeds for a positive pooled slope (maximum t 4.17), 0.168 to 0.187 for a negative one, and 0.496
    to 0.526 for the slope difference between groups. Design b gives 0.561 or more. The hobbies IPS
    (sync_head_h) gives no cluster, the closest a negative pooled slope at p 0.053 to 0.061, and the
    mean of the two 0.451 or more. The readings all give the same outcome.'''),
('''(sync_head_m main, the companion study's outcome;
    sync_head_h and the mean shown under the claim's seed).''','''(sync_head_m main, the outcome of the companion study's
    model, conv_brms.R lines 87 to 89, printed in the notebook; sync_head_h, which line 250 names the
    hobbies conversation, and the mean of the two also run under the five seeds).'''),
# dyad
('''The
    one-sample t map equals the deposited one to 2.4e-7.''','''The
    one-sample t map equals the deposited one to 2.4e-7. Whether the claim should be judged on TFCE,
    which produced every deposited dyad-composition output, is asked of a reader in
    questions/bierlich-2024.yaml; the outcome is the criterion's as written.'''),
# table1
('''no file of the paper's folder or of the companion study's folder has
    these variables).''','''no file of the paper's folder or of the two companion studies' folders has
    these variables; the "social reciprocity" study's rapport_preprocessed.csv and
    perceived-synchrony_preprocessed.csv hold only ID, group, condition and a rating, cell
    finding-no-demographics).'''),
]
for a,b in R:
    assert s.count(a)==1, a[:80]; s=s.replace(a,b)
# ratings
old_r='''- claim: ratings-ips-effect
  outcome: reproduced
  assumed: true
'''
assert old_r in s; s=s.replace(old_r,'''- claim: ratings-ips-effect
  outcome: reproduced
''')
for c in ['ratings-group-effect','ratings-interaction']:
    a=f'''- claim: {c}
  outcome: reproduced
  assumed: true
'''
    assert a in s; s=s.replace(a,f'''- claim: {c}
  outcome: reproduced
''')
R2=[('''(reading ii) the coefficient is 0.001 with P 0.498, outside tolerance, so the outcome rests
    on reading i (finding 2).''','''(reading ii) the coefficient is 0.001 with P 0.498, outside tolerance, so the outcome rests
    on reading i, which the paper's deposited fitted model (Data/behavioral/mod_full_IDint.rds) shows
    to be the paper's own; it has a random intercept for each of the 59 participants, IDs 4 to 62,
    the 8 excluded from the fMRI sample among them (finding 2).'''),
('''  - Assumed, that the model was fitted on all 59 participants of the deposited ratings file, as
    4_brms_analysis.R reads it and as the Methods' count of missed responses (twelve missing one,
    one missing three) implies; the paper's analysed sample is 51. The result under the 51 is
    shown.''','''  - The model is fitted on all 59 participants of the deposited ratings file, as
    4_brms_analysis.R reads it, as the Methods' count of missed responses (twelve missing one, one
    missing three) implies, and as the paper's deposited fitted model mod_full_IDint.rds has them
    (59 random intercepts); the paper's analysed sample is 51. The result under the 51 is shown.'''),
('''  statement: The deposited ratings file holds 59 participants, the 51 of the fMRI analysis and the
    8 the paper excluded (IDs 7, 23, 25, 26, 28, 29, 35, 40), and the ratings script fits all of
    them. The paper reports a single analysed sample of 51, while its count of missed responses
    holds for the 59. The reported ratings estimates are reproduced on the 59 and not on the 51
    (IPS 0.001 against 0.26). Question for the authors, was the ratings model fitted on all 59
    participants who completed the task?''','''  statement: The deposited ratings file holds 59 participants, the 51 of the fMRI analysis and the
    8 the paper excluded (IDs 7, 23, 25, 26, 28, 29, 35, 40), the ratings script fits all of them,
    and the deposited fitted model (mod_full_IDint.rds) has a random intercept for each of the 59.
    The paper reports a single analysed sample of 51 and does not say that the ratings analysis
    used more participants, while its count of missed responses holds for the 59. The reported
    ratings estimates are reproduced on the 59 and not on the 51 (IPS 0.001 against 0.26).'''),
('''Question for the authors, which value and which design (covariate with or without group
    means, slope per group) were used? Every reading tried gives no cluster.''','''Question for the authors, which value and which design (covariate with or without group
    means, slope per group) were used? Every reading tried gives no cluster under each of five
    seeds.'''),
]
for a,b in R2:
    assert s.count(a)==1, a[:80]; s=s.replace(a,b)
open(p,'w').write(s)
EOF
grep -n "assumed" attempts/bierlich-2024-01.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/bierlich-2024-01.yaml'; s=open(p).read()
R=[('''seed +2000 adding a
    180-voxel cluster (t 4.32 at 32, -32, 46) at p 0.049.''','''seed +2000 adding a
    180-voxel cluster (t 4.32 at 32, -32, 46) at p 0.049, which has p 0.052 under the claim's seed
    and 0.052 in the paper's deposited corrected-p map (cell check-deposited-p).'''),
('''STG/MTG 105
    voxels t 4.54 (p 0.042). The five seeds give the same three clusters, the largest p 0.037 to
    0.042.''','''STG/MTG 105
    voxels t 4.54 (p 0.042). The five seeds give the same three clusters, the largest p 0.037 to
    0.042. The paper's deposited corrected-p map gives 0.015, 0.020 and 0.040 (cell
    check-deposited-p).''')]
for a,b in R:
    assert s.count(a)==1, a[:60]; s=s.replace(a,b)
s=s.rstrip('\n')+'\n'+'''verifications:
- date: '2026-12-21'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
  reviewed: Round 1. The four executed notebooks with the conclusion cells and the summary removed, the
    helper module ips_fmri.py and the claims file, with the paper's full text. The verifier tested the
    helper's t statistics, Freedman-Lane statistic, cluster mass and TFCE on synthetic data against
    independent references and checked the OSF file tree through the API. It had no attempt record. Its
    report is transcripts/bierlich-2024/verifier-1-report.md.
  results:
  - claim: sample-analysed
    agrees: true
    outcome: reproduced
    reason: NB1 cell 11, sync.mat has 25 TD and 26 ASD rows, and the group labels in the ratings file
      agree with every row (cell 3, agree = 1.0). Sex is not deposited, but the criterion only needs the
      counts.
    response: No change.
  - claim: table1-groups-matched-age-iq
    agrees: true
    outcome: blocked
    reason: Checked the OSF file tree through the API. Age, CFT-20-R and MWT-B appear in no file whose
      columns the notebook printed, and no file name suggests demographics. It could not check whether
      rapport_preprocessed.csv and perceived-synchrony_preprocessed.csv, in the companion "social
      reciprocity" folder, hold age, IQ or AQ columns; printing their column names would confirm it.
    response: Cell finding-no-demographics now prints the columns of both files (ID, condition, group,
      SAmean; ID, group, Condition, rating_scale.response). Neither holds demographics. Outcome
      unchanged.
  - claim: table1-groups-differ-aq-adc
    agrees: true
    outcome: blocked
    reason: AQ is missing. The ADC half can be tested and passes, means 58.92 and 18.00, log BF10 25.513
      against 25.115 +/- 2.51 (NB1 cell 13). The same two companion files were not checked for AQ.
    response: As for table1-groups-matched-age-iq, the two files are shown to hold no AQ. Outcome
      unchanged.
  - claim: roi-ips-modulation
    agrees: true
    outcome: reproduced
    reason: All 10 reported clusters are found with exactly the reported sizes, peak t and peaks (NB1
      cell 16). In 2 of 5 seeds an 11th cluster appears (81 voxels, -52 -20 42, p about 0.049; cell 17).
      (Problem 3) The notebook never checks its corrected-p maps against the deposited
      output_clusterm_corrp maps; whether randomise's cluster mass is the sum of t or the sum of excess
      over the threshold is assumed, not shown. This matters only for clusters close to 0.05, such as
      the ROI left postcentral and parietal operculum (p about 0.045). (Problem 5) cluster_table uses
      p <= 0.05, matching fslmaths -thr 0.95, where the claims say p < 0.05; no printed cluster has p
      exactly 0.05.
    response: Added cells check-deposited-p (notebooks 1 and 2), which compare, cluster by cluster, the
      corrected p under the sum of t and under the sum of t - 3.1 with the deposited corrected-p maps of
      five tests. The sum of t agrees within 0.032 at most and puts every cluster on the same side of
      0.05; the sum of t - 3.1 differs by up to 0.21. The two borderline ROI clusters have p 0.046 and
      0.047 here and 0.043 and 0.046 in the deposited map; the 81-voxel cluster has 0.054 under the
      claim's seed and 0.050 deposited. cluster_table now uses p < 0.05 as the claims say; no number
      changed. The text gave the seed +3000 p of the 81-voxel cluster as 0.050; it is 0.0498, now
      printed so. Outcome unchanged.
  - claim: roi-ips-no-group-difference
    agrees: true
    outcome: reproduced
    reason: No cluster in either direction under any of the 5 seeds. Smallest corrected p 1.0 for
      TD-ASD, 0.407 or more for ASD-TD (cell 19).
    response: No change.
  - claim: roi-task-nonautistic-greater
    agrees: true
    outcome: reproduced
    reason: Exactly 3 right-hemisphere clusters (174, 164, 105 voxels; t 5.08, 4.53, 4.54) at the reported
      peaks, in all seeds (cell 21).
    response: The deposited corrected-p map of this test is now compared too (0.015, 0.020, 0.040 against
      0.017, 0.020, 0.042 here). Outcome unchanged.
  - claim: roi-task-no-autistic-greater
    agrees: true
    outcome: reproduced
    reason: No cluster; smallest corrected p 0.886 or more (cell 23).
    response: No change.
  - claim: wb-ips-modulation
    agrees: true
    outcome: reproduced
    reason: 9 of 9 clusters, both SPL clusters among them, with exact sizes and t (NB2 cell 6). One seed
      adds a 10th cluster (180 voxels, p 0.049).
    response: The deposited corrected-p map gives the 180-voxel cluster p 0.052, as here under the
      claim's seed (cell check-deposited-p). Outcome unchanged.
  - claim: wb-task-nonautistic-greater-mfg
    agrees: true
    outcome: reproduced
    reason: The right MFG cluster is the only one (189 voxels, t 5.08) in every seed, with p between 0.043
      and 0.049; ASD-TD has no cluster (p 0.44 or more). The intersection-mask reading gives the same
      result (NB2 cells 8 and 9). (Problem 3) This cluster is one of those close to 0.05 for which the
      cluster-mass definition, assumed and not shown, matters.
    response: The deposited corrected-p map gives the MFG cluster p 0.045, against 0.046 here under the
      claim's seed, and the sum of t - 3.1 would give 0.038 (cell check-deposited-p). Outcome unchanged.
  - claim: wb-ips-no-group-difference
    agrees: true
    outcome: reproduced
    reason: No cluster in either direction under either mask (smallest p 0.38 or more; NB2 cell 11).
    response: No change.
  - claim: wb-no-association-with-produced-ips
    agrees: true
    outcome: reproduced
    reason: No cluster under reading (a), reading (b), or any of the three IPS columns. The closest is the
      pooled positive slope on sync_head_m, with smallest p 0.054 to 0.064 (NB2 cell 15). (Problem 4)
      The choice of sync_head_m as the value Bierlich, Scheel, et al. report rests on the notebook's
      reading of conv_brms.R, which the verifier did not see. The alternative columns ran under one seed
      only. Every reading gives no cluster, so the outcome stands.
    response: The notebook now prints the lines of conv_brms.R that make sync_head_m the outcome of the
      companion study's model (lines 87 to 89) and name sync_head_h the hobbies conversation (line 250),
      and every reading now runs under the five seeds. None gives a cluster; the closest are the pooled
      positive slope of sync_head_m (p 0.054 to 0.064) and the negative slope of sync_head_h (p 0.053 to
      0.061). Outcome unchanged.
  - claim: task-effect-pooled
    agrees: true
    outcome: reproduced
    reason: 5 of 5 clusters with exact sizes (NB2 cell 13). The 5th cluster (394 voxels) contains the
      left IFG maximum (-42 12 26). Its peak (-56 26 26) is exactly the printed "17 76 49" read as voxel
      indices.
    response: The deposited corrected-p map of this test is now compared too (cell check-deposited-p).
      Outcome unchanged.
  - claim: dyad-composition-no-effect
    agrees: true
    outcome: not_reproduced
    reason: Under the criterion's main test (cluster mass, -C 3.1), the pooled mixed > non-autistic test
      gives a significant cluster in all 5 seeds, 535 voxels, t 5.49 at 54 -24 -2, p 0.010 to 0.012 (NB3
      cell 5). The TFCE variant has none (p 0.072), which matches the deposited TFCE map (1 - p = 0.929).
      (Problem 1) The paper's scripts (5c) and every deposited dyad-type output are TFCE only, so the
      reported null almost certainly came from TFCE, and under TFCE the claim holds. The not_reproduced
      outcome is a consequence of the claims file preferring the Methods to the code. Since the Methods
      themselves say cluster mass, the verifier reports this and does not change the outcome; it needs a
      ruling on the claims file.
    response: Asked of a reader in questions/bierlich-2024.yaml whether the claim should be judged on
      TFCE. The claim is tested as the claims file has it, and the outcome is kept.
  - claim: tfce-cluster-leakage
    agrees: true
    outcome: reproduced
    reason: The largest cluster is 38018 voxels with maximum 6.29 at -40 -74 4 in 4 of 5 seeds, and 35288
      in the fifth (within tolerance). It holds 99% or more of significant voxels (NB4 cell 5).
    response: No change. With the threshold now p < 0.05 the cluster sizes are the same.
  - claim: ratings-ips-effect
    agrees: true
    outcome: reproduced
    reason: All 59 participants (reading i), b = 0.250 to 0.260, P = 0.754 to 0.767 across seeds, all
      within tolerance (NB1 cells 25 and 26). Under reading ii (the 51) b = -0.001, P = 0.50, so the
      outcome rests on reading i. (Problem 2) That choice is well supported, since the Methods'
      missed-response count only holds for 59 (cell 8) and 4_brms_analysis.R reads the whole file. The
      deposited fitted model Data/behavioral/mod_full_IDint.rds, not in the MANIFEST, would settle it
      but was not used; printing nrow or ngrps from it would settle the 59-versus-51 question.
    response: The deposited model is now read (pinned in the MANIFEST); it has a random intercept for
      each of 59 participants, IDs 4 to 62, the 8 excluded from the fMRI sample among them. Reading i is
      therefore the paper's own, and the outcome no longer rests on an assumption, so assumed is
      removed. Finding 2 is revised to say so. Outcome unchanged.
  - claim: ratings-group-effect
    agrees: true
    outcome: reproduced
    reason: b = 0.140 to 0.149, P = 0.939 to 0.952, both below 0.975 (reading i). Reading ii gives 0.112
      and 0.912, which would be partial.
    response: As for ratings-ips-effect; assumed removed. Outcome unchanged.
  - claim: ratings-interaction
    agrees: true
    outcome: reproduced
    reason: b = -0.149 to -0.155, P = 0.306 to 0.314 (reading i). Reading ii gives -0.296 and 0.176,
      which would be partial.
    response: As for ratings-ips-effect; assumed removed. Outcome unchanged.
  - claim: structural-no-group-difference
    agrees: true
    outcome: blocked
    reason: The archive holds only the group summary CSVs (S5 grey and white matter, with t, p and
      adjusted p per region), not per-participant volumes or T1 scans, so the claim cannot be tested.
    response: No change.
  notes: The verifier's problem 6 (the helpers agree with independent references on synthetic data to
    about 1e-14) needed no change. Problem 7, the notebook headers numbered "of 3" and "of 4", is fixed;
    all four now say "of 4", and the pointers to the summary name notebook 4.
'''
open(p,'w').write(s)
EOF
python -c "import yaml;d=yaml.safe_load(open('attempts/bierlich-2024-01.yaml'));print(len(d['outcomes']),len(d['verifications'][0]['results']))"; python tools/entry.py check entries/bierlich-2024 2>&1 | tail -5
```

```
18 18
error: attempts/bierlich-2024-01.yaml: verifications/0: Additional properties are not allowed ('notes' was unexpected)
1 error(s)
```

**Agent calls Bash**

```bash
grep -rn "verifications" schemas/ 2>/dev/null | head -3; ls schemas 2>/dev/null | head; grep -rln "\"verifications\"" --include=*.json . 2>/dev/null | grep -v executed | head
```

```
schemas/attempt.schema.json:400:    "verifications": {
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
./tools/api_schemas/common.schema.json
./schemas/attempt.schema.json
```

**Agent calls Bash**

```bash
sed -n 400,470p schemas/attempt.schema.json
```

```
"verifications": {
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
        "properties": {
          "date": {
            "type": "string",
            "format": "date"
          },
          "kind": {
            "enum": [
              "agent",
              "person",
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/bierlich-2024-01.yaml'; s=open(p).read()
a='''  notes: The verifier's problem 6 (the helpers agree with independent references on synthetic data to
    about 1e-14) needed no change. Problem 7, the notebook headers numbered "of 3" and "of 4", is fixed;
    all four now say "of 4", and the pointers to the summary name notebook 4.
'''
assert a in s; s=s.replace(a,'')
b='''    report is transcripts/bierlich-2024/verifier-1-report.md.
'''
assert s.count(b)==1
s=s.replace(b,'''    report is transcripts/bierlich-2024/verifier-1-report.md. Its problem 6 (the helpers agree with
    independent references on synthetic data to about 1e-14) needed no change. Its problem 7, the
    notebook headers numbered "of 3" and "of 4", is fixed in the revision; all four now say "of 4",
    and the pointers to the summary name notebook 4.
''')
open(p,'w').write(s)
EOF
python tools/entry.py check entries/bierlich-2024 2>&1 | tail -3; grep -n ": " questions/bierlich-2024.yaml | grep -v "^\S*\s*[a-z_]*: " | head
```

```
0 error(s)
```

**Agent calls Bash**

```bash
for f in attempts/bierlich-2024-01.yaml questions/bierlich-2024.yaml; do python - "$f" <<'EOF'
import sys,re
for i,l in enumerate(open(sys.argv[1]),1):
    body=re.sub(r'^\s*(- )?[A-Za-z_]+: ','',l,count=1)
    if ': ' in body and not body.strip().startswith(("'",'"')): print(sys.argv[1],i,l.rstrip())
EOF
done; grep -n "—\|rather" attempts/bierlich-2024-01.yaml questions/bierlich-2024.yaml entries/bierlich-2024/*.ipynb entries/bierlich-2024/README.md entries/bierlich-2024/ips_fmri.py | head
```

```
(Bash completed with no output)
```

**Agent**

Record validates. Confirming the executed copies match the entry as it stands.

**Agent calls Bash**

```bash
timeout 600 python tools/entry.py all entries/bierlich-2024 2>&1 | tail -6; date -u; git status --short
```

```
0 error(s)
pass  01_sample_roi_ratings.ipynb  (523 s, reused)
pass  02_whole_brain.ipynb  (1612 s, reused)
pass  03_dyad_composition.ipynb  (817 s, reused)
pass  04_tfce_summary.ipynb  (707 s, reused)
reused the executed copies of 2026-12-21 12:44 UTC: nothing the run reads has changed since (hash 0f2e46391065). Nothing was executed and no environment was built; --fresh runs it again.
Mon Dec 21 12:47:00 UTC 2026
 M attempts/bierlich-2024-01.yaml
 M entries/bierlich-2024/01_sample_roi_ratings.ipynb
 M entries/bierlich-2024/02_whole_brain.ipynb
 M entries/bierlich-2024/04_tfce_summary.ipynb
 M entries/bierlich-2024/README.md
 M entries/bierlich-2024/entry.yaml
 M entries/bierlich-2024/ips_fmri.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
[... 6 more lines not kept]
```

**Agent**

No outcome changed in this revision. The verifier agreed with all 18: 13 reproduced, 1 not reproduced (dyad-composition-no-effect) and 4 blocked. The entry passes its checks and ran cleanly twice; the second run, after the text edits, gave the same numbers as the first. Nothing is committed.

**What changed**
- **Ratings claims (the three ratings-* claims):** these no longer rest on an assumption, so I removed `assumed: true`. The paper's own saved model, `Data/behavioral/mod_full_IDint.rds`, has a random intercept for each of 59 participants (IDs 4 to 62), including the 8 the paper excluded. So fitting all 59 was the paper's own choice. The notebook now reads that file, and finding 2 says this.
- **dyad-composition-no-effect:** this stays not reproduced, as the claims file's criterion gives it. I added a question for a reader in `questions/bierlich-2024.yaml`: should the claim be judged on TFCE, since the paper's scripts and all its saved outputs for this analysis use TFCE? Under TFCE the claim would be reproduced.

**What I added**
- **Comparison with the paper's corrected-p maps (verifier point 3):** new cells (`check-deposited-p`) in notebooks 1 and 2 compare my corrected p with the paper's saved maps, cluster by cluster, for five tests. Counting cluster mass as the sum of t, every cluster is within 0.032 and on the same side of 0.05. The other definition (sum of t minus 3.1) is off by up to 0.21. The borderline clusters agree too: right MFG is 0.046 here and 0.045 in the paper's map. The saved cluster summaries list the same clusters with the same sizes.
- **Which head-IPS column (point 4):** the notebook now prints the lines of `conv_brms.R` that make `sync_head_m` the companion study's outcome and name `sync_head_h` the hobbies conversation. Every reading now runs under all five seeds and none gives a cluster. The closest is p = 0.053 for the hobbies column.
- **Demographics check:** the notebook prints the columns of `rapport_preprocessed.csv` and `perceived-synchrony_preprocessed.csv`. Neither holds age, IQ or AQ, which confirms the two Table 1 claims are blocked.
- **Four new pinned files:** the saved ratings model, `conv_brms.R` and the two CSVs, all from the same OSF project.

**What I corrected**
- Clusters now count as significant at p < 0.05, as the claims file says, instead of p ≤ 0.05. No value is exactly 0.05, so nothing moved.
- A p-value printed as "0.050" is actually 0.0498.
- The notebook headers now all say "of 4" (point 7). Runtimes, the README and the summary table are updated.
- The verification round is recorded under `verifications` in the attempt record, with the verifier's reasons and my responses.

**What I did not do**
- I did not change any claim, as the instructions require. Point 1 went to the reader as a question.
- Points 5 and 6 needed no fix beyond the threshold change above.
- No finding is rated critical, so there was nothing for the round-2 findings review.

## End of run

60 turns, 135 minutes, $5.53 at API prices, result: success.
