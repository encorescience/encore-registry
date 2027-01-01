# bezmaternykh-2021 · author-revise-1 · run 52994418890

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/bezmaternykh-2021/verifier-1-report.md; ls -la entries/bezmaternykh-2021 paper transcripts/bezmaternykh-2021 attempts 2>/dev/null | head -80; git show --stat HEAD | head -40
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/br7eef1v2.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Thu Dec 31 16:16:45 UTC 2026
## A. Outcomes

These are my outcomes for all 47 claims: 5 reproduced, 5 partially reproduced, 37 not reproduced and 0 blocked. "Main" is the anatomical-route reading and "direct" is the functional-to-template route. B1 to B12 are the problems in section B.

| Claim | Outcome | Reason |
|---|---|---|
| s1-components | reproduced | Direct route, signed rule: MDL estimate 18.31 and 10 accepted, both in tolerance (cell 24). Main meets only the estimate (19.01; 9 accepted). |
| s1-seven-pairs-five-after-motion | not_reproduced | Main has 4 significant pairs, 3 after M9, with 1.8 expected by chance. None of 160 readings meets either count (cell 26). Kept share is 84.0% (paper 85.8%). |
| s1-dmn-lfr-ic1-ic9 | not_reproduced | Right direction, p = 0.157 main and 0.194 direct. 20 of 160 readings are partial. |
| s1-within-dmn-ic1-ic16 | not_reproduced | p = 0.579, DEP slightly higher. IC16 not recovered (B1). |
| s1-dmn-lfr-ic9-ic16 | not_reproduced | p = 0.289, and no reading succeeds. IC16 not recovered. |
| s1-dmn-ecn-ic11-ic13 | not_reproduced | Main p = 0.181. Direct route meets the full criterion (p = 0.015, 0.005 after M9, means in tolerance), so this rests on O2 (B2). |
| s1-visual-audial-ic5-ic8 | not_reproduced | Good matches and means in tolerance, but p = 0.404 main and 0.099 direct. |
| s1-rfr-cerebellum-ic2-ic20 | not_reproduced | p = 0.640 main and 0.244 direct. |
| s1-dmn-language-ic11-ic17 | not_reproduced | Means in tolerance, p = 0.116 main and 0.065 direct. 16 of 160 readings are partial or better. |
| s1-visual-language-ic5-ic17 | partially_reproduced | After M9 p = 0.018, means in tolerance, but all-cases p = 0.013 where 0.05 or more is required. Fails on the direct route. |
| s1-dmn-lfr-most-discriminating | not_reproduced | The pairs rank 13th and 16th of 45. 5-20 is first, and none of 120 readings succeeds (cell 47). |
| s1-zsrds-dmn-lfr-combined | partially_reproduced | 9-16 has r = 0.311, p = 0.013, in tolerance. 1-9 h
[... 214 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 38
}
```

```
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
[... 763 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la entries/bezmaternykh-2021 paper transcripts/bezmaternykh-2021 questions/bez* claims/bez* 2>/dev/null; wc -c entries/bezmaternykh-2021/*; ls -la ~/.cache data 2>/dev/null; df -h . ; nproc; free -g; cat tools/entry.py | head -80
```

```
-rw-r--r-- 1 runner runner 60574 Dec 31 15:54 claims/bezaire-2016.yaml
-rw-r--r-- 1 runner runner 80116 Dec 31 15:54 claims/bezmaternykh-2021.yaml
-rw-r--r-- 1 runner runner  7291 Dec 31 15:54 questions/bezaire-2016.yaml

entries/bezmaternykh-2021:
total 332
drwxr-xr-x   2 runner runner   4096 Dec 31 15:54 .
drwxr-xr-x 762 runner runner  28672 Dec 31 15:54 ..
-rw-r--r--   1 runner runner   4852 Dec 31 15:54 README.md
-rw-r--r--   1 runner runner    949 Dec 31 15:54 entry.yaml
-rw-r--r--   1 runner runner 133078 Dec 31 15:54 reproduce_bezmaternykh_2021.ipynb
-rw-r--r--   1 runner runner     46 Dec 31 15:54 requirements.in
-rw-r--r--   1 runner runner  94331 Dec 31 15:54 requirements.lock.txt
-rw-r--r--   1 runner runner  52907 Dec 31 15:54 rsn.py

paper:
total 68
drwxr-xr-x  2 runner runner  4096 Dec 31 16:16 .
drwxr-xr-x 21 runner runner  4096 Dec 31 16:16 ..
-rw-r--r--  1 runner runner 57967 Dec 31 16:16 10.1155-2021-8846097.txt
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/bezmaternykh-2021 executed 2>&1 | head -20; cat entries/bezmaternykh-2021/README.md entries/bezmaternykh-2021/entry.yaml entries/bezmaternykh-2021/requirements.in; cat transcripts/bezmaternykh-2021/author-report.md; python3 -c "
import nbformat
nb=nbformat.read('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb',4)
for i,c in enumerate(nb.cells):
    if i<62: print(f'=== {i} {c.cell_type} {c.metadata.get(\"tags\",\"\")}'); print(c.source)
" > $TMPDIR/nb1.txt; wc $TMPDIR/nb1.txt; which uv; echo $TMPDIR
```

```
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 31 16:16 .
drwxr-xr-x 21 runner runner 4096 Dec 31 16:16 ..
drwxr-xr-x  3 runner runner 4096 Dec 31 15:25 bezmaternykh-2021

executed/bezmaternykh-2021:
total 1148
drwxr-xr-x 3 runner runner    4096 Dec 31 15:25 .
drwxr-xr-x 3 runner runner    4096 Dec 31 16:16 ..
-rw-r--r-- 1 runner runner     329 Dec 31 15:25 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 14:30 .venv
-rw-r--r-- 1 runner runner 1151953 Dec 31 15:25 reproduce_bezmaternykh_2021.ipynb
-rw-r--r-- 1 runner runner     183 Dec 31 15:25 result.json
# Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007

Tests the findings of [Bezmaternykh et al. (2021)](https://doi.org/10.1155/2021/8846097) on
[ds002748](https://openneuro.org/datasets/ds002748/versions/1.0.5) (resting state fMRI of 51 patients
with mild or moderate depression and 21 healthy controls) and
[ds003007](https://openneuro.org/datasets/ds003007/versions/1.0.1) (29 of the patients scanned twice,
[... 169 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/bezmaternykh-2021/rsn.py"
}
```

```
1	"""Loading, preprocessing, group ICA and connectivity for Bezmaternykh et al. 2021.
2	
3	Data. OpenNeuro ds002748 snapshot 1.0.5 (study 1) and ds003007 snapshot 1.0.1 (study 2), read as
4	streams from the addresses pinned to each snapshot. Nothing is written to disk by this module; the
5	registration library (ANTs) passes its small transform files through its own temporary folder.
6	
7	Where each parameter comes from. "M" and "O" numbers are those of claims/bezmaternykh-2021.yaml.
8	- First 5 volumes dropped, order of steps, 2 mm grid, 8 mm smoothing. Methods 2.3 (M2).
9	- SPM12 needs MATLAB, so its steps are re-implemented (deviation). Realignment follows the defaults of
10	  spm_realign (first image, then mean; 5 mm smoothing, 4 mm sampling). Slice timing uses
11	  the dataset's SliceTiming (O2 a) and a Fourier shift as spm_slice_timing does. The reference slice,
12	  the middle one, is a standard choice; it shifts every component alike.
13	- Normalisation (O2). "t1", the mean functional image to the anatomical one (rigid), and that to the MNI
14	  template (affine and SyN); "epi", the mean functional image to SPM12's EPI template directly.
15	- ICA (O3). GIFT is read, not run. Source of its defaults, trendscenter/gift at commit aee3027:
16	  default mask (voxels at or above the image mean in the first image of every session), two reduction
17	  steps with round(1.5 x components) first, GICA back-reconstruction, ICASSO with 5 RandInit runs, Infomax
18	  constants of icatb_runica, intensity normalization as in icatb_preproc_data, minimal description length as in
19	  icatb_estimate_dimension.
20	- Detrending. GIFT detrends fMRI time courses when it reads them (DETRENDNUMBER 3). The paper does not say, but
[... 1045 more lines not kept]
```

**Agent calls Bash**

```bash
cat executed/bezmaternykh-2021/.clean-run.json executed/bezmaternykh-2021/result.json; python3 -c "
import nbformat
nb=nbformat.read('executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb',4)
f=open('$TMPDIR/ex.txt','w')
for i,c in enumerate(nb.cells):
    print(f'\n=== {i} {c.cell_type} {c.metadata.get(\"tags\",\"\")}',file=f); print(c.source,file=f)
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('--- out'); print('--- out:',t,file=f)
" ; wc $TMPDIR/ex.txt
```

```
{
 "entry": "bezmaternykh-2021",
 "hash": "7b6b5c449a03ea8db8154a9245acc169b94bc91b2619ca1e68418deddff33299",
 "finished": 1798730748,
 "results": [
  {
   "notebook": "reproduce_bezmaternykh_2021.ipynb",
   "ok": true,
   "seconds": 3301,
   "sha256": "bd09286c23f992c27561d6f5cbffd213880f9cb2705c394a966400709cab3e3f"
  }
 ]
}
{
 "entry": "bezmaternykh-2021",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_bezmaternykh_2021.ipynb",
   "ok": true,
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 60000 claims/bezmaternykh-2021.yaml | head -330
```

```
# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
# number used here is printed in the text or a table. Table numbers below follow the order of the
# tables in the text file, which agrees with the citations in the Results.
#
# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
# default values (visited 2026-12-31).
#
# Seen of the datasets. The title and readme of each on OpenNeuro, nothing else. ds002748
# (snapshot 1.0.5) is described as 51 subjects with mild depression and 21 healthy controls;
# ds003007 (snapshot 1.0.1) as two sessions in three groups (no treatment, CBT, NFB). Both say 100
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 48000 $TMPDIR/ex.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/bksd2xzw9.txt

Preview (first 2KB):
=== 0 markdown 
# Reproducing Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007

**Paper.** Bezmaternykh DD, Melnikov ME, Savelov AA, et al. Brain Networks Connectivity in Mild to Moderate Depression:
Resting State fMRI Study with Implications to Nonpharmacological Treatment. Neural Plasticity 2021, 8846097,
[doi:10.1155/2021/8846097](https://doi.org/10.1155/2021/8846097).

**Data.** Study 1 is OpenNeuro ds002748, snapshot 1.0.5 (doi:10.18112/openneuro.ds002748.v1.0.5), with 51 patients and 21
healthy controls scanned once. Study 2 is OpenNeuro ds003007, snapshot 1.0.1 (doi:10.18112/openneuro.ds003007.v1.0.1), with 29
patients scanned twice. The paper cites no version of either. These are the most recent published snapshots, which is
what the protocol asks for in that case, and their counts match the paper's. Files are listed and read
through the addresses each snapshot gives, without an account, and nothing is stored.

**Claims.** From `claims/bezmaternykh-2021.yaml`, written from the full text on PubMed Central (PMC7822653). "M" and "O" numbers
below are the methods and open details listed in its opening comment.

[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '1,$p' $TMPDIR/ex.txt | tail -c +48001 | head -c 49000
```

```
<persisted-output>
Output too large (47.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/beqwa0g1r.txt

Preview (first 2KB):
DMN topography

(Discussion 4.1, paragraph 1; Table 3, row 1-16; Figure 1)

=== 34 code ['claim:s1-within-dmn-ic1-ic16']
_ = rsn.show_between(s1, 1, 16, (0.52, 0.09, 0.35, 0.11), pair_rule(+1))
--- out: Matches of IC1 and IC16: anatomical route component 15 (template r 0.76, paper 0.69, region r 0.59), component 17 (template r 0.20, paper 0.57, region r 0.09, a poor match) ; direct route component 8 (template r 0.65, paper 0.69, region r 0.43), component 15 (template r 0.13, paper 0.57, region r 0.05, a poor match)

--- out: Paper: HC 0.52 +/- 0.09, DEP 0.35 +/- 0.11 (tolerances)
norm    HC    DEP       t      p  t_clean  p_clean  kept_HC  kept_DEP
  t1 0.436 0.4664 -0.5573 0.5791  -0.4755   0.6361       20        46
 epi 0.245 0.1864  0.6931 0.4905   0.4747   0.6367       20        43
Variant without a shift, anatomical route: {'HC': 0.387, 'DEP': 0.359, 't': 0.518, 'p': 0.606, 'p_clean': 0.383}
Range over five seeds: HC 0.4358 to 0.4360, DEP 0.4662 to 0.4665, p 0.5786 to 0.5791
Range over readings: t -0.76 to 2.35, p 0.0222 to 0.9935

[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +97001 $TMPDIR/ex.txt | head -c 49000
```

```
<persisted-output>
Output too large (47.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/bmoevs5yq.txt

Preview (first 2KB):
emplate r 0.75, paper 0.75, region r 0.59), component 5 (template r nan, paper nan, region r 0.02, a poor match) ; direct route component 11 (template r 0.53, paper 0.75, region r 0.46), component 7 (template r nan, paper nan, region r 0.21)

--- out: Paper: first -0.49 +/- 0.09, second -0.34 +/- 0.12 (tolerances)
norm  n     pre    post       t      p
  t1 15 -0.1052 -0.1432  0.4334 0.6714
 epi 15 -0.1809 -0.1284 -0.5462 0.5935
Patients whose FC rises: 6 of 15; median change -0.072
Variant without a shift, anatomical route: {'pre': -0.107, 'post': -0.126, 't': 0.292, 'p': 0.775}
Range over five seeds: first -0.1054 to -0.1051, second -0.1434 to -0.1431, p 0.6709 to 0.6719
Range over readings: t -1.19 to 2.14, p 0.0504 to 0.9045
Both means within tolerance, main readings: {'t1': False, 'epi': False}
Outcome under the main reading (anatomical route): not reproduced
Outcome with the direct functional route, all else equal: not reproduced
Outcomes over the 40 readings: {'not reproduced': 40}
  anatomical route: {'not reproduced': 20} ; direct route: {'not reproduced': 20}
Main reading under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +146001 $TMPDIR/ex.txt
```

```
<persisted-output>
Output too large (46.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/b9kadonan.txt

Preview (first 2KB):
))
--- out:  pair score   kind  n      r     p  p_exact
 3-17   BDI change  5 -0.500 0.391    0.450
 3-17 ZSRDS change  5 -0.474 0.420    0.467
 3-17 MADRS change  6  0.530 0.280    0.267
 7-11   BDI change  5  0.500 0.391    0.450
 7-11 ZSRDS change  5  0.949 0.014    0.067
 7-11 MADRS change  6 -0.530 0.280    0.267
 7-17   BDI change  5 -0.500 0.391    0.450
 7-17 ZSRDS change  5  0.316 0.604    0.667
 7-17 MADRS change  6 -0.206 0.695    0.700
10-12   BDI change  5 -0.100 0.873    0.950
10-12 ZSRDS change  5  0.000 1.000    1.000
10-12 MADRS change  6  0.324 0.531    0.500
10-14   BDI change  5 -0.300 0.624    0.683
10-14 ZSRDS change  5  0.791 0.111    0.200
[... 25 more lines not kept]
```

**Agent**

I've read the report and the protocol. Next is the executed notebook, in full.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex.txt",
 "limit": 760
}
```

```
1	
2	=== 0 markdown 
3	# Reproducing Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007
4	
5	**Paper.** Bezmaternykh DD, Melnikov ME, Savelov AA, et al. Brain Networks Connectivity in Mild to Moderate Depression:
6	Resting State fMRI Study with Implications to Nonpharmacological Treatment. Neural Plasticity 2021, 8846097,
7	[doi:10.1155/2021/8846097](https://doi.org/10.1155/2021/8846097).
8	
9	**Data.** Study 1 is OpenNeuro ds002748, snapshot 1.0.5 (doi:10.18112/openneuro.ds002748.v1.0.5), with 51 patients and 21
10	healthy controls scanned once. Study 2 is OpenNeuro ds003007, snapshot 1.0.1 (doi:10.18112/openneuro.ds003007.v1.0.1), with 29
11	patients scanned twice. The paper cites no version of either. These are the most recent published snapshots, which is
12	what the protocol asks for in that case, and their counts match the paper's. Files are listed and read
13	through the addresses each snapshot gives, without an account, and nothing is stored.
14	
15	**Claims.** From `claims/bezmaternykh-2021.yaml`, written from the full text on PubMed Central (PMC7822653). "M" and "O" numbers
16	below are the methods and open details listed in its opening comment.
17	
18	**How it is done.** The paper used SPM12, GIFT 3.0a and the FNC toolbox, which need MATLAB. Their steps are
19	re-implemented in `rsn.py`, from the source of SPM12 and GIFT where they can be read. Where the paper leaves a
20	detail open, every reading the claims file lists is run. When they differ, one is adopted as an assumption.
[... 740 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l attempts/bezmaternykh-2021-01.yaml; sed -n 1,420p attempts/bezmaternykh-2021-01.yaml | cut -c1-1200 | head -c 29000
```

```
1624 attempts/bezmaternykh-2021-01.yaml
schema_version: 3
id: bezmaternykh-2021-01
datasets:
- archive: openneuro
  id: ds002748
  version: 1.0.5
  doi: 10.18112/openneuro.ds002748.v1.0.5
  relation: primary
- archive: openneuro
  id: ds003007
  version: 1.0.1
  doi: 10.18112/openneuro.ds003007.v1.0.1
  relation: primary
paper: doi:10.1155/2021/8846097
date: 2026-12-31
entry: bezmaternykh-2021
provenance:
  kind: agent
  accountable:
[... 401 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex.txt",
 "offset": 760,
 "limit": 560
}
```

```
760	
761	=== 40 code ['claim:s1-dmn-ecn-ic11-ic13']
762	_ = rsn.show_between(s1, 11, 13, (0.03, 0.17, 0.23, 0.08), pair_rule(-1))
763	--- out: Matches of IC11 and IC13: anatomical route component 13 (template r nan, paper nan, region r 0.23, a poor match), component 10 (template r 0.43, paper 0.62, region r 0.37) ; direct route component 11 (template r nan, paper nan, region r 0.32), component 14 (template r 0.25, paper 0.62, region r 0.51, a poor match)
764	
765	--- out: Paper: HC 0.03 +/- 0.17, DEP 0.23 +/- 0.08 (tolerances)
766	norm      HC    DEP       t      p  t_clean  p_clean  kept_HC  kept_DEP
767	  t1 -0.0559 0.0686 -1.3497 0.1815  -1.6231   0.1096       19        45
768	 epi  0.0127 0.2032 -2.4866 0.0153  -2.9335   0.0047       19        44
769	Variant without a shift, anatomical route: {'HC': -0.073, 'DEP': 0.08, 't': -2.122, 'p': 0.037, 'p_clean': 0.024}
770	Range over five seeds: HC -0.0560 to -0.0559, DEP 0.0684 to 0.0686, p 0.1815 to 0.1818
771	Range over readings: t -2.55 to 1.49, p 0.0129 to 0.9922
772	Both means within tolerance, main readings: {'t1': False, 'epi': True}
773	Outcome under the main reading (anatomical route): not reproduced
774	Outcome with the direct functional route, all else equal: reproduced
775	Outcomes over the 160 readings: {'not reproduced': 134, 'reproduced': 25, 'partially reproduced': 1}
776	  anatomical route: {'not reproduced': 80} ; direct route: {'not reproduced': 54, 'reproduced': 25, 'partially reproduced': 1}
777	Main reading under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
778	
779	
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex.txt",
 "offset": 1320,
 "limit": 640
}
```

```
1320	
1321	=== 80 markdown 
1322	**Result: not reproduced.** Through the anatomical image (main reading) mean FC goes from 0.00 to -0.08 (paper 0.45 to 0.31; not both within tolerance), paired t = 1.01, p = 0.330, and rises in 5 of 15 patients. Directly from the functional image it goes from 0.10 to 0.01, p = 0.291. Over the 40 readings the anatomical route gives 20 not reproduced, and the direct route 14 not reproduced, 6 partially reproduced. Our counterpart of IC12 (template r 0.01) is a poor match, so this tests the pair only as far as that component is the paper's.
1323	
1324	=== 81 markdown 
1325	### s2-nt-ic10-ic14
1326	
1327	In the no treatment group, FC between the DMN (IC10) and the supplementary motor component (IC14) rises from the first to the second scan (mean -0.49 to -0.34), a weakening of a negative correlation.
1328	
1329	Table 6 only; no sentence of the paper states this result for this pair and group. (Table 6, no treatment group, row 10-14; Figure 2)
1330	
1331	=== 82 code ['claim:s2-nt-ic10-ic14']
1332	_ = rsn.show_change(s2, 10, 14, ["depr_no_treatment"], (-0.49, 0.09, -0.34, 0.12), rsn.change_rule(+1))
1333	--- out: Matches of IC10 and IC14: anatomical route component 17 (template r 0.75, paper 0.75, region r 0.59), component 5 (template r nan, paper nan, region r 0.02, a poor match) ; direct route component 11 (template r 0.53, paper 0.75, region r 0.46), component 7 (template r nan, paper nan, region r 0.21)
1334	
1335	--- out: Paper: first -0.49 +/- 0.09, second -0.34 +/- 0.12 (tolerances)
1336	norm  n     pre    post       t      p
1337	  t1 15 -0.1052 -0.1432  0.4334 0.6714
1338	 epi 15 -0.1809 -0.1284 -0.5462 0.5935
1339	Patients whose FC rises: 6 of 15; median change -0.072
[... 620 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/ex.txt",
 "offset": 1960
}
```

```
1960	=== 136 code ['claim:s2-cbt-baseline-correlation']
1961	items = [((3, 17), "ZSRDS", "baseline", -0.949, 0.095)]
1962	d = rsn.show_correlations(s2, items, GROUPS["CBT"], exact=True)
1963	_ = rsn.tally(d, rsn.BY, rsn.corr_rule)
1964	--- out: norm  clean pair score     kind  n  paper       r      p  p_exact   hit  close
1965	  t1  False 3-17 ZSRDS baseline  5 -0.949  0.3162 0.6042   0.6667 False  False
1966	 epi  False 3-17 ZSRDS baseline  5 -0.949 -0.7906 0.1114   0.2000 False  False
1967	Range of r over five seeds, main reading: {('3-17', 'ZSRDS', 'baseline'): {'min': 0.316, 'max': 0.316}}
1968	Range of r over readings: {('3-17', 'ZSRDS', 'baseline'): {'min': -0.95, 'max': 0.47}}
1969	Outcome under the main reading (anatomical route): not reproduced
1970	Outcome with the direct functional route, all else equal: not reproduced
1971	Outcomes over the 40 readings: {'not reproduced': 32, 'reproduced': 8}
1972	  anatomical route: {'not reproduced': 20} ; direct route: {'not reproduced': 12, 'reproduced': 8}
1973	Main reading under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
1974	
1975	
1976	=== 137 markdown 
1977	**Result: not reproduced.** Spearman coefficients in the main reading are 3-17 with ZSRDS 0.32 (paper -0.949), p = 0.604, exact p = 0.667, N = 5. Directly from the functional image they are -0.79 (p = 0.111). Over the 40 readings the anatomical route gives 20 not reproduced, and the direct route 12 not reproduced, 8 reproduced.
1978	
1979	=== 138 markdown 
[... 654 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 560,1624p attempts/bezmaternykh-2021-01.yaml > $TMPDIR/rec.txt; python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'))
seen=set()
for o in r['outcomes'][11:]:
    print('##',o['claim'],o['outcome'],o.get('measured'),o.get('assumed'));print(o['notes'])
    for d in o['deviations']:
        if d not in seen: seen.add(d);print('  -',d)
print({k for k in r})
for i,f in enumerate(r['findings'],1): print(i,f)
print(r.get('verifications'))
E
```

```
Exit code 1
Thu Dec 31 16:17:14 UTC 2026
## s1-zsrds-dmn-lfr-combined partially_reproduced [0.123, 0.31] True
Spearman coefficients in the main reading are 1-9 with ZSRDS 0.12 (paper 0.273), p = 0.332, N = 64; 9-16 with ZSRDS 0.31 (paper 0.296), p = 0.013, N = 64; 1-16 with ZSRDS -0.06 (paper -0.129), p = 0.634, N = 64; 5-8 with ZSRDS 0.03 (paper 0.116), p = 0.831, N = 64; 11-13 with ZSRDS 0.08 (paper 0.196), p = 0.536, N = 64. Directly from the functional image they are 0.13 (p = 0.321), 0.32 (p = 0.011), -0.05 (p = 0.701), 0.12 (p = 0.330), 0.25 (p = 0.050). Over the 80 readings the anatomical route gives 22 not reproduced, 18 partially reproduced, and the direct route 24 not reproduced, 16 partially reproduced. Pair 9-16 shows the printed relation and 1-9 does not; the three other pairs are not significant, as the paper says. Leaving out motion-correlated data does not change which pairs are significant by the anatomical route. The outcome is the same under the five ICA seeds, and the measured values agree to within 0.01. The readings of the open details differ, so the outcome rests on the assumptions below, and the authors are asked about them in the findings.
  - SPM12, GIFT 3.0a and the FNC toolbox need MATLAB. Their steps are re-implemented in Python from the source of SPM12 and GIFT, and ANTs does the normalisation in place of SPM12.
  - Assumed, normalisation through the anatomical image (O2 a), which the paper calls "the reference anatomical image" (Methods 2.3, paragraph 1). The direct route from the functional image is the other reading.
  - Assumed, time courses detrended as GIFT does by default (DETRENDNUMBER 3). The paper does not mention it. With it the motion rule keeps 84.0% of data units and without it 9.0%, where the paper kept 85.8% (Methods 2.3, paragraph 5). This was settled after results without detrending had been seen; they stay among the readings.
  - Assumed, a time shift of up to 3 s (O6 a), the value GIFT's defaults file gives as the sa
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'))
print(list(r))
for i,f in enumerate(r['findings'],1): print(i,yaml.safe_dump(f,sort_keys=False,width=200))
print(r.get('verifications'))
for o in r['outcomes'][-4:]: print(yaml.safe_dump(o,sort_keys=False,width=200))
c=yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))
last=None
for x in c['claims'][10:]:
    print('##',x['id'],'|',x['criterion'],'| dep',x.get('depends_on'))
E
ls transcripts/bezmaternykh-2021; grep -ln "round: 1" attempts/*.yaml | head -3; grep -n "verification" -A60 schemas/attempt*.json | head -150
```

```
<persisted-output>
Output too large (36.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/blhidwspv.txt

Preview (first 2KB):
Thu Dec 31 16:18:13 UTC 2026
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings']
1 kind: metadata_error
severity: critical
datasets:
- openneuro-ds002748
- openneuro-ds003007
notebook: reproduce_bezmaternykh_2021.ipynb
output: finding-sub51-sub28
statement: ds002748 sub-51 and ds003007 sub-28 have identical values in 15 of the 16 participant columns the two tables share (sex, IQ, diagnosis and all questionnaire scores, among them ZSRDS 53 and BDI
  33), but their images are of different people. After rigid registration the fine detail of their anatomical images correlates at 0.41 and 0.36, as between different people (0.21 to 0.47), where two sessions
  of one person give 0.72 to 0.96. The one column that differs is age, 29 and 27. The other 28 patients of ds003007 all have their first recording in ds002748, with rows equal in every shared column. So
  one of these two rows carries another person's scores, or one set of images is filed under the wrong number. Which of the two could not be told, and nothing in the files points to it.

2 kind: identifier_missing
severity: major
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
P=executed/bezmaternykh-2021/.venv/bin/python; ls executed/bezmaternykh-2021/.venv/bin | head -30; cat > $TMPDIR/prof.py <<'E'
import sys,time,cProfile,pstats,json,resource
sys.path.insert(0,'entries/bezmaternykh-2021')
import rsn,numpy as np
t=time.time()
f1=rsn.snapshot(*rsn.STUDY1); f2=rsn.snapshot(*rsn.STUDY2)
tpl=rsn.templates(); print('templates',time.time()-t)
sc=json.loads(rsn.fetch(f1["task-rest_bold.json"]["url"]))
p="sub-45/func/sub-45_task-rest_bold.nii.gz"
print(f1[p])
job=(p,f1[p]["url"],f1["sub-45/anat/sub-45_T1w.nii.gz"]["url"],{k:tpl[k] for k in("t1","brain","epi","affine","shape")},np.array(sc["SliceTiming"]),True)
pr=cProfile.Profile();pr.enable();o=rsn.session(job);pr.disable()
print(o['seconds'],o['qc'])
pstats.Stats(pr).sort_stats('cumtime').print_stats(35)
print(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
$P $TMPDIR/prof.py 2>&1 | tail -80 | cut -c1-160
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
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cp entries/bezmaternykh-2021/rsn.py $TMPDIR/rsn_old.py
python3 - <<'E'
p='entries/bezmaternykh-2021/rsn.py'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)
r('''    full = 2 * n - 1
    size = [int(s) for s in full]
    f = np.fft.rfftn(x, size)
    xc = np.fft.fftshift(np.fft.irfftn(np.abs(f) ** 2, size))
''','''    full = [int(k) for k in 2 * n - 1]
    size = [sfft.next_fast_len(k, real=True) for k in full]           # any size from 2n - 1 gives the same lags
    xc = sfft.irfftn(np.abs(sfft.rfftn(x, size)) ** 2, size)
    xc = xc[np.ix_(*[np.arange(-(k - 1), k) for k in n])]
''')
r('''    s = np.maximum(np.abs(np.fft.fftn(xc)), 1e-4)
    return 0.5 * np.log(2 * np.pi * np.e) + np.log(s).sum() / 2 / s.sum()
''','''    s = np.maximum(np.abs(sfft.rfftn(xc)), 1e-4)                      # half of the spectrum; its other half is equal
    both = np.full(s.shape[2], 2.0)
    both[0] = 1
    return 0.5 * np.log(2 * np.pi * np.e) + (np.log(s) @ both).sum() / 2 / (s @ both).sum()
''')
r('''import pandas as pd
from scipy import ndimage as ndi
''','''import pandas as pd
from scipy import fft as sfft
from scipy import ndimage as ndi
''')
r('''    epi = _ants(mean_epi, aff)
    out, qc = {}, {}
''','''    epi = _ants(mean_epi, aff)
    b = tpl["brain"]
    # how well the headers alone place the images, before any registration
    qc = {"epi_before_r": _placed_r(mean_epi, aff, tpl, "epi")}
    out = {}
''')
r('''        b = tpl["brain"]
        qc["t1_stripped"]''','''        qc["t1_before_r"] = _placed_r(d, img.affine, tpl, "t1")
        qc["t1_slices"] = _planes(syn["warpedmovout"].numpy())
        qc["t1_stripped"]''')
r('''def normalise(mean_epi''','''def _placed_r(vol, aff, tpl, name):
    """Correlation of a volume with a template over the brain when only the headers place it."""
    m = np.linalg.inv(aff) @ tpl["affine"]
    v = ndi.affine_transform(np.asarray(vol, np.float32), m[:3, :3], m[:3, 3], output_shape=tpl["shape"], order=1)
    return float(np.corrcoef(v[tpl["brain"]], tpl[name][tpl["brain"]])[0, 1])


PLANES = (45, 42, 56)        # voxel indices of the sagittal and two axial planes kept for the registration figure


def _planes(vol):
    x, z1, z2 = PLANES
    return [np.asarray(q, np.float32) for q in (vol[x], vol[:, :, z1], vol[:, :, z2])]


def normalise(mean_epi''')
r('''        ok = first[brain] & (m > 0)
''','''        whole = np.zeros(brain.shape, np.float32)
        whole[brain] = m
        qc[f"{name}_epi_slices"] = _planes(whole)
        ok = first[brain] & (m > 0)
''')
r('''LAGS = {"3 s": ("fnc", True, False), "1 TR": (1, True, False), "2 TR": (2, True, False),
        "3 s, low-pass": ("fnc", True, True), "3 s, not detrended": ("fnc", False, False), "no shift": (0, True, False)}''',
'''LAGS = {"3 s": ("fnc", True, False), "1 TR": (1, True, False), "2 TR": (2, True, False),
        "3 s, low-pass": ("fnc", True, True), "3 s, not detrended": ("fnc", False, False),
        "1 TR, not detrended": (1, False, False), "2 TR, not detrended": (2, False, False), "no shift": (0, True, False)}''')
open(p,'w').write(s)
E
cat > $TMPDIR/test.py <<'E'
import sys,time,json,os
from concurrent.futures import ThreadPoolExecutor
import importlib.util as iu
def load(p,n):
    s=iu.spec_from_file_location(n,p);m=iu.module_from_spec(s);s.loader.exec_module(m);return m
new=load('entries/bezmaternykh-2021/rsn.py','new');old=load(os.environ['TMPDIR']+'/rsn_old.py','old')
import numpy as np
f1=new.snapshot(*new.STUDY1);tpl=new.templates()
sc=json.loads(new.fetch(f1["task-rest_bold.json"]["url"]))
sub=sys.argv[1]
job=(sub,f1[f"{sub}/func/{sub}_task-rest_bold.nii.gz"]["url"],f1[f"{sub}/anat/{sub}_T1w.nii.gz"]["url"],{k:tpl[k] for k in("t1","brain","epi","affine","shape")},np.array(sc["SliceTiming"]),True)
m=sys.argv[2]
o=(new if m=='new' else old).session(job)
print(sub,m,o['seconds'],o['mdl_t1'],o['mdl_epi'],{k:round(v,5) for k,v in o['qc'].items() if 'slices' not in k},o['data']['t1']['U'].astype(float).std(),o['data']['epi']['kept'])
E
P=executed/bezmaternykh-2021/.venv/bin/python
for a in "sub-45 new" "sub-45 old" "sub-10 new" "sub-10 old"; do $P $TMPDIR/test.py $a & done; wait; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
r=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'))
for i,f in enumerate(r['findings'],1):
    if i>2: print(i,f['kind'],f.get('severity'),f.get('about'),f.get('output'),'|',f['statement'])
print(r.get('verifications'))
E
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/bezmaternykh-2021.yaml'))
last=None
for x in c['claims'][10:]:
    k=' '.join(x['criterion'].split())
    if x['id'] in('s1-dmn-lfr-most-discriminating','s1-zsrds-dmn-lfr-combined','s1-no-correlation-within-groups','s2-nt-ic3-ic17','s2-cbt-ic1-ic3','s2-decrease-untreated-increase-treated') or '-correlation' in x['id'] or 'unrelated' in x['id'] or 'shared' in x['id'] or 'survives' in x['id']:
        print('##',x['id'],'|',k)
E
ls schemas; python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    j=json.load(open(f)); 
    def find(o):
        if isinstance(o,dict):
            for k,v in o.items():
                if k=='verifications': print(json.dumps(v,indent=1)[:6000])
                else: find(v)
        elif isinstance(o,list):
            for v in o: find(v)
    find(j)
E
grep -l "round: 1" attempts/*.yaml | head -3
```

```
sub-10 new (23.066816568374634, 66.71443676948547, 94.21431732177734) 16 19 {'epi_before_r': 0.19115, 't1_before_r': 0.1528, 't1_stripped': 0.85684, 't1_template_r': 0.71105, 't1_epi_template_r': 0.63935, 'epi_epi_template_r': 0.80481} 1.0007175328439644 0.9380649682051131
sub-10 old (22.189554929733276, 66.10701537132263, 98.3145227432251) 16 19 {'t1_stripped': 0.85684, 't1_template_r': 0.71105, 't1_epi_template_r': 0.63935, 'epi_epi_template_r': 0.80481} 1.0007175328439644 0.9380649682051131
sub-45 new (22.023939847946167, 64.69244980812073, 105.9973714351654) 19 19 {'epi_before_r': 0.29108, 't1_before_r': 0.05396, 't1_stripped': 0.89173, 't1_template_r': 0.43147, 't1_epi_template_r': 0.69173, 'epi_epi_template_r': 0.82309} 1.0884875031280097 0.9399565314991489
sub-45 old (22.873457193374634, 65.49607300758362, 119.91754603385925) 19 19 {'t1_stripped': 0.89173, 't1_template_r': 0.43147, 't1_epi_template_r': 0.69173, 'epi_epi_template_r': 0.82309} 1.0884875031280097 0.9399565314991489
Thu Dec 31 16:22:22 UTC 2026
```

```
3 metadata_error minor None finding-headers-differ | Two recordings that are in both datasets have the same voxels but different position headers (ds002748 sub-41 and ds003007 sub-24, moved by up to 0.4 mm and turned by 0.3 degrees; ds002748 sub-40 and ds003007 sub-25, moved by up to 0.2 mm). Which header is right is not stated.
4 data_missing minor None finding-no-second-t1 | The 15 untreated patients (sub-01 to sub-15) have no anatomical image of the second session, while the 14 treated ones do. The dataset does not say so. The image of the first session can stand in for it.
5 data_missing minor None finding-madrs-missing | Only 3 of the 6 neurofeedback patients have MADRS scores at both times, where the paper's Table 9 has 4 to 6 patients. Coefficients of 0.8, 0.2 and -0.4 in its MADRS columns cannot come from 3 patients. In the combined treatment group 9 patients have both, where Table 10 has 10 to 11.
6 metadata_insufficient minor None finding-stripped-and-length | The anatomical images are skull-stripped (86 to 90% of voxels are exactly zero), and neither README says so or names the method. A pipeline that expects whole heads aligns them badly.
7 other minor data finding-stripped-and-length | Each run has 100 volumes at a TR of 2.5 s, 250 s in all, where the paper says participants lay still for 6 minutes (Methods 2.2).
8 other minor data sanity | The diagnosis column of ds002748 differs from the paper in two of 51 patients. It has one F34.1 (dysthymia), as the paper says, one F34.9 and one n/a, where the paper lists only F32.0, F32.1 and one F34.1.
9 methods_unavailable None None None | Question for the authors. Were the images normalised through the anatomical image or directly from the functional ones, and with which slice order? The paper says "normalization of the images to MNI space" and "the default settings were used" (Methods 2.3, paragraph 1), and SPM12 has a default for neither. The two routes give different components, and several claims change out
[... 10 more lines not kept]
```

```
## s1-dmn-lfr-most-discriminating | M1 to M8 over all pairs of accepted components, all cases, ranked by the p-value of the between-group t-test. The sentence speaks of one pair of networks, which two component pairs represent (1-9 and 9-16). Readings are (a) the smallest p-value belongs to 1-9 or 9-16; (b) 1-9 and 9-16 have the two smallest, as in Table 3 (0.004 and 0.005). Reproduced when (a) or (b) holds with FC higher in DEP. Readings O4 to O8.
## s1-zsrds-dmn-lfr-combined | M1 to M8 on study 1, HC and DEP together; Spearman correlation of FC with baseline ZSRDS for the five pairs of Table 4. Reproduced when 1-9 and 9-16 are positive with p < 0.05 and within tolerance and 1-16, 5-8 and 11-13 have p of 0.05 or more. Partially reproduced when at least one of 1-9 and 9-16 is positive with p < 0.05 but another part fails. Readings O1 to O3, O5 to O7 and O10. Whether motion-correlated data were left out of this test is not said; (a) all cases, (b) after M9.
## s1-no-correlation-within-groups | A claim of absence, judged on the paper's test. M1 to M8 on study 1; Spearman correlation of FC with baseline ZSRDS for the five pairs of Table 4, in DEP and in HC separately, threshold p < 0.05 uncorrected (Table 4 note). Reproduced when none of the ten tests is significant, not reproduced when any is; every coefficient is given. Whether BDI and MADRS were also tried is not said, as Table 4 shows ZSRDS only; they are shown as variants. Whether motion-correlated data were left out is not said either; (a) all cases, (b) after M9. Open details O1 to O3, O5 to O7 and O10.
## s2-nt-ic3-ic17 | M1 to M8 on study 2, with the components matched by M6; the 15 patients of the group. Reproduced when the second mean is lower than the first with p < 0.05 in the paired t-test and both means are within tolerance. Partially reproduced when it is lower with p < 0.05 but a mean is outside tolerance. Not reproduced otherwise. Readings O2, O3 and O5 to O7.
## s2-cbt-ic1-ic3 | M1 to M8 on study 2, 
[... 127 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev $TMPDIR/cache; cp entries/bezmaternykh-2021/rsn.py $TMPDIR/dev/rsn.py
cat > $TMPDIR/dev/cache.py <<'E'
import json,os,pickle,sys,time
import numpy as np, rsn
from concurrent.futures import ProcessPoolExecutor,as_completed
import multiprocessing as mp
C=os.environ['TMPDIR']+'/cache/'
def one(j):
    k,job=j
    p=C+str(rsn.zlib.crc32(k.encode()))+'.pkl'
    if not os.path.exists(p):
        o=rsn.session(job)
        pickle.dump((k,o),open(p+'.tmp','wb'),4); os.rename(p+'.tmp',p)
    return k
if __name__=='__main__':
    t=time.time()
    f1,f2=rsn.snapshot(*rsn.STUDY1),rsn.snapshot(*rsn.STUDY2)
    tpl=rsn.templates(); pickle.dump(tpl,open(C+'tpl.pickle','wb'),4)
    times=np.array(json.loads(rsn.fetch(f1["task-rest_bold.json"]["url"]))["SliceTiming"])
    al,ids,an=rsn.runs(f1,f2); small={k:tpl[k] for k in("t1","brain","epi","affine","shape")}
    jobs={}
    for s,f in((1,f1),(2,f2)):
        for _,_,p in al[s]: jobs.setdefault(ids[p],(p,f[p]["url"],f[an[p]]["url"],small,times,True))
    with ProcessPoolExecutor(4,mp_context=mp.get_context('spawn')) as ex:
        fs=[ex.submit(one,j) for j in jobs.items()]
        for n,x in enumerate(as_completed(fs),1):
            x.result()
            if n%26==0: print(n,len(jobs),round((time.time()-t)/60,1),flush=True)
E
executed/bezmaternykh-2021/.venv/bin/python $TMPDIR/dev/cache.py; ls $TMPDIR/cache | wc -l; du -sh $TMPDIR/cache; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
p='entries/bezmaternykh-2021/rsn.py'
s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a)
    s=s.replace(a,b)
r('''LOWEST = 0.31        # the best template correlation of the paper's weakest named component (Table 5, IC12)
''','''LOWEST = 0.31        # the best template correlation of the paper's weakest named component (Table 5, IC12)
# Assumption, made in reply to the first verification round, after the results had been seen. A best match that correlates
# below this with the paper's template (or, without a template, with the described region) is not the paper's component,
# and a significant result on it is not counted as support. The matches of the main reading fall at 0.02 or less, or at 0.20
# or more, so any bound between those gives the same outcomes there.
RECOVERED = 0.1
''')
r('''    template, for the described region to be among the three
    regions''','''    template, for the described region to be among the three
    regions''') if False else None
r('''        out.append(dict(ic=ic, component=k, template''','''        quality = w["t"][k] if w["temp"] else w["a"][k]
        out.append(dict(ic=ic, component=k, quality=quality, recovered=bool(quality >= RECOVERED), template''')
r('''    def clean(self, i, j, norm="t1", how="anatomy", seed=None, motion''','''    def grade(self, i, j, norm="t1", how="anatomy", seed=None):
        """Quality of the worse of the two matches: its correlation with the template, or the region without one."""
        m = self.match[norm, how, self.seeds[0] if seed is None else seed]
        return float(min(m.quality[i], m.quality[j]))

    def clean(self, i, j, norm="t1", how="anatomy", seed=None, motion''')
r('''                                     motion=mo, found=found, HC=''','''                                     motion=mo, found=found, quality=st.grade(i, j, norm, how, seed), HC=''')
r('''scale=scale, found=found, n=int(pre.sum()),
''','''scale=scale, found=found,
                             quality=st.grade(i, j, norm, how, seed), n=int(pre.sum()),
''')
r('''                    r, p, n, pe = spearman(x, y, exact and sc == "r")
''','''                    r, p, n, pe = spearman(x, y, exact)
''')
r('''                                     score=scale, kind=kind, r=r, p=p, n=n, p_exact=pe))
''','''                                     score=scale, kind=kind, r=r, p=p, n=n, p_exact=pe, found=st.pair(i, j, norm, how, lag, seed)[1],
                                     quality=st.grade(i, j, norm, how, seed)))
''')
r('''    print("Main reading under the five seeds:", s.outcome.tolist())
    return lab
''','''    print("Main reading under the five seeds:", s.outcome.tolist())
    if core.outcome.nunique() > 1:
        print("Readings by outcome (R reproduced, P partially, N not):")
        short = core.outcome.map({R: "R", P: "P", N: "N"})
        for col in ["lag", "match", "scale", "var", "motion", "clean"]:
            if col in core and (col in ("lag", "match") or pd.crosstab(core[col], short).drop_duplicates().shape[0] > 1):
                t = pd.crosstab([core.norm, core[col]], short)
                print(f"  {col}:", {a: {str(b): " ".join(f"{k}{v}" for k, v in t.loc[(a, b)].items() if v) for b in t.loc[a].index} for a in NORMS})
    return lab


LOG = []             # one row for each conclusion, for the table of what the outcomes rest on


def _routes(d, by, rule):
    """The outcome of `rule` in the main reading of each normalisation, and its counts over the readings."""
    lab = d.groupby(by, sort=False).apply(rule, include_groups=False).rename("outcome").reset_index()
    q = main(lab)
    if "clean" in q:
        q = q[~q.clean]
    core = lab[(lab.seed == 0) & (lab.lag != "no shift")]
    return dict(zip(q.norm, q.outcome)), core.outcome.value_counts().to_dict()


def conclude(d, by, rule, name, support=True, exact=False):
    """tally() for a claim, and what its outcome rests on.

    support: the claim is of an effect, so a significant result counts only where both components were recovered
    (RECOVERED). Two variants are printed, one that counts every match, which is the criterion's words alone, and one that
    counts only matches of fair quality (`found`). A claim of absence is judged on the paper's test as it is.
    exact: the outcome with the exact permutation p in place of the t approximation (O10 b) is printed too."""
    def judged(x, ok):
        if "raw" in x:
            return x.assign(hit=x.raw & ok), rule
        return x.assign(ok=ok), lambda g: rule(g) if g.ok.all() else N
    row = dict(claim=name)
    every = pd.Series(True, d.index)
    ok = d.quality >= RECOVERED if support else every
    lab = tally(*(lambda a, b: (a, by, b))(*judged(d, ok)))
    row["main"], row["direct"] = (_routes(*(lambda a, b: (a, by, b))(*judged(d, ok)))[0][k] for k in NORMS)
    if support:
        for key, use, words in (("any match", every, "Counting every match, whatever its quality"), ("fair only", d.found, "Counting only matches of fair quality")):
            o, c = _routes(*(lambda a, b: (a, by, b))(*judged(d, use)))
            print(f"{words}: anatomical route {o['t1']}; direct route {o['epi']}; over the readings {c}")
            row[key], row[key + ", direct"] = o["t1"], o["epi"]
    if exact:
        e = d.assign(p=d.p_exact.where(d.p_exact.notna(), d.p))
        if "raw" in e:
            e["raw"] = (np.sign(e.r) == np.sign(e.paper)) & (e.p < 0.05)
        o, c = _routes(*(lambda a, b: (a, by, b))(*judged(e, ok)))
        print(f"With the exact permutation p (O10 b): anatomical route {o['t1']}; direct route {o['epi']}; over the readings {c}")
        row["exact p"], row["exact p, direct"] = o["t1"], o["epi"]
    LOG.append(row)
    return lab
''')
r('''    tally(d, BY + ["var", "motion"], lambda g: rule(g.iloc[0]))
''','''    conclude(d, BY + ["var", "motion"], lambda g: rule(g.iloc[0]), f"study 1, {i}-{j}")
''')
r('''def show_change(st, i, j, groups, paper, rule):''','''def show_change(st, i, j, groups, paper, rule, name=""):''')
r('''    tally(d, BY, lambda g: rule(g.iloc[0]))
''','''    conclude(d, BY, lambda g: rule(g.iloc[0]), f"{name} {i}-{j}")
''')
r('''             f"{'' if r.found else ', a poor match'})"''','''             f"{'' if r.found else ', a poor match' if r.recovered else ', not recovered'})"''') if s.count('''             f"{'' if r.found else ', a poor match'})"''') else r('''f"{'' if r.found else ', a poor match'})"''','''f"{'' if r.found else ', a poor match' if r.recovered else ', not recovered'})"''')
r('''    d["hit"] = (np.sign(d.r) == np.sign(d.paper)) & (d.p < 0.05)
''','''    d["raw"] = (np.sign(d.r) == np.sign(d.paper)) & (d.p < 0.05)
    d["hit"] = d.raw & (d.quality >= RECOVERED)
    d["recovered"] = d.quality >= RECOVERED
''')
r('''(["p_exact"] if exact else []) + ["hit", "close"]]''','''(["p_exact"] if exact else []) + ["recovered", "raw", "hit", "close"]]''')
r('''    """Criterion of the study 2 correlation claims."""''','''    """Criterion of the study 2 correlation claims. A hit has the printed sign, p < 0.05 and both components recovered."""''')
# full tables of components and templates
r('''def tissue(maps, mask, tpl):''','''def template_table(maps, mask, tpl):
    """Correlation of every component's map with each of the ten FMRIB maps."""
    return pd.DataFrame(_corr(maps, np.stack([x[tpl["brain"]][mask] for x in tpl["rsn"]])), index=range(1, len(maps) + 1), columns=RSN)


def tissue(maps, mask, tpl):''')
open(p,'w').write(s)
E
python3 $TMPDIR/edit1.py && python3 -m py_compile entries/bezmaternykh-2021/rsn.py && rm -rf entries/bezmaternykh-2021/__pycache__ && grep -n "poor match" entries/bezmaternykh-2021/rsn.py; date -u
```

```
26 104 11.4
52 104 21.6
78 104 31.9
104 104 41.6
105
4.2G	/tmp/claude-1001/cache
Thu Dec 31 17:04:47 UTC 2026
```

```
1066:                     f"{'' if r.found else ', a poor match' if r.recovered else ', not recovered'})" for r in m.itertuples())
Thu Dec 31 17:04:47 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import nbformat,re
p='entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'
nb=nbformat.read(p,4); C=nb.cells
def cell(start,kind='code'):
    m=[c for c in C if start in c.source and c.cell_type==kind]; assert len(m)==1,(start,len(m)); return m[0]
def r(c,a,b,n=1):
    assert c.source.count(a)==n,(a,c.source.count(a)); c.source=c.source.replace(a,b)
new=lambda k,s:(nbformat.v4.new_code_cell(s) if k=='c' else nbformat.v4.new_markdown_cell(s))
def after(c,*cells):
    i=next(k for k,x in enumerate(C) if x is c); C[i+1:i+1]=list(cells)
# md5 wording
c=cell('byte-identical (same MD5)')
r(c,'print(len(same), "first-session runs','print("The id OpenNeuro gives a file holds its size and MD5, for example", ids[runs[2][0][2]])\nprint(len(same), "first-session runs')
# registration
c=cell('What the checks show.','markdown')
after(c,new('m','''### Registration of each run

The correlation of every run with the templates before registration, when only the file headers place it, and after it. The figure
shows the run with the weakest anatomical fit (sub-45 of study 1), the next two, and one with a middling fit, each with the outline of the template's brain.'''),
new('c','''q = pd.DataFrame([dict(run=x["key"].split("/")[-1].replace("_task-rest_bold.nii.gz", ""), study=1 if x["key"].count("/") == 2 else 2,
                      **{k: v for k, v in x["qc"].items() if not k.endswith("slices")}) for x in done.values()])
q = q.sort_values("t1_template_r").reset_index(drop=True)
steps = {"anatomical, headers only": "t1_before_r", "anatomical, registered": "t1_template_r", "functional, headers only": "epi_before_r",
         "functional, anatomical route": "t1_epi_template_r", "functional, direct route": "epi_epi_template_r"}
table = q[["run", "study", *steps.values()]].rename(columns={v: k for k, v in steps.items()})
print("Correlation with the template over the brain, minimum / median / maximum of", len(q), "runs")
for name in steps:
    print(f"  {name:30s}", spread(table[name]))
print("Runs whose correlation is not higher after registration:", {n: table.run[table[n] <= table[b]].tolist() for n, b in
      (("anatomical, registered", "anatomical, headers only"), ("functional, anatomical route", "functional, headers only"), ("functional, direct route", "functional, headers only"))})
print("\\nThe eight weakest anatomical fits")
print(table.head(8).round(2).to_string(index=False))

chosen = [*q.run[:3], q.run[len(q) // 2]]
by_run = {x["key"].split("/")[-1].replace("_task-rest_bold.nii.gz", ""): x["qc"] for x in done.values()}
outline = rsn._planes(template["brain"].astype(float))
fig, axes = plt.subplots(4, 9, figsize=(13, 6.6))
for row, name in zip(axes, chosen):
    for k, (key, title) in enumerate((("t1_slices", "anatomical"), ("t1_epi_slices", "functional, anatomical route"), ("epi_epi_slices", "functional, direct route"))):
        for j in range(3):
            ax = row[3 * k + j]
            ax.imshow(by_run[name][key][j].T, cmap="gray", origin="lower")
            ax.contour(outline[j].T, [0.5], colors="#f47230", linewidths=0.7)
            ax.set_xticks([]), ax.set_yticks([])
            if j == 1 and name == chosen[0]:
                ax.set_title(title, fontsize=9)
    row[0].set_ylabel(name, fontsize=8)
fig.suptitle("Normalised images with the outline of the template's brain", fontsize=10)
plt.tight_layout()
plt.show()'''))
# matching
c=cell('m["by template alone"] = o.component + 1')
after(c,new('m','''Every component against every template. The verifier asked whether the paper's components that have no counterpart exist elsewhere in the
decomposition. The tables give the correlation of each of our components with the ten FMRIB maps, and with the regions the paper describes for the components of its own
that have no template or a weak match.'''),
new('c','''described = {1: (11, 16, 17), 2: (12, 14, 16, 17)}
for study in (1, 2):
    for route in rsn.NORMS:
        out, mask = ica[study, route]
        maps = out[S[study].seeds[0]]["map"]
        t = rsn.template_table(maps, mask, template)
        for ic in described[study]:
            t[f"regions of IC{ic}"] = rsn.region_r(maps, mask, study, ic, template)
        m = S[study].match[route, "anatomy", S[study].seeds[0]]
        t["matched to"] = pd.Series({k + 1: f"IC{i}" for i, k in m.component.items()}).reindex(t.index).fillna("")
        print(f"\\nStudy {study}, {'anatomical route' if route == 't1' else 'direct route'}")
        print(t.round(2).to_string())
        lost = m.index[~m.recovered].tolist()
        print("Not recovered (match below 0.1):", [f"IC{i}" for i in lost], "| highest value any component reaches:",
              {f"IC{i}": round(float((t[["DMN", "left frontoparietal"]].mean(axis=1) if (study, i) == (2, 12) else t[f"regions of IC{i}"]).max()), 2) for i in lost if i in described[study]})'''))
c=cell('montage(1)\nmontage(2)')
r(c,'''- r.template}''','') if False else None
r(c,'''fig.suptitle(f"Study {study}. Components''','''fig.suptitle(f"Study {study}, {'anatomical' if route == 't1' else 'direct'} route. Components''')
r(c,'print(f"study {study}: map maxima','print(f"study {study}, {route}: map maxima')
r(c,'montage(1)\nmontage(2)','''def every_map(study, route):
    out, mask = ica[study, route]
    maps = out[S[study].seeds[0]]["map"]
    names = {k: f"IC{i}" for i, k in S[study].match[route, "anatomy", S[study].seeds[0]].component.items()}
    best = rsn.template_table(maps, mask, template)
    fig, axes = plt.subplots(2, 10, figsize=(15, 4))
    for ax in axes.flat:
        ax.axis("off")
    for ax, k in zip(axes.flat, range(len(maps))):
        vol = np.zeros(template["shape"])
        v = np.zeros(template["brain"].sum())
        v[mask] = maps[k]
        vol[template["brain"]] = v
        z = int((vol > 2).sum((0, 1)).argmax())
        ax.imshow(template["t1"][:, :, z].T, cmap="gray", origin="lower")
        ax.imshow(np.ma.masked_less(vol[:, :, z].T, 1), cmap="Blues_r", vmin=0, vmax=5, origin="lower")
        ax.set_title(f"{k + 1} ({names.get(k, 'no match')})\\n{best.columns[best.iloc[k].argmax()]} {best.iloc[k].max():.2f}", fontsize=7)
    fig.suptitle(f"Study {study}, {'anatomical' if route == 't1' else 'direct'} route. All components, with the FMRIB map each correlates with best", fontsize=9)
    plt.tight_layout()
    plt.show()
for study in (1, 2):
    for route in rsn.NORMS:
        montage(study, route)
        every_map(study, route)''')
# pair counts
c=cell('counts = pd.DataFrame(rows)')
r(c,'print("Outcome:", R if (a & b).any()','''m = counts[(counts.components == "matched") & (counts.lag != "no shift")]
a2, b2 = m.significant.between(6.3, 7.7), m.still.between(4.5, 5.5)
print(f"Not counted above, the 55 pairs of the matched components over {len(m)} readings: both counts within tolerance {int((a2 & b2).sum())}, one {int((a2 ^ b2).sum())}; by route",
      {r: (int((a2 & b2)[m.route == r].sum()), int((a2 ^ b2)[m.route == r].sum())) for r in rsn.NORMS})
print("Outcome:", R if (a & b).any()''')
# sub-45 variant
c=cell('without sub-09')
r(c,'''    rows.append((f"{i}-{j}", w.p, q.p, w.p_clean, q.p_clean))''','''    x = rsn.main(rsn.between(s1, i, j, scales=("r",), exclude=["sub-45"])).iloc[0]
    rows.append((f"{i}-{j}", w.p, q.p, x.p, w.p_clean, q.p_clean, x.p_clean))''')
r(c,'"p, without sub-09", "p after M9, all 72", "p after M9, without sub-09"]','"p, without sub-09", "p, without sub-45", "p after M9, all 72", "after M9, without sub-09", "after M9, without sub-45"]')
# conclude
for c in C:
    if c.cell_type!='code': continue
    m=re.search(r'\["(depr_[a-z_"\', ]+)\], \(',c.source)
    if 'rsn.show_change(' in c.source:
        g='TR' if '"depr_cbt", "depr_nfb"' in c.source else 'NT' if 'no_treatment' in c.source else 'CBT' if 'cbt' in c.source else 'NFB'
        c.source,n=re.subn(r'\)$',f', "{g}")',c.source.rstrip()); assert n==1
    if 'rsn.tally(d, rsn.BY, rsn.corr_rule)' in c.source:
        g=re.search(r'GROUPS\["(\w+)"\]',c.source)[1]; k=re.search(r'"(change|baseline)"',c.source)[1]
        ex=', exact=True' if 'exact=True' in c.source else ''
        c.source=c.source.replace('rsn.tally(d, rsn.BY, rsn.corr_rule)',f'rsn.conclude(d, rsn.BY, rsn.corr_rule, "{g}, {k} correlations"{ex})')
r(cell('def rule_zsrds'),'rsn.tally(d, rsn.BY + ["clean"], rule_zsrds)','rsn.conclude(d, rsn.BY + ["clean"], rule_zsrds, "study 1, ZSRDS correlations")')
c=cell('TABLE6 = [')
r(c,'lab = rsn.tally(d, rsn.BY, rsn.absent_rule)','lab = rsn.conclude(d, rsn.BY, rsn.absent_rule, "CBT, no change correlations", support=False, exact=True)')
c=cell('every_scale = [')
r(c,'_ = rsn.tally(d, rsn.BY, rsn.absent_rule)','_ = rsn.conclude(d, rsn.BY, rsn.absent_rule, "NFB, 13-14 unrelated", support=False, exact=True)')
c=cell('absence([((11, 16), s, k)')
r(c,'_ = rsn.tally(pd.concat(frames), rsn.BY, rsn.absent_rule)','_ = rsn.conclude(pd.concat(frames, ignore_index=True), rsn.BY, rsn.absent_rule, "TR and NFB, 11-16 unrelated", support=False, exact=True)')
# correction
c=cell('def corrected(')
r(c,'    return N if t.below.any() else R','    return (N if t.below.any() else R), (N if t.below_paper_bound.any() else R)')
r(c,'print(f"Over {len(grid)} readings:", grid.value_counts()','paper_bound = grid.map(lambda o: o[1])\ngrid = grid.map(lambda o: o[0])\nprint(f"Over {len(grid)} readings:", grid.value_counts()')
r(c,'seed1=a, seed2=b) for a','seed1=a, seed2=b)[0] for a')
r(c,'print("Outcome under the main reading:", corrected("t1", "signed", rsn.MAIN_LAG, "r"))','''print("Outcome under the main reading:", corrected("t1", "signed", rsn.MAIN_LAG, "r")[0])
print("With the paper's own bounds, 0.05/55 and 0.05/78: main reading", corrected("t1", "signed", rsn.MAIN_LAG, "r")[1], "; direct route", corrected("epi", "signed", rsn.MAIN_LAG, "r")[1], "; over the readings", paper_bound.value_counts().to_dict())''')
# rests-on table before Summary
i=next(k for k,x in enumerate(C) if x.source.startswith('## Summary'))
C[i:i]=[new('m','## What the outcomes rest on'),new('c','''log = pd.DataFrame(rsn.LOG).fillna("")
short = {R: "yes", P: "partly", N: "no"}
print("Outcome of each pair and correlation claim (yes reproduced, partly partially, no not reproduced). 'main' is the outcome given; the others change one choice.")
print(log.replace(short).to_string(index=False))
for col, base in (("direct", "main"), ("any match", "main"), ("fair only", "main"), ("exact p", "main"), ("any match, direct", "direct"), ("exact p, direct", "direct")):
    x = log[(log[col] != "") & (log[col] != log[base])]
    print(f"{col} differs from {base}:", {a: f"{short[b]} to {short[c]}" for a, b, c in zip(x.claim, x[base], x[col])})''')]
for c in C:
    c.pop('id',None) if nb.nbformat_minor<5 else None
nbformat.validate(nb); nbformat.write(nb,p)
E
cp entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb $TMPDIR/nb_orig.ipynb
python3 $TMPDIR/edit2.py
python3 - <<'E'
p='entries/bezmaternykh-2021/rsn.py'
s=open(p).read()
a='''    z = (tpl["affine"][2, :3] @ np.indices(tpl["shape"])[:, b][:, mask] + tpl["affine"][2, 3])
'''
assert s.count(a)==1
s=s.replace(a,'')
s=s.replace('''    ids = tpl["label_names"]
    big =''','''    big =''')
o='''            names = [r for r in regions if r != "sup"]
            want = [i for n, i in ids.items() if any(n.startswith(r + " ") for r in names)]
            assert len(want) == len(names), (ic, names)
            roi = np.isin(lab, want) & ((z >= 40) if "sup" in regions else True)
            a = _corr(maps, roi[None].astype(float))[:, 0]
'''
assert s.count(o)==1
s=s.replace(o,'''            roi, want = _regions(regions, mask, tpl)
            a = _corr(maps, roi[None].astype(float))[:, 0]
''')
s=s.replace('''def match(maps, mask, study, tpl, reading="anatomy"):''','''def _regions(regions, mask, tpl):
    """The described regions as a map over the mask, and their label numbers."""
    b = tpl["brain"]
    lab = tpl["labels"][b][mask]
    z = (tpl["affine"][2, :3] @ np.indices(tpl["shape"])[:, b][:, mask] + tpl["affine"][2, 3])
    names = [r for r in regions if r != "sup"]
    want = [i for n, i in tpl["label_names"].items() if any(n.startswith(r + " ") for r in names)]
    assert len(want) == len(names), names
    return np.isin(lab, want) & ((z >= 40) if "sup" in regions else True), want


def region_r(maps, mask, study, ic, tpl):
    """Correlation of every component's map with the regions the paper describes for its component ic."""
    return _corr(maps, _regions(TARGETS[study][ic][1], mask, tpl)[0][None].astype(float))[:, 0]


def match(maps, mask, study, tpl, reading="anatomy"):''')
open(p,'w').write(s)
E
cp entries/bezmaternykh-2021/rsn.py $TMPDIR/dev/rsn.py
cat > $TMPDIR/dev/ica.py <<'E'
import sys,os,pickle,glob,zlib,rsn,time
if __name__=='__main__':
    C=os.environ['TMPDIR']+'/cache/'; study,route=int(sys.argv[1]),sys.argv[2]; t=time.time()
    f1,f2=rsn.snapshot(*rsn.STUDY1),rsn.snapshot(*rsn.STUDY2); al,ids,an=rsn.runs(f1,f2)
    E=[]
    for _,_,p in al[study]:
        o=pickle.load(open(C+str(zlib.crc32(ids[p].encode()))+'.pkl','rb'))[1]
        E.append(dict(data={route:o['data'][route]}))
    cl,n={1:("s1-components",20),2:("s2-components",17)}[study]; seed=rsn.seed_of(cl)
    r=rsn.group_ica(E,route,n,[seed+k for k in(0,1000,2000,3000,4000)],workers=2)
    pickle.dump(r,open(C+f'ica{study}{route}.pickle','wb'),4); print(time.time()-t)
E
P=executed/bezmaternykh-2021/.venv/bin/python
($P $TMPDIR/dev/ica.py 1 t1; $P $TMPDIR/dev/ica.py 2 t1)& ($P $TMPDIR/dev/ica.py 1 epi; $P $TMPDIR/dev/ica.py 2 epi)& wait; date -u; free -g|head -2
```

```
t1, 72 sessions, 20 components, 198971 voxels in the mask, 1.4 min
86.68630599975586
epi, 72 sessions, 20 components, 221477 voxels in the mask, 1.5 min
93.99053478240967
t1, 58 sessions, 17 components, 190296 voxels in the mask, 1.1 min
70.32790064811707
epi, 58 sessions, 17 components, 220999 voxels in the mask, 1.3 min
76.2738401889801
Thu Dec 31 17:08:28 UTC 2026
               total        used        free      shared  buff/cache   available
Mem:              15           1           8           0           5          14
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/S.py <<'E'
import sys,os,pickle,zlib,rsn,time,pandas as pd
C=os.environ['TMPDIR']+'/cache/'; st=int(sys.argv[1]); t=time.time()
f={1:rsn.snapshot(*rsn.STUDY1),2:rsn.snapshot(*rsn.STUDY2)}; al,ids,an=rsn.runs(f[1],f[2])
tpl=pickle.load(open(C+'tpl.pickle','rb'))
E=[]
for _,_,p in al[st]:
    o=pickle.load(open(C+str(zlib.crc32(ids[p].encode()))+'.pkl','rb'))[1]; k=o['data']; o['data']={'t1':dict(kept=k['t1']['kept'])}; E.append(o)
pickle.dump([ids[p] for _,_,p in al[st]],open(C+f'ids{st}.pickle','wb')); pickle.dump(E,open(C+f'every{st}.pickle','wb'),4)
T=pd.read_csv(f[st]["participants.tsv"]["url"],sep="\t")
t0=pd.DataFrame(al[st],columns=["participant_id","session","path"]).merge(T,on="participant_id",validate="m:1")
ica={r:pickle.load(open(C+f'ica{st}{r}.pickle','rb')) for r in rsn.NORMS}
S=rsn.Study(st,ica,E,t0,tpl); S.ica=None
pickle.dump(S,open(C+f'S{st}.pickle','wb'),4); print(time.time()-t)
E
cat > $TMPDIR/dev/run.py <<'E'
"""run.py start stop out : exec notebook cells [start,stop) with cached heavy steps; ranges are cell indices."""
import sys,os,pickle,io,contextlib,traceback,time,nbformat,json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
C=os.environ['TMPDIR']+'/cache/'; OUT=os.environ['TMPDIR']+'/out/'; os.makedirs(OUT,exist_ok=True)
a,b,name=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
nb=nbformat.read('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb',4)
import rsn
g={'__name__':'nb'}
import numpy as np
tpl=pickle.load(open(C+'tpl.pickle','rb')); rsn.templates=lambda:tpl
exec(nb.cells[1].source,g)
ev={s:pickle.load(open(C+f'every{s}.pickle','rb')) for s in(1,2)}
g['every']=ev; g['done']={i:x for s in(2,1) for i,x in zip(pickle.load(open(C+f'ids{s}.pickle','rb')),ev[s])}
def spread(x):
    q=np.percentile(x,[0,50,100]); return f"{q[0]:.3g} / {q[1]:.3g} / {q[2]:.3g}"
g['spread']=spread
if a>20:
    S={s:pickle.load(open(C+f'S{s}.pickle','rb')) for s in(1,2)}; g['S']=S; g['s1'],g['s2']=S[1],S[2]
    g['ica']={(s,r):pickle.load(open(C+f'ica{s}{r}.pickle','rb')) for s in(1,2) for r in rsn.NORMS}
    g['people']={1:g['people1'],2:g['people2']}; g['hc']=(S[1].table.group=='control').values
need=['def components(','def pair_rule','GROUPS = {']
n=[0]
def show(*k,**w):
    plt.savefig(OUT+f'{name}_{n[0]}.png',dpi=80); print('<figure',f'{name}_{n[0]}.png>'); n[0]+=1; plt.close('all')
plt.show=show
if name=='rest': rsn.LOG[:]=sum((json.load(open(OUT+f'{x}.log')) for x in ('s1','s2a','s2b')),[])
with open(OUT+name+'.txt','w') as f:
    for i,c in enumerate(nb.cells):
        if c.cell_type!='code': continue
        sel=a<=i<b
        if not sel and not (i>25 and any(q in c.source for q in need) and i<a): continue
        buf=io.StringIO(); t=time.time()
        try:
            with contextlib.redirect_stdout(buf): exec(compile(c.source if sel or 'GROUPS' not in c.source else [l for l in c.source.split('\n') if l.startswith('GROUPS')][0],f'cell{i}','exec'),g)
        except Exception: buf.write(traceback.format_exc()); print('ERROR',i,traceback.format_exc()[-600:])
        if sel: f.write(f'\n=== {i} {c.metadata.get("tags","")} {time.time()-t:.1f}s\n{buf.getvalue()}'); f.flush()
if name!='rest': json.dump(rsn.LOG,open(OUT+name+'.log','w'))
print(name,'done')
E
P=executed/bezmaternykh-2021/.venv/bin/python
export OMP_NUM_THREADS=1
$P $TMPDIR/dev/S.py 1 & $P $TMPDIR/dev/S.py 2 & wait
python3 - <<'E'
import nbformat
nb=nbformat.read('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type=='markdown' and c.source.startswith('#') : print(i,c.source.split('\n')[0])
E
date -u
```

```
25.65303897857666
39.79326796531677
0 # Reproducing Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007
4 ## Data check
8 ### Registration of each run
10 ### Problems found in the data
17 ## Group ICA and the paper's components
26 ## Study 1
27 ### s1-components
30 ### s1-seven-pairs-five-after-motion
34 ### s1-dmn-lfr-ic1-ic9
37 ### s1-within-dmn-ic1-ic16
40 ### s1-dmn-lfr-ic9-ic16
43 ### s1-dmn-ecn-ic11-ic13
46 ### s1-visual-audial-ic5-ic8
49 ### s1-rfr-cerebellum-ic2-ic20
52 ### s1-dmn-language-ic11-ic17
55 ### s1-visual-language-ic5-ic17
60 ### s1-dmn-lfr-most-discriminating
63 ### s1-zsrds-dmn-lfr-combined
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
P=executed/bezmaternykh-2021/.venv/bin/python; export OMP_NUM_THREADS=1 PYTHONPATH=$TMPDIR/dev; R=$TMPDIR/dev/run.py
(time $P $R 9 10 reg; time $P $R 20 25 maps; $P $R 170 173 both1)& (time $P $R 25 69 s1)& (time $P $R 69 130 s2a)& (time $P $R 130 169 s2b; time $P $R 173 176 both2)& wait; date -u; grep -c . $TMPDIR/out/*.txt
```

```
153 and 110 files listed; 72 and 58 functional runs, 104 different files
reg done

real	0m2.713s
user	0m2.043s
sys	0m0.170s
153 and 110 files listed; 72 and 58 functional runs, 104 different files
ERROR 20 Traceback (most recent call last):
  File "/tmp/claude-1001/dev/run.py", line 35, in <module>
    with contextlib.redirect_stdout(buf): exec(compile(c.source if sel or 'GROUPS' not in c.source else [l for l in c.source.split('\n') if l.startswith('GROUPS')][0],f'cell{i}','exec'),g)
                                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell20", line 3, in <module>
NameError: name 'S' is not defined

ERROR 22 Traceback (most recent call last):
  File "/tmp/claude-1001/dev/run.py", line 35, in <module>
    with contextlib.redirect_stdout(buf): exec(compile(c.source if sel or 'GROUPS' not in c.source else [l for l in c.source.split('\n') if l.startswith('GROUPS')][0],f'cell{i}','exec'),g)
                                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "cell22", line 4, in <module>
NameError: name 'ica' is not defined
[... 48 more lines not kept]
```

**Agent**

Fast now. Rerunning the maps cells and the summary table, and reading the new results.

**Agent calls Bash**

```bash
P=executed/bezmaternykh-2021/.venv/bin/python; export OMP_NUM_THREADS=1 PYTHONPATH=$TMPDIR/dev; R=$TMPDIR/dev/run.py; sed -i 's/if a>20:/if a>=20:/' $R
$P $R 20 25 maps & $P $R 177 178 rest & wait; cd $TMPDIR/out; cat reg.txt rest.txt maps.txt; ls *.png
```

**Agent calls Bash**

```bash
cd $TMPDIR/out; cat s1.txt | cut -c1-700
```

**Agent calls Bash**

```bash
cd $TMPDIR/out; grep -v "^Matches\|^Paper:\|^Patients\|^Variant\|five seeds" s2a.txt | cut -c1-600
```

**Agent calls Bash**

```bash
cd $TMPDIR/out; grep -v "Range of r over five\|five seeds" s2b.txt | cut -c1-900; cat both1.txt both2.txt
```

```
<persisted-output>
Output too large (32.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/b0ow29k50.txt

Preview (first 2KB):
153 and 110 files listed; 72 and 58 functional runs, 104 different files
rest done
153 and 110 files listed; 72 and 58 functional runs, 104 different files
maps done

=== 9  0.9s
Correlation with the template over the brain, minimum / median / maximum of 104 runs
  anatomical, headers only       0.0418 / 0.154 / 0.238
  anatomical, registered         0.431 / 0.731 / 0.791
  functional, headers only       -0.103 / 0.205 / 0.435
  functional, anatomical route   0.502 / 0.629 / 0.725
  functional, direct route       0.572 / 0.794 / 0.874
Runs whose correlation is not higher after registration: {'anatomical, registered': [], 'functional, anatomical route': [], 'functional, direct route': []}

The eight weakest anatomical fits
            run  study  anatomical, headers only  anatomical, registered  functional, headers only  functional, anatomical route  functional, direct route
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (33.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/b1qvxi7ku.txt

Preview (first 2KB):
=== 25  0.1s
Per cent of data units (participant and pair) kept by the motion rule; the paper kept 85.8
motion of          another person's motion        own motion       
correlation                       absolute signed   absolute signed
route detrending                                                   
epi   GIFT default                   100.0  100.0       87.9   92.2
      none                            16.1   21.4        8.1   13.7
t1    GIFT default                   100.0  100.0       84.0   89.5
      none                            16.6   22.4        9.0   14.4

=== 28 ['claim:s1-components'] 0.0s
t1: minimal description length, mean 19.01, median 19, range 6 to 30 over 72 runs (paper 20)
   accepted components: {'signed': 9, 'absolute': 7} (paper 11); pairs 36; over five seeds [9, 9, 9, 9, 9]
   t1, signed rule: estimate within tolerance True, count within tolerance False
   t1, absolute rule: estimate within tolerance True, count within tolerance False
            1      2      3     4      5      6     7      8      9      10    11     12     13     14    15    16    17     18    19    20
[... 10 more lines not kept]
```

```
=== 71 ['claim:s2-components'] 0.0s
t1: minimal description length, mean 17.71, median 18, range 8 to 26 over 58 runs (paper 17)
   t1, signed rule: estimate within tolerance True, count within tolerance False
   t1, absolute rule: estimate within tolerance True, count within tolerance False
             1      2     3      4      5     6      7     8      9      10    11     12     13    14    15    16    17
GM        -0.06  -0.45  0.09   0.08   0.19  0.03  -0.01  0.19   0.05   0.04  0.04   0.05   0.03  0.11  0.14  0.16  0.12
WM         0.01    0.4 -0.11  -0.15  -0.27 -0.01  -0.01 -0.17  -0.19  -0.14 -0.02   -0.1  -0.06 -0.08 -0.09 -0.08 -0.13
CSF        0.06  -0.04  0.05   0.13    0.2 -0.03   0.03  0.01   0.27   0.22 -0.03   0.11   0.07 -0.02 -0.05  -0.1  0.05
accepted  False  False  True  False  False  True  False  True  False  False  True  False  False  True  True  True  True
epi: minimal description length, mean 17.71, median 18, range 9 to 27 over 58 runs (paper 17)
   epi, signed rule: estimate within tolerance True, count within tolerance False
   epi, absolute rule: estimate within tolerance True, count within tolerance False
            1      2     3      4     5      6     7     8      9      10    11    12     13     14     15     16     17
GM        0.16   0.03  0.14   0.09  0.25   0.07  0.12  0.29  -0.03   0.08   0.1  0.05    0.1  -0.02   0.09   0.01  -0.03
WM       -0.16  -0.07 -0.12  -0.15 -0.21  -0.14 -0.08 -0.22  -0.14  -0.22  -0.1   0.0  -0.16   0.02  -0.27   0.04   -0.0
CSF       0.06   0.07  -0.0   0.11  0.01    0.1 -0.02 -0.03   0.23   0.26  0.04 -0.06   0.13   0.01   0.31  -0.09   0.07
accepted  True  False  True  False  True  False  True  True  False  False  True  True  False  False  False  False  False
Outcome: partially reproduced
Matched components that the tissue rule accepts, anatomical route: [1, 5, 7, 9, 10, 12, 16, 17]
Counterparts of fair quality: 9 of 13 ; direct route 9
[... 265 more lines not kept]
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e/tool-results/b6z426d5b.txt

Preview (first 2KB):
=== 132  0.3s
                          r, all  p, all  n, all  r, without  p, without  n, without
study 1, 1-9 ZSRDS         0.123   0.332    64.0       0.116       0.367        63.0
study 1, 9-16 ZSRDS        0.311   0.013    64.0       0.309       0.014        63.0
study 1, 1-16 ZSRDS       -0.061   0.630    64.0      -0.033       0.795        63.0
study 1, 5-8 ZSRDS         0.027   0.831    64.0       0.058       0.653        63.0
study 1, 11-13 ZSRDS       0.079   0.537    64.0       0.104       0.418        63.0
NFB, 1-3 ZSRDS change      0.500   0.391     5.0       0.000       1.000         4.0
NFB, 5-13 ZSRDS change    -0.700   0.188     5.0      -0.400       0.600         4.0
NFB, 1-3 ZSRDS baseline   -0.700   0.188     5.0      -0.400       0.600         4.0
NFB, 13-14 BDI change     -0.928   0.008     6.0      -0.872       0.054         5.0
TR, 1-3 BDI change         0.269   0.424    11.0       0.255       0.476        10.0
TR, 1-3 ZSRDS change       0.616   0.058    10.0       0.471       0.201         9.0
TR, 5-11 ZSRDS change      0.494   0.147    10.0       0.445       0.230         9.0
TR, 10-12 ZSRDS baseline   0.671   0.034    10.0       0.546       0.128         9.0

[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/out; sed -n 20,60p rest.txt | cut -c1-400; echo; cat rest.txt | cut -c1-420
```

```
TR 5-13     no    yes        no               yes        no               yes                        
                   TR 11-16     no     no        no                no        no                no                        
                   TR 14-16     no     no        no                no        no                no                        
                   TR 15-17     no     no        no                no        no                no                        
                    CBT 1-3 partly partly    partly            partly        no                no                        
                   CBT 5-11     no     no        no                no        no                no                        
                   CBT 5-13     no    yes        no               yes        no               yes                        
                  CBT 14-16     no     no        no                no        no                no                        
                  CBT 15-17     no     no        no                no        no                no                        
                    NFB 1-3     no     no        no                no        no                no                        
                  NFB 11-16     no     no        no                no        no                no                        
                  NFB 13-14     no     no        no                no        no                no                        
    NT, change correlations     no     no        no                no        no                no                        
  NT, baseline correlations     no     no        no                no        no                no                        
 CBT, baseline correlations     no     no        no                no        no                no      no              no
CBT, no change correlations     no     no                                                             yes              no
   NFB, change correlations     no     no        no                n
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/out; cut -c1-260 maps.txt | sed -n 1,75p
```

```
=== 20  0.0s

Study 1, through the anatomical image; mean template correlation 0.529 (paper 0.622)
    component  quality  recovered                         template  template_r  printed_r  region_r  found  by template alone
ic                                                                                                                           
1          15     0.76       True                              DMN        0.76       0.69      0.59   True                 15
2           1     0.57       True             right frontoparietal        0.57       0.69       NaN   True                  1
5          16     0.74       True                    medial visual        0.74       0.82       NaN   True                 16
8          20     0.62       True                           audial        0.62       0.62       NaN   True                 20
9           3     0.63       True              left frontoparietal        0.63       0.76       NaN   True                  3
10         11     0.49       True  lateral visual / occipital pole        0.49       0.46       NaN   True                 11
11         13     0.23       True                             none         NaN        NaN      0.23  False                 13
13         10     0.43       True                executive control        0.43       0.62      0.37   True                  4
16         17     0.20       True                              DMN        0.20       0.57      0.09  False                  2
17          2     0.25       True                             none         NaN        NaN      0.25   True                  6
20         19     0.32       True                       cerebellum        0.32       0.37       NaN   True                 19

Study 1, functional image directly; mean template correlation 0.432 (paper 0.622)
    component  quality  recovered                         template  template_r  printed_r  region_r  found  by template alone
ic                                                    
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/out; cut -c1-260 maps.txt | sed -n 75,240p
```

```
4            0.14            0.03           -0.19 -0.11        0.06          0.13    0.18               0.44                  0.12                 0.08             0.13             0.08            -0.06           
5            0.01           -0.01           -0.16 -0.01        0.28         -0.02   -0.08              -0.08                 -0.02                -0.04            -0.01            -0.02            -0.03           
6           -0.11           -0.08           -0.01 -0.01       -0.00         -0.06   -0.01              -0.11                 -0.02                -0.07             0.01            -0.07             0.01           
7           -0.07            0.05           -0.07 -0.03       -0.08         -0.04    0.01               0.01                 -0.01                -0.03            -0.03            -0.03            -0.04           
8            0.04           -0.03           -0.14  0.08       -0.01         -0.02    0.01               0.04                 -0.04                -0.04            -0.03             0.04            -0.04           
9           -0.06            0.01           -0.09 -0.01        0.21         -0.06    0.02              -0.01                 -0.02                -0.04            -0.01            -0.02            -0.02           
10          -0.11           -0.06           -0.01  0.06       -0.00         -0.10   -0.11               0.43                 -0.10                -0.09            -0.06             0.06            -0.09       IC13
11           0.11            0.11            0.49  0.02        0.04          0.04   -0.11              -0.16                 -0.00                -0.04            -0.05            -0.02            -0.03       IC10
12          -0.00            0.25            0.18 -0.03        0.09         -0.05   -0.06               0.02                 -0.02                 0.02             0.04            -0.06            -0.02           
13           0.03           -0.18            0.03 -0.03       -0.01       
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/out; cut -c1-650 s1.txt | sed -n 20,170p | grep -v "^Matches\|^Paper:\|five seeds\|^  scale\|^  var\|^  motion"
```

```
CSF       0.11   0.15   0.13  0.07   0.08   0.17  0.04   0.27  -0.02   0.04  0.03    0.2   0.13   0.07  0.02   0.0 -0.11   0.12 -0.11  0.07
accepted  True  False  False  True  False  False  True  False  False  False  True  False  False  False  True  True  True  False  True  True
epi: minimal description length, mean 18.31, median 18, range 13 to 27 over 72 runs (paper 20)
   epi, signed rule: estimate within tolerance True, count within tolerance True
   epi, absolute rule: estimate within tolerance True, count within tolerance False
            1     2      3     4      5      6     7     8      9      10    11     12     13    14    15     16    17    18     19     20
GM        0.11  0.08   0.11  0.17   0.07  -0.01  0.25  0.05  -0.08  -0.05  0.12   -0.0  -0.01  0.18  0.07   0.01  0.14   0.2    0.1  -0.03
WM       -0.11 -0.13  -0.17 -0.16  -0.21  -0.08 -0.17 -0.06  -0.13  -0.06 -0.18  -0.02  -0.01 -0.21  -0.1  -0.17 -0.14 -0.19  -0.22   0.03
CSF       0.05  0.08   0.12  0.04   0.27   0.16 -0.06  0.04   0.28   0.14  0.12   0.05   0.04  0.11  0.06   0.27  0.03  0.05   0.23  -0.01
accepted  True  True  False  True  False  False  True  True  False  False  True  False  False  True  True  False  True  True  False  False
Outcome: reproduced
Matched components that the tissue rule accepts, anatomical route: [1, 2, 5, 8, 10, 16, 20]
Counterparts of fair quality: 9 of 11 ; direct route 8

=== 31 ['claim:s1-seven-pairs-five-after-motion'] 26.0s
route components lag scale     var   motion  pairs  significant  by_chance  still  kept
   t1     signed 3 s     r Student absolute     36            4        1.8      3  84.0
   t1   absolute 3 s     r Student absolute     21            3        1.0      2  82.1
   t1    matched 3 s     r Student absolute     55            4        2.8      3  84.5
  epi     signed 3 s     r Student absolute     45            3        2.2      2  87.9
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/out; cut -c1-650 s1.txt | sed -n '/=== 58/,$p' | grep -v "Range of r over\|^  scale" | cut -c1-500
```

```
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cut -c1-520 $TMPDIR/out/s1.txt | sed -n '/=== 53/,$p' | grep -v "Range of r over\|^  scale\|^Matches\|^Paper:"
```

```
=== 53 ['claim:s1-dmn-language-ic11-ic17'] 0.7s
norm      HC    DEP       t      p  t_clean  p_clean  kept_HC  kept_DEP
  t1 -0.0255 0.0923 -1.5907 0.1162  -1.2788   0.2056       20        45
 epi -0.0045 0.1683 -1.8734 0.0652  -1.2072   0.2323       18        42
Variant without a shift, anatomical route: {'HC': -0.05, 'DEP': 0.098, 't': -2.582, 'p': 0.012, 'p_clean': 0.029}
Range over five seeds: HC -0.0255 to -0.0253, DEP 0.0922 to 0.0925, p 0.1162 to 0.1164
Range over readings: t -2.50 to 1.63, p 0.0164 to 0.9723
Both means within tolerance, main readings: {'t1': True, 'epi': True}
Outcome under the main reading (anatomical route): not reproduced
Outcome with the direct functional route, all else equal: not reproduced
Outcomes over the 224 readings: {'not reproduced': 208, 'partially reproduced': 8, 'reproduced': 8}
  anatomical route: {'not reproduced': 104, 'partially reproduced': 8} ; direct route: {'not reproduced': 104, 'reproduced': 8}
Main reading under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
Readings by outcome (R reproduced, P partially, N not):
  lag: {'t1': {'1 TR': 'N16', '1 TR, not detrended': 'N16', '2 TR': 'N16', '2 TR, not detrended': 'N16', '3 s': 'N16', '3 s, low-pass': 'N8 P8', '3 s, not detrended': 'N16'}, 'epi': {'1 TR': 'N16', '1 TR, not detrended': 'N16', '2 TR': 'N16', '2 TR, not detrended': 'N16', '3 s': 'N8 R8', '3 s, low-pass': 'N16', '3 s, not detrended': 'N16'}}
  match: {'t1': {'anatomy': 'N48 P8', 'template': 'N56'}, 'epi': {'anatomy': 'N52 R4', 'template': 'N52 R4'}}
  var: {'t1': {'Student': 'N52 P4', 'Welch': 'N52 P4'}, 'epi': {'Student': 'N56', 'Welch': 'N48 R8'}}
Counting every match, whatever its quality: anatomical route not reproduced; direct route not reproduced; over the readings {'not reproduced': 208, 'partially reproduced': 8, 'reproduced': 8}
Counting only matches of fair quality: anatomical route not reproduced; direct route not reproduced; over the re
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-560 $TMPDIR/out/s2b.txt | sed -n '/=== 134/,/=== 163/p' | grep -v "^  scale\|MADRS change  6\|BDI change  5\|Range of r over five"
```

```
=== 134 ['claim:s2-nt-change-correlations'] 0.3s
norm  clean pair score   kind  n  paper      r      p  recovered   raw   hit  close
  t1  False  1-3 ZSRDS change 14  0.625 0.3050 0.2890       True False False  False
  t1  False 5-11 ZSRDS change 14 -0.674 0.2519 0.3849       True False False  False
 epi  False  1-3 ZSRDS change 14  0.625 0.4287 0.1261       True False False  False
 epi  False 5-11 ZSRDS change 14 -0.674 0.0354 0.9045       True False False  False
Range of r over readings: {('1-3', 'ZSRDS', 'change'): {'min': 0.21, 'max': 0.53}, ('5-11', 'ZSRDS', 'change'): {'min': -0.61, 'max': 0.31}}
Outcome under the main reading (anatomical route): not reproduced
Outcome with the direct functional route, all else equal: not reproduced
Outcomes over the 56 readings: {'not reproduced': 48, 'partially reproduced': 8}
  anatomical route: {'not reproduced': 28} ; direct route: {'not reproduced': 20, 'partially reproduced': 8}
Main reading under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
Readings by outcome (R reproduced, P partially, N not):
  lag: {'t1': {'1 TR': 'N4', '1 TR, not detrended': 'N4', '2 TR': 'N4', '2 TR, not detrended': 'N4', '3 s': 'N4', '3 s, low-pass': 'N4', '3 s, not detrended': 'N4'}, 'epi': {'1 TR': 'N2 P2', '1 TR, not detrended': 'N4', '2 TR': 'N2 P2', '2 TR, not detrended': 'N4', '3 s': 'N2 P2', '3 s, low-pass': 'N2 P2', '3 s, not detrended': 'N4'}}
  match: {'t1': {'anatomy': 'N14', 'template': 'N14'}, 'epi': {'anatomy': 'N14', 'template': 'N6 P8'}}
Counting every match, whatever its quality: anatomical route not reproduced; direct route not reproduced; over the readings {'not reproduced': 48, 'partially reproduced': 8}
Counting only matches of fair quality: anatomical route not reproduced; direct route not reproduced; over the readings {'not reproduced': 48, 'partially reproduced': 8}

=== 137 ['claim:s2-nt-baseline-correlations'] 0.5s
norm  clean  pair score     kind  n  paper  
[... 233 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/out/both1.txt $TMPDIR/out/both2.txt | cut -c1-900; grep -A3 "^=== 129" -A14 $TMPDIR/out/s2a.txt | tail -5
```

```
=== 171 ['claim:two-pairs-shared-between-studies'] 107.2s
t1, unthresholded: map correlations {'S1 IC1 with S2 IC10': 0.97, 'S1 IC16 with S2 IC12': -0.09, 'S1 IC11 with S2 IC16': -0.38, 'S1 IC13 with S2 IC11': 0.91} (paper 0.85, 0.41, 0.57, 0.63)
   variants: S1 IC16 with S2 IC16 0.2 (paper 0.41); S1 IC11 with S2 IC17 0.07 (paper 0.56)
   significant in study 1 with all cases and after M9: [(5, 10), (5, 17), (5, 20)]
   significant in study 2 in any group: [(1, 3), (1, 17), (5, 12), (5, 14), (5, 16), (7, 10), (10, 11), (10, 15), (10, 16), (11, 12), (11, 16), (12, 14)]
   study 1 pairs whose best-matching pair changes in study 2: [] | not reproduced
t1, t > 2: map correlations {'S1 IC1 with S2 IC10': 0.99, 'S1 IC16 with S2 IC12': -0.06, 'S1 IC11 with S2 IC16': -0.09, 'S1 IC13 with S2 IC11': 0.96} (paper 0.85, 0.41, 0.57, 0.63)
   variants: S1 IC16 with S2 IC16 0.17 (paper 0.41); S1 IC11 with S2 IC17 0.14 (paper 0.56)
   significant in study 1 with all cases and after M9: [(5, 10), (5, 17), (5, 20)]
   significant in study 2 in any group: [(1, 3), (1, 17), (5, 12), (5, 14), (5, 16), (7, 10), (10, 11), (10, 15), (10, 16), (11, 12), (11, 16), (12, 14)]
   study 1 pairs whose best-matching pair changes in study 2: [] | not reproduced
epi, unthresholded: map correlations {'S1 IC1 with S2 IC10': 0.81, 'S1 IC16 with S2 IC12': -0.01, 'S1 IC11 with S2 IC16': -0.05, 'S1 IC13 with S2 IC11': 0.95} (paper 0.85, 0.41, 0.57, 0.63)
   variants: S1 IC16 with S2 IC16 0.54 (paper 0.41); S1 IC11 with S2 IC17 0.49 (paper 0.56)
   significant in study 1 with all cases and after M9: [(2, 8), (2, 10), (2, 16), (5, 16), (11, 13), (11, 16)]
   significant in study 2 in any group: [(1, 3), (1, 12), (5, 9), (5, 13), (5, 16), (9, 15), (10, 16), (11, 12), (12, 13), (13, 14), (14, 17)]
   study 1 pairs whose best-matching pair changes in study 2: [((11, 16), (10, 16))] | not reproduced
epi, t > 2: map correlations {'S1 IC1 with S2 IC10': 0.85, 'S1 IC16 with S2 IC12': 0.01, 'S1 IC11 with S2 IC16': 
[... 45 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/reg_0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/maps_5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out/maps_4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import nbformat
p='entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'
nb=nbformat.read(p,4); C=nb.cells
def cell(start,kind='code'):
    m=[c for c in C if start in c.source and c.cell_type==kind]; assert len(m)==1,(start,len(m)); return m[0]
def r(c,a,b,n=1):
    assert c.source.count(a)==n,(a,c.source.count(a)); c.source=c.source.replace(a,b)
c=cell('files1 = rsn.snapshot("ds002748"')
r(c,'''import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import rsn
from rsn import N, P, R
''','''import rsn                 # first, as it sets the linear algebra to one thread
from rsn import N, P, R

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
''')
c=cell('def every_map'); r(c,'figsize=(15, 4))','figsize=(15, 4.8))')
c=cell('described = {1:')
a=c.source.index('        lost = m.index'); c.source=c.source[:a]+'''        for i in m.index[~m.recovered]:
            v = t[["DMN", "left frontoparietal"]].mean(axis=1) if (study, i) == (2, 12) else t[f"regions of IC{i}"]
            print(f"IC{i} not recovered (match {m.quality[i]:.2f}). Best component whatever it is matched to: {v.idxmax()} ({t['matched to'][v.idxmax()] or 'no match'}), {v.max():.2f}")'''
c=cell('def shared(')
r(c,'''    (a, m1), (b, m2) = maps_of(1, route, cut, k), maps_of(2, route, cut, k)
    use = m1 & m2
    C = rsn._corr(a[:, use], b[:, use])
''','''    if (route, cut, k) not in between_studies:
        (a, m1), (b, m2) = maps_of(1, route, cut, k), maps_of(2, route, cut, k)
        between_studies[route, cut, k] = rsn._corr(a[:, m1 & m2], b[:, m1 & m2])
    C = between_studies[route, cut, k]
''')
r(c,'def shared(','between_studies = {}          # correlation of every map of study 1 with every map of study 2\ndef shared(')
# header
c=cell('**Main reading and its assumptions.**','markdown')
r(c,'''Shifts up to 1 and 2 TR and a low-pass filter are the other readings.''','''Shifts up to 1 and 2 TR, each with and without detrending, and a low-pass filter are the other readings.''')
i=c.source.index('5. A component of the paper'); j=c.source.index('The seeds of the ICA are those')
c.source=c.source[:i]+'''5. A component of the paper that has no good counterpart here is still given its best match, as O5 has no lower bound. A gate that would
   have blocked such claims was tried while preparing and dropped, after connectivity had been seen. The quality of each match is printed with each claim.
6. A significant result is counted as support for a claim only if both components were recovered, that is, if each best match correlates at 0.1 or more
   with the paper's template (or, without a template, with the region it describes). Below that the component is not the paper's. This rule was added in reply to the first
   verification round, after the results had been seen. It changes two outcomes, `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations`,
   from partially reproduced to not reproduced. Each claim also prints its outcome without the rule and with a stricter one. Claims of absence are judged on the paper's test alone.
7. p-values of rank correlations come from the t approximation (O10 a). For the groups of 3 to 6 patients the outcome with exact permutation p-values (O10 b) is printed beside it.

'''+c.source[j:]
c=cell('Matching to the paper\'s component numbers','markdown')
c.source='''Matching to the paper's component numbers (M6, O5). Component numbers are ours, from 1. `quality` is the correlation of the match with the paper's template or,
without one, with the region it describes, and `recovered` says whether it reaches 0.1. `found` marks a match of
fair quality (template correlation of at least 0.31, or the described region among the component's three strongest). It decides no outcome; the outcomes it would change are listed near the end.'''
c=cell('What the checks show.','markdown')
r(c,"No run was left out for it.","No run was left out for it. The figure below shows its brain filling the template's outline, and leaving it out changes no significance in study 1 (shown after the pair claims).")
nbformat.write(nb,p)
E
python3 $TMPDIR/edit3.py
P=executed/bezmaternykh-2021/.venv/bin/python; export OMP_NUM_THREADS=1 PYTHONPATH=$TMPDIR/dev; R=$TMPDIR/dev/run.py
(time $P $R 170 173 both1) & $P $R 22 24 maps & wait; diff <(grep -v === $TMPDIR/out/both1.txt) <(grep -v === $TMPDIR/out/both1.txt); grep "not recovered\|Over 448" $TMPDIR/out/*.txt
python3 - <<'E'
import nbformat
nb=nbformat.read('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb',4)
import yaml
rec={o['claim']:o for o in yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'))['outcomes']}
cl=None
for c in nb.cells:
    if c.source.startswith('### '): cl=c.source.split('\n')[0][4:]
    if c.source.startswith('**Result'):
        t=c.source.split('** ',1)[1]; n=rec[cl]['notes']
        assert n.startswith(t),cl
        print(cl,'||',n[len(t):])
E
```

```
153 and 110 files listed; 72 and 58 functional runs, 104 different files
maps done
153 and 110 files listed; 72 and 58 functional runs, 104 different files
both1 done

real	0m57.421s
user	0m56.370s
sys	0m0.560s
/tmp/claude-1001/out/both1.txt:Over 448 readings: {'not reproduced': 448}
/tmp/claude-1001/out/maps.txt:IC12 not recovered (match 0.01). Best component whatever it is matched to: 17 (IC10), 0.40
/tmp/claude-1001/out/maps.txt:IC14 not recovered (match 0.02). Best component whatever it is matched to: 5 (IC14), 0.02
/tmp/claude-1001/out/maps.txt:IC17 not recovered (match 0.00). Best component whatever it is matched to: 1 (IC13), 0.14
/tmp/claude-1001/out/maps.txt:IC12 not recovered (match -0.03). Best component whatever it is matched to: 11 (IC10), 0.27
/tmp/claude-1001/out/s2a.txt:Matches of IC3 and IC17: anatomical route component 9 (template r 0.28, paper 0.36, region r nan, a poor match), component 11 (template r nan, paper nan, region r 0.00, not recovered) ; direct route component 10 (template r 0.15, paper 0.36, region r nan, a poor match), component 9 (template r nan, paper nan, region r 0.15)
/tmp/claude-1001/out/s2a.txt:Matches of IC7 and IC17: anatomical route component 3 (template r 0.57, paper 0.71, region r nan), component 11 (template r nan, paper nan, region r 0.00, not recovered) ; direct route component 6 (template r 0.53, paper 0.71, region r nan), component 9 (template r nan, paper nan, region r 0.15)
/tmp/claude-1001/out/s2a.txt:Matches of IC10 and IC12: anatomical route component 17 (template r 0.75, paper 0.75, region r 0.59), component 16 (template r 0.01, paper 0.31, region r -0.06, not recovered) ; direct route component 11 (template r 0.53, paper 0.75, region r 0.46), component 14 (template r -0.03, paper 0.31, region r -0.04, not recovered)
/tmp/claude-1001/out/s2a.txt:Matches of IC10 and IC14: anatomical route component 17 (template r 0.75, paper 0.75, region r 0.59), component 5 (template r nan, paper nan, region r 0.02, not recover
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
"""gen.texts(outputs) -> {claim: (outcome words, text)}; outputs {claim: printed text}"""
import re,ast,json,yaml,nbformat,os
W={'reproduced':'reproduced','partially_reproduced':'partially reproduced','not_reproduced':'not reproduced'}
def f2(x):
    s=f'{float(x):.2f}'; return '0.00' if s=='-0.00' else s
def pv(x): 
    x=float(x); return 'p < 0.0001' if x==0 else f'p = {x:.3f}'
def readings(o,k=0):
    N=re.findall(r'Outcomes over the (\d+) readings: (\{.*\})',o)[k]; a,e=re.findall(r'  anatomical route: (\{.*?\}) ; direct route: (\{.*?\})',o)[k]
    if len(ast.literal_eval(N[1]))==1: return f'All {N[0]} readings give this outcome.'
    s=lambda d:', '.join(f'{v} {k}' for k,v in ast.literal_eval(d).items())
    return f'Over the {N[0]} readings the anatomical route gives {s(a)}, and the direct route {s(e)}.'
def rows(o,start):
    L=o.split('\n'); i=next(n for n,l in enumerate(L) if l.split()[:len(start)]==start); h=L[i].split(); out=[]
    for l in L[i+1:]:
        v=l.split()
        if len(v)!=len(h) or v[0] not in('t1','epi'): break
        out.append(dict(zip(h,v)))
    return out
def within(o): return ast.literal_eval(re.search(r'Both means within tolerance, main readings: (\{.*\})',o)[1])['t1']
def pair1(o,a,b):
    t,e=rows(o,['norm','HC'])
    return (f"Through the anatomical image (main reading) mean FC is {f2(t['HC'])} in HC and {f2(t['DEP'])} in DEP (paper {a} and {b}; {'both' if within(o) else 'not both'} within tolerance), "
      f"t = {f2(t['t'])}, {pv(t['p'])} with all cases and {pv(t['p_clean'])} after the motion rule. Directly from the functional image it is {f2(e['HC'])} and {f2(e['DEP'])}, {pv(e['p'])} and {float(e['p_clean']):.3f}. "+readings(o)),[f2(t['HC']),f2(t['DEP'])]
def pair2(o,a,b):
    t,e=rows(o,['norm','n','pre']); k,n=re.search(r'Patients whose FC rises: (\d+) of (\d+)',o).groups()
    return (f"Through the anatomical image (main reading) mean FC goes from {f2(t['pre'])} to {f2(t['post'])} (paper {a} to {b}; {'both' if within(o) else 'not both'} within tolerance), paired t = {f2(t['t'])}, {pv(t['p'])}, and rises in {k} of {n} patients. "
      f"Directly from the functional image it goes from {f2(e['pre'])} to {f2(e['post'])}, {pv(e['p'])}. "+readings(o)),[f2(t['pre']),f2(t['post'])]
def corr(o):
    R=[r for r in rows(o,['norm','clean']) if r['clean']=='False']; t=[r for r in R if r['norm']=='t1']; e=[r for r in R if r['norm']=='epi']
    ex='p_exact' in t[0]
    a='; '.join(f"{r['pair']} with {r['score']} {f2(r['r'])} (paper {r['paper']}), {pv(r['p'])}, "+(f"exact {pv(r['p_exact'])}, " if ex else '')+f"N = {r['n']}" for r in t)
    b=', '.join(f"{f2(r['r'])} ({pv(r['p'])}"+(f", exact {pv(r['p_exact'])}" if ex and float(r['p'])==0 else '')+')' for r in e)
    return f"Spearman coefficients in the main reading are {a}. Directly from the functional image {'they are' if len(e)>1 else 'it is'} {b}. "+readings(o),[round(float(r['r']),3) for r in t]
def absent(o,label):
    out=[]
    for l in o.split('\n'):
        m=re.match(r'\s*[\d-]+\s+(MADRS|BDI|ZSRDS)\s+(baseline|change)\s+(\d+)\s+(\S+)\s+(\S+)\s+(\S+)$',l)
        if m: s,k,n,r,p,x=m.groups(); out.append(f"{k} with {s} {f2(r)} ({pv(p)}"+(f", exact {pv(x)}" if x!='NaN' else '')+f", N = {n})")
    return '; '.join(out)
def exact(o):
    m=re.search(r'With the exact permutation p \(O10 b\): anatomical route (.*?); direct route (.*?); over the readings (\{.*\})',o); return m[1],m[2],ast.literal_eval(m[3])
def gone(*ic): 
    n=' and '.join(f'IC{i}' for i in ic); return f"The paper's {n} {'was' if len(ic)==1 else 'were'} not recovered by the anatomical route"
def NR(ic,r): return f"{gone(ic)} (best match {r}), so this outcome says that the component is missing here and is not evidence against the paper's effect."
W12,W14,W17=NR(12,'template r 0.01, a map of the cerebellum'),NR(14,'region r 0.02'),NR(17,'region r 0.00')
WEAK16="Our counterpart of IC16 is a poor match (template r 0.20, paper 0.57), so this is weak evidence about the paper's pair."
WEAK11="Our counterpart of IC11 is a poor match by this route (no template; region r 0.23; by the direct route 0.32)."
WEAK3="Our counterpart of IC3 is a weak match (template r 0.28, paper 0.36; by the direct route 0.15)."
S1={'s1-dmn-lfr-ic1-ic9':(-0.09,0.14,"The partial ones have a shift of up to 2 TR, or no detrending."),
's1-within-dmn-ic1-ic16':(0.52,0.35,"The partial ones have no detrending and match components by template alone. "+WEAK16),
's1-dmn-lfr-ic9-ic16':(-0.12,0.07,WEAK16),
's1-dmn-ecn-ic11-ic13':(0.03,0.23,"This outcome rests on the assumed normalisation route. The direct route meets the full criterion, though only with detrending and with anatomy used in the matching, and its counterpart of IC13 is the weaker one (template r 0.25 against 0.43). "+WEAK11),
's1-visual-audial-ic5-ic8':(0.15,0.37,""),'s1-rfr-cerebellum-ic2-ic20':(0.04,0.21,""),
's1-dmn-language-ic11-ic17':(0.04,0.18,"The reproduced ones use Welch's test by the direct route with the 3 s shift, and the partial ones the low-pass filter. "+WEAK11+" On the printed means and SDs giving t near -1.7 where the paper prints -2.13, our t is nearer to the first."),
's1-visual-language-ic5-ic17':(0.13,-0.02,"The partial ones all have detrending and use anatomy in the matching. The difference after the motion rule and both means hold; the part that fails is that the paper finds no significant difference with all cases, and here there is one.")}
S2={'s2-nt-ic3-ic17':(0.16,-0.01,W17+" "+WEAK3),'s2-nt-ic7-ic11':(0.31,-0.02,"Both components have usable matches, so this one is a test of the paper's pair."),'s2-nt-ic7-ic17':(0.31,0.09,W17),
's2-nt-ic10-ic12':(0.45,0.31,W12+" Six readings of the direct route would be partially reproduced if results on that unrecovered component were counted."),'s2-nt-ic10-ic14':(-0.49,-0.34,W14),
's2-tr-ic1-ic3':(0.17,0.5,"Every reading with detrending gives reproduced and none without it does. "+WEAK3+" If only matches of fair quality counted, the outcome would be not reproduced."),
's2-tr-ic5-ic13':(0.43,0.55,"This outcome rests on the assumed normalisation route. The direct route finds the printed rise in every reading with detrending, and its matches are the better ones (template r 0.55 and 0.52 against 0.45 and 0.32). The anatomical route does not find it in any."),
's2-tr-ic11-ic16':(0.14,0.37,""),'s2-tr-ic14-ic16':(-0.01,0.19,W14),'s2-tr-ic15-ic17':(0.25,-0.01,W17),
's2-cbt-ic1-ic3':(0.3,0.53,WEAK3+" The rise and both means hold. The paper reports it as short of significance (p = 0.051), and here it is significant, which is the part that fails. If only matches of fair quality counted, the outcome would be not reproduced."),
's2-cbt-ic5-ic11':(0.36,0.54,""),
's2-cbt-ic5-ic13':(0.45,0.61,"This outcome rests on the assumed normalisation route. The direct route finds the printed rise in every reading with detrending, and its matches are the better ones (template r 0.55 and 0.52 against 0.45 and 0.32). The anatomical route does not find it in any."),
's2-cbt-ic14-ic16':(-0.07,0.22,W14),'s2-cbt-ic15-ic17':(0.28,-0.13,W17),'s2-nfb-ic1-ic3':(0.01,0.47,WEAK3),'s2-nfb-ic11-ic16':(-0.1,0.28,""),'s2-nfb-ic13-ic14':(0.3,-0.04,W14)}
CO={'s1-zsrds-dmn-lfr-combined':"Pair 9-16 shows the printed relation and 1-9 does not; the three other pairs are not significant, as the paper says. Leaving out motion-correlated data does not change which pairs are significant by the anatomical route. Support is weak, since our counterpart of IC16 is a poor match (template r 0.20, paper 0.57). If only matches of fair quality counted, the outcome would be not reproduced.",
's2-nt-change-correlations':"",
's2-nt-baseline-correlations':gone(12,14,17)+", so three of the five coefficients (10-12, 3-17 and 14-16) are not tests of the paper's pairs.",
's2-cbt-baseline-correlation':NR(17,'region r 0.00')+" The direct route has a weak counterpart (region r 0.15), and its reproduced readings have shifts of up to 1 TR or the low-pass filter. By the exact p none is significant.",
's2-nfb-change-correlations':gone(17)+", so the two MADRS coefficients, which also rest on 3 patients, are not tests of the paper's pairs. Four readings would be partially reproduced if they were counted.",
's2-nfb-baseline-correlations':"Taken by the words of the criterion alone this would be partially reproduced, because 10-12 with MADRS is exactly 1. That coefficient is not counted, for two reasons that each suffice. The paper's IC12 was not recovered (our match is a map of the cerebellum, template r 0.01). And it rests on 3 patients, where a rank correlation is 1 or -1 by chance once in three and the t approximation then gives p = 0. By the exact p no reading of either route is significant. The partial ones of the direct route come from 5-11 with MADRS, also exactly -1 over 3 patients.",
's2-tr-change-correlations':gone(12)+", so 10-12 with MADRS is not a test of the paper's pair.",
's2-tr-baseline-correlations':"Taken by the words of the criterion alone this would be partially reproduced, because 10-12 with ZSRDS has the printed sign and p < 0.05. That coefficient is not counted, because the paper's IC12 was not recovered (our match is a map of the cerebellum, template r 0.01), so it does not concern the paper's within-DMN pair. It also depends on the scores of sub-28, which are in doubt, and without them it is 0.55 with p = 0.128 (N = 9). IC17 was not recovered either, so 7-17 is not a test of the paper's pair."}
def texts(O):
    T={}
    for c,(a,b,x) in S1.items(): t,m=pair1(O[c],a,b); T[c]=((t+' '+x).strip(),m)
    for c,(a,b,x) in S2.items(): t,m=pair2(O[c],a,b); T[c]=((t+' '+x).strip(),m)
    for c,x in CO.items(): t,m=corr(O[c]); T[c]=((t+' '+x).strip(),m)
    o=O['s2-nfb-smn-unrelated-to-outcome']; a,e,n=exact(o)
    T['s2-nfb-smn-unrelated-to-outcome']=(f"The coefficients of pair 13-14 are {absent(o,'')}. {readings(o)} Two are significant by the paper's test. The MADRS one rests on 3 patients and is exactly -1. That of the change with BDI over 6 patients is significant by the exact test too, so the anatomical route gives {a} with exact p-values as well, and the direct route {e}. Without MADRS the main reading keeps the outcome and the direct route gives reproduced. Confidence is low. "+gone(14)+" (region r 0.02), so the relation concerns another component, and without the scores of sub-28, which are in doubt, the coefficient is -0.87 with p = 0.054 (N = 5).",None)
    o=O['s2-dmn-ecn-unrelated-to-outcome']; a,e,n=exact(o); tr,nf=o.split('\nNFB\n')
    T['s2-dmn-ecn-unrelated-to-outcome']=(f"In the combined treatment group the coefficients of pair 11-16 are {absent(tr,'')}. In the neurofeedback group they are {absent(nf,'')}. {readings(o)} This outcome is the literal result of the paper's test and no evidence of a relation. The only significant coefficient in the main reading is exactly 1 over the 3 neurofeedback patients with MADRS at both times, where the exact p is 0.333. With exact p-values the main reading gives {a} and the direct route {e}, where the change with ZSRDS is exactly 1 over 5 patients. Without the neurofeedback MADRS the main reading gives reproduced too.",None)
    o=O['s2-cbt-no-change-correlations']; a,e,n=exact(o)
    T['s2-cbt-no-change-correlations']=(f"2 of 36 tests are significant in the main reading, where chance gives 1.8: 7-11 with ZSRDS 0.95 (p = 0.014, exact p = 0.067, N = 5); 1-3 with ZSRDS 0.95 (p = 0.014, exact p = 0.067, N = 5). The paper prints one coefficient, 3-17 with ZSRDS (-0.158); here it is -0.47. {readings(o)[:-1]} with the t approximation. The outcome rests on that choice (O10 a), which the claims file finds to fit the paper's printed stars. With exact permutation p-values (O10 b) no test is significant in the main reading and the outcome would be {a}; the direct route would stay {e}, and over the readings {n['reproduced']} give reproduced and {n['not reproduced']} not reproduced. So this outcome is about the test and no evidence that the changes are related.",None)
    return T
def dev():
    O={}
    for n in('s1','s2a','s2b','both1','both2'):
        for b in re.split(r'\n=== ',open(os.environ['TMPDIR']+f'/out/{n}.txt').read()):
            m=re.match(r"\d+ \['claim:([^']+)'\]",b)
            if m: O[m[1]]=b
    return O
def executed(p='executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'):
    O={}
    for c in nbformat.read(p,4).cells:
        for t in c.metadata.get('tags',[]):
            if t.startswith('claim:'): O[t[6:]]='\n'+''.join(o.get('text','') for o in c.outputs)
    return O
E
cd $TMPDIR && python3 - <<'E'
import gen,yaml
T=gen.texts(gen.dev())
r={o['claim']:o for o in yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'))['outcomes']}
for c,(t,m) in T.items(): print('##',c,m,r[c].get('measured'),'\n',t)
print(len(T)); print([c for c in r if c not in T])
O=gen.dev()
for c in O:
    for l in O[c].split('\n'):
        if 'five seeds' in l and ('Main reading' in l or 'ive seeds:' in l) and len(set(l.split('[')[-1].strip('[]').split(', ')))>1: print(c,l)
E
```

```
## s1-dmn-lfr-ic1-ic9 ['-0.07', '0.05'] [-0.07, 0.05] 
 Through the anatomical image (main reading) mean FC is -0.07 in HC and 0.05 in DEP (paper -0.09 and 0.14; not both within tolerance), t = -1.43, p = 0.157 with all cases and p = 0.541 after the motion rule. Directly from the functional image it is 0.12 and 0.22, p = 0.194 and 0.236. Over the 224 readings the anatomical route gives 76 not reproduced, 36 partially reproduced, and the direct route 112 not reproduced. The partial ones have a shift of up to 2 TR, or no detrending.
## s1-within-dmn-ic1-ic16 ['0.44', '0.47'] [0.44, 0.47] 
 Through the anatomical image (main reading) mean FC is 0.44 in HC and 0.47 in DEP (paper 0.52 and 0.35; not both within tolerance), t = -0.56, p = 0.579 with all cases and p = 0.636 after the motion rule. Directly from the functional image it is 0.24 and 0.19, p = 0.490 and 0.637. Over the 224 readings the anatomical route gives 112 not reproduced, and the direct route 100 not reproduced, 12 partially reproduced. The partial ones have no detrending and match components by template alone. Our counterpart of IC16 is a poor match (template r 0.20, paper 0.57), so this is weak evidence about the paper's pair.
## s1-dmn-lfr-ic9-ic16 ['0.00', '0.09'] [0.0, 0.09] 
 Through the anatomical image (main reading) mean FC is 0.00 in HC and 0.09 in DEP (paper -0.12 and 0.07; not both within tolerance), t = -1.07, p = 0.289 with all cases and p = 0.368 after the motion rule. Directly from the functional image it is 0.24 and 0.29, p = 0.381 and 0.490. All 224 readings give this outcome. Our counterpart of IC16 is a poor match (template r 0.20, paper 0.57), so this is weak evidence about the paper's pair.
## s1-dmn-ecn-ic11-ic13 ['-0.06', '0.07'] [-0.06, 0.07] 
 Through the anatomical image (main reading) mean FC is -0.06 in HC and 0.07 in DEP (paper 0.03 and 0.23; not both within tolerance), t = -1.35, p = 0.182 with all cases and p = 0.110 after the motion rule. Directly from the functional image 
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    s=open(f).read()
    if 'protocol: pilot-20' not in s or '\nverifications:' not in s: continue
    r=yaml.safe_load(s); v=r['verifications'][0]
    bad=[x for x in v['results'] if not x['agrees']]
    print(f,{k:v[k] for k in v if k not in('results','findings')},len(v['results']),len(bad))
    if bad: print('   ',yaml.safe_dump(bad[0],width=300)); 
    print('   ok:',yaml.safe_dump(next(x for x in v['results'] if x['agrees']),width=300)); n+=1
    if n>=4: break
E
grep -n "verification\|agrees\|assumed" tools/entry.py | head -40; tail -5 attempts/bezmaternykh-2021-01.yaml; grep -n "runtime" -r tools/entry.py | head
```

```
Thu Dec 31 17:14:50 UTC 2026
attempts/abramson-2023-01.yaml {'date': '2026-12-27', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "Round 1: the executed notebook with the conclusion cells and the summary removed, the helper module, the claims file and the paper. The verifier ran helper functions on synthetic input, queried Dryad's API and read five of the authors' scripts at the cited commit. It did not download the dataset or re-run the notebook. It agreed with all 16 outcomes and found none blocked. Its points on single claims are answered under each. On the others: a table of outcomes under the 12 readings was added, with the margin by which acb is chosen (problem 1); the summary lists what the missing sessions do and do not decide (problem 2); the finding on silent runs now computes the shares with and without the invented onsets for each start of the walk back from the peak, and the fall from 66.7 to 56.2% is due to the onsets alone (problem 8); the smoothing calls of the earlier script, commit a70d30f, are printed in the notebook. It could not check the published author response and the eLife XML equations, which the claims file cites and this attempt does not use, or the look of the figures. The cell numbers in the reasons are those of the notebook handed over in this round, which had no conclusion cells, so they do not match the present notebook. The reasons for figs2-per-animal-dependence, figs3-max-firing-rate-similar and fig3c-shuffle include shortened versions of points from the report's list of problems."} 16 0
   ok: agrees: true
claim: fig1bc-session-types
outcome: partially_reproduced
reason: "All 15 deposited sessions have the expected type and 31 to 57 runs (cell 19). Three sessions have runs outside 31.5\u201353.9 cm/s (bk26-0401, bk33-0723, bk49-0210; 32 of 645 runs). The 9/9 split cannot be shown, because three BK49 sessions are not deposited."
response: N
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fixgen.py <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("n=' and '.join(f'IC{i}' for i in ic)","w=[f'IC{i}' for i in ic]; n=w[0] if len(w)==1 else ', '.join(w[:-1])+' and '+w[-1]")
r("NR(14,'region r 0.02'),NR(17,'region r 0.00')\n","NR(14,'region r 0.02')+' By the direct route its counterpart is weak (region r 0.21), and the result is the same.',NR(17,'region r 0.00')+' By the direct route its counterpart is weak (region r 0.15), and the result is the same.'\n")
r("That coefficient is not counted, for two reasons that each suffice. The paper's IC12 was not recovered (our match is a map of the cerebellum, template r 0.01). And it rests on 3 patients, where","That coefficient is not counted, because the paper's IC12 was not recovered (our match is a map of the cerebellum, template r 0.01). It would carry almost no weight in any case, as it rests on 3 patients, where")
r("have a shift of up to 2 TR, or no detrending.","have the shift of up to 2 TR with detrending, or no detrending.")
s=s.replace("no attempt","no attempt")
r("    return T\ndef dev","""    M=T
    o=O['s1-seven-pairs-five-after-motion']
    assert 'Over 224 readings: significant pairs 0 to 4, still significant 0 to 4' in o and 'both counts within tolerance 0, one 15' in o and "{'t1': (0, 1), 'epi': (0, 14)}" in o
    M['s1-seven-pairs-five-after-motion']=("In the main reading 4 of 36 pairs differ at p < 0.05 (1.8 expected by chance) and 3 still do after the motion rule, which keeps 84.0% of the data units (paper 7 of 55, then 5, with 85.8% kept). The direct route gives 3 of 45 and 2. Over 224 readings the counts run from 0 to 4 and from 0 to 4, and no reading puts either within tolerance (6.3 to 7.7 and 4.5 to 5.5). The 55 pairs of the 11 components matched to the paper's, whatever the tissue rule says of them, are a variant and not among those readings, since the criterion asks for accepted components. They give 4 and 3 by the anatomical route and 8 and 6 by the direct one, with 2.8 expected by chance. Over their 112 readings none has both counts within tolerance and 15 have one, 14 of them by the direct route.",None)
    o=O['s1-dmn-lfr-most-discriminating']; assert "Over 168 readings: {'not reproduced': 168} ; best rank of either pair 2" in o
    M['s1-dmn-lfr-most-discriminating']=("In the main reading pairs 1-9 and 9-16 rank 13 and 16 of 45 by p-value; the smallest belongs to IC5-IC20 (t = 3.42, p = 0.001). By the direct route they rank 14 and 27 of 55. In none of 168 readings does either pair come first with FC higher in DEP; the best rank is 2.",None)
    o=O['s1-no-correlation-within-groups']
    M['s1-no-correlation-within-groups']=("None of the ten tests is significant in the main reading. In DEP the coefficients are 1-9 -0.02, 9-16 0.24, 1-16 -0.12, 5-8 -0.04, 11-13 0.15 (N = 46, smallest p = 0.101) and in HC 1-9 0.36, 9-16 0.45, 1-16 0.14, 5-8 -0.22, 11-13 -0.28 (N = 18, smallest p = 0.062). By the direct route the smallest p-values are 0.067 and 0.280. "+readings(o)+" With 18 controls only a coefficient of about 0.47 or more would be significant, and that of 9-16 in HC (0.45) is close to it, so the absence is weak evidence.",None)
    o=O['s2-decrease-untreated-increase-treated']; assert "Over 56 readings, (a): {'partially reproduced': 33, 'not reproduced': 14, 'reproduced': 9} (b): {'partially reproduced': 32, 'reproduced': 12, 'not reproduced': 12}" in o
    M['s2-decrease-untreated-increase-treated']=("In the main reading 3 of 28 pairs change in the untreated group, 2 of them falling, and 1 changes in the treated group, falling, not rising; no pair changes in both (1.4 pairs expected by chance in each group). By the direct route 0 pairs change in the untreated group and 3 in the treated one, 3 of them rising. Over 56 readings, reading (a) gives 33 partially reproduced, 14 not reproduced, 9 reproduced and reading (b) 32 partially reproduced, 12 not reproduced, 12 reproduced. The counts are not far from what chance gives, so they say little about direction.",None)
    o=O['two-pairs-shared-between-studies']; assert "Over 448 readings: {'not reproduced': 448}" in o
    M['two-pairs-shared-between-studies']=("In the main reading the map correlations are 0.97, -0.09, -0.38 and 0.91 (paper 0.85, 0.41, 0.57, 0.63) and by the direct route 0.81, -0.01, -0.05 and 0.95. The DMN components (IC1 with IC10) and the executive control ones (IC13 with IC11) do correspond between the studies; the counterparts of IC16 and IC11 of study 1 do not correspond to those of IC12 and IC16. IC12 of study 2 was not recovered by either route, so pair 10-12 could not be found here. Neither pair 1-16 nor 11-13 is significant in study 1 in the main reading, and by the direct route 11-13 is but 11-16 does not change in study 2. All 448 readings give this outcome.",None)
    o=O['no-result-survives-correction']; assert "Over 224 readings: {'not reproduced': 126, 'reproduced': 98}" in o and "main reading reproduced ; direct route reproduced ; over the readings {'reproduced': 140, 'not reproduced': 84}" in o
    M['no-result-survives-correction']=("In the main reading one between-group test of study 1 passes the bound, IC5 with IC20, p = 0.00105 against 0.05/36 = 0.00139. The paper does not report this pair. No test of study 2 passes (smallest p 0.0108 untreated, 0.0342 treated, 0.0331 CBT, 0.1098 neurofeedback), nor any correlation (smallest 0.0125 in study 1 and 0.0033 in study 2, with coefficients of exactly 1 or -1 judged on the exact p, 0.333). By the direct route the smallest p of study 1 is 0.0141 (bound 0.0011) and one test in the treated group passes, p = 0.00131 against 0.00238. Over 224 readings, 126 give not reproduced, 98 give reproduced. The outcome depends on the number of pairs accepted here, which sets the bound as the criterion says. Under the paper's own bounds, 0.05/55 and 0.05/78, both routes would give reproduced, as would 140 of the 224 readings.",None)
    return T
def dev""")
open(p,'w').write(s)
E
python3 $TMPDIR/fixgen.py
cat > $TMPDIR/edit4.py <<'E'
import sys,os,re,nbformat; sys.path.insert(0,os.environ['TMPDIR']); import gen
T=gen.texts(gen.dev()); p='entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'
nb=nbformat.read(p,4); cl=None; seen=set()
CH={'s2-nfb-baseline-correlations','s2-tr-baseline-correlations'}
for c in nb.cells:
    if c.source.startswith('### '): cl=c.source.split('\n')[0][4:]
    if c.source.startswith('**Result') and cl in T:
        head='**Result: not reproduced.**' if cl in CH else c.source.split('** ')[0]+'**'
        c.source=head+' '+T[cl][0]; seen.add(cl)
    if c.source.startswith('## Summary'): S=c
assert seen==set(T),set(T)-seen
s=S.source
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('5 are reproduced, 7 partially reproduced and 35 not reproduced','5 are reproduced, 5 partially reproduced and 37 not reproduced')
for c in CH: r(f'`{c}` | partially reproduced (assumption)',f'`{c}` | not reproduced (assumption)')
r('`s2-cbt-no-change-correlations` | not reproduced |','`s2-cbt-no-change-correlations` | not reproduced (assumption) |')
r('''- An ICA depends on its input. The components are not the paper's: four of study 2 (IC3, IC12, IC14, IC17) and two of study 1 (IC11, IC16)
  have poor counterparts by the anatomical route, and the claims on them test little more than that.
''','''- An ICA depends on its input. By the anatomical route three of the paper's components of study 2 (IC12, IC14, IC17) were not recovered. No component here that
  is free to be matched resembles them, and "not reproduced" for a claim on them means that the component is missing, not that the paper's effect is refuted.
  IC3 of study 2 and IC11 and IC16 of study 1 have poor counterparts, and the claims on them are weak tests.
- A significant result on a component that was not recovered is not counted as support. This rule was added after the first verification round, with the results known.
''')
r('''- Detrending, the bound of the time shift and the normalisation route are assumptions.
''','''- Detrending, the bound of the time shift and the normalisation route are assumptions. The normalisation route alone decides three claims, `s1-dmn-ecn-ic11-ic13`,
  `s2-tr-ic5-ic13` and `s2-cbt-ic5-ic13`, which the direct route reproduces.
''')
a=s.index('**Correlations in small groups.**'); b=s.index('**The datasets.**')
s=s[:a]+'''**Correlations in small groups.** Six claims rest on groups of 3 to 6 patients. With three patients a rank correlation is 1 or -1 once in three times
by chance, and the usual p-value is then 0. Outcomes there follow the t approximation, as the criterion does. With exact p-values two of them, both claims of absence, would be reproduced
in the main reading, `s2-cbt-no-change-correlations` and `s2-dmn-ecn-unrelated-to-outcome`.

'''+s[b:]
S.source=s
nbformat.write(nb,p)
# README
p='entries/bezmaternykh-2021/README.md'; s=open(p).read()
r('5 are reproduced, 7 partially reproduced and 35 not reproduced','5 are reproduced, 5 partially reproduced and 37 not reproduced')
for c in CH: r(f'`{c}` | Partially reproduced, on an assumption',f'`{c}` | Not reproduced, on an assumption')
r('`s2-cbt-no-change-correlations` | Not reproduced |','`s2-cbt-no-change-correlations` | Not reproduced, on an assumption |')
a=s.index('here. An independent component analysis depends'); b=s.index('Checks made on the data')
s=s[:a]+'''here. An independent component analysis depends on its input. Three of the paper's 13 components of
study 2 (IC12, IC14, IC17) were not recovered, and one more of study 2 (IC3) and two of the 11 of study 1
(IC11, IC16) have only poor counterparts. "Not reproduced" for a claim on a component that was not
recovered means that the component is missing here. It is not evidence against the paper's effect, and a
significant result on such a component is not counted as support either.

Three outcomes (`s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13`, `s2-cbt-ic5-ic13`) turn on whether images are
normalised through the anatomical image, as assumed, or directly, which reproduces them. The notebook
ends with a table of what each outcome rests on.

'''+s[b:]
r('about 47 minutes','about 50 minutes')
open(p,'w').write(s)
p='entries/bezmaternykh-2021/entry.yaml'; s=open(p).read(); r('runtime_minutes: 47','runtime_minutes: 50'); open(p,'w').write(s)
E
python3 $TMPDIR/edit4.py; grep -nE "—|\brather\b" entries/bezmaternykh-2021/{README.md,rsn.py,*.ipynb} | head; python tools/entry.py check entries/bezmaternykh-2021 | tail -15; git status --short; date -u
python3 - <<'E'
import nbformat
nb=nbformat.read('entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb',4)
print(nb.cells[-1].source[-4500:])
print([ (i,c.metadata) for i,c in enumerate(nb.cells) if c.cell_type=='code' and (c.outputs or c.execution_count)][:3])
E
```

```
0 error(s)
 M entries/bezmaternykh-2021/README.md
 M entries/bezmaternykh-2021/entry.yaml
 M entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb
 M entries/bezmaternykh-2021/rsn.py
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
?? scripts
Thu Dec 31 17:15:37 UTC 2026
 | not reproduced |
| `s2-decrease-untreated-increase-treated` | partially reproduced (assumption) |
| `s2-nt-change-correlations` | not reproduced (assumption) |
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'
s=open(p).read(); a="which the direct route reproduces.\\n"
assert s.count(a)==1; s=s.replace(a,"which the direct route reproduces. By that route `s1-visual-language-ic5-ic17` would be not reproduced.\\n"); open(p,'w').write(s)
E
sed -i 's/directly, which reproduces them. The notebook$/directly, which reproduces them. The notebook/' entries/bezmaternykh-2021/README.md
date -u; python tools/entry.py all entries/bezmaternykh-2021 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/record.py <<'E'
import sys,os,re,yaml; sys.path.insert(0,os.environ['TMPDIR']); import gen
src=sys.argv[1] if len(sys.argv)>1 else 'dev'
T=gen.texts(gen.dev() if src=='dev' else gen.executed())
p='attempts/bezmaternykh-2021-01.yaml'
import subprocess
R=yaml.safe_load(subprocess.run(['git','show','HEAD:'+p],capture_output=True,text=True,check=True).stdout)
import nbformat
old={}; cl=None
for c in yaml.safe_load(subprocess.run(['git','show','HEAD:entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb'],capture_output=True,text=True,check=True).stdout)['cells']:
    s=''.join(c['source'])
    if s.startswith('### '): cl=s.split('\n')[0][4:]
    if s.startswith('**Result'): old[cl]=s.split('** ',1)[1]
REC=" Assumed, a significant result is counted as support only where both best matches correlate at 0.1 or more with the paper's template, or with the region it describes where it has none. This was added in reply to the first verification round, after the results had been seen. The notebook prints the outcome without it and with a stricter bound."
BEST="Each of the paper's components is given its best match"
EX="Assumed, p-values of the rank correlations from the t approximation (O10 a), which by the claims file fits the paper's printed stars. The outcome with exact permutation p-values (O10 b) is printed in the notebook and given in the notes."
SM="The readings of the open details differ, so the outcome rests on the assumptions below, and the authors are asked about them in the findings."
effect={f'{c}' for c in list(gen.S1)+list(gen.S2)+list(gen.CO)}
exact={'s2-cbt-baseline-correlation','s2-cbt-no-change-correlations','s2-nfb-change-correlations','s2-nfb-baseline-correlations','s2-nfb-smn-unrelated-to-outcome','s2-dmn-ecn-unrelated-to-outcome'}
for o in R['outcomes']:
    c=o['claim']
    if c in T:
        t,m=T[c]; assert o['notes'].startswith(old[c]),c
        o['notes']=t+o['notes'][len(old[c]):]
        if m and c!='s1-zsrds-dmn-lfr-combined': o['measured']=[float(x) for x in m]
    d=o.get('deviations',[])
    if c in effect:
        k=[i for i,x in enumerate(d) if x.startswith(BEST)]; assert len(k)==1,c; d.insert(k[0]+1,REC.strip())
    if c in exact: d.append(EX)
    if c in('s2-nfb-baseline-correlations','s2-tr-baseline-correlations'):
        o['outcome']='not_reproduced'
        o['notes']+=" The outcome was partially reproduced before the first verification round."
    if c=='s2-cbt-no-change-correlations':
        o['notes']+=' '+SM
        q=list(o.items()); o.clear()
        for k,v in q:
            if k=='notes': o['assumed']=True
            o[k]=v
F=R['findings']
for f in F:
    if f['statement'].startswith('Question for the authors. What was the largest time shift'):
        f['statement']=f['statement'].replace('1 and 2 TR were run as well.','1 and 2 TR were run as well, with and without detrending.')
F.append(dict(kind='methods_unavailable',about='paper',statement="Question for the authors. Were the p-values of the rank correlations in the groups of 3 to 6 patients those of the t approximation or exact ones, and which patients entered each? The paper names SPSS 21 and Spearman's test only (Methods 2.3). The t approximation was assumed. With exact p-values two claims of absence change outcome in the main reading, that no change in connectivity follows the scores in the CBT group and that the pair of the default mode and executive control networks (11-16) is unrelated to outcome."))
F.append(dict(kind='methods_unavailable',about='paper',statement="Question for the authors. Can the group maps of the 20 and 17 components be shared? Three components of study 2 that the paper's results rest on, IC12, IC14 and IC17, were not recovered here (best matches correlate at 0.02 or less with the template or the described region). IC14 and IC17 have no match in the paper's Table 5 either and are known only by a few words of the Discussion, so it cannot be told whether the decompositions differ or the description is too short to find them."))
# verification round 1
V={}
for l in open('transcripts/bezmaternykh-2021/verifier-1-report.md'):
    m=re.match(r'\| ([a-z0-9-]+) \| (reproduced|partially_reproduced|not_reproduced) \| (.*) \|$',l.rstrip())
    if m: V[m[1]]=(m[2],m[3])
assert set(V)=={o['claim'] for o in R['outcomes']},(set(V)^{o['claim'] for o in R['outcomes']})
P={1:"Problem 1: several \"matched\" components are not the paper's; for pairs using these, \"not reproduced\" means the component was not recovered, and it is not evidence against the effect.",
 2:"Problem 2: the normalisation reading (O2) decides three claims, and these outcomes must be stated as resting on an assumption.",
 3:"Problem 3: with n = 3, r = +/-1 returns p = 0, although the smallest possible exact p is 0.333.",
 4:"Problem 4: the exact-p reading (O10 b) is printed but not carried into outcomes. Under it, s2-cbt-no-change-correlations would be reproduced on the main route.",
 5:"Problem 5: dropping the duplicate score rows removes the significance of TR 10-12 ZSRDS and NFB 13-14 BDI.",
 6:"Problem 6: the correction bound depends on the accepted count, and the main outcome flips at 55 pairs."}
miss="No change of outcome. The conclusion now says that the component was not recovered and that the outcome is not evidence against the paper's effect. The full table of components against templates and maps of every component were added, and no free component resembles the missing one."
weak="No change of outcome. The conclusion says that the match is poor and the evidence weak, and maps and template correlations of every component were added."
route="No change of outcome. The conclusion now says that the outcome rests on the assumed normalisation route, which matches are the better ones, and which readings reproduce the claim."
more="No change of outcome. The counts over readings now include shifts of 1 and 2 TR without detrending."
RESP={'s1-components':"No change.",'s1-seven-pairs-five-after-motion':more+" The conclusion says that the matched set is a variant outside those counts, as problem 9 notes, and gives its counts over the readings (none meets both).",
's1-dmn-lfr-ic1-ic9':more+" The readings that give partially reproduced are named.",'s1-within-dmn-ic1-ic16':weak,'s1-dmn-lfr-ic9-ic16':weak,'s1-dmn-ecn-ic11-ic13':route,
's1-visual-audial-ic5-ic8':more,'s1-rfr-cerebellum-ic2-ic20':more,'s1-dmn-language-ic11-ic17':more+" The readings that give partially reproduced or better are named.",
's1-visual-language-ic5-ic17':more+" The readings that give partially reproduced are named, and the direct route is listed in the summary as giving not reproduced.",
's1-dmn-lfr-most-discriminating':more,'s1-zsrds-dmn-lfr-combined':"No change of outcome. The conclusion now says that support is weak because of the match of IC16, and that the outcome would be not reproduced if only matches of fair quality counted.",
's1-no-correlation-within-groups':more+" With them 50 of 112 readings disagree.",'s2-components':"No change of outcome. The full table of components against templates was added.",
's2-nt-ic7-ic11':"No change of outcome. The conclusion says that both matches are usable, so that this is a test of the paper's pair.",
's2-tr-ic1-ic3':"No change of outcome. With the added readings 32 of 56 agree, all of them with detrending, and the weak match of IC3 is stated.",
's2-tr-ic5-ic13':route,'s2-cbt-ic5-ic13':route,'s2-tr-ic11-ic16':more,'s2-cbt-ic5-ic11':more,'s2-nfb-ic11-ic16':more,
's2-cbt-ic1-ic3':"No change of outcome. The weak match of IC3 is stated.",'s2-nfb-ic1-ic3':"No change of outcome. The weak match of IC3 is stated.",
's2-decrease-untreated-increase-treated':more,'s2-nt-change-correlations':more,
's2-nt-baseline-correlations':"No change of outcome. The conclusion says that three of the five coefficients rest on components that were not recovered.",
's2-cbt-baseline-correlation':"No change of outcome. The conclusion says that IC17 was not recovered, names the readings that reproduce the claim, and says that none does with exact p-values.",
's2-cbt-no-change-correlations':"No change of outcome. The exact-p reading is now carried through every reading. The outcome is marked as resting on the t approximation, and the notes say that exact p-values would give reproduced in the main reading.",
's2-nfb-change-correlations':"No change of outcome. Outcomes with exact p-values were added, and the conclusion says that the two MADRS coefficients rest on a component that was not recovered.",
's2-nfb-baseline-correlations':"Changed from partially reproduced to not reproduced. The one coefficient that met the criterion lies on IC12, which was not recovered, and it rests on 3 patients. A stated rule, applied to every claim of an effect, now counts a significant result only where both components were recovered (match of 0.1 or more). The notebook prints the outcome without the rule and with exact p-values, which also give not reproduced.",
's2-tr-baseline-correlations':"Changed from partially reproduced to not reproduced. The one coefficient that met the criterion lies on IC12, which was not recovered, so by the same rule it is not counted as support. The dependence on the scores of sub-28 is stated.",
's2-nfb-smn-unrelated-to-outcome':"No change of outcome. The conclusion now says that confidence is low, that IC14 was not recovered, and what exact p-values and leaving out sub-28 give.",
's2-tr-change-correlations':"No change of outcome. The conclusion says that 10-12 rests on a component that was not recovered.",
's2-dmn-ecn-unrelated-to-outcome':"No change of outcome, since a claim of absence is judged on the paper's test as written. The conclusion now calls it the literal result and no evidence of a relation, and gives the outcome with exact p-values (reproduced in the main reading, not by the direct route).",
's2-untreated-mostly-improve':"No change.",'s2-symptoms-improve-both-conditions':"No change.",
'two-pairs-shared-between-studies':"No change of outcome. The added readings bring the count to 448, and the conclusion says that IC12 was not recovered by either route.",
'no-result-survives-correction':"No change of outcome. The conclusion now says that the pair is not one the paper reports and that both routes would give reproduced under the paper's own bounds, with the count over all readings."}
EXTRA={'s1-dmn-ecn-ic11-ic13':[2],'s2-tr-ic5-ic13':[2],'s2-cbt-ic5-ic13':[2],'s2-cbt-no-change-correlations':[4],'s2-nfb-baseline-correlations':[3],'s2-tr-baseline-correlations':[5],'s2-nfb-smn-unrelated-to-outcome':[5],'s2-dmn-ecn-unrelated-to-outcome':[3],'no-result-survives-correction':[6]}
before={o['claim']:o['outcome'] for o in yaml.safe_load(subprocess.run(['git','show','HEAD:'+p],capture_output=True,text=True).stdout)['outcomes']}
res=[]
for o in R['outcomes']:
    c=o['claim']; v,why=V[c]
    res.append(dict(claim=c,agrees=v==before[c],outcome=v,reason=' '.join([why]+[P[i] for i in EXTRA.get(c,[])]),response=RESP.get(c,miss)))
print('no agreement:',[r['claim'] for r in res if not r['agrees']]); print('generic missing-component reply:',[r['claim'] for r in res if r['response']==miss])
R['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file. The verifier tested helper functions on synthetic input and queried both snapshots through OpenNeuro's API. It downloaded no images, did not re-run the notebook and had no attempt record. Its report is transcripts/bezmaternykh-2021/verifier-1-report.md. The numbers in the reasons are those of that notebook. Points answered here and not under a claim: detrending chosen late (problem 7) was already disclosed; the 1 and 2 TR shifts without detrending (problem 8) were added to every claim; the matching by region where the Stanford maps are unavailable (problem 10) and the re-implementation (problem 11) stay as declared; \"same MD5\" (problem 12) stands, since the file id OpenNeuro gives is a key that holds the file's size and MD5, and one is now printed. Of the outputs it asked for, the notebook now shows the template correlation of every run before and after registration with images of the weakest fits, all components on both routes with the full table against the templates, and outcome counts by shift, detrending and matching rule. A side-by-side run with GIFT and the FNC toolbox was not made, because both need MATLAB and the FNC toolbox is no longer served.",
 results=res)]
class D(yaml.SafeDumper): pass
D.ignore_aliases=lambda *a:True
D.increase_indent=lambda self,flow=False,indentless=False: yaml.SafeDumper.increase_indent(self,flow,True)
open(p,'w').write(yaml.dump(R,Dumper=D,sort_keys=False,width=105,allow_unicode=True))
E
python3 $TMPDIR/record.py dev; git diff --stat; grep -nE "—|\brather\b" attempts/bezmaternykh-2021-01.yaml | head; git diff attempts/bezmaternykh-2021-01.yaml | head -60; python3 -c "
import yaml;from collections import Counter
r=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml'));print(Counter(o['outcome'] for o in r['outcomes']),sum(bool(o.get('assumed')) for o in r['outcomes']))"
```

```
Thu Dec 31 17:15:45 UTC 2026
Installed kernelspec registry-bezmaternykh-2021 in executed/bezmaternykh-2021/.venv/share/jupyter/kernels/registry-bezmaternykh-2021
0 error(s)
pass  reproduce_bezmaternykh_2021.ipynb  (3043 s)
Thu Dec 31 18:06:41 UTC 2026
```

```
Exit code 1
no agreement: ['s2-nfb-baseline-correlations', 's2-tr-baseline-correlations']
generic missing-component reply: ['s2-nt-ic3-ic17', 's2-nt-ic7-ic17', 's2-nt-ic10-ic12', 's2-nt-ic10-ic14', 's2-tr-ic14-ic16', 's2-tr-ic15-ic17', 's2-cbt-ic14-ic16', 's2-cbt-ic15-ic17', 's2-nfb-ic13-ic14']
 attempts/bezmaternykh-2021-01.yaml                 | 3781 +++++++++++---------
 entries/bezmaternykh-2021/README.md                |   22 +-
 entries/bezmaternykh-2021/entry.yaml               |    2 +-
 .../reproduce_bezmaternykh_2021.ipynb              |  353 +-
 entries/bezmaternykh-2021/rsn.py                   |  163 +-
 5 files changed, 2570 insertions(+), 1751 deletions(-)
diff --git a/attempts/bezmaternykh-2021-01.yaml b/attempts/bezmaternykh-2021-01.yaml
index ea5ed817..fd3c2ce8 100644
--- a/attempts/bezmaternykh-2021-01.yaml
+++ b/attempts/bezmaternykh-2021-01.yaml
@@ -1,1624 +1,2177 @@
 schema_version: 3
 id: bezmaternykh-2021-01
 datasets:
-- archive: openneuro
-  id: ds002748
-  version: 1.0.5
[... 78 more lines not kept]
```

**Agent**

The clean run passed in 51 minutes. The record's YAML formatting is broken by my dumper override, so I'm fixing that and checking every conclusion against the executed numbers.

**Agent calls Bash**

```bash
sed -i '/D.increase_indent=/d' $TMPDIR/record.py; python3 $TMPDIR/record.py executed
python3 - <<'E'
import sys,os,re,yaml,nbformat; sys.path.insert(0,os.environ['TMPDIR']); import gen
from collections import Counter
O=gen.executed(); T=gen.texts(O); D=gen.dev()
nb=nbformat.read('executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb',4)
R=yaml.safe_load(open('attempts/bezmaternykh-2021-01.yaml')); rec={o['claim']:o for o in R['outcomes']}
print(Counter(o['outcome'] for o in R['outcomes']),sum(bool(o.get('assumed')) for o in R['outcomes']))
cl=None
for c in nb.cells:
    if c.source.startswith('### '): cl=c.source.split('\n')[0][4:]
    if c.source.startswith('**Result'):
        head,t=c.source.split('** ',1)
        if cl in T and t!=T[cl][0]:
            a,b=t.split(),T[cl][0].split(); print('DIFF',cl,[(x,y) for x,y in zip(a,b) if x!=y])
        assert rec[cl]['notes'].startswith(t),cl
        assert head[10:].strip(' .').replace(' ','_')==rec[cl]['outcome'],(head,cl)
        # printed outcome in cell
        m=re.findall(r'(?:Outcome under the main reading(?: \(anatomical route\))?|^Outcome): (.*)',O[cl],re.M)
        assert m and m[0].replace(' ','_')==rec[cl]['outcome'],(cl,m)
S=nb.cells[-1].source; rd=open('entries/bezmaternykh-2021/README.md').read()
for c,o in rec.items():
    w=o['outcome'].replace('_',' '); assert f"| `{c}` | {w}{' (assumption)' if o.get('assumed') else ''} |" in S,c
    assert f"| `{c}` | {w.capitalize()}{', on an assumption' if o.get('assumed') else ''} |" in rd,c
norm=lambda s:[re.sub(r'\s+',' ',l).strip() for l in s.split('\n') if l.strip() and '===' not in l and 'min since' not in l]
for c in O:
    d=set(norm(O[c]))^set(norm(D.get(c,'').split('\n',1)[-1])); 
    if d: print('dev vs final',c,len(d),list(d)[:2])
err=[o for c in nb.cells for o in c.get('outputs',[]) if o.output_type=='error' or o.get('name')=='stderr']; print('errors',len(err))
for c in nb.cells:
    if 'log = pd.DataFrame' in c.source: print(''.join(o.get('text','') for o in c.outputs)[-1100:])
E
python tools/entry.py check entries/bezmaternykh-2021 | tail; grep -nE "—|\brather\b" attempts/bezmaternykh-2021-01.yaml; date -u
sed -n '/^verifications/,/^  - claim: s1-dmn-lfr-ic1/p' attempts/bezmaternykh-2021-01.yaml; grep -n "claim: s2-tr-baseline-correlations" -A45 attempts/bezmaternykh-2021-01.yaml | head -60; tail -c 1500 attempts/bezmaternykh-2021-01.yaml; git status --short; ls -la scripts .idea 2>&1 | head
```

```
no agreement: ['s2-nfb-baseline-correlations', 's2-tr-baseline-correlations']
generic missing-component reply: ['s2-nt-ic3-ic17', 's2-nt-ic7-ic17', 's2-nt-ic10-ic12', 's2-nt-ic10-ic14', 's2-tr-ic14-ic16', 's2-tr-ic15-ic17', 's2-cbt-ic14-ic16', 's2-cbt-ic15-ic17', 's2-nfb-ic13-ic14']
Counter({'not_reproduced': 37, 'reproduced': 5, 'partially_reproduced': 5}) 24
errors 0
  no             yes
    TR, change correlations     no     no        no                no        no                no                        
  TR, baseline correlations     no     no    partly                no        no                no                        
TR and NFB, 11-16 unrelated     no     no                                                             yes              no
direct differs from main: {'study 1, 11-13': 'no to yes', 'study 1, 5-17': 'partly to no', 'TR 5-13': 'no to yes', 'CBT 5-13': 'no to yes', 'NFB, baseline correlations': 'no to partly'}
any match differs from main: {'NFB, baseline correlations': 'no to partly', 'TR, baseline correlations': 'no to partly'}
fair only differs from main: {'study 1, ZSRDS correlations': 'partly to no', 'TR 1-3': 'yes to no', 'CBT 1-3': 'partly to no'}
exact p differs from main: {'CBT, no change correlations': 'no to yes', 'TR and NFB, 11-16 unrelated': 'no to yes'}
any match, direct differs from direct: {}
exact p, direct differs from direct: {'NFB, baseline correlations': 'partly to no', 'NFB, 13-14 unrelated': 'no to yes'}

0 error(s)
Thu Dec 31 18:07:07 UTC 2026
verifications:
- date: '2026-12-31'
  kind: agent
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/record.py'; s=open(p).read()
a="    if c=='s2-cbt-no-change-correlations':\n"; assert s.count(a)==1
s=s.replace(a,"""    if c in('s2-tr-baseline-correlations','s2-nfb-change-correlations','s2-nt-ic10-ic12'):
        assert SM in o['notes']; o['notes']=o['notes'].replace(SM,"Without the rule on recovered components some readings would give partially reproduced, so the outcome rests on the assumptions below, and the authors are asked about them in the findings.")
"""+a); open(p,'w').write(s)
E
python3 $TMPDIR/record.py executed >/dev/null; python tools/entry.py check entries/bezmaternykh-2021 | tail -3
python tools/entry.py run entries/bezmaternykh-2021 2>&1 | tail -3
python3 - <<'E'
import nbformat,base64,os
nb=nbformat.read('executed/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb',4)
im=[o.data['image/png'] for c in nb.cells if 'def every_map' in c.source for o in c.outputs if 'image/png' in o.get('data',{})]
print(len(im)); open(os.environ['TMPDIR']+'/m.png','wb').write(base64.b64decode(im[5]))
E
ls questions/bezmaternykh-2021.yaml 2>&1; git diff --stat
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m.png"
}
```

```
0 error(s)
pass  reproduce_bezmaternykh_2021.ipynb  (3043 s, reused)
reused the executed copies of 2026-12-31 18:06 UTC: nothing the run reads has changed since (hash 2fddb1f2db28). Nothing was executed and no environment was built; --fresh runs it again.
8
ls: cannot access 'questions/bezmaternykh-2021.yaml': No such file or directory
 attempts/bezmaternykh-2021-01.yaml                 | 2516 ++++++++++++--------
 entries/bezmaternykh-2021/README.md                |   22 +-
 entries/bezmaternykh-2021/entry.yaml               |    2 +-
 .../reproduce_bezmaternykh_2021.ipynb              |  353 ++-
 entries/bezmaternykh-2021/rsn.py                   |  163 +-
 5 files changed, 1906 insertions(+), 1150 deletions(-)
```

Result: no output.

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
1. **Primary Request and Intent**

I am the *author* of reproduction attempt `bezmaternykh-2021-01` (entry `entries/bezmaternykh-2021`), doing the **round-1 revision** (`author-revise-1`) after `transcripts/bezmaternykh-2021/verifier-1-report.md`, following `docs/protocol.md` step 6. The task was to:
- fix each point in the report or say why not, add any output it asked for, and for disagreements either change the outcome with a reason or record the disagreement
- re-run with `python tools/entry.py all entries/bezmaternykh-2021` and make every conclusion match the new numbers
- record the round under `verifications` in the attempt record (per claim: `agrees`, `outcome`, `reason` in the verifier's words, `response`)
- keep findings in order, with new ones at the end
- end with a **short report as the final message**: what changed in the outcomes, what was added or corrected, and anything not done and why.

2. **Key Technical Concepts**

- OpenNeuro ds002748 1.0.5 and ds003007 1.0.1; resting-state fMRI, group ICA (GIFT re-implemented), ANTs normalisation (anatomical route = main, direct route = other reading), lagged FC, Spearman correlations, exact permutation p (O10 b).
- New `RECOVERED = 0.1` rule: a significant result counts as support only if both matched components correlate at 0.1 or more with the paper's template (or the described region). It is not applied to claims of absence. It was added after results had been seen, which is disclosed.

3. **Files and Code Sections** (all modified by me in this run; uncommitted)

- `entries/bezmaternykh-2021/rsn.py`: faster `_entropy_rate` (scipy.fft); registration QC before/after plus image slices; `LAGS` gains "1 TR, not detrended" and "2 TR, not detrended"; `RECOVERED`, `quality`/`recovered` in `match`, `grade()`, `conclude()`, `_routes()`, `LOG`, `template_table()`, `region_r()`, `_regions()`; breakdown of minority outcomes by lag, matching rule etc. in `tally`; exact p on both scales.
- `entries/bezmaternykh-2021/reproduce_bezmaternykh_2021.ipynb`: registration table and figure; full component-by-template tables; maps of all components on both routes; matched-set counts; sub-45 exclusion variant; exact-p outcomes; outcome under the paper's own correction bounds; new section "What the outcomes rest on"; header assumptions 5 to 7; all conclusions and the summary rewritten; `rsn` imported first so linear algebra uses one thread.
- `entries/bezmaternykh-2021/README.md` and `entry.yaml` (runtime 50 min).
- `attempts/bezmaternykh-2021-01.yaml`: regenerated from the HEAD version plus changes by `$TMPDIR/record.py executed`; outcomes, notes, deviations, two new findings at the end (19: p-values in small groups; 20: request for group maps), a small addition to finding 11, and `verifications` round 1.
- Scratch only, in `/tmp/claude-1001` ($TMPDIR): `gen.py`, `record.py`, `edit*.py`, `dev/`, `out/`, and a 4.2 GB `cache/`. Not part of the repo.
- `executed/bezmaternykh-2021/` holds the new executed copy (git-ignored). The verifier handover package was not rebuilt in this run.
- Not touched: the claims file. No `questions/bezmaternykh-2021.yaml` was created, because the verifier found no misreading that changes an outcome.

4. **Errors and fixes**

- `record.py` first wrote invalid YAML (bad `increase_indent` override). I removed the override and regenerated; the file now parses.
- The dev runner failed on cells 20 to 23 (state not loaded). I fixed the runner's condition and re-ran them.
- Small numeric drift from the first executed run (4th decimal, component order) was put down to BLAS threading, not tested; importing `rsn` first was the change made, and dev and final outputs then matched exactly.
- Mid-run system messages said a command was slow and asked for slow commands to finish sooner, split into parallel independent parts, without dropping checks or overloading the machine, and to look before deleting things I did not create. I cached the preprocessing and ran cell groups in parallel.

5. **Problem Solving: outcomes and replies**

Final counts: **5 reproduced, 5 partially reproduced, 37 not reproduced, 0 blocked; 24 marked `assumed`**.
- Changed: `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations`, partially reproduced to not reproduced. The verifier disagreed with these two only; the hit in each lies on IC12, which was not recovered (cerebellar map, template r 0.01). The NFB one also rests on 3 patients.
- `s2-cbt-no-change-correlations`: outcome unchanged, now `assumed: true` (exact p would give reproduced in the main reading).
- Three claims stated as resting on the normalisation route: `s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13`, `s2-cbt-ic5-ic13` (the direct route reproduces them).
- `s2-dmn-ecn-unrelated-to-outcome` kept not reproduced as the literal test result; exact p gives reproduced in the main reading.
- `no-result-survives-correction` kept; under the paper's own bounds both routes would give reproduced (140 of 224 readings).
- With a stricter "fair matches only" rule, TR 1-3, CBT 1-3 and the ZSRDS claim would become not reproduced (printed in the notebook).
- Not done: side-by-side run with GIFT and the FNC toolbox (need MATLAB; the toolbox is no longer served). "Same MD5" kept, since the OpenNeuro file id contains the MD5; one is now printed.

**Checks run and results**
- Old against new `session()` on sub-45 and sub-10: same component estimates, QC values and data summaries (pass).
- `python tools/entry.py all entries/bezmaternykh-2021`: 0 errors, notebook passed in 3043 s (finished 18:06 UTC). The entry files were not edited after that.
- Consistency script on the executed notebook: every generated conclusion equals the notebook text; record notes and outcomes match the notebook and the outcomes printed by the claim cells; the summary table and README table match the record; no error or stderr outputs; dev and final claim outputs identical (pass).
- `python tools/entry.py check entries/bezmaternykh-2021` after the final record: 0 errors (18:07 UTC).
- Search for em dashes and the word "rather" in the record, README, rsn.py and notebook: none found.

6. **All user messages**

- One task message (the only one from the user). Its content is in section 1, plus these constraints, verbatim where they bind:
  - "do not change a claim's statement, expected values or criterion."
  - "Do not commit or push: the workflow commits your changes."
  - "Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": "."
  - "Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings."
  - "quote or closely paraphrase the report, do not add to it"
  - "Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost."
  - "Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why."
  - Time: the run started at 15:54 UTC and is stopped at 20:54 UTC; "At 20:09 UTC stop analysing and finish".
  - Round 2 rules (no outcome may change, `proposed`, review of `critical` findings) apply to round 2, not this round.
- System-level constraints still in force: stay inside the sandbox and the supplied access; no user or project personal details to outside services; the untracked dotfiles and `scripts` in `git status` (`.bashrc`, `.mcp.json`, `.idea`, etc.) are sandbox placeholders, not to be staged, deleted or moved.

7. **Pending Tasks**

- Only the final short report to the user. No analysis, re-run or record work is outstanding.

8. **Current Work**

The record had just been regenerated from the executed notebook, and all consistency checks and the entry check passed at 18:07 UTC. `git status` shows only the five intended modified files plus the sandbox placeholders.

9. **Optional Next Step**

Write the final message, per "Your final message is a short report: what changed in the outcomes, what you added or corrected, and anything you did not do and why", using sections 3 and 5.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/29df71a3-322e-4dfb-9829-1ddf4d45e37e.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

The round-1 revision of `bezmaternykh-2021-01` is finished. Two outcomes changed, and the attempt now stands at 5 reproduced, 5 partially reproduced, 37 not reproduced and 0 blocked, with 24 marked `assumed`. The full run passed with 0 errors (3043 s). I edited some record notes after that run, and the entry check still gives 0 errors.

## Outcomes
- **Changed to not reproduced:** `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations` were partially reproduced. These were the only two outcomes the verifier disagreed with. The one supporting correlation in each involves IC12, which was not recovered (r = 0.01 with its template). The NFB one also rests on only 3 patients.
- **New rule behind this:** a significant result now counts as support only if both matched components correlate at 0.1 or more with the paper's template or described region. I added this rule after seeing results, and the entry says so.
- **Same outcome, now `assumed`:** `s2-cbt-no-change-correlations`, because exact p-values would make it reproduced in the main reading.
- **Kept, with the dependence stated:**
  - `s1-dmn-ecn-ic11-ic13`, `s2-tr-ic5-ic13` and `s2-cbt-ic5-ic13` would be reproduced with direct normalisation.
  - `s2-dmn-ecn-unrelated-to-outcome` would be reproduced with exact p-values in the main reading.
  - `no-result-survives-correction` would be reproduced under the paper's own correction bounds.

## Added or corrected
- **Checks on the data:** registration quality before and after, with figures, and a variant without sub-45.
- **Component matching:** full component-by-template tables, and maps of every component on both normalisation routes.
- **Sensitivity of outcomes:** lags without detrending, exact p-values, and a section on what the outcomes rest on. A stricter "fair matches only" rule would turn TR 1-3, CBT 1-3 and the ZSRDS claim into not reproduced.
- **Text:** the notebook conclusions, summary and README match the new numbers.
- **Record:** round 1 is under `verifications`. Findings keep their order, with a small addition to finding 11 and two new ones at the end: 19 (p-values in small groups) and 20 (a request for the group maps).

## Not done
- **Side-by-side run with GIFT and the FNC toolbox:** both need MATLAB, and the FNC toolbox is no longer available for download. Differences from the original software remain untested.
- **"Same MD5" wording:** I kept it, because the OpenNeuro file id contains the MD5. The notebook now prints one as evidence.
- **Small numeric drift from the first run (4th decimal, component order):** I think this comes from multithreaded linear algebra, but did not test that. The notebook now uses one thread, and two later runs gave identical claim results.
- **Questions file:** I did not create one, because the verifier found no misreading that changes an outcome.
- **Verifier handover package:** I did not rebuild it.

The claims file is untouched, and nothing is committed or pushed.

## End of run

54 turns, 111 minutes, $5.30 at API prices, result: success.
