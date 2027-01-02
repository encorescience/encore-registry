# epp-2025 · author-revise-2 · run 53263996240

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls; ls -R entries/epp-2025 transcripts/epp-2025 paper questions | head -80; cat transcripts/epp-2025/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/bei7bo7rs.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Sat Jan  2 07:21:00 UTC 2027
265f9d34 Agent run on epp-2025: verifier-2 (success)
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
[... 228 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,420p docs/protocol.md
```

```
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code
[... 361 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p docs/protocol.md; ls attempts/ | grep epp; ls attempts/epp* executed/epp* summaries/epp* 2>/dev/null; wc entries/epp-2025/*; df -h . $TMPDIR; nproc; free -g
```

```
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Set an L2 size when you fix OpenBLAS's processor type.** Some entries set
  `OPENBLAS_CORETYPE="Haswell"`, so that every machine rounds the same way.
  With OpenBLAS 0.3.34, which numpy 2.5.2 to 2.6.0 include, that setting
  alone can crash on AMD Zen 4 and 5 processors, and GitHub sometimes assigns
  one. The run then ends in a segmentation fault or a `BrokenProcessPool`
  error. Set `OPENBLAS_L2_SIZE="2048"` as well, before numpy is imported, and
  leave the processor type as it is. The L2 size has no effect on other
  processors. The bug is OpenMathLib/OpenBLAS#6021.
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/epp-2025/entry.yaml entries/epp-2025/README.md; ls -la transcripts/epp-2025; cat tools/entry.py | head -150
```

```
schema_version: 1
name: epp-2025
type: reproduction
title: BOLD signal changes and oxygen metabolism across the human cortex (Epp et al. 2025)
description: Tests the 63 claims of Epp et al. (2025) on OpenNeuro ds004873, which holds BOLD and quantitative
  MRI of 40 adults during arithmetic, memory, control and rest, a control study of 18 and a replication
  study of 10. It compares changes of blood flow, oxygen extraction and oxygen metabolism with the sign
  of the BOLD change, and counts the voxels where metabolism and BOLD go opposite ways.
license: Apache-2.0
notebooks:
- path: reproduce_epp_2025.ipynb
  title: Reproducing Epp et al. (2025), main and replication studies
  runtime_minutes: 42
- path: reproduce_epp_2025_control_study.ipynb
  title: Reproducing Epp et al. (2025), control study with 3-min blocks
  runtime_minutes: 11
helpers:
- epp.py
related:
- id: openneuro:ds004873/2.0.7
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n=====[{i}] {c['cell_type']} {c['metadata'].get('tags','')} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if o['output_type']=='stream': print('--out--\n'+''.join(o['text']))
        elif 'data' in o: print('--data--',list(o['data']), ''.join(o['data'].get('text/plain',''))[:1500])
E
python3 $TMPDIR/dump.py executed/epp-2025/reproduce_epp_2025.ipynb > $TMPDIR/main.txt; python3 $TMPDIR/dump.py executed/epp-2025/reproduce_epp_2025_control_study.ipynb > $TMPDIR/ctl.txt; wc $TMPDIR/*.txt; wc attempts/epp-2025-01.yaml; cat executed/epp-2025/result.json; ls -la executed/epp-2025; cat questions/epp-2025.yaml
```

```
Exit code 1
   304   2593  22206 /tmp/claude-1001/ctl.txt
  6886  56203 480051 /tmp/claude-1001/main.txt
  7190  58796 502257 total
  2126  21027 134178 attempts/epp-2025-01.yaml
{
 "entry": "epp-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_epp_2025.ipynb",
   "ok": true,
   "seconds": 2803,
   "error": null
  },
  {
   "notebook": "reproduce_epp_2025_control_study.ipynb",
   "ok": true,
   "seconds": 699,
   "error": null
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/epp-2025/epp.py
```

```
<persisted-output>
Output too large (63.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/bxydtoos3.txt

Preview (first 2KB):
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
[... 34 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/epp-2025/epp.py",
 "allow_large": true
}
```

```
1	"""Loading and measures for Epp et al. (2025) on OpenNeuro ds004873, snapshot 2.0.7.
2	
3	Everything is read into memory from the pinned S3 object versions that OpenNeuro's API lists
4	for the snapshot. Nothing is written to disk.
5	
6	Where the parameters come from
7	------------------------------
8	Letters A to I are the shared methods in the opening comment of claims/epp-2025.yaml. "code" is
9	https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics at commit 1b22c2c, which the
10	paper links.
11	
12	- Volumes of each condition: 20 volumes per block after the first 5 or 6 (Methods, PLS analysis;
13	  the index lists are those of the preprocessing notebook, cells 15 and 19).
14	- CBF / 0.75, CMRO2 and OEF formulas, R2' from BOLD (equation 4): methods D and E, preprocessing
15	  notebook cell 23.
16	- T2 space to MNI: FLIRT matrix (T2 to T1w, trilinear onto the 1 mm T1w grid), then the fMRIPrep
17	  transform (linear), as in preprocessing notebook cell 27. `Warp` repeats these two steps at the
18	  voxels of the group mask only.
19	- Mean-centred PLS: the arithmetic of the pyls package (github.com/rmarkello/pyls) for one group and
20	  two conditions, where it reduces to the mean paired difference (see `PLS`).
[... 1408 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt",
 "offset": 1,
 "limit": 1700,
 "allow_large": true
}
```

```
1	
2	=====[0] markdown  id=c000
3	# Reproducing Epp et al. (2025) from OpenNeuro ds004873
4	
5	**Paper.** Epp SM, Castrillón G, Yuan B, Andrews-Hanna J, Preibisch C, Riedl V (2025). BOLD signal changes can oppose oxygen
6	metabolism across the human cortex. *Nature Neuroscience*.
7	[doi:10.1038/s41593-025-02132-9](https://doi.org/10.1038/s41593-025-02132-9).
8	
9	**Dataset.** [OpenNeuro ds004873](https://openneuro.org/datasets/ds004873/versions/2.0.7), snapshot 2.0.7
10	(doi:10.18112/openneuro.ds004873.v2.0.7). The paper names the dataset without a version. 2.0.7 is the latest snapshot and the only
11	one made after the paper was published, and its title is the paper's. Every file is read into memory at the object version that the
12	snapshot lists; nothing is written to disk.
13	
14	**Text.** The claims were written from the version of record (open access, PubMed Central PMC13156032), its Supplementary
15	Information and the paper's code at [NeuroenergeticsLab/two_modes_of_hemodynamics](https://github.com/NeuroenergeticsLab/two_modes_of_hemodynamics),
16	commit 1b22c2c. "The code" below means that repository.
17	
18	**Outside inputs.** The Glasser atlas of 360 regions in MNI space (github.com/brainspaces/glasser360, commit f6ebdcb), the VENAT vein
19	atlas (figshare, doi:10.6084/m9.figshare.7205960.v4), the PET decrease peaks of Shulman et al. (1997) as reprinted in Raichle et al. (2001,
20	doi:10.1073/pnas.98.2.676), and the PET OEF values that Hyder et al. (2016, doi:10.1177/0271678X15625349) print.
[... 1680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt",
 "offset": 1700,
 "limit": 2300,
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/main.txt",
 "offset": 4000,
 "limit": 2900,
 "allow_large": true
}
```

```
1700	recorded as partial.
1701	
1702	=====[54] markdown  id=c049
1703	### fig2c-no-negative-cbv-t2star
1704	
1705	> In negative BOLD masks there is also no significant decrease of CBV or T2* across subjects.
1706	
1707	Source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism, paragraph 1; Fig. 2c.
1708	
1709	=====[55] code ['claim:fig2c-no-negative-cbv-t2star'] id=c050
1710	for m in ["neg", "neg3.1", "neg4"]:
1711	    o, _ = NATIVE["calccontrol", m]
1712	    print(m, o.loc[["T2Smap", "cbv"]].to_string(float_format=lambda x: f"{x:.4g}"), "\n")
1713	_, k = NATIVE["calccontrol", "neg"]
1714	print("subjects with a fall: T2*", int((k["T2Smap"] < 0).sum()), "of", len(k["T2Smap"]), "; CBV", int((k["cbv"] < 0).sum()),
1715	      "of", len(k["cbv"]))
1716	CK = checks("calccontrol", ["T2Smap", "cbv"])
1717	fig, ax = plt.subplots(1, 2, figsize=(10, 3))
1718	strip(ax[0], {"T2* (39)": k["T2Smap"], "CBV (9)": k["cbv"]}, title="CALC-negative areas against CTRL, each subject")
1719	ax[0].set_ylabel("change (%)")
[... 2280 more lines not kept]
```

```
4000	360 Glasser regions; alpha: {'1/0.75 (code)': 0.374, '1.25 (Methods)': 0.381}
4001	M: mean 11.41%, s.d. 1.02, range 8.92 to 13.30
4002	CBF scaling 1/0.75 (code)
4003	quantity  measured  paper  tolerance verdict
4004	   alpha    0.3744   0.38      0.038      in
4005	       M   11.4053  11.20      1.000      in
4006	CBF scaling 1.25 (Methods)
4007	quantity  measured  paper  tolerance verdict
4008	   alpha    0.3809   0.38      0.038      in
4009	       M   11.4053  11.20      1.000      in
4010	
4011	--data-- ['image/png', 'text/plain'] <Figure size 900x300 with 2 Axes>
4012	
4013	=====[146] markdown  id=c141
4014	**Result: reproduced.**
4015	The fit over the medians of 360 Glasser regions gives alpha 0.374 (0.381 with the Methods' CBF
4016	scaling), and M is 11.4% on average (8.9 to 13.3 over the 40 subjects). Both are within tolerance.
4017	
4018	=====[147] markdown  id=c142
4019	### figs7-davis-discordant
[... 2868 more lines not kept]
```

**Agent**

I've read the report, the helper and the executed notebook. Next is the attempt record, then the claims criteria behind the disputed outcomes.

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/epp-2025-01.yaml'))
print({k:(v if not isinstance(v,(list,dict)) else (type(v).__name__,len(v))) for k,v in d.items()})
print(yaml.dump(d['provenance'],allow_unicode=True,width=200))
for i,x in enumerate(d['deviations'] if 'deviations' in d else []): print(i+1,x)
print('----findings')
for i,f in enumerate(d['findings']): print(i+1,f)
for v in d['verifications']:
    print({k:(x if not isinstance(x,list) else len(x)) for k,x in v.items()})
E
sed -n 1,60p attempts/epp-2025-01.yaml; grep -n "^[a-z]" attempts/epp-2025-01.yaml
```

```
Sat Jan  2 07:21:34 UTC 2027
{'schema_version': 3, 'id': 'epp-2025-01', 'datasets': ('list', 1), 'paper': 'doi:10.1038/s41593-025-02132-9', 'date': datetime.date(2027, 1, 1), 'entry': 'epp-2025', 'provenance': ('dict', 4), 'inputs': ('list', 5), 'outcomes': ('list', 63), 'findings': ('list', 27), 'verifications': ('list', 1)}
accountable:
  name: CatalystNeuro
agent:
  harness: Claude Code
  model: claude-opus-5-6
  protocol: pilot-21
kind: agent
runner:
  platform: GitHub Actions
  url: https://github.com/encorescience/encore-registry/actions/runs/53197649612

----findings
1 {'kind': 'metadata_error', 'severity': 'critical', 'statement': "In all 10 replication subjects the files named R2prime, for CALC and for CTRL, are identical to the CALC blood flow file. Their medians are 19.5 to 40.9, where the R2' that the stored OEF and CBV imply is 4.8 to 9.2 per s. R2' of this study is therefore not in the dataset.", 'notebook': 'reproduce_epp_2025.ipynb', 'output': 'finding-replication-r2prime'}
2 {'kind': 'metadata_error', 'severity': 'critical', 'statement': "For sub-r074 in CTRL the OEF file is the CBV map of sub-r075 in CALC, with a median of 3.9 where the OEF implied by the same subject's CMRO2 and CBF is 0.57. For sub-r073 in CALC the OEF file is that of sub-r074, which correlates at 0.48 with the implied OEF, against 1.00 for sub-r074. The CMRO2 files, which the claims use, are not affected.", 'notebook': 'reproduce_epp_2025.ipynb', 'output': 'finding-replication-swapped-maps'}
3 {'kind': 'metadata_error', 'severity': 'critical', 'statement': 'In MNI and T1w space the file named CALC desc-orig_cmro2 of sub-p029 is identical to the CTRL file. The T2-space files differ, as they should. The analyses here use the corrected CALC map (desc-CBV), which is right.', 'notebook': 'reproduce_epp_2025.ipynb', 'output': 'finding-p029-uncorrected-cmro2'}
4 {'kind': 'format_error', 'severity': 'major', 'statement': 'Two BOLD files end before the volumes their headers state, after 
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/epp-2025-01.yaml'))
o=d.get('outcomes') or d.get('claims')
for x in o:
    if x.get('assumed') or x.get('deviations') or x['claim'] in('fig2d-auditory-clusters-opposed','fig2d-cmro2-in-clusters','fig5-baseline-regression-concordant'):
        y={k:v for k,v in x.items() if k!='notes'}; print(y,'\n')
v=d['verifications'][-1]
for k,x in v.items():
    if isinstance(x,list):
        for q in x: print(k,q,'\n')
E
```

```
<persisted-output>
Output too large (89.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/b4an7u58b.txt

Preview (first 2KB):
{'claim': 'table1-gm-baseline-values', 'outcome': 'reproduced', 'notebook': 'reproduce_epp_2025.ipynb', 'output': 'claim:table1-gm-baseline-values', 'measured': [5.45, 4.86, 0.39, 44.2, 127.4], 'deviations': ['Grey matter maps in T2 space are missing for 17 subjects and were segmented here from the T2 map and the fitted T2-to-T1w matrix, at a threshold set on the 23 stored maps, with which they overlap at a Dice of 0.80 to 0.87.']} 

{'claim': 'fig2a-pls-first-latent-variable', 'outcome': 'partially_reproduced', 'notebook': 'reproduce_epp_2025.ipynb', 'output': 'claim:fig2a-pls-first-latent-variable', 'deviations': ["sub-p067 has no preprocessed BOLD in the dataset. Its BOLD change is derived from its stored CALC R2' by the code's equation 4, and it is left out of analyses that need signal levels or a first-level GLM.", "The MNI BOLD file of sub-p051 is cut short, so its MNI values come from its T2-space series, warped with the code's two steps.", "Voxels whose baseline BOLD signal is below 10% of the subject's median have no usable percent change and are left out.", 'pyls is replaced by the same arithmetic written out for one group and two conditions.']} 

{'claim': 'fig2b-calc-positive-canonical', 'outcome': 'reproduced', 'notebook': 'reproduce_epp_2025.ipynb', 'output': 'claim:fig2b-calc-positive-canonical', 'measured': [0.359, 6.5, 3.07, 2.12], 'deviations': ["sub-p067 has no preprocessed BOLD in the dataset. Its BOLD change is derived from its stored CALC R2' by the code's equation 4, and it is left out of analyses that need signal levels or a first-level GLM.", "The MNI BOLD file of sub-p051 is cut short, so its MNI values come from its T2-space series, warped with the code's two steps.", "Voxels whose baseline BOLD signal is belo
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
t=open('claims/epp-2025.yaml').read()
i=t.index('\nclaims:') if '\nclaims:' in t else 9000
print(t[:i])
d=yaml.safe_load(t)
for c in d['claims']:
    if c['id'] in('fig2d-auditory-clusters-opposed','fig2d-cmro2-in-clusters','fig2d-cluster-counts','fig5c-external-qsm','fig4b-voxel-class-location','fig4b-mixed-voxels-cmro2-rises','fig4b-mixed-voxels-cbf','fig5-baseline-regression-concordant','fig5-baseline-regression-discordant','fig3c-discordant-shares-calc','fig5d-cmro2-cbf-correlation','fig5d-cmro2-oef-correlation','fig5d-cmro2-cbv-correlation','fig4a-voxel-classes','figs3a-cbf-peak-range'): print(c['id'],'\n  ',c.get('criterion'),'\n')
E
```

```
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
# and task regressions were seen, and they equal the numbers printed in the paper but for one (the
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,collections
d=yaml.safe_load(open('attempts/epp-2025-01.yaml'))
c=collections.Counter()
for x in d['outcomes']:
    for q in x.get('deviations',[]): c[q]+=1
for q,n in c.items(): print(n,'|',q)
print()
for x in d['outcomes']:
    print(x['claim'],x['outcome'],'ASSUMED' if x.get('assumed') else '','SEED' if x.get('seed_sensitive') else '',x.get('measured'))
v=d['verifications'][-1]
for q in v['results'][:6]: print(q)
for q in v['results']:
    if not q['agrees']: print(q)
E
```

```
11 | Grey matter maps in T2 space are missing for 17 subjects and were segmented here from the T2 map and the fitted T2-to-T1w matrix, at a threshold set on the 23 stored maps, with which they overlap at a Dice of 0.80 to 0.87.
32 | sub-p067 has no preprocessed BOLD in the dataset. Its BOLD change is derived from its stored CALC R2' by the code's equation 4, and it is left out of analyses that need signal levels or a first-level GLM.
44 | The MNI BOLD file of sub-p051 is cut short, so its MNI values come from its T2-space series, warped with the code's two steps.
43 | Voxels whose baseline BOLD signal is below 10% of the subject's median have no usable percent change and are left out.
1 | pyls is replaced by the same arithmetic written out for one group and two conditions.
2 | 39 subjects, as sub-p067 has no preprocessed BOLD and no first-level map.
1 | The stored first-level maps of sub-p030, p033, p048 and p064 do not match the BOLD of the same subjects; they are used as stored.
7 | The stored first-level z maps have no negative values, so the negative masks come from a first-level GLM run here on the stored preprocessed BOLD (6 mm smoothing, 100 s high-pass, motion and displacement estimated from the raw series, CSF, WM and dvars), as the fMRIPrep confounds are not in the dataset. nilearn's GLM on the same series gives areas that overlap these with a median Dice of 0.95, and is shown as a check.
25 | sub-p028 has no events file and takes the block order that the other subjects with four conditions share.
1 | 39 subjects, as sub-p067 has no preprocessed BOLD. Its raw series is in the dataset and is added as a variant.
1 | 39 subjects for T2* and 9 for CBV, as sub-p067 has no preprocessed BOLD. Its raw series is in the dataset and is added as a variant.
1 | Fragments are joined by a rule (same dominant Yeo network, within 6 mm), as the paper fused them by eye.
1 | The clusters are not the paper's eight and nine (see fig2d-cluster-counts).
1 | Auditory clusters are 
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/ctl.txt | head -320; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/epp-2025.yaml'))
for c in d['claims']:
    if c['id'] in('figs6-replication-n-ratios','figs6-replication-discordant','fig4b-concordant-only-canonical','fig5b-baseline-differences','fig5a-baseline-correlations','fig5a-task-involved-shares','figs8-control-masks','figs2h-conjunction-voxels','figs5-semiquantitative-calc-negative','figs2c-calc-rest-positive','fig5c-external-venous-density','fig5-task-regression-concordant'): print(c['id'],'\n  ',c.get('criterion'),'\n')
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=0)[:6000])
E
grep -n '"proposed"' -A25 schemas/attempt.schema.json
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/bgw4g8mkh.txt

Preview (first 2KB):
=====[0] markdown  id=c000
# Reproducing Epp et al. (2025) from OpenNeuro ds004873: the control study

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

[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "proposed\|verification" tools/entry.py | head -60; ls executed/epp-2025/.venv/bin | head -30; cd $TMPDIR && timeout 60 executed/epp-2025/.venv/bin/python -c "
import sys; sys.path.insert(0,'entries/epp-2025')
import epp,time; t=time.time(); print(len(epp.listing()), time.time()-t)"
```

```
416:        # A verification round's review of a finding points at the finding by its number in the record.
417:        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
420:                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
425:        for rnd in (attempt.get("verifications") or [])[1:]:
447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 405,460p tools/entry.py; tail -c 21500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/bgw4g8mkh.txt | head -c 9000
```

```
# A later review of an earlier attempt's findings (`findings_review`) rates those about the data, each once,
        # by its number in the record; an attempt that rates its own findings (pilot-18 on) has no such review.
        seen = set()
        for item in (attempt.get("findings_review") or {}).get("findings") or []:
            number, its = item["finding"], attempt.get("findings") or []
            if number > len(its) or number in seen:
                report.error(where, f"`findings_review` names finding {number} " + ("twice" if number in seen else
                                    f"and the record has {len(its)} findings"))
            elif its[number - 1].get("severity"):
                report.error(where, f"`findings_review` rates finding {number}, which the attempt rated itself")
            seen.add(number)
        # A verification round's review of a finding points at the finding by its number in the record.
        for r, rnd in enumerate(attempt.get("verifications") or [], 1):
            for item in rnd.get("findings") or []:
                if item["finding"] > len(attempt.get("findings") or []):
                    report.error(where, f"verification round {r} reviews finding {item['finding']}, and the record "
                                        f"has {len(attempt.get('findings') or [])} findings")
        # The latest round that reviewed a claim decides it; a third round may review only some. Round 1
        # does not bind: the revision after it may change outcomes, and round 2 reviews them.
        agreed = {}
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 12500 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/bgw4g8mkh.txt
```

```
0            0       3
30-s, near CTRL              0            0       3

--data-- ['image/png', 'text/plain'] <Figure size 1100x320 with 3 Axes>
--data-- ['image/png', 'text/plain'] <Figure size 700x280 with 1 Axes>
--out--
notebook time: 11.6 min


=====[11] markdown  id=c011
**Result: partially reproduced.**
BOLD stays stable through the 3-min blocks. In areas within grey matter the last minute has 99%,
112% and 104% of the amplitude of the middle minute in CALC-positive, CALC-negative and MEM-positive
areas, and 93% or more under every reading. The amplitudes are 0.372, -0.337 and 0.316%; only the
last is within tolerance. The 100 s filter of the Methods raises the CALC-positive one to 0.469%,
and with the neighbouring CTRL blocks as baseline to 0.530%, still below 0.54%, while the other two
amplitudes are then too small. Without the grey matter mask it is 0.319%. At most two of the three
amplitudes are within tolerance, in one reading without the grey matter mask. The first minute peaks
at 0.47 to 0.75% in CALC-positive areas.

[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
p=s['properties']
def sh(x): print(json.dumps(x,indent=0)[:5000]); print('=======')
sh(p['verifications']); 
o=p['outcomes']['items']['properties']; sh(o.get('proposed')); print(list(o))
sh(p['findings'])
E
ls attempts | wc -l; grep -l "proposed:" attempts/*.yaml | head
```

```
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
"properties": {
"date": {
"type": "string",
"format": "date"
},
"kind": {
"enum": [
"agent",
"person",
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/p1.py <<'E'
import sys; sys.path.insert(0,'entries/epp-2025')
import epp,time
import numpy as np
from scipy import ndimage
def ld(s):
    br=epp.nii(f"derivatives/sub-{s}/anat/sub-{s}_BrMsk_CSF.nii")[0]>0.5
    r0=epp.nii(epp.qmri(s,"task-control_space-T2_R2prime"))[0]
    r1=epp.nii(epp.qmri(s,"task-calc_space-T2_desc-semi-quant_R2prime"))[0]
    g=epp.stream4d(f"derivatives/sub-{s}/func/sub-{s}_task-all_space-T2_desc-preproc_bold.nii.gz")
    h,shape=next(g); Y=np.empty((shape[3],br.sum()),np.float32)
    for t,a in g:
        for k in range(a.shape[3]): Y[t+k]=a[...,k][br]
    return br,r0,r1,Y,h.get_zooms()[:3]
for s in sys.argv[1:]:
    t0=time.time()
    br,r0,r1,Y,z=ld(s)
    V=epp.vols(s)
    imp=np.nan_to_num((r0-r1)*100*epp.TE)
    x=imp[br]
    med={k:np.median(Y[v],0) for k,v in V.items()}
    ch=np.nan_to_num(100*(med['calc']-med['control'])/med['control'])
    def r(b,nm,mask=None):
        k=(np.abs(b)<8)&(np.abs(x)<8)&(x!=0)
        print(s,nm,'r %.3f sd %.3f slope %.3f  imp sd %.3f'%(np.corrcoef(b[k],x[k])[0,1],b[k].std(),np.polyfit(b[k],x[k],1)[0],x[k].std()),flush=True)
    r(ch,'dep')
    mean={k:Y[v].mean(0) for k,v in V.items()}
    r(np.nan_to_num(100*(mean['calc']-mean['control'])/mean['control']),'mean')
    v=np.zeros(br.shape,np.float32); w=br.astype(np.float32)
    def sm(b,f,norm=True):
        sig=f/2.3548/np.array(z); v[...]=0; v[br]=b
        q=ndimage.gaussian_filter(v,sig)[br]
        return q/ndimage.gaussian_filter(w,sig)[br] if norm else q
    for f in (3,5,6,8,10): r(sm(np.clip(ch,-20,20),f),f'smooth change {f}')
    a,b=sm(med['calc'],6),sm(med['control'],6); r(100*(a-b)/b,'smooth signal 6')
    for c in V:
        for d in V:
            if c!=d and (c,d)!=('calc','control'): r(sm(np.nan_to_num(np.clip(100*(med[c]-med[d])/med[d],-20,20)),6),f'{c}-{d} s6')
    # sharpness of implied map: neighbour autocorrelation
    for nm,b in [('imp',np.clip(x,-8,8)),('dep',np.clip(ch,-8,8))]:
        v[...]=0; v[br]=b
        for ax in range(3):
            A=np.roll(v,1,ax); k=br&np.roll(br,1,ax); print('  ',nm,'acf axis',ax,round(np.corrcoef(v[k],A[k])[0,1],3))
    print(z,br.shape,time.time()-t0)
E
PY=executed/epp-2025/.venv/bin/python; cd $TMPDIR/w; time $PY p1.py p044 p019 p033
```

```
p044 dep r 0.137 sd 1.188 slope 0.046  imp sd 0.399
p044 mean r 0.148 sd 1.095 slope 0.054  imp sd 0.400
p044 smooth change 3 r 0.153 sd 1.019 slope 0.060  imp sd 0.402
p044 smooth change 5 r 0.208 sd 0.730 slope 0.115  imp sd 0.404
p044 smooth change 6 r 0.238 sd 0.628 slope 0.153  imp sd 0.405
p044 smooth change 8 r 0.296 sd 0.496 slope 0.242  imp sd 0.405
p044 smooth change 10 r 0.350 sd 0.413 slope 0.343  imp sd 0.405
p044 smooth signal 6 r 0.320 sd 0.519 slope 0.250  imp sd 0.405
p044 rest-control s6 r -0.032 sd 0.988 slope -0.013  imp sd 0.404
p044 rest-calc s6 r -0.196 sd 0.949 slope -0.083  imp sd 0.405
p044 rest-mem s6 r -0.112 sd 0.806 slope -0.056  imp sd 0.404
p044 control-rest s6 r 0.022 sd 1.012 slope 0.009  imp sd 0.404
p044 control-calc s6 r -0.247 sd 0.622 slope -0.160  imp sd 0.405
p044 control-mem s6 r -0.088 sd 0.690 slope -0.052  imp sd 0.405
p044 calc-rest s6 r 0.185 sd 0.977 slope 0.076  imp sd 0.404
p044 calc-mem s6 r 0.133 sd 0.677 slope 0.079  imp sd 0.405
p044 mem-rest s6 r 0.104 sd 0.813 slope 0.051  imp sd 0.404
p044 mem-control s6 r 0.086 sd 0.673 slope 0.052  imp sd 0.405
p044 mem-calc s6 r -0.134 sd 0.664 slope -0.082  imp sd 0.405
   imp acf axis 0 0.876
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p2.py <<'E'
import sys; sys.path.insert(0,'entries/epp-2025')
from p1b import ld
import epp,time
import numpy as np
from scipy import ndimage
s=sys.argv[1]; t0=time.time()
br,r0,r1,Y,z=ld(s); V=epp.vols(s)
x=np.nan_to_num((r0-r1)*100*epp.TE)[br]
z1=epp.nii(f"derivatives/sub-{s}/func/sub-{s}_1stlevel_calccontrol_space-T2.nii.gz")[0][br]
def r(b,nm):
    k=(np.abs(b)<8)&(np.abs(x)<8)&(x!=0)&np.isfinite(b)
    print(s,nm,'r %.3f sd %.3f slope %.3f'%(np.corrcoef(b[k],x[k])[0,1],b[k].std(),np.polyfit(b[k],x[k],1)[0]),flush=True)
def chg(Y): 
    a,b=np.median(Y[V['calc']],0),np.median(Y[V['control']],0); return 100*(a-b)/np.where(b>0,b,np.nan)
d0=chg(Y); k=z1>0
k=k&(np.abs(x)<8)&(np.abs(d0)<8)
print(s,'stored z>0: r with implied %.3f, with deposited %.3f'%(np.corrcoef(z1[k],x[k])[0,1],np.corrcoef(z1[k],d0[k])[0,1]))
sig=6/2.3548/np.array(z)
S=np.empty_like(Y); v=np.zeros(br.shape,np.float32)
for t in range(len(Y)):
    v[br]=Y[t]; S[t]=ndimage.gaussian_filter(v,sig,truncate=3)[br]
r(d0,'dep'); dS=chg(S); r(dS,'S6')
P,fd=epp.motion(f"sub-{s}/func/sub-{s}_task-all_bold.nii.gz")
n=len(Y); X,names,N=epp.design(epp.events(s),n)
dv=np.r_[0,np.sqrt(np.mean(np.diff(Y,axis=0)**2,1))]
C=np.column_stack([P,fd,dv]); C=(C-C.mean(0))/C.std(0)
def clean(D,conf,task=None):
    A=np.column_stack([conf,np.ones(n)]) if task is None else np.column_stack([conf,np.ones(n),task])
    b=np.linalg.pinv(A)@D; m=conf.shape[1]
    return D-(conf-conf.mean(0))@b[:m]
cos=N[:,:-1]
for nm,D in (('raw',Y),('S6',S)):
    r(chg(clean(D,cos)),nm+' highpass'); r(chg(clean(D,np.column_stack([C,cos]))),nm+' hp+motion')
    r(chg(clean(D,np.column_stack([C,cos]),X)),nm+' hp+motion, task kept')
    r(chg(clean(D,C)),nm+' motion')
    gs=D.mean(1,keepdims=True); gs=(gs-gs.mean())/gs.std()
    r(chg(D/D.mean(1,keepdims=True)*D.mean()),nm+' global scaled'); r(chg(clean(D,np.column_stack([C,cos,gs]))),nm+' hp+mot+gs')
print(s,time.time()-t0)
E
cd $TMPDIR/w && sed -n '1,/return br/p' p1.py > p1b.py && for s in p044 p019 p034 p061; do OPENBLAS_NUM_THREADS=1 timeout 170 $PY p2.py $s > o_$s.txt 2>&1 & done; wait; cat o_*.txt
```

```
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
export PY=executed/epp-2025/.venv/bin/python; cd $TMPDIR/w && for s in p044 p019 p034 p061; do OPENBLAS_NUM_THREADS=1 timeout 170 $PY p2.py $s > o_$s.txt 2>&1 & done; wait; cat o_*.txt
```

```
p019 stored z>0: r with implied 0.541, with deposited 0.165
p019 dep r 0.271 sd 0.926 slope 0.091
p019 S6 r 0.442 sd 0.517 slope 0.266
p019 raw highpass r 0.282 sd 0.600 slope 0.146
p019 raw hp+motion r 0.285 sd 0.542 slope 0.163
p019 raw hp+motion, task kept r 0.298 sd 0.718 slope 0.129
p019 raw motion r 0.274 sd 0.685 slope 0.124
p019 raw global scaled r 0.270 sd 0.918 slope 0.091
p019 raw hp+mot+gs r 0.284 sd 0.540 slope 0.163
p019 S6 highpass r 0.488 sd 0.293 slope 0.518
p019 S6 hp+motion r 0.490 sd 0.266 slope 0.574
p019 S6 hp+motion, task kept r 0.505 sd 0.371 slope 0.424
p019 S6 motion r 0.477 sd 0.345 slope 0.430
p019 S6 global scaled r 0.442 sd 0.506 slope 0.272
p019 S6 hp+mot+gs r 0.497 sd 0.255 slope 0.608
p019 19.52073907852173
p034 stored z>0: r with implied 0.544, with deposited 0.280
p034 dep r 0.471 sd 1.119 slope 0.247
p034 S6 r 0.741 sd 0.661 slope 0.689
p034 raw highpass r 0.395 sd 0.842 slope 0.285
[... 45 more lines not kept]
```

**Agent**

The stored semi maps track the stored first-level maps, and smoothing explains much of the gap. Next I'll test the GLM effect, spatial shifts and the four flagged subjects.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p3.py <<'E'
import sys; sys.path.insert(0,'entries/epp-2025')
from p1b import ld
import epp,time
import numpy as np
from scipy import ndimage
s=sys.argv[1]; t0=time.time()
br,r0,r1,Y,z=ld(s); V=epp.vols(s)
X3=np.nan_to_num((r0-r1)*100*epp.TE); x=X3[br]
z1=epp.nii(f"derivatives/sub-{s}/func/sub-{s}_1stlevel_calccontrol_space-T2.nii.gz")[0][br]
def cc(b,x=x):
    k=(np.abs(b)<8)&(np.abs(x)<8)&(x!=0)&np.isfinite(b); return np.corrcoef(b[k],x[k])[0,1]
def chg(Y): 
    a,b=np.median(Y[V['calc']],0),np.median(Y[V['control']],0); return 100*(a-b)/np.where(b>0,b,np.nan)
d0=chg(Y)
sig=6/2.3548/np.array(z); S=np.empty_like(Y); v=np.zeros(br.shape,np.float32)
for t in range(len(Y)):
    v[br]=Y[t]; S[t]=ndimage.gaussian_filter(v,sig,truncate=3)[br]
dS=chg(S)
X,names,N=epp.design(epp.events(s),len(Y)); XX=np.column_stack([X,N]); b=np.linalg.pinv(XX)@S
beta=100*b[names.index('calc')]/np.median(S,0)
k=(z1>0)&(np.abs(x)<8)&(np.abs(dS)<8)
print(s,'dep %.3f S6 %.3f beta %.3f | stored z>0 with implied %.3f, with S6 change %.3f, with beta %.3f'%(cc(d0),cc(dS),cc(beta),np.corrcoef(z1[k],x[k])[0,1],np.corrcoef(z1[k],dS[k])[0,1],np.corrcoef(z1[k],beta[k])[0,1]))
D=np.zeros(br.shape,np.float32); D[br]=np.clip(np.nan_to_num(dS),-8,8); best=[]
for dx in range(-3,4):
  for dy in range(-3,4):
    for dz in range(-2,3):
        best.append((cc(np.roll(D,(dx,dy,dz),(0,1,2))[br]),dx,dy,dz))
best.sort(reverse=True); print(s,'best shifts',[(round(float(a),3),*q) for a,*q in best[:3]])
for ax in range(3): print(s,'flip',ax,round(cc(np.flip(D,ax)[br]),3),end=' ')
print(time.time()-t0)
E
cd $TMPDIR/w; for g in "p044 p019 p033 p030" "p048 p064 p061 p034"; do for s in $g; do OPENBLAS_NUM_THREADS=1 timeout 100 $PY p3.py $s > q_$s.txt 2>&1 & done; wait; done; cat q_*.txt
```

```
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
timeout: failed to execute process: No such file or directory (os error 2)
Shell cwd was reset to
```

**Agent calls Bash**

```bash
PY=executed/epp-2025/.venv/bin/python; ln -sf $PY $TMPDIR/w/py 2>/dev/null; cd $TMPDIR/w; for g in "p044 p019 p033 p030" "p048 p064 p061 p034"; do for s in $g; do OPENBLAS_NUM_THREADS=1 timeout 100 $PY p3.py $s > q_$s.txt 2>&1 & done; wait; done; cat q_*.txt
```

```
p019 dep 0.271 S6 0.442 beta 0.500 | stored z>0 with implied 0.536, with S6 change 0.230, with beta 0.300
p019 best shifts [(0.469, 0, 1, -1), (0.457, 0, 0, -1), (0.456, 0, 1, -2)]
p019 flip 0 0.307 p019 flip 1 0.102 p019 flip 2 0.099 11.0361328125
p030 dep 0.107 S6 0.216 beta 0.250 | stored z>0 with implied 0.552, with S6 change 0.040, with beta 0.094
p030 best shifts [(0.328, 1, 0, -2), (0.323, 0, 0, -2), (0.317, 2, 0, -2)]
p030 flip 0 0.113 p030 flip 1 0.031 p030 flip 2 -0.002 12.295300483703613
p033 dep 0.011 S6 0.018 beta 0.014 | stored z>0 with implied 0.400, with S6 change -0.005, with beta -0.015
p033 best shifts [(0.059, -2, 3, -2), (0.057, -1, 3, -2), (0.055, -2, 2, -2)]
p033 flip 0 0.011 p033 flip 1 -0.01 p033 flip 2 0.007 12.5719313621521
p034 dep 0.471 S6 0.741 beta 0.711 | stored z>0 with implied 0.522, with S6 change 0.433, with beta 0.465
p034 best shifts [(0.741, 0, 0, 0), (0.722, 0, -1, 0), (0.699, 1, 0, 0)]
p034 flip 0 0.45 p034 flip 1 0.001 p034 flip 2 0.077 12.095789194107056
p044 dep 0.137 S6 0.308 beta 0.301 | stored z>0 with implied 0.558, with S6 change 0.142, with beta 0.157
p044 best shifts [(0.534, 0, 1, -2), (0.524, 0, 0, -2), (0.524, 1, 1, -2)]
p044 flip 0 0.183 p044 flip 1 0.024 p044 flip 2 0.011 12.699309349060059
p048 dep 0.039 S6 0.084 beta 0.092 | stored z>0 with implied 0.596, with S6 change 0.037, with beta 0.078
p048 best shifts [(0.186, -1, -1, -2), (0.184, 0, -2, -2), (0.184, -1, -2, -2)]
p048 flip 0 0.054 p048 flip 1 0.015 p048 flip 2 0.013 11.062227964401245
p061 dep 0.452 S6 0.728 beta 0.703 | stored z>0 with implied 0.698, with S6 change 0.399, with beta 0.426
p061 best shifts [(0.728, 0, 0, 0), (0.709, 0, -1, 0), (0.695, 0, 1, 0)]
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/p4.py <<'E'
import sys; sys.path.insert(0,'entries/epp-2025')
import epp,time,io,pickle
import numpy as np
from scipy import ndimage
from multiprocessing import get_context
G=None
def one(s):
    import os; f=f"m_{s}.npz"
    if os.path.exists(f): return s,0
    t0=time.time()
    br=epp.nii(f"derivatives/sub-{s}/anat/sub-{s}_BrMsk_CSF.nii")[0]>0.5
    r0,aff,zoom=epp.nii(epp.qmri(s,"task-control_space-T2_R2prime"))
    r1=epp.nii(epp.qmri(s,"task-calc_space-T2_desc-semi-quant_R2prime"))[0]
    z=epp.nii(f"derivatives/sub-{s}/func/sub-{s}_1stlevel_calccontrol_space-T2.nii.gz")[0]
    V=epp.vols(s); keep=sorted(set(V['calc'])|set(V['control'])); Y={}
    g=epp.stream4d(f"derivatives/sub-{s}/func/sub-{s}_task-all_space-T2_desc-preproc_bold.nii.gz"); next(g)
    for t,a in g:
        for k in range(a.shape[3]):
            if t+k in keep: Y[t+k]=np.nan_to_num(a[...,k])
    med=[np.median(np.stack([Y[i] for i in V[c]]),0) for c in('calc','control')]
    sig=6/2.3548/zoom
    a,b=[ndimage.gaussian_filter(x*br,sig) for x in med]
    dS=np.where(br&(b>0),100*(a-b)/np.maximum(b,1),0)
    mat=epp.fit_mat(s,epp.nii(epp.qmri(s,"space-T2_T2map")))[0] if s=='p029' else None
    W=epp.Warp(s,G,aff,zoom,br.shape,mat)
    imp=np.clip(np.nan_to_num((r0-r1)*100*epp.TE)*br,-8,8)
    np.savez(f,imp=W(imp),z=W(np.maximum(z,0)),dS=W(np.clip(dS,-8,8)),ctl=W(med[1]*br),t2=W(epp.nii(epp.qmri(s,"space-T2_T2map"))[0]))
    return s,time.time()-t0
if __name__=='__main__':
    G=epp.Grid(); S=[s for s in epp.P40 if s!='p067'][int(sys.argv[1]):int(sys.argv[2])]; t=time.time()
    with get_context('fork').Pool(4,maxtasksperchild=1) as p: print(list(p.imap_unordered(one,S,chunksize=1)))
    print(time.time()-t)
E
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; timeout 200 executed/epp-2025/.venv/bin/python p4.py 0 20
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; PY=executed/epp-2025/.venv/bin/python; timeout 200 $PY p4.py 20 39; cat > p5.py <<'E'
import numpy as np,glob
S=sorted(f[2:-4] for f in glob.glob('m_*.npz')); D={s:dict(np.load(f'm_{s}.npz')) for s in S}
from scipy import ndimage
M={k:np.stack([D[s][k] for s in S]) for k in('imp','z','dS','ctl','t2')}
def X(a,b,cen=True):
    a=a-a.mean(0)*cen; b=b-b.mean(0)*cen          # remove what all subjects share
    a=(a-a.mean(1,keepdims=True))/a.std(1,keepdims=True); b=(b-b.mean(1,keepdims=True))/b.std(1,keepdims=True)
    return a@b.T/a.shape[1]
A=X(M['imp'],M['dS']);B=X(M['z'],M['dS']);C=X(M['imp'],M['z'])
print('diag medians imp-dS %.2f z-dS %.2f imp-z %.2f'%tuple(np.median(np.diag(q)) for q in(A,B,C)))
def rk(Q,i): o=np.argsort(-Q[i]); return [(S[j],round(float(Q[i,j]),2)) for j in o[:2]]
for i,s in enumerate(S):
    print(s,'imp-dS %.2f z-dS %.2f imp-z %.2f'%(A[i,i],B[i,i],C[i,i]),'| imp best BOLD',rk(A,i),'| z best BOLD',rk(B,i),'| imp best z',rk(C,i)[:1])
E
$PY p5.py
```

```
[('p021', 11.604236841201782), ('p020', 11.797738313674927), ('p019', 11.914665937423706), ('p023', 12.033890962600708), ('p026', 10.028619289398193), ('p027', 10.338812828063965), ('p028', 11.499937295913696), ('p029', 11.52248215675354), ('p030', 8.440832614898682), ('p031', 9.199580430984497), ('p032', 9.617645740509033), ('p033', 10.356191635131836), ('p034', 10.199709177017212), ('p035', 9.796176433563232), ('p037', 8.40220046043396), ('p036', 10.055617094039917), ('p038', 9.692296266555786), ('p040', 9.068014860153198), ('p039', 10.321497917175293), ('p043', 9.922031879425049)]
53.38669943809509
Shell cwd was reset to
```

```
[('p048', 12.254130840301514), ('p047', 12.40456771850586), ('p044', 12.773865699768066), ('p046', 13.733895778656006), ('p049', 10.683495044708252), ('p051', 10.823227405548096), ('p052', 9.92300033569336), ('p050', 11.828259944915771), ('p058', 6.467300891876221), ('p059', 6.971397876739502), ('p054', 9.873351573944092), ('p055', 9.755653619766235), ('p060', 6.680138111114502), ('p061', 6.657151699066162), ('p063', 5.9438676834106445), ('p064', 6.5532121658325195), ('p065', 6.361115217208862), ('p066', 5.952700853347778), ('p068', 6.268731117248535)]
45.27281045913696
diag medians imp-dS 0.54 z-dS 0.30 imp-z 0.49
p019 imp-dS 0.52 z-dS 0.31 imp-z 0.49 | imp best BOLD [('p019', 0.52), ('p021', 0.29)] | z best BOLD [('p021', 0.32), ('p019', 0.31)] | imp best z [('p019', 0.49)]
p020 imp-dS 0.63 z-dS 0.22 imp-z 0.20 | imp best BOLD [('p020', 0.63), ('p044', 0.14)] | z best BOLD [('p021', 0.33), ('p064', 0.25)] | imp best z [('p020', 0.2)]
p021 imp-dS 0.77 z-dS 0.52 imp-z 0.59 | imp best BOLD [('p021', 0.77), ('p064', 0.21)] | z best BOLD [('p021', 0.52), ('p051', 0.24)] | imp best z [('p021', 0.59)]
p023 imp-dS 0.52 z-dS 0.48 imp-z 0.74 | imp best BOLD [('p023', 0.52), ('p046', 0.16)] | z best BOLD [('p023', 0.48), ('p034', 0.2)] | imp best z [('p023', 0.74)]
p026 imp-dS 0.62 z-dS 0.23 imp-z 0.40 | imp best BOLD [('p026', 0.62), ('p031', 0.13)] | z best BOLD [('p026', 0.23), ('p068', 0.09)] | imp best z [('p026', 0.4)]
p027 imp-dS 0.66 z-dS 0.34 imp-z 0.42 | imp best BOLD [('p027', 0.66), ('p049', 0.13)] | z best BOLD [('p027', 0.34), ('p054', 0.06)] | imp best z [('p027', 0.42)]
p028 imp-dS 0.67 z-dS 0.33 imp-z 0.48 | imp best BOLD [('p028', 0.67), ('p037', 0.12)] | z best BOLD [('p028', 0.33), ('p023', 0.16)] | imp best z [('p028', 0.48)]
p029 imp-dS 0.71 z-dS 0.24 imp-z 0.21 | imp best BOLD [('p029', 0.71), ('p063', 0.09)] | z best BOLD [('p029', 0.24), ('p052', 0.08)] | imp best z [('p029', 0.21)]
p030 imp-dS 0.37 z-dS 0.29 imp-z 0.56 | imp best BOLD [('p030', 0.37
[... 31 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of reproduction attempt `epp-2025-01` (entry `entries/epp-2025`), doing the **round-2 revision** (`author-revise-2`) in ` (branch `attempt/epp-2025`). An independent verifier's round-2 report is `transcripts/epp-2025/verifier-2-report.md`. Follow docs/protocol.md step 6 ("Hand over for verification"). User's instructions (near-verbatim essentials):

- For each point in the report: fix what it found, or say why not. Add any output or plot it asked for, and **look at each plot you add or change**. Where it disagrees with an outcome, either change and say why, or keep and record the disagreement. **In round 2, no outcome may change**: if one should, keep the verified outcome and write the change under `proposed` on that outcome (new `outcome`, `blocked_by` if blocked, a `reason`), with the analysis behind it shown in the notebook. A third round reviews proposed changes.
- Re-run with `python tools/entry.py all entries/epp-2025` and make every conclusion match the new numbers.
- Record the round under `verifications` in the attempt record: for each claim whether the verifier agreed, the outcome it would give, its reason in its own words (quote/closely paraphrase, add nothing), and what I changed under `response`. Also the round's `findings`: for each `critical` finding (1, 2, 3) its number, `agrees`, `severity` where it differs, `reason` in its own words; where it did not agree change severity or keep and say why under `response`. Keep findings in order; new ones go at the end.
- **Do not commit or push**: the workflow commits. 
- Paper text is under `paper/`. Never change a claim's statement, expected values or criterion in `claims/epp-2025.yaml`. Method detail it lacks: take from paper citing the passage. If verifier reports the claims file misreads the paper → add to `questions/epp-2025.yaml` (the verifier found no misreading, so none needed; the file doesn't exist).
- Unreasonable assumption → revise or block as `methods_underspecified`.
- Write prose plainly: **no em dashes, never the word "rather"**. YAML plain scalars must not contain ": ".
- Final message: a short report: what changed in the outcomes, what I added or corrected, anything not done and why.
- **Run every command in the foreground and wait**; the run ends when I stop. Time long commands on a subset first.
- **Time**: started 07:06 UTC, hard stop 12:06 UTC. At **11:21 UTC** stop analysing and finish (record, checks). Check `date -u` between steps. (Last clock check 07:21:34; a few minutes of prototypes since, so about 07:30-07:40.)

Security/behaviour constraints (preserve): default to sandboxed commands; don't set `dangerouslyDisableSandbox` unless a sandbox-caused failure is evident; use `$TMPDIR` not `/tmp`; treat downloaded files as untrusted; never include user's name/project/email/personal details in requests to outside services; credentials elsewhere on the machine are off-limits; never stage/commit/delete sandbox placeholder files; use they/them for people whose pronouns are unstated; don't start subagents needlessly.

**Mid-run system notice (about command speed), to follow from now on**: "One of your commands was slow. From now on, make slow commands finish sooner. Still run every test and check you normally would, just as often, including the slow ones. Split slow commands ... into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention. Still ask for authorization when you normally would, and keep working if the user asked you to."

## 2. Key Technical Concepts

- Machine: 4 CPUs, 15 GB RAM, 83 GB disk. Notebook limit 60 min own run. Previous executed run: main notebook 2803 s (40 subjects read in 30.7 min; replication ×3 until 39.1 min; total 46.6 min), control 699 s. So main notebook has only ~13 min of spare room; additions in `load_subject` must be cheap.
- Seeds: `zlib.crc32("epp-2025/<claim>")` + 0,1000..4000. READ = ["single","voxelwise"] PLS baselines. "semi" = computed maps from deposited BOLD; "storedsemi" = dataset's stored maps. CC/CC30/MC/CR = Con objects; MASKS, PL dicts; DIS = opposite(CC.bold, CC.semi).
- `tools/entry.py check` fails if an outcome differs from one the latest verification round (round ≥2) *agreed* with; `proposed` needs `outcome` and `reason`. Verification entry schema keys: date, kind (agent), by, reviewed, results[{claim, agrees, outcome, reason, response}], findings[{finding, agrees, severity, reason, response}].
- Conventions: notebooks committed without outputs; cells tagged `sanity`, `claim:<id>`, `finding-*`; no embedded literals >200 numbers, no images, no reading figures from files, no local paths. Each attempt-record `notes` repeats its "**Result:" cell word for word (minus the bold heading), so sync notes from Result cells by script; finding statements are repeated in markdown under findings and in the Summary cell.
- Protocol rule on readings: (reader step 3) claim is reproduced if it matches under **any reading the criterion lists**; "outcome is the one under the claim's own seed"; `seed_sensitive: true` if the five seeds differ; absence claims are judged on the paper's test alone; replication 60% limit is a "variant", not a reading.

## 3. Files and Code Sections

- `transcripts/epp-2025/verifier-2-report.md` (read in full; points listed in section 7).
- `entries/epp-2025/epp.py` (1427 lines, read in full; NOT yet changed). Key: `load_subject` (T2-space maps `T`, BOLD change `B`, `M` dict of MNI group-mask maps, `out["implied"][c]=implied_bold(...)`), `implied_bold`, `semi`, `motion`, `raw_in_t2`, `regions`, `fuse`, `perm_median(a,b,rng,n=2000)` (returns d, p; no null returned), `load_all`, `load_replications`, `RAW_BOLD`.
- `entries/epp-2025/reproduce_epp_2025.ipynb` (5513 lines; cells numbered 0..236, ids c000..c228; NOT yet changed), `reproduce_epp_2025_control_study.ipynb`, `README.md`, `entry.yaml` (runtime_minutes 42 and 11; update if needed).
- `attempts/epp-2025-01.yaml` (2126 lines: outcomes from line 38, findings from 1467, verifications from 1619 with one round of 63 results; NOT yet changed). Round 1 disagreements: fig2d-auditory-clusters-opposed, fig4a-voxel-classes, fig4b-voxel-class-location.
- Text dumps of executed notebooks: `$TMPDIR/main.txt` (6886 lines), `$TMPDIR/ctl.txt`, made by `$TMPDIR/dump.py <nb>` (TMPDIR = /tmp/claude-1001).
- Prototype scripts in `$TMPDIR/w/`: p1.py, p1b.py (ld function), p2.py, p3.py; outputs o_*.txt, q_*.txt. Python env: `executed/epp-2025/.venv/bin/python` (network to OpenNeuro works in the sandbox; listing 38692 files).

Nothing in the repository has been modified so far; I only created scratch files under $TMPDIR.

## 4. Errors and fixes

- `ls`/`cat questions/epp-2025.yaml`: no such file (fine, no question needed).
- `timeout: failed to execute process` twice: PY variable not persisting between Bash calls → set `PY=/home/runner/.../.venv/bin/python` inside each command.
- Slow-command notice (see section 1): run per-subject prototypes in parallel (4 at a time, `OPENBLAS_NUM_THREADS=1`), keep under about a minute.

## 5. Problem Solving (results so far)

**Checks run and results (prototypes, source of the stored semi maps; implied CALC change = (R2'ctrl − stored semi R2'calc)·TE·100 vs deposited T2-space BOLD change):**
- Implied map is much smoother than deposited (neighbour autocorrelation p044 0.88/0.89/0.71 vs 0.53/0.56/0.12).
- r (deposited → deposited series smoothed 6 mm FWHM before the percent change): p019 0.271→0.442; p034 0.471→0.741; p061 0.452→0.728; p044 0.137→0.308; p030 0.107→0.216; p048 0.039→0.084; p033 0.011→0.018; p064 −0.017→−0.040. Slopes near 0.7 in p034/p061.
- High-pass, motion regression, global scaling, the GLM effect (beta: 0.50, 0.71, 0.70, 0.30, 0.25, 0.09, 0.01, −0.05), other condition pairs, or mean instead of median do not explain the rest. Smoothing alone is not the full answer.
- Shifts of the smoothed change: p034 and p061 best at zero shift; p044 improves to 0.534 at (0,1,−2) voxels, p030 to 0.328 at (1,0,−2), p019 to 0.469 at (0,1,−1), p048 0.186 at (−1,−1,−2), p033 0.06, p064 none. So in some subjects the source BOLD appears registered differently (about 2 slices off). Flips do not help.
- **Stored first-level z maps (z>0) correlate with the implied change much better than with the deposited (or smoothed) change in all 8 subjects**: implied 0.536, 0.552, 0.400, 0.522, 0.558, 0.596, 0.698, 0.425 (p019,p030,p033,p034,p044,p048,p061,p064) vs S6 change 0.230, 0.040, −0.005, 0.433, 0.142, 0.037, 0.399, 0.034. So stored semi maps and stored first-level maps share one BOLD source that is not the deposited series, and the four flagged subjects (p030, p033, p048, p064) are flagged in both for that reason (answers verifier's remaining point 3). For p033/p064 a swap with another subject could still be tested in MNI space.

**Design decisions made:**
- *One rule for readings*: "a claim is reproduced when it passes under any reading its criterion lists (the protocol's rule), at the claim's own seed", which the verified outcomes already follow (QSM, fig4b location, baseline regressions, etc.). Apply uniformly and show in the notebook a table of each affected claim under this rule and under the alternative (one best-supported reading). Consequences to put under `proposed` (outcomes themselves stay): 
  - fig2d-auditory-clusters-opposed → reproduced (voxelwise baseline passes at all five seeds: 5.57–13.71 and 2.66–8.87 at claim's seed; so no longer seed-dependent under the any-reading rule).
  - fig2d-cmro2-in-clusters → reproduced, seed-sensitive (voxelwise, code sizes, fused: 5 of 11 = 45% and 0 of 8 falls at claim's seed; seeds 2–4 have 1 fall).
  - fig4b-mixed-voxels-cmro2-rises: criterion says medians "over 30 subjects"; the existing "40" reading uses 40-subject mask AND values (ratio 0.915 one direction). Must run **mask of 40 subjects with CALC values of the 30** (CC30 values) in one direction (and both directions); propose reproduced only if within 10%; otherwise partial stands because no listed reading passes.
- *Computed classes with stored changes* (Fig. 5d correlations and task regressions, also CBV one): run as a variant, show numbers vs paper, keep outcomes (the criterion defines semi by eq. 4, one source throughout), update finding 27's question and assumption text.

## 6. All user messages

1. The full task instruction (summarised in section 1): author of `epp-2025-01`, respond to the verifier's round-2 report, follow docs/protocol.md step 6, revise, re-run, record the round, no commit/push, time limits (07:06 start, 11:21 stop analysing, 12:06 cut-off), final message a short report.
(Other user-role text was system reminders: gitStatus; commit attribution lines, only relevant if committing; reminders on task tools and keeping the user updated; and the slow-command notice quoted in section 1.)

## 7. Pending Tasks (from the verifier report)

**A. Helper (`epp.py`)**: add to `load_subject` cheap diagnostics: implied change vs 6 mm-smoothed deposited change, r of stored first-level z (z>0) with implied and with deposited change, optionally implied change warped to MNI (`M["implied",c]`) for a cross-subject matrix; `perm_median` option to return the null for a plot. Consider one full load with the modified helper pickled to $TMPDIR for developing cells, then a single final `entry.py all`.

**B. Analyses/outputs to add**
1. Smoothing/other-source test of stored semi maps + connect with the four twice-flagged subjects ([20],[23] text, finding 26 and finding 5 text).
2. Computed classes with stored changes for Fig. 5d and task regressions.
3. One-rule table (section 5) and mask-40/values-30 reading for fig4b.
4. sub-p067: effect of its BOLD change (from stored semi R2') on 40-subject results: repeat fig3c shares without p067 and with its raw-BOLD change.
5. [11]/finding 2: test CMRO2 of r074 CTRL and r073 CALC (e.g. [23] already shows semi map of r074 follows from CTRL CMRO2; compare CALC- vs CTRL-implied OEF within r073 and against r074); mention OEF files of r076–r079 also disagree with implied OEF (r = 0.13 to 0.76).
6. [14]/finding 3: show corrected desc-CBV CALC CMRO2 equals CBF/0.75 × OEF(desc-CBV) × CaO2 and differs from CTRL; reword "which is right".
7. [234] print QSM with stored maps under the voxelwise baseline too (round-1 range P = 0.22 to 0.78).

**C. Sentences to correct** (notebook Result cells + record notes): 
1. [111] figs3e: unrestricted largest group-mask difference is 3.17%; 3.44% only in the r≥0.4 set. 
2. [116] and the round-1 response on fig3c-discordant-shares-calc: low-signal kept + voxelwise gives 27.41 and 72.82%, both outside (27.9–34.1, 59.4–72.6); say so. 
3. [236] "preprocessed BOLD of sub-p067". 
4. [236] baseline models: concordant single baseline passes only without limits. 
5. [236] "come out as printed" too broad (CALC-negative BOLD −0.415% in main order; OEF and T2* change significantly). 
6. [235] Fig. 5d correlations with stored maps are within tolerance but under different filters (CBF: none or MEM only; OEF: both tasks with 40 subjects); no printed reading passes both. 
7. [200] only CBV (0.72) is outside without limits, OEF 286 is inside; name the value outside with stored maps. 
8. [212] stored-maps outcome statement needs voxelwise number; README "every affected number under both" not exact. 
9. README: with stored maps the negative share of Fig. 3 stays in and in Fig. 4a the concordant share is too high. 
10. [12]/finding 2 as in B5. 
11. [15]/finding 3 as in B6. 
Also: [197] note that at the claim's seed no single reading passes both the concordant and the discordant model; fig2d-cmro2 note: say voxelwise at claim's seed meets "reproduced"; fig4b-cmro2 note: the reason is the voxel counts; the Fig. 5d claims' assumption deviations must say the evidence for Fig. 5d points to the stored maps.

**D. Plots** (view each after the run): 
- no plot: [130] abstract-forty-percent (also suppress stray "True" by assigning the `compare` result), [17] truncated files, [29] identical pCASL images of sub-p031. 
- misleading: [98] mark legend's −10.5/+29.5; [169] label directions/show one-direction; [211] show voxelwise and distinguish the medians (e.g. permutation null vs observed); [234] no grey bars for CALC-REST, add Fig. 5d panel; [26] separate "does not apply" colour for MEM in p058–p068; [43] explain subject-medians vs voxel-median (+0.49%). 
- deciding result missing: [61] negative-area comparison with CTRL; [73] fused regions; [82] CBF change in the GLM negative mask; [88],[115],[133],[152],[218],[221],[224] add paper value/tolerance; [192] limited voxel set. 
- hard to read: [49],[52],[61],[64],[67],[70] (`plot_native`: separate panel/axis for OEF and T2*); [79] zoom/choose slices; [107] legend covers right VIS bar.

**E. Record**: update notes/measured/deviations/findings (2, 3, 5, 26, 27; any new finding at the end), add `proposed`, add round-2 `verifications` entry (63 results; verifier agrees with 62, disagrees on fig2d-auditory-clusters-opposed → reproduced; quote section 1–3, 5 reasons relevant per claim) and round `findings`: #1 agrees ("Critical is right, though values four to eight times too high are a clue"), #2 agrees with qualification ("Critical for sub-r073 CALC (plausible values, wrong subject). The sub-r074 CTRL file alone would be minor…"; not shown that CMRO2 is unaffected), #3 agrees ("Critical is right; it affects one subject and one uncorrected map"; not shown that the corrected map is right). Update README and Summary consistently.

**F.** Run `python tools/entry.py all entries/epp-2025` (foreground, about 60 min; start it by roughly 10:00 at the latest), view changed plots, sync the numbers, run `python tools/entry.py check entries/epp-2025`, and give the final short report.

## 8. Current Work

Just finished prototype p3.py on 8 subjects (results in section 5), establishing that the stored semi maps share a BOLD source with the stored first-level maps, smoother than the deposited series and in some subjects shifted. No repository files edited yet.

## 9. Optional Next Step

Check `date -u`, then edit `epp.py` (diagnostics from 7A), test it on one or two subjects, run a full load once pickled to $TMPDIR for developing the cells, and revise the notebook cells, per the user's request: "For each point in the report: fix what it found, or say why not. Add any output or plot it asked for, and look at each plot you add or change." My last stated step was "Next I'll test the GLM effect, spatial shifts and the four flagged subjects", which is now done.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; git status --short | head; nproc; free -g | head -2; grep -n "^def \|^class \|^[A-Z_0-9]* *=" entries/epp-2025/epp.py
```

```
Sat Jan  2 07:27:58 UTC 2027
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
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
45:API = "https://openneuro.org/crn/graphql"
48:P40 = [f"p{i:03d}" for i in _numbers]
50:REPL = ["r%03d" % i for i in range(70, 80)]
51:CTRLSTUDY = ["dp%03d" % i for i in range(7, 25)]
52:MASK = "derivatives/task-all_space-MNI152_res-2_SNR_YEO_group_mask.nii.gz"
53:NETS = ["VIS", "SMN", "DAN", "VAN", "FPN", "DMN"]
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls -la | head -60; grep -n "def load_subject" -A 260 entries/epp-2025/epp.py
```

```
total 47512
drwxr-xr-x 3 runner runner    4096 Jan  2 07:26 .
drwx------ 7 runner runner    4096 Jan  2 07:27 ..
drwxr-xr-x 2 runner runner    4096 Jan  2 07:23 __pycache__
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p019.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p020.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p021.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p023.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p026.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p027.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p028.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p029.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p030.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p031.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p032.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p033.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p034.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p035.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p036.npz
-rw-r--r-- 1 runner runner 1244504 Jan  2 07:25 m_p037.npz
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat $TMPDIR/w/p1b.py $TMPDIR/w/p3.py; sed -n 345,375p entries/epp-2025/epp.py; sed -n 482,500p entries/epp-2025/epp.py; sed -n 1265,1427p entries/epp-2025/epp.py
```

```
import sys; sys.path.insert(0,'entries/epp-2025')
import epp,time
import numpy as np
from scipy import ndimage
def ld(s):
    br=epp.nii(f"derivatives/sub-{s}/anat/sub-{s}_BrMsk_CSF.nii")[0]>0.5
    r0=epp.nii(epp.qmri(s,"task-control_space-T2_R2prime"))[0]
    r1=epp.nii(epp.qmri(s,"task-calc_space-T2_desc-semi-quant_R2prime"))[0]
    g=epp.stream4d(f"derivatives/sub-{s}/func/sub-{s}_task-all_space-T2_desc-preproc_bold.nii.gz")
    h,shape=next(g); Y=np.empty((shape[3],br.sum()),np.float32)
    for t,a in g:
        for k in range(a.shape[3]): Y[t+k]=a[...,k][br]
    return br,r0,r1,Y,h.get_zooms()[:3]
import sys; sys.path.insert(0,'entries/epp-2025')
from p1b import ld
import epp,time
import numpy as np
from scipy import ndimage
s=sys.argv[1]; t0=time.time()
br,r0,r1,Y,z=ld(s); V=epp.vols(s)
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/epp-2025/verifier-2-report.md
```

```
# Verifier report, round 2

Cell numbers are those of `reproduce_epp_2025.ipynb`; "control [n]" is the control-study notebook. `docs/protocol.md` was not among my materials, so I applied its rules as the brief quotes them. I re-ran nothing. The claims file has 63 claims. The attempt record gives 38 reproduced, 20 partially reproduced, 5 not reproduced and 0 blocked, and the README agrees on every claim.

## 1. Outcomes and assumptions

**I agree with 62 of the 63 outcomes and disagree with one.**

- **fig2d-auditory-clusters-opposed: I would still give reproduced, depending on the seed.**
  - The stated reason is that the claim's own seed decides. At that same seed, the voxelwise baseline has both clusters rising: 5.57 to 13.71 and 2.66 to 8.87 [79].
  - Nine of the ten runs pass.
  - fig5c-external-qsm is recorded from the voxelwise baseline because the single baseline misses (P = 0.073) [211]. The two claims should follow one rule.

**I agree with these, with a reservation:**

- **fig2d-cmro2-in-clusters (partial).** The voxelwise baseline at the claim's seed gives 5 of 11 rises and 0 of 8 falls [76], which meets "reproduced". The notes give these numbers but not that consequence. Only two of five voxelwise seeds do this, so partial is fair.
- **fig4b-voxel-class-location (partial) and fig4b-mixed-voxels-cmro2-rises (partial).**
  - The first takes the one-direction reading because it is the better one. The second declines it, although with 40 CALC subjects it gives a ratio of 0.915 [181], within 10%.
  - The reason given, that the text "pools both kinds of mixed voxels", does not exclude that reading. The match of the voxel counts to both directions does.
- **fig5-baseline-regression-concordant (reproduced).**
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/w/ed1.py <<'E'
p='entries/epp-2025/epp.py'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
R('''                    T["control", "R2prime"], nii(n[0])[0], B[c + "control"], br)
    if sub in P30:
''','''                    T["control", "R2prime"], nii(n[0])[0], B[c + "control"], br)
                if c == "calc":        # is it a smoothed BOLD, or the one of the stored z maps?
                    b_ = {q: ndimage.gaussian_filter(put(med[q], br), sig) for q in ("calc", "control")}
                    d6 = bold_changes(None, sub, b_)[0]["calccontrol"] * br
                    y_ = np.nan_to_num((T["control", "R2prime"] - nii(n[0])[0]) * 100 * TE) * br
                    z_ = nii(f"derivatives/sub-{sub}/func/sub-{sub}_1stlevel_calccontrol_space-T2.nii.gz")[0]
                    out["source"], src = source_of_semi(y_, B["calccontrol"], d6, z_, br)
    if sub in P30:
''')
R('''    for p in ["cbf", "R2prime", "oef", "cbv", "T2Smap"]:
        M["stored", p] = grid''','''    if "source" in out:                # the same maps in MNI space, to compare subjects with each other
        for q, a in src.items():
            M["source", q] = warp(a)
    for p in ["cbf", "R2prime", "oef", "cbv", "T2Smap"]:
        M["stored", p] = grid''')
R('''            M["rawmed", c] = warp(put(medr[c], br))
''','''            M["rawmed", c] = warp(put(medr[c], br))
        M["rawbold", "calccontrol"] = warp(Br["calccontrol"])
''')
R('''# ---------------------------------------------------------------- first-level GLM
''','''def source_of_semi(implied, bold, bold6, z, br):
    """Where does the BOLD change behind the stored CALC semi-quantitative R2' come from? Correlations
    over brain voxels of that implied change with the deposited change (`bold`) and with the change of
    the deposited series smoothed by 6 mm (`bold6`), and, where the stored first-level map has values
    (z > 0), of that z map with each of the three. Returns them and the maps, cut at 8%."""
    ok = br & (implied != 0) & (np.abs(implied) < 8)
    def r(a, b, k):
        k = k & np.isfinite(a) & np.isfinite(b) & (np.abs(b) < 8)
        return float(np.corrcoef(a[k], b[k])[0, 1])
    pos = ok & (z > 0)
    return ({"implied, deposited": r(implied, bold, ok), "implied, smoothed": r(implied, bold6, ok),
             "z, implied": r(z, implied, pos), "z, deposited": r(z, bold, pos),
             "z, smoothed": r(z, bold6, pos)},
            {"implied": np.clip(implied, -8, 8), "smoothed": np.clip(bold6, -8, 8), "z": np.maximum(z, 0)})


# ---------------------------------------------------------------- first-level GLM
''')
R('''def perm_median(a, b, rng, n=2000):
    """Difference of medians (a minus b) and its two-sided permutation p (labels shuffled)."""
    d = np.median(a) - np.median(b)
    x, m, c = np.r_[a, b], len(a), 0
    for _ in range(n):
        rng.shuffle(x)
        c += abs(np.median(x[:m]) - np.median(x[m:])) >= abs(d)
    return d, (1 + c) / (1 + n)''','''def perm_median(a, b, rng, n=2000, null=False):
    """Difference of medians (a minus b) and its two-sided permutation p (labels shuffled). With
    `null`, the differences under shuffled labels are returned too."""
    d = np.median(a) - np.median(b)
    x, m, v = np.r_[a, b], len(a), np.zeros(n)
    for i in range(n):
        rng.shuffle(x)
        v[i] = np.median(x[:m]) - np.median(x[m:])
    p = (1 + int((np.abs(v) >= abs(d)).sum())) / (1 + n)
    return (d, p, v) if null else (d, p)''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/ed1.py
cat > $TMPDIR/w/t1.py <<'E'
import sys; sys.path.insert(0,'entries/epp-2025')
import epp,time,pickle
G=epp.Grid(); D=epp.load_all(G,["p034","p030","p033","p068"]); 
for s in D: print(s,D[s]["seconds"],D[s].get("source"))
E
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; time ./py t1.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 2, in <module>
    import epp,time,pickle
  File "entries/epp-2025/epp.py", line 32, in <module>
    import h5py
ModuleNotFoundError: No module named 'h5py'

real	0m0.037s
user	0m0.031s
sys	0m0.005s
```

**Agent calls Bash**

```bash
cd  grep -v '^ *"execution' entries/epp-2025/reproduce_epp_2025.ipynb >/dev/null; python3 - <<'E'
import json,os
n=json.load(open('entries/epp-2025/reproduce_epp_2025.ipynb'))
o=open(os.environ['TMPDIR']+'/src.txt','w')
for i,c in enumerate(n['cells']):
    o.write(f"\n#### [{i}] {c['cell_type']} {c['metadata'].get('tags',[])} {c.get('id')}\n"+''.join(c['source'])+'\n')
o.close()
E
wc $TMPDIR/src.txt; grep -n '^#### ' $TMPDIR/src.txt | awk 'NR%10==1'; sed -n 1,420p $TMPDIR/src.txt
```

```
3860  30088 216387 /tmp/claude-1001/src.txt
2:#### [0] markdown [] c000
342:#### [10] markdown [] c010
454:#### [20] code ['finding-first-level-maps'] c020
621:#### [30] markdown [] c027
773:#### [40] code ['claim:fig2b-calc-positive-canonical'] c037
989:#### [50] markdown [] c045
1099:#### [60] markdown [] c055
1195:#### [70] code ['claim:figs2g-mem-negative-none'] c065
1353:#### [80] markdown [] c075
1519:#### [90] markdown [] c085
1680:#### [100] markdown [] c095
1826:#### [110] code ['claim:figs3e-cbf-stable-6min'] c105
1986:#### [120] markdown [] c115
2112:#### [130] code ['claim:abstract-forty-percent-discordant'] c125
2247:#### [140] markdown [] c135
2404:#### [150] code [] c145
2579:#### [160] markdown [] c155
2726:#### [170] markdown [] c165
2872:#### [180] markdown [] c175
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; time executed/epp-2025/.venv/bin/python t1.py
```

**Agent calls Bash**

```bash
sed -n 420,1000p $TMPDIR/src.txt
```

**Agent calls Bash**

```bash
sed -n 1000,1520p $TMPDIR/src.txt
```

```
p068 52.78675317764282 {'implied, deposited': 0.4093058400111395, 'implied, smoothed': 0.7175590956070746, 'z, implied': 0.7938455377501973, 'z, deposited': 0.42741084347891906, 'z, smoothed': 0.6109437491629011}
p033 62.076109647750854 {'implied, deposited': 0.010808706652912108, 'implied, smoothed': 0.016048654519990536, 'z, implied': 0.4173960813354986, 'z, deposited': -0.008073512920175, 'z, smoothed': -0.013042918212437197}
p030 63.88941979408264 {'implied, deposited': 0.10739974370780797, 'implied, smoothed': 0.21830198546045573, 'z, implied': 0.6213669658517944, 'z, deposited': 0.018557873961922336, 'z, smoothed': 0.0438692833288876}
p034 64.98993277549744 {'implied, deposited': 0.4694019071165237, 'implied, smoothed': 0.7470768939921573, 'z, implied': 0.5408490713239438, 'z, deposited': 0.29735289604314036, 'z, smoothed': 0.4513769925826646}

real	1m10.292s
user	2m21.379s
sys	0m19.318s
Shell cwd was reset to
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/bfd2cxfso.txt

Preview (first 2KB):
which is right.

#### [16] markdown [] c016
### Files that cannot be read to the end

#### [17] code ['finding-truncated-files'] c017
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
[... 27 more lines not kept]
```

```
> against CTRL, although BOLD falls by 0.34%.

Source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism, paragraph 1; Fig. 2c; Table S1, row CALC-neg vs CTRL.

Expected values: BOLD change -0.34 ± 0.034 percent.

#### [52] code ['claim:fig2c-native-calc-negative-none'] c047
show_native("calccontrol", ["neg", "neg3.1", "neg4"])
print("\nTable S1: BOLD -0.34%, CBF -1.9%, CMRO2 -0.3%, OEF 0.01% (all but BOLD n.s.)")
for m in ["neg", "neg3.1", "neg4"]:
    o, _ = NATIVE["calccontrol", m]
    compare([(f"BOLD, {m}, {b_}, median", o.loc[b_, "pct_median"], -0.34, 0.034) for b_ in ["bold_roi", "bold_vox"]])
checks("calccontrol", ["cbf", "cmro2", "oef"])
plot_native("calccontrol", "neg", [-3.4, -1.9, -0.3, 0.01, None], "Native CALC-negative areas against CTRL")

#### [53] markdown [] c048
**Result: partially reproduced.**
CBF changes by -1.15% (P = 0.17) and CMRO2 by +0.79% (P = 0.74), neither significant, but OEF rises
by 1.48% with P = 0.019, so one of the three absences fails. Stricter masks (z below -3.1 and -4)
give the same pattern, with P = 0.007 and 0.003 for OEF. nilearn's GLM in place of the one written
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/load.py <<'E'
import sys; sys.path.insert(0,'entries/epp-2025')
import epp,time,pickle,os
t=time.time(); G=epp.Grid(); D=epp.load_all(G); print(len(D),(time.time()-t)/60,flush=True)
pickle.dump({s:D[s] for s in epp.P40},open('S.pkl','wb'),4)
R=epp.load_replications(G); pickle.dump(R,open('R.pkl','wb'),4); print((time.time()-t)/60)
E
cd $TMPDIR/w; export OPENBLAS_NUM_THREADS=1; executed/epp-2025/.venv/bin/python load.py; ls -la *.pkl; date -u
```

**Agent calls Bash**

```bash
sed -n 454,760p $TMPDIR/src.txt
```

**Agent calls Bash**

```bash
sed -n 760,1000p $TMPDIR/src.txt
```

**Agent calls Bash**

```bash
sed -n 1519,1990p $TMPDIR/src.txt | head -c 29500
```

**Agent calls Bash**

```bash
sed -n 1519,1990p $TMPDIR/src.txt | tail -c +29500; echo; echo =======; sed -n 1990,2250p $TMPDIR/src.txt
```

**Agent calls Bash**

```bash
sed -n 2250,2600p $TMPDIR/src.txt
```

**Agent calls Bash**

```bash
sed -n 2600,3010p $TMPDIR/src.txt
```

**Agent calls Bash**

```bash
sed -n 3010,3430p $TMPDIR/src.txt
```

**Agent calls Bash**

```bash
sed -n 3430,3860p $TMPDIR/src.txt
```

```
40 9.543831582864126
11.715535275141399
-rw-r--r-- 1 runner runner  19898848 Jan  2 07:41 R.pkl
-rw-r--r-- 1 runner runner 803879716 Jan  2 07:39 S.pkl
Sat Jan  2 07:41:35 UTC 2027
Shell cwd was reset to
```

```
#### [20] code ['finding-first-level-maps'] c020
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
[... 287 more lines not kept]
```

```
ax.set_xticks(range(len(d)), d)
    ax.set_title(title)

#### [39] markdown [] c036
### fig2b-calc-positive-canonical

> In the CALC-positive group mask the median changes against CTRL are canonical, BOLD 0.37%, CBF
> 6.5% and CMRO2 3.1%, a ratio of CBF to CMRO2 change of 2.1.

Source: Results, Negative BOLD signal response does not indicate reduced oxygen metabolism, paragraph 1; Fig. 2b.

Expected values: median BOLD change, CALC-positive mask 0.37 ± 0.037 percent; median CBF change, CALC-positive mask 6.5 ± 0.65 percent; median CMRO2 change, CALC-positive mask 3.1 ± 0.31 percent; n-ratio, CALC-positive mask 2.1 ± 0.21 ratio.

#### [40] code ['claim:fig2b-calc-positive-canonical'] c037
t = pd.DataFrame([dict(baseline=r, seed=k, **canon(MASKS["CC", r, k], CC, 1)) for r in READ for k in range(5)])
print(t.round(3).to_string(index=False))
for r in READ:
    v = t[(t.baseline == r) & (t.seed == 0)].iloc[0]
    for n_ in ["n_medians", "n_voxels"]:
        compare([("BOLD", v.bold, 0.37, 0.037), ("CBF", v.cbf, 6.5, 0.65), ("CMRO2", v.cmro2, 3.1, 0.31),
[... 221 more lines not kept]
```

```
#### [90] markdown [] c085
### figs2h-conjunction-voxels

> In voxels positive in MEM and negative in CALC, the positive BOLD change (0.32%) goes with
> canonical rises of CBF (5.94%) and CMRO2 (3.54%), while the negative one (-0.29%) goes with a weak
> CBF change (-0.47%) and a CMRO2 rise (1.68%).

Source: Results, Control analyses, paragraph 3; Fig. S2h.

Expected values: BOLD change, MEM against CTRL 0.32 ± 0.032 percent; CBF change, MEM against CTRL 5.94 ± 0.594 percent; CMRO2 change, MEM against CTRL 3.54 ± 0.354 percent; BOLD change, CALC against CTRL -0.29 ± 0.029 percent; CBF change, CALC against CTRL -0.47 ± 0.047 percent; CMRO2 change, CALC against CTRL 1.68 ± 0.168 percent.

#### [91] code ['claim:figs2h-conjunction-voxels'] c086
rows = []
EX = [("MEM BOLD", 0.32, 0.032), ("MEM CBF", 5.94, 0.594), ("MEM CMRO2", 3.54, 0.354), ("CALC BOLD", -0.29, 0.029),
      ("CALC CBF", -0.47, 0.047), ("CALC CMRO2", 1.68, 0.168)]
for r in READ:
    for who, c in [("30", CC30), ("40", CC)]:
        for o in ["semi", "full"]:
            for k in range(5):
                m = (MASKS["MC", r, k] == 1) & (MASKS["CC30" if who == "30" else "CC", r, k] == -1)
[... 451 more lines not kept]
```

```
=======

Source: Results, High prevalence of discordant voxels among positive and negative BOLD responses, paragraph 3; Fig. 3c, bar plots.

#### [121] code ['claim:fig3c-no-amplitude-preference'] c116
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
[... 242 more lines not kept]
```

```
with a negative change (semi CMRO2). Inside the PLS mask the shares are 91.4 and 11.0%. With full
CMRO2 they are 72.5 and 50.5%, and with the stored maps 81.1% of the positive voxels lie above the
line.

#### [141] markdown [] c136
### figs8-control-masks

> Discordant voxels remain with masks based on CBF, on CMRO2, or without highly vascular voxels, at
> 11 to 29% of positive and 68 to 78% of negative BOLD voxels.

Source: Discussion, Validation of discordant hemodynamics using the Davis model and replication data, paragraph 2; Fig. S8b-d.

#### [142] code ['claim:figs8-control-masks'] c137
claim = "figs8-control-masks"
mad = lambda x: np.median(np.abs(x - np.median(x)))
r2, cb = nmed(A(("control", "R2prime"), P40)), nmed(A(("control", "cbv"), P40))
low = (r2 <= np.median(r2) + 2.5 * mad(r2)) & (cb <= np.median(cb) + 2.5 * mad(cb))
rows = []
for k in range(5):
    M8 = {}
[... 331 more lines not kept]
```

```
for i, M in enumerate(MX):
    e = []
    for x in (M.c1 - M.c0, M.m1 - M.m0):
        g = x @ x.T
        e.append(np.mean(np.einsum("ij,jk,ik->i", s_, g, s_) >= g.sum() * (1 - 1e-9)))
    print(f"registration {i + 1}: exact p, CBF {e[0]:.4f}, CMRO2 {e[1]:.4f}")
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.hist(np.sqrt(keepq), bins=50, color=BLUE, histtype="step", label="CBF")
ax.hist(np.sqrt(q / g.sum()), bins=50, color=ORANGE, histtype="step", label="CMRO2")
ax.axvline(1, color="k")
ax.set(xlabel="permuted singular value / observed", ylabel="exchanges", title="Replication study, all 1,024 exchanges")
ax.legend()
fig.tight_layout()
plt.show()

#### [162] markdown [] c157
**Result: reproduced.**
The first latent variable is significant for CBF, with P = 0.031 (0.027 to 0.033 over five seeds),
and not for full CMRO2, with P = 0.067 (0.058 or more under every seed). The exact values over all
1,024 exchanges are 0.031 and 0.068, and 0.031 and 0.072 to 0.074 in two more runs of the
[... 390 more lines not kept]
```

```
#### [191] markdown [] c186
### fig5a-baseline-correlations

> At baseline CMRO2 correlates across voxels moderately with CBF, strongly with OEF and weakly and
> negatively with CBV, in concordant, discordant and uninvolved voxels alike.

Source: Fig. 5a(ii) and legend.

#### [192] code ['claim:fig5a-baseline-correlations'] c187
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
[... 400 more lines not kept]
```

```
#### [221] code ['claim:fig5d-cmro2-oef-correlation'] c216
corr_table(2, (-0.41, 0.041), (0.60, 0.06))
corr_plot(2, "OEF")

#### [222] markdown [] c217
**Result: not reproduced (rests on an assumption).**
Changes of CMRO2 and OEF correlate at 0.881 in discordant voxels, above tolerance, and at +0.046 in
concordant voxels, where the paper has -0.41. The sign in concordant voxels is not as stated under
any filter, subject set, baseline or seed. With the stored maps and the outlier filter on both tasks
the values are 0.605 and -0.372, both within tolerance, which would be reproduced.

#### [223] markdown [] c218
### fig5d-cmro2-cbv-correlation

> In the 10 subjects with two CBV scans, the changes of CMRO2 and CBV during CALC are nearly
> uncorrelated in concordant voxels (r = -0.07) and negatively correlated in discordant voxels (r =
> -0.46).

Source: Fig. 5d, right, and legend.

[... 412 more lines not kept]
```

**Agent**

The full load with the new diagnostics took only 10 minutes, so I can develop against real data. Next I need the criteria wording for claims with several readings, and the record entries.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/epp-2025.yaml'))
L=c['claims'] if isinstance(c,dict) else c
for q in L:
    if q['id'] in ('fig2d-cmro2-in-clusters','fig2d-auditory-clusters-opposed','fig4b-voxel-class-location','fig4b-mixed-voxels-cmro2-rises','fig4b-mixed-voxels-cbf','fig4a-voxel-classes','fig5c-external-qsm','fig5-baseline-regression-concordant','fig5-baseline-regression-discordant','fig5b-baseline-differences','figs6-replication-n-ratios','figs6-replication-discordant','fig5d-cmro2-cbf-correlation','fig5d-cmro2-oef-correlation','fig5-task-regression-concordant','fig5d-cmro2-cbv-correlation','fig5a-baseline-correlations','fig5-baseline-oef-dominates','figs8-control-masks','figs3a-cbf-peak-range','figs1-glm-masks-confirm','fig3c-discordant-shares-calc','fig4b-concordant-only-canonical','figs2h-conjunction-voxels','figs5-semiquantitative-calc-negative'):
        print('##',q['id']); print({k:v for k,v in q.items() if k in('criterion','method','notes','ambiguities','context')})
E
```

```
## fig2d-cmro2-in-clusters
{'criterion': "For each cluster the median over voxels of each subject's percent CMRO2 change (full), then the median over 40 subjects with a 95% CI from 2,000 bootstraps; significant when the CI excludes zero, uncorrected (legend of Fig. 2d; Methods; Fig. 2 notebook). Under each clustering reading of fig2d-cluster-counts. Reproduced when half of the positive clusters are significantly positive (4 of 8) and no negative cluster is significantly negative; partially reproduced when only one of the two holds."}
## fig2d-auditory-clusters-opposed
{'criterion': 'The two clusters are the negative BOLD clusters in auditory cortex of the somatomotor network, one in each hemisphere or as found (the code calls them AU1 and AU2; its SM1 and SM2 are two other, somatosensory clusters, and the text\'s word "auditory" decides for the first pair). Same test as fig2d-cmro2-in-clusters. Reproduced when both have a CMRO2 median above zero with a CI that excludes zero; partially reproduced when one does.'}
## figs1-glm-masks-confirm
{'criterion': "Second-level GLM of the first-level contrasts of method G in MNI space, family-wise error corrected (Methods, General linear modeling), within the group mask; then method F with full CMRO2. The level of the correction is open and no script for this GLM's group maps was found; the standard 0.05 is used, with one-sided tests per sign and a two-sided test as readings. Numbers are from the legend of Fig. S1; its panel also prints the changes against CTRL in the GLM negative mask, -0.71% for CBF and -0.02% for CMRO2, to be reported beside the result. Reproduced when against CTRL the CBF change is between -1% and +1% and CMRO2 within 1% of zero (see fig2b-calc-negative-near-zero) and the four values are within tolerance under one reading; partially reproduced when the near-zero result against CTRL holds and values against REST or of BOLD are outside tolerance."}
## figs5-semiquantitative-calc-negative
{'criterion': 'Method
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "reading\|proposed\|round 2\|seed_sensitive\|assumed\|wrapper" docs/protocol.md | cut -c1-420
```

```
91:     then a reading of the paper, and the note says what it was
116:     readings the paper's text plausibly allows, before the analysis. The
118:     notebook shows every reading, the notes say which ones match, and the
130:     is chosen), the criterion names the readings the paper's text allows,
133:     adopts the reading the paper best supports, as an assumption, or blocks
141:     several readings does not apply: absence is judged on the paper's test
327:   - When the paper allows more than one reading of a detail that could
328:     change the outcome, run every reading, as for the readings a criterion
330:   - When the readings give different outcomes, or the paper does not settle
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
335:     result under every plausible reading, so that the outcome's dependence
340:     with the result of every reading that was run.
343:     notes (what is open, the passages that bear on it, how the readings
344:     differ, and what was assumed), and add a `methods_unavailable` finding
350:     (`claim`, `question`, the passage of the paper, and why the misreading
352:     paper's reading as a variant where it can be run, and say in the
426:  set `seed_sensitive: true` on the outcome (step 5).
590:- **`assumed`**: `true` on an outcome that rests on an assumption about a
591:  method the paper leaves open (step 1.6); a deviation says what was assumed
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,75p attempts/epp-2025-01.yaml; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/epp-2025-01.yaml'))
for c in a['outcomes']:
    if c.get('assumed') or c['claim'] in('fig2d-cmro2-in-clusters','fig2d-auditory-clusters-opposed','fig4b-mixed-voxels-cmro2-rises','fig5-baseline-regression-concordant'):
        print('##',c['claim'],c['outcome'],[k for k in c]); print('   A:',c.get('assumption')); print('   D:',c.get('deviations'))
for i,f in enumerate(a['findings'],1): print(i,yaml.safe_dump(f,width=400,sort_keys=False)[:1500])
v=a['verifications'][0]; print({k:x for k,x in v.items() if k!='results' and k!='findings'}); print(v['results'][:3]); print(v.get('findings'))
E
```

```
<persisted-output>
Output too large (35.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/blwb55j5n.txt

Preview (first 2KB):
schema_version: 3
id: epp-2025-01
datasets:
- archive: openneuro
  id: ds004873
  version: 2.0.7
  doi: 10.18112/openneuro.ds004873.v2.0.7
  relation: primary
paper: doi:10.1038/s41593-025-02132-9
date: 2027-01-01
entry: epp-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 112,142p docs/protocol.md; sed -n 322,345p docs/protocol.md; sed -n 588,612p docs/protocol.md; sed -n 655,735p docs/protocol.md; sed -n 866,885p docs/protocol.md
```

```
settled by its expected values alone ("similar", "many", "tended to").
     It is written from the paper alone, before anyone analyses the data.
   - When a reported number can be read in more than one way (which trials
     form the denominator, which subset is meant), list in the criterion the
     readings the paper's text plausibly allows, before the analysis. The
     claim is reproduced if the result matches under any of them. The
     notebook shows every reading, the notes say which ones match, and the
     ambiguity is recorded as a deviation.
   - Methods come from the paper, never from the author. Every part of a
     criterion's method (the selection, the measure, the test, windows,
     bins, thresholds, what a measure is compared with) is taken from the
     Methods, the figure legends, the supplement, or the code the paper
     links, and the criterion says which. Search all of them before
     treating a detail as open.
   - A detail none of them fixes is recorded as a deviation that says so.
     If it cannot change the outcome (a plotting bin, a random seed), use a
     standard choice and say that it is one. If it could change the outcome
     (how folds are formed, what a measure is compared with, how a penalty
     is chosen), the criterion names the readings the paper's text allows,
     before the analysis, and the notebook runs each of them. The outcome is
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/blwb55j5n.txt; grep -n '^## ' $f | head -40; grep -n '^##' $f | head -1 | cut -d: -f1 | xargs -I{} sed -n '{},$p' $f | head -c 18000
```

```
76:## fig2d-cmro2-in-clusters partially_reproduced ['claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'deviations', 'seed_sensitive']
79:## fig2d-auditory-clusters-opposed partially_reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'seed_sensitive']
82:## figs3b-negative-cbf-pattern-pet reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed']
85:## figs3c-oef-homogeneity-pet partially_reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed']
88:## figs3e-cbf-stable-6min reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed']
91:## fig3c-discordant-shares-calc reproduced ['claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'deviations', 'assumed']
94:## fig3c-no-amplitude-preference reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed']
97:## figs4-discordant-shares-other-contrasts reproduced ['claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'deviations', 'assumed']
100:## figs8-control-masks reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed']
103:## fig4a-voxel-classes reproduced ['claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'deviations', 'assumed']
106:## fig4b-voxel-class-location partially_reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed']
109:## fig4b-mixed-voxels-cbf partially_reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed']
112:## fig4b-mixed-voxels-cmro2-rises partially_reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations']
115:## fig4c-baseline-oef-order reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed']
118:## fig5a-task-involved-shares reproduced ['claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'deviations', 'assumed']
121:## fig5-baseline-regression-concordant reprodu
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/90c4ef5f-9af4-4ebf-b851-3919ae09c050/tool-results/blwb55j5n.txt; grep -n '^##' $f | head -1 | cut -d: -f1 | xargs -I{} sed -n '{},$p' $f | tail -c +18001; cat entries/epp-2025/README.md
```

```
-space series, warped with the code's two steps.", "Voxels whose baseline BOLD signal is below 10% of the subject's median have no usable percent change and are left out.", "Semi CMRO2 and OEF are computed here for every contrast from the deposited BOLD with the paper's equations 2 to 4 (Methods, Semiquantitative, BOLD-informed, CMRO2 estimation; the preprocessing notebook of the code). The maps that the dataset stores for CALC and MEM against CTRL do not follow from that BOLD, and are shown as a second reading.", 'sub-p028 has no events file and takes the block order that the other subjects with four conditions share.', "Assumed that the computed maps are the paper's. They follow the Methods and the code, and the voxel counts printed for Figs. 4a and 5 fit them and not the stored maps. The choice was made after the first round, with the outcomes under both in view. With the stored maps the outcome would be reproduced."]
## fig5d-cmro2-oef-correlation not_reproduced ['claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'deviations', 'assumed']
   A: None
   D: ["sub-p067 has no preprocessed BOLD in the dataset. Its BOLD change is derived from its stored CALC R2' by the code's equation 4, and it is left out of analyses that need signal levels or a first-level GLM.", "The MNI BOLD file of sub-p051 is cut short, so its MNI values come from its T2-space series, warped with the code's two steps.", "Voxels whose baseline BOLD signal is below 10% of the subject's median have no usable percent change and are left out.", "Semi CMRO2 and OEF are computed here for every contrast from the deposited BOLD with the paper's equations 2 to 4 (Methods, Semiquantitative, BOLD-informed, CMRO2 estimation; the preprocessing notebook of the code). The maps that the dataset stores for CALC and MEM against CTRL do not follow from that BOLD, and are shown as a second reading.", 'sub-p028 has no events file and takes the block order that the other subjects with four conditions share
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/x1.py <<'E'
import sys; sys.path.insert(0,'entries/epp-2025')
import epp,pickle,numpy as np
from scipy import stats
print([n for n in epp.listing() if 'acq-pd' in n and ('p031' in n or 'p030' in n)])
by={}
for s in epp.REPL:
    q=f"derivatives/sub-{s}/qmri/sub-{s}_task-"
    d={}
    for c in('control','calc'):
        for p in('cbf','oef','cmro2','cbv'): d[c,p]=np.nan_to_num(epp.nii(q+f"{c}_space-lowres_{p}.nii.gz")[0])
    by[s]=d
ca=0.334*38*55.6*.98/100
def imp(d,c): 
    f,m=d[c,'cbf'],d[c,'cmro2']; return np.where((f>10)&(m>5)&(m<600),m/np.where(f>0,f,1)*.75/ca,np.nan)
def r(a,b):
    if a.shape!=b.shape: return np.nan
    k=np.isfinite(a)&np.isfinite(b)&(a>0.02)&(b>0.02)&(a<2)&(b<2); return np.corrcoef(a[k],b[k])[0,1] if k.sum()>100 else np.nan
for s in epp.REPL:
    d=by[s]; i0,i1=imp(d,'control'),imp(d,'calc')
    print(s,d['control','cbf'].shape,'imp calc-ctl %.2f'%r(i0,i1),'file0~imp0 %.2f file1~imp1 %.2f'%(r(d['control','oef'],i0),r(d['calc','oef'],i1)),'file0~imp1 %.2f file1~imp0 %.2f'%(r(d['control','oef'],i1),r(d['calc','oef'],i0)),
      'med file %.3f %.3f imp %.3f %.3f'%(np.median(d['control','oef'][np.isfinite(i0)]),np.median(d['calc','oef'][np.isfinite(i1)]),np.nanmedian(i0),np.nanmedian(i1)),'cmro2 calc~ctl %.2f'%np.corrcoef(d['control','cmro2'].ravel(),d['calc','cmro2'].ravel())[0,1])
print('best other for files')
for s in epp.REPL:
    for c in('control','calc'):
        o=by[s][c,'oef']; l=[(round(float(r(o,imp(by[t],e))),2),t,e) for t in epp.REPL for e in('control','calc')]; l=sorted([x for x in l if x[0]==x[0]],reverse=True)[:3]
        l2=[(t,e,p) for t in epp.REPL for e in('control','calc') for p in('oef','cbv') if (t,e,p)!=(s,c,'oef') and np.array_equal(by[t][e,p],o)]
        print(s,c,l,l2)
i=[imp(by[s],c) for s,c in(('r073','control'),('r073','calc'),('r074','control'),('r074','calc'))]
print('r073 calc implied vs r073 ctl, r074 ctl, r074 calc',[round(float(r(i[1],x)),3) for x in(i[0],i[2],i[3])],' r074 ctl vs r074calc, r073ctl, r073calc',[round(float(r(i[2],x)),3) for x in(i[3],i[0],i[1])])
S=pickle.load(open('S.pkl','rb')); m=S['p029']['mni']; sub=S['p029']
k=4/3*0;ca=0.334*sub['hct']*55.6*sub['o2']/100
for c in('calc','control'):
    f=m[c,'cbf']/.75*m[c,'oef']*ca/100; ok=(m[c,'cmro2']>5)&(m[c,'cmro2']<400)
    print(c,'formula ratio',np.percentile(f[ok]/m[c,'cmro2'][ok],[5,50,95]), 'oef from R2p/cbv', np.percentile((m[c,'R2prime']/(epp.oef_const(sub['hct'])*m[c,'cbv']/100)/m[c,'oef'])[ok],[5,50,95]))
for p in('cbf','oef','R2prime','cbv','cmro2'): print(p,np.corrcoef(m['calc',p],m['control',p])[0,1])
E
cd $TMPDIR/w; executed/epp-2025/.venv/bin/python x1.py 2>&1 | grep -v Warn; date -u
```

```
print(c,'formula ratio',np.percentile(f[ok]/m[c,'cmro2'][ok],[5,50,95]), 'oef from R2p/cbv', np.percentile((m[c,'R2prime']/(epp.oef_const(sub['hct'])*m[c,'cbv']/100)/m[c,'oef'])[ok],[5,50,95]))
  print(c,'formula ratio',np.percentile(f[ok]/m[c,'cmro2'][ok],[5,50,95]), 'oef from R2p/cbv', np.percentile((m[c,'R2prime']/(epp.oef_const(sub['hct'])*m[c,'cbv']/100)/m[c,'oef'])[ok],[5,50,95]))
['derivatives/sub-p031/qmri/sub-p031_task-calc_acq-pd_asl.json', 'derivatives/sub-p031/qmri/sub-p031_task-calc_acq-pd_asl.nii.gz', 'derivatives/sub-p031/qmri/sub-p031_task-control_acq-pd_asl.json', 'derivatives/sub-p031/qmri/sub-p031_task-control_acq-pd_asl.nii.gz', 'derivatives/sub-p031/qmri/sub-p031_task-mem_acq-pd_asl.json', 'derivatives/sub-p031/qmri/sub-p031_task-mem_acq-pd_asl.nii.gz', 'derivatives/sub-p031/qmri/sub-p031_task-rest_acq-pd_asl.json', 'derivatives/sub-p031/qmri/sub-p031_task-rest_acq-pd_asl.nii.gz', 'derivatives/sub-p030/qmri/sub-p030_task-calc_acq-pd_asl.json', 'derivatives/sub-p030/qmri/sub-p030_task-calc_acq-pd_asl.nii.gz', 'derivatives/sub-p030/qmri/sub-p030_task-control_acq-pd_asl.json', 'derivatives/sub-p030/qmri/sub-p030_task-control_acq-pd_asl.nii.gz', 'derivatives/sub-p030/qmri/sub-p030_task-mem_acq-pd_asl.json', 'derivatives/sub-p030/qmri/sub-p030_task-mem_acq-pd_asl.nii.gz', 'derivatives/sub-p030/qmri/sub-p030_task-rest_acq-pd_asl.json', 'derivatives/sub-p030/qmri/sub-p030_task-rest_acq-pd_asl.nii.gz']
r070 (96, 96, 26) imp calc-ctl 0.98 file0~imp0 1.00 file1~imp1 1.00 file0~imp1 0.98 file1~imp0 0.98 med file 0.503 0.500 imp 0.503 0.500 cmro2 calc~ctl 0.99
r071 (96, 96, 26) imp calc-ctl 0.97 file0~imp0 1.00 file1~imp1 1.00 file0~imp1 0.97 file1~imp0 0.97 med file 0.491 0.509 imp 0.491 0.509 cmro2 calc~ctl 0.97
r072 (96, 96, 26) imp calc-ctl 0.97 file0~imp0 1.00 file1~imp1 1.00 file0~imp1 0.97 file1~imp0 0.97 med file 0.475 0.477 imp 0.475 0.477 cmro2 calc~ctl 0.98
r073 (96, 96, 26) imp calc-ctl 0.97 file0~imp0 1.00 file1~imp1 0.48 file0~imp1 0.97 file1~
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/d && cat > $TMPDIR/d/edit_nb.py <<'E'
import json,subprocess,os
R=''; P='entries/epp-2025/reproduce_epp_2025.ipynb'
raw=subprocess.run(['git','-C',R,'show','HEAD:'+P],capture_output=True,text=True,check=True).stdout
nb=json.loads(raw); C={c['id']:c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,t): C[i]['source']=t.strip('\n').splitlines(True)
def sub(i,*pairs):
    t=src(i)
    for a,b in pairs:
        assert t.count(a)==1,(i,t.count(a),a[:70]); t=t.replace(a,b)
    put(i,t)
def new(after,i,kind,t,tags=()):
    c=dict(cell_type=kind,id=i,metadata=dict(tags=list(tags)) if tags else {},source=[])
    if kind=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert([x['id'] for x in nb['cells']].index(after)+1,c); C[i]=c; put(i,t)
exec(open(os.path.dirname(__file__)+'/code_edits.py').read())
q=os.path.dirname(__file__)+'/text_edits.py'
if os.path.exists(q): exec(open(q).read())
json.dump(nb,open(R+P,'w'),indent=1,ensure_ascii=False); open(R+P,'a').write('\n')
E
cd  git show HEAD:entries/epp-2025/reproduce_epp_2025.ipynb | head -c 400; git show HEAD:entries/epp-2025/reproduce_epp_2025.ipynb | tail -c 300 | cat -A | tail -5; python3 - <<'E'
import json
t=open('entries/epp-2025/reproduce_epp_2025.ipynb').read(); n=json.loads(t)
for k in(True,False): print(k,json.dumps(n,indent=1,ensure_ascii=k)+'\n'==t, json.dumps(n,indent=1,ensure_ascii=k)==t)
E
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# Reproducing Epp et al. (2025) from OpenNeuro ds004873\n",
    "\n",
    "**Paper.** Epp SM, Castrillón G, Yuan B, Andrews-Hanna J, Preibisch C, Riedl V (2025). BOLD signal changes can oppose oxygen\n",
    "metabolism across the human cortex. *Nature Neuroscience*.\n",
    "[doi:10.1038/s41593-025-02132-9](http  }$
 },$
 "nbformat": 4,$
 "nbformat_minor": 5$
}$
True False False
False True False
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d/code_edits.py <<'E'
# ---------------- problems in the dataset
sub('c011',('''rows = []
for s in REPL:''','''rows, IMP = [], {}
for s in REPL:'''),
('''        rows.append(dict(sub=s, condition=c_, r_OEF''','''        IMP[s, c_] = np.where(k, imp, np.nan)
        rows.append(dict(sub=s, condition=c_, r_OEF'''),
('''fig, ax = plt.subplots(1, 3, figsize=(10, 3.2))
for a_, (s, c_) in zip(ax,''','''

def alike(x, y):
    """r of two implied OEF maps on the same grid, over voxels where both lie between 0.02 and 2."""
    if x.shape != y.shape:
        return np.nan
    k = (x > 0.02) & (x < 2) & (y > 0.02) & (y < 2)
    return np.corrcoef(x[k], y[k])[0, 1]


print("\\nAre the CMRO2 files affected? The OEF implied by CMRO2 and CBF in CALC against that in CTRL, same subject:")
OWN = {s: alike(IMP[s, "calc"], IMP[s, "control"]) for s in REPL}
print("  ", {s: round(float(v), 2) for s, v in OWN.items()})
CROSS = {f"{a_} {p_} and {b_} {q_}": alike(IMP[a_, p_], IMP[b_, q_]) for a_, p_, b_, q_ in
         [("r073", "calc", "r074", "calc"), ("r073", "calc", "r074", "control"), ("r074", "control", "r073", "control")]}
print("   between the two subjects:", {n_: round(float(v), 2) for n_, v in CROSS.items()})
fig, ax = plt.subplots(1, 4, figsize=(13, 3.2))
ax[3].bar(range(10), OWN.values(), color=[ORANGE if s in ("r073", "r074") else BLUE for s in REPL])
ax[3].axhline(max(CROSS.values()), color="k", ls=":", label="r073 with r074, highest")
ax[3].set_xticks(range(10), REPL, rotation=90, fontsize=7)
ax[3].set(ylim=(0, 1.3), ylabel="r", title="OEF implied by CMRO2 and CBF,\\nCALC with CTRL of the same subject")
ax[3].legend(fontsize=7, loc="upper right")
for a_, (s, c_) in zip(ax,'''))
sub('c014',('''fig, ax = plt.subplots(1, 2, figsize=(7, 3))''','''h_ = S["p029"]
fick = {c_: h_["mni"][c_, "cbf"] / 0.75 * h_["mni"][c_, "oef"] * 0.334 * h_["hct"] * 55.6 * h_["o2"] / 1e4 for c_ in ("calc", "control")}
k_ = (own > 5) & (own < 400)
print("the corrected CALC map (desc-CBV) over CBF/0.75 x OEF (desc-CBV) x CaO2 of CALC, 5th, 50th and 95th percentile over voxels:",
      np.percentile(own[k_] / fick["calc"][k_], [5, 50, 95]).round(3), "; over the same product of CTRL:",
      np.percentile(own[k_] / fick["control"][k_], [5, 50, 95]).round(3), "; r of CALC with CTRL:", round(np.corrcoef(own, ctl)[0, 1], 3))
fig, ax = plt.subplots(1, 3, figsize=(10.5, 3))
ax[2].plot(fick["calc"][::10], own[::10], ".", ms=2, color=GREEN)
ax[2].plot([0, 350], [0, 350], "k--", lw=1)
ax[2].set(xlim=(0, 350), ylim=(0, 350), xlabel="CBF/0.75 x OEF x CaO2 of CALC", ylabel="corrected CALC map (used here)")'''))
sub('c017',('# A missing end of a file is a number, not a picture: no plot.\nimport requests\n','import requests\nbars_ = []\n'),
('''    except EOFError as e:
''','''    except EOFError as e:
        bars_.append((f"sub-{s}", shape[3], read))
'''),
('''    print("sub-r079 raw T1w:", str(e)[:60])''','''    print("sub-r079 raw T1w:", str(e)[:60])
fig, ax = plt.subplots(figsize=(6, 1.8))
for i, (l, full, got) in enumerate(bars_):
    ax.barh(i, full, color="#DDDDDD", label="stated in the header" if i == 0 else None)
    ax.barh(i, got, color=ORANGE, label="readable" if i == 0 else None)
    ax.text(got + 5, i, str(got), va="center", fontsize=8)
ax.set_yticks(range(len(bars_)), [b[0] for b in bars_])
ax.set(xlabel="volumes", title="Two BOLD files that end early", xlim=(0, 540))
ax.legend(fontsize=7, loc="center right")
fig.tight_layout()
plt.show()'''))
new('c021b','c021b2','code','''
# Is the BOLD behind the stored maps a smoothed version of the deposited one, or that of the stored first-level maps?
SRC = pd.DataFrame({s: S[s]["source"] for s in P40 if "source" in S[s]}).T
print("CALC against CTRL, r over brain voxels (for z, those where the stored first-level map is above zero). 'implied': the BOLD change behind the\\n"
      "stored semi-quantitative R2'; 'deposited': that of the stored BOLD; 'smoothed': of the stored BOLD smoothed by 6 mm; 'z': the stored first-level map")
print(SRC.round(2).to_string())
print("median:", SRC.median().round(2).to_dict())
oth = SRC.drop("p029")
print(f"smoothing raises r with the implied change in {int((oth['implied, smoothed'] > oth['implied, deposited']).sum())} of {len(oth)} subjects, to {oth['implied, smoothed'].max():.2f} at most; "
      f"the stored z map is closer to the implied than to the smoothed deposited change in {int((oth['z, implied'] > oth['z, smoothed']).sum())}")
# the same maps in MNI space, each less the mean over subjects, so that what all subjects share does not count
SU = list(SRC.index)


def rows_(q):
    x = np.stack([S[s]["mni"]["source", q] for s in SU]).astype(float)
    x -= x.mean(0)
    return (x - x.mean(1, keepdims=True)) / x.std(1, keepdims=True)


Zq = {q: rows_(q) for q in ("implied", "smoothed", "z")}
CRS = {(a_, b_): Zq[a_] @ Zq[b_].T / G.n for a_, b_ in [("implied", "z"), ("implied", "smoothed"), ("z", "smoothed")]}
for (a_, b_), c_ in CRS.items():
    hit = np.array([c_[i].argmax() == i for i in range(len(SU))])
    print(f"{a_} map with the {b_} map, MNI: the best match of all subjects is the same subject in {hit.sum()} of {len(SU)}; not in", [s for s, h in zip(SU, hit) if not h])
for s in ("p030", "p033", "p048", "p064"):
    i = SU.index(s)
    print(f"  sub-{s}:", "; ".join(f"{a_} with {b_} {c_[i, i]:.2f}, best other {SU[int(np.where(np.arange(len(SU)) == i, -9, c_[i]).argmax())]} {np.delete(c_[i], i).max():.2f}" for (a_, b_), c_ in CRS.items()))
fig, ax = plt.subplots(1, 3, figsize=(12, 3.7))
for a_, x, y, xl, yl, t_ in [(ax[0], "implied, deposited", "implied, smoothed", "with the deposited change", "with the 6 mm smoothed change", "r of the implied change"),
                             (ax[1], "z, smoothed", "z, implied", "with the smoothed deposited change", "with the implied change", "r of the stored first-level map")]:
    fl = SRC.index.isin(["p030", "p033", "p048", "p064"])
    a_.plot(SRC[x][~fl], SRC[y][~fl], "o", color=BLUE)
    a_.plot(SRC[x][fl], SRC[y][fl], "o", color=ORANGE, label="sub-p030, p033, p048, p064")
    a_.annotate("p029", (SRC[x]["p029"], SRC[y]["p029"]), fontsize=7)
    a_.plot([-0.1, 1], [-0.1, 1], "k--", lw=1)
    a_.set(xlabel=xl, ylabel=yl, title=t_, xlim=(-0.12, 1.05), ylim=(-0.12, 1.05))
ax[0].legend(fontsize=7, loc="lower right")
im = ax[2].imshow(CRS["implied", "z"], cmap="viridis", vmin=-0.1, vmax=0.7)
for a_ in (ax[2].xaxis, ax[2].yaxis):
    a_.set_ticks(range(0, len(SU), 3), SU[::3], fontsize=6)
ax[2].tick_params(axis="x", rotation=90)
ax[2].set(xlabel="stored first-level map", ylabel="implied change", title="r in MNI space, all pairs of subjects")
fig.colorbar(im, ax=ax[2], shrink=0.8)
fig.tight_layout()
plt.show()
''')
sub('c023',('''ax.imshow(H, aspect="auto", cmap=plt.matplotlib.colors.ListedColormap([ORANGE, "#DDDDDD"]), vmin=0, vmax=1)''',
'''H3 = H.copy()
H3[[k.startswith("MEM") for k in pat]] += np.array([2 * (s not in P30) for s in P40])     # 2: no MEM in this subject
ax.imshow(H3, aspect="auto", cmap=plt.matplotlib.colors.ListedColormap([ORANGE, "#DDDDDD", "white"]), vmin=0, vmax=2)'''),
('grey present, orange absent (MEM does not apply to p058 to p068)','grey present, orange absent, white does not apply (no MEM)'))
sub('c026',('# The same file id in the snapshot is the same file content: a list of names, so no plot.\n','# The same file id in the snapshot is the same file content.\n'),
('''        print("  ", [tail(f) for f in v])''','''        print("  ", [tail(f) for f in v])
fig, ax = plt.subplots(2, 4, figsize=(9, 4.6))
for row, s in zip(ax, ("p031", "p030")):
    pd_ = {c_: epp.nii(f"derivatives/sub-{s}/qmri/sub-{s}_task-{c_}_acq-pd_asl.nii.gz")[0].squeeze() for c_ in ("control", "rest", "calc", "mem")}
    for a_, (c_, v) in zip(row, pd_.items()):
        v = v if v.ndim == 3 else v[..., 0]
        d = np.abs(v - (pd_["control"] if pd_["control"].ndim == 3 else pd_["control"][..., 0]))
        a_.imshow(v[:, :, v.shape[2] // 2].T, origin="lower", cmap="gray")
        a_.set_title(f"sub-{s} {c_}\\nlargest difference from CTRL {d.max():.3g}", fontsize=7)
        a_.axis("off")
fig.suptitle("Proton-density images of the pCASL scan: in sub-p031 CTRL and REST are one image; sub-p030 for comparison")
fig.tight_layout()
plt.show()'''))
# ---------------- Fig. 2
NOTE='''print("The right panel shows the median over the mask's voxels in each subject, and its median over subjects:", {p: round(float(np.median(v)), 2) for p, v in d.items()},
      "; the values tested are medians over voxels of the group map (green)")
'''
sub('c037',('strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Median in the mask, each subject (%)")',
'strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Each subject\'s median over the mask (%)\\n(orange: over subjects; green: group map, the value tested)")\nax[1].plot(range(3), [10 * np.nanmedian(CC.bold[k]), np.median(CC.cbf[k]), np.median(CC.full[k])], "D", color=GREEN)'))
sub('c040',('strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Median in the mask, each subject (%)")',
'strip(ax[1], {"10 x BOLD": 10 * d["bold"], "CBF": d["cbf"], "CMRO2": d["cmro2"]}, title="Each subject\'s median over the mask (%)\\n(orange: over subjects; green: group map, the value tested)")\nax[1].plot(range(3), [10 * np.nanmedian(CC.bold[k]), np.median(CC.cbf[k]), np.median(CC.full[k])], "D", color=GREEN)\n'+NOTE.rstrip()))
t=src('c042'); a=t.index('def plot_native'); put('c042',t[:a]+'''def plot_native(con, m, exp, title):
    _, k = NATIVE[con, m]
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.1), width_ratios=[3, 2])
    d = {"10 x BOLD": 10 * k["bold_roi"], "CBF": k["cbf"], "CMRO2": k["cmro2"], "OEF": k["oef"], "T2*": k["T2Smap"]}
    n_ = list(d)
    for a_, part_, e_ in [(ax[0], n_[:3], exp[:3]), (ax[1], n_[3:], exp[3:])]:      # OEF and T2* change little: own axis
        strip(a_, {q: d[q] for q in part_})
        for i, e in enumerate(e_):
            if e is not None:
                a_.plot(i, e, "kD", ms=6, mfc="none")
        v = np.concatenate([np.asarray(d[q], float) for q in part_])
        lo, hi = np.percentile(v, [1, 99])
        a_.set_ylim(min(lo * 1.15, -1), max(hi * 1.15, 1))
        a_.set_ylabel("change (%)")
        print(", ".join(part_), "points outside the axes:", int(((v < a_.get_ylim()[0]) | (v > a_.get_ylim()[1])).sum()))
    fig.suptitle(title + " (orange: median, diamond: paper)")
    fig.tight_layout()
    plt.show()
''')
new_plot61='''
fig, ax = plt.subplots(1, 2, figsize=(10, 3))
for a_, m, l in [(ax[0], "storedpos", "CALC-positive areas"), (ax[1], "neg", "CALC-negative areas")]:
    v = L[L["mask"] == m]
    a30, a40 = v[v.against == "CTRL, the same 30"], v[v.against == "CTRL, 40 subjects"]
    f = np.array([10, 1, 1, 1])
    for i, (x, col, q) in enumerate([(a40["vs REST %"], ORANGE, "against REST (30)"), (a40["vs CTRL %"], BLUE, "against CTRL (40)"), (a30["vs CTRL %"], GREY, "against CTRL (same 30)")]):
        a_.bar(np.arange(4) + 0.27 * (i - 1), f * x.values, 0.25, color=col, label=q)
    a_.axhline(0, color="k", lw=0.7)
    a_.set_xticks(range(4), ["10 x BOLD", "T2*", "CBF", "CMRO2"])
    a_.set(title=l, ylabel="median change (%)")
ax[0].legend(fontsize=7)
fig.suptitle("Is the change larger against REST than against CTRL?")
fig.tight_layout()
plt.show()'''
put('c056',src('c056')+new_plot61)
sub('c068',('enumerate(REG["single", 0, sz, sg, "as found"])','enumerate(REG["single", 0, sz, sg, "fused"])'),
('''f"Regions as found, code's sizes: {len(REG['single', 0, sz, 1, 'as found'])} positive (top), "
             f"{len(REG['single', 0, sz, -1, 'as found'])} negative (bottom)"''','''f"Regions after joining, code's sizes: {len(REG['single', 0, sz, 1, 'fused'])} positive (top; paper 8), "
             f"{len(REG['single', 0, sz, -1, 'fused'])} negative (bottom; paper 9). One colour per region"'''))
t=src('c071'); a=t.index('main = ("single"'); put('c071',t[:a]+'''main = ("single", 0, "code: 1,200 and 1,000 cubic mm")
fig, ax = plt.subplots(2, 2, figsize=(11, 6.6), sharey=True)
for row, r in zip(ax, READ):
    for a_, sg in zip(row, (1, -1)):
        d = CT[(r, *main[1:], sg, "fused")]
        print(f"\\n{'positive' if sg > 0 else 'negative'} clusters, fused, {r} baseline, {main[2]}")
        print(d.round(2).to_string(index=False))
        i = np.arange(len(d))
        col = np.where(d["95% CI"] == "", GREY, ORANGE)
        for j in i:
            a_.errorbar(j, d["CMRO2 %"][j], [[d["CMRO2 %"][j] - d.low[j]], [d.high[j] - d["CMRO2 %"][j]]], fmt="o", color=col[j])
        a_.plot(i, 10 * d["BOLD %"], "s", color=BLUE, mfc="none", label="10 x BOLD")
        a_.plot([], [], "o", color=ORANGE, label="CMRO2, 95% CI without zero")
        a_.plot([], [], "o", color=GREY, label="CMRO2, 95% CI with zero")
        a_.axhline(0, color="k", lw=0.7)
        a_.set_xticks(i, d.network, rotation=60)
        up, dn = (d["95% CI"] == "rise").sum(), (d["95% CI"] == "fall").sum()
        a_.set(title=f"{r} baseline, {'positive' if sg > 0 else 'negative'} clusters: {up} rise, {dn} fall, of {len(d)}", ylabel="change (%)")
ax[0, 0].legend(fontsize=7)
fig.tight_layout()
plt.show()''')
t=src('c074'); a=t.index('q = (CT[(*main'); put('c074',t[:a]+'''sz = main[2]
pick = {(r, k): [(x, q) for x, q in zip(REG[r, k, sz, -1, "as found"], CT[r, k, sz, -1, "as found"].itertuples(index=False))
                 if q.network == "SMN" and box[x].mean() > 0.3] for r in READ for k in range(5)}
fig, ax = plt.subplots(2, 5, figsize=(11, 5))
for row, r in zip(ax, READ):
    v = np.full(G.n, np.nan)
    for x, _ in pick[r, 0]:
        v[x] = np.clip(CC.full[x], -10, 10)
    zs = np.unique(np.quantile(G.xyz[np.isfinite(v), 2], [0.05, 0.3, 0.5, 0.7, 0.95]).round() // 2 * 2)
    zs = [*zs, *[z_ for z_ in range(-2, 30, 2) if z_ not in zs]][:5]
    im = slices(row, v, "RdBu_r", -10, 10, zs=sorted(zs))
    for a_ in row:
        a_.set_ylim(25, 80)
    row[0].text(0, 27, r, color="w", fontsize=8)
fig.colorbar(im, ax=ax, shrink=0.7, label="CMRO2 change (%)")
fig.suptitle("CMRO2 change inside the two auditory clusters with negative BOLD (clipped at 10%), claim's seed")
plt.show()
fig, ax = plt.subplots(1, 2, figsize=(9, 3), sharey=True)
for a_, r in zip(ax, READ):
    for k in range(5):
        for _, e in pick[r, k]:
            a_.errorbar((0 if e.x < 0 else 1) + 0.12 * (k - 2), e[6], [[e[6] - e.low], [e.high - e[6]]], fmt="o", color=ORANGE if k == 0 else GREY)
    a_.axhline(0, color="k", lw=0.7)
    a_.set_xticks([0, 1], ["left", "right"])
    a_.set(title=f"{r} baseline", ylabel="CMRO2 change, 95% CI (%)")
fig.suptitle("The two auditory clusters under five seeds (orange: the claim's seed)")
fig.tight_layout()
plt.show()''')
put('c077',src('c077')+'''
fig, ax = plt.subplots(figsize=(7, 2.9))
v = t[(t.contrast == "calccontrol") & (t.seed == 0)]
for i, (p, e, col) in enumerate([("CBF %", -0.71, BLUE), ("CMRO2 %", -0.02, ORANGE)]):
    ax.bar(np.arange(3) + 0.38 * i - 0.19, v[p], 0.36, color=col, label=p[:-2])
    ax.plot(np.arange(3) + 0.38 * i - 0.19, [e] * 3, "kD", mfc="none", label="paper's panel" if i == 0 else None)
ax.axhspan(-1, 1, color=GREY, alpha=0.3, label="near zero")
ax.axhline(0, color="k", lw=0.7)
ax.set_xticks(range(3), v["FWE 0.05"], fontsize=8)
ax.set(ylabel="median change (%)", title="CALC against CTRL in the negative mask of the second-level GLM", ylim=(-2.2, 1.7))
ax.legend(fontsize=7, ncol=4, loc="lower center")
fig.tight_layout()
plt.show()''')
sub('c083',('''for a_, c, m, l in [(ax[0], CC, MASKS["CC", "single", 0], "CTRL, 40"), (ax[1], CR, MASKS["CR", "single", 0], "REST, 30")]:
    for v, col, q in [(c.semi, PURPLE, "semi"), (c.full, ORANGE, "full")]:''','''for a_, c, m, l, pp in [(ax[0], CC, MASKS["CC", "single", 0], "CTRL, 40", [(1.7, 0.17), (0, 0.5)]), (ax[1], CR, MASKS["CR", "single", 0], "REST, 30", [(0.7, 0.07), (-0.6, 0.06)])]:
    for v, col, q, (e_, w_) in [(c.semi, PURPLE, "semi", pp[0]), (c.full, ORANGE, "full", pp[1])]:
        a_.axvspan(e_ - w_, e_ + w_, color=col, alpha=0.3, label=f"paper, {q}")'''),
('np.linspace(-30, 30, 61), histtype','np.linspace(-12, 14, 105), histtype'),('ax[0].legend()','ax[0].legend(fontsize=7)'),
('''    a_.axvline(0, color="k", lw=0.7)
    a_.set(title=f"CALC''','''    a_.axvline(0, color="k", lw=0.7)
    print(l, "voxels outside the histogram:", int((np.abs(c.semi[m == -1] - 1) > 13).sum()), "(semi) and", int((np.abs(c.full[m == -1] - 1) > 13).sum()), "(full)")
    a_.set(title=f"CALC'''))
sub('c093',('''ax.axhline(-9, color=GREY, ls=":", label="paper's extremes")
ax.axhline(27, color=GREY, ls=":")''','''for e, w, col, l in [((-10.5, 29.5), (1.05, 2.95), GREEN, "legend's extremes and tolerance (matched)"), ((-9, 27), (0.9, 2.7), GREY, "text's extremes")]:
    for i in (0, 1):
        ax.axhline(e[i], color=col, ls="-" if col == GREEN else ":", label=l if i == 0 else None)
        if col == GREEN:
            ax.axhspan(e[i] - w[i], e[i] + w[i], color=col, alpha=0.15)'''),('fig, ax = plt.subplots(figsize=(6, 3))','fig, ax = plt.subplots(figsize=(8, 3.6))'),
('ax.legend(fontsize=7)','ax.legend(fontsize=7, loc="center left", bbox_to_anchor=(1, 0.5))'))
sub('c102',('ax[1].set(ylabel="OEF", title="By hemisphere and network")\nax[1].legend()','ax[1].set(ylabel="OEF", title="By hemisphere and network", ylim=(0, 0.62))\nax[1].legend(loc="upper center")'))
# ---------------- Fig. 3
sub('c110',('''xlabel="CMRO2 change, semi (%)", ylabel="voxels")
    a_.legend()''','''xlabel="CMRO2 change, semi (%)", ylabel="voxels")
    e_ = 31 if s > 0 else 66
    a_.text(0.98, 0.6, f"discordant {100 * opposite(CC.bold, CC.semi)[m == s].mean():.1f}%\\npaper {e_} ± {0.1 * e_:.1f}%", transform=a_.transAxes, ha="right", fontsize=8)
    a_.legend()'''),
('median BOLD {np.median(b_[p]):.3f} and {np.median(b_[q]):.3f}%")','median BOLD {np.median(b_[p]):.3f} and {np.median(b_[q]):.3f}%; "\n          f"positive {within(100 * d[p].mean(), 31, 3.1)}, negative {within(100 * d[q].mean(), 66, 6.6)}")'))
sub('c125',('compare([(c_, t[c_][0]','_ = compare([(c_, t[c_][0]'))
put('c125',src('c125')+'''
fig, ax = plt.subplots(figsize=(7, 3))
for i, c_ in enumerate(t.columns[2:]):
    for r, col, dx in [("single", ORANGE, -0.15), ("voxelwise", BLUE, 0.15)]:
        y = t[t.baseline == r][c_]
        ax.plot(i + dx + np.linspace(-0.08, 0.08, 5), y, "o", ms=4, color=col, label=f"{r} baseline, five seeds" if i == 0 else None)
ax.axhspan(36, 44, color=GREY, alpha=0.35, label="paper 40% and tolerance")
ax.set_xticks(range(5), [c_.replace(") ", ")\\n").replace(" alone", "\\nalone") for c_ in t.columns[2:]], fontsize=8)
ax.set(ylabel="% discordant", ylim=(25, 50), title="Discordant share of all significant voxels")
ax.legend(fontsize=7, loc="upper right", ncol=3)
fig.tight_layout()
plt.show()''')
sub('c128',('    ax.axvline(np.median(v), color=col)','    ax.axvline(np.median(v), color=col)\n    e_ = 2.0 if s > 0 else 1.6\n    ax.axvspan(0.9 * e_, 1.1 * e_, color=col, alpha=0.2, label=f"paper {e_} and tolerance")'),('ax.legend()','ax.legend(fontsize=7)'))
sub('c147',('xlabel="CMRO2 change, semi (%)", ylabel="voxels")\n    a_.legend()','xlabel="CMRO2 change, semi (%)", ylabel="voxels")\n    a_.text(0.98, 0.6, f"discordant {100 * d[k].mean():.1f}%\\npaper 40 ± 4%", transform=a_.transAxes, ha="right", fontsize=8)\n    a_.legend()'))
# ---------------- Fig. 4
sub('c158',('''    """Voxel classes of Fig. 4 and the responses of each: sign of BOLD per task, concordance per task."""
''','''    """Voxel classes of Fig. 4 and the responses of each: sign of BOLD per task, concordance per task. `calc`: the subjects of the
    CALC mask and values, or "40, 30" for the mask of 40 with the values of 30."""
'''),('c = CC30 if calc == "30" else CC\n','c = CC if calc == "40" else CC30\n'),('for c_ in ("30", "40") for b_','for c_ in ("30", "40", "40, 30") for b_'),
('NAME4 = ["baseline", "seed", "CALC subjects",','NAME4 = ["baseline", "seed", "CALC mask, values",'))
t=src('c161'); t=t.replace('"CALC subjects"','"CALC mask, values"'); put('c161',t)
t=src('c164'); a=t.index('cls = F4[MAIN4][0]'); put('c164',t[:a]+'''for both, l in [(False, "MEM-positive and CALC-negative only, the reading of the outcome"), (True, "both directions")]:
    cls = F4["single", 0, "30", both][0]
    fig, ax = plt.subplots(2, 5, figsize=(11, 4.6))
    slices(ax, np.where(cls >= 0, cls, np.nan), plt.matplotlib.colors.ListedColormap(CO), -0.5, 2.5, zs=(-8, 2, 12, 20, 28, 34, 40, 46, 52, 60))
    fig.suptitle(f"Concordant only (green), mixed (orange), discordant only (purple); {l}")
    fig.tight_layout()
    plt.show()''')
# ---------------- Fig. 5
t=src('c187'); a=t.index('fig, ax = plt.subplots(1, 3'); put('c187',t[:a].replace('g = GR["single", 0, HOW[0]]','T5A = t\ng = GR["single", 0, HOW[0]]')+'''fig, ax = plt.subplots(1, 4, figsize=(14, 3.2), width_ratios=[1, 1, 1, 1.3])
for a_, p, u in zip(ax, ("cbf", "oef", "cbv"), ("ml/100g/min, as stored", "ratio", "%")):
    for x, col, n_ in zip(g, (GREEN, PURPLE, GREY), GN):
        x = x[(B40["cmro2"][x] <= 350) & (B40["oef"][x] <= 1)][::12]
        a_.plot(B40[p][x], B40["cmro2"][x], ".", ms=1.5, color=col, label=n_)
    a_.set(xlabel=f"CTRL {p.upper()} ({u})", ylim=(0, 360))
ax[0].set_ylabel("CTRL CMRO2 (umol/100g/min)")
ax[0].legend(markerscale=5, fontsize=7)
v = t[(t.seed == 0) & (t.baseline == "single") & (t.counting == HOW[0])]
for i, (q, b_) in enumerate([("r CBF", 0.288), ("r OEF", 0.63), ("r CBV", -0.09)]):
    for f, mk, dx in [("code's limits", "o", -0.1), ("all", "x", 0.15)]:
        for j, (n_, col) in enumerate(zip(GN, (GREEN, PURPLE, GREY))):
            ax[3].plot(i + dx + 0.05 * j, v[(v.voxels == f) & (v.group == n_)][q], mk, color=col)
    ax[3].plot([i - 0.35, i + 0.35], [b_, b_], "k-", lw=1)
ax[3].axhline(0, color="k", lw=0.5)
ax[3].plot([], [], "ko", label="with the code's limits (passes)")
ax[3].plot([], [], "kx", label="all voxels")
ax[3].plot([], [], "k-", label="bound")
ax[3].set_xticks(range(3), ["CBF", "OEF", "CBV"])
ax[3].set(ylabel="r with CMRO2", ylim=(-0.3, 1.15))
ax[3].legend(fontsize=7, loc="upper right")
fig.suptitle("Baseline CMRO2 against its parameters, every twelfth voxel within the code's limits (CMRO2 up to 350, OEF up to 1)")
fig.tight_layout()
plt.show()''')
sub('c203',('ok3 = {','T5B = t\nok3 = {'))
t=src('c206'); a=t.index('def ext_plot'); put('c206',t[:a]+'''def ext_plot(v, ok_, bins, xlabel, title, claim, base):
    """Values of both groups, and the difference of their medians against its permutations (claim's seed)."""
    fig, ax = plt.subplots(1, 2, figsize=(10, 3))
    q = [v[x][ok_(v[x])] for x in GR[base, 0, HOW[0]][:2]]
    for x, col, n_, ls in zip(q, (GREEN, PURPLE), GN, ("-", "--")):
        ax[0].hist(x, bins=bins, density=True, histtype="step", color=col, label=f"{n_}, median {np.median(x):.5f}")
        ax[0].axvline(np.median(x), color=col, ls=ls)
        print(n_, "outside the axes:", int(((x < bins[0]) | (x > bins[-1])).sum()))
    ax[0].set(xlabel=xlabel, ylabel="density", title=f"{base} baseline, joined lists (lines: medians)")
    ax[0].legend(fontsize=7)
    d, p, null = epp.perm_median(q[1], q[0], np.random.default_rng(seed(claim)), null=True)
    ax[1].hist(null, bins=50, color=GREY, label="labels shuffled")
    ax[1].axvline(d, color=PURPLE, lw=2, label=f"observed, P = {p:.4f}")
    ax[1].set(xlabel="difference of medians, discordant minus concordant", ylabel="permutations")
    ax[1].legend(fontsize=7)
    fig.suptitle(title)
    fig.tight_layout()
    plt.show()


TQ = t = external(Q, lambda x: x != 0, claim)
print("Susceptibility (ppm as stored), medians over voxels without zeros:")
print(t.round(5).to_string(index=False))
ext_plot(Q, lambda x: x != 0, np.linspace(-0.04, 0.04, 81), "susceptibility", "External QSM map, the reading of the outcome", claim, "voxelwise")''')
sub('c209',('"VENAT vein atlas at 2 mm (lines: medians)")','"VENAT vein atlas at 2 mm", claim, "single")'))
t=src('c211'); a=t.index('def corr_plot')
t=t[:a].replace('.to_dict())','.to_dict())\n    return t')+'''def reading_panel(a_, v, ec, ed):
    """r of both groups under every reading, with the paper's values and tolerances."""
    for i, (q, e, col) in enumerate([("r concordant", ec, GREEN), ("r discordant", ed, PURPLE)]):
        a_.axhspan(e[0] - e[1], e[0] + e[1], xmin=0.5 * i + 0.05, xmax=0.5 * i + 0.45, color=col, alpha=0.3)
        a_.plot(i + np.linspace(-0.25, 0.25, len(v)), v[q], "o", ms=4, color=col)
    a_.axhline(0, color="k", lw=0.5)
    a_.set_xticks([0, 1], ["concordant", "discordant"])
    a_.set(xlim=(-0.5, 1.5), ylim=(-0.7, 1.05), ylabel="r", title="every reading, claim's seed\\n(bands: paper and tolerance)")


def corr_plot(col, l, t, ec, ed):
    fig, ax = plt.subplots(1, 3, figsize=(11, 3.4))
    for a_, n_, c_, e in zip(ax, GN, (GREEN, PURPLE), (ec, ed)):
        v = TL["single", 0, "40", "none"][n_]
        a_.plot(v[::6, col], v[::6, 0], ".", ms=1.5, color=c_)
        a_.set(title=f"{n_}, r = {np.corrcoef(v[:, 0], v[:, col])[0, 1]:.2f} (paper {e[0]})", xlabel=f"{l} change (%)", xlim=(-30, 40), ylim=(-30, 40))
        print(n_, "voxels outside the axes:", int(((np.abs(v[:, col] - 5) > 35) | (np.abs(v[:, 0] - 5) > 35)).sum()), "of", len(v))
    ax[0].set_ylabel("CMRO2 change, semi (%)")
    reading_panel(ax[2], t[t.seed == 0], ec, ed)
    fig.suptitle("Every sixth voxel of both contrasts, computed maps")
    fig.tight_layout()
    plt.show()'''; put('c211',t)
put('c213','E_ = (0.87, 0.087), (0.48, 0.048)\ncorr_plot(1, "CBF", corr_table(1, *E_), *E_)')
put('c216','E_ = (-0.41, 0.041), (0.60, 0.06)\ncorr_plot(2, "OEF", corr_table(2, *E_), *E_)')
sub('c219',('fig, ax = plt.subplots(1, 2, figsize=(8, 3.4), sharey=True)','fig, ax = plt.subplots(1, 3, figsize=(11, 3.4))\nreading_panel(ax[2], t[t.seed == 0], (-0.07, 0.05), (-0.46, 0.046))'),
('a_.set(title=n_,','a_.set(title=f"{n_}, r = {np.corrcoef(own[m & x], m10[m & x])[0, 1]:.2f} (paper {-0.07 if n_ == \'concordant\' else -0.46})",'),
('GN, (GREEN, PURPLE)):\n    a_.plot(own','GN[:2], (GREEN, PURPLE)):\n    a_.plot(own'))
# ---------------- stored maps
sub('c227b',('''    for v_, ok2, claim in [(Q, lambda x: x != 0, "fig5c-external-qsm"), (VD, lambda x: x >= 0, "fig5c-external-venous-density")]:
        d, p = epp.perm_median(v_[g[1]][ok2(v_[g[1]])], v_[g[0]][ok2(v_[g[0]])], np.random.default_rng(seed(claim)))
        add(claim, "difference of medians", d)
        add(claim, "P", p)''','''    for v_, ok2, claim in [(Q, lambda x: x != 0, "fig5c-external-qsm"), (VD, lambda x: x >= 0, "fig5c-external-venous-density")]:
        for base in READ:
            g2 = groups(base, 0, HOW[0])
            d, p = epp.perm_median(v_[g2[1]][ok2(v_[g2[1]])], v_[g2[0]][ok2(v_[g2[0]])], np.random.default_rng(seed(claim)))
            add(claim, f"{base}, difference of medians", d)
            add(claim, f"{base}, P", p)'''),
('add(f"fig5-baseline-regression-{name}", f"{base}, {h}, {sc}: of 5 in tolerance", sum(within(z, *e) == "in" for z, e in zip(v, exp)), 5, 0)',
 '''add(f"fig5-baseline-regression-{name}", f"{base}, {h}, {sc}: of 5 in tolerance", sum(within(z, *e) == "in" for z, e in zip(v, exp)), 5, 0)
                    if base == "single" and h == HOW[0] and sc == "1/0.75":
                        for l_, z, e in zip(("R2", "intercept", "b OEF", "b CBF", "b CBV"), v, exp):
                            add(f"fig5-baseline-regression-{name}", f"{base}, {h}, {sc}: {l_}", z, *e)'''),
('CC, CC30, MC, DIS, M8_ = keep_\n','STO = dict(CC=CC, CC30=CC30, MC=MC)                  # kept for the next cell\nCC, CC30, MC, DIS, M8_ = keep_\n'),
('ax.bar(i + 0.2, pick.stored, 0.38, color=GREY, label="stored maps (none for CALC-REST)")','ax.bar(i + 0.2, pick.stored.where(~pick.quantity.str.startswith("CALC-REST")), 0.38, color=GREY, label="stored maps (the dataset has none for CALC-REST)")'),
('\nprint(f"\\nnotebook time: {(time.time() - started) / 60:.1f} min")',''))
new('c227c','c227d','code','''
# Fig. 5d and the task regressions with the classes from one version of the maps and the changes from the other
COM = dict(CC=CC, CC30=CC30, MC=MC)


def task_lists2(cl, ch, r, k, calc, filt):
    """task_lists with the concordance classes from the maps `cl` and the CMRO2 and OEF changes from the maps `ch`."""
    out = {"concordant": [], "discordant": []}
    for con, n_, m in [("CALC", "CC" if calc == "40" else "CC30", MASKS["CC", r, k]), ("MEM", "MC", MASKS["MC", r, k])]:
        d, x = opposite(cl[n_].bold, cl[n_].semi), ch[n_]
        ok_ = (B40["cmro2"] <= 300) & (B40["oef"] <= 1) & (x.cbf != 0) & (x.semi != 0) & (x.oef != 0)
        for g_, q in [("concordant", ~d), ("discordant", d)]:
            j = np.flatnonzero((m != 0) & q & (ok_ if filt == "both" or (filt == "MEM only" and con == "MEM") else True))
            out[g_].append(np.column_stack([x.semi[j], x.cbf[j], x.oef[j]]))
    return {g_: np.concatenate(v).astype(float) for g_, v in out.items()}


VERS = {"computed classes, computed changes (main)": (COM, COM), "stored classes, stored changes": (STO, STO),
        "computed classes, stored changes": (COM, STO), "stored classes, computed changes": (STO, COM)}
EXPD = {"CBF": [(0.87, 0.087), (0.48, 0.048)], "OEF": [(-0.41, 0.041), (0.60, 0.06)], "CBV": [(-0.07, 0.05), (-0.46, 0.046)]}
rows, reg2 = [], []
for l, (cl, ch) in VERS.items():
    for r in READ:
        for c_ in ("40", "30"):
            for f in ("none", "both", "MEM only"):
                v = task_lists2(cl, ch, r, 0, c_, f)
                for p, col in [("CBF", 1), ("OEF", 2)]:
                    a_, b_ = [np.corrcoef(v[n_][:, 0], v[n_][:, col])[0, 1] for n_ in GN[:2]]
                    rows.append([l, p, r, c_, f, a_, b_, within(a_, *EXPD[p][0]), within(b_, *EXPD[p][1])])
                for n_ in GN[:2]:
                    q = epp.regress(v[n_][:, 0], v[n_][:, [2, 1]], ["OEF", "CBF"])
                    w = [q["r2"], q["share"]["CBF"], q["share"]["OEF"], q["b0"], q["b"]["OEF"], q["b"]["CBF"]]
                    reg2.append([l, n_, r, c_, f, q["df"][1], *w, sum(within(z, *e) == "in" for z, e in zip(w, TASKEXP[n_]))])
        d, m = opposite(cl["CC"].bold, cl["CC"].semi), MASKS["CC", r, 0] != 0
        mt = nmed(ch["CC"].s["semi"][[P40.index(s) for s in P10]])
        for f in ("none", "both"):
            k = m & np.isfinite(own) & np.isfinite(mt)
            if f == "both":
                k &= (B40["cmro2"] <= 300) & (B40["oef"] <= 1) & (own != 0) & (mt != 0)
            a_, b_ = [np.corrcoef(mt[k & x], own[k & x])[0, 1] for x in (~d, d)]
            rows.append([l, "CBV", r, "10", f, a_, b_, within(a_, *EXPD["CBV"][0]), within(b_, *EXPD["CBV"][1])])
V5 = pd.DataFrame(rows, columns=["maps", "with", "baseline", "CALC subjects", "filter", "r concordant", "r discordant", "conc.", "disc."])
V5["both in"] = (V5["conc."] == "in") & (V5["disc."] == "in")
print("Fig. 5d, r of the CMRO2 change with the change of CBF, OEF and CBV (claim's seed). Paper: CBF 0.87 and 0.48, OEF -0.41 and 0.60, CBV -0.07 and -0.46")
for p in ("CBF", "OEF", "CBV"):
    print(f"\\n{p}, single baseline:")
    print(V5[(V5["with"] == p) & (V5.baseline == "single")].drop(columns=["with", "baseline"]).round(3).to_string(index=False))
print("\\nreadings with both values within tolerance, both baselines:")
print(V5.groupby(["maps", "with"], sort=False)["both in"].agg(["sum", "count"]).unstack().to_string())
fl = V5[(V5["with"] != "CBV")].pivot_table(index=["maps", "baseline", "CALC subjects", "filter"], columns="with", values="both in", aggfunc="first").astype(bool)
print("readings in which CBF and OEF are both within tolerance at once:", int((fl.CBF & fl.OEF).sum()), "of", len(fl))
R5 = pd.DataFrame(reg2, columns=["maps", "voxels", "baseline", "CALC subjects", "filter", "residual df", "R2", "% CBF", "% OEF", "intercept", "b OEF", "b CBF", "of 6 in tolerance"])
print("\\nTask regressions, single baseline. Paper, concordant: 0.86, 87, 16, 2.6, 0.83, 0.86; discordant: 0.84, 42, 58, 1.2, 1.1, 0.88")
print(R5[R5.baseline == "single"].drop(columns="baseline").to_string(index=False, float_format=lambda x: f"{x:.3g}"))
print("\\nlargest number of the six values within tolerance under one reading:")
print(R5.groupby(["maps", "voxels"], sort=False)["of 6 in tolerance"].max().unstack().to_string())
fig, ax = plt.subplots(1, 3, figsize=(12, 3.5), sharey=True)
for a_, p in zip(ax, ("CBF", "OEF", "CBV")):
    for i, (e, col) in enumerate(zip(EXPD[p], (GREEN, PURPLE))):
        a_.axhspan(e[0] - e[1], e[0] + e[1], xmin=0.5 * i + 0.02, xmax=0.5 * i + 0.48, color=col, alpha=0.25)
    for j, (l, mk) in enumerate(zip(list(VERS)[:3], ("o", "s", "^"))):
        v = V5[(V5["with"] == p) & (V5.maps == l)]
        for i, (q, col) in enumerate([("r concordant", GREEN), ("r discordant", PURPLE)]):
            a_.plot(i - 0.27 + 0.27 * j + np.linspace(-0.08, 0.08, len(v)), v[q], mk, ms=4, color=col, mfc=col if j == 0 else "none")
        a_.plot([], [], "k" + mk, mfc="k" if j == 0 else "none", label=l)
    a_.axhline(0, color="k", lw=0.5)
    a_.set_xticks([0, 1], ["concordant", "discordant"])
    a_.set(title=f"CMRO2 with {p}", xlim=(-0.5, 1.5), ylim=(-0.7, 1.25))
ax[0].set_ylabel("r of the task changes")
ax[0].legend(fontsize=6.5, loc="upper left")
fig.suptitle("Fig. 5d by the source of the maps: every reading at the claim's seed (bands: paper and tolerance)")
fig.tight_layout()
plt.show()
''')
new('c227d','c227e','markdown','TODO 5d')
new('c227e','c227f','code','''
# sub-p067 has no preprocessed BOLD. Its BOLD change in the results of 40 subjects follows from its stored semi-quantitative R2'.
class Swap(Con):
    """CALC against CTRL over `subs`, with sub-p067's change taken from its raw BOLD (aligned here) where `raw` is set."""

    def __init__(self, subs, raw):
        super().__init__("calccontrol", subs)
        if raw:
            i, m, h_ = subs.index("p067"), S["p067"]["mni"], S["p067"]
            b = m["rawbold", "calccontrol"].astype(float)
            o, c = epp.semi(m["control", "R2prime"], b, m["calc", "cbv"], m["calc", "cbf"], np.ones(G.n, bool), h_["hct"], h_["o2"])
            b = np.where(m["rawmed", "control"] < 0.1 * np.median(m["rawmed", "control"]), np.nan, b)
            self.s["bold"][i], self.s["semi"][i] = b, pct(c, m["control", "cmro2"])
            self.s["oef"][i] = pct(o, m["control", "oef"])
            for k in ("bold", "semi", "oef"):
                setattr(self, k, nmed(self.s[k]))


rows = []
for l, c in [("as in the main analysis", CC), ("its change from the raw BOLD", Swap(P40, True)), ("without sub-p067 (39)", Swap([s for s in P40 if s != "p067"], False))]:
    for r in READ:
        m = MASKS["CC", r, 0]
        if r == "voxelwise" and c is not CC:
            m = clusters(G, epp.PLS(np.nan_to_num(c.s["bold"]), np.random.default_rng(seed("fig2a-pls-first-latent-variable"))).bsr, 2, 30)
        a_, b_, p, q = shares(m, c)
        rows.append([l, r, p, q, a_, b_, within(a_, 31, 3.1), within(b_, 66, 6.6), np.nanmedian(c.bold[m == 1]), np.nanmedian(c.bold[m == -1]), np.median(c.full[m == -1]), np.median(c.semi[m == -1])])
P67 = pd.DataFrame(rows, columns=["sub-p067", "baseline", "positive", "negative", "% discordant pos", "% discordant neg", "pos.", "neg.", "BOLD % pos", "BOLD % neg", "CMRO2 % neg, full", "CMRO2 % neg, semi"])
print("Discordant shares of CALC against CTRL (paper 31 and 66%) and medians in the masks, by how sub-p067 enters (its r of raw and implied change over grey matter: "
      f"{S['p067']['raw']['r_change']:.2f}):")
print(P67.round(3).to_string(index=False))
fig, ax = plt.subplots(figsize=(7, 3))
for i, (q, e, col) in enumerate([("% discordant pos", 31, ORANGE), ("% discordant neg", 66, BLUE)]):
    ax.bar(np.arange(6) + 0.4 * i - 0.2, P67[q], 0.38, color=col, label=("positive" if i == 0 else "negative") + " BOLD")
    ax.axhspan(0.9 * e, 1.1 * e, color=col, alpha=0.2)
ax.set_xticks(range(6), [f"{b}\\n{a}" for a, b in zip(P67["baseline"], P67["sub-p067"].str.replace("its change from the ", "from ").str.replace("as in the main analysis", "main").str.replace(" sub-p067", ""))], fontsize=7)
ax.set(ylabel="% discordant", ylim=(0, 100), title="Discordant shares by how sub-p067 enters (bands: paper and tolerance)")
ax.legend(fontsize=7, ncol=2)
fig.tight_layout()
plt.show()
''')
new('c227f','c227g','markdown','TODO p067')
new('c227g','c227h','code','''
# One rule for claims whose criterion lists several readings: the best outcome that any listed reading gives, at the claim's own seed.
ORD = ["not reproduced", "partially reproduced", "reproduced"]
sz_ = "code: 1,200 and 1,000 cubic mm"
U = []                                # claim, seed, reading, is it the single reading of the code, outcome
add_ = lambda claim, k, reading, code, o: U.append([claim, k, reading, bool(code), ORD[int(o)]])
for (r, k, sz, sg, f), d in CT.items():
    if sg == -1:
        up = CT[r, k, sz, 1, f]
        add_("fig2d-cmro2-in-clusters", k, f"{r}, {sz}, {f}", r == "single" and sz == sz_ and f == "fused",
             int(len(up) > 0 and 45 <= 100 * (up["95% CI"] == "rise").mean() <= 55) + int(len(d) > 0 and (d["95% CI"] == "fall").sum() == 0))
        if sz == sz_ and f == "as found":
            add_("fig2d-auditory-clusters-opposed", k, r, r == "single", min(2, sum(q.low > 0 for _, q in pick_aud[r, k])))
for (r, k, c_, b_), (cls, pos, neg, _) in F4.items():
    l, code = f"{r}, CALC {c_}, {'both directions' if b_ else 'one direction'}", r == "single" and c_ == "30" and b_
    n_ = np.bincount(cls[cls >= 0], minlength=3)
    p = 100 * n_ / n_.sum()
    add_("fig4a-voxel-classes", k, l, code, 2 if all(within(x, e, 0.1 * e) == "in" for x, e in zip(p[[1, 0, 2]], (48, 35, 18))) else p[1] > p[0] > p[2])
    q = [np.bincount(G.net[(cls == i) & (G.net > 0)], minlength=7).argmax() for i in range(3)]
    add_("fig4b-voxel-class-location", k, l, code, max(0, (q[0] == 6) + (q[1] == 6) + (q[2] == 4) - 1))
    x, _ = mixed(cls, pos, neg)
    rise = x[2] > 0 and x[5] > 0 and x[8] < 0.05 and x[11] < 0.05
    if c_ != "40":                    # the criterion takes the change over 30 subjects; the mask may be that of 40
        add_("fig4b-mixed-voxels-cmro2-rises", k, l, code, rise * (1 + (abs(x[5] - x[2]) <= 0.1 * max(x[5], x[2]))))
for (r, k, h, f, sc, n_), q in REG5.items():
    v, exp = [q["r2"], q["b0"], q["b"]["OEF"], q["b"]["CBF"], q["b"]["CBV"]], E1 if n_ == "concordant" else E2
    i_ = [within(z, *e) == "in" for z, e in zip(v, exp)]
    add_(f"fig5-baseline-regression-{n_}", k, f"{r}, {h}, {f}, {sc}", r == "single" and h == HOW[0] and f != "all" and sc == "1/0.75", 2 if all(i_) else i_[0] and i_[2] and i_[3])
for (r, k, h), g in GR.items():
    n_ = np.array([len(x) for x in g])
    p = 100 * n_[[1, 0, 2]] / n_.sum()
    add_("fig5a-task-involved-shares", k, f"{r}, {h}", r == "single" and h == HOW[0], 2 * all(within(x, e, 0.1 * e) == "in" for x, e in zip(p, (22, 32, 46))))
for key, v in T5A.groupby(["baseline", "seed", "counting", "voxels"]):
    r, k, h, f = key
    w = v[["ok CBF", "ok OEF", "ok CBV"]].all().sum()
    add_("fig5a-baseline-correlations", k, f"{r}, {h}, {f}", r == "single" and h == HOW[0] and f != "all", max(0, w - 1))
for v in TQ.itertuples():
    add_("fig5c-external-qsm", v.seed, f"{v.baseline}, {v.counting}", v.baseline == "single" and v.counting == HOW[0], 0 if v.difference >= 0 else 2 * (v.p < 0.001) or v.p < 0.05)
for v in T5B.to_dict("records"):
    for st in ("median", "mean"):
        i_ = [within(v[f"{p.upper()} {st} %"], e, q) == "in" for p, e, q in EX]
        sgn = v["CBF median %"] < 0 and v["OEF median %"] < 0 and v["CBV median %"] > 0 and max(v["CBF p"], v["OEF p"], v["CBV p"]) < 0.001
        add_("fig5b-baseline-differences", v["seed"], f"{v['baseline']}, {v['counting']}, {st}", v["baseline"] == "single" and v["counting"] == HOW[0] and st == "median", sgn * (1 + all(i_)))
U = pd.DataFrame(U, columns=["claim", "seed", "reading", "code", "outcome"])
U["o"] = U.outcome.map(ORD.index)
REC = {"fig2d-cmro2-in-clusters": 1, "fig2d-auditory-clusters-opposed": 1, "fig4a-voxel-classes": 2, "fig4b-voxel-class-location": 1, "fig4b-mixed-voxels-cmro2-rises": 1,
       "fig5a-task-involved-shares": 2, "fig5a-baseline-correlations": 2, "fig5-baseline-regression-concordant": 2, "fig5-baseline-regression-discordant": 2,
       "fig5b-baseline-differences": 1, "fig5c-external-qsm": 1}
rows = []
for c_, o in REC.items():
    u = U[U.claim == c_]
    best = u.groupby("seed").o.max()
    u0 = u[u.seed == 0]
    rows.append([c_, ORD[o], ORD[best[0]], f"{(u0.o == best[0]).sum()} of {len(u0)}", " ".join("npr"[x] for x in best), ORD[u0[u0.code].o.iloc[0]], "differs" if best[0] != o else ""])
RULE = pd.DataFrame(rows, columns=["claim", "recorded", "any listed reading", "readings that give it", "seeds 0 to 4", "the code's reading alone", "recorded against rule"])
print("Outcome at the claim's seed if any listed reading may pass (the protocol's rule), and if only the code's reading counts (r, p, n: reproduced, partially, not):")
print(RULE.to_string(index=False))
for c_ in RULE[RULE["recorded against rule"] != ""].claim:
    u = U[(U.claim == c_)]
    b = u[u.seed == 0].o.max()
    print(f"\\n{c_}, readings that give '{ORD[b]}' at the claim's seed, and their outcome under seeds 0 to 4:")
    for l in u[(u.seed == 0) & (u.o == b)].reading:
        print("  ", l, " ", " ".join("npr"[x] for x in u[u.reading == l].sort_values("seed").o))
fig, ax = plt.subplots(figsize=(9, 3.8))
y = np.arange(len(RULE))[::-1]
for q, mk, col, dx, l in [("recorded", "s", "k", 0.2, "recorded (verified in round 2)"), ("any listed reading", "o", ORANGE, 0, "any listed reading may pass"), ("the code's reading alone", "^", BLUE, -0.2, "the code's reading alone")]:
    ax.plot(RULE[q].map(ORD.index), y + dx, mk, color=col, label=l)
ax.set_yticks(y, RULE.claim, fontsize=7)
ax.set_xticks(range(3), ORD)
ax.set(xlim=(-0.3, 3.6), title="Outcomes under one rule for the readings, claim's seed")
ax.legend(fontsize=7, loc="center right")
ax.grid(axis="y", lw=0.3)
fig.tight_layout()
plt.show()
print(f"\\nnotebook time: {(time.time() - started) / 60:.1f} min")
''')
new('c227h','c227i','markdown','TODO rule')
sub('c074',('pick = {(r, k)','pick_aud = {(r, k)'),('for x, _ in pick[r, 0]','for x, _ in pick_aud[r, 0]'),('for _, e in pick[r, k]','for _, e in pick_aud[r, k]'))
E
cat > $TMPDIR/d/run.py <<'E'
# dev runner: python run.py [ids...]; no ids = all code cells
import sys,os,io,json,time,hashlib,pickle,contextlib,traceback
R='entries/epp-2025/'; sys.path.insert(0,R)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np, epp
D=os.path.dirname(os.path.abspath(__file__)); os.makedirs(D+'/png',exist_ok=True); os.makedirs(D+'/cache',exist_ok=True)
_P=epp.PLS
def PLS(x,rng,*a):
    h=hashlib.md5(np.ascontiguousarray(x).tobytes()+repr((x.dtype,x.shape,rng.bit_generator.state,a)).encode()).hexdigest(); f=f'{D}/cache/{h}.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    p=_P(x,rng,*a); pickle.dump(p,open(f,'wb'),4); return p
epp.PLS=PLS
S_=pickle.load(open(D+'/../w/S.pkl','rb')); R_=pickle.load(open(D+'/../w/R.pkl','rb'))
epp.load_all=lambda g:S_; epp.load_replications=lambda g,k=1:R_
BASE=set('c001 c002 c035 c042 c102 c107 c089 c145 c158 c181 c189'.split())
want=set(sys.argv[1:]); cur=None; n=0
def show():
    global n
    for f in plt.get_fignums(): plt.figure(f).savefig(f'{D}/png/{cur}_{n}.png',dpi=75); n+=1
    plt.close('all')
plt.show=show
g={'__name__':'__main__'}; out={}
nb=json.load(open(R+'reproduce_epp_2025.ipynb'))
for c in nb['cells']:
    i=c['id']
    if c['cell_type']!='code' or (want and i not in want and i not in BASE): continue
    cur,n=i,0; b=io.StringIO(); t=time.time(); err=None
    try:
        with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),i,'exec'),g); show()
    except Exception: err=traceback.format_exc()[-900:]
    dt=time.time()-t; open(f'{D}/png/{i}.txt','w').write(b.getvalue())
    if dt>8 or err: print(i,round(dt,1),'s',err or '',flush=True)
    if err and i in BASE: break
E
cd $TMPDIR/d && python3 edit_nb.py && export OPENBLAS_NUM_THREADS=4 && time executed/epp-2025/.venv/bin/python run.py; date -u
```

```
c002 1.2 s Traceback (most recent call last):
  File "/tmp/claude-1001/d/run.py", line 28, in <module>
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),i,'exec'),g); show()
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c002", line 75, in <module>
  File "/tmp/claude-1001/d/run.py", line 10, in PLS
    p=_P(x,rng,*a); pickle.dump(p,open(f,'wb'),4); return p
                    ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
_pickle.PicklingError: Can't pickle <class 'epp.PLS'>: it's not the same object as epp.PLS


real	0m6.696s
user	0m5.488s
sys	0m1.161s
Sat Jan  2 07:46:18 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
t=open('run.py').read()
t=t.replace("p=_P(x,rng,*a); pickle","import types; p=types.SimpleNamespace(**_P(x,rng,*a).__dict__); pickle")
open('run.py','w').write(t)
t=open('edit_nb.py').read().replace("; open(R+P,'a').write('\\n')",""); open('edit_nb.py','w').write(t)
E
python3 edit_nb.py; rm -f cache/*; export OPENBLAS_NUM_THREADS=4; time executed/epp-2025/.venv/bin/python run.py; date -u
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected: 'cache/*'

Claude Code can't follow the directory changes in this command, so it can't tell what that target would remove. This requires explicit approval and cannot be auto-allowed by permission rules.

To let the check see what would be removed, name the folder's whole path in the rm command, keep any wildcard, and leave out the cd. Dangerous rm operation on 'cache/*': Claude Code can't follow the directory changes in this command, so it can't tell what that would remove
```

**Agent**

The cleanup of my own scratch cache was blocked because deleting files needs an approval nobody can give here. I don't need the deletion: I'll leave those files and use a new cache folder.

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
t=open('run.py').read()
t=t.replace("p=_P(x,rng,*a); pickle","import types; p=types.SimpleNamespace(**_P(x,rng,*a).__dict__); pickle").replace("/cache","/cache2")
open('run.py','w').write(t)
t=open('edit_nb.py').read().replace("; open(R+P,'a').write('\\n')",""); open('edit_nb.py','w').write(t)
E
python3 edit_nb.py; export OPENBLAS_NUM_THREADS=4; time executed/epp-2025/.venv/bin/python run.py; date -u
```

```
c002 19.0 s 
c017 37.7 s 
c033 11.3 s 
c093 9.3 s 
c096 25.1 s 
c179 8.2 s 
c206 20.8 s 
c209 79.2 s 
c227b 14.1 s 

real	4m56.930s
user	6m20.228s
sys	0m25.646s
Sat Jan  2 07:51:27 UTC 2027
Shell cwd was reset to
```

**Agent**

Every cell ran without an error. These are the new outputs:

**Agent calls Bash**

```bash
cd $TMPDIR/d/png; for i in c011 c014 c021b2 c040; do echo "=== $i"; tail -n 75 $i.txt | cut -c1-260; done
```

```
=== c011
OEF file against the OEF implied by the same subject's CMRO2 and CBF files:
 sub condition  r_OEF_with_implied  median_OEF_file  median_implied  median_CBV_file
r070   control               1.000            0.503           0.503            3.713
r070      calc               1.000            0.500           0.500            3.718
r071   control               1.000            0.491           0.491            3.731
r071      calc               1.000            0.509           0.509            3.764
r072   control               1.000            0.475           0.475            3.705
r072      calc               1.000            0.477           0.477            3.708
r073   control               1.000            0.665           0.665            3.759
r073      calc               0.477            0.564           0.671            3.751
r074   control              -0.335            3.892           0.568            3.718
r074      calc               1.000            0.569           0.569            3.687
r075   control               1.000            0.474           0.474            3.682
r075      calc               1.000            0.460           0.460            3.710
r076   control               0.139            0.512           0.410            4.539
r076      calc               0.125            0.511           0.425            4.461
r077   control               0.566            0.467           0.458            4.530
r077      calc               0.571            0.464           0.456            4.524
r078   control               0.757            0.464           0.459            3.946
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/d/png; for i in c227d c227f c227h; do echo "=== $i"; cut -c1-300 $i.txt; done; grep -A3 "low-signal" c110.txt; grep -n "qsm\|fig5-baseline-regression" c227b.txt | cut -c1-200
```

```
=== c227d
Fig. 5d, r of the CMRO2 change with the change of CBF, OEF and CBV (claim's seed). Paper: CBF 0.87 and 0.48, OEF -0.41 and 0.60, CBV -0.07 and -0.46

CBF, single baseline:
                                     maps CALC subjects   filter  r concordant  r discordant conc. disc.  both in
computed classes, computed changes (main)            40     none         0.745         0.133   OUT   OUT    False
computed classes, computed changes (main)            40     both         0.749         0.140   OUT   OUT    False
computed classes, computed changes (main)            40 MEM only         0.745         0.133   OUT   OUT    False
computed classes, computed changes (main)            30     none         0.729         0.151   OUT   OUT    False
computed classes, computed changes (main)            30     both         0.734         0.156   OUT   OUT    False
computed classes, computed changes (main)            30 MEM only         0.729         0.151   OUT   OUT    False
           stored classes, stored changes            40     none         0.898         0.491    in    in     True
           stored classes, stored changes            40     both         0.900         0.535    in   OUT    False
           stored classes, stored changes            40 MEM only         0.898         0.491    in    in     True
           stored classes, stored changes            30     none         0.912         0.571    in   OUT    False
           stored classes, stored changes            30     both         0.915         0.601    in   OUT    False
           stored classes, stored changes            30 MEM only         0.912         0.571    in   OUT    False
         computed classes, stored changes            40     none         0.887         0.548    in   OUT    False
         computed classes, stored changes            40     both         0.893         0.578    in   OUT    False
         computed classes, stored changes            40 MEM only         0.887         0.548    in   OUT    
[... 207 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/d/png; for i in c161 c164 c176 c179; do echo "=== $i"; cut -c1-210 $i.txt | awk 'NR<4 || /40, 30/ && / 0 /{print} /^[a-z ]*only|^paper|largest/{print}' ; done; cat c206.txt c071.txt | tail -60; tail -5 c047.txt c017.txt c026.txt
```

```
Exit code 1
=== c161
paper: 35% concordant only (1,410), 48% mixed (1,943), 18% discordant only (723)
paper: 35% concordant only (1,410), 48% mixed (1,943), 18% discordant only (723)
 baseline  seed CALC mask, values  both directions  n conc  n mixed  n disc  % conc  % mixed  % disc  of 3 in tolerance
   single     0                30             True    1221     1736     722    33.2     47.2    19.6                  3
   single     0            40, 30             True    1365     1941     745    33.7     47.9    18.4                  3
   single     0            40, 30            False     357      818      67    28.7     65.9     5.4                  0
voxelwise     0            40, 30             True    1272     1766     695    34.1     47.3    18.6                  3
voxelwise     0            40, 30            False     334      750      54    29.3     65.9     4.7                  0
mixed the largest and discordant only the smallest class, number of seeds of 5:
=== c164
concordant only  {'VIS': 371, 'SMN': 0, 'DAN': 501, 'VAN': 4, 'FPN': 77, 'DMN': 254} ; % in DMN 21 , in VAN 0
concordant only  {'VIS': 371, 'SMN': 0, 'DAN': 501, 'VAN': 4, 'FPN': 77, 'DMN': 254} ; % in DMN 21 , in VAN 0
mixed            {'VIS': 329, 'SMN': 0, 'DAN': 549, 'VAN': 5, 'FPN': 178, 'DMN': 658} ; % in DMN 38 , in VAN 0
discordant only  {'VIS': 36, 'SMN': 0, 'DAN': 516, 'VAN': 0, 'FPN': 130, 'DMN': 35} ; % in DMN 5 , in VAN 0
discordant only  {'VIS': 36, 'SMN': 0, 'DAN': 516, 'VAN': 0, 'FPN': 130, 'DMN': 35} ; % in DMN 5 , in VAN 0
largest network of each class:
   single     0            40, 30             True             DAN   DMN             DAN               1
   single     0            40, 30            False             DMN   DMN             DMN               2
[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
t=open('code_edits.py').read()
a='max(0, (q[0] == 6) + (q[1] == 6) + (q[2] == 4) - 1)'; assert a in t
t=t.replace(a,'max(0, int(q[0] == 6) + int(q[1] == 6) + int(q[2] == 4) - 1)')
open('code_edits.py','w').write(t)
E
python3 edit_nb.py
cat > mont.py <<'E'
import sys; from PIL import Image
out,w,*f=sys.argv[1:]; w=int(w); im=[Image.open(x).convert('RGB') for x in f]
im=[i.resize((w,int(i.height*w/i.width))) for i in im]; c=2; col=[0]*c; pos=[]
for i in im: k=col.index(min(col)); pos.append((k*w,col[k])); col[k]+=i.height+8
o=Image.new('RGB',(c*w,max(col)),'white'); [o.paste(i,p) for i,p in zip(im,pos)]; o.save(out)
E
PY=executed/epp-2025/.venv/bin/python; cd png; ls | grep png | tr '\n' ' '
$PY ../mont.py ../a1.png 800 c011_0.png c014_0.png c017_0.png c021b2_0.png c023_0.png c026_0.png c037_0.png c040_0.png
$PY ../mont.py ../a2.png 800 c044_0.png c047_0.png c053_0.png c056_0.png c056_1.png c059_0.png c062_0.png c065_0.png c077_1.png c083_0.png
$PY ../mont.py ../a3.png 800 c068_0.png c071_0.png c074_0.png c074_1.png c093_0.png c102_0.png c110_0.png c125_0.png
$PY ../mont.py ../a4.png 800 c128_0.png c147_0.png c164_0.png c164_1.png c187_0.png c206_0.png c209_0.png c213_0.png
$PY ../mont.py ../a5.png 800 c216_0.png c219_0.png c227b_0.png c227d_0.png c227f_0.png c227h_0.png
```

```
c008_0.png c011_0.png c014_0.png c017_0.png c020_0.png c021b2_0.png c021b_0.png c023_0.png c026_0.png c030_0.png c033_0.png c037_0.png c040_0.png c042c_0.png c044_0.png c047_0.png c050_0.png c053_0.png c056_0.png c056_1.png c059_0.png c062_0.png c065_0.png c068_0.png c071_0.png c074_0.png c074_1.png c077_0.png c077_1.png c080_0.png c083_0.png c086_0.png c089_0.png c093_0.png c096_0.png c099_0.png c102_0.png c105_0.png c110_0.png c113_0.png c116_0.png c119_0.png c122_0.png c125_0.png c128_0.png c131_0.png c134_0.png c137_0.png c140_0.png c143_0.png c147_0.png c150_0.png c153_0.png c156_0.png c161_0.png c164_0.png c164_1.png c167_0.png c170_0.png c173_0.png c176_0.png c179_0.png c184_0.png c187_0.png c191_0.png c194_0.png c197_0.png c200_0.png c203_0.png c206_0.png c209_0.png c213_0.png c216_0.png c219_0.png c223_0.png c226_0.png c227b_0.png c227d_0.png c227f_0.png c227h_0.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/a1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/a2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/a3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/a4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/a5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
t=open('code_edits.py').read()
def R(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
R('''title="Each subject\\'s median over the mask (%)\\n(orange: over subjects; green: group map, the value tested)")''','''title="Each subject\\'s median over the mask (%)")''',2)
R('''np.median(CC.full[k])], "D", color=GREEN)\'''','''np.median(CC.full[k])], "D", color=GREEN, label="median of the group map (tested)")\\nax[1].plot([], [], color=ORANGE, lw=2, label="median over subjects")\\nax[1].legend(fontsize=7)\'''')
R('''np.median(CC.full[k])], "D", color=GREEN)\\n\'''','''np.median(CC.full[k])], "D", color=GREEN, label="median of the group map (tested)")\\nax[1].plot([], [], color=ORANGE, lw=2, label="median over subjects")\\nax[1].legend(fontsize=7)\\n\'''')
t+='''
for i in ("c037", "c040"):
    sub(i, ("ax[1].set_ylim(-50, 60)", "ax[1].set_ylim(-20, 30)"))
'''
R('discordant {100 * opposite(CC.bold, CC.semi)[m == s].mean():.1f}%','discordant {shares(m, CC)[0 if s > 0 else 1]:.1f}%')
R('ax.axhspan(-1, 1, color=GREY, alpha=0.3, label="near zero")\nax.axhline(0, color="k", lw=0.7)\nax.set_xticks(range(3), v["FWE','ax.axhspan(-1, 1, color=GREY, alpha=0.3, label="near zero", zorder=0)\nax.axhline(0, color="k", lw=0.7)\nax.set_xticks(range(3), v["FWE')
R('ylim=(-0.3, 1.15))','ylim=(-0.3, 1.5))')
R('ylim=(-0.7, 1.25))','ylim=(-0.7, 1.5))')
R('fig, ax = plt.subplots(2, 5, figsize=(11, 5))\nfor row, r in zip(ax, READ):','fig, ax = plt.subplots(2, 5, figsize=(12, 4.6))\nfor row, r in zip(ax, READ):')
R('        a_.set_ylim(25, 80)\n    row[0].text(0, 27, r, color="w", fontsize=8)','        a_.set(xlim=(5, 86), ylim=(35, 75))        # the part of the slice around auditory cortex\n    row[0].text(7, 36, r, color="w", fontsize=8)')
R('zs=sorted(zs))\n    for a_ in row:','zs=[int(z_) for z_ in sorted(zs)])\n    for a_ in row:')
open('code_edits.py','w').write(t)
t=open('run.py').read()
open('run.py','w').write(t)
E
python3 edit_nb.py
cd png; for i in c167 c170 c173; do head -3 $i.txt | cut -c1-230; awk '$2==0' $i.txt | cut -c1-260; done; awk '$2!=0 && /40, 30/' c161.txt; sed -n '/mixed the largest/,$p' c161.txt; awk '/ 30 /' c176.txt
```

```
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
  File "<stdin>", line 4, in R
AssertionError: (0, 'title="Each subject\\\'s median over the mask (%)\\n(orange: over subjects; green: ')
 baseline  seed CALC mask, values  both directions  CBF pos  CMRO2 pos  n pos, voxels  n pos, medians  CBF neg  CMRO2 neg  n neg, voxels  n neg, medians
   single     0                30             True     7.93       3.64           1.96            2.18    -3.58      -1.75           1.88            2.04
   single     0                30            False     6.28       3.99           1.49            1.57    -3.96      -2.02           1.79            1.96
   single     0                30             True     7.93       3.64           1.96            2.18    -3.58      -1.75           1.88            2.04
   single     0                30            False     6.28       3.99           1.49            1.57    -3.96      -2.02           1.79            1.96
   single     0                40             True     8.12       3.86           1.90            2.11    -3.57      -1.64           1.98            2.17
   single     0                40            False     6.31       4.24           1.49            1.49    -3.85      -1.54           2.17            2.50
   single     0            40, 30             True     7.65       3.59           1.92            2.13    -3.57      -1.75           1.83            2.04
   single     0            40, 30            False     6.10       3.84           1.49            1.59    -3.96      -2.02           1.65            1.96
voxelwise     0                30             True     8.22       3.69           1.95            2.23    -3.56      -1.72           1.88            2.06
voxelwise     0                30            False     6.37       4.39           1.48            1.45    -3.88      -2.02           1.82            1.92
voxelwise     0                40             True     8.40       3.98           1.89            2.11    -
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/d; export OPENBLAS_NUM_THREADS=2; PY=executed/epp-2025/.venv/bin/python
$PY run.py c037 c040 c110 c077 c068 c071 c074 & 
(sleep 1; $PY run.py c089 c068 c071 c074 c173 c179 c184 c187 c191 c194 c203 c206 c137 c209 c216 c219 c227b c227d c227h c176); wait
cd png; $PY ../mont.py ../b1.png 800 c037_0.png c040_0.png c110_0.png c077_1.png c074_0.png c187_0.png c227d_0.png c227h_0.png; sed -n 1,18p c227h.txt | cut -c1-230; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/b1.png"
}
```

```
c042 0.0 s Traceback (most recent call last):
  File "/tmp/claude-1001/d/run.py", line 28, in <module>
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),i,'exec'),g); show()
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c042", line 4, in <module>
NameError: name 'nat' is not defined

c042 0.0 s Traceback (most recent call last):
  File "/tmp/claude-1001/d/run.py", line 28, in <module>
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),i,'exec'),g); show()
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c042", line 4, in <module>
NameError: name 'nat' is not defined

Outcome at the claim's seed if any listed reading may pass (the protocol's rule), and if only the code's reading counts (r, p, n: reproduced, partially, not):
                              claim             recorded   any listed reading readings that give it seeds 0 to 4 the code's reading alone recorded against rule
            fig2d-cmro2-in-clusters partially reproduced           reproduced                1 of 8    r r p p p     partially reproduced               differs
    fig2d-auditory-clusters-opposed partially reproduced           reproduced                1 of 2    r r r r r     partially reproduced               differs
                fig4a-voxel-classes           reproduced           reproduced               5 of 12    r r r r r               reproduced                      
         fig4b-voxel-class-location partially reproduced       not reproduced              12 of 12    n n n n n           not reproduced               differs
[... 14 more lines not kept]
```

Result: no output.

**Agent**

The edit script stopped on an escaping mismatch, so those were the old plots. I'll fix that and rerun only the affected cells.

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
t=open('code_edits.py').read()
def R(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
R(r'''over the mask (%)\\n(orange: over subjects; green: group map, the value tested)")''','''over the mask (%)")''',2)
leg=r'''"D", color=GREEN, label="median of the group map (tested)")\nax[1].plot([], [], color=ORANGE, lw=2, label="median over subjects")\nax[1].legend(fontsize=7)'''
R('np.median(CC.full[k])], "D", color=GREEN)','np.median(CC.full[k])], '+leg,2)
t+='''
for i in ("c037", "c040"):
    sub(i, ("ax[1].set_ylim(-50, 60)", "ax[1].set_ylim(-20, 30)"))
'''
R('discordant {100 * opposite(CC.bold, CC.semi)[m == s].mean():.1f}%','discordant {shares(m, CC)[0 if s > 0 else 1]:.1f}%')
R('label="near zero")\nax.axhline(0, color="k", lw=0.7)\nax.set_xticks(range(3), v["FWE','label="near zero", zorder=0)\nax.axhline(0, color="k", lw=0.7)\nax.set_xticks(range(3), v["FWE')
R('ylim=(-0.3, 1.15))','ylim=(-0.3, 1.5))')
R('ylim=(-0.7, 1.25))','ylim=(-0.7, 1.5))')
R('fig, ax = plt.subplots(2, 5, figsize=(11, 5))\nfor row, r in zip(ax, READ):','fig, ax = plt.subplots(2, 5, figsize=(12, 4.2))\nfor row, r in zip(ax, READ):')
R('        a_.set_ylim(25, 80)\n    row[0].text(0, 27, r, color="w", fontsize=8)','        a_.set(xlim=(5, 86), ylim=(30, 80))        # the part of the slice around auditory cortex\n    row[0].text(7, 32, r, color="w", fontsize=8)')
R('zs=sorted(zs))','zs=[int(z_) for z_ in sorted(zs)])')
open('code_edits.py','w').write(t)
r=open('run.py').read().replace("set('c001 c002 c035","set('c001 c002 c030 c035"); open('run.py','w').write(r)
E
python3 edit_nb.py; export OPENBLAS_NUM_THREADS=2; PY=executed/epp-2025/.venv/bin/python
$PY run.py c037 c040 c110 c077 & 
$PY run.py c089 c068 c071 c074 c173 c179 c184 c187 c191 c194 c203 c206 c137 c209 c216 c219 c227b c227d c227h c176; wait
cd png; $PY ../mont.py ../b1.png 800 c037_0.png c040_0.png c110_0.png c077_1.png c074_0.png c187_0.png c227d_0.png c227h_0.png; sed -n '/class-location/p;/differs/p' c227h.txt | cut -c1-230; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/b1.png"
}
```

```
c179 8.0 s 
c206 20.5 s 
c209 78.9 s 
c216 0.0 s Traceback (most recent call last):
  File "/tmp/claude-1001/d/run.py", line 28, in <module>
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),i,'exec'),g); show()
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c216", line 2, in <module>
NameError: name 'corr_plot' is not defined

c219 0.1 s Traceback (most recent call last):
  File "/tmp/claude-1001/d/run.py", line 28, in <module>
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),i,'exec'),g); show()
                                        ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "c219", line 22, in <module>
NameError: name 'reading_panel' is not defined

c227b 0.1 s Traceback (most recent call last):
  File "/tmp/claude-1001/d/run.py", line 28, in <module>
    with contextlib.redirect_stdout(b): exec(compile(''.join(c['source']),i,'exec'),g); show()
[... 18 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd  grep -n -i "baseline" claims/epp-2025.yaml | grep -i "reading\|single\|voxelwise\|both" | cut -c1-500; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/epp-2025.yaml')); print([k for k in c])
for q in c['claims']:
    if q['id'] in('fig2d-cluster-counts','fig2a-pls-first-latent-variable'): print(q['criterion'])
for k in c:
    if k!='claims': print(k,str(c[k])[:6000])
E
for i in 1 2 3 4 5; do :; done; cat $TMPDIR/d/png/c074.txt | cut -c1-200
```

```
50:#    instead; the Methods do not say, so for PLS masks both are readings: voxelwise baseline,
51:#    and the code's single baseline.
136:    both baselines of method B), CALC and CTRL of the same subjects. Reproduced when the first
437:    Method G with REST as baseline, full CMRO2, mean and median across subjects as readings (see
758:    Method H with 40 subjects, semi CMRO2, in the PLS BOLD mask (methods A to D), both baselines of
1177:  statement: Baseline OEF is highest in voxels concordant in both tasks, intermediate in mixed
1301:    maps and under the voxel and outlier readings of fig5a-baseline-correlations, and both scalings
1348:    As fig5-baseline-regression-concordant, over discordant voxels, with the same readings.
1488:    both, a variant. The code also drops voxels with baseline CMRO2 above 300, OEF above 1 or a
['schema_version', 'paper', 'claims', 'checks']
One mean-centred PLS per measure within the group mask (methods A to D; CMRO2 full; for BOLD both baselines of method B), CALC and CTRL of the same subjects. Reproduced when the first latent variable has permutation P < 0.001 in all five; partially reproduced when all five have P < 0.05 but not all P < 0.001, or when at least BOLD, CBF and CMRO2 have P < 0.001.
Counts, so the tolerance is zero. PLS BOLD map at BSR beyond +3 or -3, regions of more than 1,000 connected voxels from Nilearn's region package, fragments of one Yeo network fused "upon visual inspection" (Methods, BOLD clusters). The fusion is open, as no rule is given. The Fig. 2 notebook uses connected_regions with 6 mm smoothing and a minimum region size of 1,000 for negative and 1,200 for positive clusters, which Nilearn takes in cubic mm (125 and 150 voxels of 2 mm), and fuses 12 positive regions to 8 (2+3+5 and 7+8+10) and two pairs of negative ones (4+5 and 7+8). Readings of the size, 1,000 voxels (Methods) and the code's values; readings of the fusion, the code's list where the regions match it, and fusing touching or neighb
[... 24 more lines not kept]
```

**Agent**

The claims file itself names both BOLD baselines as readings for the PLS masks, which supports applying one rule everywhere. Now the text edits.

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
t=open('code_edits.py').read()
a='print("median:", SRC.median().round(2).to_dict())\noth = SRC.drop("p029")'
assert t.count(a)==1
t=t.replace(a,'oth = SRC.drop("p029")\nprint("median without sub-p029, whose stored maps follow from its BOLD:", oth.median().round(2).to_dict())')
open('code_edits.py','w').write(t)
import re
v=[l.split() for l in open('png/c021b2.txt') if re.match(r'p0\d\d ',l)]
import statistics as s
print([round(s.median(float(x[i]) for x in v if x[0]!='p029'),3) for i in range(1,6)],len(v))
E
cat > text_edits.py <<'E'
import textwrap
def res(i,head,*paras):
    o=[] if head is None else [f'**Result: {head}.**']
    for n,p in enumerate(paras):
        if n: o.append('')
        o+=textwrap.wrap(' '.join(p.split()),100,break_long_words=False,break_on_hyphens=False)
    put(i,'\n'.join(o))
def edit(i,*pairs):
    """Replace sentences in a wrapped text cell, then wrap its paragraphs again."""
    t=src(i); head=''
    if t.startswith('**Result:'): head,t=t.split('\n',1); head+='\n'
    P=[' '.join(p.split()) for p in t.split('\n\n')]
    for a,b in pairs:
        n=sum(p.count(a) for p in P); assert n==1,(i,n,a[:70])
        P=[p.replace(a,b) for p in P]
    put(i,head+'\n\n'.join('\n'.join(textwrap.wrap(p,100,break_long_words=False,break_on_hyphens=False)) for p in P))
sub('c000',('''measured in each condition. "Stored maps" are the semi maps of the dataset. The control study with 3-min
blocks is in the second notebook of this entry.''','''measured in each condition. "Stored maps" are the semi maps of the dataset. The control study with 3-min
blocks is in the second notebook of this entry.

**One rule for several readings.** Where a criterion lists readings, the claim is reproduced when it passes under any of them, at the claim's
own seed. The section before the summary applies this rule to every claim whose readings disagree, and gives the outcomes under the code's reading
alone beside it. Three recorded outcomes do not follow it yet. They were verified as they stand, so a change is proposed in the attempt record.''')) 
FIND2=('For sub-r074 in CTRL the OEF file is the CBV map of sub-r075 in CALC, with a median of 3.9 where the OEF implied by the same subject\'s CMRO2 and CBF is 0.57. '
 'For sub-r073 in CALC the OEF file is that of sub-r074, which correlates at 0.48 with the implied OEF, against 1.00 for sub-r074. '
 'The CMRO2 files, which the claims use, were not made from these OEF files. The OEF that they imply in CALC and in CTRL correlates at 0.97 within each of the two subjects and at 0.50 or less between them. '
 'In sub-r076 to r079 the OEF files also differ from the OEF implied by CMRO2 and CBF (r = 0.13 to 0.76), with like medians in three of the four. Which of the two is right there was not settled.')
FIND3=('In MNI and T1w space the file named CALC desc-orig_cmro2 of sub-p029 is identical to the CTRL file. The T2-space files differ, as they should. '
 'The analyses here use the corrected CALC map (desc-CBV). It equals the product of the subject\'s own CALC CBF, OEF and arterial oxygen content (ratio 0.97 to 1.03 in 90% of the voxels) and differs from the CTRL map (r = 0.95).')
FIND5=('No stored first-level z map has a value below zero, so the CALC-negative and MEM-negative areas of the paper cannot be taken from the dataset. '
 'For sub-p030, p033, p048 and p064 the stored CALC map correlates at 0.11 to 0.34 with the map computed here from the same subject\'s BOLD, where the median is 0.65, and BOLD changes little inside the stored mask of three of them. '
 'The stored semi-quantitative maps of these four do not fit the deposited BOLD either (r of -0.04 to 0.22 after smoothing), and fit the stored first-level maps (r = 0.42 to 0.62 where z is above zero). '
 'Both kinds of map thus seem to come from a BOLD series other than the deposited one. Which of the two series is right was not settled.')
FIND26=('In 38 of the 39 main-study subjects that have both, the stored semi-quantitative maps (desc-semi-quant R2prime, OEF and CMRO2 of CALC and MEM) do not follow from the stored BOLD. '
 'The BOLD change that their R2\' implies by the paper\'s equation 4 correlates with the change in the deposited BOLD at -0.02 to 0.47 over brain voxels (median 0.27) and spreads 44% as far. '
 'In sub-p029, and in all 10 replication subjects, the stored maps are what the formula gives. Smoothing the deposited BOLD by 6 mm brings the correlation in CALC from a median of 0.31 to 0.57 and to 0.75 at most, so smoothing is part of the difference and not all of it. '
 'The implied change fits the stored first-level map better than the smoothed deposited BOLD does in all 38 subjects, and the best match among all subjects is the same subject in 39 of 39. '
 'The two kinds of stored map thus seem to share a BOLD series that is not in the dataset. The choice between the stored maps and maps computed from the deposited BOLD changes the outcome of 11 claims of this attempt.')
res('c012',None,FIND2); res('c015',None,FIND3); res('c021',None,FIND5)
res('c021c',None,FIND26,'''The analyses here use the maps computed from the deposited BOLD. That is what the Methods and the published code describe, it treats CALC against REST, for which
 nothing is stored, like the other contrasts, and the voxel counts printed in the paper fit it (last sections before the summary). The stored maps are the second reading there.''')
edit('c041',('The five seeds give the same outcome.','''These are medians over voxels of the group map, as in method F. Taken in each subject first and then over subjects, the changes are -0.01% for CBF and -0.35% for CMRO2. The five seeds give the same outcome.'''))
edit('c072',('With the voxelwise baseline the share is 45% under every seed and the falls are 0, 0, 1, 1 and 1.','''With the voxelwise baseline, the other reading of the mask, the share is 45% under every seed and the falls are 0, 0, 1, 1 and 1.
 At the claim's seed that reading has 5 of 11 rises and 0 of 8 falls and so meets the criterion for reproduced. Under the rule that any listed reading may pass the outcome would be reproduced, depending on the seed, and this is proposed.'''))
edit('c075',('The outcome is the one under the claim\'s own seed, as the protocol asks.','''The recorded outcome is the one of the single baseline under the claim's own seed. The voxelwise baseline is the other listed reading.
 Under the claim's seed it gives 10.0% (5.6 to 13.7) on the left and 4.5% (2.7 to 8.9) on the right, both above zero. Under the rule that any listed reading may pass the outcome would be reproduced under all five seeds, and this is proposed.
 The cluster on the right has 31% of its voxels in the auditory box there, just above the 30% asked for.'''))
edit('c078',('CBF changes by -3.07% and CMRO2 by -2.70%','CBF changes by -3.07% and CMRO2 by -2.70%'))
edit('c106',('With areas from the group masks, the criterion\'s other reading, the largest difference is also 3.4%, and it is the same when only series that correlate with the stored CBF map at 0.4 or more are used.',
 'With areas from the group masks, the criterion\'s other reading, the largest difference is 3.2%, and 3.4% when only series that correlate with the stored CBF map at 0.4 or more are used.'))
edit('c111',('Keeping the voxels with almost no signal does not change the shares with the single baseline and gives 27.4 and 72.8% with the voxelwise one.',
 '''Keeping the voxels with almost no signal does not change the shares with the single baseline. With the voxelwise one it gives 27.4 and 72.8%, both outside. The change of sub-p067 comes from its stored semi-quantitative R2'.
 Taken from its raw BOLD the shares are 28.7 and 69.9%, both within. Without this subject they are 27.7 and 71.8%, the first just outside, so the outcome holds by a small margin.'''))
edit('c162',('With the voxelwise baseline and 30 subjects','With that mask and the values of the 30 subjects they are 1,941, 1,365 and 745, and the shares are within tolerance too. With the voxelwise baseline and 30 subjects'))
edit('c174',('That test takes voxels as independent.','No listed reading with both directions has a P of 0.05 or more (the largest is 0.032). That test takes voxels as independent.'))
edit('c177',('With MEM-positive and CALC-negative voxels alone the second is 113% of the first, and 92% with the CALC mask and values of 40 subjects, which is within 10%. That reading is not taken, as the text pools both kinds of mixed voxels and the paper\'s voxel counts fit both directions.',
 '''With MEM-positive and CALC-negative voxels alone, the other listed reading, the second is 113% of the first. It is 101% with the CALC mask of 40 subjects and the values of the 30, and 110% with the voxelwise baseline and the mask of 30, both within 10%.
 The recorded outcome takes both directions, because the voxel counts that the paper prints fit them (1,943 mixed voxels, against 818 in one direction). Mixed voxels of both kinds are in either reading, so the pooling in the text does not decide.
 Under the rule that any listed reading may pass the outcome would be reproduced under all five seeds, and this is proposed.'''),
 ('Those discordant when BOLD falls','In both directions, those discordant when BOLD falls'))
edit('c180',('the tests give 0.0005 and 0.07.','the tests give 0.0005 and 0.07. With that direction and the CALC mask of 40 subjects the 67 discordant only voxels have the highest median (0.413), and the order fails.'))
edit('c192',('Under every seed at least two readings have all five within tolerance.','Under every seed at least two readings have all five within tolerance. At the claim\'s seed no single reading passes for both this model and that of discordant voxels.'))
edit('c195',('Without the limits the OEF coefficient is 286 and that of CBV 0.72, outside.','Without the limits the CBV coefficient is 0.72, outside, and that of OEF 286, within.'),
 ('With the stored maps that reading has only CBV outside, with others passing.','With the stored maps the joined lists with limits have only the CBV coefficient outside (1.55), with other readings passing.'))
edit('c207',('With the stored maps and the single baseline the difference is 0.00011 ppm with P = 0.30, which would be not reproduced.','With the stored maps P is 0.22 with the voxelwise and 0.30 with the single baseline, which would be not reproduced.'))
edit('c214',('With the stored maps the values are 0.898 and 0.491, both within tolerance, which would be reproduced.','With the stored maps the values are 0.898 and 0.491, both within tolerance, which would be reproduced (40 subjects, no filter or the filter on MEM only). With the classes of the computed maps and the changes of the stored ones they are 0.887 and 0.548, the second outside.'))
edit('c217',('which would be reproduced.','which would be reproduced, as they are with the CALC values of 30 subjects under any filter. With the classes of the computed maps and the changes of the stored ones no reading has both within tolerance.'))
edit('c220',('which would be reproduced.','which would be reproduced. With the classes of the computed maps and the changes of the stored ones they are -0.092 and -0.324, the second outside.'))
res('c227c',None,'''The voxel counts that the paper prints are those of the computed maps. In Fig. 4a, with the CALC mask of 40 subjects, 1,406, 1,926 and 728 voxels stand against 1,410, 1,943 and 723, where the
 stored maps give 1,901, 1,686 and 473. The degrees of freedom of the regressions of Fig. 5 imply counts that the computed maps match within 3% and the stored ones miss by 11 to 19%.''',
'''The correlations of Fig. 5d do the opposite. Each of the three is within tolerance with the stored maps under some reading, and with the computed ones under none. The readings are not the same. The one with CBF needs 40 CALC subjects and no filter or the
 filter on MEM only, and the one with OEF needs the filter on both tasks, or 30 CALC subjects. No printed reading passes both. The code of Fig. 5d reads class masks under a file name without the mask suffix that the code of Figs. 5a and 5b uses,
 so the figures may come from different runs.''','''The computed maps are kept for all claims, as the criteria define semi-quantitative CMRO2 by equation 4, and every claim whose outcome changes with the stored ones is marked as resting on this assumption. For the three claims on Fig. 5d the
 evidence of the figure itself points to the stored maps. The choice was made after the first verification round, with the results of both in view.''')
res('c227e',None,'''The counts of the task regressions fit the classes of the computed maps, and the correlations of Fig. 5d fit the changes of the stored ones, so the paper could have used both at once. This does not explain the figure. With the classes
 from the computed and the changes from the stored maps no reading has both values within tolerance for CBF, OEF or CBV. The concordant correlation with CBF and the signs are as printed, and the discordant values are off (0.55 with CBF, 0.48 with OEF and -0.32 with CBV,
 where the paper has 0.48, 0.60 and -0.46).''','''The task regressions do not single out a source either. With both from the computed maps five of the six concordant values are within tolerance and one of the discordant ones, with both from the stored maps four and five, and with
 the mixture four and four. Which maps the figure was made from stays a question for the authors.''')
res('c227g',None,'''sub-p067 has no preprocessed BOLD, so its BOLD change in the results of 40 subjects is the one that its stored CALC R2' implies, a kind of map that does not follow from the deposited BOLD in 38 of 39 other subjects. One subject moves a median of 40 little. With its change taken from the
 raw BOLD the discordant shares move by less than 1.1 points and stay within tolerance. Without the subject the positive share is 27.7%, just below the limit of 27.9% that the main analysis passes by 0.14 points, and with the voxelwise baseline
 the negative share is outside too (72.8%). The outcome of fig3c-discordant-shares-calc holds by a margin that one subject can undo.''')
res('c227i',None,'''The claims file lists the readings that the paper allows, and a claim is reproduced when it passes under any of them, at its own seed. The table applies this rule to the claims whose readings disagree. Eight recorded outcomes follow it, among them
 fig4b-voxel-class-location (MEM-positive and CALC-negative voxels only), fig5c-external-qsm (voxelwise baseline) and the two baseline regressions.''','''Three do not. fig2d-auditory-clusters-opposed and fig4b-mixed-voxels-cmro2-rises pass under a listed reading at all five seeds, and fig2d-cmro2-in-clusters at the claim's seed and one other.
 They were recorded under one reading each and verified as partially reproduced, so their outcomes stay and the change to reproduced is proposed in the attempt record.''','''The other consistent rule, the reading of the code alone, would leave these three as they are and lower three others. fig5-baseline-regression-concordant would be partially reproduced, and fig4b-voxel-class-location and fig5c-external-qsm not reproduced.
 It is not taken, as the claims file names the readings as equals. No reading stands for the whole paper. The readings that pass differ from claim to claim, and no single one passes them all.''')
# ---------------- summary
t=src('c228')
def S(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
S('- BOLD of sub-p067 is not in the dataset, so claims','- Preprocessed BOLD of sub-p067 is not in the dataset (its raw BOLD is, and serves in variants), so claims')
a=t.index('**What the readings show.**'); b=t.index('**What was found about the dataset.**')
def W(x,w=140): return '\n'.join(textwrap.wrap(' '.join(x.split()),w,break_long_words=False,break_on_hyphens=False))
t=t[:a]+W('''**What the readings show.** The baseline values of Table 1 and the responses in CALC-positive areas of Fig. 2 come out as printed, as do the small CBF and CMRO2 changes of the CALC-negative group mask. In native-space CALC-negative areas OEF and T2* change significantly where the paper
 finds no change. With semi-quantitative CMRO2 computed from the deposited BOLD the discordant shares of Figs. 3, 4a, 5a and S4 come out within tolerance, and the correlations of task changes in Fig. 5d do not. With the semi-quantitative maps that the dataset stores the positive share of Fig. 3, the classes of Fig. 4a and the shares of
 Figs. 5a and S4 are outside, and each correlation of Fig. 5d is within tolerance under some reading. Eleven outcomes rest on this choice. The baseline models of Fig. 5 match under some of the listed readings. That of discordant voxels passes with the limits on CMRO2 and OEF that are in the code
 and not in the text. That of concordant voxels passes with the single baseline only without them, and with the voxelwise baseline with them.''')+'\n\n'+W('''**Proposed changes.** Under the rule that any listed reading may pass, fig2d-auditory-clusters-opposed, fig2d-cmro2-in-clusters and fig4b-mixed-voxels-cmro2-rises would be reproduced, the second depending on the seed. The table above shows the outcomes verified in round 2.''')+'\n\n'+t[b:]
import re
def bullet(start,txt):
    global t
    i=t.index('- '+start); j=t.find('\n- ',i+2); j=len(t) if j<0 else j
    t=t[:i]+'\n'.join(textwrap.wrap('- '+txt,100,subsequent_indent='  ',break_long_words=False,break_on_hyphens=False))+t[j:]
bullet('For sub-r074 in CTRL',FIND2); bullet('In MNI and T1w space',FIND3); bullet('No stored first-level z map',FIND5); bullet('In 38 of the 39 main-study',FIND26)
put('c228',t)
E
python3 edit_nb.py && git -C  diff --stat; grep -n "r_change\|median without" png/c021b2.txt; grep -c . png/c191.txt; awk '$2==0 && $NF==5' png/c191.txt png/c194.txt | cut -c1-200
```

```
[0.305, 0.57, 0.555, 0.19, 0.31] 39
 entries/epp-2025/epp.py                   |  40 +-
 entries/epp-2025/reproduce_epp_2025.ipynb | 901 ++++++++++++++++++++++++------
 2 files changed, 767 insertions(+), 174 deletions(-)
32
   single     0 (b) discordant first           all  1/0.75        16484 4.436e+04 0.8898      145.4 291.7 3.396   0.4302  0.0002928                  5
   single     0 (c) concordant first           all  1/0.75        19239 5.276e+04 0.8916      143.1 293.4 3.351    0.426  9.649e-05                  5
voxelwise     0     (a) joined lists code's limits  1/0.75        20926 6.934e+04 0.9086      138.7 321.5 3.304    0.418  3.201e-07                  5
voxelwise     0     (a) joined lists code's limits    1.25        20926 6.934e+04 0.9086      130.1 301.4 3.304   0.3919  3.201e-07                  5
   single     0     (a) joined lists code's limits  1/0.75        14208  4.66e+04 0.9077      128.3   309 3.201  1.256  2.919e-37                  5
   single     0     (a) joined lists code's limits    1.25        14208  4.66e+04 0.9077      120.3 289.7 3.201  1.177  2.919e-37                  5
   single     0 (b) discordant first code's limits  1/0.75        13163 4.321e+04 0.9078      129.5 308.8 3.205  1.185  2.696e-31                  5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/d; grep " True " png/c173.txt | awk '{print $1,$2,$3,$4,$(NF-1)}' | sort -g -k5 | tail -4; python3 - <<'E'
t=open('text_edits.py').read()
def R(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
R("(1,943 mixed voxels, against 818 in one direction)","(1,943 mixed voxels, where the mask of 40 has 1,941 in both directions and 818 in one)")
R("It is not taken, as the claims file names the readings as equals.","It is not taken, as the claims file ranks none of the readings above the others.")
open('text_edits.py','w').write(t)
E
python3 edit_nb.py
cd  python3 - <<'E'
import yaml,json,re
p='attempts/epp-2025-01.yaml'; t=open(p).read(); d=yaml.safe_load(t)
for w in(100,105,98,110):
    for aw in(True,False): print(w,aw,yaml.safe_dump(d,sort_keys=False,allow_unicode=aw,width=w)==t)
n=json.load(open('entries/epp-2025/reproduce_epp_2025.ipynb'))
bad=[(c['id'],m) for c in n['cells'] for m in re.findall(r'—|\brather\b',''.join(c['source']))]; print(bad)
E
python tools/entry.py check entries/epp-2025 2>&1 | tail -5; date -u
```

```
voxelwise 1 40, 30 0.026
voxelwise 0 40, 30 0.0318
voxelwise 3 40, 30 0.0326
voxelwise 2 40, 30 0.0366
100 True True
100 False False
105 True False
105 False False
98 True False
98 False False
110 True False
110 False False
[]
0 error(s)
Sat Jan  2 07:56:32 UTC 2027
```

**Agent calls Bash**

```bash
cd  grep -rn "proposed" tools/*.py schema* 2>/dev/null | head -20; ls; cat entries/epp-2025/entry.yaml | head -60; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/epp-2025-01.yaml'))
for r in a['verifications'][0]['results']:
    if r['claim'] in('fig3c-discordant-shares-calc','fig4a-voxel-classes','fig4b-voxel-class-location','fig4b-mixed-voxels-cmro2-rises','fig5c-external-qsm','fig2d-auditory-clusters-opposed','figs3d-bold-stable-3min'): print(r)
E
```

```
tools/agent_run.py:6:    python tools/agent_run.py proposals ROLE PAPER        # "true" if the attempt has proposed changes
tools/agent_run.py:16:author-revise-3, the third round that settles changes proposed after the second. A repeat attempt
tools/agent_run.py:367:    """The claims of the paper's latest attempt that carry a proposed change of outcome."""
tools/agent_run.py:369:    return [o["claim"] for o in (found[0]["outcomes"] if found else []) if o.get("proposed")]
tools/build_site.py:454:                "proposed": o.get("proposed"),
tools/build_site.py:2159:    if o.get("proposed"):
tools/build_site.py:2160:        tags += (f'<span class="tag">change to {e(OUTCOMES[o["proposed"]["outcome"]][0].lower())} '
tools/build_site.py:2161:                 f'proposed</span>')
tools/build_site.py:2163:    if o.get("proposed"):
tools/build_site.py:2165:                  f'{e(OUTCOMES[o["proposed"]["outcome"]][0].lower())}. {e(squash(o["proposed"]["reason"]))}</p>')
tools/build_site.py:4352:     "it agrees with each outcome. The author revises once more. Any change of outcome proposed after this goes to a "
tools/entry.py:447:                                    f"verification agreed with {verified!r}; record the change under `proposed`, "
tools/replicates.py:10:revision committed, and its third when the second left proposed changes (as chain.sh decides). One still going is
tools/replicates.py:55:    return "author-revise-3" in done or not any(o.get("proposed") for o in rec["outcomes"])
schemas/attempt.schema.json:317:          "proposed": {
schemas/claims.schema.json:3:  "title": "Claims proposed for one target (a dataset and one of its papers)",
LICENSE
LICENSE-data
README.md
attempts
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -rln '"proposed"\|proposed:' --include=*.json --include=*.yaml --include=*.py --include=*.md . 2>/dev/null | grep -v node_modules | head; grep -rn -A14 '"proposed"' --include=*.json . | head -40; grep -n "def cmd_all\|def all\|\"all\"" -A12 tools/entry.py | head -50
```

```
./tests/test_runner.py
./schemas/attempt.schema.json
./entries/pimentel-2017/ppgrr.py
./executed/epp-2025/.venv/lib/python3.13/site-packages/bs4/dammit.py
./executed/epp-2025/.venv/lib/python3.13/site-packages/matplotlib/tri/_triinterpolate.py
./attempts/theis-2016-01.yaml
./attempts/neyhart-2026-01.yaml
./attempts/takasaki-2020-01.yaml
./attempts/wimmer-2023-01.yaml
./attempts/raicevic-2023-01.yaml
grep: ./.mcp.json: Permission denied
./schemas/attempt.schema.json:317:          "proposed": {
./schemas/attempt.schema.json-318-            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
./schemas/attempt.schema.json-319-            "type": "object",
./schemas/attempt.schema.json-320-            "additionalProperties": false,
./schemas/attempt.schema.json-321-            "required": [
./schemas/attempt.schema.json-322-              "outcome",
./schemas/attempt.schema.json-323-              "reason"
./schemas/attempt.schema.json-324-            ],
./schemas/attempt.schema.json-325-            "properties": {
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
for f in('theis-2016-01','wimmer-2023-01','neyhart-2026-01'):
    a=yaml.safe_load(open(f'attempts/{f}.yaml'))
    for o in a['outcomes']:
        if o.get('proposed'): print(f,o['claim'],o['outcome'],o['proposed'])
    vs=a['verifications']; print(f,len(vs))
    if len(vs)>1:
        v=vs[1]; print({k:x for k,x in v.items() if k not in('results','findings')}); print(v['results'][:3]); print(v.get('findings'))
E
```

```
theis-2016-01 3
{'date': '2026-12-14', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "The executed notebooks of the first revision (main, checks and competitors) with their conclusions and summaries, the helper modules, the claims file and the attempt record, with the paper's full text. Its report is transcripts/theis-2016/verifier-2-report.md. It found no finding rated critical and agreed with the ratings of the others."}
[{'claim': 'table1-datasets', 'agrees': True, 'outcome': 'not_reproduced', 'reason': 'Main cell 10: dataset 2 rate 1.82/1.79 against 2.47, dataset 5 5.79 against 4.87.', 'response': 'No change.'}, {'claim': 'fig2a-stm-best-correlation', 'agrees': True, 'outcome': 'partially_reproduced', 'reason': "Competitors cell 8: YF06 0.432 against STM 0.428 on dataset 3. The assumption is stated and reasonable as reading (a), but VP09 and OD13 are missing, and the SI08 and PP13 substitutes are weaker than the paper's, which favours the STM. VP09 and OD13 rest only on a PATH check, with no install attempt.", 'response': "No change of outcome. SI08 and STM+ are now run under the claim's seed and four more (competitors notebook, section on seeds). The STM is best in correlation on 3 datasets under all five. VP09 and OD13 were not installed: the entry's environment is built from its pip lock alone (tools/entry.py run), and Matlab and Octave are not Python packages, so an install on this runner would not carry over to any re-run of the entry."}, {'claim': 'fig2b-stm-best-information-gain', 'agrees': True, 'outcome': 'reproduced', 'reason': 'Yes, with the same caveat as fig2a. Against the strongest competitor, YF06, p = 0.34 and 0.28 on datasets 3 and 4.', 'response': "No change. The STM is best in information gain on 4 datasets under all five SI08 seeds. The notes give the non-significant p values. The third decimal of the STM's results moves between runners (the fits are n
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
t=open('text_edits.py').read()
a='(the largest is 0.032)'; assert t.count(a)==1
t=t.replace(a,'(the largest over the seeds is 0.037)'); open('text_edits.py','w').write(t)
E
python3 edit_nb.py
cat > rec.py <<'E'
import yaml,json,re,os
R=''; P=R+'attempts/epp-2025-01.yaml'
import subprocess
a=yaml.safe_load(subprocess.run(['git','-C',R,'show','HEAD:attempts/epp-2025-01.yaml'],capture_output=True,text=True).stdout)
ns={'src':lambda i:'','put':lambda *x:None,'sub':lambda *x:None,'new':lambda *x,**k:None}
t=open(os.path.dirname(os.path.abspath(__file__))+'/text_edits.py').read()
for n in('FIND2','FIND3','FIND5','FIND26'):
    i=t.index(n+'=('); j=t.index("')\n",i)+2; exec(t[i:j],ns)
# notes = Result cells
res={}
for nbf in('reproduce_epp_2025.ipynb','reproduce_epp_2025_control_study.ipynb'):
    cells=json.load(open(R+'entries/epp-2025/'+nbf))['cells']; cur=None
    for c in cells:
        s=''.join(c['source'])
        for g in c['metadata'].get('tags',[]):
            if g.startswith('claim:'): cur=g[6:]
        if c['cell_type']=='markdown' and s.startswith('**Result:'):
            res[cur]=' '.join(s.split('\n',1)[1].split()); cur=None
O={o['claim']:o for o in a['outcomes']}
ch=[]
for k,o in O.items():
    if o['notes']!=res[k]: ch.append(k); o['notes']=res[k]
print('notes changed:',len(ch),ch)
OLD="Assumed that the computed maps are the paper's. They follow the Methods and the code, and the voxel counts printed for Figs. 4a and 5 fit them and not the stored maps."
NEW="Assumed that the computed maps are the paper's. They follow the Methods and the code, by which the criterion defines semi CMRO2, and one source is used for all claims. The voxel counts printed for Figs. 4a and 5 fit them, but the evidence of Fig. 5d itself goes the other way, as its correlations fit the stored maps. Taking the classes from the computed and the changes from the stored maps fits neither."
n=0
for k,o in O.items():
    if k.startswith('fig5d'):
        for i,d in enumerate(o['deviations']):
            if d.startswith(OLD): o['deviations'][i]=d.replace(OLD,NEW); n+=1
assert n==3
O['fig2d-cmro2-in-clusters']['deviations'].append("The criterion allows both baselines for the mask. The recorded outcome takes the single baseline of the code with the regions joined; the voxelwise baseline is the other listed reading.")
O['fig2d-auditory-clusters-opposed']['deviations'].append("The criterion allows both baselines for the mask. The recorded outcome takes the single baseline of the code; the voxelwise baseline is the other listed reading.")
O['fig4b-mixed-voxels-cmro2-rises']['deviations'].append("The recorded outcome takes both directions, which the paper's voxel counts support. MEM-positive and CALC-negative voxels alone are the other listed reading, and the CALC mask may be that of 30 or of 40 subjects.")
O['fig3c-discordant-shares-calc']['deviations'].append("The change of sub-p067 is of the kind that the stored maps give. Its raw BOLD in its place keeps both shares within tolerance, and leaving the subject out puts the positive share just below.")
RULE="The claims file lists the readings that the paper allows, and a claim is reproduced when it passes under any of them, at its own seed. Other outcomes of this attempt already follow that rule (fig5c-external-qsm, fig4b-voxel-class-location, the baseline regressions), and the verifier asked for one rule. "
def prop(k,txt):
    o=O[k]; i=list(o).index('notes'); o['proposed']=dict(outcome='reproduced',reason=RULE+txt)
prop('fig2d-auditory-clusters-opposed',"With the voxelwise baseline CMRO2 rises in the left auditory cluster by 10.0% (95% interval 5.6 to 13.7) and in the right one by 4.5% (2.7 to 8.9), and both intervals exclude zero under all five seeds. Shown in the cell of this claim and in the section on one rule for the readings.")
prop('fig2d-cmro2-in-clusters',"With the voxelwise baseline, the code's sizes and regions joined, CMRO2 rises in 5 of 11 positive clusters (45%) and falls in 0 of 8 negative ones at the claim's seed. The same holds under one other seed, and under the remaining three one negative cluster falls, so the claim stays marked as depending on the seed. Shown in the cell of this claim and in the section on one rule for the readings. The verifier called partially reproduced fair, as only two of the five seeds pass.")
prop('fig4b-mixed-voxels-cmro2-rises',"In MEM-positive and CALC-negative voxels, with the CALC mask of 40 subjects and the values of the 30, CMRO2 rises by 3.81% when BOLD rises and by 3.85% when it falls, each with corrected P below 1e-90, a ratio of 1.01. The ratio is 1.00 to 1.02 over the five seeds, and 1.10 with the voxelwise baseline and the mask of 30. With both directions, which the paper's voxel counts support, it is 0.54 to 0.59 and the outcome would stay. Shown in the cell of this claim and in the section on one rule for the readings.")
F=a['findings']
F[1]['statement'],F[2]['statement'],F[4]['statement'],F[25]['statement']=ns['FIND2'],ns['FIND3'],ns['FIND5'],ns['FIND26']
F[26]['statement']=("One version of the semi-quantitative maps does not give all the figures. The voxel counts printed for Figs. 4a and 5 and the discordant shares of Figs. 3, S4 and 5a fit maps computed from the deposited BOLD with equation 4, while each of the three correlations of Fig. 5d fits the maps the dataset stores under some reading, and no reading fits those with CBF and with OEF at once. "
 "Classes from the computed maps with changes from the stored ones do not give Fig. 5d either. The code of Fig. 5d reads class masks under a file name without the mask suffix used for Figs. 5a and 5b. The computed maps are assumed here. Question for the authors. From which BOLD series were the stored maps made, and which version does each figure use?")
# ---------------- round 2
AG='"I agree with 62 of the 63 outcomes and disagree with one." No separate comment on this claim.'
NC='No change.'
SEMI='"The computed maps are the paper\'s" is "well supported for Figs. 3, 4a, 5a and S4, where the counts are 1,406 / 1,926 / 728 against the paper\'s 1,410 / 1,943 / 723".'
SEMIR='No change of outcome. Added a test of where the stored maps come from. They share a BOLD series with the stored first-level maps, and smoothing the deposited BOLD does not explain them.'
D5='The assumption "is weak for the three Fig. 5d claims. The notebook\'s own evidence there points to the stored maps, and the record\'s justification cites only Figs. 4a and 5. I accept those three outcomes because the criterion defines semi CMRO2 by equation 4, and one source is used throughout. Their assumption text should say that the evidence for Fig. 5d goes the other way." Computed classes with stored changes "is an obvious reading, and it was not run".'
D5R='No change of outcome. The assumption now says that the evidence of Fig. 5d goes the other way. Computed classes with stored changes was run, and no reading of it has both values within tolerance. The plot now shows every reading with the paper\'s values.'
AX='"Hard to read": "the shared −40 to 50% axis flattens T2* and OEF".'
AXR='No change of outcome. OEF and T2* now have a panel and an axis of their own.'
V={
'table1-gm-baseline-values':('Round-1 point 9, segmented grey matter: "Resolved for Dice".',NC),
'fig2a-pls-first-latent-variable':('Round-1 point 8, sub-p067: "Resolved in the analysis; the Summary sentence is wrong". The raw BOLD of this subject "is in the dataset and is used in variants. It should read \'preprocessed BOLD\'."','No change of outcome. Summary sentence corrected.'),
'fig2b-calc-negative-near-zero':('The right panel\'s "medians over subjects (CMRO2 slightly below zero) differ from the printed +0.49%, which is a median over voxels. The panel does not explain this."','No change of outcome. The panel now marks both medians, and the text gives the two ways of taking them.'),
'fig2c-native-calc-positive':(AX,AXR),
'fig2c-native-calc-negative-none':('The Summary\'s "come out as printed" is "too broad. In CALC-negative areas BOLD is −0.415% in the main order, and OEF and T2* change significantly". Own GLM for negative areas: "Resolved as far as the data allow. nilearn agrees (median Dice 0.945) and the tests hold". '+AX,'No change of outcome. Summary sentence corrected. OEF and T2* now have an axis of their own.'),
'fig2c-no-negative-cbv-t2star':('"Some negative-area tests differ by map type. The fall of T2* is absent in the 17 segmented subjects, and the fall of CBF in MEM-negative areas is significant only there. This is reported."',NC),
'fig2d-cluster-counts':('The plot shows "regions before fusion (13 and 8), not the fused 11 and 7". Round-1 point 7, fusion list: "Resolved".','No change of outcome. The plot now shows the joined regions.'),
'fig2d-cmro2-in-clusters':('"The voxelwise baseline at the claim\'s seed gives 5 of 11 rises and 0 of 8 falls, which meets \'reproduced\'. The notes give these numbers but not that consequence. Only two of five voxelwise seeds do this, so partial is fair."','Outcome kept. The notes now state the consequence, and the plot shows both baselines. Under one rule for the readings, which the verifier asked for, the outcome would be reproduced, depending on the seed, and that change is proposed.'),
'fig2d-auditory-clusters-opposed':('"I would still give reproduced, depending on the seed. The stated reason is that the claim\'s own seed decides. At that same seed, the voxelwise baseline has both clusters rising: 5.57 to 13.71 and 2.66 to 8.87. Nine of the ten runs pass. fig5c-external-qsm is recorded from the voxelwise baseline because the single baseline misses (P = 0.073). The two claims should follow one rule." The plot has "very small clusters, and three of five slices are empty".','The verifier is right that the two claims followed different rules. No outcome may change in this round, so the outcome is kept and the change to reproduced is proposed. A new section applies one rule to every claim whose listed readings disagree. The plot shows slices through the clusters, and a second one the intervals under all ten runs.'),
'figs1-glm-masks-confirm':('The plot shows "masks only, not the CBF change that fails".','No change of outcome. Added a plot of the CBF and CMRO2 changes against the limit.'),
'figs2c-calc-rest-positive':('The plot has "no comparison with CTRL in negative areas, which is the part that fails". Signed comparison: "Resolved". '+AX,'No change of outcome. Added a plot of the changes against REST and against CTRL in both areas, and gave OEF and T2* an axis of their own.'),
'figs2c-calc-rest-negative-none':(AX,AXR),'figs2g-mem-positive':(AX,AXR),
'figs2g-mem-negative-none':('"The fall of CBF in MEM-negative areas is significant only" in the 17 segmented subjects. "This is reported." '+AX,AXR),
'figs5-semiquantitative-calc-negative':('The plot has "no paper value or tolerance".','No change of outcome. Paper values and tolerances drawn.'),
'figs3a-cbf-peak-range':('"Lines labelled \'paper\'s extremes\' are the text\'s −9 and +27. The outcome rests on the legend\'s −10.5 and +29.5, so the points appear to miss."','No change of outcome. The plot now draws the legend\'s extremes with their tolerance, and the text\'s apart.'),
'figs3b-negative-cbf-pattern-pet':('The assumption on the PET measure is "reasonable".',NC),
'figs3c-oef-homogeneity-pet':('The assumption on the PET measure is "reasonable". In the plot "the legend covers the right VIS bar".','No change of outcome. Legend moved.'),
'figs3d-bold-stable-3min':('Control-study pipeline: "Mostly resolved; distortion correction is still absent, and this is stated".',NC),
'figs3e-cbf-stable-6min':('The pCASL volume order is a "reasonable" assumption. On the group masks, "Without the restriction the largest is 3.17%. The 3.44% occurs only in the restricted set."','No change of outcome. Sentence corrected to 3.2% for all series and 3.4% for the restricted set.'),
'fig3c-discordant-shares-calc':('"It passes by 0.14 points, and one added variant fails." The round-1 response that keeping low-signal voxels gives the same outcome "is true for the single baseline only. With the voxelwise baseline the shares are 27.41% and 72.82%, both outside tolerance". '+SEMI+' On sub-p067, "the effect on a median of 40 should be small".','No change of outcome. The round-1 response was wrong for the voxelwise baseline, and the notes now say that both shares are outside there. The effect of sub-p067 is now shown. It is small, but without this subject the positive share is 27.7%, just outside. Paper values added to the plot.'),
'fig3c-no-amplitude-preference':(SEMI,SEMIR),
'figs4-discordant-shares-other-contrasts':(SEMI,SEMIR),
'abstract-forty-percent-discordant':('"No plot." "The cell prints a stray \'True\' instead."','No change of outcome. Plot added and the stray output removed.'),
'fig3d-concordant-n-ratios':('The plot has "no paper value or tolerance".','No change of outcome. Paper values and tolerances drawn.'),
'figs6-replication-discordant':('The plot has "no paper value or tolerance". Registration repeats: "Resolved".','No change of outcome. Shares and paper values added to the plot.'),
'figs6-replication-n-ratios':('Registration repeats: "Resolved".',NC),'figs6-replication-small-cbf':('Registration repeats: "Resolved".',NC),'figs6-replication-pls':('Registration repeats: "Resolved".',NC),
'figs7-davis-discordant':('Davis alpha: "Resolved".',NC),
'figs8-control-masks':('"The computed maps are the paper\'s" is among the assumptions of 11 claims. "The choice was made with both results in view. It raised seven outcomes and lowered four. This is disclosed."',SEMIR),
'fig4a-voxel-classes':(SEMI,SEMIR+' The CALC mask of 40 subjects with the values of the 30 was added as a reading and gives the same outcome.'),
'fig4b-voxel-class-location':('The reading of directions is "reasonable". It "takes the one-direction reading because it is the better one", where fig4b-mixed-voxels-cmro2-rises declines it. The plot "shows both directions without saying so, while the outcome rests on one direction".','No change of outcome. Each reading now has its own labelled plot. The outcome follows the rule that any listed reading may pass, which the notebook now states.'),
'fig4b-mixed-voxels-cbf':('Tests over subjects: "Resolved".','No change of outcome. The largest P over the listed readings with both directions is added.'),
'fig4b-mixed-voxels-cmro2-rises':('It declines the one-direction reading, "although with 40 CALC subjects it gives a ratio of 0.915, within 10%. The reason given, that the text \'pools both kinds of mixed voxels\', does not exclude that reading. The match of the voxel counts to both directions does."','Outcome kept. The notes now give the voxel counts as the reason. The reading the criterion names, the mask of 40 subjects with the values of the 30, was added and gives a ratio of 1.01 in one direction. Under one rule for the readings the outcome would be reproduced, and that change is proposed.'),
'fig4c-baseline-oef-order':('The reading of directions is "reasonable".','No change of outcome. The notes add that the order fails in one direction with the CALC mask of 40 subjects.'),
'fig5a-task-involved-shares':(SEMI+' Gaps in the criteria: "no longer matters for fig5a".',SEMIR),
'fig5a-baseline-correlations':('The plot shows "all voxels, not the limited set under which the outcome holds".','No change of outcome. The plot now shows the limited set, and each r with its bound.'),
'fig5-baseline-regression-concordant':('"It passes under counting (b) without limits, with 16,484 residual degrees of freedom. The reading that matches the paper\'s 21,809 (joined lists with limits, 21,802) misses on CBV, 0.488. At the claim\'s seed, no reading passes for both the concordant and the discordant model. The notes should say so." The Summary\'s "match with limits" is wrong, as "for concordant voxels, the single baseline passes only without the limits".','No change of outcome. The notes now say that no reading passes both models at the claim\'s seed, and the Summary sentence is corrected.'),
'fig5-baseline-regression-discordant':('On "The OEF coefficient is 286 and that of CBV 0.72, outside": "Only CBV is outside." On the stored maps, the cell "prints \'4 of 5\' and does not name the value".','No change of outcome. Sentence corrected, and the coefficients with the stored maps are printed. CBV is the one outside, at 1.55.'),
'fig5c-external-qsm':('It "is recorded from the voxelwise baseline because the single baseline misses (P = 0.073)". The stored-maps outcome is shown "for the single baseline only, while the outcome rests on the voxelwise one". The plot "shows the single baseline", and "the two medians overlap and cannot be told apart".','No change of outcome. The stored maps are now tested with the voxelwise baseline too (P = 0.22). The plot shows the voxelwise baseline and the observed difference against its permutations.'),
'fig5c-external-venous-density':('"Resolved; flirt\'s default, with variants."','No change of outcome. The plot gained the permutations.'),
'fig5d-cmro2-cbf-correlation':(D5+' With the stored maps it is within tolerance with "no filter or MEM only", and the plot has "no paper value or tolerance".',D5R+' The text says under which filters the stored maps fit.'),
'fig5d-cmro2-oef-correlation':(D5+' With the stored maps it "needs the filter on both tasks with 40 subjects. No printed reading passes both", and the plot has "no paper value or tolerance".',D5R+' The text says under which readings the stored maps fit. With the CALC values of 30 subjects they fit under any filter.'),
'fig5d-cmro2-cbv-correlation':(D5+' The plot has "no paper value or tolerance".',D5R),
'fig5-task-regression-concordant':('"The task-regression counts fit the computed classes, while the correlations fit the stored values. Computed classes with stored changes is an obvious reading, and it was not run."','No change of outcome. That reading was run, and four of the six values are within tolerance, against five in the main one.'),
'fig5-task-regression-discordant':('"The task-regression counts fit the computed classes, while the correlations fit the stored values. Computed classes with stored changes is an obvious reading, and it was not run."','No change of outcome. That reading was run, and four of the six values are within tolerance, against one in the main one and five with the stored maps alone.'),
}
for k in V: assert k in O,k
R2=[]
for k,o in O.items():
    r,s=V.get(k,(AG,NC)); dis=k=='fig2d-auditory-clusters-opposed'
    R2.append(dict(claim=k,agrees=not dis,outcome='reproduced' if dis else o['outcome'],reason=r,response=s))
a['verifications']=a['verifications'][:1]+[dict(date='2027-01-02',kind='agent',by=a['verifications'][0]['by'],
 reviewed="Round 2. The full executed notebooks with their conclusions and summary, the helper module, the claims file, the attempt record and the README, with the round-1 report. The verifier opened all 73 images and re-ran nothing. It found no misreading in the claims file.",
 results=R2,
 findings=[dict(finding=1,agrees=True,reason='"Identical in 10 of 10 subjects for both conditions; medians 19.5 to 40.9 against 4.75 to 9.17 implied." "Critical is right, though values four to eight times too high are a clue."',response='No change.'),
 dict(finding=2,agrees=True,reason='"Critical for sub-r073 CALC (plausible values, wrong subject). The sub-r074 CTRL file alone would be minor, as an OEF of 3.9 is impossible." "Not shown: that CMRO2 is unaffected." "For sub-r076 to r079 the OEF files also disagree with the OEF implied by CMRO2 and CBF (r = 0.13 to 0.76), and no text mentions it."',response='Rating kept for the worst of the two files. Added the test. The OEF implied by CMRO2 in CALC and in CTRL correlates at 0.97 within each of the two subjects and at 0.50 or less between them, so the CMRO2 files were not made from the wrong OEF. The statement now names sub-r076 to r079.'),
 dict(finding=3,agrees=True,reason='"Same identity in MNI and T1w space, different in T2 space; r = 1.0 with CTRL. Not shown: that the corrected map is right." "Critical is right; it affects one subject and one uncorrected map."',response='No change of rating. Added the check that the corrected CALC map equals the product of its own CBF, OEF and oxygen content and differs from CTRL. The statement says this in place of "which is right".')])]
open(P,'w').write(yaml.safe_dump(a,sort_keys=False,allow_unicode=True,width=100))
t=open(P).read(); new=[l for l in t.splitlines()]
print([l for l in new if '—' in l][:3],len(re.findall(r'\brather\b',t)))
E
python3 rec.py; cd  python tools/entry.py check entries/epp-2025; git diff attempts | grep '^[-+]' | head -60 | cut -c1-160
```

```
notes changed: 15 ['fig2b-calc-negative-near-zero', 'fig2d-cmro2-in-clusters', 'fig2d-auditory-clusters-opposed', 'figs3e-cbf-stable-6min', 'fig3c-discordant-shares-calc', 'fig4a-voxel-classes', 'fig4b-mixed-voxels-cbf', 'fig4b-mixed-voxels-cmro2-rises', 'fig4c-baseline-oef-order', 'fig5-baseline-regression-concordant', 'fig5-baseline-regression-discordant', 'fig5c-external-qsm', 'fig5d-cmro2-cbf-correlation', 'fig5d-cmro2-oef-correlation', 'fig5d-cmro2-cbv-correlation']
[] 0
0 error(s)
--- a/attempts/epp-2025-01.yaml
+++ b/attempts/epp-2025-01.yaml
-    The voxelwise baseline gives -0.255%, 70.5%, -0.86% and +0.57%. The five seeds give the same outcome.
+    The voxelwise baseline gives -0.255%, 70.5%, -0.86% and +0.57%. These are medians over voxels of the
+    group map, as in method F. Taken in each subject first and then over subjects, the changes are -0.01%
+    for CBF and -0.35% for CMRO2. The five seeds give the same outcome.
-    With the voxelwise baseline the share is 45% under every seed and the falls are 0, 0, 1, 1 and 1.
+    With the voxelwise baseline, the other reading of the mask, the share is 45% under every seed and
+    the falls are 0, 0, 1, 1 and 1. At the claim's seed that reading has 5 of 11 rises and 0 of 8 falls
+    and so meets the criterion for reproduced. Under the rule that any listed reading may pass the outcome
+    would be reproduced, depending on the seed, and this is proposed.
+  - The criterion allows both baselines for the mask. The recorded outcome takes the single baseline of
+    the code with the regions joined; the voxelwise baseline is the other listed reading.
+  proposed:
+    outcome: reproduced
+    reason: The claims file lists the readings that the paper allows, and a claim is reproduced when it
+      passes under any of them, at its own seed. Other outcomes of this attempt already follow that rule
[... 43 more lines not kept]
```

**Agent**

The record passes the check. I'll correct the round-1 response the verifier found wrong, update the README, and start the final full run.

**Agent calls Bash**

```bash
cd $TMPDIR/d; cat >> rec.py <<'E'
a=yaml.safe_load(open(P))
for r in a['verifications'][0]['results']:
    if r['claim']=='fig3c-discordant-shares-calc':
        x='Added a run that keeps the low-signal voxels; it gives the same outcome.'; assert x in r['response']
        r['response']=r['response'].replace(x,'Added a run that keeps the low-signal voxels; it gives the same outcome with the single baseline, and with the voxelwise one both shares are outside tolerance (corrected in round 2).')
open(P,'w').write(yaml.safe_dump(a,sort_keys=False,allow_unicode=True,width=100))
E
python3 rec.py | tail -1
cd  python3 - <<'E'
p='entries/epp-2025/README.md'; t=open(p).read()
i=t.index('**Semi-quantitative CMRO2.**'); j=t.index('Checks made on the loading code.')
t=t[:i]+'''**Proposed changes.** Three claims recorded as partially reproduced pass under a reading that the claims file lists: fig2d-auditory-clusters-opposed,
fig2d-cmro2-in-clusters (under two of five seeds) and fig4b-mixed-voxels-cmro2-rises. The table gives the outcomes that the second verification round reviewed, and the
change to reproduced is proposed in the attempt record. The section "One rule for claims with several readings" of the main notebook shows the analysis.

**Semi-quantitative CMRO2.** The maps of this kind that the dataset stores do not follow from its BOLD in 38 of 39 subjects, so they are computed here from
the deposited BOLD with the paper's equations. The stored maps seem to share a BOLD series with the stored first-level maps, and that series is not in the dataset.
Eleven outcomes depend on the choice and are marked as resting on an assumption. With the stored maps the discordant share of positive voxels in Fig. 3, both shares of MEM in
Fig. S4, the CBF mask of Fig. S8 and the shares of Fig. 5a would be outside tolerance, and in Fig. 4a concordant voxels would be too many and discordant ones too few. Each of the
three correlations of Fig. 5d would be within tolerance under some reading. The last sections of the main notebook give the numbers of each affected claim with both kinds of map,
at the claim's own seed and for the main readings.

'''+t[j:]
open(p,'w').write(t)
E
grep -n "fig5a\|figs8" $TMPDIR/d/png/c227b.txt | cut -c1-170 | head -40
cd $TMPDIR/d; python3 - <<'E'
t=open('code_edits.py').read(); x="new('c227g','c227h','code','''"
assert t.count(x)==1
t=t.replace(x,"new('c227g','c227g2','markdown','## One rule for claims with several readings')\nnew('c227g2','c227h','code','''")
x="new('c227c','c227d','code','''"; assert t.count(x)==1
t=t.replace(x,"new('c227c','c227c2','markdown','### Fig. 5d with classes and changes from different maps')\nnew('c227c2','c227d','code','''")
x="new('c227e','c227f','code','''"; assert t.count(x)==1
t=t.replace(x,"new('c227e','c227e2','markdown','### How much sub-p067 matters')\nnew('c227e2','c227f','code','''")
open('code_edits.py','w').write(t)
E
python3 edit_nb.py; cd  python tools/entry.py check entries/epp-2025; date -u
```

```
[] 0
0 error(s)
Sat Jan  2 07:58:22 UTC 2027
```

**Agent calls Bash**

```bash
cd  sed -i 's/concordant voxels would be too many and discordant ones too few/concordant voxels would be too many and mixed and discordant ones too few/' entries/epp-2025/README.md; grep -c "mixed and discordant ones" entries/epp-2025/README.md; time python tools/entry.py all entries/epp-2025 2>&1 | tail -15; date -u
```

```
1
Installed kernelspec registry-epp-2025 in executed/epp-2025/.venv/share/jupyter/kernels/registry-epp-2025
0 error(s)
pass  reproduce_epp_2025.ipynb  (2228 s)
pass  reproduce_epp_2025_control_study.ipynb  (504 s)

real	45m50.664s
user	139m16.801s
sys	4m59.481s
Sat Jan  2 08:44:19 UTC 2027
```

**Agent**

Both notebooks pass. Next I'll compare the executed outputs with the development run and with the numbers quoted in the text, then look at the plots as rendered.

**Agent calls Bash**

```bash
cd $TMPDIR/d; cat > ext.py <<'E'
import json,base64,os,re,glob
R=''; n=json.load(open(glob.glob(R+'executed/epp-2025/reproduce_epp_2025.ipynb')[0]))
os.makedirs('fin',exist_ok=True); err=0; nofig=[]
for c in n['cells']:
    if c['cell_type']!='code': continue
    t='';k=0
    for o in c['outputs']:
        if o['output_type']=='stream': t+=''.join(o['text'])
        elif 'data' in o:
            if 'image/png' in o['data']: open(f"fin/{c['id']}_{k}.png",'wb').write(base64.b64decode(o['data']['image/png'])); k+=1
            else: t+='<<OUT>> '+''.join(o['data'].get('text/plain',''))
        elif o['output_type']=='error': err+=1
    open(f"fin/{c['id']}.txt",'w').write(t)
    if '<<OUT>>' in t: print('stray',c['id'],t[-80:])
    if k==0: nofig.append((c['id'],c['metadata'].get('tags')))
print('errors',err,'no figure',nofig)
import difflib
for f in sorted(glob.glob('png/*.txt')):
    b=os.path.basename(f); A,B=open(f).read(),open('fin/'+b).read()
    if A!=B:
        d=[l for l in difflib.unified_diff(A.splitlines(),B.splitlines(),lineterm='',n=0) if l[:1] in'+-' and l[:3] not in('+++','---')]
        print('##',b,len(d)); [print('   ',l[:170]) for l in d[:4]]
E
python3 ext.py; head -3 fin/c001.txt; tail -2 fin/c227h.txt; grep "median without" fin/c021b2.txt
```

```
errors 0 no figure [('c001', None), ('c002', None), ('c004', ['sanity']), ('c035', None), ('c042', None), ('c107', None), ('c145', None), ('c158', None), ('c181', None), ('c189', None), ('c211', None), ('c221', None)]
## c001.txt 4
    -40 main-study subjects read in 0.1 min
    -10 replication subjects read, three times; 0.1 min since the start
    +40 main-study subjects read in 25.6 min
    +10 replication subjects read, three times; 32.1 min since the start
## c021b2.txt 2
    -median: {'implied, deposited': 0.31, 'implied, smoothed': 0.58, 'z, implied': 0.54, 'z, deposited': 0.19, 'z, smoothed': 0.31}
    +median without sub-p029, whose stored maps follow from its BOLD: {'implied, deposited': 0.3, 'implied, smoothed': 0.57, 'z, implied': 0.55, 'z, deposited': 0.19, 'z, smo
## c147.txt 16
    -            2 none (main)    single             34.84             53.22
    -            2 none (main) voxelwise             34.45             51.93
    -            2  60% (code)    single             36.31             49.44
    -            2  60% (code) voxelwise             35.87             48.68
## c150.txt 16
    -            2  none    single       1.575        1.754       1.327        1.472
    -            2  none voxelwise       1.564        1.732       1.379        1.494
    -            2   60%    single       1.589        1.762       1.296        1.406
    -            2   60% voxelwise       1.577        1.748       1.352        1.456
## c153.txt 8
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "as it is now\|def .*fresh\|def .*current\|source_hash\|digest\|stale" tools/entry.py | head -20; cd $TMPDIR/d; grep -A14 "three runs" fin/c147.txt fin/c150.txt | cut -c1-130; cd fin; PY=executed/epp-2025/.venv/bin/python
$PY ../mont.py ../f1.png 800 c011_0.png c017_0.png c021b2_0.png c026_0.png c074_0.png c074_1.png c071_0.png c187_0.png c216_0.png c219_0.png
$PY ../mont.py ../f2.png 800 c227b_0.png c227d_0.png c227f_0.png c227h_0.png c206_0.png c213_0.png c110_0.png c125_0.png c093_0.png c164_0.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/f1.png"
}
```

```
397:            # As for an outcome, only the latest attempt's cells are checked against the entry as it is now.
449:            # Only the latest attempt is held to the claims file as it is now: a later reading of the paper may
461:            # attempt's notebooks and cells are checked only when it was made, not against the entry as it is now
598:    return hashlib.sha256(path.read_bytes()).hexdigest()
612:    return h.hexdigest()
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
743:                        help="run: execute even when the executed copies were made from the entry as it is now")
fin/c147.txt:three runs of the registration, claim's seed:
fin/c147.txt- registration       limit  baseline  % discordant pos  % discordant neg
fin/c147.txt-            1 none (main)    single             34.84             53.22
fin/c147.txt-            1 none (main) voxelwise             34.45             51.93
fin/c147.txt-            1  60% (code)    single             36.31             49.44
fin/c147.txt-            1  60% (code) voxelwise             35.87             48.68
fin/c147.txt-            2 none (main)    single             35.13             52.46
fin/c147.txt-            2 none (main) voxelwise             34.56             51.69
fin/c147.txt-            2  60% (code)    single             36.62             48.78
fin/c147.txt-            2  60% (code) voxelwise             35.96             48.88
fin/c147.txt-            3 none (main)    single             34.89             51.80
fin/c147.txt-            3 none (main) voxelwise             34.54             51.71
fin/c147.txt-            3  60% (code)    single             36.47             48.15
[... 18 more lines not kept]
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/f2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/d/fin; grep -n "fig5c-external\|figs8\|fig5a-task\|fig4a-voxel\|Fig. 4a\|regression, \|fig5d\|figs4\|fig3c-discordant-shares" c227b.txt | cut -c1-175; grep "implied\|largest diff" c105.txt | tail -2; sed -n 1,30p c206.txt | cut -c1-170
```

```
5:Fig. 4a, concordant only, CALC of 30   1410      1221    1689              0.87            1.20
6:          Fig. 4a, mixed, CALC of 30   1943      1736    1525              0.89            0.78
7:Fig. 4a, discordant only, CALC of 30    723       722     465              1.00            0.64
8:Fig. 4a, concordant only, CALC of 40   1410      1406    1901              1.00            1.35
9:          Fig. 4a, mixed, CALC of 40   1943      1926    1686              0.99            0.87
10:Fig. 4a, discordant only, CALC of 40    723       728     473              1.01            0.65
11:     baseline regression, concordant  21813     21806   24283              1.00            1.11
12:     baseline regression, discordant  14548     14212   11735              0.98            0.81
13:         task regression, concordant  21974     22027   24473              1.00            1.11
14:         task regression, discordant  14697     14326   11880              0.97            0.81 
18:           fig3c-discordant-shares-calc                                   CALC-CTRL, % of positive     31        3.1      28.04      23.87           in        OUT
19:           fig3c-discordant-shares-calc                                   CALC-CTRL, % of negative     66        6.6      70.66      61.61           in         in
20:figs4-discordant-shares-other-contrasts                                   CALC-REST, % of positive     36        3.6      32.76      32.76           in         in
21:figs4-discordant-shares-other-contrasts                                   CALC-REST, % of negative     52        5.2      55.79      55.79           in         in
22:figs4-discordant-shares-other-contrasts                                    MEM-CTRL, % of positive     12        1.2      11.57      7.394           in        OUT
23:figs4-discordant-shares-other-contrasts                                    MEM-CTRL, % of negative     54        5.4      57.37      43.49           in        OUT
46:               
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
n=json.load(open('entries/epp-2025/reproduce_epp_2025.ipynb'))
for c in n['cells']:
    if c['id'] in('c012','c015','c021','c021c','c072','c075','c111','c174','c177','c180','c192','c195','c207','c214','c217','c220','c227c','c227e','c227g','c227i') : print('##',c['id']); print(''.join(c['source']))
    if c['id']=='c228': s=''.join(c['source']); i=s.index('**How the'); print(s[i:i+4200])
E
sed -n 585,660p tools/entry.py
```

```
## c012
For sub-r074 in CTRL the OEF file is the CBV map of sub-r075 in CALC, with a median of 3.9 where the
OEF implied by the same subject's CMRO2 and CBF is 0.57. For sub-r073 in CALC the OEF file is that
of sub-r074, which correlates at 0.48 with the implied OEF, against 1.00 for sub-r074. The CMRO2
files, which the claims use, were not made from these OEF files. The OEF that they imply in CALC and
in CTRL correlates at 0.97 within each of the two subjects and at 0.50 or less between them. In
sub-r076 to r079 the OEF files also differ from the OEF implied by CMRO2 and CBF (r = 0.13 to 0.76),
with like medians in three of the four. Which of the two is right there was not settled.
## c015
In MNI and T1w space the file named CALC desc-orig_cmro2 of sub-p029 is identical to the CTRL file.
The T2-space files differ, as they should. The analyses here use the corrected CALC map (desc-CBV).
It equals the product of the subject's own CALC CBF, OEF and arterial oxygen content (ratio 0.97 to
1.03 in 90% of the voxels) and differs from the CTRL map (r = 0.95).
## c021
No stored first-level z map has a value below zero, so the CALC-negative and MEM-negative areas of
the paper cannot be taken from the dataset. For sub-p030, p033, p048 and p064 the stored CALC map
correlates at 0.11 to 0.34 with the map computed here from the same subject's BOLD, where the median
is 0.65, and BOLD changes little inside the stored mask of three of them. The stored
semi-quantitative maps of these four do not fit the deposited BOLD either (r of -0.04 to 0.22 after
smoothing), and fit the stored first-level maps (r = 0.42 to 0.62 where z is above zero). Both kinds
[... 308 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
def ed(f,*P):
    t=open(f).read()
    for a,b in P:
        assert t.count(a)==1,(f,t.count(a),a[:60]); t=t.replace(a,b)
    open(f,'w').write(t)
ed('text_edits.py',("P=[p.replace(a,b) for p in P]","P=[' '.join(p.replace(a,b).split()) for p in P]"),('from a median of 0.31 to 0.57','from a median of 0.30 to 0.57'))
ed('rec.py',('The ratio is 1.00 to 1.02 over the five seeds','The ratio is 1.01 to 1.02 over the five seeds'),('it is 0.54 to 0.59 and','it is 0.51 to 0.59 and'))
ed('code_edits.py',('ax[0, 0].legend(fontsize=7)','ax[0, 0].set_ylim(-10, 21)\nax[0, 0].legend(fontsize=7, loc="upper right")'),
 ('xlabel="difference of medians, discordant minus concordant", ylabel="permutations")','xlabel="difference of medians, discordant minus concordant", ylabel="permutations")\n    ax[1].xaxis.set_major_locator(plt.MaxNLocator(5))'))
E
python3 edit_nb.py; python3 rec.py | head -1
cd 
sed -i 's/runtime_minutes: 42/runtime_minutes: 37/; s/runtime_minutes: 11/runtime_minutes: 8/' entries/epp-2025/entry.yaml
python3 - <<'E'
import json,re
n=json.load(open('entries/epp-2025/reproduce_epp_2025.ipynb'))
for c in n['cells']:
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and re.search(r'\S  \S|TODO',s): print('dbl',c['id'])
    if '—' in s or re.search(r'\brather\b',s): print('word',c['id'])
t=open('entries/epp-2025/README.md').read()+open('entries/epp-2025/epp.py').read(); print('—' in t, re.findall(r'\brather\b',t))
E
python tools/entry.py check entries/epp-2025
cd $TMPDIR/d; export OPENBLAS_NUM_THREADS=4; PY=executed/epp-2025/.venv/bin/python; $PY run.py c068 c071 c206; $PY mont.py c1.png 800 png/c071_0.png png/c206_0.png; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/c1.png"
}
```

```
notes changed: 15 ['fig2b-calc-negative-near-zero', 'fig2d-cmro2-in-clusters', 'fig2d-auditory-clusters-opposed', 'figs3e-cbf-stable-6min', 'fig3c-discordant-shares-calc', 'fig4a-voxel-classes', 'fig4b-mixed-voxels-cbf', 'fig4b-mixed-voxels-cmro2-rises', 'fig4c-baseline-oef-order', 'fig5-baseline-regression-concordant', 'fig5-baseline-regression-discordant', 'fig5c-external-qsm', 'fig5d-cmro2-cbf-correlation', 'fig5d-cmro2-oef-correlation', 'fig5d-cmro2-cbv-correlation']
False []
0 error(s)
c206 20.3 s 
Sat Jan  2 08:45:57 UTC 2027
Shell cwd was reset to
```

Result: no output.

**Agent**

Everything is in place, so this is the final full run. It took 46 minutes last time and has to stay one command, because the tool builds the environment and stamps both notebooks together.

**Agent calls Bash**

```bash
cd  grep -n runtime entries/epp-2025/entry.yaml; python tools/entry.py all entries/epp-2025 2>&1 | tail -5; date -u
```

```
13:  runtime_minutes: 37
16:  runtime_minutes: 8
Installed kernelspec registry-epp-2025 in executed/epp-2025/.venv/share/jupyter/kernels/registry-epp-2025
0 error(s)
pass  reproduce_epp_2025.ipynb  (2220 s)
pass  reproduce_epp_2025_control_study.ipynb  (499 s)
Sat Jan  2 09:31:37 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR/d; python3 - <<'E'
import glob,os,json,re
old={os.path.basename(f):open(f).read() for f in glob.glob('fin/*.txt')}
exec(open('ext.py').read().split('import difflib')[0])
for f,t in old.items():
    n=open('fin/'+f).read()
    if n!=t: print('differs from previous run',f,[l for l in n.splitlines() if l not in t.splitlines()][:3])
E
cd 
python tools/entry.py check entries/epp-2025 &
python3 - <<'E'
import yaml,json,collections
a=yaml.safe_load(open('attempts/epp-2025-01.yaml')); import subprocess
b=yaml.safe_load(subprocess.run(['git','show','HEAD:attempts/epp-2025-01.yaml'],capture_output=True,text=True).stdout)
print(collections.Counter(o['outcome'] for o in a['outcomes']), 'outcome changes',[x['claim'] for x,y in zip(a['outcomes'],b['outcomes']) if x['outcome']!=y['outcome'] or x.get('measured')!=y.get('measured')])
print('proposed',[(o['claim'],o['proposed']['outcome']) for o in a['outcomes'] if o.get('proposed')]); v=a['verifications'][1]
print(len(v['results']),sum(r['agrees'] for r in v['results']),[f['finding'] for f in v['findings']],len(a['findings']))
md=' '.join(''.join(''.join(c['source']) for c in json.load(open('entries/epp-2025/reproduce_epp_2025.ipynb'))['cells'] if c['cell_type']=='markdown').split())
print([i+1 for i in(0,1,2,3,4,5,25) if a['findings'][i]['statement'] not in md])
E
wait; git status --short | grep -v '^?? \.'; PY=executed/epp-2025/.venv/bin/python; cd $TMPDIR/d/fin; $PY ../mont.py ../g1.png 800 c014_0.png c023_0.png c037_0.png c040_0.png c044_0.png c056_1.png c068_0.png c077_1.png c083_0.png c102_0.png c128_0.png c147_0.png c206_0.png c209_0.png c164_1.png c071_0.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/d/g1.png"
}
```

```
errors 0 no figure [('c001', None), ('c002', None), ('c004', ['sanity']), ('c035', None), ('c042', None), ('c107', None), ('c145', None), ('c158', None), ('c181', None), ('c189', None), ('c211', None), ('c221', None)]
differs from previous run c001.txt ['40 main-study subjects read in 25.5 min', '10 replication subjects read, three times; 32.0 min since the start']
differs from previous run c227h.txt ['notebook time: 36.9 min']
Counter({'reproduced': 38, 'partially_reproduced': 20, 'not_reproduced': 5}) outcome changes []
proposed [('fig2d-cmro2-in-clusters', 'reproduced'), ('fig2d-auditory-clusters-opposed', 'reproduced'), ('fig4b-mixed-voxels-cmro2-rises', 'reproduced')]
63 62 [1, 2, 3] 27
[]
0 error(s)
 M attempts/epp-2025-01.yaml
 M entries/epp-2025/README.md
 M entries/epp-2025/entry.yaml
 M entries/epp-2025/epp.py
 M entries/epp-2025/reproduce_epp_2025.ipynb
?? scripts
Shell cwd was reset to
```

Result: no output.

**Message**

[Image: original 1600x2544, displayed at 1258x2000. Multiply coordinates by 1.27 to map to original image.]

**Agent**

The plots are fine as rendered. One last check: `git status` lists an untracked `scripts` folder that I don't recognise.

**Agent calls Bash**

```bash
cd  ls -laR scripts | head -20; git status --short | grep '^??' | tr '\n' ' '; python tools/entry.py check entries/epp-2025; date -u
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  2 07:05 scripts
?? .bash_profile ?? .bashrc ?? .gitconfig ?? .idea ?? .mcp.json ?? .profile ?? .ripgreprc ?? .vscode ?? .zprofile ?? .zshrc ?? scripts 0 error(s)
Sat Jan  2 09:32:24 UTC 2027
```

**Agent**

The round-2 revision of `epp-2025-01` is finished. Both notebooks ran in full (37 and 8 minutes), `entry.py check` gives 0 errors, and nothing is committed or pushed.

## Outcomes
No outcome changed: 38 claims are reproduced, 20 partially reproduced and 5 not reproduced. The verifier agreed with 62 of 63.

The verifier asked for one rule for choosing between readings. I applied the claims file's own rule: a claim is reproduced if it passes under any listed reading at its own seed. Three claims recorded as partially reproduced would then be reproduced, so I entered that under `proposed` for round 3:
- **`fig2d-auditory-clusters-opposed`**, the one disagreement: passes with the voxelwise baseline at all five seeds.
- **`fig4b-mixed-voxels-cmro2-rises`**: passes in one direction at all five seeds, with a ratio of 1.01.
- **`fig2d-cmro2-in-clusters`**: passes at the claim's seed and one other. The verifier called partial fair here.

## Added
- **Stored semi-quantitative maps:** they appear to share a BOLD series with the stored first-level maps, and that series is not in the dataset. Smoothing the deposited BOLD explains only part of the difference. This also covers the four subjects flagged twice.
- **Fig. 5d:** combining computed classes with stored changes does not reproduce it.
- **`sub-p067`:** without this subject, the positive share in `fig3c-discordant-shares-calc` is 27.7%, just below the 27.9% limit. That outcome holds by a small margin.
- **Critical findings 2 and 3:** I added the missing tests. The CMRO2 files of `sub-r073` and `sub-r074` are unaffected, and the corrected map of `sub-p029` is consistent with its own inputs. All three critical ratings stay.
- **Plots:** I added or redrew every plot the report named and looked at the changed ones.

## Corrected
I fixed all the sentences the report listed, in the notebook, record and README. That includes my wrong round-1 reply on low-signal voxels. The Fig. 5d assumptions now say that the figure's own evidence favours the stored maps.

## Not done
- **Still open:** which BOLD series the stored maps came from, and which OEF is right for `sub-r076` to `sub-r079`. The dataset cannot settle either; the first is recorded as a question for the authors.
- **Control study:** distortion correction is still absent, as already stated there.
- **Blocked command:** one deletion of my own temporary files was refused, so they remain in the temp folder, outside the repository.

`git status` also lists untracked names such as `.bashrc` and `scripts`. These are sandbox placeholders and should not be committed.

## End of run

94 turns, 132 minutes, $9.84 at API prices, result: success.
