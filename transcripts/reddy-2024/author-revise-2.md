# reddy-2024 · author-revise-2 · run 53297756186

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git log --oneline | head -3; ls; ls -la entries/reddy-2024 entries/reddy-2024/* transcripts/reddy-2024 paper | head -120; cat transcripts/reddy-2024/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3/tool-results/bqhokra6c.txt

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
Sat Jan  2 12:51:13 UTC 2027
58b1c117 Agent run on reddy-2024: verifier-2 (success)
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
[... 189 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3/tool-results/bqhokra6c.txt"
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

**Agent calls Bash**

```bash
ls attempts | grep reddy; ls -d attempts/reddy* executed/reddy* questions/reddy* claims/reddy* targets/*reddy* 2>/dev/null; cat transcripts/reddy-2024/author-revise-1-report.md entries/reddy-2024/README.md entries/reddy-2024/entry.yaml; df -h .; nproc; free -g; ls ~/.cache /tmp 2>/dev/null | head -30
```

```
reddy-2024-01.yaml
attempts/reddy-2024-01.yaml
claims/reddy-2024.yaml
executed/reddy-2024
The round-1 revision of `reddy-2024-01` is done. Two outcomes changed from reproduced to partially reproduced, so the count is now 18 reproduced, 9 partial, 2 not reproduced and 1 blocked. The full re-run passed in 50 minutes with 0 check errors. Round 1 is recorded under `verifications`, and nothing is committed.

## Outcomes
The verifier was right that I had left out the paper's field-map unwarping when registering the functional images to the T1, without saying so. It is now the main analysis, and that is what changed these two:

- **`s2-activation`, now partial:** the right hand no longer has a large enough cluster in right S2. The outcome also depends on the neighbour rule, which the paper doesn't give.
- **`brainstem-clusters-distinct`, now partial:** right and left hand share 30 voxels, and right hand and right foot share 9 (the paper reports 1).

Without the unwarping, both are still reproduced.

**One disagreement:** the verifier gave `whole-brain-medulla-hands` as reproduced, and I kept it partial. My earlier reason relied on runs that no output shows, so I removed it. In the new maps the left hand has no voxel outside the stand-in region for the cuneate nuclei, under any cluster setting. Both registration variants do give reproduced.

## Added or corrected
- **Cluster threshold (B1):** every whole-brain claim is now shown with residual smoothness measured in functional space (adopted) and in MNI space. Eight claims change with that choice, and each says so.
- **Registration (B2, B3):** fit values are printed and images plotted for every subject. Group results are also given for two other ways of handling the distortion.
- **Outputs the verifier asked for:**
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/reddy-2024 questions/reddy* papers/datasets/reddy* 2>&1; wc attempts/reddy-2024-01.yaml claims/reddy-2024.yaml; cat attempts/reddy-2024-01.yaml | head -c 60000
```

```
<persisted-output>
Output too large (59.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3/tool-results/bumzu3uxz.txt

Preview (first 2KB):
ls: cannot access 'questions/reddy*': No such file or directory
-rw-r--r-- 1 runner runner 267 Jan  2 12:32 papers/datasets/reddy-2024.yaml

executed/reddy-2024:
total 5360
drwxr-xr-x 3 runner runner    4096 Jan  2 12:09 .
drwxr-xr-x 3 runner runner    4096 Jan  2 12:50 ..
-rw-r--r-- 1 runner runner     315 Jan  2 12:09 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 11:05 .venv
-rw-r--r-- 1 runner runner 5466429 Jan  2 12:09 reproduce_reddy_2024.ipynb
-rw-r--r-- 1 runner runner     169 Jan  2 12:09 result.json
  1327  16948 107816 attempts/reddy-2024-01.yaml
   663   7546  48762 claims/reddy-2024.yaml
  1990  24494 156578 total
schema_version: 3
id: reddy-2024-01
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/reddy-2024/sensory.py | head -c 70000
```

```
<persisted-output>
Output too large (59KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3/tool-results/bsbiaghme.txt

Preview (first 2KB):
"""Loading and analysis of OPENNEURO:ds005009 (Reddy et al. 2024, doi:10.1093/cercor/bhae273).

The paper's tools (AFNI 23.2.12, FSL 6.0.7.2) cannot be installed from a Python lock file, so their
methods are written here. Where each part comes from:

- realign: rigid realignment of echo 1 to the scan's Single Band reference (Methods, Functional MRI
  preprocessing; AFNI 3dvolreg). Least squares, cubic interpolation.
- shift_map, unwarp: distortion correction from the field map (Methods; fsl_prepare_fieldmap and
  fugue). Used only for what the dataset does not hold already corrected (echo images).
- gls: 3dREMLfit, that is, restricted maximum likelihood of an ARMA(1,1) noise model per voxel on
  AFNI's default grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, lag-1 correlation not
  negative), noise independent between runs (Methods, Subject-level model; x.GLM_REML_ICA.sh).
- design: x.GLM_REML_ICA.sh, run by run Legendre polynomials to order 4, motion, rejected components
  padded with zeros, and the task.
- bbr: boundary-based registration, the method of FSL's epi_reg (Methods, Whole-brain analysis), on the
  functional image unwarped with the field map, as the paper's "epi_reg with field map unwarping". Direction
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/reddy-2024-01.yaml",
 "limit": 640,
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: reddy-2024-01
3	datasets:
4	- archive: openneuro
5	  id: ds005009
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds005009.v1.0.0
8	  relation: primary
9	paper: doi:10.1093/cercor/bhae273
10	date: '2027-01-02'
11	entry: reddy-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-21
20	  runner:
[... 620 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/reddy-2024-01.yaml",
 "offset": 641,
 "allow_large": true
}
```

```
641	  - The linear registrations sample the images at random, with one fixed seed made from the name of the first claim.
642	    Five seeds were run for the cluster simulation only, as each further registration seed would take about 13 minutes.
643	  - 3dMEMA is a Python port of the one-sample path of AFNI_23.2.12's 3dMEMA.R, and 3dClustSim is rewritten. In that
644	    version the option -max_zeros appears to be read and never applied; the port applies it as documented, and a
645	    run without it is shown. The port has not been compared with output of 3dMEMA itself.
646	  - O4, assumed. The paper names no neighbour rule and no input for 3dFWHMx. Adopted are the ACF of the subject
647	    residuals in functional space and neighbours by faces (smallest cluster 56 voxels). Nothing in the paper favours
648	    one neighbour rule; faces is the first the claims file lists and was adopted in the first version of this attempt.
649	    Functional space is adopted because the Methods convert only the beta and t maps to MNI space (Whole-brain sensory
650	    activation group analysis, paragraph 1) and the published script writes the residuals in functional space (x.GLM_REML_ICA.sh,
651	    -Rerrts). Residuals in MNI space are defensible too, as the simulation runs on the 1 mm MNI grid, and give 166
652	    to 174 voxels (ACF) or 85 (FWHM). All six readings of the claims file are run in both spaces. With the ACF in
653	    MNI space this claim is not reproduced, and with the FWHM there it is reproduced.
654	  assumed: true
655	- claim: whole-brain-medulla-hands
656	  outcome: partially_reproduced
657	  notebook: reproduce_reddy_2024.ipynb
658	  output: claim:whole-brain-medulla-hands
659	  notes: 'Both hands activate the ipsilateral medulla: 330 voxels for the right hand and 175 for the left. The second
660	    part, voxels outside the cuneate nuclei, rests on an assumption, because no atlas of the nuclei could be had:
[... 668 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/reddy-2024/sensory.py",
 "allow_large": true
}
```

```
1	"""Loading and analysis of OPENNEURO:ds005009 (Reddy et al. 2024, doi:10.1093/cercor/bhae273).
2	
3	The paper's tools (AFNI 23.2.12, FSL 6.0.7.2) cannot be installed from a Python lock file, so their
4	methods are written here. Where each part comes from:
5	
6	- realign: rigid realignment of echo 1 to the scan's Single Band reference (Methods, Functional MRI
7	  preprocessing; AFNI 3dvolreg). Least squares, cubic interpolation.
8	- shift_map, unwarp: distortion correction from the field map (Methods; fsl_prepare_fieldmap and
9	  fugue). Used only for what the dataset does not hold already corrected (echo images).
10	- gls: 3dREMLfit, that is, restricted maximum likelihood of an ARMA(1,1) noise model per voxel on
11	  AFNI's default grid (a from 0 to 0.8, b from -0.8 to 0.8, step 0.1, lag-1 correlation not
12	  negative), noise independent between runs (Methods, Subject-level model; x.GLM_REML_ICA.sh).
13	- design: x.GLM_REML_ICA.sh, run by run Legendre polynomials to order 4, motion, rejected components
14	  padded with zeros, and the task.
15	- bbr: boundary-based registration, the method of FSL's epi_reg (Methods, Whole-brain analysis), on the
16	  functional image unwarped with the field map, as the paper's "epi_reg with field map unwarping". Direction
17	  -y: the scans' metadata give it (j-), and the authors' script (PreProc_BRAIN, x.PreProc_TissueReg_func2anat_fmap.sh)
18	  says to try y and -y and keep the one that registers better, which is -y here (notebook, finding-distortion-direction).
19	- y_warp, inverse_shift: that unwarping as a displacement field, so that maps are interpolated once (applywarp).
20	- anat_to_mni: ANTs affine and SyN in place of flirt and fnirt (a deviation: fnirt is not in Python).
[... 1211 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/reddy-2024/.clean-run.json executed/reddy-2024/result.json; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1])); out=open(sys.argv[2],'w')
for i,c in enumerate(nb['cells']):
    out.write(f"\n##### CELL {i} {c['cell_type']} {c['metadata'].get('tags','')}\n"+''.join(c['source'])+"\n")
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',''))
        if 'image/png' in o.get('data',{}): t='[IMG]'
        out.write("--- OUT\n"+t+"\n")
E
python3 $TMPDIR/dump.py executed/reddy-2024/reproduce_reddy_2024.ipynb $TMPDIR/ex.txt; wc $TMPDIR/ex.txt
python3 - <<'E'
import json
a=json.load(open('entries/reddy-2024/reproduce_reddy_2024.ipynb'));b=json.load(open('executed/reddy-2024/reproduce_reddy_2024.ipynb'))
print(len(a['cells']),len(b['cells']),[i for i,(x,y) in enumerate(zip(a['cells'],b['cells'])) if ''.join(x['source'])!=''.join(y['source'])])
E
```

```
{
 "entry": "reddy-2024",
 "hash": "fd5e54d3fd6fec8bca28f0ee18c6cc5ffa7e5de7d95b9c937efb8c10e1ae0c47",
 "finished": 1798891752,
 "results": [
  {
   "notebook": "reproduce_reddy_2024.ipynb",
   "ok": true,
   "seconds": 3823,
   "sha256": "4d4bf46fec85a3b8f1c495f926a0b2796c224bd163b04d4c1c96cefeb4ab8579"
  }
 ]
}
{
 "entry": "reddy-2024",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_reddy_2024.ipynb",
   "ok": true,
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,900p $TMPDIR/ex.txt
```

```
<persisted-output>
Output too large (68.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3/tool-results/b2dve5k7w.txt

Preview (first 2KB):
##### CELL 0 markdown 
# Simultaneous cortical, subcortical and brainstem mapping of sensory activation (Reddy et al. 2024)

Tests the claims of Reddy NA, Clements RG, Brooks JCW, Bright MG (2024), *Cerebral Cortex*,
[doi:10.1093/cercor/bhae273](https://doi.org/10.1093/cercor/bhae273), on
[OPENNEURO:ds005009](https://openneuro.org/datasets/ds005009/versions/1.0.0), snapshot 1.0.0
(doi:10.18112/openneuro.ds005009.v1.0.0). The claims and their criteria are in `claims/reddy-2024.yaml`.

**Version.** The paper cites snapshot 1.0.0, and it is the only snapshot. Files are read into memory at the
versioned address (`urls[0]`) that the snapshot query of OpenNeuro's API returns. The last cell lists every file
read with its id.

**What the dataset holds.** Raw multi-echo functional scans, T1 images and field maps of 15 subjects, and
derivatives: for each of the 60 scans the optimally combined series (225 volumes), the ICA components with the
authors' manual accept and reject labels, and the hand-cut medulla mask. This notebook starts from the combined
series, the components and the labels, and makes the rest: motion parameters, registration to the standard brain,
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "entry.py all\|entry.py run\|seconds\|minutes\|nproc\|cpuinfo\|Model name\|--fresh" transcripts/reddy-2024/author-revise-1.md | cut -c1-300 | tail -60; lscpu | head -20; ls .github/workflows; grep -n "entry.py\|clean-run\|cache" .github/workflows/attempt.yml | head -40
```

```
101:cat entries/reddy-2024/entry.yaml entries/reddy-2024/README.md; ls records claims 2>/dev/null | head; git ls-files | grep -i reddy; nproc; free -g; df -h .
119:  runtime_minutes: 50
430:15 subjects in 56.4 min; seconds per subject: {'sub-01': 849, 'sub-02': 895, 'sub-03': 884, 'sub-04': 843, 'sub-05': 846, 'sub-06': 1186, 'sub-07': 1227, 'sub-08': 1202, 'sub-09': 1144, 'sub-10': 1076, 'sub-11': 577, 'sub-12': 594, 'sub-13': 504, 'sub-14': 507, 'sub-15': 487}
439:   sub stim  run  voxels  bbr_start   bbr  tcorr-1  tcorr+0  tcorr+1   rot  trans  bs_vox  bs_all  shift99  sb_own  seconds
464:8	15 subjects in 56.4 min; seconds per subject: {'sub-01': 849, 'sub-02': 895, 'sub-03': 884, 'sub-04': 843, 'sub-05': 846, 'sub-06': 1186, 'sub-07': 1227, 'sub-08': 1202, 'sub-09': 1144, 'sub-10': 1076, 'sub-11': 577, 'sub-12': 594, 'sub-13': 504, 'sub-14': 507, 'sub-15': 487}
473:17	   sub stim  run  voxels  bbr_start   bbr  tcorr-1  tcorr+0  tcorr+1   rot  trans  bs_vox  bs_all  shift99  sb_own  seconds
538:cat /proc/loadavg; grep -m1 "model name" /proc/cpuinfo
618:         32533431 function calls (28032962 primitive calls) in 548.227 seconds
1136:Running all 15 subjects now (about 35 minutes on four processes), and writing the notebook changes alongside.
1476:15 subjects in 0.3 min; seconds per subject: {'sub-01': 614, 'sub-02': 649, 'sub-03': 651, 'sub-04': 627, 'sub-05': 626, 'sub-06': 834, 'sub-07': 898, 'sub-08': 896, 'sub-09': 838, 'sub-10': 781, 'sub-11': 419, 'sub-12': 470, 'sub-13': 397, 'sub-14': 375, 'sub-15': 380}
1483:   sub stim  run  voxels  bbr_start   bbr  bbr_rigid  tcorr-1  tcorr+0  tcorr+1   rot  trans  bs_vox  bs_all  shift99  sb_own  seconds
1604:seed from the same name. Other registration seeds are not run here, as one more would take about 13 minutes. Outcomes
1744:The check passes and the plots read correctly. I'm starting the official run (about 50 minutes) and writing the attempt record script alongside it.
1749:date -u; python tools/entry.py all en
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1780,1900p transcripts/reddy-2024/author-revise-1.md | cut -c1-1500
```

````
```
File created successfully at: /tmp/claude-1001/record.py (file state is current in your context — no need to Read it back)
```

**Agent**

The official run passed in 50 minutes, inside the 60-minute limit. Now I'm checking that its output matches the cached test the texts were written from, and writing the record.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/record.py'; s=open(p).read()
a="The sub-10 voxel of round 1 now falls outside the mask's right half or below the threshold there, so its cluster size is not given."
assert a in s
s=s.replace(a,"The highest t of sub-10 in the right half of the mask is now 3.5, so the voxel of round 1 (t = 5.3) lies outside it, and its cluster size is not given.")
open(p,'w').write(s)
E
python3 - > $TMPDIR/off.txt <<'E'
[... 100 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 1,420p $TMPDIR/ex.txt | cut -c1-1200 | head -c 29000
```

**Agent calls Bash**

```bash
sed -n 1,420p $TMPDIR/ex.txt | cut -c1-1200 | tail -c +29001 | head -c 29000
```

```
##### CELL 0 markdown 
# Simultaneous cortical, subcortical and brainstem mapping of sensory activation (Reddy et al. 2024)

Tests the claims of Reddy NA, Clements RG, Brooks JCW, Bright MG (2024), *Cerebral Cortex*,
[doi:10.1093/cercor/bhae273](https://doi.org/10.1093/cercor/bhae273), on
[OPENNEURO:ds005009](https://openneuro.org/datasets/ds005009/versions/1.0.0), snapshot 1.0.0
(doi:10.18112/openneuro.ds005009.v1.0.0). The claims and their criteria are in `claims/reddy-2024.yaml`.

**Version.** The paper cites snapshot 1.0.0, and it is the only snapshot. Files are read into memory at the
versioned address (`urls[0]`) that the snapshot query of OpenNeuro's API returns. The last cell lists every file
read with its id.

**What the dataset holds.** Raw multi-echo functional scans, T1 images and field maps of 15 subjects, and
derivatives: for each of the 60 scans the optimally combined series (225 volumes), the ICA components with the
authors' manual accept and reject labels, and the hand-cut medulla mask. This notebook starts from the combined
series, the components and the labels, and makes the rest: motion parameters, registration to the standard brain,
subject models, group tests, tSNR and T2*.

**Tools.** AFNI, FSL and tedana cannot be installed from a Python lock file, so their methods are written in
`sensory.py`, each with its source. The T1 is registered to the template with ANTs in place of FLIRT and FNIRT.
[... 337 more lines not kept]
```

```
rigid only:", "cost", int((fr["cost unwarped"] < fr["cost rigid"]).sum()), "MI at the medulla", int((fr["MI unwarped"] > fr["MI rigid"]).sum()), "of", len(fr),
      "; shift twice better than once:", "cost", int((fr["cost twice"] < fr["cost unwarped"]).sum()), "MI", int((fr["MI twice"] > fr["MI unwarped"]).sum()))
fig, ax = plt.subplots(5, 15, figsize=(19, 7.6)); V_ = W["views"]
for j, (s, r) in enumerate(SUB.items()):
    st = next(k for k in S.STIMS if k in r["reg"])
    for i, (im, v, n_) in enumerate(((r["reg"]["T1"], 0, "T1"), (r["reg"][st]["unwarped"], 0, "functional"), (r["reg"][st]["rigid"], 0, "rigid only"), (r["reg"]["T1"], 1, "T1"), (r["reg"][st]["unwarped"], 1, "functional"))):
        o = [aff[q, 3] + c.start for q, c in enumerate(V_[v]) if isinstance(c, slice)]; a = im[v]; E = [o[0] - .5, o[0] + a.shape[0] - .5, o[1] - .5, o[1] + a.shape[1] - .5]
        ax[i, j].imshow(a.T, origin="lower", cmap="gray", extent=E, vmax=np.percentile(a, 99)); ax[i, j].set(xticks=[], yticks=[])
        for g, c in ((W["brainstem"], "cyan"), (AT["medulla"], "orange")): ax[i, j].contour(g[V_[v]].T.astype(float), levels=[0.5], colors=c, linewidths=0.7, extent=E)
        if j == 0: ax[i, j].set_ylabel(n_ + (", z = -60" if v == 0 else ", x = 2"), fontsize=8)
    ax[0, j].set_title(s, fontsize=8)
fig.suptitle("Registration to the template at the brainstem (cyan) and the medulla mask (orange)"); plt.tight_layout(); plt.show()

--- OUT
T1 against the template, correlation in the brain and within 6 mm of the medulla mask:
sub            sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12  sub-13  sub-14  sub-15
T1_template_r     0.8   0.753   0.782   0.769    0.77   0.769   0.762    0.78   0.795   0.779   0.779   0.771   0.793   0.756   0.754
r_at_medulla    0.948    0.93    0.93   0.941   0.936   0.944   0.951    0.93   0.932   0.926   0.948   0.935   0.944   0.957   0.924

Functional image of run 1 to the T1: boundary cost (lower is be
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
V=executed/reddy-2024/.venv; ls $V/bin | head -30; $V/bin/python -V; $V/bin/python - <<'E'
import numpy, scipy, numba, sys
print(numpy.__version__, scipy.__version__, numba.__version__)
from numpy._core import _multiarray_umath as m
print(m.__cpu_baseline__, m.__cpu_dispatch__, {k:v for k,v in m.__cpu_features__.items() if v})
import threadpoolctl; print(threadpoolctl.threadpool_info())
import ants; print(ants.__version__)
E
NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" $V/bin/python -c "import numpy; print('ok')"
NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES="" $V/bin/python -c "
import numba; print(repr(numba.config.CPU_NAME), repr(numba.config.CPU_FEATURES)); from numba.core.registry import cpu_target as c; print(c.target_context.codegen()._tm_features if hasattr(c.target_context.codegen(),'_tm_features') else '?'); print(c.target_context.codegen().magic_tuple())"
```

**Agent calls Bash**

```bash
sed -n 420,760p $TMPDIR/ex.txt | cut -c1-1500 | head -c 29500
```

**Agent calls Bash**

```bash
sed -n 420,760p $TMPDIR/ex.txt | cut -c1-1500 | tail -c +29501 | head -c 29500
```

```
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
imageio_download_bin
imageio_remove_bin
ipython
ipython3
jsonschema
jupyter
[... 19 more lines not kept]
```

```
which is `-y` (cell above, extra shift -1 against +1). The first version of this notebook left the unwarping out.

- The T1 follows the template closely at the brainstem in every subject (correlation 0.92 to 0.96 around the medulla).
- With the unwarping the boundary cost is lower than with rigid registration in all 30 run-1 scans, and the functional image
  shares more information with the T1 around the medulla in 29 of 30.
- Taking the shift back twice, which would undo the deposited correction and then apply the right one, fits better still
  around the medulla in 30 of 30. So some distortion remains in the analysis as the paper describes it.

Every group result below is therefore also given for two registration variants: *rigid only* and *shift twice*. They
do not decide.


##### CELL 11 markdown 
## Group maps

3dMEMA (M4), randomise (M5), the paired tests and the cluster sizes (O4), used by the sections below.

##### CELL 12 code 
vol = lambda v: S._fill(keep, v)          # the subjects' maps are kept as the values of the voxels in `keep`
SEED = zlib.crc32(b"reddy-2024/s1-contralateral")
[... 321 more lines not kept]
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/one.py <<'E'
import sys, pickle, time, hashlib
sys.path.insert(0, "entries/reddy-2024")
if __name__ == "__main__":
    import sensory as S, numpy as np
    t=time.time(); AT, aff = S.atlases(); W = S.workspace(AT, aff)
    r = S.subject("sub-11", W); pickle.dump(r, open(sys.argv[1], "wb")); print(sys.argv[1], time.time()-t, r["time"])
E
cd $TMPDIR/dev; P=executed/reddy-2024/.venv/bin/python
A5="AVX512F AVX512CD AVX512_KNL AVX512_KNM AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"
$P one.py A.pkl > A.log 2>&1 &
NPY_DISABLE_CPU_FEATURES="$A5" OPENBLAS_CORETYPE=Haswell OPENBLAS_L2_SIZE=2048 NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES="" $P one.py B.pkl > B.log 2>&1 &
NPY_DISABLE_CPU_FEATURES="$A5 AVX2 FMA3" OPENBLAS_CORETYPE=Sandybridge OPENBLAS_L2_SIZE=2048 NUMBA_CPU_NAME=x86-64 NUMBA_CPU_FEATURES="" $P one.py C.pkl > C.log 2>&1 &
wait; tail -5 *.log; cd - >/dev/null; date -u
```

**Agent calls Bash**

```bash
sed -n 760,1300p $TMPDIR/ex.txt | cut -c1-1500 | head -c 29800
```

**Agent calls Bash**

```bash
sed -n 760,1300p $TMPDIR/ex.txt | cut -c1-1500 | tail -c +29801 | head -c 29800
```

**Agent calls Bash**

```bash
sed -n 1300,1900p $TMPDIR/ex.txt | cut -c1-1500 | head -c 29800
```

**Agent calls Bash**

```bash
sed -n 1300,1900p $TMPDIR/ex.txt | cut -c1-1500 | tail -c +29801 | head -c 29800
```

**Agent calls Bash**

```bash
sed -n 1900,2607p $TMPDIR/ex.txt | cut -c1-1500 | head -c 29800
```

**Agent calls Bash**

```bash
sed -n 1900,2607p $TMPDIR/ex.txt | cut -c1-1500 | tail -c +29801 | head -c 29800
```

```
error: unexpected argument '-5' found

  tip: to pass '-5' as a value, use '-- -5'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
Sat Jan  2 13:01:26 UTC 2027
```

```
--- OUT
within 5 mm: clusters with voxels there {7: 23}; lateral hand cluster is 3; cluster sizes {7: 148}; voxels shared with the right-foot map {7: 0}
   highest t there 5.76 at [-5.0, -21.0, 47.0] ; voxels above p < 0.001 23

--- OUT
OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3}, 'MNI ACF': {'not reproduced': 3}, 'MNI FWHM': {'reproduced': 3}} | five seeds: {'reproduced': 5} | registration variants: {'rigid only': 'reproduced', 'shift twice': 'reproduced'}
within 10 mm: clusters with voxels there {7: 98}; lateral hand cluster is 3; cluster sizes {7: 148}; voxels shared with the right-foot map {7: 0}
   highest t there 8.85 at [-7.0, -28.0, 45.0] ; voxels above p < 0.001 107

--- OUT
OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3}, 'MNI ACF': {'not reproduced': 3}, 'MNI FWHM': {'reproduced': 3}} | five seeds: {'reproduced': 5} | registration variants: {'rigid only': 'reproduced', 'shift twice': 'reproduced'}
within 15 mm: clusters with voxels there {7: 98}; lateral hand cluster is 3; cluster sizes {7: 148}; voxels shared with the right-foot map {7: 0}
   highest t there 8.85 at [-7.0, -28.0, 45.0] ; voxels above p < 0.001 108

--- OUT
OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3}, 'MNI ACF': {'not reproduced': 3}, 'MNI FWHM': {'reproduced': 3}} | five seeds: {'reproduced': 5} | registration variants: {'rigid only': 'reproduced', 'shift twice': 'reproduced'}
  clusters above p < 0.001, right hand, left medial wall within 10 mm (size, voxels in the region): [(148, 98), (3, 3), (2, 2), (1, 1)]

--- OUT
[IMG]
[... 405 more lines not kept]
```

```
ctivity is at z = 9.6 mm (center) and 10 (peak), the
hand activity at -1.6 and -2. The six functional-space settings and both registration variants agree. The
outcome depends on the space of the residuals: with ACF smoothness in MNI space both clusters just fail (151
and 165 voxels against 166 or more) and no comparison can be made (not reproduced).

##### CELL 58 markdown 
### insula-foot-only

> For the foot stimulus only, activity was additionally detected in the left posterior insular cortex ( Supplementary Fig. 1 ) in a region close to, but distinct from, the secondary somatosensory cortex

##### CELL 59 code ['claim:insula-foot-only']
ya = np.arange(218) * aff[1, 1] + aff[1, 3]
yi = ya[np.flatnonzero((AT["insula"] & L).any((0, 2)))]; ymid = (yi.min() + yi.max()) / 2
post_ = np.broadcast_to((ya < ymid)[None, :, None], AT["insula"].shape)
def f(r, full=False):
    g = AT["insula"]; n = {s: {sd + " " + ap: GM.n(s, g & m & q, r) for sd, m in (("left", L), ("right", Rt)) for ap, q in (("posterior", post_), ("anterior", ~post_))} for s in S.STIMS}
    p = GM.pos("RF", g & L, r)
    if full: return n, p
    foot = p is not None and p[0][1] < ymid
    hands = n["RH"]["left posterior"] + n["LH"]["left posterior"] + n["LH"]["right posterior"]
[... 97 more lines not kept]
```

```
> At the whole-brain level, no significant cluster of activation related to stimulation of the right foot was detected in the brainstem

##### CELL 65 code ['claim:whole-brain-no-foot-brainstem']
lab = GM.lab("RF"); q = [int(c) for c in np.unique(lab[bsx]) if c]
print("right foot: significant voxels in the brainstem:", GM.n("RF", bsx), "; clusters:", [dict(size=int((lab == c).sum()), in_brainstem=int((lab[bsx] == c).sum()), center=far(S.position(GT["RF"], lab == c, aff))[0]) for c in q])
print("highest t in the right medulla", round(float(GT["RF"][med & Rt].max()), 2), ", left medulla", round(float(GT["RF"][med & L].max()), 2), "; voxels above p < 0.001 in the brainstem, no clustering:", int((GT["RF"][bsx] > tc).sum()))
depth = ndimage.distance_transform_edt(bsx); cb_ = np.any([AT[f"cbl_a_{n}"] for n in LOB], 0)
for c in q:
    g = (lab == c) & bsx; i = tuple(np.round(np.argwhere(lab == c).mean(0)).astype(int))
    print(f"  cluster {c}: {int(g.sum())} of {int((lab == c).sum())} voxels in the brainstem, up to {depth[g].max():.1f} mm inside its edge, {int((g & (depth > 2)).sum())} more than 2 mm inside; z from {np.argwhere(g)[:, 2].min() - 72} to {np.argwhere(g)[:, 2].max() - 72}; in cerebellar lobules I to VI, VIIIa/b {int(((lab == c) & cb_).sum())}; center in a lobule {bool(cb_[i])}; highest t in the brainstem {GT['RF'][g].max():.1f}")
f = lambda r: "reproduced" if GM.n("RF", bsx, r) == 0 else "not reproduced"
judge(f, "whole-brain-no-foot-brainstem")
def f2(r):
    lb = GM.lab("RF", r); return "not reproduced" if any(((lb == c) & bsx & (depth > 2)).any() for c in np.unique(lb[bsx]) if c) else "reproduced"
print("variant, counting only voxels more than 2 mm inside the brainstem's edge:"); judge(f2)
# The atlases overlap: how many of the voxels are brainstem only?
ovl = {"no label of the tested lobules": ~cb_, "no label of the SUIT maximum-probability map": ~AT["cbl_any"], "no SUIT region at 50%": ~AT["cbl_any50"]}
print("voxels of the brainstem region that also car
[... 322 more lines not kept]
```

```
(" - ")
        up = (ts[f"{x} {reg}"] > ts[f"{y} {reg}"]); ok.append(min(1, 6 * p) < 1e-4 and est > 0); allup.append(est > 0)
        print(f"   {n}: {est:.1f} (SE {se:.2f}), z = {est / se:.1f}, p x 3 = {min(1, 3 * p):.1e}, p x 6 = {min(1, 6 * p):.1e}; higher in {int(up.sum())} of 60 scans")
print("OUTCOME (both Bonferroni counts):", "reproduced" if all(ok) else "partially reproduced" if all(allup) else "not reproduced")
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
for a, reg, ref in zip(ax, ("brain", "brainstem"), ((59, 87, 113), (33, 53, 69))):
    a.plot(range(3), ts[[f"{m} {reg}" for m in MOD]].T, color="0.75", lw=0.7); a.plot(range(3), ts[[f"{m} {reg}" for m in MOD]].median(), "ko-", label="median of 60 scans"); a.plot(range(3), ref, "r_", ms=25, mew=2, label="paper (by eye)")
    a.set_xticks(range(3), MOD); a.set(title=f"Median tSNR, {reg}", ylabel="tSNR"); a.legend(fontsize=8)
plt.tight_layout(); plt.show()
--- OUT
brain median tSNR over 60 scans: {'SE': 60.8, 'ME-OC': 88.7, 'ME-ICA': 114.3} ; read by eye in Supplementary Figure 3A: (59, 87, 113)
   ME-OC - SE: 29.3 (SE 1.24), z = 23.7, p x 3 = 1.1e-123, p x 6 = 2.2e-123; higher in 60 of 60 scans
   ME-ICA - ME-OC: 25.9 (SE 1.24), z = 21.0, p x 3 = 5.3e-97, p x 6 = 1.1e-96; higher in 60 of 60 scans
   ME-ICA - SE: 55.2 (SE 1.24), z = 44.7, p x 3 = 0.0e+00, p x 6 = 0.0e+00; higher in 60 of 60 scans
brainstem median tSNR over 60 scans: {'SE': 33.4, 'ME-OC': 53.3, 'ME-ICA': 70.6} ; read by eye in Supplementary Figure 3A: (33, 53, 69)
   ME-OC - SE: 19.6 (SE 0.66), z = 29.7, p x 3 = 2.0e-193, p x 6 = 4.1e-193; higher in 60 of 60 scans
   ME-ICA - ME-OC: 14.5 (SE 0.66), z = 22.0, p x 3 = 2.4e-106, p x 6 = 4.8e-106; higher in 60 of 60 scans
   ME-ICA - SE: 34.1 (SE 0.66), z = 51.7, p x 3 = 0.0e+00, p x 6 = 0.0e+00; higher in 60 of 60 scans
OUTCOME (both Bonferroni counts): reproduced

[... 243 more lines not kept]
```

```
O6 b
   sub S1 hand/foot/shared S2 hand/foot/shared thalamus hand/foot/shared putamen hand/foot/shared cerebellum hand/foot/shared  of either  of smaller
sub-06         836/535/321           164/93/77                    10/1/0                   17/8/0                   352/55/17      0.246       0.593
sub-07          555/163/33            56/35/20                     9/0/0                    0/1/0                    338/78/1      0.043       0.186
sub-08            621/81/9           112/14/11                    10/0/0                   16/0/0                     286/2/0      0.018       0.206
sub-09         613/320/156             74/10/4                     2/0/0                    1/2/0                  349/105/31      0.148       0.434
sub-10             97/41/0               6/3/0                     0/0/0                    0/0/0                     22/32/0      0.000       0.000

--- OUT
median over subjects {'of either': 0.043, 'of smaller': 0.206} ; group, main reading [0. 0.] ; group per region hand/foot/shared {'S1': '1540/1205/0', 'S2': '550/58/0', 'thalamus': '885/80/0', 'putamen': '148/82/0', 'cerebellum': '4016/1475/0'}

--- OUT
OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3}, 'MNI ACF': {'reproduced': 3}, 'MNI FWHM': {'reproduced': 3}} | five seeds: {'reproduced': 5} | registration variants: {'rigid only': 'reproduced', 'shift twice': 'reproduced'}

--- OUT
[IMG]

##### CELL 101 markdown 
**Result: reproduced.** The median overlap of hand and foot over the five subjects is 0.04 of the voxels
active for either and 0.21 of the smaller set; in the group maps it is 0 by both measures. So any overlap in
[... 256 more lines not kept]
```

```
E-s182963173--cb096127f1fadef11938b8fa7fe198bde0de5f11ceb3d4730d663bf7dad0f5e7.nii.gz
sub-05/func/sub-05_task-righthand_run-1_echo-2_bold.nii.gz SHA256E-s167775286--f44c32d9353e9c0c04ebb832bf5222af37bcf1e9fee0f293984ee9a687c80099.nii.gz
sub-05/func/sub-05_task-righthand_run-1_echo-3_bold.nii.gz SHA256E-s158366668--9f232f938378e07526df975594e2a409d73ba7033abbe559f30eb50684f3c6b7.nii.gz
sub-05/func/sub-05_task-righthand_run-1_echo-1_sbref.nii.gz SHA256E-s806493--d35d6c4241142418634fe752472bd885fb65d04be4bbb3fe76556d922f6e8dcc.nii.gz
sub-05/func/sub-05_task-righthand_run-1_echo-1_bold.json 37b68600c24a21cf86bc9166f3d9f8c87bb3cfb2
derivatives/manual_ica/sub-05/sub-05_task-righthand_run-1_desc-icaclassification.tsv b224b241beab7fc9e805b211c9922523dd4a9375
derivatives/ica_components/sub-05/sub-05_task-righthand_run-1_desc-ica.tsv 36091d51ad3dcc73520f182c6fb200741ec0f89b
derivatives/optimally_combined/sub-05/sub-05_task-righthand_run-2_desc-oc.nii.gz SHA256E-s106847649--7555c0ae59aefc0f7e5e1dfc90f714ef124e6831dd1711f5903ac1070f1eb5fe.nii.gz
sub-05/func/sub-05_task-righthand_run-2_echo-1_bold.nii.gz SHA256E-s183357301--7e5e962e6770c8191a6c2ad2c159fa44f6da97d9bff0dc73cb51230e94b2b7f3.nii.gz
sub-05/func/sub-05_task-righthand_run-2_echo-2_bold.nii.gz SHA256E-s167802684--2ed05a5292ef210fb4941a22ccaca07f7fa79b39a49e3a8847b6950c4a9bc848.nii.gz
sub-05/func/sub-05_task-righthand_run-2_echo-3_bold.nii.gz SHA256E-s158156452--76037ab7c47fc4a1245a18258b3cd0c75838ad5b08aed87fbd94826ce6b6aa67.nii.gz
sub-05/func/sub-05_task-righthand_run-2_echo-1_sbref.nii.gz SHA256E-s807254--50af06d7378019e74789372e4e6558c285f64746bdd43c93dcee746fe5e73600.nii.gz
sub-05/func/sub-05_task-righthand_run-2_echo-1_bold.json 074040c180793423dd867eaf9dd18efaae30528f
derivatives/manual_ica/sub-05/sub-05_task-righthand_run-2_desc-icaclassification.tsv af9d3f9e7d28cfc042699d0ffe6ed87041fee19b
derivatives/ica_components/sub-05/sub-05_task-righthand_run-2_desc-ica.tsv 1d0a21aadf655dde320b9367adcf4136e219abbc
derivati
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for f in A B C; do echo "== $f"; cat $f.log | cut -c1-400; done; ls -la; cat > cmp.py <<'E'
import pickle, sys, numpy as np
R={k:pickle.load(open(k+".pkl","rb")) for k in sys.argv[1:]}
ks=list(R)
for k in ks[1:]:
    a,b=R[ks[0]],R[k]
    for i,n in enumerate(("beta","t")):
        x,y=a["maps"]["RF"][i],b["maps"]["RF"][i]; print(ks[0],k,n,"identical",np.array_equal(x,y),"max diff",np.abs(x-y).max(),"median diff",np.median(np.abs(x-y)))
    print("  T1 view identical", np.array_equal(a["reg"]["T1"][0],b["reg"]["T1"][0]), a["reg"]["t1_corr"],b["reg"]["t1_corr"]); print("  f2t diff", np.abs(a["native"]["RF"]["f2t"]-b["native"]["RF"]["f2t"]).max(), "native t diff", np.abs(a["native"]["RF"]["t"]-b["native"]["RF"]["t"]).max())
E
executed/reddy-2024/.venv/bin/python cmp.py A B C; cd  git status --short | head; date -u
```

```
== A
A.pkl 488.46169114112854 {'anat': 249.10539531707764, 'all': 466.75993824005127}
== B
B.pkl 471.2486662864685 {'anat': 209.64027309417725, 'all': 449.2871344089508}
== C
C.pkl 525.0007672309875 {'anat': 247.47795605659485, 'all': 504.502623796463}
total 195540
drwxr-xr-x 2 runner runner     4096 Jan  2 13:01 .
drwx------ 7 runner runner     4096 Jan  2 13:01 ..
-rw-r--r-- 1 runner runner       81 Jan  2 13:00 A.log
-rw-r--r-- 1 runner runner 66734814 Jan  2 13:00 A.pkl
-rw-r--r-- 1 runner runner       79 Jan  2 13:00 B.log
-rw-r--r-- 1 runner runner 66734814 Jan  2 13:00 B.pkl
-rw-r--r-- 1 runner runner       78 Jan  2 13:01 C.log
-rw-r--r-- 1 runner runner 66734814 Jan  2 13:01 C.pkl
-rw-r--r-- 1 runner runner      374 Jan  2 12:52 one.py
A B beta identical True max diff 0.0 median diff 0.0
A B t identical False max diff 1.1920929e-07 median diff 0.0
  T1 view identical True 0.7786897857665545 0.7786897857665545
  f2t diff 0.0 native t diff 2.9802322e-08
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 530,720p transcripts/reddy-2024/author-revise-1.md | cut -c1-220; grep -n "60\b\|runtime\|CORETYPE\|finding-\|claim:" tools/entry.py | head -60
```

````
import ants,inspect
from ants import config
print(inspect.getsource(config))
s=inspect.getsource(ants.registration)
import re
for l in s.split('\n'):
    if 'andom' in l or 'egular' in l: print(l)
E
cat /proc/loadavg; grep -m1 "model name" /proc/cpuinfo
```

```
Sat Jan  2 08:50:11 UTC 2027
total 32
drwxr-xr-x 5 runner runner 4096 Jan  2 06:56 .
drwxr-xr-x 3 runner runner 4096 Jan  2 08:01 ..
-rw-r--r-- 1 runner runner    1 Jan  2 06:56 .gitignore
-rw-r--r-- 1 runner runner    0 Jan  2 06:56 .lock
-rw-r--r-- 1 runner runner   43 Jan  2 06:56 CACHEDIR.TAG
drwxr-xr-x 2 runner runner 4096 Jan  2 06:56 bin
[... 176 more lines not kept]
````

**Agent calls Bash**

```bash
sed -n 1,140p claims/reddy-2024.yaml; grep -n -i "variant\|registration" claims/reddy-2024.yaml | head -40
```

```
# Claims for Reddy, Clements, Brooks & Bright (2024), Cerebral Cortex, "Simultaneous cortical,
# subcortical, and brainstem mapping of sensory activation", doi:10.1093/cercor/bhae273, with data
# in OPENNEURO:ds005009.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (Reader), version pilot-21.
#
# Text read: the article as served by PubMed Central (PMC11212354, JATS XML flattened to text), in
# paper/10.1093-cercor-bhae273.txt (main text, Methods, figure legends), and the supplement as a PDF
# (Supplementary Table 1, Figures 1 to 5, the tSNR methods), read in full. The main figures were not
# supplied. Figures 2 and 3 were read as images from the same PMC deposit, through Europe PMC.
# Figure 4 was seen only as a thumbnail, so the claims on it rest on its legend and the Results. The
# second reader saw Figures 2 to 4 at 800 pixels wide (PMC), and Figure 4 agrees with those claims.
#
# Code read.
# - BrightLab-ANVIL/Reddy_SensoryWholeBrain at b4f5aac35459b076f20a72baab2b8d0aebf1c84a (2024-04-15):
#   the subject-level model (x.GLM_REML_ICA.sh), 3dMEMA (x.GLM_Group_WholeBrain.sh) and randomise
#   (x.GLM_Group_Brainstem.sh). It has no script for clustering, the paired tests, tSNR, the
#   regressor or the medulla mask, and no component labels.
# - BrightLab-ANVIL/PreProc_BRAIN at 4cbe1dc3b704b6532ba6435cc17a8406333581f0 (2025-10-08): a shared
#   preprocessing library. It holds no script for the tedana call or the percent signal change. Its
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/reddy-2024.yaml'))
for c in d['claims']:
    if c['id'] in ('s2-activation','right-hand-fissure-cluster','cerebellum-right-hand-contralateral','whole-brain-no-foot-brainstem','whole-brain-medulla-hands','thalamus-foot-subthreshold','optimal-echo-time','insula-foot-only','m1-somatotopy','subject-level-hand-lateralization'): print('##',c['id'],'\n',c['statement'],'\nQ:',c.get('quote'),'\nC:',c.get('criterion'),'\n')
E
```

```
## s2-activation 
 All three stimuli activate the secondary somatosensory cortex (S2), bilaterally for either hand and only contralaterally for the right foot. 
Q: Secondary somatosensory cortex (S2) activity was also seen for all stimuli; hand stimuli demonstrated bilateral activity, and the foot stimulus demonstrated only contralateral activity 
C: Maps by M1 to M4, region test by M7 in S2 of the Julich histological atlas at 50% (legend of Figure 2), which is the atlas's parietal operculum areas OP1 to OP4 together. Reproduced when each hand has significant voxels in S2 on both sides and the right foot has them on the left and none on the right. Partially reproduced when all three stimuli are active in contralateral S2 but another part fails. Open details O1 to O4. 

## right-hand-fissure-cluster 
 The right-hand stimulus also activates a small region next to the inter-hemispheric fissure, in the leg and foot part of S1. 
Q: For the right-hand task, a small region of activation was also seen next to the inter-hemispheric fissure 
C: Right-hand map by M1 to M4. The paper does not bound the region, and Supplementary Figure 1 labels it "Primary somatosensory cortex (foot)". It is taken as the part of the left pre- and postcentral gyri (Harvard-Oxford, 25%) within 10 mm of the midline. The 10 mm is the registry's bound, not the paper's, and the result at 5 and 15 mm is shown. Reproduced when a significant right-hand cluster, separate from the lateral hand cluster, has voxels there. Partially reproduced when significant right-hand voxels lie there but belong to the lateral cluster. Whether the cluster shares voxels with the significant right-foot cluster in S1 is reported and does not decide, since the paper compares it with the homunculus and not with the foot map. Open details O1 to O4. 

## m1-somatotopy 
 M1 activity lies just anterior to the S1 activity of the same stimulus and follows the motor homunculus. 
Q: Similar to somatosensory cortex activity, locations o
[... 36 more lines not kept]
```

**Agent**

Next I'm editing the helper: pinning the instruction set, and adding the registration variants that three records said "are shown" when no cell shows them.

**Agent calls Bash**

```bash
cp entries/reddy-2024/sensory.py $TMPDIR/sensory.orig.py; cat > $TMPDIR/edit_s.py <<'E'
p='entries/reddy-2024/sensory.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep('''- smoothness, clustsim: 3dFWHMx and 3dClustSim.
"""
import os
''','''- smoothness, clustsim: 3dFWHMx and 3dClustSim.

Rounding. numpy, OpenBLAS and numba choose their instructions by the processor, so the last digits of a sum differ between
machines. Motion correction, registration and the choice of a noise model per voxel pass such differences on to the maps, and
voxel counts near a threshold then change although every seed is fixed. PINNED makes all three use the same instructions
(AVX2 and FMA) on every machine. It works only when this module is imported before numpy.
"""
import os, sys
PINNED = dict(OPENBLAS_CORETYPE="Haswell", OPENBLAS_L2_SIZE="2048", NUMBA_CPU_NAME="haswell", NUMBA_CPU_FEATURES="",
              NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_KNL AVX512_KNM AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")
if "numpy" in sys.modules and any(os.environ.get(k) != v for k, v in PINNED.items()):
    raise ImportError("import sensory before numpy, so that the instruction set can be fixed")
os.environ.update(PINNED)
''')
rep('''            if run == 1:
                fm = {k: to_mni(img''','''            if run == 1:
                out["t2v"].append((st, {k_: to_mni(ts.transpose(2, 1, 0), aff, A, m_, A["fix"], tmp, shift=s_)[keep].astype(np.float32)
                                        for k_, m_, s_ in (("rigid", rigid, None), ("twice", full, 2 * un))}))
                fm = {k: to_mni(img''')
rep('native={}, t2s=[], smooth','native={}, t2s=[], t2v=[], smooth')
rep('''un=a["un"], inv_un=a["inv_un"], dof''','''un=a["un"], inv_un=a["inv_un"], rigid=a["rigid"], full=a["full"], dof''')
rep('''            for st in ("LH", "RF"):
                P = out["native"][st]
                T = np.linalg.inv(P["aff"]) @ np.linalg.inv(P["f2t"]) @ N["f2t"] @ N["aff"]
                K, J, I = np.meshgrid(*[np.arange(n) for n in sh_], indexing="ij")
                # from the right-hand scan to its undistorted position, to the other scan, and back to its distorted one
                ijk = T[:3, :3] @ np.stack([I.ravel(), (J + N["inv_un"]).ravel(), K.ravel()]) + T[:3, 3:4]
                ijk[1] += ndimage.map_coordinates(P["un"], ijk[::-1], order=1, mode="nearest")
                P["near"] = ijk.round().astype(np.int16)
''','''            for st in ("LH", "RF"):
                P = out["native"][st]; P["near"] = {}
                for how in ("unwarped", "rigid", "twice"):
                    (mn, _, inv_n), (mp_, un_p, _) = _geometry(N, how), _geometry(P, how)
                    T = np.linalg.inv(P["aff"]) @ np.linalg.inv(mp_) @ mn @ N["aff"]
                    K, J, I = np.meshgrid(*[np.arange(n) for n in sh_], indexing="ij")
                    # from the right-hand scan to its undistorted position, to the other scan, and back to its distorted one
                    ijk = T[:3, :3] @ np.stack([I.ravel(), (J + inv_n).ravel(), K.ravel()]) + T[:3, 3:4]
                    ijk[1] += ndimage.map_coordinates(un_p, ijk[::-1], order=1, mode="nearest")
                    P["near"][how] = ijk.round().astype(np.int16)
''')
rep('''            N["x"] = x
''','''            N["x"] = x
            N["medulla"] = {"unwarped": (N["regions"]["medulla"], x)}       # the medulla mask and MNI x under each registration
            for how in ("rigid", "twice"):
                mn, _, inv_n = _geometry(N, how); zero = np.zeros(sh_[::-1])
                N["medulla"][how] = (from_mni(work["regions"]["medulla"].astype(np.float32), ta, A, mn, zero, N["aff"], tmp, "nearestNeighbor", inv_n)
                                     .transpose(2, 1, 0) > 0.5, from_mni(work["x"], ta, A, mn, zero, N["aff"], tmp, inv=inv_n).transpose(2, 1, 0))
''')
rep('''def _fill(mask, v):
''','''def _geometry(n, how):
    """Registration to the T1, unwarping and its inverse of one subject map, under the main registration or a variant."""
    if how == "unwarped":
        return n["f2t"], n["un"], n["inv_un"]
    if how == "rigid":
        return n["rigid"], np.zeros_like(n["un"]), np.zeros_like(n["un"])
    return n["full"], 2 * n["un"], inverse_shift(2 * n["un"])


def _fill(mask, v):
''')
rep('''def to_reference(native, values):
    """Move a functional map of another stimulus to the right-hand functional grid, nearest voxel."""
    q = native["near"]; sh''','''def to_reference(native, values, how="unwarped"):
    """Move a functional map of another stimulus to the right-hand functional grid, nearest voxel."""
    q = native["near"][how]; sh''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit_s.py
cat > $TMPDIR/dev/all.py <<'E'
import sys, pickle, time, os
sys.path.insert(0, "entries/reddy-2024")
import sensory as S
if __name__ == "__main__":
    t=time.time(); AT, aff = S.atlases(); W = S.workspace(AT, aff); D=sys.argv[1]
    order = [f"sub-{i:02d}" for i in (6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 11, 12, 13, 14, 15)]
    for r in S.run_subjects(order, W):
        pickle.dump(r, open(f"{D}/{r['sub']}.pkl","wb")); print(r["sub"], round(time.time()-t), {k:round(v) for k,v in r["time"].items()}, round(r["rss"],1), flush=True)
E
mkdir -p $TMPDIR/subs; rm -f $TMPDIR/dev/?.pkl
P=executed/reddy-2024/.venv/bin/python
# quick smoke test of the new geometry code with a stub registration
$P - <<'E'
import sys; sys.path.insert(0,'entries/reddy-2024')
import sensory as S, numpy as np, os
print(os.environ["NUMBA_CPU_NAME"])
n=dict(f2t=np.eye(4),rigid=np.eye(4),full=np.eye(4),un=np.full((4,6,5),.3,np.float32),inv_un=np.full((4,6,5),-.3,np.float32),aff=np.eye(4))
for h in ("unwarped","rigid","twice"): print(h,[float(x.ravel()[0]) for x in S._geometry(n,h)[1:]])
E
python3 -m pyflakes entries/reddy-2024/sensory.py 2>/dev/null || true; date -u
```

```
haswell
unwarped [0.30000001192092896, -0.30000001192092896]
rigid [0.0, 0.0]
twice [0.6000000238418579, -0.6000000238418579]
Sat Jan  2 13:02:56 UTC 2027
```

**Agent**

I'll start the full subject run (about 45 minutes) and, in the same step, write the notebook edits for the outputs and plots the verifier asked for.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; executed/reddy-2024/.venv/bin/python all.py $TMPDIR/subs 2>&1 | tail -20; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_nb.py <<'E'
import json
p='entries/reddy-2024/reproduce_reddy_2024.ipynb'
nb=json.load(open(p)); C=nb['cells']
src={i:''.join(c['source']) for i,c in enumerate(C)}
def rep(i,a,b,n=1):
    assert src[i].count(a)==n,(i,src[i].count(a),a[:100]); src[i]=src[i].replace(a,b)
# ---- 1 imports
rep(1,'''import time, zlib
import matplotlib.pyplot as plt''','''import sensory as S          # first, before numpy: it fixes the instruction set, so that every machine rounds the same way
import json, time, zlib
import matplotlib.pyplot as plt''')
rep(1,'''import statsmodels.formula.api as smf
import sensory as S
''','''import statsmodels.formula.api as smf
import threadpoolctl
''')
rep(1,'''started = time.time()
''','''started = time.time()
from numpy._core._multiarray_umath import __cpu_features__ as cpu_
print("instructions in use: numpy AVX2", cpu_["AVX2"], "and AVX512", any(v for k, v in cpu_.items() if k.startswith("AVX512")), "; OpenBLAS kernels",
      sorted({q.get("architecture") for q in threadpoolctl.threadpool_info() if q["internal_api"] == "openblas"}), "; numba target", S.nb.config.CPU_NAME)
''')
# ---- 7 phase encoding direction
rep(7,'''print("99th percentile''','''pe_ = [json.loads(S.fetch(S.func_path(s, st, r, 1).replace(".nii.gz", ".json")))["PhaseEncodingDirection"] for s in S.ALL for st, r in S.scans(s)]
print("PhaseEncodingDirection in the json files:", {q: pe_.count(q) for q in set(pe_)})
print("99th percentile''')
# ---- 9 registration plot
rep(9,'plt.subplots(5, 15, figsize=(19, 7.6))','plt.subplots(6, 15, figsize=(19, 9.2))')
rep(9,'(r["reg"][st]["rigid"], 0, "rigid only"), ','(r["reg"][st]["rigid"], 0, "rigid only"), (r["reg"][st]["twice"], 0, "shift twice"), ')
# ---- 12 group maps
rep(12,'''print("the same from the 1000 simulations''','''print("range over the five seeds:", {f"{S.Maps.SMOOTH[a]} NN{n}": f"{min(z_)} to {max(z_)}" for a in range(4) for n in (1, 2, 3) for z_ in [[GM.size(a, n, k) for k in range(5)]]})
print("the same from the 1000 simulations''')
rep(12,'''
COND, NEAR = {}, []
''','''
# 3dMEMA's -max_zeros 0.25: a voxel is tested when at least 8 of the 10 subjects have data there. The t of the others is set to 0.
TESTED = {s: vol((np.abs(np.stack(B[s])) > 1e-16).sum(0)) >= 8 for s in S.STIMS}
print("share of the brain mask with data in at least 8 of 10 subjects:", {s: round(float(TESTED[s][brain].mean()), 3) for s in S.STIMS})

COND, NEAR = {}, []
''')
rep(12,'''sd = [f((0, 1, k)) for k in range(5)]; rv = {}''','''sd = [f((0, 1, k)) for k in range(5)]; sm_ = [f((2, 1, k)) for k in range(5)]; rv = {}''')
rep(12,'''five seeds: {cnt(sd)} | registration''','''five seeds: {cnt(sd)} | MNI ACF with faces, five seeds: {cnt(sm_)} | registration''')
rep(12,'''**{"five seeds": " / ".join(cnt(sd))}, **rv)''','''**{"five seeds": " / ".join(cnt(sd)), "MNI ACF seeds": " / ".join(f"{v} {k}" for k, v in cnt(sm_).items())}, **rv)''')
rep(12,'''def table(rows, regions):''','''def margin(label, k, region):
    """The largest cluster with voxels in the region against the smallest significant size, per reading: in how many of the five seeds it passes."""
    big = [max([a for a, _ in GM.sizes(k, region, n, 99)] + [0]) for n in (1, 2, 3)]
    print(f"  {label}, largest cluster by neighbour rule (faces, edges, corners): {big}; smallest significant size over five seeds, and seeds in which it passes:")
    for a in range(4):
        z_ = [[GM.size(a, n, q) for q in range(5)] for n in (1, 2, 3)]
        print(f"    {S.Maps.SMOOTH[a]:12s}", "; ".join(f"{min(v)} to {max(v)}, passes in {sum(b >= q for q in v)} of 5" for b, v in zip(big, z_)))

def table(rows, regions):''')
rep(12,'''def far(p):''','''def view(k, m, axis=2, t=None):
    """A close view of map k through the slice (along `axis`) that holds most voxels of m."""
    q = S.apply_affine(aff, np.argwhere(m)); mm = pd.Series(q[:, axis]).mode().iloc[0]
    return k, axis, int(mm), q.mean(0)

def zoom(panels, regions, title, ncol=3, half=26, names=None):
    """Close views. Yellow to red: significant voxels by t. Blue: above p < 0.001, but in a cluster below the smallest significant size."""
    fig, ax = plt.subplots(int(np.ceil(len(panels) / ncol)), ncol, figsize=(3.5 * ncol, 3.5 * np.ceil(len(panels) / ncol)), squeeze=False, layout="constrained")
    for a in ax.ravel()[len(panels):]: a.axis("off")
    cols = ("cyan", "lime", "magenta")
    for a, (k, d, mm, c) in zip(ax.ravel(), panels):
        i = int(round(mm - aff[d, 3])); cut = lambda v: np.take(v, i, d).T; o = [q for q in range(3) if q != d]; sig = GM.lab(k) > 0; up = (GT[k] > tc) & brain & ~sig
        E = [aff[o[0], 3] - .5, aff[o[0], 3] + brain.shape[o[0]] - .5, aff[o[1], 3] - .5, aff[o[1], 3] + brain.shape[o[1]] - .5]
        a.imshow(cut(W["tpl"]), origin="lower", cmap="gray", extent=E)
        a.imshow(np.ma.array(np.ones_like(cut(W["tpl"])), mask=~cut(up)), origin="lower", cmap=plt.matplotlib.colors.ListedColormap(["#56B4E9"]), extent=E)
        h = a.imshow(np.ma.array(cut(GT[k]), mask=~cut(sig)), origin="lower", cmap="autumn", vmin=4, vmax=10, extent=E)
        for g, col in zip(regions, cols):
            if cut(AT[g]).any(): a.contour(cut(AT[g]).astype(float), levels=[0.5], colors=col, linewidths=1.3, extent=E)
        a.set_xlim(c[o[0]] - half, c[o[0]] + half); a.set_ylim(c[o[1]] - half, c[o[1]] + half)
        a.set(xlabel=f"MNI {'xyz'[o[0]]} (mm)", ylabel=f"MNI {'xyz'[o[1]]} (mm)"); a.set_title(f"{NAME.get(k, {'R-L': 'right - left hand', 'L-R': 'left - right hand'}.get(k))}, {'xyz'[d]} = {mm}", fontsize=10)
    fig.colorbar(h, ax=ax, shrink=0.7, label="t (df 9), significant voxels")
    fig.suptitle(title + "\\nblue: above p < 0.001 but cluster too small; outlines: " + ", ".join(f"{(names or {}).get(g, g)} {c}" for g, c in zip(regions, ("cyan", "green", "magenta"))), fontsize=10); plt.show()

def far(p):''')
# ---- 20 S2
rep(20,'''show(["RH", "LH", "RF"], [(2, 16), (2, 20), (1, -24), (1, -18)], ["S2sum", "S2"], "Significant voxels and S2")''','''margin("right hand, right S2", "RH", AT["S2"] & Rt); margin("right foot, left S2", "RF", AT["S2"] & L)
def s2view(s, m):
    u = (GT[s] > tc) & brain & AT["S2"] & m; return view(s, u if u.any() else AT["S2"] & m & (GT[s] == GT[s][AT["S2"] & m].max()))
zoom([s2view(s, m) for m in (L, Rt) for s in S.STIMS], ["S2"], "S2, left side above and right side below, the slice with most voxels above p < 0.001")''')
# ---- 23
rep(23,'''& AT["S2sum"] & L)); ax.plot''','''& AT["S2"] & L)); ax.plot''')
rep(23,'''q[:, 0] , q[:, 2]''','''q[:, 0], q[:, 2]''')
rep(23,'''title="Left S2: significant voxels, all y (medial is right)"''','''title="Left S2 (each area at 50%): significant voxels, all y (medial is right)"''')
# ---- 26
rep(26,'''show(["RH", "RF"], [(0, -4), (0, -8), (2, 66), (2, 58)], ["S1", "M1"], "Medial wall")''','''margin("right hand, left medial wall", "RH", near10 := (AT["S1all"] | AT["M1all"]) & L & np.broadcast_to((xa <= 10)[:, None, None], L.shape))
for cut in (5, 10, 15):
    w_ = (GM.lab("RH") > 0) & L & np.broadcast_to((xa <= cut)[:, None, None], L.shape); print(f"significant right-hand voxels within {cut} mm of the midline: postcentral gyrus (S1, 25%) {int((w_ & AT['S1all']).sum())}, precentral gyrus (M1, 25%) {int((w_ & AT['M1all']).sum())}, neither {int((w_ & ~AT['S1all'] & ~AT['M1all']).sum())}")
fc = np.isin(GM.lab("RH"), [c for c in np.unique(GM.lab("RH")[near10]) if c]); print("the cluster at the fissure: MNI x, y, z from", S.apply_affine(aff, np.argwhere(fc).min(0)).astype(int).tolist() if fc.any() else None, "to", S.apply_affine(aff, np.argwhere(fc).max(0)).astype(int).tolist() if fc.any() else None)
if fc.any(): v1, v2 = view("RH", fc & near10, 0), view("RH", fc & near10, 2); zoom([v1, v2, ("RF", *v1[1:]), ("RF", *v2[1:])], ["S1all", "M1all"], "The right-hand cluster at the fissure, and the right foot in the same slices", ncol=2, half=32, names={"S1all": "postcentral gyrus (S1)", "M1all": "precentral gyrus (M1)"})''')
# ---- 38 thalamus foot
rep(38,'''decide("right foot, left thalamus", "RF", AT["thal"] & L)''','''decide("right foot, left thalamus", "RF", AT["thal"] & L); margin("right foot, left thalamus", "RF", AT["thal"] & L)''')
# ---- 41
rep(41,'''q = S.apply_affine(aff, np.argwhere(AT["VPL"] & L)); ax.plot(q[:, 0], q[:, 1], ",", color="0.7", zorder=0, label="VPL")''','''q = S.apply_affine(aff, np.argwhere(AT["VPL"] & L)); ax.plot(q[:, 0], q[:, 1], "s", ms=5, color="0.82", zorder=0, label="VPL of the atlas")
for (n_, p_), c in zip((("right hand", h), ("right foot", ft)), ("RH", "RF")): ax.plot(*p_[0][:2], "P", ms=11, color=COL[c], mec="k", label=f"{n_}, center"); ax.plot(*p_[1][:2], "*", ms=14, color=COL[c], mec="k", label=f"{n_}, peak")
ms_ = {"right hand, significant": (GM.lab("RH") > 0) & AT["thal"] & L, "right foot, p < 0.005": low & AT["thal"] & L}; print("voxels of the left thalamus inside the VPL:", {k: f"{int((m & AT['VPL']).sum())} of {int(m.sum())}" for k, m in ms_.items()})''')
rep(41,'''ax.legend(); plt.show()''','''ax.legend(fontsize=7, loc="center left", bbox_to_anchor=(1, 0.5)); plt.show()''')
# ---- 47
src[47]+='''
m_ = (GM.lab("RF") > 0) & Rt
zoom([view("RF", m_ & AT["cbl_a_I-IV"], d) for d in (0, 1, 2)] + [view("RF", m_ & AT["cbl_a_VIIIb"], d) for d in (0, 1, 2)], ["cbl_a_I-IV", "cbl_a_VIIIb", "brainstem50"], "Right foot: lobules I to IV (above) and VIIIb (below)", names={"cbl_a_I-IV": "lobules I to IV", "cbl_a_VIIIb": "VIIIb", "brainstem50": "brainstem"})'''
# ---- 50
rep(50,'''fig, ax = plt.subplots(figsize=(6, 3))
for s in S.STIMS: ax.hist(GT[s][(AT["cbl_a_VIIIa"] | AT["cbl_a_VIIIb"]) & OPP[s]], np''','''margin("right hand, left lobules VIIIa/b", "RH", (AT["cbl_a_VIIIa"] | AT["cbl_a_VIIIb"]) & L)
# Coverage: how much of the contralateral lobules was tested at all
for v in "ab":
    for n in V8: print(f"  O6 {v}, contralateral {n}, voxels tested:", {NAME[s]: f"{int((TESTED[s] & AT[f'cbl_{v}_{n}'] & OPP[s]).sum())} of {int((AT[f'cbl_{v}_{n}'] & OPP[s]).sum())}" for s in S.STIMS}, "; same side:", {NAME[s]: f"{int((TESTED[s] & AT[f'cbl_{v}_{n}'] & IPS[s]).sum())} of {int((AT[f'cbl_{v}_{n}'] & IPS[s]).sum())}" for s in S.STIMS})
g8 = (AT["cbl_a_VIIIa"] | AT["cbl_a_VIIIb"]) & L; un_ = g8 & ~TESTED["RH"]; ns_ = vol((np.abs(np.stack(B["RH"])) > 1e-16).sum(0))
print("right hand, left VIIIa/b, voxels not tested:", int(un_.sum()), "; subjects with data there:", pd.Series(ns_[un_].astype(int)).value_counts().sort_index().to_dict(), "; median z of the voxels tested and not tested:", [int(np.median(np.argwhere(q)[:, 2])) - 72 for q in (g8 & TESTED["RH"], un_) if q.any()])
la_ = ndimage.label((GTall["RH"] > tc) & brain)[0]; sz_ = np.bincount(la_.ravel()); print("with every voxel tested that any subject has data for (3dMEMA as coded), largest cluster above p < 0.001 reaching into left VIIIa/b:", max([int(sz_[c]) for c in np.unique(la_[g8]) if c] + [0]), "voxels")
fig, ax = plt.subplots(figsize=(6, 3))
for s in S.STIMS: ax.hist(GT[s][(AT["cbl_a_VIIIa"] | AT["cbl_a_VIIIb"]) & OPP[s] & TESTED[s]], np''')
rep(50,'''title="t values in contralateral lobules VIIIa/b"''','''title="t values in contralateral lobules VIIIa/b, tested voxels only"''')
# ---- 53/56
rep(53,'''show(["RH", "LH", "RF"], [(2, 2)''','''for s in ("RH", "RF"): margin(f"{NAME[s]}, left putamen", s, AT["putamen"] & L)
show(["RH", "LH", "RF"], [(2, 2)''')
# ---- 59
rep(59,'''show(["RF", "RH", "LH"], [(0, -33), (0, 33), (2, 14), (2, 8)], ["insula", "S2"], "Insula")''','''for s in ("RF", "RH"): margin(f"{NAME[s]}, left posterior insula", s, AT["insula"] & L & post_)
ph = (GM.lab("RH") > 0) & AT["insula"] & L & post_; pf = (GM.lab("RF") > 0) & AT["insula"] & L & post_; ph = ph if ph.any() else pf
v1, v2 = view("RH", ph, 2), view("RH", ph, 0); zoom([(s, *v[1:]) for v in (v1, v2) for s in ("RF", "RH", "LH")], ["insula", "S2"], "Left posterior insula, the slices with most right-hand voxels")''')
# ---- 65
src[65]+='''
v_ = (GM.lab("RF") > 0) & bsx
if v_.any():
    zq = [int(q) for q in np.percentile(np.argwhere(v_)[:, 2] - 72, [15, 50, 85])]; c_ = S.apply_affine(aff, np.argwhere(v_)).mean(0)
    zoom([("RF", 2, q, c_) for q in zq] + [view("RF", v_, 0), view("RF", v_, 1)], ["brainstem50", "cbl_any", "cbl_any50"], "Right foot: significant voxels at the edge of the brainstem", half=24, names={"brainstem50": "brainstem (50%)", "cbl_any": "cerebellum, maximum probability", "cbl_any50": "cerebellar regions at 50%"})'''
# ---- 79
src[79]+='''
margin("left - right, right S2", "L-R", AT["S2"] & Rt)
zoom([view("R-L", (GM.lab("R-L") > 0) & AT["S2"] & L, d) for d in (2, 1)] + [view("L-R", (GT["L-R"] > tc) & AT["S2"] & Rt, d) for d in (2, 1)], ["S2"], "S2 in the paired tests", ncol=2)'''
# ---- 91 T2*
rep(91,'''cb = {v: np.any''','''for v_, n_ in VAR.items(): t2[f"a, registration variant {n_}"] = np.mean([next(m for k in ("LH", "RF", "RH") for st, m in SUB[s]["t2v"] if st == k)[v_] for s in S.ALL], 0)
cb = {v: np.any''')
# ---- 94 single subjects, hands
rep(94,'''def sigmap(sub, st, fam):
    """Significant''','''def sigmap(sub, st, fam, how="unwarped"):
    """Significant''')
rep(94,'''S.to_reference(n, v))''','''S.to_reference(n, v, how))''')
rep(94,'''ref["regions"]["medulla"].ravel()''','''ref["medulla"][how][0].ravel()''')
a=src[94].index('rows = []\nfor s in FIVE:')
src[94]=src[94][:a]+'''def hands(how="unwarped"):
    rows = []
    for s in FIVE:
        m, x_ = (q.ravel() for q in SUB[s]["native"]["RH"]["medulla"][how])
        for st in ("RH", "LH"):
            side = x_ > 0 if st == "RH" else x_ < 0
            for fam in "ab":
                sg, t_, inb = sigmap(s, st, fam, how); rows.append(dict(sub=s, stimulus=NAME[st], fdr=fam, ipsi=int((sg & m & side).sum()), contra=int((sg & m & ~side).sum()), mask_voxels=int((m & inb).sum()), tmax_ipsi=t_[m & inb & side].max(), tmax_contra=t_[m & inb & ~side].max()))
    return pd.DataFrame(rows)
def lateral(H):
    for fam in "ab":
        k = {s: bool((H[(H["sub"] == s) & (H.fdr == fam)].ipsi > H[(H["sub"] == s) & (H.fdr == fam)].contra).all()) for s in FIVE}
        print("FDR over", {"a": "the brain mask", "b": "the medulla mask"}[fam], k, "| OUTCOME", {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}[k["sub-06"] + k["sub-10"]])
H = hands(); print(H.round(2).to_string(index=False)); lateral(H)
for how, n_ in VAR.items():
    Hv = hands(how); print(f"registration variant {n_}, significant voxels ipsilateral/contralateral (FDR a, b):", {f"{s} {NAME[st]}": ", ".join(f"{int(q.ipsi)}/{int(q.contra)}" for q in Hv[(Hv["sub"] == s) & (Hv.stimulus == NAME[st])].itertuples()) for s in FIVE for st in ("RH", "LH")}); lateral(Hv)
fig, ax = plt.subplots(1, 5, figsize=(15, 3.2), sharey=True)
for a, s in zip(ax, FIVE):
    m, x_ = (q.ravel() for q in SUB[s]["native"]["RH"]["medulla"]["unwarped"])
    for st in ("RH", "LH"):
        sg, t_, inb = sigmap(s, st, "a"); k = m & inb; a.plot(x_[k], t_[k], ".", ms=4, color=COL[st], alpha=0.4, label=NAME[st])
        a.plot(x_[k & sg], t_[k & sg], "*", ms=10, color=COL[st], mec="k", mew=0.5, label=f"{NAME[st]}, significant"); a.axhline(t_[sg].min(), color=COL[st], ls="--", lw=1, label=f"{NAME[st]}, threshold")
    a.axvline(0, color="0.6", lw=0.8); a.set(title=s, xlabel="MNI x (mm)")
ax[0].set_ylabel("t, medulla voxels"); ax[-1].legend(fontsize=7, loc="center left", bbox_to_anchor=(1, 0.5)); fig.suptitle("Single subjects: t across the medulla mask (FDR q < 0.001 over the brain mask: stars, and dashed the lowest significant t)", y=1.04); plt.show()'''
# ---- 97 single subjects, foot
src[97]='''# Clusters are formed from all significant voxels of the map and then looked up in the mask, so that a cluster that leaves the mask keeps its size.
def foot(how="unwarped"):
    worst = {}
    for s in FIVE:
        N = SUB[s]["native"]["RH"]; shp = N["mask"].shape; m, x_ = N["medulla"][how]; right = m & (x_ > 0)
        for fam in "ab":
            sg, t_, inb = sigmap(s, "RF", fam, how); g = sg.reshape(shp); tt = t_.reshape(shp); cl = {}
            for n in (1, 3):
                lab, c = ndimage.label(g, ndimage.generate_binary_structure(3, n)); sz = np.bincount(lab.ravel()); cl[n] = [(int(sz[i]), int((lab[right] == i).sum())) for i in np.unique(lab[right]) if i]
            print(s, "FDR", fam, "| right half of the medulla mask: significant voxels", int((g & right).sum()), "| clusters reaching into it (whole size, voxels in it), by faces", cl[1], "any neighbour", cl[3], "| left half", int((g & m & (x_ < 0)).sum()),
                  "| highest t right", round(float(tt[right].max()), 2), "| lowest significant t of the map", round(float(t_[sg].min()), 2) if sg.any() else None, "| MNI x and t of each voxel", [(round(float(x_[tuple(v)]), 1), round(float(tt[tuple(v)]), 1)) for v in np.argwhere(g & right)][:12], "| significant voxels in the whole map", int(g.sum()))
            worst[s, fam] = max([a for a, _ in cl[3]] + [0])
    print("largest cluster (any neighbour) in the right half:", {f"{a} {b}": v for (a, b), v in worst.items()}); return worst
worst = foot()
print("OUTCOME (the right gracile nucleus lies in this half, so no cluster here means none in it):", "reproduced" if max(worst.values()) < 2 else "undecided without the nucleus")
for how, n_ in VAR.items():
    print(f"registration variant {n_}:"); wv = foot(how); print("  OUTCOME", "reproduced" if max(wv.values()) < 2 else "undecided without the nucleus")
fig, ax = plt.subplots(figsize=(7, 3.2))
for i, s in enumerate(FIVE):
    m, x_ = (q.ravel() for q in SUB[s]["native"]["RH"]["medulla"]["unwarped"]); sg, t_, inb = sigmap(s, "RF", "a"); k = m & (x_ > 0) & inb; o = np.argsort(t_[k])
    xx = i + np.linspace(-0.3, 0.3, k.sum()); ax.plot(xx, t_[k][o], ".", color="0.5", ms=4, label="voxel" if i == 0 else None)
    ax.plot(xx[sg[k][o]], t_[k][o][sg[k][o]], "*", color=COL["RF"], ms=10, label=None)
    ax.plot([i - 0.35, i + 0.35], [t_[sg].min()] * 2, color=COL["RH"], lw=2, label="lowest significant t, FDR q < 0.001 over the brain mask" if i == 0 else None)
ax.set_xticks(range(5), FIVE); ax.legend(fontsize=7, loc="lower right"); ax.set(title="Right foot: t values in the right half of the medulla mask", ylabel="t"); plt.show()'''
# ---- 103
rep(103,'''fig, ax = plt.subplots(figsize=(9, 5.2))''','''rng_ = {S.Maps.SMOOTH[a]: (min(z_), max(z_)) for a in range(4) for z_ in [[GM.size(a, 1, k) for k in range(5)]]}; print("range over the five seeds:", rng_)
fig, ax = plt.subplots(figsize=(9, 5.2))''')
rep(103,'''ax.axvline(v, color=c, ls=ls, label=f"{n_}, {v} voxels")''','''ax.axvline(v, color=c, ls=ls, label=f"{n_}, {v} voxels ({rng_[n_][0]} to {rng_[n_][1]} over seeds)"); ax.axvspan(*rng_[n_], color=c, alpha=0.12, lw=0)''')
for i,c in enumerate(C): c['source']=src[i].splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
import ast
for i,c in enumerate(C):
    if c['cell_type']=='code': ast.parse(''.join(c['source']))
print('ok')
E
cp entries/reddy-2024/reproduce_reddy_2024.ipynb $TMPDIR/nb.orig.ipynb; python3 $TMPDIR/edit_nb.py; git diff --stat
```

**Agent calls Bash**

```bash
curl -sf https://raw.githubusercontent.com/afni/afni/AFNI_23.2.12/src/3dClusterize.c | grep -n -i "NN" | head -60; curl -sf https://raw.githubusercontent.com/afni/afni/AFNI_23.2.12/src/3dClustSim.c | grep -n "NN\b\|-NN\|NN=1\|NN1" | head -50
```

```
sub-06 1140 {'anat': 268, 'all': 1118} 3.6
sub-07 1213 {'anat': 270, 'all': 1191} 3.6
sub-08 1214 {'anat': 272, 'all': 1168} 3.6
sub-09 1214 {'anat': 268, 'all': 1119} 3.6
sub-10 2173 {'anat': 263, 'all': 1032} 3.6
sub-01 2173 {'anat': 263, 'all': 810} 3.6
sub-02 2173 {'anat': 270, 'all': 863} 3.6
sub-03 2173 {'anat': 262, 'all': 862} 3.6
sub-04 2803 {'anat': 268, 'all': 847} 3.6
sub-05 2906 {'anat': 269, 'all': 850} 3.6
sub-11 2906 {'anat': 265, 'all': 565} 3.6
sub-12 2906 {'anat': 271, 'all': 597} 3.6
sub-13 3146 {'anat': 272, 'all': 505} 3.6
sub-14 3263 {'anat': 257, 'all': 494} 3.6
sub-15 3293 {'anat': 257, 'all': 491} 3.6
Sat Jan  2 13:58:36 UTC 2027
Shell cwd was reset to
```

```
ok
 entries/reddy-2024/reproduce_reddy_2024.ipynb | 193 +++++++++++++++++++-------
 entries/reddy-2024/sensory.py                 |  52 +++++--
 2 files changed, 179 insertions(+), 66 deletions(-)
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_s2.py <<'E'
p='entries/reddy-2024/sensory.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep('''def clustsim(mask, kernels''','''@nb.njit(cache=True)
def _largest(b, pos, reach):
    """Size of the largest cluster among the voxels listed in `pos` (the True voxels of b), neighbours within `reach` axis steps."""
    seen = np.zeros(b.shape, np.bool_); stack = np.empty((len(pos), 3), np.int64); best = 0
    for s in range(len(pos)):
        if seen[pos[s, 0], pos[s, 1], pos[s, 2]]:
            continue
        seen[pos[s, 0], pos[s, 1], pos[s, 2]] = True; stack[0] = pos[s]; top = 1; n = 0
        while n < top:
            x, y, z = stack[n]; n += 1
            for i in range(-1, 2):
                for j in range(-1, 2):
                    for k in range(-1, 2):
                        u, v, w = x + i, y + j, z + k
                        if abs(i) + abs(j) + abs(k) <= reach and 0 <= u < b.shape[0] and 0 <= v < b.shape[1] and 0 <= w < b.shape[2] \\
                                and b[u, v, w] and not seen[u, v, w]:
                            seen[u, v, w] = True; stack[top, 0] = u; stack[top, 1] = v; stack[top, 2] = w; top += 1
        best = max(best, top)
    return best


def clustsim(mask, kernels''')
rep('''    st = [ndimage.generate_binary_structure(3, j) for j in (1, 2, 3)]
''','')
rep('''            for j in range(3):
                lab, nl = ndimage.label(b, st[j])
                out[k, i, j] = np.bincount(lab.ravel())[1:].max() if nl else 0
''','''            pos = np.argwhere(b)
            for j in range(3):
                out[k, i, j] = _largest(b, pos, j + 1)
''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit_s2.py
cat > $TMPDIR/dev/sim.py <<'E'
import sys,time,importlib.util,os
sys.path.insert(0,"entries/reddy-2024")
import sensory as S, numpy as np, shutil
d=os.environ["TMPDIR"]+"/old"; os.makedirs(d,exist_ok=True); shutil.copy(os.environ["TMPDIR"]+"/sensory.orig.py",d+"/sensory_old.py"); sys.path.insert(0,d); import sensory_old as O
m=S.template("desc-brain_mask")[0]>0
K=[("acf",.72,1.27,6.3),("fwhm",2.85),("acf",.59,2.0,6.7),("fwhm",3.47)]
S.clustsim(m,K,.001,1,0); 
t=time.time(); a=S.clustsim(m,K,.001,6,(5,1)); t1=time.time(); b=O.clustsim(m,K,.001,6,(5,1)); print("new",t1-t,"old",time.time()-t1,"identical",np.array_equal(a,b))
E
cat > $TMPDIR/dev/prof.py <<'E'
import sys,time,cProfile,pstats
sys.path.insert(0,"entries/reddy-2024")
import sensory as S
AT,aff=S.atlases(); W=S.workspace(AT,aff); p=cProfile.Profile(); p.enable(); r=S.subject("sub-11",W); p.disable(); print(r["time"])
pstats.Stats(p).sort_stats("cumulative").print_stats(60)
E
cat > $TMPDIR/dev/nbrun.py <<'E'
import sys, os, json, pickle, io, contextlib, time
D=os.environ["TMPDIR"]; E="entries/reddy-2024"; sys.path.insert(0,E)
import matplotlib; matplotlib.use("Agg")
E_ok=True
if __name__=="__main__":
    only=set(map(int,sys.argv[1].split(","))) if len(sys.argv)>1 else None
    nb=json.load(open(E+"/reproduce_reddy_2024.ipynb")); ns={"__name__":"nb"}; os.makedirs(D+"/fig",exist_ok=True); out=open(D+"/nbout.txt","w"); t0=time.time()
    import numpy
    for i,c in enumerate(nb["cells"]):
        if c["cell_type"]!="code" or i==105 or (only and i not in only|{1,2,4,12}): continue
        src="".join(c["source"])
        if i==2: src='import pickle,os\nSUB={s: pickle.load(open(os.environ["TMPDIR"]+f"/subs/{s}.pkl","rb")) for s in S.ALL}'
        if i==12:
            a="J = dict(zip(jobs, S.run_jobs(list(jobs.values()))))"; assert a in src
            src=src.replace(a,'JP=os.environ["TMPDIR"]+"/J.pkl"\nif os.path.exists(JP): J=pickle.load(open(JP,"rb"))\nelse:\n    '+a+'\n    pickle.dump(J,open(JP,"wb"))\nif 1:\n    pass\nt0=t0')
        plt=sys.modules.get("matplotlib.pyplot"); buf=io.StringIO(); k=[0]
        if plt:
            def show(i=i,k=k):
                for n in plt.get_fignums(): plt.figure(n).savefig(f"{D}/fig/c{i:03d}_{k[0]}.png",dpi=72,bbox_inches="tight"); k[0]+=1
                plt.close("all")
            plt.show=show
        err=None
        with contextlib.redirect_stdout(buf):
            try: exec(compile(src,f"cell{i}","exec"),ns)
            except Exception as e:
                import traceback; err=traceback.format_exc()
        out.write(f"\n##### CELL {i}\n{buf.getvalue()}"); out.flush()
        if err: print("ERROR in cell",i,err[-900:],flush=True)
        if err and i in (1,2,12): break
    print("done",round(time.time()-t0),"s")
E
sed -i 's/^import matplotlib; matplotlib.use("Agg")/import sensory\nimport matplotlib; matplotlib.use("Agg")/' $TMPDIR/dev/nbrun.py
cd $TMPDIR/dev; P=executed/reddy-2024/.venv/bin/python
$P sim.py; for f in 3dClusterize.c afni_cluster.c; do echo "== $f"; curl -s https://raw.githubusercontent.com/afni/afni/AFNI_23.2.12/src/$f | grep -n "NN" | head -25; done; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; P=executed/reddy-2024/.venv/bin/python
$P prof.py > prof.txt 2>&1 & $P nbrun.py 2>&1 | grep -v Warning | tail -60; wait; cut -c1-140 prof.txt | head -75; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/afni/afni/AFNI_23.2.12/src; for f in afni_cluster.c afni_func.c afni_widg.c afni_setup.c afni_environ.c; do curl -s $B/$f | grep -n "nnlev" | head -8 | sed "s/^/$f:/"; done; curl -s "$B/3dClusterize.c" | head -c 200; curl -s "$B/3dclust.c" | grep -n -i "NN1\|faces" | head; curl -s $B/python_scripts/afnipy/afni_proc.py | grep -n "NN" | head; curl -s $B/clusterize.c | head -3
```

```
done 473 s
{'anat': 327.64974188804626, 'all': 518.9977531433105}
         17670306 function calls (15856379 primitive calls) in 518.989 seconds

   Ordered by: cumulative time
   List reduced from 9273 to 60 due to restriction <60>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    1.499    1.499  518.998  518.998 entries/reddy-2024/sensory.py:966(subject)
        1    0.054    0.054  318.040  318.040 entries/reddy-2024/sensory.py:526(anat_to_mn
        4  276.616   69.154  276.694   69.173 executed/reddy-2024/.venv/lib/python3.13/sit
        2   48.501   24.251   48.515   24.258 executed/reddy-2024/.venv/lib/python3.13/sit
        7    3.880    0.554   46.874    6.696 entries/reddy-2024/sensory.py:429(gls)
       25    0.004    0.000   43.042    1.722 entries/reddy-2024/sensory.py:632(bbr)
    12017   11.410    0.001   42.655    0.004 entries/reddy-2024/sensory.py:639(cost)
       50    0.001    0.000   42.190    0.844 executed/reddy-2024/.venv/lib/python3.13/sit
       50    0.010    0.000   42.187    0.844 executed/reddy-2024/.venv/lib/python3.13/sit
    11292    0.072    0.000   41.936    0.004 executed/reddy-2024/.venv/lib/python3.13/sit
     1195    0.013    0.000   41.455    0.035 executed/reddy-2024/.venv/lib/python3.13/sit
     1195    0.004    0.000   41.426    0.035 executed/reddy-2024/.venv/lib/python3.13/sit
[... 52 more lines not kept]
```

```
afni_cluster.c:206:   im3d->vwid->func->clu_nnlev = (int)(-rmm) ;
afni_cluster.c:208:   im3d->vinfo->clusterize_nnlev  = -rmm ;  /* 02 Nov 2018 */
afni_cluster.c:265:     int nnlev=im3d->vinfo->clusterize_nnlev ;
afni_cluster.c:283:       nnlev = -im3d->vedset.param[2];
afni_cluster.c:304:                        MSTUF_INT     , "NN level " , 1 ,     3 , nnlev ,
afni_cluster.c:3138:     sprintf(cmd+strlen(cmd)," -NN %d",im3d->vwid->func->clu_nnlev) ;
afni_cluster.c:3708:     switch( im3d->vwid->func->clu_nnlev ){
afni_cluster.c:3718:       switch( im3d->vwid->func->clu_nnlev ){
afni_widg.c:4086:   im3d->vinfo->clusterize_nnlev = 2 ;  /* 02 Nov 2018 */
404: Not Found156:  "          first nearest neighbors  (-NN1)\n"
170:  "     where '-NNx' is one of '-NN1' or '-NN2' or '-NN3':\n"
171:  "      -NN1 == 1st nearest-neighbor (faces touching) clustering\n"
219:  "   -NN1 or -NN2 or -NN3\n"
245:  "  -NN1        => described earlier;\n"
514:        } else {                       /* mask name stored in NN1 NIML header */
515:          atr = THD_find_string_atr(dset->dblk,"AFNI_CLUSTSIM_NN1") ;
1012:      if( strcmp(argv[nopt],"-NN1") == 0 ){   /* 12 Jul 2017 */
404: Not Found
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_s3.py <<'E'
p='entries/reddy-2024/sensory.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep('''def unwarp(ts, shift):
    """Sample each column at y + shift (voxels), linearly."""
''','''@nb.njit(cache=True)
def _along_y(ts, y0, f, o):
    one = np.float32(1)
    for t in range(ts.shape[0]):
        for k in range(ts.shape[1]):
            for j in range(ts.shape[2]):
                for i in range(ts.shape[3]):
                    a = y0[k, j, i]; w = f[k, j, i]
                    o[t, k, j, i] = ts[t, k, a, i] * (one - w) + ts[t, k, a + 1, i] * w
    return o


@nb.njit(cache=True)
def _trilinear(v, q):
    """scipy.ndimage.map_coordinates(v, q, order=1) for points inside the volume, which it equals bit for bit."""
    o = np.empty(q.shape[1], np.float32)
    for n in range(q.shape[1]):
        i, j, k = int(np.floor(q[0, n])), int(np.floor(q[1, n])), int(np.floor(q[2, n]))
        x, y, z = q[0, n] - i, q[1, n] - j, q[2, n] - k
        s = 0.0
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    s += v[i + a, j + b, k + c] * (x if a else 1 - x) * (y if b else 1 - y) * (z if c else 1 - z)
        o[n] = s
    return o


def unwarp(ts, shift):
    """Sample each column at y + shift (voxels), linearly."""
''')
rep('''    o = np.empty_like(ts)
    for t in range(len(ts)):
        o[t] = np.take_along_axis(ts[t], y0, 1) * (1 - f) + np.take_along_axis(ts[t], y0 + 1, 1) * f
    return o
''','''    return _along_y(ts, y0, f, np.empty_like(ts))
''')
rep('''W = ndimage.map_coordinates(e, w[ok].T, order=1); G = ndimage.map_coordinates(e, g[ok].T, order=1)''','''W = _trilinear(e, w[ok].T); G = _trilinear(e, g[ok].T)''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit_s3.py
cat > $TMPDIR/dev/ident.py <<'E'
import sys,time,os
sys.path.insert(0,"entries/reddy-2024")
import sensory as S, numpy as np; from scipy import ndimage
sys.path.insert(0,os.environ["TMPDIR"]+"/old"); import sensory_old as O
r=np.random.default_rng(0); ts=(r.random((20,44,110,110),np.float32)*900).astype(np.float32); sh=(r.normal(0,2,(44,110,110))).astype(np.float32)
S.unwarp(ts,sh); t=time.time(); a=S.unwarp(ts,sh); t1=time.time(); b=O.unwarp(ts,sh); print("unwarp",t1-t,time.time()-t1,np.array_equal(a,b),a.dtype,b.dtype, np.array_equal(S.unwarp(ts[0],sh),O.unwarp(ts[0],sh)))
e=ts[0].transpose(2,1,0); q=(r.random((40000,3))*(np.array(e.shape)-1.001)+5e-4)
for v in (e,np.asfortranarray(e)):
    S._trilinear(v,q.T); t=time.time(); x=S._trilinear(v,q.T); t1=time.time(); y=ndimage.map_coordinates(v,q.T,order=1); print("tri",t1-t,time.time()-t1,np.array_equal(x,y),y.dtype)
E
cd $TMPDIR/dev; P=executed/reddy-2024/.venv/bin/python; $P ident.py
cat > again.py <<'E'
import sys, pickle, time
sys.path.insert(0, "entries/reddy-2024")
import sensory as S, numpy as np, os
if __name__ == "__main__":
    AT, aff = S.atlases(); W = S.workspace(AT, aff)
    for r in S.run_subjects(sys.argv[1:], W, 2):
        o=pickle.load(open(os.environ["TMPDIR"]+f"/subs/{r['sub']}.pkl","rb")); bad=[]
        def cmp(a,b,w=""):
            if isinstance(a,dict): [cmp(a[k],b[k],w+f"/{k}") for k in a if k not in ("time","rss","seconds")]
            elif isinstance(a,(list,tuple)): [cmp(x,y,w+f"/{i}") for i,(x,y) in enumerate(zip(a,b))]
            elif isinstance(a,np.ndarray):
                if not np.array_equal(a,b,equal_nan=a.dtype.kind=="f"): bad.append(w)
            elif a!=b: bad.append(w)
        cmp(r,o); print(r["sub"],"time",round(r["time"]["all"]),"was",round(o["time"]["all"]),"differences:",bad[:10],flush=True)
E
B=https://raw.githubusercontent.com/afni/afni/AFNI_23.2.12/src; for f in ptaylor/3dClusterize.c 3dClusterize/3dClusterize.c; do curl -s $B/$f | grep -n -- "NN" | head -40; done; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; executed/reddy-2024/.venv/bin/python again.py sub-11 sub-15; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os,re
t=open(os.environ["TMPDIR"]+"/nbout.txt").read()
i=t.index("##### CELL 7"); t=t[i:]
t=re.sub(r"(reproduced'?: \d)\}","\\1}",t)
open(os.environ["TMPDIR"]+"/nb7.txt","w").write(t); print(len(t)); print(t[:28000])
E
```

```
unwarp 0.021256208419799805 0.10852718353271484 True float32 float32 True
tri 0.0006837844848632812 0.0028061866760253906 True float32
tri 0.0006868839263916016 0.0027899742126464844 True float32
269:" -NN {1|2|3}    :Necessary option to specify how many neighbors a voxel\n"
275:"                 that this NN value matches what was used there. (In\n"
276:"                 many AFNI programs, NN=1 is a default choice, but BE\n"
409:"   of 3dClustSim run with NN=1 (here, a cluster threshold volume of 157\n"
418:"        -NN 1                      \\\n"
434:"        -NN 1                      \\\n"
448:"        -NN 1                      \\\n"
460:"        -NN 1                      \\\n"
485:   char blab1[100]="", blab2[100]="", blab3[100]="NN";
490:   int NNTYPE = 0;   // user *needs* to choose? or just make 1 by
503:   float rmm=0;                   // for now, leave as zero to flag using NN neigh val
775:      else if( strcmp(argv[iarg],"-NN") == 0 ) {
777:                     ERROR_exit("Need argument after '-NN'");
778:         NNTYPE = atoi(argv[iarg]);
779:         switch( NNTYPE ) {
784:            ERROR_exit("Need an integer (1, 2 or 3) after '-NN'.");
786:         INFO_message("Neighborhood definition (NN=%d) accepted",
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ["TMPDIR"]+"/nb7.txt").read(); print(t[28000:57000])
E
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
t=open(os.environ["TMPDIR"]+"/nb7.txt").read(); print(t[57000:86000])
E
```

```
sub-11 time 367 was 565 differences: []
sub-15 time 393 was 491 differences: []
Sat Jan  2 14:16:51 UTC 2027
Shell cwd was reset to
```

```
74840
##### CELL 7
volume-by-volume correlation of corrected echo 2 with the deposited series, mean over 60 scans: {'tcorr-1': 0.704, 'tcorr+0': 0.734, 'tcorr+1': 0.79} ; highest for +1 in 60 of 60
sessions: 30
mean cost, deposited image against extra shift: {-3: 0.7613, -2: 0.7478, -1: 0.7537, 0: 0.7661, 1: 0.7921} ; best: {-2: 25, -1: 5}
mean cost, uncorrected echo 2 against shift: {-2: 0.7514, -1: 0.7399, 0: 0.7431, 1: 0.7744, 2: 0.8012} ; best: {-1: 22, 0: 8}
uncorrected echo 2: -1 fits better than +1 in 30 sessions, no shift better than +1 in 30
PhaseEncodingDirection in the json files: {'j-': 60}
99th percentile of the absolute shift in the brain (voxels of 1.73 mm): 3.05 range 2.32 3.83

##### CELL 9
T1 against the template, correlation in the brain and within 6 mm of the medulla mask:
sub            sub-01  sub-02  sub-03  sub-04  sub-05  sub-06  sub-07  sub-08  sub-09  sub-10  sub-11  sub-12  sub-13  sub-14  sub-15
T1_template_r     0.8   0.753   0.782   0.769    0.77   0.769   0.762    0.78   0.795   0.779   0.779   0.771   0.793   0.756   0.754
r_at_medulla    0.948    0.93    0.93   0.941   0.936   0.944   0.951    0.93   0.932   0.926   0.948   0.935   0.944   0.957   0.924

Functional image of run 1 to the T1: boundary cost (lower is better), and mutual information with the T1 around the medulla (higher is better)
   sub stim  cost unwarped  cost rigid  cost twice  MI unwarped  MI rigid  MI twice
sub-01   RH          0.787       0.812       0.766        0.103     0.107     0.256
sub-01   LH          0.786       0.812       0.767        0.108     0.098     0.259
[... 227 more lines not kept]
```

```
'right foot': '4888 of 4952'}
  O6 b, contralateral VIIIb, voxels tested: {'right hand': '3790 of 3804', 'left hand': '4241 of 4242', 'right foot': '3796 of 3804'} ; same side: {'right hand': '4216 of 4242', 'left hand': '3795 of 3804', 'right foot': '4221 of 4242'}
right hand, left VIIIa/b, voxels not tested: 4656 ; subjects with data there: {0: 4535, 5: 6, 6: 21, 7: 94} ; median z of the voxels tested and not tested: [-53, -61]
with every voxel tested that any subject has data for (3dMEMA as coded), largest cluster above p < 0.001 reaching into left VIIIa/b: 13 voxels

##### CELL 53
map  region  left  right  left_strict  right_strict  tmax_left  tmax_right
 RH putamen   148      0            0             0       7.23        5.88
 LH putamen     0    513            0           519       4.53       11.44
 RF putamen    82      0           85             0      11.97        3.26
OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3}, 'MNI ACF': {'partially reproduced': 2, 'reproduced': 1}, 'MNI FWHM': {'reproduced': 3}} | five seeds: {'reproduced': 5} | MNI ACF with faces, five seeds: {'partially reproduced': 3, 'reproduced': 2} | registration variants: {'rigid only': 'reproduced', 'shift twice': 'reproduced'}
  clusters above p < 0.001, right hand, contralateral putamen (size, voxels in the region): [(153, 148), (26, 26), (13, 13), (10, 10)]
  clusters above p < 0.001, left hand, contralateral putamen (size, voxels in the region): [(546, 513), (3, 3), (28, 2), (2, 2)]
  clusters above p < 0.001, right foot, contralateral putamen (size, voxels in the region): [(169, 82), (7, 6), (3, 3), (1, 1)]
  right hand, left putamen, largest cluster by neighbour rule (faces, edges, corners): [153, 158, 174]; smallest significant size over five seeds, and seeds in which it passes:
    native ACF   51 to 57, passes in 5 of 5; 53 to 62, passes in 5 of 5; 55 to 64, passes in 5 of 5
    native FWHM  46 to 5
[... 220 more lines not kept]
```

```
-06 FDR a | right half of the medulla mask: significant voxels 0 | clusters reaching into it (whole size, voxels in it), by faces [] any neighbour [] | left half 0 | highest t right 3.98 | lowest significant t of the map 4.28 | MNI x and t of each voxel [] | significant voxels in the whole map 2334
sub-06 FDR b | right half of the medulla mask: significant voxels 0 | clusters reaching into it (whole size, voxels in it), by faces [] any neighbour [] | left half 0 | highest t right 3.98 | lowest significant t of the map None | MNI x and t of each voxel [] | significant voxels in the whole map 0
sub-07 FDR a | right half of the medulla mask: significant voxels 0 | clusters reaching into it (whole size, voxels in it), by faces [] any neighbour [] | left half 0 | highest t right 4.25 | lowest significant t of the map 4.55 | MNI x and t of each voxel [] | significant voxels in the whole map 856
sub-07 FDR b | right half of the medulla mask: significant voxels 0 | clusters reaching into it (whole size, voxels in it), by faces [] any neighbour [] | left half 0 | highest t right 4.25 | lowest significant t of the map None | MNI x and t of each voxel [] | significant voxels in the whole map 0
sub-08 FDR a | right half of the medulla mask: significant voxels 0 | clusters reaching into it (whole size, voxels in it), by faces [] any neighbour [] | left half 0 | highest t right 3.37 | lowest significant t of the map 4.59 | MNI x and t of each voxel [] | significant voxels in the whole map 230
sub-08 FDR b | right half of the medulla mask: significant voxels 0 | clusters reaching into it (whole size, voxels in it), by faces [] any neighbour [] | left half 0 | highest t right 3.37 | lowest significant t of the map None | MNI x and t of each voxel [] | significant voxels in the whole map 0
sub-09 FDR a | right half of the medulla mask: significant voxels 0 | clusters reaching into it (whole size, voxels in it), by faces [] any neighbour [] | left half 0 | highest t right 3.83 | lowe
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
ls $TMPDIR/fig; curl -s https://raw.githubusercontent.com/afni/afni/AFNI_23.2.12/src/ptaylor/3dClusterize.c | sed -n 266,284p; cd $TMPDIR/fig; executed/reddy-2024/.venv/bin/python - <<'E'
from PIL import Image
def stack(names,out,w=1500):
    ims=[Image.open(n).convert("RGB") for n in names]; W=max(i.width for i in ims); H=sum(i.height for i in ims); o=Image.new("RGB",(W,H),"white"); y=0
    for i in ims: o.paste(i,(0,y)); y+=i.height
    o.save(out); print(out,o.size)
stack(["c020_0.png","c026_0.png"],"s1.png"); stack(["c047_0.png","c047_1.png","c059_0.png"],"s2.png"); stack(["c065_0.png","c065_1.png","c079_1.png"],"s3.png"); stack(["c094_0.png","c097_0.png","c041_0.png","c050_0.png","c023_0.png"],"s4.png"); stack(["c009_0.png","c103_0.png"],"s5.png")
E
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s4.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/s5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/texts.py <<'E'
# conclusion bodies, used for the notebook and for the record's notes
OUT = dict(zip("s1-contralateral s1-somatotopy s2-activation s2-somatotopy right-hand-fissure-cluster m1-contralateral m1-somatotopy thalamus-hands thalamus-foot-subthreshold thalamus-hand-medial-to-foot cerebellum-hands cerebellum-foot cerebellum-right-hand-contralateral putamen-contralateral putamen-somatotopy insula-foot-only whole-brain-medulla-hands whole-brain-no-foot-brainstem brainstem-ipsilateral-clusters brainstem-nuclei brainstem-clusters-distinct brainstem-hand-foot-position paired-hands-whole-brain paired-hands-brainstem tsnr-improvement me-ica-degrees-of-freedom optimal-echo-time subject-level-hand-lateralization subject-level-no-foot-brainstem subject-level-overlap".split(),
  (15,18,21,24,27,30,33,36,39,42,45,48,51,54,57,60,63,66,69,71,74,77,80,83,86,89,92,95,98,101)))
T = {}
T["s1-contralateral"] = "Significant voxels (1 mm) in the contralateral postcentral gyrus: 1585 for the right hand, 2956 for the left hand and 1286 for the right foot. All twelve cluster settings and both registration variants agree."
T["s1-somatotopy"] = "The center of the right-hand activity lies 45 mm from the midline and that of the right-foot activity 7.5 mm. By peak the hand is at 56 mm and the foot at 1 mm. All twelve cluster settings and both registration variants agree."
T["s2-activation"] = ("This outcome is unsettled and leans towards reproduced. All three stimuli are active in contralateral S2. The left hand is active on both sides (116 voxels left, 305 right) and the right foot on the left only (58). The right hand has 550 voxels in left S2 and no significant voxel in right S2. "
  "One right-hand cluster decides: 49 voxels that touch by faces, 29 of them in right S2. The smallest significant size is 56 under the adopted setting (51 to 57 over the five seeds), so it fails by a few voxels. With neighbours by edges or corners it has 89 voxels and passes, so four of the six functional-space settings give reproduced, and so does rigid registration. "
  "Even with faces the Gaussian FWHM lets it pass under four of the five seeds (smallest size 46 to 51). With the ACF in MNI space the foot cluster (135 voxels) is lost too, and the claim is not reproduced. "
  "Faces is an assumption. The help text of 3dClusterize, the program the paper used, says that faces is the default in many AFNI programs, and its examples use it, but AFNI's graphical interface starts with faces or edges, and the paper does not say.")
T["s2-somatotopy"] = "In left S2 the center of the hand activity is at x = -48 mm and its peak at -46, the foot activity at -33 by both. The six functional-space settings and both registration variants agree. The outcome depends on the space of the residuals: with ACF smoothness in MNI space the foot cluster (135 voxels) is below the smallest significant size under every seed and neighbour rule (139 to 200), and no comparison can be made (not reproduced)."
T["right-hand-fissure-cluster"] = ("A separate right-hand cluster of 148 voxels lies at the fissure, with 98 voxels in the left precentral gyrus within 10 mm of the midline (23 within 5 mm). None of its voxels lies in the postcentral gyrus. The criterion takes both gyri together, so it is met through the precentral gyrus alone, and activity in the foot part of S1 itself, which the claim names, is not shown. "
  "The cluster lies at the lower edge of the precentral region (z = 42 to 50). Its peak there is at (-7, -28, 45) with t = 8.85, and it shares no voxel with the right-foot map. The six functional-space settings and both registration variants agree. The outcome depends on the space of the residuals: with ACF smoothness in MNI space the smallest size is 166 voxels or more under the first seed and the cluster is lost (not reproduced). It passes under one of the five seeds.")
T["m1-contralateral"] = "Significant voxels in the contralateral precentral gyrus: 220 for the right hand, 1383 for the left hand and 1101 for the right foot. All twelve cluster settings and both registration variants agree."
T["m1-somatotopy"] = ("One part holds: in M1 the foot is much nearer the midline than the right hand (3 against 34 mm by center, 2 against 32 by peak). The other part, M1 activity in front of S1 activity, holds for all three stimuli by center of mass, and by peak for the left hand and the foot. For the right hand the S1 peak (y = -14, t = 12.55) lies in front of the M1 peak (y = -23). "
  "The next S1 peaks (t = 9.83 and lower) lie at y = -22 to -30. All twelve cluster settings and both registration variants agree, but the part that fails rests on the place of this one S1 peak. In itself the order of the two gyri holds almost by anatomy.")
T["thalamus-hands"] = ("Right hand: 368 significant voxels in the left pulvinar against 161 in the left VPL. Left hand: 254 in the right pulvinar against 206 in the right VPL. Both peaks lie in the pulvinar. All twelve cluster settings and both registration variants agree. The criterion compares counts, and the pulvinar is almost six times larger than the VPL. By share the VPL is the more active: 40% against 16% for the right hand and 54% against 12% for the left. "
  "So the activity reaches the pulvinar, but that it matches the pulvinar more closely than the VPL is only weakly supported.")
T["thalamus-foot-subthreshold"] = ("The second part holds: at p < 0.005 without clustering, 33% of the left VPL is active, none of the right VPL, and 0.8% of the brain. The first part does not: 80 voxels of the left thalamus belong to a cluster of 154 voxels that passes the threshold in the six functional-space settings. The effect is stronger than the paper reports. "
  "With ACF smoothness in MNI space the smallest size is 166 voxels or more under the first seed, this cluster does not pass, and the claim is reproduced. With neighbours by faces that holds under three of the five seeds.")
T["thalamus-hand-medial-to-foot"] = "In the left thalamus the hand activity is at x = -14.5 mm (center) and -14 (peak), the foot activity at -16.7 and -23. The centers differ by about 2 mm, about one acquired voxel, and the peaks by 9 mm. All twelve cluster settings and both registration variants agree. This agrees with the Discussion and Figure 3 and not with the sentence of the Results that puts the foot medial to the hand."
T["cerebellum-hands"] = "Each hand has significant voxels in the ipsilateral lobules V and VI (3382 for the right hand, 4353 for the left) and VIIIa and VIIIb (1767 and 2106), and none on the other side. Both readings of O6, all twelve cluster settings and both registration variants agree."
T["cerebellum-foot"] = "The right foot has 1769 significant voxels in right lobules I to IV and 454 in right VIIIb (988 and 403 with the 50% regions of O6 b). All twelve cluster settings and both registration variants agree."
T["cerebellum-right-hand-contralateral"] = ("No significant voxel lies in the left lobules VIIIa/b for the right hand, under any cluster setting, reading of O6 or registration variant. Before clustering, 31 voxels there are above p < 0.001, in groups of at most 13 voxels that touch by faces (16 by edges or corners), far below the smallest significant size of any setting. The left hand has 28 such voxels on its contralateral side and the foot 2, so the right hand does not stand out. "
  "Part of the region was not tested. With the maximum-probability labels, 12999 of 17655 voxels (74%) have data in at least 8 of 10 subjects, which 3dMEMA asks for here. Of the other 4656, which lie lower, 4535 have data in no subject. The share tested is about the same on the right (73%), where the hand activity is found. With the lobules at 50% almost all is tested (8502 of 8538). So the result holds for the core of these lobules, and activity at their lowest edge cannot be excluded.")
T["putamen-contralateral"] = ("Significant voxels in the contralateral putamen: 148 for the right hand, 513 for the left hand and 82 for the right foot. The six functional-space settings and both registration variants agree. The outcome depends on the space of the residuals: with ACF smoothness in MNI space the right-hand cluster (153 voxels by faces, 158 by edges) is just below the smallest size under the first seed (166 and 174), and the claim is partially reproduced. "
  "The foot cluster (169) passes. With neighbours by corners the hand cluster (174) passes as well and the claim is reproduced, as it is by faces under two of the five seeds.")
T["putamen-somatotopy"] = ("In the left putamen the foot activity is at z = 9.6 mm (center) and 10 (peak), the hand activity at -1.6 and -2. The six functional-space settings and both registration variants agree. The outcome depends on the space of the residuals: with ACF smoothness in MNI space and neighbours by faces or edges the right-hand cluster (153 and 158 voxels) is just below the smallest size under the first seed (166 and 174), and no comparison can be made (not reproduced). "
  "With neighbours by corners both clusters pass and the claim is reproduced, as it is by faces under two of the five seeds.")
T["insula-foot-only"] = ("The right foot has 46 significant voxels in the left posterior insula, as the paper says. The right hand has 45 there too (highest t 7.5), where the paper reports none, and the left hand has none. The hand voxels belong to a cluster of 62 voxels, just above the smallest significant size of 56 (51 to 57 over the five seeds). The six functional-space settings and both registration variants agree. "
  "With the residuals in MNI space the outcome changes: with the Gaussian FWHM (75 to 85 voxels) the hand cluster fails and the claim is reproduced, and with the ACF (139 or more) the foot cluster (135) fails too and it is not reproduced. The foot voxels of the insula and of S2 are one cluster here, so 'distinct from S2' is not seen.")
T["whole-brain-medulla-hands"] = ("Both hands activate the ipsilateral medulla: 331 voxels for the right hand and 171 for the left. The second part, voxels outside the cuneate nuclei, rests on an assumption, because no atlas of the nuclei could be had: it is tested only in places that cannot be cuneate nucleus (the other side, above the mask, the front half of the mask). This can miss voxels that are outside the nuclei. "
  "The right hand has 17 such voxels, 13 of them on the other side within 2 mm of the midline, and the left hand has none. So the ipsilateral part holds for both hands and the second part for the right hand only, in all twelve cluster settings. In both registration variants the left hand has such voxels as well and the claim is reproduced, so the outcome depends on few voxels and on the registration.")
T["whole-brain-no-foot-brainstem"] = ("The right-foot map has 289 significant voxels inside the brainstem region under the adopted setting, and some in every cluster setting and both registration variants. All but one come from a cluster of 1541 voxels centered in the cerebellum at (19, -33, -27). They lie at z = -34 to -19, at the edge of the brainstem toward the cerebellum, and 59 are more than 2 mm inside that edge. "
  "Whether this is cerebellar activity depends on how the atlases are cut. In the maximum-probability map, which labels a voxel however low the probability, all but 22 of the 289 carry a cerebellar label. With the cerebellar regions at 50%, the threshold used for the brainstem, 273 of the 289 carry none. So the atlases do not show that the activity is only cerebellar, and under either the claim fails as the criterion is written (no significant voxel). "
  "No cluster is centered in the brainstem and none reaches the medulla mask, so the paper's sentence may have meant clusters of the brainstem's own. The highest t in the right medulla is 6.55.")
T["brainstem-ipsilateral-clusters"] = ("All three stimuli give significant voxels in the medulla: 405 for the right hand (90% on the right), 217 for the left hand (91% on the left) and 49 for the right foot (39% on the right). The right hand meets the criterion by center and peak. The center of the left hand is on the left (x = -2.5 mm) and its peak on the midline (x = 0). "
  "The foot has two groups. One of 30 voxels, with the peak, lies left of the midline toward the front of the medulla (x = -5 to -1, y = -37 to -35). One of 19 voxels lies on the right at the back (x = 2 to 3, y = -48 to -45), where the gracile nucleus is expected. The center of all foot voxels is at x = -0.5 and the peak at -4. Moving the top of the mask by 4 mm and the two registration variants do not change the outcome.")
T["brainstem-nuclei"] = ("The test needs the borders of the cuneate and gracile nuclei in MNI space. The paper's two sources cannot be had: the atlas of Adil et al. (2021) is served only to registered users, and Paxinos et al. (2012) is a printed book. No public version in MNI space was found on Zenodo, figshare, GitHub or in Lead-DBS. The positions of the clusters are given under brainstem-ipsilateral-clusters. "
  "The hands lie mainly on the correct side, low in the medulla and mostly in its back half. Of the 49 foot voxels, 30 lie left of the midline toward the front, which cannot be the gracile nucleus of the right side, and 19 lie on the right at the back, where it is expected.")
T["brainstem-clusters-distinct"] = ("Right hand and right foot share 9 voxels (paper 1, tolerance 1) and right and left hand share 30, which is 14% of the smaller of the two sets. Left hand and right foot share none. The voxels shared by the hands lie at the midline. Every overlap is less than half of the smaller set. With the top of the mask 4 mm higher or lower the outcome is the same. "
  "It depends on the registration: with rigid registration only, the right hand and the foot share 2 voxels and no other pair shares any, and the claim is reproduced.")
T["brainstem-hand-foot-position"] = ("The right-hand activity is farther from the midline than the foot activity (3.5 against 0.5 mm by center, 6 against 4 by peak) and lower (z = -65 against -59, and -65 against -56). The center and the peak of the foot lie left of the midline, on the wrong side, so this does not support the paper's reading of the foot activity as gracile. "
  "With the shift taken back twice the foot peak is the more lateral one and the claim is partially reproduced.")
T["paired-hands-whole-brain"] = ("All seven regions are active in both contrasts, in the six functional-space settings, both readings of O6 and both registration variants. The outcome depends on the space of the residuals: with ACF smoothness in MNI space the largest S2 cluster of left over right (154 voxels) is below the smallest size under the first seed (166 or more), a region drops out, and the claim is partially reproduced. With neighbours by faces that holds under three of the five seeds.")
T["paired-hands-brainstem"] = "Right over left gives 144 significant voxels, all on the right (lowest corrected p 0.003). Left over right, subthreshold in the paper, gives 55 significant voxels here, all on the left (lowest corrected p 0.002). Both registration variants give the same outcome."
T["tsnr-improvement"] = "Median tSNR rises from 61 (single echo) to 89 (combined) to 114 (ME-ICA) in the brain, and from 33 to 53 to 71 in the brainstem; the paper gives 59, 87, 113 and 33, 53, 69 (read by eye). Every step is far below p = 0.0001 after correction and is seen in all 60 scans."
T["me-ica-degrees-of-freedom"] = "213 degrees of freedom without rejected components. With them the median is 181, with quartiles 170.75 and 190.5 (paper 181, 171, 191), and the median number of rejected components is 32. This fits the component labels of the dataset being the ones the paper used."
T["optimal-echo-time"] = "Median T2* is 53 ms in S1, 54 in S2, 45 in the thalamus, 40 in the putamen, 46 in the cerebellum (48 with O6 b) and 65 in the medulla. Five of six lie in the range widened by 10% (45 to 66 ms), the putamen does not, and only S1 and S2 lie within 50 to 60 ms. The thalamus (45.3) and the medulla (64.6) are close to the bounds. Both registration variants give the same outcome. The paper does not name its \"relevant regions\"."
T["subject-level-hand-lateralization"] = ("In sub-06 the right hand has 6 or 7 significant voxels on the right and none on the left, the left hand 3 to 5 on the left and none on the right. In sub-10 the right hand has 4 on the right and none on the left, the left hand 4 on the left and 2 on the right, a small margin. Both families for the false discovery rate agree. Of the others, sub-08 shows it, sub-09 under one family, and sub-07 has no significant voxel. "
  "With rigid registration the outcome is the same. With the shift taken back twice the left hand of sub-10 has one voxel on each side and the claim is partially reproduced, so sub-10 is not secure.")
T["subject-level-no-foot-brainstem"] = ("No subject has a significant voxel for the foot anywhere in the medulla mask, under either family, so no cluster of the map reaches into it, whatever its size outside. The gracile nucleus on the right lies inside the mask, so the result holds wherever its borders are, and the missing atlas does not matter. "
  "With rigid registration sub-10 has one significant voxel in the right half (t = 5.3), alone and so no cluster; with the shift taken back twice there is none. The outcome is the same in both variants.")
T["subject-level-overlap"] = ("The median overlap of hand and foot over the five subjects is 0.04 of the voxels active for either and 0.21 of the smaller set; in the group maps it is 0 by both measures. So any overlap in the median subject meets the criterion. Subjects vary (0 to 0.23 of the voxels active for either), and sub-10 has no overlap. sub-10 has no significant voxel in the thalamus or putamen, as the paper says. "
  "The false discovery rate is controlled over the brain mask only, as the medulla mask holds none of these regions.")
E
cat > $TMPDIR/edit_txt.py <<'E'
import json, sys, os, textwrap, re
sys.path.insert(0,os.environ["TMPDIR"]); from texts import *
p='entries/reddy-2024/reproduce_reddy_2024.ipynb'
nb=json.load(open(p)); C=nb['cells']; src=[''.join(c['source']) for c in C]
def rep(i,a,b,n=1):
    assert src[i].count(a)==n,(i,src[i].count(a),a[:100]); src[i]=src[i].replace(a,b)
for k,i in OUT.items():
    head=re.match(r"\*\*Result: [^*]+\*\*",src[i]).group(0); src[i]=textwrap.fill(head+" "+T[k],112,break_long_words=False,break_on_hyphens=False)
# header
rep(0,'''ACF smoothness of the subject residuals with neighbours by faces is adopted, as an assumption, and its
  numbers are given.''','''ACF smoothness of the subject residuals with neighbours by faces is adopted, as an assumption, and its
  numbers are given. Faces has some support in the paper's own tool: the help text of `3dClusterize` (AFNI_23.2.12) says that it
  is the default in many AFNI programs, and its examples use it. It is not decisive, since AFNI's graphical interface starts
  with faces or edges. It decides one claim, s2-activation.''')
rep(0,'''claim, and every claim is judged under five seeds, with 200 simulated maps each (3dClustSim's default is 10000). All 1000
together give nearly the same sizes. The linear registrations of ANTs sample the images at random, with one fixed
seed from the same name. Other registration seeds are not run here, as one more would take about 13 minutes. Outcomes
that rest on a few voxels could change with it.
''','''claim, and every claim is judged under five seeds, with 200 simulated maps each (3dClustSim's default is 10000). All 1000
together give nearly the same sizes. The linear registrations of ANTs sample the images at random, with one fixed
seed from the same name. Other registration seeds are not run here, to keep the notebook within its time limit. Outcomes
that rest on a few voxels could change with them.

**Rounding.** An earlier version of this notebook gave slightly different voxel counts on two machines, with the same code and
seeds. Numerical libraries choose their instructions by the processor, which changes the last digits of sums. Head motion
estimates, registration and the choice of a noise model per voxel pass that on to the maps. `sensory.py` now fixes the
instruction set, and the first code cell prints the one in use. Counts of a few voxels should still not be read as exact.
''')
rep(10,'''Every group result below is therefore also given for two registration variants: *rigid only* and *shift twice*. They
do not decide.''','''Every group result below is therefore also given for two registration variants, *rigid only* and *shift twice*, and so are T2* and
the single-subject results in the medulla. They do not decide.''')
rep(102,'''that the claims with small clusters rest on.
''','''that the claims with small clusters rest on. "MNI ACF seeds" counts the outcomes over the five seeds with neighbours by faces.
''')
a=src[104].index("**What decides the partial outcomes.**")
src[104]=src[104][:a]+'''**What decides the partial outcomes.** Several depend on small clusters near the threshold: the foot in the
thalamus, the right hand in the insula and in the right S2. In the medulla the foot activity is mostly left of the
midline, the hands share voxels at the midline, and the left hand is also significant in the paired test.

**What is unsettled.** s2-activation rests on one cluster of 49 voxels where 56 are needed and on the neighbour rule, which the
paper does not give. Four of the six functional-space settings give reproduced.

**What the reproduced outcomes depend on.** Five of them (s2-somatotopy, right-hand-fissure-cluster,
putamen-contralateral, putamen-somatotopy, paired-hands-whole-brain) do not hold in full when the smoothness is the
ACF of residuals in MNI space. right-hand-fissure-cluster is met in the precentral gyrus only, not in S1.
Two (brainstem-hand-foot-position, subject-level-hand-lateralization) become partial when the shift is taken back twice.

**What was not fully tested.** About a quarter of left lobules VIIIa/b (maximum-probability labels) has no data in enough subjects, so
cerebellum-right-hand-contralateral holds for the part that was tested.

**About the dataset.** The distortion correction of the combined series appears to be applied in the wrong direction
(cell `finding-distortion-direction`). The unwarping during registration removes only part of it.
'''
# small output and plot corrections
rep(26,'''print("the cluster at the fissure: MNI x''','''print("the cluster at the fissure: voxels", int(fc.sum()), "; in the postcentral gyrus", int((fc & AT["S1all"]).sum()), ", in the precentral gyrus", int((fc & AT["M1all"]).sum()), ", in neither", int((fc & ~AT["S1all"] & ~AT["M1all"]).sum()), "; MNI x''')
rep(41,'''color=COL[s], label=NAME[s])''','''color=COL[s], label=NAME[s] + {"RH": ", significant", "RF": ", p < 0.005"}[s])''')
rep(50,'''fig, ax = plt.subplots(figsize=(6, 3))''','''print("range of t in the tested voxels:", {NAME[s]: [round(float(q), 2) for q in (GT[s][g_].min(), GT[s][g_].max())] for s in S.STIMS for g_ in [(AT["cbl_a_VIIIa"] | AT["cbl_a_VIIIb"]) & OPP[s] & TESTED[s]]})
print("share tested with the maximum-probability labels, left and right VIIIa/b, right hand:", [round(float(TESTED["RH"][(AT["cbl_a_VIIIa"] | AT["cbl_a_VIIIb"]) & q].mean()), 3) for q in (L, Rt)])
fig, ax = plt.subplots(figsize=(6, 3))''')
rep(50,'np.arange(-5, 10, 0.5)','np.arange(-9, 10, 0.5)')
rep(59,'''zoom([(s, *v[1:]) for v in (v1, v2) for s in ("RF", "RH", "LH")], ["insula", "S2"], "Left posterior insula, the slices with most right-hand voxels")''','''v3 = view("RF", pf if pf.any() else ph, 2)
zoom([(s, *v[1:]) for v in (v1, v2, v3) for s in ("RF", "RH", "LH")], ["insula", "S2"], "Left posterior insula: the slices with most right-hand voxels (rows 1, 2) and most right-foot voxels (row 3)")''')
rep(62,'for v in q][:12])','for v in q][:40])')
rep(73,'''for m in MS: print("  OUTCOME", overlap(m))''','''for m in MS: print("  OUTCOME", overlap(m))
for a_, b_ in (("RH", "LH"), ("RH", "RF")): print(f"voxels shared by {NAME[a_]} and {NAME[b_]}, count by MNI x:", pd.Series(S.apply_affine(aff, np.argwhere(bs("mask", a_) & bs("mask", b_)))[:, 0].astype(int)).value_counts().sort_index().to_dict())''')
rep(97,'''ax.legend(fontsize=7, loc="lower right")''','''ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)''')
for i,c in enumerate(C): c['source']=src[i].splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
t="\n".join(src); assert "\u2014" not in t and not re.search(r"\brather\b",t); print("ok")
E
cp entries/reddy-2024/reproduce_reddy_2024.ipynb $TMPDIR/nb.step1.ipynb; python3 $TMPDIR/edit_txt.py
cd $TMPDIR/dev; executed/reddy-2024/.venv/bin/python nbrun.py 14,17,20,26,41,50,59,62,65,68,73,94,97 2>&1 | tail; grep -A3 "the cluster at the fissure\|range of t in\|share tested\|voxels shared by\|counted as outside\|instructions in use" $TMPDIR/nbout.txt | cut -c1-900; date -u
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else None
import os; print(os.listdir('schemas'))
if s: print(json.dumps(s['properties'].get('verifications') or s['$defs'],indent=0)[:5000])
E
sed -n 535,600p tools/entry.py; head -40 schemas/question* 2>/dev/null; grep -n "def \|README" tools/entry.py | head -60
```

```
ok
ERROR in cell 12 Traceback (most recent call last):
  File "/tmp/claude-1001/dev/nbrun.py", line 25, in <module>
    try: exec(compile(src,f"cell{i}","exec"),ns)
         ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell12", line 14, in <module>
NameError: name 'z' is not defined. Did you mean: 'zz'?

done 25 s
instructions in use: numpy AVX2 True and AVX512 False ; OpenBLAS kernels ['Haswell'] ; numba target haswell
snapshot files: 1121 ; atlas region volumes (mm3):
{'S1': 59496, 'M1': 74190, 'S1all': 63984, 'M1all': 78964, 'insula': 13909, 'S2': 12504, 'S2sum': 19826, 'putamen': 12291, 'HOthal': 18335, 'brainstem50': 30721, 'cbl_a_I-IV': 17964, 'cbl_b_I-IV': 7376, 'cbl_a_V': 16748, 'cbl_b_V': 8342, 'cbl_a_VI': 34538, 'cbl_b_VI': 20311, 'cbl_a_VIIIa': 19089, 'cbl_b_VIIIa': 9686, 'cbl_a_VIIIb': 17066, 'cbl_b_VIIIb': 8046, 'cbl_any': 250456, 'cbl_any50': 133217, 'thal': 12295, 'VPL': 786, 'pulvinar': 4501, 'medulla': 4532}

Sat Jan  2 14:19:34 UTC 2027
Shell cwd was reset to
```

```
['paper-match.schema.json', 'attempt.schema.json', 'claims.schema.json', 'entry.schema.json', 'record.schema.json']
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
[... 186 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

I am the **author** of reproduction attempt `reddy-2024-01` (entry `entries/reddy-2024`) in the repo ` Task: reply to the verifier's **round-2** report (`transcripts/reddy-2024/verifier-2-report.md`), following docs/protocol.md step 6 ("Hand over for verification"). Requirements from the user's message:
- For each point in the report: fix it or say why not. Add any output/plot asked for, and look at each plot added or changed.
- In round 2 **no outcome may change**: keep the verified outcome; if one should change, write it under `proposed` on that outcome (`outcome`, `blocked_by` if blocked, `reason`), analysis shown in the notebook. (So far: no proposal needed.)
- Re-run with `python tools/entry.py all entries/reddy-2024` and make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/reddy-2024-01.yaml`: per claim `agrees`, `outcome` (the one the verifier would give), `reason` (its own words, quote/close paraphrase, nothing added), `response` (what changed). Also the round's `findings` for findings rated `critical` (none is rated critical; the verifier said so: nothing to record there, or omit/state so in `reviewed`). Keep findings in their order, new ones at the end.
- Do not change the claims file (statement, expected, criterion). Verifier "found no misreading of the paper that changes an outcome", so no question for `questions/reddy-2024.yaml` is needed.
- Unreasonable assumption: revise to a better-supported choice, or block as `methods_underspecified`.
- Do **not** commit or push (workflow commits). Prose plain: no em dashes, never the word "rather". YAML plain scalars must not contain ": ".
- Final message: a short report: what changed in the outcomes, what was added or corrected, anything not done and why.
- Every command in the foreground, wait for it; time long commands on a subset first.
- **Time:** run started 12:32 UTC, stopped 17:32 UTC. At **16:47 UTC stop analysing and finish** (write record, run entry checks). Check `date -u` between steps. Last clock seen: 14:16:51 UTC (now about 14:20).
- Notebook must run under 60 min in own run (`--max-minutes` default 60; CI allows 80).

## 2. Key Technical Concepts
- multi-echo fMRI ds005009; sensory.py re-implements 3dREMLfit, BBR, 3dMEMA, randomise/TFCE, 3dClustSim; ANTs for T1→MNI.
- **Root cause of differing executions (verifier's item 2):** same source (hash fd5e54d3fd6f) gave different numbers on different GitHub machines because numpy/OpenBLAS/numba choose instructions by processor (AVX512 vs AVX2); rounding differences propagate through motion correction, registration and noise-model choice. Fixed by pinning the instruction set (`PINNED`) in sensory.py before numpy is imported. The pinned run gives exactly the numbers in the executed copy the verifier read, so the round-1 texts came from a machine with another instruction set.
- Neighbour rule (O4): AFNI_23.2.12 `3dClusterize` help: "-NN {1|2|3} :Necessary option ... (In many AFNI programs, NN=1 is a default choice, but BE SURE YOURSELF!)" and all its examples use `-NN 1`; but AFNI's graphical Clusterize default is NN level 2 (`afni_widg.c:4086 clusterize_nnlev = 2`). So faces (NN=1) has better support (help of the program the paper names, src/ptaylor/3dClusterize.c) but evidence is mixed: s2-activation stays partially reproduced, called **unsettled, leaning towards reproduced**.

## 3. Files and Code Sections

**`entries/reddy-2024/sensory.py`** (edited; original at `$TMPDIR/sensory.orig.py`, TMPDIR=/tmp/claude-1001):
- Docstring "Rounding." paragraph; `PINNED` dict (OPENBLAS_CORETYPE=Haswell, OPENBLAS_L2_SIZE=2048, NUMBA_CPU_NAME=haswell, NUMBA_CPU_FEATURES="", NPY_DISABLE_CPU_FEATURES=AVX512…), ImportError if numpy is loaded before and env not pinned.
- `_geometry(n, how)`; `native[st]["near"]` is now a dict by registration ("unwarped","rigid","twice"); `native["RH"]["medulla"][how] = (mask, x)`; `native` stores `rigid`, `full`; `to_reference(native, values, how="unwarped")`; `out["t2v"]` (T2* under variants for run 1).
- Faster, bit-identical: `_largest` (clustsim), `_along_y` (unwarp), `_trilinear` (bbr).

**`entries/reddy-2024/reproduce_reddy_2024.ipynb`** (code cells edited by `$TMPDIR/edit_nb.py`, applied once; original at `$TMPDIR/nb.orig.ipynb`; 106 cells, indices from 0). Done: cell 1 imports sensory first, prints instruction set; 7 prints PhaseEncodingDirection (60 × j-); 9 adds "shift twice" row; 12 adds seed ranges, `TESTED`, `margin()`, `view()`, `zoom()`, MNI-ACF five seeds in `judge`/`COND` ("MNI ACF seeds"); 20, 26, 47, 59, 65, 79 close-view plots; 23 plots S2 (50%) with right title; 38, 50, 53, 59, 79 `margin` prints; 41 VPL squares + center/peak markers + voxels in VPL; 50 coverage of VIIIa/b, tested-only histogram; 91 T2* registration variants; 94 and 97 registration variants, thresholds, stars, legend outside; 103 seed ranges/bands.
**Markdown (conclusion) cells have NOT yet been edited.** Still to edit: cells 0, 6?, 8, 10, 15, 18?, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60, 63, 66, 69, 71, 74, 77, 80, 83, 92, 95, 98, 102, 104 as below.
Small code fix still wanted in cell 26: the printed "neither" counts cover all clusters (40/198/755); print for the fissure cluster `fc` itself how many of its 148 voxels are postcentral (0), precentral (98), neither (50).

**`attempts/reddy-2024-01.yaml`**: outcomes' notes/deviations, round-1 responses, findings; not yet edited. `README.md` and `entry.yaml` (runtime_minutes 50): not yet edited.

Helper scripts in `$TMPDIR`: `dev/nbrun.py [cells]` runs the notebook on cached `subs/*.pkl` and `J.pkl`, output `nbout.txt`, figures `fig/cNNN_k.png` (run from `$TMPDIR/dev` with `executed/reddy-2024/.venv/bin/python`); `nb7.txt` holds the output from cell 7 on; `ex.txt` is the old executed dump; `dump.py` dumps an executed notebook to text.

### Numbers for the texts (pinned run; adopted seed unless stated)
Thresholds by seeds, faces: native ACF 56 (51–57), native FWHM 51 (46–51), MNI ACF 166 (139–176; all rules 139–200), MNI FWHM 85 (75–85); pooled 55/48/160/81. AVG all rules native ACF 51–64.
- s1-contralateral: 1585, 2956, 1286. s1-somatotopy unchanged (45/7.5; 56/1).
- s2-activation: LH 116 left, 305 right; RF 58 left, 0 right; RH 550 left, 0 right; deciding right S2 cluster 49 voxels (29 in S2) by faces, 89 by edges or corners; ACF/faces thresholds 51–57 passes 0/5 seeds; FWHM/faces 46–51 passes 4/5; edges/corners pass 5/5 native and MNI FWHM; 4 of 6 functional-space readings reproduced; RF cluster 135, lost under MNI ACF in all 5 seeds (not reproduced); rigid only reproduced; shift twice partial.
- s2-somatotopy: hand x −48/−46, foot −33/−33; foot cluster 135; MNI ACF not reproduced in all 5 seeds.
- right-hand-fissure-cluster: 148 voxels; 98 within 10 mm, 23 within 5 mm, all precentral, **0 postcentral**; peak (−7,−28,45) t 8.8 (8.85); cluster spans x −10..−2, y −29..−20, z 42..50; 0 shared with foot; lower edge of M1 outline; "foot part of S1" not shown; MNI ACF faces passes in 1 of 5 seeds.
- m1-contralateral: 220, 1383, 1101.
- m1-somatotopy: M1 center foot 3.0 vs hand 34.4 mm; peak 2 vs 32; RH S1 peak y=−14 t 12.55, M1 peak y=−23; next S1 peaks t 9.83 and lower at y −22 to −30; partial in all twelve settings and both variants (remove instability statement).
- thalamus-hands: RH 368 pulvinar/161 VPL; LH 254/206; shares 16%/40%, 12%/54%.
- thalamus-foot-subthreshold: 33% of left VPL (132/401), 0 right, 0.81% brain; 80 thalamic voxels in cluster of 154; MNI ACF faces reproduced in 3 of 5 seeds, partial in 2.
- thalamus-hand-medial-to-foot: hand −14.5/−14; foot −16.7 center, **−23 peak** (2 mm by center, 9 mm by peak); inside VPL: hand 161/885, foot (p<0.005) 132/321.
- cerebellum-hands: V/VI 3382 RH, 4353 LH; VIIIa/b 1767 RH, 2106 LH; none contralateral. cerebellum-foot: 1769 and 454 (O6 b 988, 403).
- cerebellum-right-hand-contralateral: 31 voxels > p<.001, largest group 13 by faces (16 by edges/corners); LH 28, RF 2; tested O6 a 12,999 of 17,655 left VIIIa/b voxels (6954/9263 + 6045/8392), 4656 not tested, 4535 of them with no data in any subject (lower part, median z −61 vs −53); O6 b tested 8502 of 8538; with 3dMEMA as coded largest cluster still 13; coverage similar on other side.
- putamen-contralateral: 148, 513, 82; clusters 153 (RH), 169 (RF); MNI ACF: adopted seed faces & edges partial, corners reproduced; faces over seeds 3 partial/2 reproduced; RH passes 2/5, RF 4/5.
- putamen-somatotopy: foot z 9.6/10, hand −1.6/−2; MNI ACF not reproduced for two of three rules; faces over seeds 3 not/2 reproduced (hand cluster 153 fails at 166, foot 169 passes).
- insula-foot-only: foot 46, RH 45 (t 7.5), LH 0; RH cluster 62, foot cluster 135; RH passes native ACF corners in 4/5 seeds; MNI FWHM reproduced; MNI ACF not reproduced.
- whole-brain-medulla-hands: 331, 171; RH 17 outside voxels, LH 0; partial in all twelve; both registration variants reproduced.
- whole-brain-no-foot-brainstem: 289 voxels (288 in cluster of 1541 centered (19,−33,−27), 1 in a 423 cluster); 59 more than 2 mm inside; z −34 to −19; 2733 overlap voxels; 22 without max-probability cerebellar label; **273 of 289 carry no 50% cerebellar region**, which weakens the cerebellar explanation; highest t right medulla 6.55 (6.6).
- brainstem-ipsilateral-clusters: RH 405 (90%), LH 217 (91%), RF 49 (39% right): 30 left/front (x −5..−1, y −37..−35) and 19 right/back (x 2..3, y −48..−45); RF center −0.5, peak −4; LH center −2.5, peak 0. Blocked brainstem-nuclei text: 49 = 30 + 19.
- brainstem-clusters-distinct: 9, 30 (14%), 0; rigid only 2/0/0 reproduced. hand-foot-position: center 3.5 vs 0.5 mm, peak 6 vs 4; z −65/−59, −65/−56; shift twice partial.
- paired-hands-whole-brain: L−R S2 cluster 154; MNI ACF partial for adopted seed; faces over seeds 3 partial/2 reproduced. paired-hands-brainstem: 144 (right, p 0.003), 55 (left, p 0.002).
- tSNR, dof unchanged. optimal-echo-time: variants now shown, medians within ~0.6 ms (medulla 65.2 rigid, 64.1 twice), still 5 of 6, partial.
- subject-level-hand-lateralization: variants now shown: rigid reproduced (sub-10 LH 5/4); **shift twice partially reproduced** (sub-10 LH 1/1). subject-level-no-foot-brainstem: reproduced in both variants; rigid has one single voxel in sub-10 (t 5.3, x 2.0), not a cluster. subject-level-overlap unchanged (0.04, 0.21; group 0).
- Eight claims depend on MNI-space smoothness: s2-activation, s2-somatotopy, right-hand-fissure-cluster, thalamus-foot-subthreshold, putamen-contralateral, putamen-somatotopy, insula-foot-only, paired-hands-whole-brain.

## 4. Errors and fixes
- `tail -5 *.log` failed (uutils tail); used cat loop.
- Dev subject run took 55 min, so whole run would exceed 60 min; sped up clustsim, unwarp, bbr sampling.
- First 3dClusterize.c URL was 404; correct path is src/ptaylor/3dClusterize.c.
- System notes asked to make slow commands finish sooner (run independent parts in parallel in one call, keep checks short), without skipping checks.
- `git status` shows sandbox placeholder files (.bashrc, .mcp.json, .vscode, …): not mine, leave alone, never stage/delete.

## 5. Checks run and results
- Rounding test on sub-11: default vs pinned identical betas (t max diff 1.2e-7); third setting (no AVX2/FMA, Sandybridge, generic numba) changed maps (t max diff 1.68; T1 registration identical). Not tested on an AVX512 processor.
- New clustsim identical to old (5.2 s → 2.8 s); unwarp and trilinear bit-identical to old/scipy; sub-11 and sub-15 recomputed with final sensory.py: **no differences** to cached results (367 s vs 565 s; 393 vs 491, only 2 processes running).
- Edited notebook on cached subjects: all cells ran, no errors, 473 s (group tests 5.4 min with profiling alongside); all OUTCOME lines match the record's outcomes.
- Not yet run: `tools/entry.py check/all` after edits; the official run.
- Plots viewed (stacked s1–s5.png): S2, fissure, cerebellum-foot, insula, brainstem foot, paired S2, single-subject (94, 97), thalamus, VIII histogram, S2 scatter, registration, NEAR plot: all readable. Possible small improvements: insula panels show foot voxels poorly since slices are chosen for the right hand (add a foot slice row); cell 41 dots small; cell 97 stars have no legend entry (none occur); cell 103 fine. Other figures unchanged and not re-viewed this round.

## 6. All user messages
- The single task message (content in section 1), with the git status/attribution context (commit trailers only if committing; do not commit).
- System/harness constraints to preserve: "Do not commit or push: the workflow commits your changes."; sandbox by default, no `dangerouslyDisableSandbox` unless a sandbox failure is evident; temp files in `$TMPDIR`; treat user/project information as private and do not send it to outside services; use they/them where pronouns unknown; never stage, delete or modify sandbox placeholder files.
- No other user messages; later messages were system reminders (task tools reminder, slow-command notice).

## 7. Pending Tasks
1. Small code edits (cell 26 `fc` counts by gyrus; optionally a foot slice row in cell 59), test with `nbrun.py 26,59`, view plots.
2. Rewrite markdown conclusions from the numbers above, including: s2 "unsettled, leaning towards reproduced"; fissure cluster has no postcentral voxels; MNI ACF seed ranges in conditional statements; coverage in VIIIa/b; 273-voxel result; thalamus peak; remove m1 instability; cell 0 (O4 basis from 3dClusterize help and the GUI default, rounding explanation, drop "about 13 minutes" and give the reason as time limit not run, single registration seed); cell 10/8 (j- now printed; "shift twice" shown); cells 92/95/98 variants; cell 71; cells 102 and 104 (shift-twice result, seed dependence, S2 unsettled).
3. Check `tools/entry.py check`, then official run `python tools/entry.py all entries/reddy-2024` (estimate ~55–58 min; must be <60; start well before ~15:30), compare its output with `nbout.txt`; any later entry edit forces another run, so get README, entry.yaml (`runtime_minutes`, README "about 50 minutes") right beforehand.
4. Update `attempts/reddy-2024-01.yaml`: notes, deviations (O4 neighbour basis and seed range 139 to 176 faces/139 to 200 all; registration-seed text without "13 minutes"; registration-variant statements for optimal-echo-time, subject-level-* now true; m1 "ten of the twelve" is wrong, same in all twelve; `inputs` may mention AFNI source for 3dClusterize/afni_widg), correct stale numbers and wrong statements in round-1 `response`s ("By peak the foot is now at 16", "largest group 32", 58 foot voxels etc.), add the omission in round-1 reason for whole-brain-medulla-hands (outcome also changed with MNI-space smoothness, B1), finding 1 (`major`, note the medulla effect is shown in the brainstem-ipsilateral-clusters cell), finding 3 stays minor; update methods_unavailable finding (neighbour rule decides s2-activation). Provenance runner URL: leave unless this run's URL is known.
5. Add round-2 entry to `verifications`: verifier agreed with 29 as stated plus the blocked one/all per its report (s2-activation agrees "correct only under the adopted neighbour rule … should be called unsettled, leaning towards reproduced"; qualifications for right-hand-fissure-cluster, whole-brain-medulla-hands, brainstem-clusters-distinct, cerebellum-right-hand-contralateral, whole-brain-no-foot-brainstem), `reviewed` text, responses; note no finding is rated critical. Check the schema for allowed fields (see round-1 block format: date, kind, by, reviewed, results[claim, agrees, outcome, reason, response]).
6. Final checks: `python tools/entry.py check entries/reddy-2024`, grep for "rather" and em dashes, YAML validity, `git status`/diff; final short report. Not done and to state: no comparison with AFNI/FSL/tedana, only one registration seed, pin not tested on an AVX512 machine, 200 simulations per seed.

## 8. Current Work
Just finished viewing the new plots from the cached run; they are sound. About to make the small code edits and rewrite the markdown conclusions, README and entry.yaml before the official run.

## 9. Optional Next Step
Apply the cell 26 (and optional cell 59) edits plus all markdown/README/entry.yaml text edits in one script, test on the cached data, then start the official run. My last stated step: "All the outcomes stand. Next I'm looking at the new plots." The task asks: "Re-run the entry with `python tools/entry.py all entries/reddy-2024` and make every conclusion match the new numbers."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

Cell 12 needs an earlier cell in this subset, so I'm checking how the runner selects cells.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; cat nbrun.py; python3 - <<'E'
import json
C=json.load(open('entries/reddy-2024/reproduce_reddy_2024.ipynb'))['cells']
for i in (11,12): print(i,''.join(C[i]['source'])[:2500]); print('-----')
for i in (7,8,9,10):
    if C[i]['cell_type']=='code': print(i, [l for l in ''.join(C[i]['source']).split('\n') if 'z' in l][:12])
E
```

```
import sys, os, json, pickle, io, contextlib, time
D=os.environ["TMPDIR"]; E="entries/reddy-2024"; sys.path.insert(0,E)
import sensory
import matplotlib; matplotlib.use("Agg")
E_ok=True
if __name__=="__main__":
    only=set(map(int,sys.argv[1].split(","))) if len(sys.argv)>1 else None
    nb=json.load(open(E+"/reproduce_reddy_2024.ipynb")); ns={"__name__":"nb"}; os.makedirs(D+"/fig",exist_ok=True); out=open(D+"/nbout.txt","w"); t0=time.time()
    import numpy
    for i,c in enumerate(nb["cells"]):
        if c["cell_type"]!="code" or i==105 or (only and i not in only|{1,2,4,12}): continue
        src="".join(c["source"])
        if i==2: src='import pickle,os\nSUB={s: pickle.load(open(os.environ["TMPDIR"]+f"/subs/{s}.pkl","rb")) for s in S.ALL}'
        if i==12:
            a="J = dict(zip(jobs, S.run_jobs(list(jobs.values()))))"; assert a in src
            src=src.replace(a,'JP=os.environ["TMPDIR"]+"/J.pkl"\nif os.path.exists(JP): J=pickle.load(open(JP,"rb"))\nelse:\n    '+a+'\n    pickle.dump(J,open(JP,"wb"))\nif 1:\n    pass\nt0=t0')
        plt=sys.modules.get("matplotlib.pyplot"); buf=io.StringIO(); k=[0]
        if plt:
            def show(i=i,k=k):
                for n in plt.get_fignums(): plt.figure(n).savefig(f"{D}/fig/c{i:03d}_{k[0]}.png",dpi=72,bbox_inches="tight"); k[0]+=1
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; date -u; time executed/reddy-2024/.venv/bin/python nbrun.py 2>&1 | tail; grep -A2 "the cluster at the fissure\|range of t in\|share tested\|voxels shared by\|counted as outside\|instructions in use" $TMPDIR/nbout.txt | cut -c1-1100; date -u
```

**Agent calls Bash**

```bash
cd  cat entries/reddy-2024/README.md entries/reddy-2024/entry.yaml; wc -l attempts/reddy-2024-01.yaml; python3 - <<'E'
import json
C=json.load(open('entries/reddy-2024/reproduce_reddy_2024.ipynb'))['cells']
for i in (0,6,8,10,102,104): print('=====',i); print(''.join(C[i]['source']))
E
```

```
Sat Jan  2 14:20:45 UTC 2027
done 146 s

real	2m28.412s
user	1m58.243s
sys	0m9.119s
instructions in use: numpy AVX2 True and AVX512 False ; OpenBLAS kernels ['Haswell'] ; numba target haswell
snapshot files: 1121 ; atlas region volumes (mm3):
{'S1': 59496, 'M1': 74190, 'S1all': 63984, 'M1all': 78964, 'insula': 13909, 'S2': 12504, 'S2sum': 19826, 'putamen': 12291, 'HOthal': 18335, 'brainstem50': 30721, 'cbl_a_I-IV': 17964, 'cbl_b_I-IV': 7376, 'cbl_a_V': 16748, 'cbl_b_V': 8342, 'cbl_a_VI': 34538, 'cbl_b_VI': 20311, 'cbl_a_VIIIa': 19089, 'cbl_b_VIIIa': 9686, 'cbl_a_VIIIb': 17066, 'cbl_b_VIIIb': 8046, 'cbl_any': 250456, 'cbl_any50': 133217, 'thal': 12295, 'VPL': 786, 'pulvinar': 4501, 'medulla': 4532}
--
the cluster at the fissure: voxels 148 ; in the postcentral gyrus 0 , in the precentral gyrus 98 , in neither 50 ; MNI x, y, z from [-10, -29, 42] to [-2, -20, 50]

##### CELL 29
--
range of t in the tested voxels: {'right hand': [-9.87, 6.01], 'left hand': [-6.04, 7.61], 'right foot': [-6.42, 4.64]}
share tested with the maximum-probability labels, left and right VIIIa/b, right hand: [0.736, 0.733]

##### CELL 53
--
  right hand: 331 ipsilateral voxels; counted as outside the cuneate nuclei 17, at (MNI, t) [([-2, -46, -65], 4.3), ([-2, -45, -65], 5.1), ([-1, -48, -71], 4.5), ([-1, -47, -69], 4.3), ([-1, -47, -68], 4.4), ([-1, -47, -67], 4.3), ([-1, -46, -68], 5.9), ([-1, -46, -67], 5.9), ([-1, -46, -66], 5.3), ([-1, -45, -67], 5.0), ([-1, -45, -66], 5.7), ([-1, -45, -65], 4.7), ([-1, -45, -64], 4.5), ([4, -44, -72], 6.2), ([4, -44, -71], 5.6), ([5, -44, -71], 5.4), ([5, -43, -67], 5.0)]
[... 11 more lines not kept]
```

```
# Reddy, Clements, Brooks & Bright (2024) from ds005009

Tests the findings of [Reddy et al. (2024)](https://doi.org/10.1093/cercor/bhae273) on
[OPENNEURO:ds005009](https://openneuro.org/datasets/ds005009/versions/1.0.0), snapshot 1.0.0: multi-echo
fMRI of 15 adults during brushing of the right hand, the left hand and the right foot.

| Claim | Outcome |
|---|---|
| Brushing of the right hand, left hand and right foot each gives significant group-level activation in the contralateral primary somatosensory cortex (S1). | Reproduced |
| In S1, right-foot activity lies next to the inter-hemispheric fissure and right-hand activity lies lateral to it, as in the sensory homunculus. | Reproduced |
| All three stimuli activate the secondary somatosensory cortex (S2), bilaterally for either hand and only contralaterally for the right foot. | Partially reproduced |
| In the contralateral S2, right-foot activation is medial to right-hand activation. | Reproduced |
| The right-hand stimulus also activates a small region next to the inter-hemispheric fissure, in the leg and foot part of S1. | Reproduced |
| All three stimuli give significant activation in the contralateral primary motor cortex (M1), in the precentral gyrus. | Reproduced |
| M1 activity lies just anterior to the S1 activity of the same stimulus and follows the motor homunculus. | Partially reproduced |
| Both hand stimuli give significant activation in the contralateral thalamus, in a region roughly matching the pulvinar. | Reproduced |
| The right-foot stimulus gives no thalamic cluster that passes the cluster threshold, but at p < 0.005 without clustering it shows activity in the contralateral thalamus that matches the ventral posterolateral nucleus (VPL). | Partially reproduced |
| In the contralateral thalamus, hand activity is medial to foot activity. | Reproduced |
| Both hand stimuli activate the ipsilateral cerebellum, in lobules V/VI and VIIIa/b. | Reproduced |
| The right-foot stimulus activates the ips
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fig; ls c041* c050* c059* c097* c094*; executed/reddy-2024/.venv/bin/python - <<'E'
from PIL import Image
import glob
def stack(fs,o):
    I=[Image.open(f).convert("RGB") for f in fs]; W=max(i.width for i in I); H=sum(i.height for i in I)
    c=Image.new("RGB",(W,H),"white"); y=0
    for i in I: c.paste(i,(0,y)); y+=i.height
    c.save(o); print(o,c.size)
stack(sorted(glob.glob("c059*")),"v1.png"); stack(sorted(glob.glob("c041*")+glob.glob("c050*")+glob.glob("c097*")),"v2.png")
E
cd 
python3 - <<'E'
p='entries/reddy-2024/README.md'; s=open(p).read()
a="outcome under both, and under two other ways of treating the distortion during registration.\n"
assert a in s
s=s.replace(a,a+"""One outcome is unsettled: bilateral S2 for the right hand fails by a few voxels when neighbouring voxels must share a face,
and passes when an edge or a corner is enough. The paper does not say which it used.
The outcomes for the right-hand cluster at the fissure (found in the precentral gyrus, not in S1) and for the contralateral
cerebellum (a quarter of the region has no data) carry limits that the notebook states.
""")
open(p,'w').write(s)
E
python3 tools/entry.py check entries/reddy-2024 | tail -5; python3 tools/entry.py all --help | tail -20
```

```
c041_0.png
c050_0.png
c059_0.png
c094_0.png
c097_0.png
v1.png (762, 757)
v2.png (445, 734)
0 error(s)
script itself. The entry's own dependencies come only from its lock file.

positional arguments:
  {lock,check,run,all,handover,upgrade-python,hash}
  entry                 the entry directory, e.g.
                        entries/000582-sargolini-2006; `check` takes several

options:
  -h, --help            show this help message and exit
  --output-dir OUTPUT_DIR
                        where executed notebooks go
  --timeout TIMEOUT     seconds allowed per cell
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/v1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/v2.png"
}
```

Result: no output.

**Agent**

Plots are sound and the check passes. I'm starting the official run and printing the record alongside it.

**Agent calls Bash**

```bash
cd  cp -r executed/reddy-2024/reproduce_reddy_2024.ipynb $TMPDIR/executed.round1.ipynb; date -u; python3 tools/entry.py all entries/reddy-2024 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cd  sed -n 1,420p attempts/reddy-2024-01.yaml
```

**Agent calls Bash**

```bash
cd  sed -n 420,820p attempts/reddy-2024-01.yaml
```

**Agent calls Bash**

```bash
cd  sed -n 820,1327p attempts/reddy-2024-01.yaml
```

**Agent calls Bash**

```bash
cd  cat transcripts/reddy-2024/verifier-2-report.md
```

```
Sat Jan  2 14:23:49 UTC 2027
Installed kernelspec registry-reddy-2024 in executed/reddy-2024/.venv/share/jupyter/kernels/registry-reddy-2024
0 error(s)
pass  reproduce_reddy_2024.ipynb  (3439 s)
Sat Jan  2 15:21:32 UTC 2027
```

```
# Verifier report, round 2

`docs/protocol.md` was again not in my materials, so I worked from your instructions. I did not rerun the notebook or download the data. Cell numbers count from 0.

**Main problem:** the conclusions and the attempt record were written from a different execution than the one in the notebook. Most voxel counts are off by a few, and several statements are wrong (section 2). No stated outcome label contradicts the printed `OUTCOME` lines.

## 1. Outcomes and assumptions

The claims file has 30 claims. The attempt record gives 18 reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked.

**I agree with 29 as stated, with these qualifications:**
- **right-hand-fissure-cluster (reproduced):** the criterion is met, but only through the precentral gyrus. Cell 17 finds 0 voxels of this cluster in the left postcentral gyrus near the midline, and cell 26 shows it at the lower edge of the M1 outline. The claim's "foot part of S1" is therefore not shown, and the conclusion does not say so.
- **whole-brain-medulla-hands (partially reproduced):** I agree for the new maps. Both registration variants give reproduced (cell 62).
- **brainstem-clusters-distinct (partially reproduced):** I agree for the new maps. It is reproduced with rigid registration (cell 73).
- **cerebellum-right-hand-contralateral (not reproduced):** I agree, but coverage needs checking. The cell 50 histogram has about 7000 voxels in the bin at t = 0, against about 2000 in its neighbours. `mema` appears to give 0 to voxels missing in too many subjects, so a sizeable part of these lobules may be untested.
- **whole-brain-no-foot-brainstem (not reproduced):** I agree on the literal criterion.

**s2-activation (partially reproduced): correct only under the adopted neighbour rule.**
- The claims file says the outcome is the one all readings give. Here they disagree: 4 of the 6 functional-space readings give reproduced (cell 20).
- The deciding cluster has 49 voxels. The thresholds 
[... 116 more lines not kept]
```

```
<persisted-output>
Output too large (35.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3/tool-results/boci0ihm6.txt

Preview (first 2KB):
  deviations:
  - The analysis starts from the combined series and component labels of the dataset. Motion is estimated here,
    since the motion parameters are not deposited (Methods, Functional MRI preprocessing).
  - AFNI's 3dREMLfit is replaced by code written for this entry that fits the same model (Methods, Subject-level
    model; x.GLM_REML_ICA.sh).
  - O3, assumed. Each run is registered to run 1 of its stimulus (reading b), because the deposited series of run
    2 are on their own grid. Reading (a), both runs realigned to the reference of run 1, cannot be run on the deposited
    series.
  - The T1 is registered to the template with ANTs (affine and SyN) in place of FLIRT and FNIRT, and FSL's epi_reg
    is replaced by boundary-based registration written in Python (Methods, Whole-brain group analysis).
  - M3. The functional image is unwarped with the field map when it is registered to the T1 (Methods, Whole-brain
    sensory activation group analysis, "epi_reg with field map unwarping"). The paper gives no direction. Used is
    -y, from the scans' metadata (j-). The authors' script says to try y and -y and keep the better (PreProc_BRAIN,
    x.PreProc_TissueReg_func2anat_fmap.sh), and -y fits better here. Registration without unwarping, and with twice
    the shift, are shown as variants.
  - The linear registrations sample the images at random, with one fixed seed made from the name of the first claim.
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3/tool-results/b87q4g5q6.txt

Preview (first 2KB):
    Functional space is adopted because the Methods convert only the beta and t maps to MNI space (Whole-brain sensory
    activation group analysis, paragraph 1) and the published script writes the residuals in functional space (x.GLM_REML_ICA.sh,
    -Rerrts). Residuals in MNI space are defensible too, as the simulation runs on the 1 mm MNI grid, and give 166
    to 174 voxels (ACF) or 85 (FWHM). All six readings of the claims file are run in both spaces. This outcome is
    the same in all of them.
  - O7. The paper judges position by eye, and both readings (center of mass and peak) are run.
  - The thalamic atlas is the copy distributed with Lead-DBS, as the files of the authors' own deposit are restricted.
  assumed: true
- claim: cerebellum-hands
  outcome: reproduced
  notebook: reproduce_reddy_2024.ipynb
  output: claim:cerebellum-hands
  notes: Each hand has significant voxels in the ipsilateral lobules V and VI (3381 for the right hand, 4372 for
    the left) and VIIIa and VIIIb (1776 and 2106), and none on the other side. Both readings of O6, all twelve cluster
    settings and both registration variants agree. Question for the authors on O6. Which threshold was used for
    the SUIT lobules?
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/559a1ec4-6cb2-4ba0-b400-b93f73b62be3/tool-results/bakbnpaip.txt

Preview (first 2KB):
schema_version: 3
id: reddy-2024-01
datasets:
- archive: openneuro
  id: ds005009
  version: 1.0.0
  doi: 10.18112/openneuro.ds005009.v1.0.0
  relation: primary
paper: doi:10.1093/cercor/bhae273
date: '2027-01-02'
entry: reddy-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent**

The run passed (57 min). I'm comparing it with the cached run and checking what the entry hash covers.

**Agent calls Bash**

```bash
cd  ls executed/reddy-2024 | head; sed -n 596,690p tools/entry.py; python3 - <<'E'
import json,re,os
D=os.environ['TMPDIR']
C=json.load(open('executed/reddy-2024/reproduce_reddy_2024.ipynb'))['cells']
old=dict((int(a),b) for a,b in re.findall(r"##### CELL (\d+)\n(.*?)(?=\n##### CELL|\Z)",open(D+'/nbout.txt').read(),re.S))
full=open(D+'/ex2.txt','w')
for i,c in enumerate(C):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text') or (o.get('data') or {}).get('text/plain') or '') for o in c['outputs'] if o.get('name')!='stderr')
    full.write(f"##### CELL {i}\n{t}\n")
    if any(o['output_type']=='error' or o.get('name')=='stderr' for o in c['outputs']): print('stderr/error',i)
    a=[l for l in t.splitlines() if l.strip() and not l.startswith('<Figure')]; b=[l for l in old.get(i,'').splitlines() if l.strip()]
    d=[(x,y) for x,y in zip(a,b) if x!=y]
    if d or len(a)!=len(b): print(i,len(a),len(b),[ (x[:160],y[:160]) for x,y in d[:3]])
E
tail -5 $TMPDIR/ex2.txt
```

```
reproduce_reddy_2024.ipynb
result.json
def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()

[... 87 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/reddy-2024-01.yaml'))
print({k:type(v).__name__ for k,v in d.items()})
for o in d['outcomes']: print('##',o['claim'],o['outcome'],[k for k in o],'\n',o.get('notes')or o.get('reason'))
E
```

```
{'schema_version': 'int', 'id': 'str', 'datasets': 'list', 'paper': 'str', 'date': 'str', 'entry': 'str', 'provenance': 'dict', 'inputs': 'list', 'outcomes': 'list', 'verifications': 'list', 'findings': 'list'}
## s1-contralateral reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed'] 
 Significant voxels (1 mm) in the contralateral postcentral gyrus: 1594 for the right hand, 2963 for the left hand and 1285 for the right foot. All twelve cluster settings and both registration variants agree. Question for the authors on O4. Which neighbour rule (-NN) was used in 3dClustSim and 3dClusterize, which data was 3dFWHMx run on and in which space, and which cluster size resulted?
## s1-somatotopy reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed'] 
 The center of the right-hand activity lies 45 mm from the midline and that of the right-foot activity 7.5 mm. By peak the hand is at 56 mm and the foot at 1 mm. All twelve cluster settings and both registration variants agree. Question for the authors on O3. How were the two runs of a stimulus brought into one space before the two-run model?
## s2-activation partially_reproduced ['claim', 'outcome', 'notebook', 'output', 'notes', 'deviations', 'assumed'] 
 The left hand is active in S2 on both sides (117 voxels left, 299 right) and the right foot on the left only (60). The right hand has 549 voxels in left S2 and none in right S2. There its voxels above p < 0.001 form groups of at most 32 voxels that touch by faces, below the smallest significant cluster of 56. So all three stimuli are active in contralateral S2 and the bilateral part fails for the right hand. This rests on the adopted neighbour rule: when voxels may also touch by edges or corners the groups join and pass, and the claim is reproduced. It is also reproduced when the registration is rigid only. With the smoothness taken from ACF fits in MNI space the foot cluster (138 voxels) is lost too, and the 
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
from collections import defaultdict
d=yaml.safe_load(open('attempts/reddy-2024-01.yaml'))
g=defaultdict(list)
for o in d['outcomes']:
    for x in o.get('deviations',[]): g[x].append(o['claim'])
for x,c in g.items(): print(len(c), c if len(c)<9 else '', '\n  ',x)
E
```

```
26  
   The analysis starts from the combined series and component labels of the dataset. Motion is estimated here, since the motion parameters are not deposited (Methods, Functional MRI preprocessing).
26  
   AFNI's 3dREMLfit is replaced by code written for this entry that fits the same model (Methods, Subject-level model; x.GLM_REML_ICA.sh).
26  
   O3, assumed. Each run is registered to run 1 of its stimulus (reading b), because the deposited series of run 2 are on their own grid. Reading (a), both runs realigned to the reference of run 1, cannot be run on the deposited series.
26  
   The T1 is registered to the template with ANTs (affine and SyN) in place of FLIRT and FNIRT, and FSL's epi_reg is replaced by boundary-based registration written in Python (Methods, Whole-brain group analysis).
27  
   M3. The functional image is unwarped with the field map when it is registered to the T1 (Methods, Whole-brain sensory activation group analysis, "epi_reg with field map unwarping"). The paper gives no direction. Used is -y, from the scans' metadata (j-). The authors' script says to try y and -y and keep the better (PreProc_BRAIN, x.PreProc_TissueReg_func2anat_fmap.sh), and -y fits better here. Registration without unwarping, and with twice the shift, are shown as variants.
19  
   The linear registrations sample the images at random, with one fixed seed made from the name of the first claim. Five seeds were run for the cluster simulation only, as each further registration seed would take about 13 minutes.
19  
   3dMEMA is a Python port of the one-sample path of AFNI_23.2.12's 3dMEMA.R, and 3dClustSim is rewritten. In that version the option -max_zeros appears to be read and never applied; the port applies it as documented, and a run without it is shown. The port has not been compared with output of 3dMEMA itself.
11  
   O4, assumed. The paper names no neighbour rule and no input for 3dFWHMx. Adopted are the ACF of the subject residuals in functional space and neig
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/reddy-2024-01.yaml'))
for k in d:
    if k not in('outcomes','inputs','datasets','provenance','verifications'): print('##',k); print(yaml.safe_dump(d[k],width=200,allow_unicode=True,sort_keys=False) if not isinstance(d[k],str) else d[k])
for v in d['verifications']:
    print({k:x for k,x in v.items() if k!='results'})
    for r in v['results']: print('##',r['claim'],r['agrees'],r.get('outcome'),'\n R:',r.get('reason'),'\n A:',r.get('response'))
E
```

```
## schema_version
3
...

## id
reddy-2024-01
## paper
doi:10.1093/cercor/bhae273
## date
2027-01-02
## entry
reddy-2024
## findings
- kind: other
  about: data
  severity: major
  notebook: reproduce_reddy_2024.ipynb
  output: finding-distortion-direction
  statement: The distortion correction of the deposited combined series appears to be applied in the wrong direction. The series match echo 2 images corrected with the field map in fugue's default direction
    (highest of three in 60 of 60 scans). The T1 image supports the other direction. In 30 of 30 sessions the uncorrected images fit it better when moved the opposite way, and better with no correction
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/ex2.txt').read()
d=dict((int(a),b) for a,b in re.findall(r"##### CELL (\d+)\n(.*?)(?=\n##### CELL|\Z)",t,re.S))
for i in (38,53,56,59,65,79,103): print('=====',i); print('\n'.join(l[:420] for l in d[i].splitlines()[:45]))
E
```

```
===== 38
right foot, voxels of a significant cluster in the left thalamus: 80 ; highest t in left thalamus 7.75
  p < 0.005 (t > 3.25) in left VPL: 132 of 401 voxels (32.92%)
  p < 0.005 (t > 3.25) in right VPL: 0 of 385 voxels (0.00%)
  p < 0.005 (t > 3.25) in left thalamus: 321 of 6204 voxels (5.17%)
  p < 0.005 (t > 3.25) in left pulvinar: 74 of 2373 voxels (3.12%)
  p < 0.005 (t > 3.25) in whole brain: 14878 of 1827243 voxels (0.81%)
OUTCOME: partially reproduced | by smoothness, three neighbour rules each: {'native ACF': {'partially reproduced': 3}, 'native FWHM': {'partially reproduced': 3}, 'MNI ACF': {'reproduced': 3}, 'MNI FWHM': {'partially reproduced': 3}} | five seeds: {'partially reproduced': 5} | MNI ACF with faces, five seeds: {'reproduced': 3, 'partially reproduced': 2} | registration variants: {'rigid only': 'partially reproduced', '
  clusters above p < 0.001, right foot, left thalamus (size, voxels in the region): [(154, 80), (30, 16), (17, 16), (3, 2)]
  right foot, left thalamus, largest cluster by neighbour rule (faces, edges, corners): [154, 161, 161]; smallest significant size over five seeds, and seeds in which it passes:
    native ACF   51 to 57, passes in 5 of 5; 53 to 62, passes in 5 of 5; 55 to 64, passes in 5 of 5
    native FWHM  46 to 51, passes in 5 of 5; 46 to 51, passes in 5 of 5; 46 to 52, passes in 5 of 5
    MNI ACF      139 to 176, passes in 2 of 5; 144 to 199, passes in 2 of 5; 149 to 200, passes in 2 of 5
    MNI FWHM     75 to 85, passes in 5 of 5; 75 to 85, passes in 5 of 5; 75 to 85, passes in 5 of 5
<Figure size 600x300 with 1 Axes>
===== 53
map  region  left  right  left_strict  right_strict  tmax_left  tmax_right
 RH putamen   148      0            0             0       7.23        5.88
 LH putamen     0    513            0           519       4.53       11.44
 RF putamen    82      0           85             0      11.97        3.26
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/ex2.txt').read()
d=dict((int(a),b) for a,b in re.findall(r"##### CELL (\d+)\n(.*?)(?=\n##### CELL|\Z)",t,re.S))
for i in (20,26,32,41,50,68,76,91,94,97): print('=====',i); print('\n'.join(l[:380] for l in d[i].splitlines()[:32]))
E
```

```
===== 20
map region  left  right  left_strict  right_strict  tmax_left  tmax_right
 RH     S2   550      0          531             0      12.86        6.79
 RH  S2sum   640      0          617             0      12.86        7.58
 LH     S2   116    305            0           312       8.48        7.80
 LH  S2sum   145    357            0           365       8.48        8.24
 RF     S2    58      0            0             0       9.66        3.94
 RF  S2sum    59      0            0             0       9.66        3.94
each OP area at 50%:
OUTCOME: partially reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 2, 'partially reproduced': 1}, 'native FWHM': {'reproduced': 2, 'partially reproduced': 1}, 'MNI ACF': {'not reproduced': 3}, 'MNI FWHM': {'reproduced': 2, 'partially reproduced': 1}} | five seeds: {'partially reproduced': 5} | MNI ACF with faces, five seeds: {'not reproduce
  clusters above p < 0.001, right hand, left S2 (size, voxels in the region): [(665, 527), (62, 23), (13, 8), (3, 3)]
  clusters above p < 0.001, right hand, right S2 (size, voxels in the region): [(49, 29), (13, 13), (7, 7), (6, 6)]
  clusters above p < 0.001, left hand, left S2 (size, voxels in the region): [(126, 104), (19, 17), (69, 12), (1, 1)]
  clusters above p < 0.001, left hand, right S2 (size, voxels in the region): [(358, 296), (10, 10), (175, 9), (9, 9)]
  clusters above p < 0.001, right foot, left S2 (size, voxels in the region): [(135, 58), (4, 4), (1, 1), (1, 1)]
sum of the four OP areas at 50%:
OUTCOME: partially reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 2, 'partially reproduced': 1}, 'native FWHM': {'reproduced': 2, 'partially reproduced': 1}, 'MNI ACF': {'not reproduced': 3}, 'MNI FWHM': {'reproduced': 2, 'partially reproduced': 1}} | five seeds: {'partially reproduced': 5} | MNI ACF with faces, five seeds: {'not reproduce
  right hand, right S2, largest cluster by neighbour rule (faces, edges,
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "agrees\|unsettled\|proposed" docs/protocol.md tools/entry.py docs/*.md | cut -c1-420 | sort -u | head -50; grep -n "B1\b\|medulla-hands" transcripts/reddy-2024/verifier-1-report.md | cut -c1-500; python3 - <<'E'
import yaml
t=open('attempts/reddy-2024-01.yaml').read(); d=yaml.safe_load(t)
for w in range(100,125):
    if yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t: print('roundtrip width',w)
E
python3 - <<'E'
import re
p='entries/reddy-2024/README.md'; s=open(p).read()
a="It takes about 50 minutes with four processes"; assert a in s
s=s.replace(a,"It takes about an hour with four processes"); open(p,'w').write(s)
p='entries/reddy-2024/entry.yaml'; s=open(p).read(); assert 'runtime_minutes: 50' in s
open(p,'w').write(s.replace('runtime_minutes: 50','runtime_minutes: 60'))
import json
p='entries/reddy-2024/reproduce_reddy_2024.ipynb'; nb=json.load(open(p)); c=nb['cells'][104]; s=''.join(c['source'])
a="**What the reproduced outcomes depend on.**"; assert s.count(a)==1
s=s.replace("midline, the hands share voxels at the midline, and the left hand is also significant in the paired test.\n","midline, the hands share voxels at the midline, and the left hand is also significant in the paired test. Three become\nreproduced in a registration variant: s2-activation and brainstem-clusters-distinct with rigid registration, and\nwhole-brain-medulla-hands in both.\n")
assert "Three become" in s
c['source']=s.splitlines(True); json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
git diff --stat; python3 tools/entry.py check entries/reddy-2024 | tail -3; date -u
```

```
docs/author-responses.md:51:- `results`: one `{claim, agrees}` entry for each claim the author addresses
docs/design.md:101:2. **`agent_verified`:** an independent agent agrees with the stated outcomes.
docs/design.md:215:claims/<dandiset>/<doi-slug>.yaml the claims proposed for one target
docs/design.md:280:Each has a proposed default, used until decided otherwise.
docs/design.md:287:2. **Who is the author of an agent-written notebook?** Proposed: the person or
docs/design.md:291:3. **Are paper authors and data owners contacted?** Proposed: not during the
docs/design.md:294:4. **Copyright of paper figures.** Proposed: store references (DOI and figure
docs/design.md:76:  another agent or a person. It records, per claim, whether the verifier agrees
docs/fixing-conversions.md:3:Every attempt in the registry records findings about the dandiset it used: metadata that disagrees with the files, data the description promises but the dandiset lacks, units or clocks that are wrong. For the dandisets CatalystNeuro converted, these findings are a list of things we may be able to fix. This page is the process for working through them, one dandiset at a time, with the pers
docs/outside-runs.md:27:5. **verifier-3, author-revise-3**: a third round, when the second revision proposed changes of outcome.
docs/pilot-notes.md:115:- **A third round settles proposed changes.** A change of outcome found
docs/pilot-notes.md:116:  after the last round goes under a new `proposed` field. When there is one,
docs/pilot-notes.md:294:000061's aversive-direction-stronger, agrees with the paper's own result on
docs/pilot-notes.md:65:  with; the final revision records a proposed change in the notes instead.
docs/protocol.md:602:- **`proposed`**: on an outcome, a change of outcome found after the last
docs/protocol.md:622:  `code_mismatch` (published code that disagrees with the paper or the data)
docs/protocol.md:623:  and `paper_inconsistency` (the paper disagrees with itself), which are
docs/proto
[... 27 more lines not kept]
```

**Agent**

All the entry's text is final, so I'm starting the last run and reading the record rules alongside it.

**Agent calls Bash**

```bash
cd  cp executed/reddy-2024/reproduce_reddy_2024.ipynb $TMPDIR/executed.run1.ipynb; date -u; python3 tools/entry.py all --max-minutes 80 entries/reddy-2024 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cd  sed -n 590,735p docs/protocol.md; sed -n 405,472p tools/entry.py
```

```
Sat Jan  2 15:22:54 UTC 2027
Installed kernelspec registry-reddy-2024 in executed/reddy-2024/.venv/share/jupyter/kernels/registry-reddy-2024
0 error(s)
pass  reproduce_reddy_2024.ipynb  (3426 s)
Sat Jan  2 16:20:23 UTC 2027
```

```
- **`assumed`**: `true` on an outcome that rests on an assumption about a
  method the paper leaves open (step 1.6); a deviation says what was assumed
  and why.
- **`notes`**: the numbers behind the outcome, stated factually.
- **`measured`**: the value obtained, or one per expected value in the same
  order. When several readings match, record the first reading the criterion
  lists.
- **`seed_sensitive`**: `true` on an outcome that is not the same under all
  five seeds (step 3). The notes give the measured value under each.
- **`provenance: author_notes`**: the notes from the paper's authors that
  the attempt used, each by its issue's address (step 1, "Notes from the
  paper's authors").
- **`proposed`**: on an outcome, a change of outcome found after the last
  verification round, with its `reason` (see "Hand over for verification").
- **`inputs`**: everything used that is not in the dataset, each with where
  it came from (a DOI, or a repository at a commit).
- **`findings`**: the problems the attempt found, whatever the outcomes.
  A finding says what is wrong, missing or unclear; a check that passed is
  not one (step 2). Each is about one of two things, and is shown where it
  belongs:
[... 194 more lines not kept]
```

**Agent**

The second run passed too (57 min). Now I'm writing the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/record.py <<'E'
import yaml,re,os,sys
sys.path.insert(0,os.environ["TMPDIR"]); from texts import T
p='attempts/reddy-2024-01.yaml'
d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}; labels={k:o['outcome'] for k,o in O.items()}
for k,o in O.items():
    q=re.search(r" Question for the authors.*$",o['notes'],re.S); n=T[k]
    if k=="brainstem-nuclei": n=n.replace("The paper's two sources","The dataset holds only the lower-medulla mask. The paper's two sources")
    if k=="s2-activation": n+=" (claims file, O4, lists the three neighbour rules.)" if False else ""
    o['notes']=n+(q.group(0) if q else "")
    D=o.get('deviations',[])
    for i,x in enumerate(D):
        if x.startswith("O4, assumed."):
            a="(smallest cluster 56 voxels). Nothing in the paper favours one neighbour rule; faces is the first the claims file lists and was adopted in the first version of this attempt."
            assert a in x
            x=x.replace(a,"(smallest cluster 56 voxels, 51 to 57 over five seeds). Faces has some support. The help text of 3dClusterize (AFNI_23.2.12), the program the paper used, says that it is the default in many AFNI programs, and its examples use it. AFNI's graphical interface starts with faces or edges, so this does not settle it.")
            a="give 166 to 174 voxels (ACF) or 85 (FWHM)"; assert a in x
            x=x.replace(a,"give 139 to 200 voxels (ACF, over five seeds and three neighbour rules) or 75 to 85 (FWHM)")
            if k=="m1-somatotopy": x=re.sub(r"This outcome is the same in ten of the twelve.*$","This outcome is the same in all of them.",x)
            if k in("right-hand-fissure-cluster","thalamus-foot-subthreshold","putamen-contralateral","putamen-somatotopy","paired-hands-whole-brain"):
                assert x.endswith("reproduced."); x=x[:-1]+" under the first seed, and not under every seed or neighbour rule (see the notes)."
        x=x.replace("Five seeds were run for the cluster simulation only, as each further registration seed would take about 13 minutes.","Five seeds were run for the cluster simulation only. Other registration seeds were not run, to keep the notebook within its time limit.")
        x=x.replace("Other seeds were not run, as each would take about 13 minutes.","Other seeds were not run, to keep the notebook within its time limit.")
        if x.startswith("The six functional-space readings"): x="The six functional-space readings of O4 disagree here. Neighbours by faces give partially reproduced, by edges or corners reproduced (four of the six). The outcome follows the adopted rule, faces, and is unsettled."
        D[i]=x
for i in d['inputs']:
    if i['what'].startswith("Source of 3dMEMA.R"): i['what']="Source of 3dMEMA.R, ported for the group test, and of 3dClusterize and AFNI's graphical interface, read for the neighbour rule"
# round 1: responses corrected to the final numbers
R1={r['claim']:r for r in d['verifications'][0]['results']}
def rr(k,a,b,f='response'): assert R1[k][f].count(a)==1,(k,a); R1[k][f]=R1[k][f].replace(a,b)
rr("s1-contralateral","1594, 2963 and 1285","1585, 2956 and 1286")
rr("s2-activation","largest group 32 voxels by faces","largest group 49 voxels by faces, 29 of them in S2")
rr("s2-somatotopy","138","135")
rr("right-hand-fissure-cluster","146","148")
rr("m1-contralateral","222, 1375 and 1101","220, 1383 and 1101")
rr("m1-somatotopy",", and the notes say that the outcome is not stable and under which settings it changes",". The outcome is the same in all twelve cluster settings and both registration variants")
rr("thalamus-foot-subthreshold","81 of them","80 of them")
rr("thalamus-foot-subthreshold","It fails with the ACF in MNI space","It fails with the ACF in MNI space under the first seed")
R1["thalamus-hand-medial-to-foot"]['response']="Outcome unchanged. The foot is at 16.7 by center and 23 by peak, so the readings differ by about 2 and 9 mm, and the conclusion says so."
rr("cerebellum-foot","1774/994 and 450/401","1769/988 and 454/403")
rr("cerebellum-right-hand-contralateral","(largest 16)","(largest 13 by faces)")
rr("putamen-contralateral","151 and 165","153 and 169")
rr("insula-foot-only","foot 138 voxels, right hand 61","foot 135 voxels, right hand 62")
rr("whole-brain-no-foot-brainstem","23 carry none, and the conclusion now says that most of the activity may be cerebellar","22 carry no label of the maximum-probability map")
rr("brainstem-ipsilateral-clusters","(now 58)","(now 49)"); rr("brainstem-ipsilateral-clusters","21 foot voxels","19 foot voxels")
rr("paired-hands-brainstem","147 and 55","144 and 55")
rr("subject-level-no-foot-brainstem","The highest t of sub-10 in the right half of the mask is now 3.5, so the voxel of round 1 (t = 5.3) lies outside it, and its cluster size is not given.","With rigid registration, as in round 1, the voxel of sub-10 (t = 5.3) is still significant, and it is a cluster of one voxel.")
R1["whole-brain-medulla-hands"]['reason']+=" It becomes partial with MNI-space ACF, and with MNI-space FWHM and face neighbours (B1)."
F=d['findings']
assert F[0]['statement'].endswith("In the medulla it changes which voxels are significant.")
F[0]['statement']=F[0]['statement'][:-1]+" (shown in the cell of the claim brainstem-ipsilateral-clusters)."
a="The outcomes of eight claims depend on the space in which the smoothness was measured."; m=[f for f in F if f['kind']=='methods_unavailable'][0]; assert a in m['statement']
m['statement']=m['statement'].replace(a,a+" That of s2-activation also depends on the neighbour rule.")
# round 2
TXT="The conclusion, the notes and the round-1 response now give the numbers of the final run"
same=lambda x: f"Outcome unchanged. {TXT} ({x})."
AG="Agrees as stated."
SEED="The conditional statement now gives the range over five seeds and says when the cluster passes."
P={
"s1-contralateral":(AG+" The stated 1594, 2963, 1285 are printed as 1585, 2956, 1286 (cell 15).",same("1585, 2956, 1286")),
"s1-somatotopy":(AG,"No change."),
"s2-activation":('"Correct only under the adopted neighbour rule." 4 of the 6 functional-space readings give reproduced. The deciding cluster has 49 voxels, and the thresholds for FWHM with faces are 51, 47, 48, 46 and 49 by seed, so even "faces" is not stable. "Faces is the first the claims file lists" is a weak basis. "The outcome should be called unsettled, leaning towards reproduced." "Groups of at most 32 voxels" is wrong, as the largest has 49.',
  "The verifier did not count this claim among those it agrees with, and its word, unsettled, is not one of the outcomes the record can hold, so none is given for it here. The outcome stays partially reproduced, as no outcome changes in this round, and the conclusion, the summary and the README now call it unsettled, leaning towards reproduced. The size of 49 voxels and the seeds under which it passes are given. The basis for faces is replaced. The help text of 3dClusterize says that faces is the default in many AFNI programs and its examples use it, but AFNI's graphical interface starts with faces or edges. This gives faces some support and does not settle it, so no change is proposed. Close views of S2 are added."),
"s2-somatotopy":(AG+" The foot cluster has 135 voxels, not 138 (cell 24).",same("135")+" It fails with the ACF in MNI space under every seed and neighbour rule, and the conclusion says so. The plot now shows the region that is tested, where it showed the wider one under the title S2."),
"right-hand-fissure-cluster":('"The criterion is met, but only through the precentral gyrus." 0 voxels of this cluster lie in the left postcentral gyrus near the midline, and it lies at the lower edge of the M1 outline. "The claim\'s \'foot part of S1\' is therefore not shown, and the conclusion does not say so." At 139 voxels with faces, the cluster (148) would pass in MNI space.',
  "Outcome unchanged. The conclusion now says that none of the 148 voxels lies in the postcentral gyrus and that activity in the foot part of S1 is not shown. The counts by gyrus and a close view are added. "+SEED+" Under the ACF in MNI space the cluster passes with one of five seeds."),
"m1-contralateral":(AG+" The stated 222, 1375 are printed as 220, 1383 (cell 30).",same("220, 1383")),
"m1-somatotopy":(AG+' "It is reproduced in two of the twelve cluster settings ... and in the rigid-only registration" is wrong. It is partially reproduced in all twelve settings and both variants (cells 32, 103).',"Outcome unchanged. The statement that the outcome is not stable came from a run on another machine and is removed. The conclusion, the notes and the deviation now say that it is the same in all twelve settings and both variants, with the printed positions and t values."),
"thalamus-hands":(AG+" The stated 369, 162, 251, 208 are printed as 368, 161, 254, 206 (cell 36).",same("368, 161, 254, 206")),
"thalamus-foot-subthreshold":(AG+" The stated 32% and 81 are printed as 33% and 80 (cell 39). At 139 voxels with faces, the cluster (154) would pass in MNI space.",same("33% and 80")+" "+SEED+" With the ACF in MNI space and faces the claim is reproduced under three of five seeds."),
"thalamus-hand-medial-to-foot":(AG+' The foot is at -16.7 (center) and -23 (peak), so the peaks differ by 9 mm, and "the difference is only about 2 mm" is wrong. In the plot of cell 41 the VPL is practically invisible.',"Outcome unchanged. The conclusion now gives both distances, 2 mm by center and 9 mm by peak. The plot shows the VPL as gray squares and marks centers and peaks, and the number of voxels inside the VPL is printed."),
"cerebellum-hands":(AG+" The stated 3381, 4372, 1776 are printed as 3382, 4353, 1767 (cell 45).",same("3382, 4353, 1767")),
"cerebellum-foot":(AG+" The stated 1774, 450, 994, 401 are printed as 1769, 454, 988, 403 (cell 48). There is only a bar chart, and the maps do not outline lobules I to IV.",same("1769, 454, 988, 403")+" Maps with the lobules outlined are added."),
"cerebellum-right-hand-contralateral":('"I agree, but coverage needs checking." The histogram has about 7000 voxels in the bin at t = 0, against about 2000 in its neighbours. `mema` appears to give 0 to voxels missing in too many subjects, so a sizeable part of these lobules may be untested.',
  "Outcome unchanged. The verifier was right about the cause. Of 17655 voxels of left VIIIa/b, 12999 (74%) are tested with the maximum-probability labels, and 8502 of 8538 with the 50% regions. Of the 4656 untested voxels 4535 have data in no subject. The counts are printed, the histogram shows tested voxels only, and the conclusion says that activity at the lowest edge cannot be excluded. The largest group is corrected to 13 voxels."),
"putamen-contralateral":(AG+' "The clusters of the right hand (151 voxels) and the foot (165) just fail" is wrong. They have 153 and 169, the foot passes 166, and one of three neighbour rules gives reproduced (cell 53).',"Outcome unchanged. The conclusion now says that the right-hand cluster fails and the foot cluster passes under the first seed, and under which seeds and neighbour rules the claim stays reproduced. The counts are corrected to 148 and 513."),
"putamen-somatotopy":(AG+' "Both clusters just fail" is the same error. One of three rules gives reproduced (cell 56).',"Outcome unchanged. The conclusion is corrected in the same way. Only the right-hand cluster fails under the first seed."),
"insula-foot-only":(AG+" The stated 47, 61, 138 are printed as 46, 62, 135 (cell 60). No slice clearly shows the 45 right-hand voxels that make the claim partial.",same("46, 62, 135")+" Close views of the right-hand and right-foot voxels are added."),
"whole-brain-medulla-hands":('"I agree for the new maps. Both registration variants give reproduced (cell 62)." The stand-in for "outside the cuneate nuclei" is reasonable "but conservative: it can miss voxels outside the nuclei". The round-1 record leaves out that the outcome also changed with MNI-space smoothness (B1).',same("331, 171, 17")+" The conclusion now says that the stand-in can miss voxels outside the nuclei. The omission in the round-1 reason is filled."),
"whole-brain-no-foot-brainstem":('"I agree on the literal criterion." With the 50% regions (O6 b), 273 of 289 voxels carry no cerebellar label. "The conclusion leaves this out, and it weakens the cerebellar explanation." There is only a histogram, and no slices cover the 288 voxels.',"Outcome unchanged. The conclusion now gives both counts (22 and 273 of 289 without a label) and says that the atlases do not show the activity to be only cerebellar. The sentence that most of it may be lobules I to IV is removed. Slices through these voxels are added."),
"brainstem-ipsilateral-clusters":(AG+' The foot has 49 voxels (39% on the right) in groups of 30 and 19, not 58, 37 and 21 (cell 68).',same("405, 217 and 49, with the foot center at -0.5")),
"brainstem-nuclei":(AG+" The foot has 49 voxels in groups of 30 and 19, not 37 and 21 (cell 71).","Still blocked. The counts are corrected."),
"brainstem-clusters-distinct":('"I agree for the new maps. It is reproduced with rigid registration (cell 73)."',"No change of outcome. The conclusion says that it depends on the registration. The places of the shared voxels are now printed."),
"brainstem-hand-foot-position":(AG+" The stated 0.7 mm is printed as 0.5 (cell 77).",same("0.5 mm")),
"paired-hands-whole-brain":(AG+" The stated 151 is printed as 154 (cell 80). At 139 voxels with faces, this cluster would pass in MNI space. In the plot the left-over-right S2 cluster can hardly be seen.",same("154")+" "+SEED+" A close view of the cluster is added."),
"paired-hands-brainstem":(AG+" The stated 147 is printed as 144 (cell 83).",same("144")),
"tsnr-improvement":(AG,"No change."),
"me-ica-degrees-of-freedom":(AG,"No change."),
"optimal-echo-time":(AG+' The record says registration variants "are shown". Cell 91 shows none.',"Outcome unchanged. Both registration variants are now run. The medians move by at most about 0.6 ms and the outcome is the same."),
"subject-level-hand-lateralization":(AG+' The record says registration variants "are shown". Cell 94 shows none. No threshold is drawn, significant voxels are not marked, and the legend covers the highest right-hand points of sub-06.',"Outcome unchanged. Both registration variants are now run. Rigid registration gives the same outcome. With the shift taken back twice the left hand of sub-10 has one voxel on each side and the claim is partially reproduced, and the conclusion says so. The plot has thresholds, marks for significant voxels and a legend outside."),
"subject-level-no-foot-brainstem":(AG+' The record says registration variants "are shown". Cell 97 shows none, and no significance threshold is drawn.',"Outcome unchanged. Both registration variants are now run, with the same outcome. With rigid registration sub-10 has one single significant voxel (t = 5.3). The thresholds are drawn."),
"subject-level-overlap":(AG,"No change."),
}
assert list(P)==list(O)
res=[]
for k,(a,b) in P.items():
    r={'claim':k,'agrees':k!="s2-activation"}
    if k!="s2-activation": r['outcome']=labels[k]
    r.update(reason=a,response=b); res.append(r)
V=d['verifications']; V[:]=V[:1]; f=V[0]
V.append({'date':'2027-01-02','kind':'agent','by':f['by'],'reviewed':(
 "The full executed notebook after the round-1 revision, with the attempt record, the README, the helper module and the claims file. The verifier did not rerun the notebook or download the data. Its cell numbers count from 0. Its report is transcripts/reddy-2024/verifier-2-report.md. "
 "It agreed with 29 of the 30 claims as stated, some with qualifications. Its main point was that the texts were written from a different execution than the one in the notebook. All conclusions, notes and round-1 responses were rewritten from the final run. "
 "It asked why two executions differed with a fixed seed. Numerical libraries choose their instructions by the processor, and the rounding differences pass through motion correction, registration and the noise model. In a test on one subject a third instruction set changed the maps. sensory.py now fixes the instruction set, and two full runs here printed the same numbers, as did the copy the verifier read. This was not tested on a processor with AVX-512. "
 "The phase-encoding direction (j-), the seed ranges and the variant with the shift taken back twice in the registration plot were added. "
 "The verifier noted that no finding is rated critical, so no finding is reviewed here. It found the ratings right, and noted that the effect of finding 1 in the medulla is in the cell of brainstem-ipsilateral-clusters, which the finding now says. "
 "Not done is a comparison with AFNI, FSL or tedana, which cannot be installed here, and runs with other registration seeds."),'results':res})
assert labels=={o['claim']:o['outcome'] for o in d['outcomes']}
t=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=110)
assert "\u2014" not in t and not re.search(r"\brather\b",t)
open(p,'w').write(t); print("written")
E
cp -n attempts/reddy-2024-01.yaml $TMPDIR/attempt.orig.yaml
python3 - <<'E'
import json,re,os
D=os.environ['TMPDIR']
def g(p): return [''.join(''.join(o.get('text') or '') for o in c.get('outputs',[])) for c in json.load(open(p))['cells']]
A=g('executed/reddy-2024/reproduce_reddy_2024.ipynb')
for n in ('executed.run1.ipynb','executed.round1.ipynb'):
    B=g(D+'/'+n); print(n,[i for i,(a,b) in enumerate(zip(A,B)) if a!=b])
# same numbers as the verifier read: compare shared lines
B=g(D+'/executed.round1.ipynb')
for i,(a,b) in enumerate(zip(A,B)):
    if i in (2,4,105): continue
    miss=[l for l in b.splitlines() if l.strip() and l not in a]
    if miss: print(i,len(miss),[m[:130] for m in miss[:2]])
print([l for l in A[105].splitlines() if 'min' in l][-1:])
E
python3 $TMPDIR/record.py && python3 tools/entry.py check entries/reddy-2024 | tail; python3 tools/entry.py run --max-minutes 80 entries/reddy-2024 | tail -3; date -u; git status --short
```

```
cp: warning: behavior of -n is non-portable and may change in future; use --update=none instead
executed.run1.ipynb [2, 4, 12, 105]
executed.round1.ipynb [1, 2, 4, 7, 12, 14, 17, 20, 23, 26, 29, 32, 35, 38, 41, 44, 47, 50, 53, 56, 59, 62, 65, 73, 79, 91, 94, 97, 100, 103, 105]
12 1 ['group tests in 7.7 min']
14 1 ["OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3"]
17 1 ["OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3"]
20 2 ["OUTCOME: partially reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 2, 'partially reproduced'", "OUTCOME: partially reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 2, 'partially reproduced'"]
23 2 ["OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3", "OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3"]
26 3 ["OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3", "OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3"]
29 1 ["OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3"]
32 1 ["OUTCOME: partially reproduced | by smoothness, three neighbour rules each: {'native ACF': {'partially reproduced': 3}, 'native FWH"]
35 1 ["OUTCOME: reproduced | by smoothness, three neighbour rules each: {'native ACF': {'reproduced': 3}, 'native FWHM': {'reproduced': 3"]
38 1 ["OUTCOME: partially reproduced | by smoothness, three neighbour rules each: {'native ACF': {'partially reproduced': 3}, 'native FWH"]
41 1 ["OUTCOME: reproduced |
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -la scripts | head; sed -n 42,48p transcripts/reddy-2024/verifier-1-report.md; grep -n "13 minutes\|138 \|\b151\b\|\b147\b\|1594\|ten of the twelve\|largest 16\|rather\|—" attempts/reddy-2024-01.yaml entries/reddy-2024/{README.md,sensory.py,entry.yaml} | cut -c1-200; grep -c "—" entries/reddy-2024/reproduce_reddy_2024.ipynb; python3 - <<'E'
import yaml,subprocess
a=yaml.safe_load(subprocess.run(['git','show','HEAD:attempts/reddy-2024-01.yaml'],capture_output=True,text=True).stdout); b=yaml.safe_load(open('attempts/reddy-2024-01.yaml'))
print([ (x['claim']) for x,y in zip(a['outcomes'],b['outcomes']) if {k:v for k,v in x.items() if k not in('notes','deviations')}!={k:v for k,v in y.items() if k not in('notes','deviations')}])
print([(x['claim']) for x,y in zip(a['verifications'][0]['results'],b['verifications'][0]['results']) if x.get('reason')!=y.get('reason')])
print(b['outcomes'][2]['notes'][-400:]); print(len(b['verifications']),len(b['verifications'][1]['results']))
E
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  2 12:23 scripts
   - The cluster simulation runs on the 1 mm MNI grid, where resampling has already smoothed the maps. MNI-space residuals are therefore at least as defensible. They give k = 170–177 (ACF) or 86 (FWHM), against 46–64.
   - Outcomes that change under MNI ACF:
     - s2-activation, s2-somatotopy, right-hand-fissure-cluster and putamen-somatotopy become not reproduced.
     - putamen-contralateral, whole-brain-medulla-hands and paired-hands-whole-brain become partial.
     - insula-foot-only becomes not reproduced.
   - Under MNI FWHM, insula-foot-only becomes reproduced, and whole-brain-medulla-hands becomes partial with face neighbours.
   - If this counts as an open detail, these outcomes are not settled. They should at least be stated as conditional.
attempts/reddy-2024-01.yaml:1384:    reason: Agrees as stated. The stated 1594, 2963, 1285 are printed as 1585, 2956, 1286 (cell 15).
attempts/reddy-2024-01.yaml:1409:    reason: Agrees as stated. The foot cluster has 135 voxels, not 138 (cell 24).
attempts/reddy-2024-01.yaml:1486:    reason: Agrees as stated. "The clusters of the right hand (151 voxels) and the foot (165) just fail" is wrong.
attempts/reddy-2024-01.yaml:1501:    reason: Agrees as stated. The stated 47, 61, 138 are printed as 46, 62, 135 (cell 60). No slice clearly shows
attempts/reddy-2024-01.yaml:1550:    reason: Agrees as stated. The stated 151 is printed as 154 (cell 80). At 139 voxels with faces, this cluster
attempts/reddy-2024-01.yaml:1558:    reason: Agrees as stated. The stated 147 is printed as 144 (cell 83).
0
[]
['whole-brain-medulla-hands']
 four of the five seeds (smallest size 46 to 51). With the ACF in MNI space the foot cluster (135 voxels) is lost too, and the claim is not reproduced. Faces is an assumption. The help text of 3dClusterize, the program the paper used, says that faces is the default in many AFNI programs, and its examples use it, but AFNI's graphical interface starts 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git diff entries/reddy-2024/sensory.py | head -90; git diff --stat -- claims questions docs tools; python3 - <<'E'
import json
nb=json.load(open('entries/reddy-2024/reproduce_reddy_2024.ipynb'))
print(sum(bool(c.get('outputs')) for c in nb['cells'] if c['cell_type']=='code'), [i for i,c in enumerate(nb['cells']) if c.get('execution_count')])
E
```

```
diff --git a/entries/reddy-2024/sensory.py b/entries/reddy-2024/sensory.py
index 1a33fc12..48b9bf14 100644
--- a/entries/reddy-2024/sensory.py
+++ b/entries/reddy-2024/sensory.py
@@ -24,8 +24,18 @@ methods are written here. Where each part comes from:
   neighbours by faces (randomise's default), steps of a hundredth of the observed maximum, all 1024
   sign flips of ten subjects.
 - smoothness, clustsim: 3dFWHMx and 3dClustSim.
+
+Rounding. numpy, OpenBLAS and numba choose their instructions by the processor, so the last digits of a sum differ between
+machines. Motion correction, registration and the choice of a noise model per voxel pass such differences on to the maps, and
+voxel counts near a threshold then change although every seed is fixed. PINNED makes all three use the same instructions
+(AVX2 and FMA) on every machine. It works only when this module is imported before numpy.
 """
-import os
+import os, sys
+PINNED = dict(OPENBLAS_CORETYPE="Haswell", OPENBLAS_L2_SIZE="2048", NUMBA_CPU_NAME="haswell", NUMBA_CPU_FEATURES="",
+              NPY_DISABLE_CPU_FEATURES="AVX512F AVX512CD AVX512_KNL AVX512_KNM AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR")
+if "numpy" in sys.modules and any(os.environ.get(k) != v for k, v in PINNED.items()):
+    raise ImportError("import sensory before numpy, so that the instruction set can be fixed")
[... 71 more lines not kept]
```

**Agent**

The reply to the round-2 report is done. No outcome changed and none is proposed for change: 18 claims are reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The last full run passed in 57 minutes, the entry check gives 0 errors, and nothing is committed.

**Why the numbers differed**
- **Likely cause:** numerical libraries choose their instructions by the processor, and the rounding differences carry through to the maps. In a test on one subject, a different instruction set changed the maps.
- **Fix:** `sensory.py` now fixes the instruction set. Two full runs here gave the same results, and they match the copy the verifier read.

**Corrected**
- **Texts:** every conclusion, note and round-1 response now matches the final run. This includes the wrong statements on `m1-somatotopy`, the thalamus peaks, the putamen clusters and the foot groups in the medulla.
- **`s2-activation`:** this is now called unsettled, leaning towards reproduced. The basis for counting neighbours by faces is now AFNI's own help text, which supports it but does not settle it.
- **`right-hand-fissure-cluster`:** the conclusion says that none of the 148 voxels lies in the postcentral gyrus, so activity in the foot part of S1 is not shown.
- **`whole-brain-no-foot-brainstem`:** the 273 of 289 voxels without a 50% cerebellar label are now in the conclusion.
- **`cerebellum-right-hand-contralateral`:** only 74% of the region was tested; almost all of the rest has no data in any subject.

**Added**
- Cluster-size thresholds are given as ranges over five seeds.
- The two registration variants are now run for T2* and the single-subject claims. With the shift taken back twice, `subject-level-hand-lateralization` would be only partially reproduced, and the text says so.
- All the plots the verifier asked for are added or fixed, and I looked at each one.

**In the record**
- Round 2 is recorded for all 30 claims.
- For `s2-activation` I put `agrees: false` with no outcome. The verifier left it out of the 29 it agreed with, and "unsettled" is not an outcome the record allows.
- No finding is rated critical, so none is reviewed there.

**Not done**
- There is no comparison with AFNI, FSL or tedana, which cannot be installed here.
- Only one registration seed was run, to stay within the time limit.
- The instruction-set fix was not tested on a processor with AVX-512.

## End of run

74 turns, 211 minutes, $6.45 at API prices, result: success.
