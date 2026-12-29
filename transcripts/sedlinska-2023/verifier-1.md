# sedlinska-2023 · verifier-1 · run 50779399915

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null; cat *.yaml *.yml *.json 2>/dev/null | head -300
```

```
total 212
drwxr-xr-x 6 runner runner   4096 Dec 21 11:10 .
drwxr-xr-x 8 runner runner   4096 Dec 21 11:10 ..
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 10:21 .bash_profile
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 10:21 .bashrc
drwxr-xr-x 5 runner runner   4096 Dec 21 11:10 .claude
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .env
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .env.development
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .env.development.local
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .env.local
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .env.production
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .env.production.local
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .env.test
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .env.test.local
drwx------ 2 runner runner   4096 Dec 21 11:10 .git
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 10:21 .gitconfig
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 10:21 .github
-rw-r--r-- 1 runner runner      0 Dec 21 11:10 .gitmodules
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 10:21 .idea
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 21 10:21 .mcp.json
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 300,900p sedlinska-2023.yaml
```

```
- quantity: Block by Index by Stimulation F
    value: 0.997
    tolerance: 0.1
  depends_on:
  - ppi-stimulation-block2
  criterion: The three-factor rmANOVA of ppi-stimulation-block2, reading (a), with its
    sphericity readings. Reproduced when Block and Block by Index have p < 0.05 and Index,
    Index by Stimulation and the three-way interaction have p >= 0.05 (the paper's test, for
    the absences); partially reproduced when the significant effects hold but an absence does
    not, or the reverse.
- id: ppi-pre-post
  statement: Comparing blocks 1 and 3 only, PPI changed with Block (p = 0.010) but showed no
    Stimulation effect (p = 0.468) and no Block by Stimulation interaction (p = 0.789), so the
    stimulation effect on PPI did not carry over to block 3.
  source: Supplementary Table 2; Results, Model-based analysis, paragraph 1
  quote: Thus, in contrast to PPI, the model-based Pavlovian parameter not only increased during
    active HD-tDCS, but also showed a transfer effect in block 3
  statistics:
  - about: Block
    test: repeated-measures ANOVA
[... 567 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dump.py <<'EOF'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} ===")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- out:'); print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--- out:'); print(''.join(d['text/plain']))
            else: print('--- out keys', list(d))
        elif o.get('output_type')=='error': print('--- ERR', o['ename'], o['evalue'])
