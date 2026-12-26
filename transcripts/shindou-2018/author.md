# shindou-2018 · author · run 51907678615

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper docs entries claims attempts tools; cat docs/protocol.md
```

```
<persisted-output>
Output too large (80.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ab1c044-7827-468e-89e2-bdf299f15bd7/tool-results/b6ztld2js.txt

Preview (first 2KB):
Sat Dec 26 06:30:00 UTC 2026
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

**Agent calls Bash**

```bash
cat README.md docs/design.md docs/archives/figshare.md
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
[... 466 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/shindou-2018.yaml; wc paper/*
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "claims/shindou-2018.yaml",
 "allow_large": true
}
```

```
1	# Claims for Shindou, Shindou, Watanabe & Wickens, "A silent eligibility trace enables
2	# dopamine-dependent synaptic plasticity for reinforcement learning in the mouse striatum",
3	# Eur J Neurosci, doi:10.1111/ejn.13921.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-26, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text of the published article (PMC6585681, Europe PMC JATS,
8	# flattened), with Materials and methods, Results and all figure legends, and the one
9	# supplement supplied, EJN-49-726-s001.pdf. That supplement is the peer review history
10	# (decision letter, reviews, authors' response); it holds no extra methods or results beyond
11	# what the article prints. The article lists two supporting files and only this one was
12	# supplied. No PDF of the article was supplied, so the figures themselves were not seen; no
13	# claim rests on a value read off a plot. The paper links no analysis code. It says only
14	# "Data files were uploaded with manuscript". The dataset's data were not looked at; its title,
15	# its description and the file names quoted in papers/match/figshare-6121766.yaml were seen.
16	#
17	# Data the paper used. Male drd1a-EGFP and drd2-EGFP mice, 2 to 4 months; oblique striatal
18	# slices; 132 whole-cell recorded neurons, each in its own slice, from 71 mice, identified as
19	# D1 or D2 medium spiny neurons (MSNs) by EGFP; voltammetry in 29 slices from 7 mice.
20	#   Plasticity (Figures 1, 3, 4): EPSPs of about 3 mV evoked from the corpus callosum in current
[... 782 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; ls tools entries/fouke-2025; cat questions/README* | head -40; curl -s https://api.figshare.com/v2/articles/6121766/versions/1 | python3 -m json.tool; curl -s https://api.figshare.com/v2/articles/6121766/versions
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
t=open('paper/10.1111-ejn.13921.txt').read()
i=t.find('Materials and methods'); print(len(t))
print(t[8000:50000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/fouke-2025; cat entry.yaml requirements.in README.md; cat ../../attempts/fouke-2025-01.yaml; cat ../../papers/datasets/shindou-2018.yaml ../../papers/match/figshare-6121766.yaml; ls ../../papers/author-notes | grep shin
```

```
<persisted-output>
Output too large (40.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ab1c044-7827-468e-89e2-bdf299f15bd7/tool-results/b3rg2wxfy.txt

Preview (first 2KB):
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
- omr.py
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "openpyxl|fsspec|pandas|scipy|statsm|aiohttp|nbformat"; which uv; mkdir -p $TMPDIR/v; cd $TMPDIR/v && uv venv -q e && . e/bin/activate && uv pip install -q openpyxl fsspec aiohttp requests pandas scipy statsmodels matplotlib numpy nbformat && cat > dump.py <<'E'
import fsspec,io,openpyxl,hashlib
F={11034563:'f12',11034566:'f3',11034572:'f4',11034575:'f5'}
for i,n in F.items():
    b=fsspec.open(f'https://ndownloader.figshare.com/files/{i}',block_size=2**20).open().read()
    print(n,len(b),hashlib.md5(b).hexdigest())
    w=openpyxl.load_workbook(io.BytesIO(b),data_only=True)
    for s in w: print('  ',repr(s.title),s.sheet_state,s.dimensions, len(s._charts))
E
python dump.py
```

```
nbformat                  5.11.1
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/tmp/claude-1001/v/e/lib/python3.13/site-packages/openpyxl/worksheet/_reader.py:329: UserWarning: Unknown extension is not supported and will be removed
  warn(msg)
f12 594307 9bee8157cad1dc6c2b36de8911520365
   'D1 pre-post n=10' visible A1:AC76 0
   'D2 pre-post n=6' visible A1:BK118 0
   'D1 post-pre n=8' visible A1:M61 0
   'D2 post-pre n=6' visible A1:J31 0
   'Fig 1e ANOVA' visible A1:L102 0
f3 99228 055b28a6e26f6e3be2ec61a52be0e997
   'pre-post nimo D1 n=8' visible A1:L34 0
   'pre-post APV D1 n=8' visible A1:L36 0
   'pre-post SKF81297 D1 n=7' visible A1:K88 0
   'pre-post nimo SKF D1' visible A1:J37 0
   'SKF nimo APV' visible A1:O65 0
   'SKF nimo NAS' visible A1:J59 0
   'FIg 3D summary' visible A1:AA92 0
   'Fig 3E nonlinearity' visible A1:K66 0
f4 74432 2792f4c7d4c4be1cfee81cc1f4ee4054
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ab1c044-7827-468e-89e2-bdf299f15bd7/tool-results/b88iuijnz.txt"
}
```

```
1	87424
2	y is established by a conjunction of presynaptic and postsynaptic activity, like that used in spike‐timing‐dependent plasticity studies. However, as noted above, a number of different findings have been reported concerning the effects of pre–post stimulation protocols in the corticostriatal pathway, including both t‐LTD and t‐LTP. Therefore, it is necessary to establish, as a baseline, reliable and reproducible effects of a standard induction protocol, to which phasic release of dopamine can be added. The conditions for induction of t‐LTD provide a suitable starting point, based on the possibility that t‐LTD might be converted to t‐LTP by application of dopamine. Here, we report on an experimental test of the synaptic eligibility trace hypothesis based on measuring the effect of phasic dopamine release at different times relative to a conjunction of presynaptic and postsynaptic activity in the striatum. We first established that pre–post timing in the absence of dopamine caused t‐LTD in D1 neurons and that this was associated with supralinear increases in dendritic spine [Ca 2+ ] i measured by two‐photon microscopy. We then showed that entry of Ca 2+ via L‐type calcium channels was necessary for t‐LTD, which could be converted to t‐LTP by bath exposure to D1 agonists. We also found evidence for involvement of Ca 2+ ‐permeable AMPA receptors in t‐LTP. To precisely measure timing requirements, we used photolytic release of dopamine from caged dopamine (Lee et al ., 1996 ), in an explicit test of the silent synaptic eligibility trace hypothesis. We found that phasic dopamine release caused potentiation selectively at synapses that were active some seconds before dopamine release.
3	
4	## Materials and methods
5	
6	Animals were handled in accordance with protocols approved by the Okinawa Institute of Science and Technology Animal Care and Use Committee ACUC# 2013‐067‐00.
7	
8	Experiments were performed on male (age: 2–4 month) drd1a‐ and drd2‐EGFP transgenic m
[... 97 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ab1c044-7827-468e-89e2-bdf299f15bd7/tool-results/b3rg2wxfy.txt"
}
```

```
1	schema_version: 1
2	name: fouke-2025
3	type: reproduction
4	title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
5	description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
6	  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
7	  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
8	  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
9	  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
10	license: Apache-2.0
11	notebooks:
12	- path: reproduce_fouke_2025.ipynb
13	  title: Reproducing Fouke et al. (2025) from dandiset 001453
14	  runtime_minutes: 6
15	helpers:
16	- omr.py
17	related:
18	- id: dandi:001453/0.250518.1950
19	  relation: uses_data
20	- id: doi:10.1016/j.cub.2025.04.027
[... 731 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/v && . e/bin/activate && cat > cells.py <<'E'
import fsspec,io,openpyxl,sys,warnings
warnings.simplefilter('ignore')
i=int(sys.argv[1]); names=sys.argv[2:]
b=fsspec.open(f'https://ndownloader.figshare.com/files/{i}',block_size=2**20).open().read()
w=openpyxl.load_workbook(io.BytesIO(b),data_only=True)
f=openpyxl.load_workbook(io.BytesIO(b))
for s in w:
    if names and s.title not in names: continue
    print('=====',s.title)
    for r in s.iter_rows():
        out=[]
        for c in r:
            if c.value is None: continue
            v=c.value
            if isinstance(v,float): v=f'{v:.5g}'
            fv=f[s.title][c.coordinate].value
            out.append(f'{c.coordinate}={v}'+(f' {{{fv}}}' if isinstance(fv,str) and fv.startswith('=') else '')+(f' #{c.comment.text}' if c.comment else ''))
        if out: print(' | '.join(out))
E
python cells.py 11034563 > f12.txt; python cells.py 11034566 >f3.txt; python cells.py 11034572 >f4.txt; python cells.py 11034575 >f5.txt; wc *.txt; cat f12.txt | head -c 28000
```

```
323  3858 28591 f12.txt
  385  3559 24582 f3.txt
  389  4581 31269 f4.txt
   52  1106  7340 f5.txt
 1149 13104 91782 total
===== D1 pre-post n=10
D1=104.72 | E1=102.89 | F1=114.53 | G1=84.449 | H1=98.134
D2=126.24 | E2=96.252 | F2=118.34 | G2=95.82 | H2=89.588
D3=108.76 | E3=97.616 | F3=94.123 | G3=96.483 | H3=111.78 | K3=4.6275 | N3=77.319 | P3=68.877 | R3=85.04 | T3=71.655 | V3=86.226 | X3=11.36 | Z3=62.323 | AB3=17.518
D4=　 | E4=　 | F4=85.726 | G4=101.72 | H4=103.03 | K4=  | N4=  | P4=79.639 | AB4=34.664
D5=87.293 | E5=108.83 | F5=94.333 | G5=99.683 | H5=97.149 | K5=17.584 | L5=11.106 {=AVERAGE(K3:K5)} | N5=  | O5=77.319 {=AVERAGE(N3:N5)} | P5=78.383 | Q5=75.633 {=AVERAGE(P3:P5)} | S5=85.04 {=AVERAGE(R3:R5)} | U5=71.655 {=AVERAGE(T3:T5)} | W5=86.226 {=AVERAGE(V3:V5)} | Y5=11.36 {=AVERAGE(X3:X5)} | AA5=62.323 {=AVERAGE(Z3:Z5)} | AB5=6.9923 | AC5=19.725 {=AVERAGE(AB3:AB5)}
D6=89.792 | E6=97.423 | F6=110.41 | G6=97.522 | H6=94.648
D7=100.15 | E7=107.21 | F7=98.359 | G7=109.2 | H7=85.231
D8=113.25 | E8=128.06 | F8=86.058 | G8=93.632 | H8=92.255
D9=110.5 | E9=102.31 | F9=87.342 | G9=122.34 | H9=88.012
D10=99.975 | E10=99.033 | F10=98.487 | G10=110.49 | H10=91.991
B18=1 | C18=71.35 | D18=62.934 | E18=49.213 | N18=61.166 {=AVERAGE(C18:L18)}
B19=2 | C19=39.303 | D19=60.281 | E19=48.681 | F19=42.203 | G19=45.905 | H19=39.611 | I19=36.526 | J19=34.737 | K19=30.295 | L19=24.988 | M19=11.106 | N19=40.253 {=AVERAGE(C19:L19)}
B20=3 | C20=61.364 | D20=82.983 | E20=77.602 | F20=72.315 | G20=80.717 | H20=82.7 | I20=85.249 | J20=74.109 | K20=72.787 | L20=81.473 | M20=77.319 | N20=77.13 {=AVERAGE(C20:L20)}
B21=4 | C21=79.728 | D21=76.231 | E21=79.758 | F21=82.21 | G21=90.461 | H21=76.918 | I21=80.296 | J21=81.343 | K21=79.429 | L21=74.527 | M21=75.633 | N21=80.09 {=AVERAGE(C21:L21)}
[... 305 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/f3.txt"
}
```

```
1	===== pre-post nimo D1 n=8
2	A1=baseline
3	K2=mean | L2=se
4	A3=mean | B3=98.706 | C3=95.928 | D3=99.967 | E3=96.986 | F3=93.103 | G3=97.043 | H3=101.18 | I3=105.1 | K3=98.501 {=AVERAGE(B3:I3)} | L3=1.2889 {=_xlfn.STDEV.S(B3:I3)/SQRT(8)}
5	A5=p | B5=0.74192 | C5=paired ttest
6	A9=20 sec average for 20-30 min period | K9=mean | L9=se
7	A10=mean | B10=82.666 | C10=89.66 | D10=88.835 | E10=132.59 | F10=99.533 | G10=115.65 | H10=67.865 | I10=89.991 | K10=95.848 {=AVERAGE(B10:I10)} | L10=7.1139 {=_xlfn.STDEV.S(B10:I10)/SQRT(8)}
8	B12=98.706 | C12=82.666
9	B13=95.928 | C13=89.66
10	B14=99.967 | C14=88.835
11	B15=96.986 | C15=132.59
12	B16=93.103 | C16=99.533
13	B17=97.043 | C17=115.65
14	B18=101.18 | C18=67.865
15	B19=105.1 | C19=89.991
16	A21=Paired Samples Statistics
17	C22=Mean | D22=N | E22=Std. Deviation | F22=Std. Error Mean
18	A23=Pair 1 | B23=baseline | C23=98.501 | D23=8 | E23=3.6457 | F23=1.2889
19	B24=after_20sec_average | C24=95.848 | D24=8 | E24=20.121 | F24=7.1139
20	A26=Paired Samples Correlations
[... 366 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/f4.txt"
}
```

```
1	===== Fig 4a inward rectification
2	A1=Fig3 a
3	A2=inward rectification
4	K4=mean | L4=se
5	A5=-2s | B5=3.7007 | C5=5.2443 | D5=3.7011 | E5=5.0922 | F5=9.4306 | G5=6.6682 | H5=8.4266 | I5=6.2976 | K5=6.0702 {=AVERAGE(B5:I5)} | L5=0.73338 {=STDEV(B5:I5)/SQRT(8)}
6	A6=+2s | B6=6.8134 | C6=4.595 | D6=5.3954 | E6=4.4737 | F6=10.552 | G6=8.3108 | H6=10.182 | I6=7.2195 | K6=7.1927 {=AVERAGE(B6:I6)} | L6=0.83437 {=STDEV(B6:I6)/SQRT(8)}
7	A7=+4s | B7=4.057 | C7=5.6518 | D7=4.1406 | E7=6.2287 | F7=9.5044 | G7=6.9697 | H7=8.8684 | I7=7.2671 | K7=6.586 {=AVERAGE(B7:I7)} | L7=0.70348 {=STDEV(B7:I7)/SQRT(8)}
8	A9=+2s/-2s | B9=184.11 {=B6/B5*100} | C9=87.62 {=C6/C5*100} | D9=145.78 {=D6/D5*100} | E9=87.855 {=E6/E5*100} | F9=111.89 {=F6/F5*100} | G9=124.63 {=G6/G5*100} | H9=120.84 {=H6/H5*100} | I9=114.64 {=I6/I5*100} | K9=122.17 {=AVERAGE(B9:I9)} | L9=11.129 {=STDEV(B9:I9)/SQRT(8)}
9	A10=+4s/-2s | B10=109.63 {=B7/B5*100} | C10=107.77 {=C7/C5*100} | D10=111.87 {=D7/D5*100} | E10=122.32 {=E7/E5*100} | F10=100.78 {=F7/F5*100} | G10=104.52 {=G7/G5*100} | H10=105.24 {=H7/H5*100} | I10=115.39 {=I7/I5*100} | K10=109.69 {=AVERAGE(B10:I10)} | L10=2.4139 {=STDEV(B10:I10)/SQRT(8)}
10	B14=-2s | C14=+2s | D14=+4s | F14=+2s/-2s | G14=+4s/-2s
11	B15=3.7007 | C15=6.8134 | D15=4.057 | F15=184.11 | G15=109.63
12	B16=5.2443 | C16=4.595 | D16=5.6518 | F16=87.62 | G16=107.77
13	B17=3.7011 | C17=5.3954 | D17=4.1406 | F17=145.78 | G17=111.87
14	B18=5.0922 | C18=4.4737 | D18=6.2287 | F18=87.855 | G18=122.32
15	B19=9.4306 | C19=10.552 | D19=9.5044 | F19=111.89 | G19=100.78
16	B20=6.6682 | C20=8.3108 | D20=6.9697 | F20=124.63 | G20=104.52
17	B21=8.4266 | C21=10.182 | D21=8.8684 | F21=120.84 | G21=105.24
18	B22=6.2976 | C22=7.2195 | D22=7.2671 | F22=114.64 | G22=115.39
19	A25=ANOVA
20	A26=GLM minus2 plus4 plus2
[... 370 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/f5.txt"
}
```

```
1	===== Sheet1
2	B5=normal | C5=DA (µM) | M5=n | N5=mean | O5=se | R5=0.2 | S5=0.5 | T5=1 | U5=2 | V5=3
3	B6=0.2 | C6=0 | D6=0 | E6=0 | F6=0 | M6=4 {=COUNT(C6:L6)} | N6=0 {=AVERAGE(C6:L6)} | O6=0 {=STDEV(C6:L6)/SQRT(COUNT(C6:L6))} | Q6=1 | R6=0 | S6=0 | T6=0 | U6=0 | V6=0.1626
4	B7=0.5 | C7=0 | D7=0 | E7=0 | F7=0 | M7=4 {=COUNT(C7:L7)} | N7=0 {=AVERAGE(C7:L7)} | O7=0 {=STDEV(C7:L7)/SQRT(COUNT(C7:L7))} | Q7=1.1 | R7=0 | S7=0 | T7=0 | U7=0.0546 | V7=0.1409
5	B8=1 | C8=0 | D8=0 | E8=0 | F8=0 | M8=4 {=COUNT(C8:L8)} | N8=0 {=AVERAGE(C8:L8)} | O8=0 {=STDEV(C8:L8)/SQRT(COUNT(C8:L8))} | Q8=1.2 | R8=0 | S8=0 | T8=0 | U8=0.1049 | V8=0.2405
6	B9=2 | C9=0 | D9=0.0546 | E9=0.1049 | F9=0.0603 | M9=4 {=COUNT(C9:L9)} | N9=0.05495 {=AVERAGE(C9:L9)} | O9=0.021493 {=STDEV(C9:L9)/SQRT(COUNT(C9:L9))} | Q9=1.3 | R9=0 | S9=0 | T9=0 | U9=0.0603 | V9=0.2345
7	B10=3 | C10=0.1626 | D10=0.1409 | E10=0.2405 | F10=0.2345 | M10=4 {=COUNT(C10:L10)} | N10=0.19462 {=AVERAGE(C10:L10)} | O10=0.025177 {=STDEV(C10:L10)/SQRT(COUNT(C10:L10))} | Q10=2 | R10=0 | S10=0 | T10=0 | U10=0.1124 | V10=0.3535
8	B11=  | M11=  | Q11=2.1 | V11=0.2949
9	Q12=2.2 | V12=0.2818
10	M13=  | Q13=2.3 | V13=0.2726
11	B14=bicuculline | M14=  | Q14=2.4 | R14=0 | S14=0.016 | T14=0.2018 | U14=0.3773 | V14=0.2802
12	B15=0.2 | C15=0 | G15=0 | H15=0 | I15=0 | J15=0 | M15=5 {=COUNT(C15:L15)} | N15=0 {=AVERAGE(C15:L15)} | O15=0 {=STDEV(C15:L15)/SQRT(COUNT(C15:L15))} | Q15=2.5 | R15=0 | S15=0.0654 | T15=0.1997 | U15=0.2666 | V15=0.2829
13	B16=0.5 | C16=0 | G16=0.016 | H16=0.0654 | I16=0 | J16=0 | K16=0 | L16=0 | M16=7 {=COUNT(C16:L16)} | N16=0.011629 {=AVERAGE(C16:L16)} | O16=0.0092409 {=STDEV(C16:L16)/SQRT(COUNT(C16:L16))} | Q16=2.6 | R16=0 | S16=0 | T16=0 | U16=0.3296 | V16=0.4807
14	B17=1 | C17=0 | G17=0.2018 | H17=0.1997 | I17=0 | J17=0 | K17=0 | L17=0.0612 | M17=7 {=COUNT(C17:L17)} | N17=0.0661 {=AVERAGE(C17:L17)} | O17=0.035779 {=STDEV(C17:L17)/SQRT(COUNT(C17:L17))} | Q17=2.7 | R17=0 | S17=0 | T17=0 | U17=0.2461 | V17=0.3223
15	B18
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/v && . e/bin/activate && cat > zips.py <<'E'
import fsspec,io,zipfile
for i in (11034563,11034566,11034572,11034575):
    b=fsspec.open(f'https://ndownloader.figshare.com/files/{i}',block_size=2**20).open().read()
    print(i)
    for z in zipfile.ZipFile(io.BytesIO(b)).infolist(): print('  ',z.filename,z.file_size)
E
python zips.py; date -u
```

```
11034563
   [Content_Types].xml 2062
   _rels/.rels 733
   xl/_rels/workbook.xml.rels 1395
   xl/workbook.xml 995
   xl/worksheets/sheet4.xml 4698
   xl/worksheets/sheet3.xml 10602
   xl/worksheets/sheet2.xml 50609
   xl/worksheets/_rels/sheet5.xml.rels 299
   xl/drawings/_rels/drawing1.xml.rels 292
   docProps/thumbnail.jpeg 39592
   xl/worksheets/sheet1.xml 16200
   xl/worksheets/sheet5.xml 15266
   xl/theme/theme1.xml 7646
   xl/styles.xml 18990
   xl/media/image1.png 512624
   xl/sharedStrings.xml 3200
   xl/drawings/drawing1.xml 997
   docProps/core.xml 627
   xl/calcChain.xml 3794
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/v && . e/bin/activate && uv pip install -q pypdf pillow && cat > look.py <<'E'
import fsspec,io,zipfile,re
from PIL import Image
import numpy as np
def z(i): return zipfile.ZipFile(io.BytesIO(fsspec.open(f'https://ndownloader.figshare.com/files/{i}',block_size=2**20).open().read()))
a=z(11034572)
print(a.read('xl/externalLinks/_rels/externalLink1.xml.rels').decode()[:600]); print(a.read('xl/externalLinks/externalLink1.xml').decode()[:900])
t=a.read('xl/charts/chart1.xml').decode(); print(re.findall(r'<c:f>(.*?)</c:f>',t), re.findall(r'<a:t>(.*?)</a:t>',t))
b=z(11034575)
for n in ('chart1','chart2'):
    t=b.read(f'xl/charts/{n}.xml').decode(); print(n,re.findall(r'<c:f>(.*?)</c:f>',t), re.findall(r'<a:t>(.*?)</a:t>',t))
print(b.read('docProps/app.xml').decode()[:800]); print(b.read('xl/workbook.xml').decode()[:1300])
def asc(im,w=150):
    im=im.convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im); g=bg.convert('L')
    h=int(w*g.height/g.width*0.45); x=np.asarray(g.resize((w,h),Image.LANCZOS))
    for r in x: print(''.join(' .:-=+*#%@'[::1][int((255-v)/25.6)] for v in r))
for i,n in ((11034563,'xl/media/image1.png'),(11034566,'xl/media/image1.png'),(11034566,'xl/media/image2.png')):
    zz=z(i); im=Image.open(io.BytesIO(zz.read(n))); print(i,n,im.size); asc(im)
E
python look.py; python -c "
import pypdf
r=pypdf.PdfReader('paper/10.1111-ejn.13921.supp-EJN-49-726-s001.pdf')
t='\n'.join(p.extract_text() for p in r.pages); open('supp.txt','w').write(t); print(len(t))"
```

**Agent calls Bash**

```bash
cd $TMPDIR/v; cat supp.txt | tr '\n' ' ' | fold -s -w 400 | head -c 29000
```

Result: not kept, because it reads the paper's text.

```
A silent eligibility trace enables dopamine dependent synaptic plasticity for  reinforcement learning in the mouse striatum   Tomomi Shindou, Mayumi Shindou, Sakurako Watanabe & Jeffery Wickens       Review timeline:    Submission date:  Editorial Decision:            01 November 2017          04 December 2017   Revision received:         02 March 2018   Accepted:         20 March 2018    
  Editor: Paul Bolam    1st Editorial Decision                                                                                                                            04 December 2017    Dear Jeff,     Your manuscript has been reviewed by three expert external reviewers as well as the Editorial team.     As you can see, each of the reviewers find merit in your study and consider it a useful 
contribution to  the field.  Reviewers 1 and 2 raise only minor points that need corrections to the text.  Reviewer 3, on  the other hand, raises more substantive points that need to be addressed.  The points raised relate to  the way the manuscript has been written, perhaps over-interpretation of some of the data, and in  parts, the failure to carefully discuss caveats about the approach and 
data in full.   We consider that  these can be addressed by careful re-writing of parts of the manuscript in a revised version.       In addition we note the following points that need to be addressed in the revised version.   - Location of the MMRRC bioresource facility?   - Please include the total number of animals used.   - Some abbreviations are not defined at first use (e.g. STDP and CNB)   
- How were histology sections imaged and analysed?   - It seems a bit redundant to annotate all P values that are >0.05 as 'n.s.'   - 1st paragraph on page 11: delete the asterisks.   - Please ensure that the data has been uploaded.     - Fig 1: scale bars are too small to see clearly   - Better resolution figures needed   - In accordance with EJN policy please replace bar charts with much more 
informative 
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c 31000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ab1c044-7827-468e-89e2-bdf299f15bd7/tool-results/bremzb9b7.txt | sed 's/ *$//' | cut -c1-150
```

```
xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docP
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationshi
11034563 xl/media/image1.png (978, 842)
:-                                                                              ::
=+:    ...................:..:.::::::::::::..:::. ::::..:.::::::..:::.         .+-   ... ::...
       +%%@%%##@@@@@@@@@@@@#+@@@@@@@@@@@@@@@@@@@*=@@@@@@@@@@@@@@@@@@@%               ..  ......                                        :- ......
       +@@@%@@@@%@@@@@%%@@@*+@@@@@@@@@@@@@@@@@@@*=@@@%@@@@%@@@@@%%@@@#                                                                 .: . .
       +@@@%@@@@#%@@@@@@@%@*+@@@@@@@@@@@@@@@@@@@*=@@@%@@@@#%@@@@@@@%@#                  .. .
       =@%@@@@@@@@@@@@@@@@@*+@@@@@@@@@@@@@@@@@@@*=@%@@@@@@@@@@@@@@%@@#                     .        ..::.:...          .                   ..    .:...
       +@@@@@@@@@#*%%%%@@@@#+@@@@@@@@@%#%%%%%@@@*=@@@@@@@%@+=###%%%%@#              ..  .. ..::..              ..   ..... .......            ..  ....
       +@@@@@@@@%#%%@@@@%%@#+@@@@@@@@@@@@@@@@@@@*=@@@@@@@@%#%%@@@@%%@#              :  ... .-+--=+-           .:::::::::.:.::.::::..:
       +@@@@@@@@@@@%@@@@#%@*+@@@@@@@@@@@@@@@@@@@*=@@@@@@@@@@@%%@@@#%@#              -.  .. . ...-:-           :...::... ....:...:.:::
       +@@@@@@@@@@@@@@@@@@@#+@@@@@@@@@@@@@@@@@@@*=@@@@@@@@@@@@@@@@@@@#              :.  .. .                 .*: -:   :-:.+: .:  -:..  .. :..:..
       =%%%%%%%%##%%%%%%%##*+%%%%%%%%%%%%%%%%%%%+-%%%%%%%%##%#%%%%%%%*                  .. .  = .....         .++=++=++=++:+++++=+++:      ..
        .                     .                   ....................                  .  .  . ..:..           . ..:.   .  .. .-  :+.       ..   ..
       :**##***#%%%####*#*** *@%%%%%%%%
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json')) if __import__('os').path.exists('schemas/attempt.schema.json') else {}
print(json.dumps(s)[:7000])
E
python tools/entry.py -h; grep -n "def check\|raise\|problems.append\|errors.append" tools/entry.py | head -80; ls entries | head -400 | wc -l; grep -rl "figshare:" entries/*/entry.yaml | head -3
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
{"$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One attempt at reproducing the claims of a target", "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.", "type": "object", "additionalProperties": false, "required": ["schema_version", "id", "datasets", "paper", "date", "provenance", "outcomes"], "properties": {"schema_version": {"const": 3}, "id": {"type": "string", "pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"}, "datasets": {"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or draft.", "type": "string", "minLength": 1}, "modified": {"description": "For a version that can still change, such as a draft, when the archive says it was last modified. A published version is fixed and needs none; it usually has a DOI instead.", "type": "string", "format": "date-time"}, "doi": {"description": "The DOI of the version read, when it has one: an identifier that holds across archives.", "type": "string", "pattern": "^10\\.[0-9]{4,9}/.+$"}, "relation": {"description": "primary: the data the paper was published with; reuses: data the paper reuses from another study.", "e
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
n=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(n['metadata'],n['nbformat_minor'])
for c in n['cells'][:7]+n['cells'][-3:]:
    print('---',c['cell_type'],c['metadata'],c.get('id')); print(''.join(c['source'])[:2500])
E
sed -n 85,420p tools/entry.py; cat schemas/entry.schema.json | head -c 5000
```

```
<persisted-output>
Output too large (36.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0ab1c044-7827-468e-89e2-bdf299f15bd7/tool-results/bsldbk96u.txt

Preview (first 2KB):
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 5
--- markdown {} 55a2264c
# Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['findings'],indent=0)); print(json.dumps(s['properties'].get('inputs')))
print(json.dumps(s['properties']['outcomes']['items'].get('allOf') or s['properties']['outcomes']['items'].get('if')))
E
cat entries/andreassen-2022/entry.yaml entries/andreassen-2022/requirements.in; cat tools/colab.py | head -60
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
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 88,420p tools/entry.py
```

```
def dataset_id(record: dict) -> str | None:
    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
    if record.get("datasets"):
        return str(record["datasets"][0]["id"]) if len(record["datasets"]) == 1 else None
    found = (record.get("dataset") or {}).get("id")
    return str(found) if found is not None else None


def dataset_ids(record: dict) -> list[str]:
    """The identifiers of every dataset an attempt record used."""
    return [str(d["id"]) for d in record.get("datasets") or ([record["dataset"]] if record.get("dataset") else [])]


def claims_paths() -> list[Path]:
    """Every claims file: the papers' own (claims/<paper>.yaml), and the per-dataset ones from before the cutover
    to paper-first records (claims/<paper>/<folder>.yaml)."""
    return sorted((ROOT / "claims").glob("*.yaml")) + sorted((ROOT / "claims").glob("*/*.yaml"))


[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/v && . e/bin/activate && cat > explore.py <<'E'
import fsspec,io,openpyxl,warnings,numpy as np
from scipy import stats
warnings.simplefilter('ignore')
W={k:openpyxl.load_workbook(io.BytesIO(fsspec.open(f'https://ndownloader.figshare.com/files/{i}',block_size=2**20).open().read()),data_only=True) for k,i in dict(a=11034563,b=11034566,c=11034572,d=11034575).items()}
def g(w,s,r):
    cs=W[w][s][r]; cs=cs if isinstance(cs,tuple) else ((cs,),)
    return np.array([c.value if isinstance(c.value,(int,float)) else np.nan for row in cs for c in row],float)
d1a=g('a','D1 pre-post n=10','B51:B60')
print('D1 cells in bl cols?')
s=W['a']['D1 pre-post n=10']
print([np.nanmean(g('a','D1 pre-post n=10',f'D{i}:H{i}')) for i in range(1,11)], np.nanmean([np.nanmean(g('a','D1 pre-post n=10',f'D{i}:H{i}')) for i in range(1,11)]))
bl=np.array([np.nanmean(g('a','D1 pre-post n=10',f'D{i}:H{i}')) for i in range(1,11)])
print('D1',stats.ttest_rel(bl,d1a), stats.ttest_1samp(d1a,100), (d1a/bl*100-100).mean())
s='D2 pre-post n=6'
raw=[g('a',s,f'{c}1:{c}15') for c in 'ACEGIK']; aft=[g('a',s,f'{c}25:{c}87') for c in 'ACEGIK']
print('D2 bl',[np.nanmean(x) for x in raw],np.mean([np.nanmean(x) for x in raw]),[np.isfinite(x).sum() for x in aft])
for a0 in (0,30,32,33): print(a0,[round(np.nanmean(x[a0:]),3) for x in aft],[round(np.nanmean(x[a0:a0+30]),3) for x in aft])
d2a=g('a',s,'B96:B101')
print(stats.ttest_rel([np.nanmean(x) for x in raw],d2a),[np.nanmean(np.nanmean(g('a',s,f'{c}{r}:{c}{r}')) ) for c in 'C' for r in range(17,18)], [g('a',s,f'C{r}:G{r}').mean() for r in range(17,23)])
s='D1 post-pre n=8'; print([np.nanmean(g('a',s,f'{c}21:{c}36')) for c in 'BDFHJKLM'], g('a',s,'A5:A12'))
s='SKF nimo APV'; print([np.nanmean(g('b',s,f'{c}4:{c}21')) for c in 'KLMNO'])
n20=g('b','pre-post nimo D1 n=8','C12:C19'); sk20=g('b','pre-post SKF81297 D1 n=7','C13:C19'); sk18=g('b','pre-post SKF81297 D1 n=7','E13:E19')
sn=g('b','pre-post nimo SKF D1','D13:D19'); nas=g('b','SKF nimo NAS','C37:C43'); nasb=g('b','SKF nimo NAS','B37:B43'); nas11=g('b','SKF nimo NAS','B4:H4')
c18=g('b','pre-post SKF81297 D1 n=7','H13:H22')
T=lambda a,b:(round((a-b if 0 else np.mean(a)-np.mean(b)),2),)+tuple(np.round(stats.ttest_ind(a,b),4))
P=lambda n,a,b:print(n,T(a,b))
P('skf20',sk20,d1a);P('skf18 v d1',sk18,d1a);P('skf18 v c18',sk18,c18);P('nimo',n20,d1a);P('sn-d1',sn,d1a);P('sn-skf',sn,sk20);P('sn-nimo',sn,n20)
P('sn-nas',sn,nas);P('sn-nas11',sn,nas11);print(nas11.mean()); snb=g('b','pre-post nimo SKF D1','C13:C19'); P('ratio',sn/snb*100,nas/nasb*100); P('diff',sn-snb,nas-nasb)
s='fig 4 multiple t-tests'
D={'-2':g('c',s,'B2:B6'),'0':g('c',s,'D2:D5'),'2':g('c',s,'F2:F8'),'4':g('c',s,'H2:H5')}; c=g('c',s,'K2:K7'); n12=g('b','FIg 3D summary','K8:K16')
for k,v in D.items(): P(k+' v ctl',v,c);P(k+' v nimo3a',v,n20);P(k+' v nimo9',v,n12);P(k+' v 100s',v,np.full(7,100.)); print(stats.ttest_1samp(v,100))
print(g('c',s,'P2:V13').reshape(12,7).mean(0))
s='Fig 4 ANOVA';x=g('c',s,'A4:G15').reshape(12,7);print(np.nanmean(x,0))
# duplicates
S={}
for k,w in W.items():
  for sh in w:
    for row in sh.iter_rows():
      for cc in row:
        if isinstance(cc.value,float) and abs(cc.value)>1e-9 and len(repr(cc.value))>8: S.setdefault(round(cc.value,8),[]).append((k,sh.title,cc.coordinate))
import collections
C=collections.Counter()
for v,l in S.items():
  t=sorted({(a,b) for a,b,_ in l})
  if len(t)>1: C[tuple(t)]+=1
for t,n in C.items(): print(n,t)
E
python explore.py
```

```
D1 cells in bl cols?
[np.float64(100.94401952412053), np.float64(105.24757103322675), np.float64(101.7512354701747), np.float64(96.82799731231042), np.float64(97.45864668244973), np.float64(97.95837085292327), np.float64(100.02983174751012), np.float64(102.65061898287468), np.float64(102.09978260392191), np.float64(99.99503239546033)] 100.49631066049724
D1 TtestResult(statistic=np.float64(6.4918122630665245), pvalue=np.float64(0.00011251754410515501), df=np.int64(9)) TtestResult(statistic=np.float64(-7.00072725113815), pvalue=np.float64(6.319663599592415e-05), df=np.int64(9)) -32.41547608884916
D2 bl [np.float64(103.63019902946623), np.float64(100.05311637691128), np.float64(102.12246901161738), np.float64(96.64604219194192), np.float64(97.79143996243401), np.float64(102.70520530187483)] 100.49141197904095 [np.int64(54), np.int64(63), np.int64(53), np.int64(63), np.int64(61), np.int64(61)]
0 [np.float64(89.615), np.float64(97.945), np.float64(116.919), np.float64(82.748), np.float64(81.383), np.float64(85.452)] [np.float64(103.755), np.float64(97.291), np.float64(113.564), np.float64(81.804), np.float64(92.345), np.float64(90.934)]
30 [np.float64(76.486), np.float64(98.539), np.float64(121.296), np.float64(83.607), np.float64(70.775), np.float64(80.147)] [np.float64(76.784), np.float64(97.751), np.float64(121.296), np.float64(85.261), np.float64(69.477), np.float64(79.816)]
32 [np.float64(75.726), np.float64(97.451), np.float64(120.633), np.float64(82.349), np.float64(69.772), np.float64(79.834)] [np.float64(73.001), np.float64(97.309), np.float64(120.633), np.float64(82.918), np.float64(69.772), np.float64(79.834)]
33 [np.float64(76.915), np.float64(96.547), np.float64(126.116), np.float64(81.549), np.float64(71.232), np.float64(80.371)] [np.float64(76.915), np.float64(96.547), np.float64(126.116), np.float64(81.549), np.float64(71.232), np.float64(80.371)]
TtestResult(statistic=np.float64(1.8232683025880398), pvalue=np.float64(0.12787030692769288), df=np.int64(5))
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/v && . e/bin/activate && cat > scan.py <<'E'
exec(open('explore.py').read().split("d1a=g(")[0])
s='D2 pre-post n=6'; dep=g('a',s,'B96:B101')
aft=[g('a',s,f'{c}25:{c}87') for c in 'ACEGIK']
R=[]
for a in range(0,63):
  for b in range(a+5,64):
    v=np.array([np.nanmean(x[a:b]) for x in aft]); R.append((np.abs(v-dep).max(),a,b))
print(sorted(R)[:6])
for i,x in enumerate(aft): print(i,sorted((abs(np.nanmean(x[a:b])-dep[i]),a,b) for a in range(63) for b in range(a+5,64))[:4])
# D1 post-pre baseline windows
s='D1 post-pre n=8'; dep=g('a',s,'A5:A12')
for i,c in enumerate('BDFHJKLM'):
  x=g('a',s,f'{c}21:{c}36'); print(c,sorted((abs(np.nanmean(x[a:b])-dep[i]),a,b) for a in range(16) for b in range(a+5,17))[:2])
# D1 bins: mean per cell vs 20s average
print(g('a','D1 pre-post n=10','N18:N27'),g('a','D1 pre-post n=10','B51:B60'))
E
python scan.py
```

```
[(np.float64(1.4210854715202004e-14), 31, 61), (np.float64(0.9345946503706841), 31, 63), (np.float64(1.6751365750118197), 31, 60), (np.float64(2.1784933521127243), 45, 57), (np.float64(2.247384416483854), 45, 56), (np.float64(2.513692644161708), 35, 61)]
0 [(np.float64(1.4210854715202004e-14), 31, 60), (np.float64(1.4210854715202004e-14), 31, 61), (np.float64(0.00899103715735805), 23, 34), (np.float64(0.050769277028393844), 31, 63)]
1 [(np.float64(1.4210854715202004e-14), 31, 61), (np.float64(0.004699282162775376), 41, 58), (np.float64(0.010330843747965446), 27, 63), (np.float64(0.010935980638265619), 15, 32)]
2 [(np.float64(0.0), 31, 55), (np.float64(0.0), 31, 56), (np.float64(0.0), 31, 57), (np.float64(0.0), 31, 58)]
3 [(np.float64(0.0), 31, 61), (np.float64(0.0016362291023739317), 28, 62), (np.float64(0.0018084465490630919), 12, 35), (np.float64(0.010046605685943177), 12, 48)]
4 [(np.float64(0.0), 31, 61), (np.float64(0.0), 31, 62), (np.float64(0.0), 31, 63), (np.float64(0.01657108979391353), 37, 43)]
5 [(np.float64(0.0), 31, 63), (np.float64(1.4210854715202004e-14), 31, 61), (np.float64(1.4210854715202004e-14), 31, 62), (np.float64(3.090334126909511e-05), 50, 56)]
B [(np.float64(0.0736278550452596), 1, 15), (np.float64(0.09367133934540561), 5, 16)]
D [(np.float64(0.16002211886105044), 3, 15), (np.float64(0.21665595044186148), 1, 15)]
F [(np.float64(0.16135939354073514), 1, 7), (np.float64(0.24204349638921485), 3, 9)]
H [(np.float64(0.020625126910672975), 1, 13), (np.float64(0.12171258520604056), 6, 11)]
J [(np.float64(0.012694320439408102), 4, 11), (np.float64(0.12436765969241037), 2, 10)]
K [(np.float64(0.0007875604322862273), 0, 13), (np.float64(0.0025446031511506817), 7, 15)]
L [(np.float64(0.04262950102678076), 0, 13), (np.float64(0.05475110985035769), 2, 13)]
M [(np.float64(0.08167873592086039), 6, 11), (np.float64(0.10636683594019303), 5, 12)]
[61.16603785 40.25298455 77.13001554 80.09016229 83.7170016  54.59859856
 78.35901534 75.57656747 69.44901952 54.3
[... 2 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b7858f4273f784a66d3663d20ca8ff0d/dataviz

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
mkdir -p entries/shindou-2018 && cd entries/shindou-2018 && cat > requirements.in <<'E'
aiohttp
fsspec
matplotlib
numpy
openpyxl
pandas
requests
scipy
statsmodels
E
cat > entry.yaml <<'E'
schema_version: 1
name: shindou-2018
type: reproduction
title: Dopamine and spike-timing-dependent plasticity in mouse striatum (Shindou et al. 2018)
description: Tests the findings of Shindou, Shindou, Watanabe and Wickens (2018) on Figshare item
  6121766, version 1, four workbooks with per-cell EPSP changes, spine calcium nonlinearity,
  rectification indices, responses of dopamine neurons and peak dopamine concentrations. It repeats
  the paper's t-tests and ANOVAs from those values. The dopamine uncaging experiment without
  nimodipine, the calcium signals, the voltammetry of uncaged dopamine and the theta stimulation
  are not in the item.
license: Apache-2.0
notebooks:
- path: reproduce_shindou_2018.ipynb
  title: Reproducing Shindou et al. (2018) from FIGSHARE:6121766
  runtime_minutes: 1
helpers:
- striatum.py
related:
- id: figshare:6121766/1
  relation: uses_data
- id: doi:10.1111/ejn.13921
  relation: reproduces
E
cat > striatum.py <<'E'
"""Loading and tests for Figshare item 6121766, version 1 (Shindou et al. 2018, doi:10.1111/ejn.13921).

The item is four Excel workbooks laid out by hand, with the authors' pasted SPSS output beside the values.
`Item` streams them into memory and checks their MD5. Cell ranges below point at the per-cell values, never at the
pasted statistics.

Where the methods come from
- Change in EPSP (M1), paired t-test (M2), independent samples t-test with equal variances (M3): the claims file,
  from the paper's "Experimental design and statistical analysis".
- The averaging window of M1, 10 to 20 min after the end of pairing, is the block the sheets call "20-30 min period".
  Pairing lasts 10 min (60 pairings at 10 s, "Synaptic plasticity"), so 20-30 min counted from its start is 10 to
  20 min after its end. That the labels count from the start of pairing is an assumption; the notebook's window
  check supports it for the one group deposited trial by trial.
- The item gives EPSPs as percent of baseline, never in mV.
"""

import hashlib
import io
import warnings

import fsspec
import numpy as np
import openpyxl
import pandas as pd
from scipy import stats

DATASET, VERSION = "6121766", "1"
DOI = "10.6084/m9.figshare.6121766.v1"
FILES = {  # short name: (file name, Figshare file id, MD5 from the version's file list)
    "fig12": ("data analysis for Fig1 and Fig2.xlsx", 11034563, "9bee8157cad1dc6c2b36de8911520365"),
    "fig3": ("data analysis for Fig3.xlsx", 11034566, "055b28a6e26f6e3be2ec61a52be0e997"),
    "fig4": ("data analysis for Fig4.xlsx", 11034572, "2792f4c7d4c4be1cfee81cc1f4ee4054"),
    "fig5": ("Data analhysis for Fig5.xlsx", 11034575, "0c5a79754e4141a961f8517cc75c9a7c"),
}

# Per-cell baseline and after-pairing EPSPs (% of baseline): workbook, sheet, baseline range, after range, window as
# the sheet labels it. The first entry of a group is its main window; the others are variants.
GROUPS = {
    "D1 pre-post": ("fig12", "D1 pre-post n=10", None, "B51:B60", "not labelled"),
    "D2 pre-post": ("fig12", "D2 pre-post n=6", None, "B96:B101", "not labelled"),
    "D1 post-pre": ("fig12", "D1 post-pre n=8", "A5:A12", "B5:B12", "not labelled"),
    "D2 post-pre": ("fig12", "D2 post-pre n=6", "B7:B12", "D7:D12", "20-30 min"),
    "nimo": ("fig3", "pre-post nimo D1 n=8", "B12:B19", "C12:C19", "20-30 min"),
    "APV": ("fig3", "pre-post APV D1 n=8", "B11:B18", "C11:C18", "20-30 min"),
    "SKF": ("fig3", "pre-post SKF81297 D1 n=7", "B13:B19", "C13:C19", "20-30 min"),
    "SKF 18-28": ("fig3", "pre-post SKF81297 D1 n=7", "B13:B19", "E13:E19", "18-28 min"),
    "SKF+nimo": ("fig3", "pre-post nimo SKF D1", "C13:C19", "D13:D19", "not labelled"),
    "SKF+nimo+APV": ("fig3", "SKF nimo APV", "C14:C18", "D14:D18", "not labelled"),
    "SKF+nimo+NAS": ("fig3", "SKF nimo NAS", "B37:B43", "C37:C43", "15-25 min"),
    "SKF+nimo+NAS 11-20": ("fig3", "SKF nimo NAS", "B29:H29", "B4:H4", "11-20 min"),
}
# The groups of the sheet "FIg 3D summary", averaged over 12 to 15 min by the names of its SPSS variables.
SUMMARY_3D = {"SKF+nimo+APV": "C8:C11", "SKF+nimo+NAS": "E8:E14", "SKF+nimo": "G8:G14", "SKF": "I8:I14",
              "nimo": "K8:K16", "D1 pre-post": "M8:M17"}
# Dopamine uncaged with nimodipine, and the control group beside it (sheet "fig 4 multiple t-tests").
UNCAGING = {"-2 s": "B2:B6", "0 s": "D2:D5", "+2 s": "F2:F8", "+4 s": "H2:H5", "control": "K2:K7"}


class Item:
    """The four workbooks, read into memory from Figshare."""

    def __init__(self):
        self.books, self.md5 = {}, {}
        for short, (name, file_id, md5) in FILES.items():
            with fsspec.open(f"https://ndownloader.figshare.com/files/{file_id}", block_size=2**20) as f:
                data = f.read()
            self.md5[short] = hashlib.md5(data).hexdigest()
            if self.md5[short] != md5:
                raise ValueError(f"{name}: MD5 {self.md5[short]} is not the version's {md5}")
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                self.books[short] = openpyxl.load_workbook(io.BytesIO(data), data_only=True)

    def raw(self, book, sheet, cells):
        """The cells of a range as they are, in row order."""
        found = self.books[book][sheet][cells]
        found = found if isinstance(found, tuple) else ((found,),)
        return [c.value for row in found for c in row]

    def values(self, book, sheet, cells):
        """The numbers of a range, in row order; anything else is NaN."""
        return np.array([v if isinstance(v, (int, float)) else np.nan for v in self.raw(book, sheet, cells)], float)

    def group(self, name):
        """One row per cell: baseline and after-pairing EPSP, in percent as deposited. Cells without both are dropped."""
        book, sheet, before, after, _ = GROUPS[name]
        if name == "D1 pre-post":    # one row of five baseline averages per cell
            baseline = np.array([np.nanmean(self.values(book, sheet, f"D{r}:H{r}")) for r in range(1, 11)])
        elif name == "D2 pre-post":  # 15 baseline trials per cell, one column each
            baseline = np.array([np.nanmean(self.values(book, sheet, f"{c}1:{c}15")) for c in "ACEGIK"])
        else:
            baseline = self.values(book, sheet, before)
        return pd.DataFrame({"baseline": baseline, "after": self.values(book, sheet, after)}).dropna().reset_index(drop=True)

    def summary_3d(self, name):
        """Per-cell EPSP (% of baseline) of the Figure 3d summary sheet, 12-15 min window."""
        return self.values("fig3", "FIg 3D summary", SUMMARY_3D[name])

    def uncaging(self, name):
        """Per-cell EPSP (% of baseline) with dopamine uncaged at a time from pairing, or the control group."""
        return self.values("fig4", "fig 4 multiple t-tests", UNCAGING[name])


def sem(x):
    x = np.asarray(x, float)
    return x.std(ddof=1) / np.sqrt(len(x))


def change(g):
    """M1, one value per cell: percent change on the item's own normalisation (100 = baseline)."""
    return g["after"].to_numpy() - 100


def change_ratio(g):
    """M1 with each cell divided by its deposited baseline average, which is near 100 but not equal to it."""
    return (g["after"] / g["baseline"] * 100 - 100).to_numpy()


def paired(g):
    """M2: after minus baseline, with t, df, P and the 95% confidence interval of the mean difference."""
    r = stats.ttest_rel(g["after"], g["baseline"])
    ci = r.confidence_interval()
    return dict(t=r.statistic, df=int(r.df), p=r.pvalue, diff=(g["after"] - g["baseline"]).mean(), lo=ci.low, hi=ci.high)


def against_100(x):
    """O1 b: percent values against 100."""
    r = stats.ttest_1samp(np.asarray(x, float), 100)
    return dict(t=r.statistic, df=int(r.df), p=r.pvalue, diff=np.mean(x) - 100, lo=r.confidence_interval().low - 100,
                hi=r.confidence_interval().high - 100)


def between(a, b):
    """M3: a minus b, two-sided Student's t-test with equal variances."""
    r = stats.ttest_ind(a, b)
    ci = r.confidence_interval()
    return dict(t=r.statistic, df=int(r.df), p=r.pvalue, diff=np.mean(a) - np.mean(b), lo=ci.low, hi=ci.high)


def line(label, r):
    """One printed line for a test result."""
    return (f"{label:<52} t({r['df']}) = {r['t']:7.3f}  P = {r['p']:.3g}  difference {r['diff']:.2f} "
            f"[95% CI {r['lo']:.2f}, {r['hi']:.2f}]")


def within(value, expected, tolerance):
    return bool(abs(value - expected) <= tolerance)


def report(g, expected=None, tolerance=None):
    """Print one group's change under both normalisations and its within-cell tests under both runnable readings."""
    c, r = change(g), change_ratio(g)
    print(f"n = {len(g)}; percent change per cell: {np.round(c, 1).tolist()}")
    print(f"change (after - 100):          {c.mean():.2f} +/- {sem(c):.2f}%")
    print(f"change (after / own baseline): {r.mean():.2f} +/- {sem(r):.2f}%")
    if expected is not None:
        print(f"paper {expected} +/- {tolerance}; within tolerance: {within(c.mean(), expected, tolerance)} "
              f"(after / own baseline: {within(r.mean(), expected, tolerance)})")
    print(line("paired t-test, after against baseline average", paired(g)))
    print(line("variant (O1 b), after against 100%", against_100(g["after"])))


def rm_anova(x):
    """Repeated measures ANOVA of an array cells x times: the multivariate test (Hotelling) and the univariate one."""
    x = np.asarray(x, float)
    n, k = x.shape
    d = x[:, 1:] - x[:, :1]
    t2 = n * d.mean(0) @ np.linalg.solve(np.cov(d.T), d.mean(0))
    f = t2 * (n - k + 1) / ((n - 1) * (k - 1))
    multi = dict(F=f, df=(k - 1, n - k + 1), p=stats.f.sf(f, k - 1, n - k + 1))
    ss_t = n * ((x.mean(0) - x.mean()) ** 2).sum()
    ss_e = ((x - x.mean(0) - x.mean(1, keepdims=True) + x.mean()) ** 2).sum()
    f = (ss_t / (k - 1)) / (ss_e / ((n - 1) * (k - 1)))
    uni = dict(F=f, df=(k - 1, (n - 1) * (k - 1)), p=stats.f.sf(f, k - 1, (n - 1) * (k - 1)))
    return multi, uni
E
cat > $TMPDIR/v/build.py <<'E'
import nbformat as nf, json, sys
nb=nf.v4.new_notebook(); nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'}}
C=nb.cells
def md(s): C.append(nf.v4.new_markdown_cell(s.strip()))
def code(s,*tags):
    c=nf.v4.new_code_cell(s.strip()); 
    if tags: c.metadata['tags']=list(tags)
    C.append(c)
exec(open(sys.argv[1]).read())
for i,c in enumerate(C): c['id']=f'cell-{i:02d}'
nf.validate(nb); nf.write(nb,sys.argv[2])
E
cat > $TMPDIR/v/content.py <<'PY'
md(r'''
# Reproducing Shindou et al. (2018) from FIGSHARE:6121766

**Paper.** Shindou T, Shindou M, Watanabe S, Wickens J (2018). A silent eligibility trace enables
dopamine-dependent synaptic plasticity for reinforcement learning in the mouse striatum. *European
Journal of Neuroscience*. [doi:10.1111/ejn.13921](https://doi.org/10.1111/ejn.13921). The claims
file was written from the open access full text (PMC6585681) and the one supplement supplied, the
peer review history.

**Dataset.** [Figshare 6121766](https://doi.org/10.6084/m9.figshare.6121766.v1), version 1, four
Excel workbooks. The paper cites no version ("Data files were uploaded with manuscript"), and
version 1 is the only one.

| File | MD5 |
|---|---|
| data analysis for Fig1 and Fig2.xlsx | 9bee8157cad1dc6c2b36de8911520365 |
| data analysis for Fig3.xlsx | 055b28a6e26f6e3be2ec61a52be0e997 |
| data analysis for Fig4.xlsx | 2792f4c7d4c4be1cfee81cc1f4ee4054 |
| Data analhysis for Fig5.xlsx | 0c5a79754e4141a961f8517cc75c9a7c |

The workbooks hold one value per cell for most groups, with the authors' SPSS output pasted beside
them. Every result here is computed from the per-cell values. The pasted output is not used as a
result; it is printed only where it shows which data a printed statistic came from.

No random numbers are drawn in this notebook.

| Claim | Status |
|---|---|
| fig1c-d1-prepost-ltd, fig1c-d2-prepost-no-change, fig1c-d1-postpre-no-change, fig1c-d2-postpre-no-change | tested |
| fig2b-d1-supralinear-calcium, fig2b-d2-no-supralinear-calcium | blocked, data missing |
| fig2c-nonlinearity-anova | tested |
| fig3a-nimodipine-blocks-ltd, fig3a-apv-spares-ltd | tested |
| fig3b-skf-reduces-ltd, fig3b-skf-nimodipine-ltp | tested |
| fig3c-apv-spares-ltp, fig3c-nas-blocks-ltp | tested |
| fig3e-nimodipine-blocks-supralinearity, fig3e-apv-spares-supralinearity | tested |
| fig4a-rectification-increase | tested |
| fig4b-uncaged-dopamine-profile | blocked, data missing |
| fig4c-uncaged-dopamine-hyperpolarizes | tested |
| fig4e-dopamine-2s-ltp, fig4g-dopamine-other-times-no-ltp | tested |
| fig4f-dopamine-2s-reverses-ltd, fig4f-dopamine-other-times-no-effect | blocked, data missing |
| fig5d-theta-stimulation-releases-dopamine | blocked, data missing |
| fig5f-cortical-stimulation-bicuculline, fig5f-apv-reduces-dopamine, fig5f-own-protocol-no-dopamine | tested |
''')
code('''
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.anova import anova_lm

import striatum as st

item = st.Item()
print(f"Figshare {st.DATASET}, version {st.VERSION}, doi:{st.DOI}")
for short, book in item.books.items():
    print(short, st.FILES[short][0], item.md5[short])
    for sheet in book:
        print("    ", sheet.title, sheet.dimensions)
''')
md('''
## Data check

Counts, ranges and units of every variable used, against the paper's description. EPSPs are in
percent of baseline.
''')
code('''
paper_n = {"D1 pre-post": 10, "D2 pre-post": 6, "D1 post-pre": 8, "D2 post-pre": 6, "nimo": 8, "APV": 8, "SKF": 7,
           "SKF+nimo": 7, "SKF+nimo+APV": 4, "SKF+nimo+NAS": 7}
rows = []
for name, (book, sheet, _, _, window) in st.GROUPS.items():
    g = item.group(name)
    rows.append([name, sheet, window, len(g), paper_n.get(name), g.baseline.min(), g.baseline.max(), g.after.min(), g.after.max()])
print(pd.DataFrame(rows, columns=["group", "sheet", "window label", "n", "paper n", "baseline min", "baseline max",
                                  "after min", "after max"]).round(1).to_string(index=False))

print("\\nDopamine uncaging with nimodipine, percent of baseline")
for name in st.UNCAGING:
    x = item.uncaging(name)
    print(f"  {name:8} n = {len(x)}  {x.min():.1f} to {x.max():.1f}")
nl = pd.DataFrame({c: item.values("fig12", "Fig 1e ANOVA", f"{k}2:{k}7") for k, c in
                   zip("BCDE", ["D1 pre-post", "D2 pre-post", "D1 post-pre", "D2 post-pre"])})
print("\\nNonlinearity (ratio, no unit), 6 spines per column\\n", nl.round(3).to_string())
ri = np.array([item.values("fig4", "Fig 4a inward rectification", f"B{r}:I{r}") for r in (5, 6, 7)]).T
print("\\nRectification index, cells x (-2, +2, +4 s)\\n", ri.round(2))
hyper = item.values("fig4", "Sulpiride block", "C2:C10")
sulp = item.values("fig4", "Sulpiride block", "F6:F10")
print("\\nNegative peak after uncaging, mV: control", hyper.round(2), " sulpiride", sulp.round(2))
da = {cond: {mA: (lambda v: v[np.isfinite(v)])(item.values("fig5", "Sheet1", f"C{r}:L{r}")) for mA, r in rows_.items()}
      for cond, rows_ in {"control": {.2: 6, .5: 7, 1: 8, 2: 9, 3: 10}, "bicuculline": {.2: 15, .5: 16, 1: 17, 2: 18, 3: 19},
                          "bicuculline + APV": {.2: 24, .5: 25, 1: 26, 2: 27, 3: 28}}.items()}
print("\\nPeak dopamine, column header", repr(item.raw("fig5", "Sheet1", "C5:C5")[0]), "by condition and current (mA)")
for cond, by in da.items():
    print("  ", cond, {mA: (len(v), round(float(v.min()), 3), round(float(v.max()), 3)) for mA, v in by.items()}, "(n, min, max)")
''','sanity')
md('''
### Which window is 10 to 20 min after pairing

Only the D2 pre-post group is deposited trial by trial after pairing. The cell below finds which run
of trials averages to the per-cell value the authors used. At 0.05 Hz (Methods, Synaptic plasticity) a
trial is 20 s.
''')
code('''
sheet = "D2 pre-post n=6"
used = item.values("fig12", sheet, "B96:B101")
trials = np.array([item.values("fig12", sheet, f"{c}25:{c}87") for c in "ACEGIK"])
fits = sorted((np.abs(np.nanmean(trials[:, a:b], axis=1) - used).max(), a, b) for a in range(63) for b in range(a + 5, 64))
print("trials per cell after pairing:", np.isfinite(trials).sum(1), "of", trials.shape[1])
for err, a, b in fits[:3]:
    print(f"trials {a + 1} to {b} ({a / 3:.1f} to {b / 3:.1f} min): largest difference from the used values {err:.2g}")
''')
md('''
The used values are the mean of trials 32 to 61, 10.3 to 20.3 min into the block, in all six cells. That is
the Methods' window if the block starts when pairing ends. Other sheets call their window "20-30 min
period". The pairing itself takes 10 min, so this fits the same window counted from the start of
pairing. The analysis takes "20-30 min" as the Methods' window on that basis. This is consistent with the
data, not proven for the groups that have no trials.

### Problems in the files

Each cell below shows one problem and is named in the attempt record.
''')
code('''
import striatum as st
item = st.Item()
words = ["nimo", "flash", "dt=", "uEPSP", "spike", "theta", "voltam", "uA", "\\u00b5A"]
for short, book in item.books.items():
    for sheet in book:
        text = [str(c.value) for row in sheet.iter_rows() for c in row if isinstance(c.value, str)]
        print(f"{short:6}{sheet.title:30}", {w: sum(w.lower() in t.lower() for t in text) for w in words
                                              if any(w.lower() in t.lower() for t in text)})
print("Uncaging groups:", {k: len(item.uncaging(k)) for k in st.UNCAGING})
print("Paper, with nimodipine: 5, 4, 7, 4 cells; without: 4, 6, 6, 5 (from its degrees of freedom)")
print("Figure 5 conditions:", [v for v in item.raw("fig5", "Sheet1", "B5:B28") if isinstance(v, str) and v.strip()])
''','finding-missing-data')
code('''
import striatum as st
item = st.Item()
s = "pre-post SKF81297 D1 n=7"
print("SKF:", item.raw("fig3", s, "A9:A9")[0], "|", item.raw("fig3", s, "E12:E12")[0])
print("NAS:", item.raw("fig3", "SKF nimo NAS", "A2:B2"), item.raw("fig3", "SKF nimo NAS", "A7:B7"), item.raw("fig3", "SKF nimo NAS", "B33:C33"))
print("Fig 3d summary, SPSS variable:", item.raw("fig3", "FIg 3D summary", "A41:A41")[0])
for label, x in {"SKF 20-30": item.group("SKF").after, "SKF 18-28": item.group("SKF 18-28").after, "SKF 12-15": item.summary_3d("SKF"),
                 "NAS 15-25": item.group("SKF+nimo+NAS").after, "NAS 11-20": item.group("SKF+nimo+NAS 11-20").after,
                 "NAS 12-15": item.summary_3d("SKF+nimo+NAS"), "control main": item.group("D1 pre-post").after,
                 "control 12-15": item.summary_3d("D1 pre-post")}.items():
    print(f"{label:14} mean change {x.mean() - 100:7.2f}%  n = {len(x)}")
''','finding-windows')
code('''
import striatum as st
item = st.Item()
s12 = lambda name: item.summary_3d(name)
print("Figure 3d tests on the 12-15 min values (left) and on the main windows (right), with the printed t")
for a, b, printed in [("SKF", "D1 pre-post", 3.81), ("nimo", "D1 pre-post", 4.448), ("SKF+nimo", "D1 pre-post", 5.23),
                      ("SKF+nimo", "SKF", 3.34), ("SKF+nimo", "nimo", 2.96), ("SKF+nimo", "SKF+nimo+NAS", 2.23)]:
    x, y = st.between(s12(a), s12(b)), st.between(item.group(a).after, item.group(b).after)
    print(f"{a:9} - {b:13} printed {printed:5}: t({x['df']}) = {x['t']:.3f}, P = {x['p']:.3g} | t({y['df']}) = {y['t']:.3f}, P = {y['p']:.3g}")
''','finding-fig3d-window')
code('''
import numpy as np
import striatum as st
item = st.Item()
control, constant = item.uncaging("control"), item.values("fig4", "fig 4 multiple t-tests", "N2:N8")
print("control cells", control.round(1), " 'basal' column", constant)
printed = {"-2 s": "t(10) = 0.48, P = 0.64", "0 s": "t(9) = 0.58, P = 0.58", "+2 s": "t(12) = 2.16, P = 0.009", "+4 s": "t(9) = 0.46, P = 0.65"}
for k, p in printed.items():
    a, b = st.between(item.uncaging(k), control), st.between(item.uncaging(k), constant)
    print(f"{k:5} paper {p:24} | control t({a['df']}) = {a['t']:.3f}, P = {a['p']:.3g} | seven 100s t({b['df']}) = {b['t']:.3f}, P = {b['p']:.3g}")
x = item.uncaging("+4 s")
print(f"+4 s change {x.mean() - 100:.2f} +/- {st.sem(x):.2f}% (paper prints +4.7 +/- 14.1)")
''','finding-fig4-control')
code('''
import striatum as st
item = st.Item()
a = item.values("fig12", "Fig 1e ANOVA", "B2:B7")
b = item.values("fig3", "Fig 3E nonlinearity", "G3:G8")
print("D1 pre-post nonlinearity, Figure 2c file:", a.round(4))
print("control nonlinearity, Figure 3e file:    ", b.round(4))
print("equal to 4 decimals:", (a.round(4) == b.round(4)).tolist())
''','finding-control-nonlinearity')
code('''
import striatum as st
item = st.Item()
for drug, mv in zip(item.raw("fig4", "Sulpiride block", "D6:D10"), item.raw("fig4", "Sulpiride block", "F6:F10")):
    print(f"label {drug!r:12} negative peak {mv:.3f} mV")
''','finding-sulpiride-labels')
code('''
import numpy as np
import striatum as st
item = st.Item()
print("Fig 3a cells", len(item.group("nimo")), "| Fig 3d summary cells", len(item.summary_3d("nimo")), "| Fig 4 control cells", len(item.uncaging("control")))
print("3a   ", np.sort(item.group("nimo").after).round(1))
print("3d   ", np.sort(item.summary_3d("nimo")).round(1))
print("Fig 4", np.sort(item.uncaging("control")).round(1))
''','finding-nimodipine-groups')
code('''
import numpy as np
import striatum as st
item = st.Item()
names = item.raw("fig3", "SKF nimo APV", "B14:B18"), item.raw("fig3", "SKF nimo APV", "D14:D18")
for name, column, after in zip(names[0], "KLMNO", names[1]):
    x = item.values("fig3", "SKF nimo APV", f"{column}4:{column}21")
    print(name, f"baseline trials {np.isfinite(x).sum()}, mean {np.nanmean(x):.1f}; after pairing: {after!r}")
''','finding-dropped-cell')
code('''
import numpy as np
import striatum as st
item = st.Item()
print("D2 pre-post baseline values per cell:", [int(np.isfinite(item.values("fig12", "D2 pre-post n=6", f"{c}1:{c}15")).sum()) for c in "ACEGIK"])
print("SKF+nimo+APV baseline values per cell:", [int(np.isfinite(item.values("fig3", "SKF nimo APV", f"{c}4:{c}21")).sum()) for c in "KLMNO"])
print("Uncaging +2 s, values per cell:", [int(np.isfinite(item.values("fig4", "Fig 4 ANOVA", f"{c}4:{c}15")).sum()) for c in "ABCDEFG"], "after,",
      [int(np.isfinite(item.values("fig4", "Fig 4 ANOVA", f"{c}4:{c}15")).sum()) for c in "IJKLMNO"], "basal")
block = [np.nanmean(item.values("fig12", "D1 post-pre n=8", f"{c}21:{c}36")) for c in "BDFHJKLM"]
print("D1 post-pre, mean of the unlabelled 16 rows:", np.round(block, 1))
print("D1 post-pre, listed baseline:               ", item.group("D1 post-pre").baseline.round(1).tolist())
print("Ten baseline minutes at 0.05 Hz would be 30 values")
''','finding-baseline-trials')
code('''
import striatum as st
item = st.Item()
print("SKF        ", item.raw("fig3", "pre-post SKF81297 D1 n=7", "B2:H2"))
print("SKF+nimo   ", item.raw("fig3", "pre-post nimo SKF D1", "B13:B19"))
print("SKF+nimo+APV", item.raw("fig3", "SKF nimo APV", "B14:B18"))
print("SKF+nimo+NAS", item.raw("fig3", "SKF nimo NAS", "B27:H27"))
for book, sheet in [("fig12", "Fig 1e ANOVA"), ("fig3", "FIg 3D summary"), ("fig4", "Fig 4a inward rectification")]:
    print(sheet, "| labels inside:", [v for v in item.raw(book, sheet, "A1:A14") if isinstance(v, str) and "fig" in v.lower()])
''','finding-identifiers')
md('''
What these cells show:

- **Missing.** Uncaging is deposited for one set of groups only, with 5, 4, 7 and 4 cells, the paper's
  numbers with nimodipine. The Figure 4f groups are absent. So are the calcium signals behind the
  nonlinearity ratios, the voltammetry of uncaged dopamine and the theta stimulation.
- **Windows.** The files average over 20-30, 18-28, 15-25, 12-15 and 11-20 min, with no time origin. The
  printed SKF mean is the 18-28 min one. The Figure 3d tests are on 12-15 min values.
- **Figure 4e and 4g tests.** The printed degrees of freedom and P values are those of a test against seven
  constants of 100, not against the six control cells. For +2 s the printed t (2.16) is the one against the
  control cells and the printed P (0.009) the one against the constants. The +4 s mean is -4.7, printed as 4.7.
- **Smaller points.** Two of six control nonlinearities differ between two files, the five sulpiride cells
  carry different labels, the nimodipine groups have 8, 9 and 6 cells, one cell has a baseline and no result,
  and no file names the animals.
''')
md('''
## Figure 1c: spike-timing-dependent plasticity

The claims file prefers the paired t-test on EPSPs in mV (O1 a). The item holds no mV, so the test is run on
the deposited percentages, each cell's baseline average against its average after pairing.
''')
def sec(title, claim, quote, codes, result):
    md(f"### {title}\n\n> {quote}"); code(codes, *[f"claim:{c}" for c in claim]); md(result)
sec("D1 pre-post",["fig1c-d1-prepost-ltd"],"Pre-post pairing causes spike-timing-dependent long-term depression of EPSPs in D1 MSNs (-32.3 +/- 4.6%, n = 10).",
'st.report(item.group("D1 pre-post"), -32.3, 4.6)',
"**Result: reproduced.** The change is -32.28 +/- 4.61%, and EPSPs are smaller after pairing under both runnable readings (t(9) = -6.49, P = 0.00011; against 100%, P = 6.3e-05). All ten cells are depressed.")
sec("D2 pre-post",["fig1c-d2-prepost-no-change"],"Pre-post pairing does not cause significant depression in D2 MSNs (-12.8 +/- 7.4%, n = 6, P = 0.13).",
'st.report(item.group("D2 pre-post"), -12.8, 7.4)',
"**Result: reproduced.** The change is -12.81 +/- 7.41% and the paired test does not find it (t(5) = -1.82, P = 0.128). The 95% interval of the difference, -32.06 to 5.45, includes a depression as large as in D1 cells.")
sec("D1 post-pre",["fig1c-d1-postpre-no-change"],"Post-pre pairing induces no change of EPSPs in D1 MSNs (-3.9 +/- 13.7%, n = 8, P = 0.76).",
'st.report(item.group("D1 post-pre"), -3.9, 13.7)',
"**Result: reproduced.** The change is -3.91 +/- 13.70% (t(7) = -0.32, P = 0.756). One cell rises by 86% and the 95% interval, -34.66 to 26.32, is wide.")
sec("D2 post-pre",["fig1c-d2-postpre-no-change"],"Post-pre pairing induces no change of EPSPs in D2 MSNs (-3.8 +/- 9.8%, n = 6, P = 0.57).",
'st.report(item.group("D2 post-pre"), -3.8, 9.8)',
"**Result: reproduced.** The change is -3.84 +/- 9.79% (t(5) = -0.61, P = 0.569), with a 95% interval of -29.41 to 18.14.")
md("## Figure 2: spine calcium")
sec("Nonlinearity",["fig2c-nonlinearity-anova"],"The nonlinearity of the pre-post calcium increase in D1 MSNs is greater than that of post-pre pairing in D1 or D2 MSNs and of pre-post pairing in D2 MSNs (two-way ANOVA, F(1,20) = 20.17, P = 0.00022).",
'''
long = nl.melt(var_name="group", value_name="ratio")
long[["cell", "order"]] = long["group"].str.split(" ", expand=True)
model = smf.ols("ratio ~ C(cell, Sum) * C(order, Sum)", long).fit()
print(pd.DataFrame({"mean": nl.mean(), "sem": nl.sem(), "spines above 1": (nl > 1).sum()}).round(3).to_string())
table = anova_lm(model, typ=3).drop(index="Intercept")
table.index = ["(b) cell type", "(c) pairing order", "(a) interaction", "residual"]
print(table.round(5).to_string())
print("\\nLSD comparisons of D1 pre-post with the other groups (pooled error, 20 df)")
se = np.sqrt(model.mse_resid * 2 / 6)
for other in nl.columns[1:]:
    d = nl["D1 pre-post"].mean() - nl[other].mean()
    print(f"  {other:12} difference {d:.3f}  t(20) = {d / se:.2f}  P = {2 * stats.t.sf(abs(d / se), 20):.2g}")
''',
"**Result: reproduced.** D1 pre-post has the highest mean (1.249, against 0.996, 0.779 and 0.952). The interaction gives F(1,20) = 20.17, P = 0.00022, which is the printed test. Pairing order also has a main effect (F = 29.47) and cell type does not (F = 0.70). All three LSD comparisons have P below 0.001. The calcium signals of Figure 2b are not deposited, so those claims stay blocked; the ratios alone are above 1 in 6 of 6 D1 spines with pre-post pairing and in none with post-pre pairing.")
md("## Figure 3a: nimodipine and APV")
sec("Nimodipine",["fig3a-nimodipine-blocks-ltd"],"The L-type calcium channel antagonist nimodipine blocks t-LTD in D1 MSNs (-4.2 +/- 7.1%, P = 0.74), a significant difference from control (P = 0.00035).",
'''
g, control = item.group("nimo"), item.group("D1 pre-post")
st.report(g, -4.2, 7.1)
print(st.line("(ii) nimodipine (8) - control (10)", st.between(st.change(g), st.change(control))))
print(st.line("     same, after / own baseline", st.between(st.change_ratio(g), st.change_ratio(control))))
nine = item.summary_3d("nimo")
print(f"\\n9-cell group, 12-15 min: change {nine.mean() - 100:.2f} +/- {st.sem(nine):.2f}%")
print(st.line("     against 100%", st.against_100(nine)))
print(st.line("(ii) nimodipine (9) - control (10)", st.between(nine, item.summary_3d("D1 pre-post"))))
''',
"**Result: reproduced.** With nimodipine the change is -4.15 +/- 7.11% (paired P = 0.742), less negative than control (difference 28.12 points, t(16) = 3.44, P = 0.0033). The nine-cell group of the Figure 3d sheet gives the same conclusion (t(17) = 4.448, P = 0.00035, the printed values), on a 12-15 min window.")
sec("APV",["fig3a-apv-spares-ltd"],"The NMDA receptor antagonist APV does not block t-LTD in D1 MSNs (-24.8 +/- 4.3%, n = 8, P = 0.00066).",
'st.report(item.group("APV"), -24.8, 4.3)',
"**Result: reproduced.** The change is -24.79 +/- 4.35% (t(7) = -5.81, P = 0.00066; against 100%, P = 0.00074), and all eight cells are depressed.")
md("## Figure 3b: the D1 agonist SKF 81297")
sec("SKF 81297 alone",["fig3b-skf-reduces-ltd"],"The D1 agonist SKF 81297 applied during pre-post pairing reduces t-LTD relative to control (-12.1 +/- 3.1%, n = 7, P = 0.002) but does not turn it into potentiation.",
'''
control = item.group("D1 pre-post")
print("Main window, 20-30 min"); st.report(item.group("SKF"), -12.1, 3.1)
print(st.line("SKF - control", st.between(st.change(item.group("SKF")), st.change(control))))
print(st.line("same, after / own baseline", st.between(st.change_ratio(item.group("SKF")), st.change_ratio(control))))
print("\\nVariant, 18-28 min"); st.report(item.group("SKF 18-28"), -12.1, 3.1)
print(st.line("SKF - control (main window)", st.between(st.change(item.group("SKF 18-28")), st.change(control))))
print(st.line("SKF - control (as pasted beside it)", st.between(item.group("SKF 18-28").after, item.values("fig3", "pre-post SKF81297 D1 n=7", "H13:H22"))))
x = item.summary_3d("SKF")
print(f"\\nVariant, 12-15 min: change {x.mean() - 100:.2f} +/- {st.sem(x):.2f}%, within tolerance {st.within(x.mean() - 100, -12.1, 3.1)}")
print(st.line("SKF - control", st.between(x, item.summary_3d("D1 pre-post"))))
''',
"**Result: partially reproduced, on an assumption.** SKF cells are less depressed than control in every window (20-30 min: 16.07 points, t(15) = 2.57, P = 0.021; 18-28 min: P = 0.0049; 12-15 min: P = 0.0017), and their mean stays below zero. In the window taken as the Methods' (20-30 min in the sheet) the change is -16.21 +/- 3.42%, outside -12.1 +/- 3.1. The printed value is the 18-28 min average (-12.06 +/- 3.15%). With that window, or with 12-15 min (-10.73%), the claim would be reproduced.")
sec("SKF 81297 with nimodipine",["fig3b-skf-nimodipine-ltp"],"With t-LTD blocked by nimodipine, pre-post pairing in the presence of SKF 81297 causes t-LTP in D1 MSNs (+53.2 +/- 17.1%, n = 7, P = 0.016), greater than control, SKF alone and nimodipine alone.",
'''
g = item.group("SKF+nimo")
st.report(g, 53.2, 17.1)
for other in ["D1 pre-post", "SKF", "SKF 18-28", "nimo"]:
    o = item.group(other)
    print(st.line(f"SKF+nimo - {other}", st.between(st.change(g), st.change(o))))
    print(st.line("   after / own baseline", st.between(st.change_ratio(g), st.change_ratio(o))))
x = item.summary_3d("SKF+nimo")
print(f"\\n12-15 min window: change {x.mean() - 100:.2f} +/- {st.sem(x):.2f}%")
for other in ["D1 pre-post", "SKF", "nimo"]:
    print(st.line(f"SKF+nimo - {other} (12-15 min)", st.between(x, item.summary_3d(other))))
names = item.raw("fig3", "pre-post nimo SKF D1", "B13:B19")
print("\\nBy cell name (no animal is given):", dict(zip(names, st.change(g).round(1).tolist())))
''',
"**Result: reproduced.** The change is +53.23 +/- 17.15% (paired t(6) = 3.31, P = 0.016), all seven cells are potentiated, and the group exceeds control (P = 4.8e-05), SKF alone (P = 0.0019) and nimodipine alone (P = 0.0064). The three comparisons also hold after dividing by each cell's own baseline and in the 12-15 min window.")
md("## Figure 3c: APV and NAS")
sec("APV",["fig3c-apv-spares-ltp"],"The NMDA receptor antagonist APV does not block the t-LTP seen with SKF 81297 and nimodipine (+70.2 +/- 56.2%, n = 4, P = 0.73 against the group without APV).",
'''
g, ref = item.group("SKF+nimo+APV"), item.group("SKF+nimo")
st.report(g, 70.2, 56.2)
print(st.line("with APV - without", st.between(st.change(g), st.change(ref))))
print(st.line("same, after / own baseline", st.between(st.change_ratio(g), st.change_ratio(ref))))
print(st.line("same, 12-15 min", st.between(item.summary_3d("SKF+nimo+APV"), item.summary_3d("SKF+nimo"))))
c = st.change(g)
print(f"change without the largest cell: {np.delete(c, c.argmax()).mean():.2f}% (3 cells)")
''',
"**Result: reproduced.** With APV the change is +70.23 +/- 56.18%, not different from the group without it (t(9) = 0.36, P = 0.725). This is weak evidence that APV has no effect. The interval of the difference runs from -88.92 to 122.92 points, one of four cells rises by 236%, the other three average 15.09%, and the group is not itself significantly potentiated (P = 0.31).")
sec("NAS",["fig3c-nas-blocks-ltp"],"The Ca2+-permeable AMPA receptor antagonist NAS blocks the t-LTP seen with SKF 81297 and nimodipine (16.0 +/- 12.0%, n = 7, P = 0.23), a significant difference from the group without NAS (P = 0.046).",
'''
ref = item.group("SKF+nimo")
for name in ["SKF+nimo+NAS", "SKF+nimo+NAS 11-20"]:
    g = item.group(name)
    print("Window", st.GROUPS[name][4]); st.report(g, 16.0, 12.0)
    d = (g.after - g.baseline).to_numpy()
    print(f"change (after - own baseline): {d.mean():.2f} +/- {st.sem(d):.2f}%, within tolerance {st.within(d.mean(), 16.0, 12.0)}")
    print(st.line("without NAS - with NAS", st.between(st.change(ref), st.change(g))))
    print(st.line("same, after / own baseline", st.between(st.change_ratio(ref), st.change_ratio(g))))
    print(st.line("same, after - own baseline", st.between(ref.after - ref.baseline, d)), "\\n")
x, y = item.summary_3d("SKF+nimo+NAS"), item.summary_3d("SKF+nimo")
print(f"12-15 min: change with NAS {x.mean() - 100:.2f}%, within tolerance {st.within(x.mean() - 100, 16.0, 12.0)}")
print(st.line("against 100%", st.against_100(x)))
print(st.line("without NAS - with NAS, 12-15 min", st.between(y, x)))
''',
"**Result: partially reproduced.** Part (i) holds: with NAS there is no significant potentiation (change +19.50 +/- 11.21%, or 16.02 +/- 11.97% as the paper computes it, after minus own baseline; paired P = 0.229). Part (ii) does not: the group is not significantly below the one without NAS (difference 33.73 points, t(12) = 1.65, P = 0.126; other normalisations P = 0.058 and 0.071; 11-20 min window P = 0.067). The printed P = 0.046 comes from the 12-15 min values (t(12) = 2.23), where the change with NAS is 2.37%, outside the tolerance of the printed mean. The outcome is the same in every window.")
md("## Figure 3e: nonlinearity with nimodipine and APV")
sec("Nimodipine",["fig3e-nimodipine-blocks-supralinearity"],"Nimodipine blocks the supralinear spine calcium increase with pre-post pairing in D1 MSNs (nonlinearity 1.25 +/- 0.05 in control, 1.03 +/- 0.07 with nimodipine, P = 0.026).",
'''
ctl, nim, apv = (item.values("fig3", "Fig 3E nonlinearity", r) for r in ("G3:G8", "H3:H9", "I3:I8"))
for name, x, e, t in [("control", ctl, 1.25, .05), ("nimodipine", nim, 1.03, .07)]:
    print(f"{name:11} {x.mean():.3f} +/- {st.sem(x):.3f}  n = {len(x)}  above 1: {(x > 1).sum()}  within tolerance {st.within(x.mean(), e, t)}")
print(st.line("nimodipine - control", st.between(nim, ctl)))
print(st.line("nimodipine - Figure 2c file's D1 pre-post", st.between(nim, nl["D1 pre-post"])))
''',
"**Result: reproduced.** Nonlinearity is 1.253 +/- 0.047 in control and 1.030 +/- 0.069 with nimodipine (t(11) = -2.56, P = 0.026). The control values of the Figure 2c file give P = 0.026 as well. Four of seven spines are still above 1 with nimodipine.")
sec("APV",["fig3e-apv-spares-supralinearity"],"APV does not block the supralinear spine calcium increase with pre-post pairing in D1 MSNs (nonlinearity 1.36 +/- 0.09, n = 6, P = 0.34 against control).",
'''
print(f"APV {apv.mean():.3f} +/- {st.sem(apv):.3f}  n = {len(apv)}  above 1: {(apv > 1).sum()}  within tolerance {st.within(apv.mean(), 1.36, .09)}")
print(st.line("APV - control", st.between(apv, ctl)))
print(st.line("APV - Figure 2c file's D1 pre-post", st.between(apv, nl["D1 pre-post"])))
''',
"**Result: reproduced.** Nonlinearity with APV is 1.357 +/- 0.091, above 1 in all six spines and not different from control (t(10) = 1.01, P = 0.337).")
md("## Figure 4a: rectification index")
sec("Increase at 2 s and 4 s",["fig4a-rectification-increase"],"The inward rectification index of EPSCs in D1 MSNs increases at 2 s (122.2% of baseline) and 4 s (109.7%) after pre-post stimulation.",
'''
norm = ri / ri[:, :1] * 100
for j, (when, e, t) in enumerate([("+2 s", 122.2, 11.1), ("+4 s", 109.7, 2.4)], 1):
    x = norm[:, j]
    print(f"{when}: {x.mean():.2f}% of baseline, SD {x.std(ddof=1):.2f}, SEM {st.sem(x):.2f}, cells raised {(x > 100).sum()} of 8, within tolerance {st.within(x.mean(), e, t)}")
for label, x in [("(b) absolute index", ri), ("(a) normalized index", norm)]:
    multi, uni = st.rm_anova(x)
    print(f"\\n{label}")
    print(f"  (c) multivariate F{multi['df']} = {multi['F']:.2f}, P = {multi['p']:.3g};  (d) univariate F{uni['df']} = {uni['F']:.2f}, P = {uni['p']:.3g}")
    for j, when in [(1, "+2 s"), (2, "+4 s")]:
        r = stats.ttest_rel(x[:, j], x[:, 0])
        print(f"  LSD {when} against baseline: t({r.df}) = {r.statistic:.2f}, P = {r.pvalue:.3g}")
''',
"**Result: reproduced.** The index is 122.17% of baseline at +2 s and 109.69% at +4 s. On the absolute index the multivariate test gives F(2,6) = 18.39, P = 0.0028, and both comparisons are significant (P = 0.040 and 0.0045), as printed. The +2 s increase is less secure than +4 s. It is present in 6 of 8 cells, and on the normalized index, the one plotted, it is not significant (P = 0.087), while +4 s is (P = 0.0051).")
md("## Figure 4c: uncaged dopamine on dopamine neurons")
sec("Hyperpolarization and sulpiride",["fig4c-uncaged-dopamine-hyperpolarizes"],"Uncaged dopamine hyperpolarizes dopamine neurons of the substantia nigra (-14.8 +/- 2.0 mV, n = 9), and the D2 receptor antagonist sulpiride blocks this (-0.22 +/- 0.54 mV, n = 5, P = 0.00019).",
'''
for name, x, e, t in [("control", hyper, -14.8, 2.0), ("sulpiride", sulp, -.22, .54)]:
    print(f"{name:10} {x.mean():.3f} +/- {st.sem(x):.3f} mV  n = {len(x)}  {x.min():.2f} to {x.max():.2f}  within tolerance {st.within(x.mean(), e, t)}")
print(st.line("control - sulpiride", st.between(hyper, sulp)))
print(st.line("without the cell labelled sul/sch", st.between(hyper, sulp[:4])))
''',
"**Result: reproduced.** The negative peak is -14.78 +/- 1.99 mV in control and -0.216 +/- 0.539 mV with sulpiride (t(12) = -5.30, P = 0.00019). The sheet labels the sulpiride cells 1uM, 100nM, two without a label, and sul/sch, where the paper gives 0.5 uM. Without the last cell the difference remains (P = 0.00063).")
md("## Figure 4e and 4g: dopamine uncaged with nimodipine")
sec("Uncaging at +2 s",["fig4e-dopamine-2s-ltp"],"With t-LTD blocked by nimodipine, dopamine uncaged 2 s after pre-post activity causes t-LTP in D1 MSNs (27.2 +/- 8.81%, n = 7), a significant difference from the nimodipine control without uncaging.",
'''
x, control = item.uncaging("+2 s"), item.uncaging("control")
print(f"+2 s: change {x.mean() - 100:.2f} +/- {st.sem(x):.2f}%  n = {len(x)}  per cell {(x - 100).round(1).tolist()}  within tolerance {st.within(x.mean() - 100, 27.2, 8.81)}")
print(f"control: change {control.mean() - 100:.2f} +/- {st.sem(control):.2f}%  n = {len(control)}")
r = st.between(x, control)
print(st.line("+2 s - control of the Figure 4 file (6 cells)", r), f" one-sided P = {r['p'] / 2:.3g}")
print(st.line("+2 s - Figure 3a nimodipine cells (8)", st.between(x, item.group("nimo").after)))
print(st.line("+2 s - Figure 3d nimodipine cells (9, 12-15 min)", st.between(x, item.summary_3d("nimo"))))
print(st.line("+2 s against 100% (within cell)", st.against_100(x)))
print(st.line("control against 100%", st.against_100(control)))
print("printed: t(12) = 2.16, P = 0.009")
''',
"**Result: partially reproduced, on an assumption.** The change is +27.19 +/- 8.81%, in 6 of 7 cells, and it is above the control group deposited with the figure (+1.31%) by 25.88 points, but the test does not reach 0.05 (t(11) = 2.16, two-sided P = 0.054). The printed t is this one. The printed P = 0.009 with 12 degrees of freedom comes from the test against seven constants of 100 (cell `finding-fig4-control`). Against the eight nimodipine cells of Figure 3a the difference is significant (P = 0.015), and the claim would be reproduced. The change is also significant within cells (P = 0.022).")
sec("Uncaging at other times",["fig4g-dopamine-other-times-no-ltp"],"With nimodipine, dopamine uncaged at -2 s (-8.2%), 0 s (6.0%) or +4 s (4.7%) from pre-post activity causes no t-LTP relative to the nimodipine control (P = 0.64, 0.58 and 0.65).",
'''
for when, e, t in [("-2 s", -8.2, 20.4), ("0 s", 6.0, 15.2), ("+4 s", 4.7, 14.1)]:
    x = item.uncaging(when)
    print(f"{when}: change {x.mean() - 100:.2f} +/- {st.sem(x):.2f}%  n = {len(x)}  paper {e} +/- {t}  within tolerance {st.within(x.mean() - 100, e, t)}")
    print(st.line("   - control of the Figure 4 file (6 cells)", st.between(x, control)))
    print(st.line("   - Figure 3a nimodipine cells (8)", st.between(x, item.group("nimo").after)))
print("\\n+2 s against the other times (not tested in the paper)")
for when in ["-2 s", "0 s", "+4 s"]:
    print(st.line(f"   +2 s - {when}", st.between(item.uncaging("+2 s"), item.uncaging(when))))
''',
"**Result: reproduced.** None of the three times differs from control (P = 0.65, 0.75 and 0.69; against the Figure 3a cells 0.83, 0.49 and 0.97), and the means are within tolerance. The +4 s mean is -4.74%, where the paper prints +4.7%. Groups of 4 and 5 cells leave wide intervals, and +2 s does not differ significantly from any of the other times directly (P = 0.11, 0.23 and 0.066).")
md("The figure shows the EPSP change of every plasticity group used above, one dot per cell with the group mean as a bar.")
code('''
groups = {n: st.change(item.group(n)) for n in ["D1 pre-post", "D2 pre-post", "D1 post-pre", "D2 post-pre", "nimo", "APV", "SKF",
                                                "SKF+nimo", "SKF+nimo+APV", "SKF+nimo+NAS"]}
groups |= {f"nimo, DA {k}" if k != "control" else "nimo, no DA": item.uncaging(k) - 100 for k in ["control", "-2 s", "0 s", "+2 s", "+4 s"]}
fig, ax = plt.subplots(figsize=(8, 5.5), facecolor="#fcfcfb")
ax.set_facecolor("#fcfcfb")
for y, (name, x) in enumerate(groups.items()):
    ax.scatter(x, np.full(len(x), y) + np.linspace(-.18, .18, len(x)), s=36, color="#2a78d6", edgecolor="#fcfcfb", linewidth=1, zorder=3)
    ax.plot([x.mean()] * 2, [y - .32, y + .32], color="#0b0b0b", lw=2, zorder=4)
ax.axvline(0, color="#c3c2b7", lw=1)
ax.set_yticks(range(len(groups)), [f"{n} (n = {len(x)})" for n, x in groups.items()])
ax.invert_yaxis()
ax.set_xlabel("Change in EPSP after pairing (% of baseline)")
ax.set_title("EPSP change per cell and group mean", loc="left")
ax.spines[["top", "right", "left"]].set_visible(False)
ax.tick_params(length=0)
ax.grid(axis="x", color="#e1e0d9", lw=.6)
ax.set_axisbelow(True)
fig.tight_layout()
plt.show()
every = np.concatenate(list(groups.values()))
print(f"range of plotted values {every.min():.1f} to {every.max():.1f}%; axis {ax.get_xlim()[0]:.0f} to {ax.get_xlim()[1]:.0f}, no point outside")
''')
md('''
## Figure 5f: dopamine release by cortical stimulation

The unit is one recording. The sheet heads the values "DA (µM)"; they are converted to nM. How the peaks were
obtained from the voltammograms cannot be checked, as no traces are deposited.
''')
sec("Bicuculline",["fig5f-cortical-stimulation-bicuculline"],"Cortical stimulation in bicuculline, as used by Pawlak & Kerr (2008), induces dopamine release in the striatum (peak 11.6 +/- 9.2 nM at 0.5 mA, n = 7).",
'''
nM = {cond: {mA: v * 1000 for mA, v in by.items()} for cond, by in da.items()}
print(pd.DataFrame([[cond, mA, len(v), v.mean(), st.sem(v), (v > 0).sum()] for cond, by in nM.items() for mA, v in by.items()],
                   columns=["condition", "mA", "n", "mean nM", "SEM", "recordings above 0"]).round(2).to_string(index=False))
bic = nM["bicuculline"][.5]
print("bicuculline, 0.5 mA:", bic.round(1), "within tolerance", st.within(bic.mean(), 11.6, 9.2))
''',
"**Result: reproduced.** The mean peak at 0.5 mA is 11.63 +/- 9.24 nM over 7 recordings. The release is in 2 of the 7 (16.0 and 65.4 nM); the other five are zero.")
sec("APV",["fig5f-apv-reduces-dopamine"],"APV reduces the dopamine release evoked by cortical stimulation in bicuculline by 53.3% (to 5.4 +/- 5.4 nM, n = 7).",
'''
apv5 = nM["bicuculline + APV"][.5]
red = 100 * (1 - apv5.mean() / bic.mean())
print("bicuculline + APV, 0.5 mA:", apv5.round(1), f"mean {apv5.mean():.2f} +/- {st.sem(apv5):.2f}, within tolerance", st.within(apv5.mean(), 5.4, 5.4))
print(f"(a) reduction of the group means {red:.1f}%, within tolerance {st.within(red, 53.3, 5.33)}")
some = bic > 0
own = 100 * (1 - apv5[some] / bic[some])
print(f"(b) if the columns are the same recordings, own reductions where bicuculline is above 0: {own.round(1)}, mean {own.mean():.1f}%, within tolerance {st.within(own.mean(), 53.3, 5.33)}")
print(st.line("bicuculline - with APV", st.between(bic, apv5)))
for mA in (1, 2, 3):
    a, b = nM["bicuculline"][mA], nM["bicuculline + APV"][mA]
    print(f"reduction at {mA} mA: {100 * (1 - b.mean() / a.mean()):.1f}%")
''',
"**Result: reproduced.** The mean in APV is 5.43 +/- 5.43 nM and the group means fall by 53.3% (reading a). The evidence is thin: one of 7 recordings has release in APV against 2 of 7 without it, and the difference is not significant (P = 0.57). The paper reports no test. The reduction is smaller at higher currents (26.2% at 1 mA, 6.2% at 2 mA, none at 3 mA).")
sec("The paper's own protocol",["fig5f-own-protocol-no-dopamine"],"No dopamine release is detected with the cortical stimulation used in the paper's own plasticity experiments (0.01 to 0.5 mA, 0.2 ms, no bicuculline).",
'''
for mA, v in nM["control"].items():
    inside = "in the protocol's range" if mA <= .5 else "above the protocol's range"
    print(f"control, {mA} mA ({inside}): {v.round(1)}  (a) all zero: {bool((v == 0).all())}  mean {v.mean():.1f} +/- {st.sem(v):.1f} nM")
''',
"**Result: reproduced.** Without bicuculline the peak is zero in all 4 recordings at 0.2 and at 0.5 mA, the two currents deposited within the protocol's range of 0.01 to 0.5 mA (reading a). Release appears from 2 mA. With bicuculline 5 of 7 recordings at 0.5 mA are also zero, so four zeros do not exclude rare release.")
md('''
## Summary

| Claim | Outcome |
|---|---|
| D1 pre-post pairing depresses EPSPs (Figure 1c) | Reproduced |
| D2 pre-post, no significant depression (Figure 1c) | Reproduced |
| D1 post-pre, no change (Figure 1c) | Reproduced |
| D2 post-pre, no change (Figure 1c) | Reproduced |
| Supralinear calcium in D1 spines (Figure 2b) | Blocked: data missing |
| No supralinear calcium in D2 spines (Figure 2b) | Blocked: data missing |
| Nonlinearity ANOVA (Figure 2c) | Reproduced |
| Nimodipine blocks t-LTD (Figure 3a) | Reproduced |
| APV does not block t-LTD (Figure 3a) | Reproduced |
| SKF 81297 reduces t-LTD (Figure 3b) | Partially reproduced, on an assumption |
| SKF 81297 with nimodipine gives t-LTP (Figure 3b) | Reproduced |
| APV does not block t-LTP (Figure 3c) | Reproduced |
| NAS blocks t-LTP (Figure 3c) | Partially reproduced |
| Nimodipine blocks supralinear calcium (Figure 3e) | Reproduced |
| APV does not block supralinear calcium (Figure 3e) | Reproduced |
| Rectification index rises at 2 and 4 s (Figure 4a) | Reproduced |
| Concentration profile of uncaged dopamine (Figure 4b) | Blocked: data missing |
| Uncaged dopamine hyperpolarizes dopamine neurons (Figure 4c) | Reproduced |
| Dopamine at +2 s gives t-LTP with nimodipine (Figure 4e) | Partially reproduced, on an assumption |
| Dopamine at +2 s abolishes t-LTD (Figure 4f) | Blocked: data missing |
| Dopamine at other times, no effect (Figure 4f) | Blocked: data missing |
| Dopamine at other times, no t-LTP with nimodipine (Figure 4g) | Reproduced |
| Theta stimulation releases dopamine (Figure 5d) | Blocked: data missing |
| Cortical stimulation in bicuculline releases dopamine (Figure 5f) | Reproduced |
| APV reduces that release (Figure 5f) | Reproduced |
| No release with the paper's own protocol (Figure 5f) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**Differences from the paper's method.**

- The files give EPSPs as percent of baseline, so no test on mV could be run. The paired tests on the
  percentages give the paper's printed t values.
- One window is used where the files allow it, the one matching the Methods (10 to 20 min after pairing,
  "20-30 min" in the sheets). The paper's SKF mean and Figure 3d tests use other windows.
- For Figure 4e and 4g the reference is the control group in the same file (6 cells). The printed degrees of
  freedom and P values belong to a comparison with seven constants of 100.
- No animal is named in the files, so results could not be broken down by animal.

**About the dataset.** The per-cell values give nearly every printed mean, SEM and t. Four sets of
measurements are not in it: uncaging without nimodipine (Figure 4f), the calcium signals (Figure 2b), the
voltammetry of uncaged dopamine (Figure 4b) and the theta stimulation (Figure 5d). The averaging windows
differ between sheets without a stated time origin.
''')
PY
. $TMPDIR/v/e/bin/activate && python $TMPDIR/v/build.py $TMPDIR/v/content.py reproduce_shindou_2018.ipynb
cd ../..; deactivate; python tools/entry.py lock entries/shindou-2018 2>&1 | tail -3; time python tools/entry.py all entries/shindou-2018 2>&1 | tail -20
```

```
wrote shindou-2018/requirements.lock.txt (Python 3.13, with hashes)
Installed kernelspec registry-shindou-2018 in executed/shindou-2018/.venv/share/jupyter/kernels/registry-shindou-2018
0 error(s)
pass  reproduce_shindou_2018.ipynb  (66 s)

real	1m15.720s
user	0m16.421s
sys	0m2.123s
```

**Agent**

The run passes. Each finding cell downloads all four workbooks again, which is most of the 66 s, so I'll make loading lazy and cached. I'm also comparing the conclusions with the printed numbers.

**Agent calls Bash**

```bash
cat > $TMPDIR/v/show.py <<'E'
import nbformat,base64,sys
n=nbformat.read('executed/shindou-2018/reproduce_shindou_2018.ipynb',4)
for c in n.cells:
    if c.cell_type=='code':
        print('#####',c.metadata.get('tags'))
        for o in c.outputs:
            if o.output_type=='stream': print(o.text)
            elif 'data' in o and 'image/png' in o.data: open(sys.argv[1],'wb').write(base64.b64decode(o.data['image/png'])); print('[png]')
E
python $TMPDIR/v/show.py $TMPDIR/v/fig.png > $TMPDIR/v/out.txt; wc -c $TMPDIR/v/out.txt; head -c 29000 $TMPDIR/v/out.txt
```

```
28217 /tmp/claude-1001/v/out.txt
##### None
Figshare 6121766, version 1, doi:10.6084/m9.figshare.6121766.v1
fig12 data analysis for Fig1 and Fig2.xlsx 9bee8157cad1dc6c2b36de8911520365
     D1 pre-post n=10 A1:AC76
     D2 pre-post n=6 A1:BK118
     D1 post-pre n=8 A1:M61
     D2 post-pre n=6 A1:J31
     Fig 1e ANOVA A1:L102
fig3 data analysis for Fig3.xlsx 055b28a6e26f6e3be2ec61a52be0e997
     pre-post nimo D1 n=8 A1:L34
     pre-post APV D1 n=8 A1:L36
     pre-post SKF81297 D1 n=7 A1:K88
     pre-post nimo SKF D1 A1:J37
     SKF nimo APV A1:O65
     SKF nimo NAS A1:J59
     FIg 3D summary A1:AA92
     Fig 3E nonlinearity A1:K66
fig4 data analysis for Fig4.xlsx 2792f4c7d4c4be1cfee81cc1f4ee4054
     Fig 4a inward rectification A1:L182
[... 417 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/fig.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd entries/shindou-2018 && python - <<'E'
import os,re
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert a in s,(p,a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('striatum.py',[
('import hashlib\nimport io','import functools\nimport hashlib\nimport io'),
('''class Item:
    """The four workbooks, read into memory from Figshare."""

    def __init__(self):
        self.books, self.md5 = {}, {}
        for short, (name, file_id, md5) in FILES.items():
            with fsspec.open(f"https://ndownloader.figshare.com/files/{file_id}", block_size=2**20) as f:
                data = f.read()
            self.md5[short] = hashlib.md5(data).hexdigest()
            if self.md5[short] != md5:
                raise ValueError(f"{name}: MD5 {self.md5[short]} is not the version's {md5}")
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                self.books[short] = openpyxl.load_workbook(io.BytesIO(data), data_only=True)
''','''@functools.cache
def workbook(short):
    """One workbook, streamed into memory the first time it is asked for; stops if its MD5 is not the version's."""
    name, file_id, md5 = FILES[short]
    with fsspec.open(f"https://ndownloader.figshare.com/files/{file_id}", block_size=2**20) as f:
        data = f.read()
    found = hashlib.md5(data).hexdigest()
    if found != md5:
        raise ValueError(f"{name}: MD5 {found} is not the version's {md5}")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # openpyxl warns of a formatting extension it does not keep
        return openpyxl.load_workbook(io.BytesIO(data), data_only=True)


class Item:
    """The four workbooks; each is read from Figshare when first used."""
'''),
('self.books[book][sheet][cells]','workbook(book)[sheet][cells]'),
])
c=os.environ['TMPDIR']+'/v/content.py'
s=open(c).read()
s=re.sub(r'^(- )?\*\*(?!Result)([^*]+)\*\*',lambda m:(m[1] or '')+m[2],s,flags=re.M)
open(c,'w').write(s)
sub(c,[
('for short, book in item.books.items():\n    print(short, st.FILES[short][0], item.md5[short])\n    for sheet in book:',
 'for short, (name, _, md5) in st.FILES.items():\n    book = st.workbook(short)  # stops if the MD5 differs\n    print(short, name, md5)\n    for sheet in book:'),
('for short, book in item.books.items():\n    for sheet in book:','for short in st.FILES:\n    for sheet in st.workbook(short):'),
('words = ["nimo", "flash", "dt=", "uEPSP", "spike", "theta", "voltam", "uA", "\\\\u00b5A"]','words = ["flash", "caged", "dt=", "uEPSP", "theta", "voltam", "nonlinearity"]'),
('fits = sorted((np.abs(np.nanmean(trials[:, a:b], axis=1) - used).max(), a, b) for a in range(63) for b in range(a + 5, 64))',
 'fits = sorted((np.abs(np.nanmean(trials[:, a:b], axis=1) - used).max(), a, b) for a in range(63) for b in range(a + 5, 64)\n              if np.isfinite(trials[:, a:b]).any(1).all())'),
('import numpy as np\nimport striatum as st\nitem = st.Item()\ncontrol, constant','import warnings\nimport numpy as np\nimport striatum as st\nwarnings.filterwarnings("ignore", message="Precision loss")  # the constant column has no variance\nitem = st.Item()\ncontrol, constant'),
('0.996, 0.779 and 0.952','0.996, 0.778 and 0.952'),('All three LSD comparisons have P below 0.001.','All three LSD comparisons have P below 0.002.'),
('against 100%, P = 0.00074','against 100%, P = 0.00073'),('P = 0.11, 0.23 and 0.066','P = 0.11, 0.23 and 0.073'),
('difference remains (P = 0.00063)','difference remains (P = 0.00053)'),('t(16) = 3.44, P = 0.0033)','t(16) = 3.44, P = 0.00335)'),
('"**Result: partially reproduced.** Part (i)','"**Result: partially reproduced, on an assumption.** Part (i)'),
('other normalisations P = 0.058 and 0.071; 11-20 min window P = 0.067). The printed P = 0.046 comes from the 12-15 min values (t(12) = 2.23), where the change with NAS is 2.37%, outside the tolerance of the printed mean. The outcome is the same in every window.',
 'relative to own baseline P = 0.058 and 0.071). The printed mean and paired test are from this window, 15-25 min. The printed P = 0.046 is from the 12-15 min values (t(12) = 2.23), where the change with NAS is 2.37%, outside the tolerance of the printed mean. The sheet also gives an 11-20 min window. There the difference has P = 0.067 on the deposited percentages, but P = 0.034 and 0.038 relative to each cell\'s own baseline, with means within tolerance, and the claim would be reproduced. The outcome is taken from the window of the printed mean and the deposited percentages.'),
('| NAS blocks t-LTP (Figure 3c) | Partially reproduced |','| NAS blocks t-LTP (Figure 3c) | Partially reproduced, on an assumption |'),
('"20-30 min" in the sheets). The paper\'s SKF mean and Figure 3d tests use other windows.','"20-30 min" in the sheets). The paper\'s SKF mean and Figure 3d tests use other windows, and the NAS\n  group has none labelled 20-30 min, so the 15-25 min window of its printed mean is used.'),
('print("Paper, with nimodipine: 5, 4, 7, 4 cells; without: 4, 6, 6, 5 (from its degrees of freedom)")','print("Paper, cells at -2, 0, +2, +4 s: with nimodipine 5, 4, 7, 4; without it 4, 6, 6, 5 (from its degrees of freedom)")'),
])
print(re.findall(r'\*\*(?!Result)[^*\n]{1,40}',open(c).read()))
E
cat > README.md <<'E'
# Shindou, Shindou, Watanabe & Wickens (2018) from FIGSHARE:6121766

Tests the findings of [Shindou et al. (2018)](https://doi.org/10.1111/ejn.13921) on
[Figshare 6121766, version 1](https://doi.org/10.6084/m9.figshare.6121766.v1), four Excel workbooks
with per-cell values for Figures 1 to 5.

| Claim | Outcome |
|---|---|
| Pre-post pairing depresses EPSPs in D1 cells, not significantly in D2 cells; post-pre pairing changes neither (Figure 1c, four claims) | Reproduced |
| Nonlinearity of spine calcium is highest for D1 pre-post pairing (Figure 2c) | Reproduced |
| Nimodipine blocks t-LTD and APV does not (Figure 3a, two claims) | Reproduced |
| SKF 81297 reduces t-LTD (Figure 3b) | Partially reproduced, on an assumption |
| SKF 81297 with nimodipine gives t-LTP (Figure 3b) | Reproduced |
| APV does not block t-LTP (Figure 3c) | Reproduced |
| NAS blocks t-LTP (Figure 3c) | Partially reproduced, on an assumption |
| Nimodipine blocks supralinear calcium and APV does not (Figure 3e, two claims) | Reproduced |
| Rectification index rises at 2 and 4 s (Figure 4a) | Reproduced |
| Uncaged dopamine hyperpolarizes dopamine neurons, blocked by sulpiride (Figure 4c) | Reproduced |
| With nimodipine, dopamine at +2 s gives t-LTP (Figure 4e) | Partially reproduced, on an assumption |
| With nimodipine, dopamine at other times gives no t-LTP (Figure 4g) | Reproduced |
| Dopamine release by cortical stimulation in bicuculline, its reduction by APV, and none with the paper's protocol (Figure 5f, three claims) | Reproduced |
| Calcium signals (Figure 2b, two claims), uncaged dopamine profile (Figure 4b), uncaging without nimodipine (Figure 4f, two claims), theta stimulation (Figure 5d) | Blocked: data missing |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: file MD5s, the number of cells in every group against the paper, the ranges
and units of every variable, the averaging window of the one group deposited trial by trial, and
which data give each printed statistic. The attempt record, with the reasons, the differences from
the paper's method and the problems found, is
[`attempts/shindou-2018-01.yaml`](../../attempts/shindou-2018-01.yaml).

- `reproduce_shindou_2018.ipynb`: the analysis. It takes about a minute.
- `striatum.py`: streams the workbooks, names where each group's per-cell values are, and has the
  tests. Other notebooks on this item can import it.
E
. $TMPDIR/v/e/bin/activate; python $TMPDIR/v/build.py $TMPDIR/v/content.py reproduce_shindou_2018.ipynb
cat > ../../attempts/shindou-2018-01.yaml <<'E'
schema_version: 3
id: shindou-2018-01
datasets:
- archive: figshare
  id: "6121766"
  version: "1"
  doi: 10.6084/m9.figshare.6121766.v1
  relation: primary
paper: doi:10.1111/ejn.13921
date: 2026-12-26
entry: shindou-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/51907678615
outcomes:
- claim: fig1c-d1-prepost-ltd
  outcome: reproduced
  measured: -32.28
  notes: Change -32.28 +/- 4.61%, n = 10, all cells depressed. Paired t(9) = 6.49, P = 0.00011, the printed
    values; against 100%, P = 6.3e-05.
  deviations: &pct
  - EPSPs are deposited as percent of baseline only, so the paired test runs on each cell's normalised baseline
    average against its average after pairing, not on mV (O1 a). This gives the paper's printed t, so it is
    the test the paper ran. O1 b is shown.
- claim: fig1c-d2-prepost-no-change
  outcome: reproduced
  measured: -12.81
  notes: Change -12.81 +/- 7.41%, n = 6, paired t(5) = 1.82, P = 0.128 (against 100%, P = 0.144). The 95% interval
    of the difference, -32.06 to 5.45 points, includes a depression as large as in D1 cells.
  deviations: *pct
- claim: fig1c-d1-postpre-no-change
  outcome: reproduced
  measured: -3.91
  notes: Change -3.91 +/- 13.70%, n = 8, paired t(7) = 0.32, P = 0.756 (against 100%, P = 0.784). One cell rises by
    86%; the 95% interval is -34.66 to 26.32 points.
  deviations: *pct
- claim: fig1c-d2-postpre-no-change
  outcome: reproduced
  measured: -3.84
  notes: Change -3.84 +/- 9.79%, n = 6, paired t(5) = 0.61, P = 0.569 (against 100%, P = 0.711). The 95% interval is
    -29.41 to 18.14 points.
  deviations: *pct
- claim: fig2b-d1-supralinear-calcium
  outcome: blocked
  blocked_by: data_missing
  notes: The calcium signals for uEPSP, spikes and each pairing order are not in the item, only the ratio of the
    pairing signal to their sum. By that ratio, 6 of 6 D1 spines are above 1 with pre-post pairing (mean 1.249) and
    none with post-pre pairing (0.778), which agrees with the claim's pattern, but the four signals cannot be tested.
- claim: fig2b-d2-no-supralinear-calcium
  outcome: blocked
  blocked_by: data_missing
  notes: Only the ratios are in the item (see fig2b-d1-supralinear-calcium). Their means in D2 spines are 0.996 with
    pre-post and 0.952 with post-pre pairing, with 3 and 4 of 6 spines above 1.
- claim: fig2c-nonlinearity-anova
  outcome: reproduced
  notes: Means are D1 pre-post 1.249, D2 pre-post 0.996, D1 post-pre 0.778 and D2 post-pre 0.952. The interaction gives
    F(1,20) = 20.17, P = 0.00022, so it is the printed test. Pairing order F = 29.47, P = 2.6e-05; cell type F = 0.70,
    P = 0.41. LSD comparisons of D1 pre-post with the other groups have P of 0.0012 or less.
  deviations:
  - Nonlinearity is taken as deposited. The signals it is computed from are not in the item, so the ratio's
    definition could not be checked.
- claim: fig3a-nimodipine-blocks-ltd
  outcome: reproduced
  measured: -4.15
  notes: Change -4.15 +/- 7.11%, n = 8, paired t(7) = 0.34, P = 0.742. Against control the difference is 28.12 points,
    t(16) = 3.44, P = 0.00335. The nine cells of the Figure 3d sheet, averaged over 12-15 min, give -0.15% and the
    printed t(17) = 4.448, P = 0.00035. Both groupings give the same outcome.
  deviations: &pctwin
  - EPSPs are deposited as percent of baseline only. The paired test runs on the percentages, as the paper's did
    (its printed t is matched), and the test on changes in mV (O2 b) could not be run.
  - The Methods average "over the interval from 10 to 20 min after the end of the pairing period". The block labelled
    "20-30 min" is taken as this window, counted from the start of the 10 min pairing. The D2 pre-post trials support
    this; their used values are the mean of 10.3 to 20.3 min after pairing. The D1 pre-post and SKF with nimodipine
    sheets do not label their window.
- claim: fig3a-apv-spares-ltd
  outcome: reproduced
  measured: -24.79
  notes: Change -24.79 +/- 4.35%, n = 8, all cells depressed. Paired t(7) = 5.81, P = 0.00066; against 100%, P = 0.00073.
  deviations: *pct
- claim: fig3b-skf-reduces-ltd
  outcome: partially_reproduced
  assumed: true
  measured: -16.21
  notes: >-
    In the 20-30 min window the change is -16.21 +/- 3.42%, n = 7, outside the tolerance (-15.2 to -9.0). It is less
    negative than control by 16.07 points, t(15) = 2.57, P = 0.021, and stays below zero. The printed mean is that of
    the 18-28 min window (-12.06 +/- 3.15%, P = 0.0049 against control) and the printed t(15) = 3.81 that of the 12-15
    min window (-10.73%, P = 0.0017). Under either of these the claim would be reproduced. Question for the paper's
    authors. The Methods give one window, 10 to 20 min after pairing. Why was the SKF group averaged over 18-28 min,
    and from when are the sheets' times counted? It was assumed that they count from the start of pairing.
  deviations: &assumedwin
  - Assumed that "20-30 min" in the sheet is the Methods' window, "from 10 to 20 min after the end of the pairing
    period", because pairing lasts 10 min and the D2 pre-post trials used are those 10.3 to 20.3 min after pairing.
    The 18-28 and 12-15 min windows are shown and give a different outcome.
  - EPSPs are deposited as percent of baseline only, so the test on changes in mV (O2 b) could not be run.
- claim: fig3b-skf-nimodipine-ltp
  outcome: reproduced
  measured: 53.23
  notes: Change +53.23 +/- 17.15%, n = 7, all cells potentiated, paired t(6) = 3.31, P = 0.016. It exceeds control
    (P = 4.8e-05), SKF alone (P = 0.0019) and nimodipine alone with 8 cells (P = 0.0064). On the 12-15 min values the
    three tests give the printed t values (5.23, 3.34, 2.96), the last with 9 nimodipine cells.
  deviations: *pctwin
- claim: fig3c-apv-spares-ltp
  outcome: reproduced
  measured: 70.23
  notes: Change +70.23 +/- 56.18%, n = 4, against the group without APV t(9) = 0.36, P = 0.725. This is weak evidence of
    no effect. The 95% interval of the difference is -88.92 to 122.92 points, one cell rises by 236% and the other three
    average 15.09%, and the group is not itself significantly potentiated (paired P = 0.31).
  deviations:
  - EPSPs are deposited as percent of baseline only, so the variant on changes in mV (O2 b) could not be run.
  - The sheet lists a fifth cell with a baseline and no value after pairing; it is left out, as in the paper's n of 4.
- claim: fig3c-nas-blocks-ltp
  outcome: partially_reproduced
  assumed: true
  measured: 19.5
  notes: >-
    Part (i) holds. The change with NAS is 19.50 +/- 11.21%, or 16.02 +/- 11.97% as the paper computes it for this group
    (after minus own baseline), paired t(6) = 1.34, P = 0.229. Part (ii) does not. The group is below the one without
    NAS by 33.73 points, t(12) = 1.65, P = 0.126 (relative to own baseline P = 0.058, as a difference from it P = 0.071).
    The printed t(12) = 2.23, P = 0.046 is from the 12-15 min values, where the change with NAS is 2.37%, outside
    tolerance. In the sheet's third window, 11-20 min, part (ii) has P = 0.067 on the deposited percentages but P = 0.034
    and 0.038 relative to own baseline, and the claim would be reproduced. Question for the paper's authors. Which
    window of the NAS sheet is 10 to 20 min after pairing, and is the group test meant to use it?
  deviations:
  - The sheet has no window labelled 20-30 min. Assumed the 15-25 min window (920-1500 sec), as it gives the printed
    mean and paired t, against the SKF with nimodipine group's one deposited average. The 11-20 and 12-15 min windows
    are shown.
  - The change is taken on the deposited percentages (after minus 100), as the paper's means are for the other groups;
    changes relative to each cell's own baseline are shown.
  - EPSPs are deposited as percent of baseline only, so the test on changes in mV (O2 b) could not be run.
- claim: fig3e-nimodipine-blocks-supralinearity
  outcome: reproduced
  measured: [1.253, 1.03]
  notes: Control 1.253 +/- 0.047 (n = 6), nimodipine 1.030 +/- 0.069 (n = 7), t(11) = 2.56, P = 0.026. Four of seven spines
    with nimodipine are still above 1.
  deviations: &ctl3e
  - The control group is the one deposited with Figure 3e. It holds the Figure 2c spines, with two of six values slightly
    different; the Figure 2c values give the same outcome.
- claim: fig3e-apv-spares-supralinearity
  outcome: reproduced
  measured: 1.357
  notes: APV 1.357 +/- 0.091 (n = 6, all above 1) against control, t(10) = 1.01, P = 0.337. The 95% interval of the
    difference is -0.13 to 0.33.
  deviations: *ctl3e
- claim: fig4a-rectification-increase
  outcome: reproduced
  measured: [122.17, 109.69]
  notes: The printed spreads (31.5 and 6.8) are standard deviations; the SEMs are 11.13 and 2.41. The printed tests are on
    the absolute index, multivariate F(2,6) = 18.39, P = 0.0028, LSD P = 0.040 at +2 s and 0.0045 at +4 s. On the
    normalized index F(2,6) = 10.22, P = 0.012, and +2 s is not significant (P = 0.087) while +4 s is (P = 0.0051). The
    index rises in 6 of 8 cells at +2 s and 8 of 8 at +4 s. The univariate ANOVA gives P = 0.045 on the absolute and
    0.098 on the normalized index.
  deviations:
  - The index is taken as deposited; the EPSCs at -80 and +40 mV are not in the item.
  - The paper does not say that the tests use the absolute index and the figure the normalized one. Both are run; the
    criterion accepts either, and only the absolute index meets it.
- claim: fig4b-uncaged-dopamine-profile
  outcome: blocked
  blocked_by: data_missing
  notes: No voltammetry of uncaged dopamine, trace or value, is in the item. The Figure 4 workbook goes from the
    rectification index to the sulpiride test and the uncaging plasticity.
- claim: fig4c-uncaged-dopamine-hyperpolarizes
  outcome: reproduced
  measured: [-14.778, -0.216]
  notes: Control -14.78 +/- 1.99 mV (n = 9), sulpiride -0.216 +/- 0.539 mV (n = 5), t(12) = 5.30, P = 0.00019. Without the
    cell labelled sul/sch, P = 0.00053.
  deviations:
  - The amplitude is the deposited "nega peak(mV)" of each cell; the traces are not in the item.
- claim: fig4e-dopamine-2s-ltp
  outcome: partially_reproduced
  assumed: true
  measured: 27.19
  notes: >-
    Change +27.19 +/- 8.81%, n = 7, raised in 6 cells. It is above the control group of the Figure 4 file (+1.31%, n = 6) by
    25.88 points, but t(11) = 2.16 has a two-sided P of 0.054 (one-sided 0.027). The printed t is this one. The printed
    P = 0.009 with 12 degrees of freedom is that of a test against seven constants of 100, t(12) = 3.09. Against the 8
    nimodipine cells of Figure 3a the difference is significant, t(13) = 2.80, P = 0.015, and the claim would be
    reproduced; within cells it is also significant, t(6) = 3.09, P = 0.022. Question for the paper's authors. Which cells
    are the nimodipine control of Figure 4e and 4g, and was the printed P meant to be against them?
  deviations:
  - Assumed that the control is the group headed "control" and "no flash" in the Figure 4 file, because the paper compares
    with "control conditions (no uncaging)" and the printed t of 2.16 is the test against it. The other reading, the 8
    cells of Figure 3a, is shown and gives a different outcome.
  - The printed t(12) = 2.16 and P = 0.009 disagree with each other; neither the group size nor the P is matched here.
  - EPSPs are deposited as percent of baseline only, so the test on changes in mV (O2 b) could not be run.
- claim: fig4f-dopamine-2s-reverses-ltd
  outcome: blocked
  blocked_by: data_missing
  notes: The only uncaging groups in the item have 5, 4, 7 and 4 cells and the printed means of the nimodipine
    experiment. The groups without nimodipine (6 cells at +2 s by the degrees of freedom) are absent. The authors'
    response in the supplement calls Figure 4f an additional experiment presented in the revision, and the sheet names
    follow an earlier figure numbering, so the files may predate it.
- claim: fig4f-dopamine-other-times-no-effect
  outcome: blocked
  blocked_by: data_missing
  notes: The uncaging groups without nimodipine are not in the item (see fig4f-dopamine-2s-reverses-ltd).
- claim: fig4g-dopamine-other-times-no-ltp
  outcome: reproduced
  measured: [-8.15, 6.32, -4.74]
  notes: Against the 6 control cells of the Figure 4 file, P = 0.65 at -2 s, 0.75 at 0 s and 0.69 at +4 s; against the 8 cells
    of Figure 3a, 0.83, 0.49 and 0.97. The +4 s mean is -4.74%, printed as +4.7%, and is within the wide tolerance. The
    printed P values are those against seven constants of 100. +2 s does not differ significantly from the other times
    directly (P = 0.11, 0.23 and 0.073).
  deviations:
  - The control group is the one in the Figure 4 file (6 cells), where the paper's degrees of freedom imply 7. The Figure 3a
    cells give the same outcome.
  - EPSPs are deposited as percent of baseline only, so the variant on changes in mV (O2 b) could not be run.
- claim: fig5d-theta-stimulation-releases-dopamine
  outcome: blocked
  blocked_by: data_missing
  notes: The Figure 5 workbook holds only the cortical stimulation of Figure 5f, at 0.2 to 3 mA in control, bicuculline and
    bicuculline with APV. No theta stimulation values are in the item.
- claim: fig5f-cortical-stimulation-bicuculline
  outcome: reproduced
  measured: 11.63
  notes: Mean peak 11.63 +/- 9.24 nM at 0.5 mA, n = 7. Two of the seven recordings show release (16.0 and 65.4 nM); the other
    five are zero.
  deviations: &peaks
  - Peak concentrations are taken as deposited; the voltammograms are not in the item, so the principal components
    regression could not be repeated.
- claim: fig5f-apv-reduces-dopamine
  outcome: reproduced
  measured: [5.43, 53.3]
  notes: Mean in APV 5.43 +/- 5.43 nM and a 53.3% fall of the group means (reading a). If the columns are the same
    recordings, the two with release in bicuculline fall by 100 and 41.9%, mean 70.9% (reading b, outside tolerance). One of
    7 recordings has release in APV and 2 of 7 without it, and the difference is not significant (P = 0.57). At 1, 2 and 3 mA
    the group means fall by 26.2, 6.2 and -2.1%.
  deviations:
  - Peak concentrations are taken as deposited; the voltammograms are not in the item.
  - Reading (a) matches and (b) does not; the file does not say whether the same recordings were used in both conditions.
- claim: fig5f-own-protocol-no-dopamine
  outcome: reproduced
  notes: Peak dopamine is zero in all 4 control recordings at 0.2 mA and at 0.5 mA (reading a), the two currents deposited
    within the protocol's range of 0.01 to 0.5 mA. It is also zero at 1 mA and appears at 2 mA (3 of 4). With bicuculline 5 of
    7 recordings at 0.5 mA are zero too, so four zeros do not exclude rare release.
  deviations: *peaks
findings:
- kind: data_missing
  severity: major
  statement: Four sets of the paper's measurements are not in the item. They are the dopamine uncaging experiment without
    nimodipine (Figure 4f), the calcium signals behind the nonlinearity ratios (Figure 2b), the voltammetry of uncaged
    dopamine (Figure 4b) and the theta stimulation (Figure 5d). Six of the paper's findings cannot be tested.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-missing-data
- kind: metadata_insufficient
  severity: major
  statement: The EPSP after pairing is averaged over windows that differ between sheets (20-30, 18-28, 15-25, 12-15 and 11-20
    min), some sheets give no window, and none says from when the times count. The SKF 81297 group changes by -16.21, -12.06
    or -10.73% and the NAS group by 19.50, 12.47 or 2.37% depending on the window.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-windows
- kind: paper_inconsistency
  statement: The Methods give one averaging window, 10 to 20 min after pairing. The deposited values show that the
    printed SKF 81297 mean is from an 18-28 min window where the other groups use 20-30 min, the NAS mean from 15-25 min, and
    all six group tests of the Figure 3d legend from 12-15 min, with nine nimodipine cells where the text has eight. In the
    windows of the printed means the NAS comparison is not significant (P = 0.126, printed 0.046).
  notebook: reproduce_shindou_2018.ipynb
  output: finding-fig3d-window
- kind: paper_inconsistency
  statement: The P values and degrees of freedom printed for Figure 4e and 4g are those of tests against a column of seven
    constants of 100, which has no variance, and not against the nimodipine control group. The deposited control group has 6
    cells; against it the +2 s group has t(11) = 2.16, P = 0.054, where the paper prints t(12) = 2.16, P = 0.009.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-fig4-control
- kind: paper_inconsistency
  statement: The change with dopamine uncaged at +4 s with nimodipine is -4.74 +/- 14.12% in the item and printed as 4.7 +/-
    14.1%, without the minus sign.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-fig4-control
- kind: methods_unavailable
  statement: Questions for the paper's authors. (1) From when are the window times in the sheets counted, why was the SKF 81297
    group averaged over 18-28 min, and which window of the NAS sheet is 10 to 20 min after pairing? (2) Which cells are the
    nimodipine control of Figure 4e and 4g, the 6 in the Figure 4 file or others, and was the P of 0.009 meant to be against
    them? Three outcomes rest on the choices made here (fig3b-skf-reduces-ltd, fig3c-nas-blocks-ltp, fig4e-dopamine-2s-ltp).
- kind: metadata_insufficient
  severity: minor
  statement: EPSP amplitudes are given only as percent of baseline, with no values in mV, and the normalisation is not
    described. The baseline averages listed per cell are near 100 but range from 81.2 to 117.7, so a change taken from 100
    differs from one taken from the cell's own baseline.
  notebook: reproduce_shindou_2018.ipynb
  output: sanity
- kind: metadata_insufficient
  severity: minor
  statement: The baselines deposited value by value hold 14 to 18 values per cell, and 12 in the uncaging experiment, where 10 min
    at 0.05 Hz would be 30. The files do not say what one value is. A block of 16 unlabelled values per cell in the D1 post-pre
    sheet averages close to, but not equal to, the baselines listed for those cells.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-baseline-trials
- kind: other
  about: data
  severity: minor
  statement: The same six D1 spines appear as pre-post nonlinearity in the Figure 2 sheet and as the control of Figure 3e, and two
    of the six values differ (1.3182 against 1.3622, and 1.1381 against 1.1208). The files do not say why.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-control-nonlinearity
- kind: other
  about: data
  severity: minor
  statement: The five sulpiride cells are labelled 1uM, 100nM, sul/sch and, for two, nothing, where the paper gives one sulpiride
    concentration of 0.5 uM. The last label suggests a second drug.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-sulpiride-labels
- kind: identifier_missing
  severity: minor
  statement: No file names the animals, and only four of the plasticity groups name their cells, so results cannot be broken down
    by animal and cells cannot be matched between sheets. The nimodipine group has 8, 9 and 6 cells in three sheets with
    no way to tell which are shared. One cell name is malformed (0.1213MS716).
  notebook: reproduce_shindou_2018.ipynb
  output: finding-identifiers
- kind: selection_undocumented
  about: data
  severity: minor
  statement: The SKF 81297, nimodipine and APV sheet lists a fifth cell, 251013MS710, with 18 baseline values and no value after
    pairing. The paper reports 4 cells and the file does not say why this one was left out.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-dropped-cell
- kind: metadata_error
  severity: minor
  statement: Labels inside the sheets follow an earlier figure numbering. "Fig 1e" is the published Figure 2c, "fig 2D" is Figure 3d
    and "Fig3 a" is Figure 4a.
  notebook: reproduce_shindou_2018.ipynb
  output: finding-identifiers
E
cd ../..; deactivate; time python tools/entry.py all entries/shindou-2018 2>&1 | tail; python $TMPDIR/v/show.py $TMPDIR/v/fig.png > $TMPDIR/v/out2.txt; diff $TMPDIR/v/out.txt $TMPDIR/v/out2.txt; python tools/entry.py handover entries/shindou-2018; git status --short | head; grep -rnEi "rather|—" entries/shindou-2018/{README.md,striatum.py,entry.yaml,*.ipynb} attempts/shindou-2018-01.yaml; date -u
```

```
['** The change is -32.28 +/- 4.61%, and EPS', '** The change is -12.81 +/- 7.41% and the ', '** The change is -3.91 +/- 13.70% (t(7) = ', '** The change is -3.84 +/- 9.79% (t(5) = -', '** D1 pre-post has the highest mean (1.249', '** With nimodipine the change is -4.15 +/-', '** The change is -24.79 +/- 4.35% (t(7) = ', '** SKF cells are less depressed than contr', '** The change is +53.23 +/- 17.15% (paired', '** With APV the change is +70.23 +/- 56.18', '** Part (i) holds: with NAS there is no si', '** Nonlinearity is 1.253 +/- 0.047 in cont', '** Nonlinearity with APV is 1.357 +/- 0.09', '** The index is 122.17% of baseline at +2 ', '** The negative peak is -14.78 +/- 1.99 mV', '** The change is +27.19 +/- 8.81%, in 6 of', '** None of the three times differs from co', '** The mean peak at 0.5 mA is 11.63 +/- 9.', '** The mean in APV is 5.43 +/- 5.43 nM and', '** Without bicuculline the peak is zero in']
error: attempts/shindou-2018-01.yaml: claim 'fig3e-nimodipine-blocks-supralinearity' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/shindou-2018-01.yaml: claim 'fig3e-apv-spares-supralinearity' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/shindou-2018-01.yaml: claim 'fig4a-rectification-increase' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/shindou-2018-01.yaml: claim 'fig4c-uncaged-dopamine-hyperpolarizes' is 'reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/shindou-2018-01.yaml: claim 'fig4e-dopamine-2s-ltp' is 'partially_reproduced' and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)
error: attempts/shindou-2018-01.yaml: claim 'fig4g-dopamine-other-times-no-ltp' is 'reproduced' and names no notebook; give the notebook th
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import re
p='attempts/shindou-2018-01.yaml'; s=open(p).read()
s=re.sub(r"(- claim: (\S+)\n  outcome: (?:partially_)?reproduced\n)",r"\1  notebook: reproduce_shindou_2018.ipynb\n  output: claim:\2\n",s)
blocks={m[1]:m[2] for m in re.finditer(r"  deviations: &(\w+)\n((?:  - .*\n|    .*\n)+)",s)}
s=re.sub(r"  deviations: &\w+\n","  deviations:\n",s)
s=re.sub(r"  deviations: \*(\w+)\n",lambda m:"  deviations:\n"+blocks[m[1]],s)
open(p,'w').write(s)
E
grep -n "[&*][a-z]" attempts/shindou-2018-01.yaml | head
time python tools/entry.py all entries/shindou-2018 2>&1 | tail
python $TMPDIR/v/show.py $TMPDIR/v/fig.png > $TMPDIR/v/out2.txt; diff $TMPDIR/v/out.txt $TMPDIR/v/out2.txt; python tools/entry.py handover entries/shindou-2018; ls executed/shindou-2018/handover; git status --short entries attempts claims questions; python -c "
import yaml,collections;d=yaml.safe_load(open('attempts/shindou-2018-01.yaml'));print(collections.Counter(o['outcome'] for o in d['outcomes']),len(d['outcomes']))"; date -u
```

```
Installed kernelspec registry-shindou-2018 in executed/shindou-2018/.venv/share/jupyter/kernels/registry-shindou-2018
0 error(s)
pass  reproduce_shindou_2018.ipynb  (12 s)

real	0m21.261s
user	0m14.819s
sys	0m1.940s
2a3
> 
8a10
> 
17a20
> 
22a26
> 
81,83d84
< /tmp/claude-1001/ipykernel_79/1591092343.py:4: RuntimeWarning: Mean of empty slice
<   fits = sorted((np.abs(np.nanmean(trials[:, a:b], axis=1) - used).max(), a, b) for a in range(63) for b in range(a + 5, 64))
< 
89c90
[... 41 more lines not kept]
```

**Agent**

The attempt is finished: of 26 claims, 17 are reproduced, 3 partially reproduced and 6 blocked. The entry's checks pass with 0 errors, it runs from a clean environment, and the handover package is built. Nothing is committed, and I have not verified my own work.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| fig1c-d1-prepost-ltd | reproduced | -32.28%, P = 0.00011 |
| fig1c-d2-prepost-no-change | reproduced | -12.81%, P = 0.128 |
| fig1c-d1-postpre-no-change | reproduced | -3.91%, P = 0.756 |
| fig1c-d2-postpre-no-change | reproduced | -3.84%, P = 0.569 |
| fig2b-d1-supralinear-calcium | blocked, data_missing | only ratios deposited |
| fig2b-d2-no-supralinear-calcium | blocked, data_missing | only ratios deposited |
| fig2c-nonlinearity-anova | reproduced | interaction F(1,20) = 20.17 |
| fig3a-nimodipine-blocks-ltd | reproduced | -4.15%; against control P = 0.00335 |
| fig3a-apv-spares-ltd | reproduced | -24.79%, P = 0.00066 |
| fig3b-skf-reduces-ltd | partially reproduced, assumed | -16.21% (paper -12.1); against control P = 0.021 |
| fig3b-skf-nimodipine-ltp | reproduced | +53.23%, P = 0.016 |
| fig3c-apv-spares-ltp | reproduced | +70.23%, P = 0.725, n = 4 |
| fig3c-nas-blocks-ltp | partially reproduced, assumed | no potentiation with NAS, but group test P = 0.126 |
| fig3e-nimodipine-blocks-supralinearity | reproduced | 1.253 against 1.030, P = 0.026 |
| fig3e-apv-spares-supralinearity | reproduced | 1.357, P = 0.337 |
| fig4a-rectification-increase | reproduced | 122.17% and 109.69% |
| fig4b-uncaged-dopamine-profile | blocked, data_missing | |
| fig4c-uncaged-dopamine-hyperpolarizes | reproduced | -14.78 against -0.216 mV |
| fig4e-dopamine-2s-ltp | partially reproduced, assumed | +27.19%, but P = 0.054 against control |
| fig4f-dopamine-2s-reverses-ltd | blocked, data_missing | |
| fig4f-dopamine-other-times-no-effect | blocked, data_missing | |
| fig4g-dopamine-other-times-no-ltp | reproduced | P = 0.65, 0.75, 0.69 |
| fig5d-theta-stimulation-releases-dopamine | blocked, data_missing | |
| fig5f-cortical-stimulation-bicuculline | reproduced | 11.63 nM, release in 2 of 7 recordings |
| fig5f-apv-reduces-dopamine | reproduced | 53.3% reduction |
| fig5f-own-protocol-no-dopamine | reproduced | zero in 4 of 4 recordings at 0.2 and 0.5 mA |

## 2. What was found

**Dataset**
- **Contents:** four workbooks hold per-cell values with the authors' SPSS output pasted beside them. Nearly every printed mean and test can be traced to specific cells.
- **Missing:** uncaging without nimodipine (Figure 4f), the calcium signals (2b), the voltammetry of uncaged dopamine (4b) and the theta stimulation (5d).
- **Averaging windows:** they differ between sheets, with no stated time origin.
- **Smaller problems:**
  - EPSPs are given only as percent of baseline.
  - No animals are named.
  - The sulpiride cells carry mixed labels.
  - Two of the six Figure 3e control values differ from the same spines in the Figure 2 sheet.

**Paper**
- **Figure 4e and 4g:** the printed P values and degrees of freedom come from tests against seven constants of 100, not the six control cells.
- **Figure 3d legend:** all six tests use a 12-15 min window, not the Methods' 10 to 20 min after pairing.
- **Figure 4g, +4 s:** the mean is -4.74% in the files but printed as +4.7%.

**Assumptions.** Each of these three outcomes would become "reproduced" under another reading shown in the notebook.
- **SKF:** "20-30 min" in the sheet is the Methods' window, counted from the start of pairing. The one group deposited trial by trial supports this.
- **NAS:** the 15-25 min window is used, because it gives the printed mean.
- **Figure 4e:** the control is the six-cell group in the Figure 4 file.

**Questions for the paper's authors**
1. From when are the window times counted, why was SKF averaged over 18-28 min, and which NAS window matches the Methods?
2. Which cells are the nimodipine control for Figures 4e and 4g, and was P = 0.009 meant to be against them?

I asked a reader no questions.

## 3. Protocol points

1. **Dataset settles a method:** the protocol does not say what to do when the dataset itself shows which test the paper ran. The claims file prefers tests in mV, but only percentages exist and they give the printed t. I recorded this as a deviation, not an assumption.
2. **Printed value from a different method:** there is no rule for a printed value that comes from a method other than the one in the Methods. I followed the criterion and showed the paper's actual choice as a variant.
3. **Pasted author statistics:** the protocol does not cover these. I used them only to trace where a printed number came from.
4. **Seven constants as a control:** the protocol has no category for a published test of this kind. I used `paper_inconsistency`.
5. **Mixed findings:** the window problem concerns both the data and the paper, so I recorded it as two findings.
6. **`finding-` cells:** "loads only what it needs" sits awkwardly with a shared loader. I made the loader read each workbook once, when first needed.
7. **Notebook and cell for tested claims:** the checker requires both for every tested claim, but the protocol's list of record fields does not say so.
8. **Embedded pictures:** the workbooks contain some that could not be opened without writing to disk. I looked at them only as coarse in-memory renderings and took no values from them.

## 4. Runtime and failures

- **Runtime:** the notebook takes 12 s, and the whole run took under 30 minutes.
- **Failures:** the first record failed the check because outcomes lacked their notebook and cell. That is fixed.
- **Other entries:** while looking up the Figshare id format I opened `entry.yaml` and `requirements.in` of `andreassen-2022`. I read no other attempt records, apart from the Fouke example you named, and no pilot notes.

## End of run

33 turns, 11 minutes, $4.05 at API prices, result: success.