EOF
python3 $TMPDIR/dump.py behaviour_eeg.ipynb
```

```
<persisted-output>
Output too large (46.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bc4102c2-e7c7-44f4-9eee-f5b9e1f0aab9/tool-results/ba0fp9abi.txt

Preview (first 2KB):
=== [0] markdown ===
# Reproducing Sedlinska et al. (2023) from OSF:73huk: behaviour and EEG

Paper. Sedlinska, Bolte, Melsæter, Mittner & Csifcsák (2023), "Transcranial direct-current stimulation enhances Pavlovian tendencies during intermittent loss of control", *Front. Psychiatry*, doi:10.3389/fpsyt.2023.1164208.

Dataset. OSF project 73huk, OSF Storage, every file read at version 1 and checked against that version's SHA-256 (the list is printed below). OSF does not version a project as a whole; the registry's target list dates it at `published_version` 2022-12-16T11:16:00.169960, and every file in it is at version 1. Version 1 is pinned because it is the only version of every file, it is the version the target list gives, and the files were uploaded in January 2020 and December 2022, before the paper (May 2023); the paper cites the project, not a file version.

Text. The claims file (`claims/sedlinska-2023.yaml`) was written from the version of record (Europe PMC, PMC10203223) with its supplement. The authors' manuscript deposited in the project (`04 Manuscript/...pdf`) is read only for the model equations the flattened published text lost (notebook `model.ipynb`).

This notebook tests the claims on behaviour, ratings and EEG; `model.ipynb` tests the reinforcement-learning model and the mixed model.

| claim | here |
|---|---|
| sample-exclusions | tested |
| blinding | blocked (`data_missing`): the guesses are not in the dataset |
| success-ratings-block, control-ratings-block | tested |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/bc4102c2-e7c7-44f4-9eee-f5b9e1f0aab9/tool-results/ba0fp9abi.txt"
}
```

```
1	
2	=== [0] markdown ===
3	# Reproducing Sedlinska et al. (2023) from OSF:73huk: behaviour and EEG
4	
5	Paper. Sedlinska, Bolte, Melsæter, Mittner & Csifcsák (2023), "Transcranial direct-current stimulation enhances Pavlovian tendencies during intermittent loss of control", *Front. Psychiatry*, doi:10.3389/fpsyt.2023.1164208.
6	
7	Dataset. OSF project 73huk, OSF Storage, every file read at version 1 and checked against that version's SHA-256 (the list is printed below). OSF does not version a project as a whole; the registry's target list dates it at `published_version` 2022-12-16T11:16:00.169960, and every file in it is at version 1. Version 1 is pinned because it is the only version of every file, it is the version the target list gives, and the files were uploaded in January 2020 and December 2022, before the paper (May 2023); the paper cites the project, not a file version.
8	
9	Text. The claims file (`claims/sedlinska-2023.yaml`) was written from the version of record (Europe PMC, PMC10203223) with its supplement. The authors' manuscript deposited in the project (`04 Manuscript/...pdf`) is read only for the model equations the flattened published text lost (notebook `model.ipynb`).
10	
11	This notebook tests the claims on behaviour, ratings and EEG; `model.ipynb` tests the reinforcement-learning model and the mixed model.
12	
13	| claim | here |
14	|---|---|
15	| sample-exclusions | tested |
16	| blinding | blocked (`data_missing`): the guesses are not in the dataset |
17	| success-ratings-block, control-ratings-block | tested |
18	| ppi-stimulation-block2, ppi-index-effects, ppi-pre-post | tested |
19	| accuracy-congruence-stimulation, accuracy-no-transfer, accuracy-valence-stimulation, accuracy-other-effects | tested |
20	| eeg-theta-null | tested |
[... 696 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 $TMPDIR/dump.py model.ipynb
```

```
<persisted-output>
Output too large (37.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/bc4102c2-e7c7-44f4-9eee-f5b9e1f0aab9/tool-results/bt132x0lf.txt

Preview (first 2KB):
=== [0] markdown ===
# Reproducing Sedlinska et al. (2023) from OSF:73huk: the reinforcement-learning model

Paper. Sedlinska et al. (2023), *Front. Psychiatry*, doi:10.3389/fpsyt.2023.1164208. Dataset. OSF project 73huk, OSF Storage, every file at version 1 (the only version of each; the target list dates the project at 2022-12-16T11:16:00.169960); see `behaviour_eeg.ipynb` for why this version. Text. The claims file was written from the version of record; the published text lost the model's equations in flattening, and they are taken here from the authors' manuscript deposited in the project (`04 Manuscript/...pdf`, section 2.6), which the first cell prints.

| claim | here |
|---|---|
| model-pi, model-go-bias, model-learning-rate, model-temperature | tested |
| pi-theta-mixed-model | tested |

The model is fitted with NUTS in numpyro, not Stan (both are the Hamiltonian Monte Carlo sampler the paper names), with the paper's six chains of 1,000 warm-up and 1,000 kept samples. The paper does not give the hierarchy, the transforms or the priors. The main reading is the one the deposited per-participant pi supports (see "Deposited pi"): participant intercepts with block and stimulation effects shared by all participants, pi and alpha through the normal CDF, beta through exp, r the feedback without the go-cost, Stimulation coded 0 (sham) and 1 (active). The criterion's other readings are run beside it: r with the go-cost, the logistic transform, and Stimulation coded -0.5 and 0.5 (computed from the same draws, as the coding only moves the block terms by half the interaction terms). The reading with participant-by-block deviations was not run: at its first warm-up iterations it used the sampler's limit of 1,023 steps per iteration, about ten times the main rea
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/bc4102c2-e7c7-44f4-9eee-f5b9e1f0aab9/tool-results/bt132x0lf.txt"
}
```

```
1	
2	=== [0] markdown ===
3	# Reproducing Sedlinska et al. (2023) from OSF:73huk: the reinforcement-learning model
4	
5	Paper. Sedlinska et al. (2023), *Front. Psychiatry*, doi:10.3389/fpsyt.2023.1164208. Dataset. OSF project 73huk, OSF Storage, every file at version 1 (the only version of each; the target list dates the project at 2022-12-16T11:16:00.169960); see `behaviour_eeg.ipynb` for why this version. Text. The claims file was written from the version of record; the published text lost the model's equations in flattening, and they are taken here from the authors' manuscript deposited in the project (`04 Manuscript/...pdf`, section 2.6), which the first cell prints.
6	
7	| claim | here |
8	|---|---|
9	| model-pi, model-go-bias, model-learning-rate, model-temperature | tested |
10	| pi-theta-mixed-model | tested |
11	
12	The model is fitted with NUTS in numpyro, not Stan (both are the Hamiltonian Monte Carlo sampler the paper names), with the paper's six chains of 1,000 warm-up and 1,000 kept samples. The paper does not give the hierarchy, the transforms or the priors. The main reading is the one the deposited per-participant pi supports (see "Deposited pi"): participant intercepts with block and stimulation effects shared by all participants, pi and alpha through the normal CDF, beta through exp, r the feedback without the go-cost, Stimulation coded 0 (sham) and 1 (active). The criterion's other readings are run beside it: r with the go-cost, the logistic transform, and Stimulation coded -0.5 and 0.5 (computed from the same draws, as the coding only moves the block terms by half the interaction terms). The reading with participant-by-block deviations was not run: at its first warm-up iterations it used the sampler's limit of 1,023 steps per iteration, about ten times the main reading, which puts six chains over the notebook's time limit.
13	
14	=== [1] code ===
15	import os, io, time, resource
16	os.environ.setdefault("XLA_FLAGS", "--xla_force_host_platform_dev
[... 538 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "gonogo.py"
}
```

```
1	"""Loading and measures for Sedlinska et al. (2023) on OSF:73huk.
2	
3	Dataset: OSF project 73huk ("Transcranial direct-current stimulation enhances
4	Pavlovian tendencies during intermittent loss of control"), osfstorage, every file
5	read at version 1; the target list dates the project at published_version
6	2022-12-16T11:16:00.169960 (OSF:73huk/2022-12-16T11:16:00.169960).
7	
8	Files are listed through OSF's API v2, read into memory at version 1 with fsspec
9	(size given, as docs/archives/osf.md requires) and checked against the SHA-256 of
10	that version. Nothing is written to disk.
11	
12	Where each parameter comes from is said beside it:
13	- "criterion": the claim's criterion in claims/sedlinska-2023.yaml;
14	- "paper, <section>": the published text (paper/ in the registry);
15	- "manuscript": the authors' manuscript deposited in the dataset
16	  (04 Manuscript/...pdf), used only for the model equations that the flattened
17	  published text lost;
18	- "assumption": a choice the paper leaves open, said why;
19	- "standard": a choice that cannot change a result.
20	"""
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import gonogo as g
f=g.list_files()
print(len(f))
import re
o=f[~f.path.str.match(r'01 Raw data/EEG/.*\.(easy|edf|info)$')]
print(o.path.str.replace(r'\d+_tdcs.*','<task>',regex=True).value_counts().to_string())
beh=f[f.path.str.startswith('01 Raw data/Behavioural data/') & f.path.str.endswith('.csv')]
print(sorted(int(re.search(r'/(\d+)_',p).group(1)) for p in beh.path))
print(f[f.path.str.contains('.info')].shape)
" 2>&1 | tail -40
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import gonogo as g
  File "gonogo.py", line 25, in <module>
    import fsspec
ModuleNotFoundError: No module named 'fsspec'
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > lf.py <<'EOF'
import requests,re,json
S=requests.Session()
def pages(u):
    while u:
        j=S.get(u,timeout=60).json(); yield from j['data']; u=j['links'].get('next')
rows=[]
for prov in pages("https://api.osf.io/v2/nodes/73huk/files/"):
    st=[prov['relationships']['files']['links']['related']['href']]
    while st:
        for it in pages(st.pop()+"?page[size]=100"):
            a=it['attributes']
            if a['kind']=='folder': st.append(it['relationships']['files']['links']['related']['href'])
            else: rows.append((a['materialized_path'],a['size'],a['current_version']))
print(len(rows))
for p,s,v in sorted(rows):
    if not re.search(r'/EEG/.*\.(easy|edf|info)$',p) and not re.search(r'Behavioural data/\d+_',p): print(p,s,v)
print(sorted(int(re.search(r'/(\d+)_',p).group(1)) for p,_,_ in rows if re.search(r'Behavioural data/\d+_',p)))
print([p for p,_,_ in rows if re.search(r'(27|60)[-_](pre|post)',p,re.I)])
print(json.dumps(S.get("https://api.osf.io/v2/nodes/73huk/").json()['data']['attributes'],indent=0)[:1500])
EOF
python3 lf.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/lf.py", line 1, in <module>
    import requests,re,json
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i 's/^import requests,re,json/import re,json,urllib.request\nclass _S:\n    def get(self,u,timeout=60):\n        r=urllib.request.urlopen(u,timeout=timeout); d=json.load(r)\n        class R: pass\n        o=R(); o.json=lambda:d; return o\nrequests=None/; s/^S=requests.Session()/S=_S()/' lf.py; python3 lf.py
```

```
296
/01 Raw data/EEG/00_README.txt 521 1
/01 Raw data/EEG/EEG_triggers.xlsx 31473 1
/02 Analyzed data/EEG/01_Midfrontal_theta_RMANOVA.csv 1731 1
/02 Analyzed data/EEG/01_README_Midfrontal_theta_RMANOVA.txt 813 1
/02 Analyzed data/EEG/02_Midfrontal_theta_LME.csv 2905 1
/02 Analyzed data/EEG/02_README_Midfrontal_theta_LME.txt 767 1
/03 Materials/RL_task.zip 140778 1
/04 Manuscript/Transcranial direct-current stimulation enhances Pavlovian tendencies during intermittent loss of control.pdf 965824 1
[0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 60, 61]
['/01 Raw data/EEG/20191030160419_TE_27_post_EEG-only.edf', '/01 Raw data/EEG/20191030152524_TE_27_pre_EEG-only.edf', '/01 Raw data/EEG/20191030160419_TE_27_post_EEG-only.easy', '/01 Raw data/EEG/20191030152524_TE_27_pre_EEG-only.easy']
{
"title": "Transcranial direct-current stimulation enhances Pavlovian tendencies during intermittent loss of control",
"description": "",
"category": "project",
"custom_citation": null,
"date_created": "2020-01-22T12:57:32.614123",
"date_modified": "2022-12-16T11:16:00.169960",
"registration": false,
"preprint": true,
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 -c "
import json,urllib.request
for u in ['https://api.osf.io/v2/nodes/73huk/children/','https://api.osf.io/v2/nodes/73huk/files/','https://api.osf.io/v2/nodes/73huk/wikis/']:
    d=json.load(urllib.request.urlopen(u)); print(u, len(d['data']), [x.get('attributes',{}).get('name') or x['id'] for x in d['data']])
"; python3 -c "import scipy, numpy, pandas; print(scipy.__version__)"; python3 -c "import pingouin" 2>&1|tail -1
```

```
https://api.osf.io/v2/nodes/73huk/children/ 0 []
https://api.osf.io/v2/nodes/73huk/files/ 1 ['osfstorage']
https://api.osf.io/v2/nodes/73huk/wikis/ 0 []
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import scipy, numpy, pandas; print(scipy.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'scipy'
ModuleNotFoundError: No module named 'pingouin'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "hierarch|6,000|6000|warm|block-wise|individual|5\.17|linear steps|pooled|reward sensitiv|chains" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 1: Sedlinska et al. (2023), OSF:73huk**

I count 16 claims in `sedlinska-2023.yaml`. The notebooks treat 15 as tested and 1 as blocked (`blinding`). In my verdicts below, 10 are reproduced, 3 partially reproduced, 1 not reproduced and 1 blocked; `eeg-theta-null` is reproduced but only weakly.

### A. Outcomes

| claim | outcome | reason |
|---|---|---|
| sample-exclusions | partially_reproduced | 57 task files, 30 active and 27 sham, and all 57 pass the 10% rule (behaviour_eeg cell 6). The three excluded participants (13, 17, 59) have no deposited files, so "3 excluded by the response criterion" can't be tested (data_missing). The EEG sample of 55 matches the README, which excludes 27 and 60; the claims file says this part is reported, not tested. |
| blinding | blocked (data_missing) | I checked the archive through the API: 296 files, all at version 1, one storage provider, no child components, no wiki. No table, README or task file holds the end-of-session guesses (cell 8 prints the task-file columns). Nothing can be tested. |
| success-ratings-block | reproduced | n = 56, and participant 8 has no ratings, which matches the paper's df of (1,54). Block F = 40.285 (p < .001), Stimulation p = .788, interaction p = .078. With pooled SD, d = -0.933 for block 2 and 0.596 for block 3, both exact (cell 11). |
| control-ratings-block | reproduced | Block F = 17.867, Stimulation p = .934, interaction p = .286. d for block 2 against 1 is -0.643 (exact). Block 3 is above block 2 (d = 0.865) (cell 12). |
| ppi-stimulation-block2 | reproduced | Stimulation F = 4.117, p = .047. Block × Stimulation F = 3.802, p_GG = .031. d in block 2 = 0.672 [0.091, 1.250] (cell 14). |
| ppi-index-effects | reproduced | With Greenhouse-Geisser: Block p = .0175, Block × Index p = .0236, Index p = .115, Index × Stimulation p = .099, three-way p = .363 (cells 14–15). |
| ppi-pre-post | reproduced | Block F = 7.22, p = .0095. Stimulation p = .468, interaction p = .789. PPI is lower in block 3 (cell 17). |
| accuracy-congruence-stimulation | reproduced | Stimulation p = .479, Congruence × Stimulation p = .025, Block × Congruence × Stimulation p_GG = .029. With the criterion's per-participant mean, the block 2 congruent d is 0.752 [0.189, 1.402], inside the paper's CI (cell 19). |
| accuracy-no-transfer | reproduced | Block 3 CIs include zero: congruent 0.148 [-0.369, 0.662], incongruent -0.142 [-0.651, 0.409] (cell 21). |
| accuracy-valence-stimulation | reproduced | Congruence × Valence × Stimulation p = .032. Under reading (a), Go-to-Win d = 0.824 [0.248, 1.344] and both Avoid CIs include zero (cell 23). That d is outside the 0.421 ± 0.317 tolerance, which the criterion doesn't require. |
| accuracy-other-effects | reproduced | All five effects p < .05 (cell 25). Congruent cards are 0.121 more accurate. |
| eeg-theta-null | reproduced (weak) | None of the main effects or the three-way interaction reaches significance under any baseline reading, nor on the deposited values (cell 33). The notebook's own MFtheta correlates only 0.4–0.55 with the deposited values (cell 31), and gives a three-way F of about 0 and a negative d. The paper's F = 3.259 and d = 0.317 come out only from the deposited table. |
| model-pi | not_reproduced | Under every reading and seed, 1 of 4 HDIs matches the paper. Block 2 pi is reliably *positive* (MC = +1.67 [0.70, 2.75]) where the paper has -0.233 (model cell 8). Neither the block pair nor the stimulation pair holds. |
| model-go-bias | partially_reproduced | Best reading (logit) gets 3 of 4. The block 2 increase is never found; the main reading gets 2 of 4 (cell 10). |
| model-learning-rate | reproduced | The go-cost reading gets 3 of 3. The main reading gets 2 of 3: stim × block3 HDI [-0.476, 0.019] against the paper's [-0.474, -0.0066] (cell 12). |
| model-temperature | reproduced | Main reading gets 4 of 4. MCs are -0.505, -0.457, 0.226, 0.228, all within tolerance, with HDIs almost identical to the paper's (cell 14). |
| pi-theta-mixed-model | reproduced (deposited inputs only) | On the deposited pi and theta with ±1 coding: Stimulation × Block = 0.053, t = 32.86, p < .001, and no theta term p < .05. Every t matches the paper, except that the Stimulation and Block signs are flipped, which points to opposite coding (cell 16). On the notebook's own pi with the same coding, Block × theta has p = .018, so only one part would hold. |

### B. Problems

1. **[affects a conclusion]** `gonogo.rl_model` with `block_dev=False` (model cells 0 and 3). The criterion asks for parameters per participant *and block*, but no reading with participant-by-block deviations was run (the notebook cites time). Leaving them out narrows the group-level HDIs, which favours "excludes zero" in model-learning-rate, model-temperature and model-go-bias.
   - Two things support the choice: the deposited pi changes are nearly constant within each group, and the beta HDIs match the paper.
   - Against it: the fitted pi correlates only 0.164 with the deposited pi (cell 6). The fitted model is therefore not the authors' model for pi, and the model-pi verdict rests on an unvalidated model.
2. **[affects a conclusion]** Model cell 4. The readings are not crossed: go-cost was run only with probit, and logit only without the cost. For model-go-bias the best reading is logit at 3 of 4, so logit with the go-cost could change partial to reproduced.
3. **[affects a conclusion]** Model cell 16 (pi-theta-mixed-model).
   - Theta is the deposited "conflict theta" (incongruent minus congruent, per its README). That is neither of the criterion's readings (mean over congruency, or incongruent only), and the notebook's own MFtheta isn't used.
   - The verdict that matches the paper depends entirely on the authors' deposited pi and theta. With the notebook's own pi and the paper's (effect) coding, Block × theta has p = .018.
   - It uses Wald z instead of the Satterthwaite df the criterion names. This is minor at about 53 df.
4. **[does not affect a conclusion, claims-file misreading]** Accuracy effect sizes (cells 19, 21, 23). The paper's d values (0.563, -0.352, 0.113, -0.120, 0.421, -0.274, 0.167, 0.037, and the CI [-0.262, 0.492] against the paper's [-0.254, 0.498]) come out exactly only when card or block values are *stacked* as separate observations. The claims file says each participant's mean. So the paper's ds probably treat repeated measures as independent, and the claims-file expected values don't match the measure the criterion defines. The verdicts hold under the criterion's measure.
5. **[does not affect a conclusion]** Behaviour_eeg cell 30: EEG timing. Intervals between cues in the EEG differ from the task file's by a median of 239 ms and up to 480 ms per recording. Whether the markers are locked to cue onset, rather than the task `time` logging another event, is never settled. Together with the 0.4–0.55 correlation with the deposited theta, the notebook's own MFtheta can't be taken as the paper's measure. The absence verdict holds on the deposited values as well.
6. **[does not affect a conclusion]** Cell 6. The "IDs 1–61 without 20" sampling frame is asserted without a printed source. Participant 27's artifact exclusion isn't examined, though their EEG files exist and `theta()` could report their kept epochs.
7. **[does not affect a conclusion]** Model cell 3, `table(..., "pm")`. The ±0.5 coding is derived algebraically from the 0/1 draws rather than refitted, so the priors are not those of a true ±0.5 model. The algebra itself is correct.
8. **[does not affect a conclusion, claims-file note]** ppi-pre-post. The notebook's Index × Stimulation result is F = 1.931, p = .170, so in Supplementary Table 2 only the printed F (0.011) is the misprint, not the whole row.

### C. What I could not check

- **Helper functions on synthetic inputs** (`mixed_anova` with its GG/HF epsilons, `bca_paired`, `hdi`): my environment has no numpy or scipy. The many exact matches to the paper's F values are indirect evidence that `mixed_anova` is right.
- **Hierarchy, priors and reward coding:** the manuscript's section 2.6 is printed only up to "hierarchical Bayesian modeling using Hamil…" (model cell 1). Printing the rest of the section would show whether the manuscript specifies these.
- **EEG marker timing:** a per-recording lag distribution between the EEG markers and each task-file event (cue and response) would settle problem 5.
- **Missing outputs** that would let me finish the checks:
  - the go-cost × logit fit;
  - a participant-by-block fit, even with fewer chains;
  - the mixed model on the notebook's own MFtheta (both criterion readings) with its own pi;
  - the epochs kept for participant 27;
  - the text of the deposited LME/theta READMEs.

## End of run

13 turns, 3 minutes, $1.33 at API prices, result: success.
