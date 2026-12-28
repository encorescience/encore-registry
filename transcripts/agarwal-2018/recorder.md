# agarwal-2018 · recorder · run 52037187984

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py agarwal-2018; ls transcripts/agarwal-2018 summaries; wc -c transcripts/agarwal-2018/* attempts/agarwal-2018-01.yaml claims/agarwal-2018.yaml; head -c 2500 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (51.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ccc4fd6d-8426-49b8-8697-6703a93ff4a4/tool-results/b8kbdojd8.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/agarwal-2018-01.yaml; grep -n -B8 -A25 'SPARC:159"' targets/dandisets.json
```

```
<persisted-output>
Output too large (51.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ccc4fd6d-8426-49b8-8697-6703a93ff4a4/tool-results/baa0rmy4j.txt

Preview (first 2KB):
schema_version: 3
id: agarwal-2018-01
datasets:
- archive: sparc
  id: '159'
  version: '1'
  doi: 10.26275/ek1m-xqw1
  relation: primary
paper: doi:10.3389/fphar.2018.00332
date: '2026-12-26'
entry: agarwal-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/agarwal-2018.yaml"
}
```

```
1	# Claims for Agarwal, Gratwohl, Cozad, Yang, Clancy & Harvey (2018), Frontiers in Pharmacology,
2	# doi:10.3389/fphar.2018.00332, "Compartmentalized cAMP Signaling Associated With Lipid Raft and
3	# Non-raft Membrane Domains in Adult Ventricular Myocytes", tested on SPARC:159.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read. The open access full text from Europe PMC (PMC5925456, JATS flattened, in
8	# paper/10.3389-fphar.2018.00332.txt): main text, Materials and Methods, legends, and the supplement
9	# (Data_Sheet_1.pdf, Supplementary Figures 1 to 4). The writer of this file read no figure image. The
10	# check of 2026-12-26 read the figures, in the supplement's PDF and in the publisher's open access PDF
11	# of the paper (www.frontiersin.org/articles/10.3389/fphar.2018.00332/pdf, not under paper/).
12	#
13	# Pairs that carry an asterisk in the figures. Fig. 1B, all three. Fig. 2C, MyrPalm against each of the
14	# other two. Fig. 2D, all three. Figs. 4D, 5D, 6D and Supplementary Fig. 4, CAAX against each of the
15	# other two. Fig. 7D, Epac2 against each of the other two. Fig. 7E, none. Fig. 7F, Epac2 against CAAX
16	# only.
17	#
18	# Values shown only as bars have no expected number. Read by eye from the figures they are about as
19	# follows (Epac2, CAAX, MyrPalm). They are for orientation and decide no claim.
20	# - dR/R0 in 100 uM MDL (Fig. 5D) -8, -15, -4 percent; in 30 uM MDL (Supplementary Fig. 4) -3, -8, -1.
[... 709 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ccc4fd6d-8426-49b8-8697-6703a93ff4a4/tool-results/b8kbdojd8.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 1215 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/agarwal-2018-01.yaml"
}
```

```
1	schema_version: 3
2	id: agarwal-2018-01
3	datasets:
4	- archive: sparc
5	  id: '159'
6	  version: '1'
7	  doi: 10.26275/ek1m-xqw1
8	  relation: primary
9	paper: doi:10.3389/fphar.2018.00332
10	date: '2026-12-26'
11	entry: agarwal-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 830 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        s=[v for v in o.values() if isinstance(v,str)]
        if any(v in('SPARC:159','159') for v in s): print(json.dumps(o,indent=1)[:6000])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
ls -la transcripts/agarwal-2018 summaries docs/pilot-notes | head -60; python tools/readme_row.py agarwal-2018
```

```
docs/pilot-notes:
total 5920
drwxr-xr-x 2 runner runner 28672 Dec 27 01:20 .
drwxr-xr-x 5 runner runner  4096 Dec 26 17:10 ..
-rw-r--r-- 1 runner runner  6600 Dec 27 01:20 adams-2017-01.md
-rw-r--r-- 1 runner runner  7293 Dec 27 01:20 aimon-2019-01.md
-rw-r--r-- 1 runner runner  7429 Dec 27 01:20 alasfour-2024-01.md
-rw-r--r-- 1 runner runner  7247 Dec 27 01:20 allen-2026-01.md
-rw-r--r-- 1 runner runner  8254 Dec 27 01:20 alonso-2020-01.md
-rw-r--r-- 1 runner runner  5690 Dec 27 01:20 alvarez-estevez-2022-01.md
-rw-r--r-- 1 runner runner  2369 Dec 27 01:20 amjad-2025-01.md
-rw-r--r-- 1 runner runner  4862 Dec 27 01:20 amjad-2025-02.md
-rw-r--r-- 1 runner runner  6117 Dec 27 01:20 anderson-2025-01.md
-rw-r--r-- 1 runner runner  6153 Dec 27 01:20 andreassen-2022-01.md
-rw-r--r-- 1 runner runner  9734 Dec 27 01:20 andrews-2024-01.md
-rw-r--r-- 1 runner runner  7535 Dec 27 01:20 arbabi-2023-02.md
-rw-r--r-- 1 runner runner  8534 Dec 27 01:20 armstrong-2026-01.md
-rw-r--r-- 1 runner runner  7095 Dec 27 01:20 arsenault-2019-01.md
-rw-r--r-- 1 runner runner  6599 Dec 27 01:20 asari-2009-01.md
-rw-r--r-- 1 runner runner  7934 Dec 27 01:20 asari-2009-02.md
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/agarwal-2018; for f in author-report author-revise-1-report author-revise-2-report verifier-1-report verifier-2-report claims-report claims-check-report; do echo "=== $f"; cat $f.md; done
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ccc4fd6d-8426-49b8-8697-6703a93ff4a4/tool-results/bd6bipswv.txt

Preview (first 2KB):
=== author-report
# Report: attempt agarwal-2018-01 on SPARC:159, version 1

None of the paper's 26 findings could be tested on this dataset. The one check I added, linking the dataset to the paper, holds. The deposit does contain the paper's own recordings, but only from the Supplementary Figure 3 experiment. Cells treated with methyl-beta-cyclodextrin (MbCD, which depletes cholesterol) are mixed in without a label.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `link-figs3-example-traces` (registry check, added by me) | reproduced |
| `figs3c-iso3nm-similar-across-probes` | blocked, metadata insufficient |
| `figs3-mbcd-reduces-myrpalm-responses` | blocked, metadata insufficient |
| `figs3-mbcd-spares-epac2-and-caax` | blocked, metadata insufficient |
| `fig1b`, `figs1`, `fig2c`, `fig2d`, both `figs2` claims | blocked, data missing (no confocal or FRAP recordings) |
| `fig3d` | blocked, data missing (1 uM Iso is never given without IBMX) |
| both `fig4` claims, `pge1-camp-concentration` | blocked, data missing (no PGE1) |
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -A25 -B5 'sparc:159\|sparc.science/datasets/159\|fphar.2018.00332' targets/dandisets.json | cut -c1-600 | head -90; cat tools/readme_row.py | head -70; cat summaries/README.md summaries/adams-2017-01.md summaries/aimon-2019-01.md; grep -l -i 'every claim\|none of the.*claims.*tested\|all .* blocked' summaries/*.md | head -5 | xargs tail -n +1
```

```
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
[... 69 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ccc4fd6d-8426-49b8-8697-6703a93ff4a4/tool-results/bd6bipswv.txt"
}
```

```
1	=== author-report
2	# Report: attempt agarwal-2018-01 on SPARC:159, version 1
3	
4	None of the paper's 26 findings could be tested on this dataset. The one check I added, linking the dataset to the paper, holds. The deposit does contain the paper's own recordings, but only from the Supplementary Figure 3 experiment. Cells treated with methyl-beta-cyclodextrin (MbCD, which depletes cholesterol) are mixed in without a label.
5	
6	## 1. Outcomes
7	
8	| Claims | Outcome |
9	|---|---|
10	| `link-figs3-example-traces` (registry check, added by me) | reproduced |
11	| `figs3c-iso3nm-similar-across-probes` | blocked, metadata insufficient |
12	| `figs3-mbcd-reduces-myrpalm-responses` | blocked, metadata insufficient |
13	| `figs3-mbcd-spares-epac2-and-caax` | blocked, metadata insufficient |
14	| `fig1b`, `figs1`, `fig2c`, `fig2d`, both `figs2` claims | blocked, data missing (no confocal or FRAP recordings) |
15	| `fig3d` | blocked, data missing (1 uM Iso is never given without IBMX) |
16	| both `fig4` claims, `pge1-camp-concentration` | blocked, data missing (no PGE1) |
17	| both `fig5` claims, `basal-camp-concentration`, `figs4`, `iso-3nm-camp-concentration` | blocked, data missing (no MDL12330A) |
18	| `fig6d` | blocked, data missing (no forskolin dose pair) |
19	| seven `fig7` claims | blocked, data missing (no PDE2, PDE3 or PDE4 inhibitors) |
20	
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if 'sparc' in str(k).lower() and '159' in str(k): print(p,k,json.dumps(v)[:3000])
            w(v,p+'/'+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o):
            if isinstance(v,dict) and any('fphar.2018.00332' in str(x) or str(x).lower() in('sparc:159','sparc-159') for x in v.values()): print(p,i,json.dumps(v)[:3000])
            else: w(v,p+'/'+str(i))
w(d)
E
ls targets; grep -rl 'fphar.2018.00332\|SPARC:159\b' targets | head; grep -rn -i 'catalystneuro' transcripts/agarwal-2018/*-report.md | head
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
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
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/sparc.json
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/sparc.json'))
def w(o):
    if isinstance(o,dict):
        if 'fphar.2018.00332' in json.dumps({k:v for k,v in o.items() if k not in('targets',)}) and 'targets' not in o: print(json.dumps(o,indent=1)[:4000]); return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
grep -c '"catalystneuro"' targets/sparc.json targets/dandisets.json; grep -n 'SPARC\|sparc' docs/agents/recorder.md; grep -l 'archive: sparc' attempts/*.yaml | head -5; for f in dehaqani-2024-01 behar-2018-01; do cat docs/pilot-notes/$f.md; done
```

```
{
 "id": "159",
 "name": "Sympathetic and parasympathetic effects on subcellular cAMP responses in isolated ventricular myocytes",
 "url": "https://sparc.science/datasets/159?type=dataset",
 "doi": "10.26275/ek1m-xqw1",
 "published_version": "1",
 "latest": "1",
 "versions": 1,
 "version_dois": [
  "10.26275/ek1m-xqw1"
 ],
 "published": "2021-07-16",
 "license": "Creative Commons Attribution",
 "bucket": "sparc-prod-aod-discover-publish50-use1",
 "manifest_version": "j0Q28bCGH_rut6uqIXWQrqwvoTD0NQw6",
 "asset_count": 140,
 "size_gb": 11.8998,
 "data_standards": [
  "SDS",
  "cxd",
[... 282 more lines not kept]
```

**Agent**

The dataset is not in `targets/dandisets.json`. Its entry is in `targets/sparc.json`, so I'm checking the `catalystneuro` field there before writing.

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/sparc.json'))
for t in d['targets']:
    if str(t.get('id'))=='159':
        print(json.dumps({k:v for k,v in t.items() if k!='files'},indent=1)[:5000])
print([ (t['id'],t['catalystneuro']) for t in d['targets'] if t.get('catalystneuro')][:3])
E
head -c 5500 docs/pilot-notes/bardsley-2018-01.md; cat summaries/bardsley-2018-01.md
```

```
{
 "id": "159",
 "name": "Sympathetic and parasympathetic effects on subcellular cAMP responses in isolated ventricular myocytes",
 "url": "https://sparc.science/datasets/159?type=dataset",
 "doi": "10.26275/ek1m-xqw1",
 "published_version": "1",
 "latest": "1",
 "versions": 1,
 "version_dois": [
  "10.26275/ek1m-xqw1"
 ],
 "published": "2021-07-16",
 "license": "Creative Commons Attribution",
 "bucket": "sparc-prod-aod-discover-publish50-use1",
 "manifest_version": "j0Q28bCGH_rut6uqIXWQrqwvoTD0NQw6",
 "asset_count": 140,
 "size_gb": 11.8998,
 "data_standards": [
  "SDS",
  "cxd",
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap,re
P=["""No claim reproduced on the dataset, none partially, none not reproduced and 23 blocked, 20 for missing data and three for insufficient metadata; the three cAMP concentration claims, which also use constants from Agarwal et al. 2014 (`with_inputs`), are counted apart and are blocked for missing data as well. The link claim `link-figs3-example-traces`, which the author added after a first look at the match, is left out of these counts and reproduced. No outcome rests on an assumption. Both verification rounds agreed with all 27 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1, the only published version. The paper, Agarwal, Gratwohl, Cozad, Yang, Clancy and Harvey, "Compartmentalized cAMP Signaling Associated With Lipid Raft and Non-raft Membrane Domains in Adult Ventricular Myocytes" (Frontiers in Pharmacology, doi:10.3389/fphar.2018.00332), expresses three FRET biosensors in cultured rat ventricular myocytes, one in the cytosol (Epac2-camps), one in non-raft membrane (Epac2-CAAX) and one in lipid rafts (Epac2-MyrPalm), and reports that the responses to isoproterenol (Iso) are similar at all three, that those to PGE1, to the adenylyl cyclase inhibitor MDL12330A and to a low dose of forskolin are largest in non-raft membrane, that basal cAMP is higher there, and that PDE2 and PDE4 inhibition act more strongly near the membrane than in the cytosol. The claims were written from the full text and the supplement, and a check of the claims file against the figures corrected nine of the 26 before the attempt; the paper links no code. The dataset holds 116 FRET recordings, 45 of them from the 3 nM Iso experiment of Supplementary Figure 3 and 71 with acetylcholine, which the paper does not report, so only the three claims on that figure had recordings to test, and they are blocked because the cells treated with methyl-beta-cyclodextrin (MbCD) are not labelled. The link claim shows that the deposit is the paper's own data for that figure: the two example traces, read from the vector drawing in the supplement, match recordings 2017_05_25_0004 (control) and 2017_05_15_0005 (MbCD) with a correlation of at least 0.999999, and the next best recording leaves a residual over 100 times larger. Over all 45 cells the responses to 3 nM Iso do not differ across probes (p = 0.155 to 0.361), but this mixes treated and untreated cells and decides nothing. Round 1 found that the bars of Supplementary Figure 3C and 3D were an untried route to the labels, that the shares of label choices with p below 0.05 are close to what random labels give and support no claim of absence, that leaving out two Epac2-camps cells was not stated as an assumption and that the text search for the treatment was incomplete; in reply the bars were compared with every allowed choice of cells under 192 ways of reading a response, none of which gives them back within the precision of the drawing, and the search was extended to every byte of the 45 recordings, with no label found. Round 2 found that the 5 percent benchmark does not apply to the test across probes and that some statements had no printed output behind them, which were corrected; in reply the author also found that the word search had skipped the copy of the paper deposited with the dataset, which names the treatment but no recording, and corrected the statement that no document mentions it. The author asked a reader no questions. The author's session took about 25 minutes, and the notebook ran in 141 s at first and 133 s at the end. During development a check with ranged reads took nearly 7 minutes and two loads failed on a second image layout, both fixed, and `tools/claims_check.py` printed only its usage text, so the quote check was not run after the link claim, which has no quote, was added.""",
"""Cells treated with MbCD are in the 3 nM Iso group with no label (critical): the recording the paper shows as treated is described exactly as the one it shows as control, no text in the 45 recordings mentions the treatment, and an analysis that takes the group as one condition mixes the two. The counts of Epac2-camps and Epac2-CAAX recordings are consistent with more treated cells among the 45, but which they are cannot be told; a column giving the treatment of each recording would fix this. Most of the paper's experiments are not in the dataset (major): the confocal images, the FRAP recordings and the FRET recordings with 1 uM Iso alone, PGE1, MDL12330A, the two doses of forskolin and the PDE2, PDE3 and PDE4 inhibitors are missing, and so are at least 8 of the 23 Epac2-MyrPalm cells of Supplementary Figure 3. The other findings on the data are minor. Samples sam-2017_05_08_0001a and sam-2017_05_08_0001b hold the same images in the three frames compared, with measured regions that share no pixel, consistent with two cells of one field of view, which the dataset does not say. The manifest describes all 116 recordings as measuring cytosolic cAMP with the freely diffusible probe, while `samples.xlsx` gives a membrane probe for 67 of them, and ten more have the undefined probe label MPE. Sex is not given for 21 of the 48 subjects, including all 14 of the 3 nM Iso group, and eleven subjects of the acetylcholine groups are female, where the paper reports male rats only. 47 recordings store the bleed-through corrected ratio and 69 only the uncorrected one, the stored measures are not described, and the correction constant of 0.25 is stated in neither the dataset nor the paper. In the paper, the legend of Supplementary Figure 3 gives p < 0.001 for the effect of MbCD on Epac2-MyrPalm in Iso plus IBMX, while the means and SEMs drawn, with the legend's 8 and 15 cells, give 0.02; the baseline window and the moment at which a response is read are not stated. Three questions are put to the paper's authors: which recordings were treated with MbCD, which frames give the baseline ratio and whether a response is the peak or a steady level, and whether the asterisk of Supplementary Figure 3D means p < 0.05 or the bars or counts differ from the data tested.""",
"""The author's points on the protocol: it does not say what to do when labels are shown to be missing but most possible labellings agree with a claim, and the claims were blocked with the spread of results shown; neither the rule against reading figures from files nor the outside-data rules cover reading plotted points from the paper's PDF, which was listed under `inputs` and used only to identify recordings; link claims are described for matching outside data, not for showing that a deposit is the paper's own; only one of two blocking reasons can be recorded, so the other went in the notes; the severity guide lists one recording deposited as two as critical, but two cells from one field are a milder case, rated minor; 116 SHA-256 values do not fit in the notebook's header, so the first code cell prints them; reading only what is needed was much slower than reading whole files into memory, as the small data streams are scattered through each file; and the supplement's bucket gives no object version, so it was pinned by hash."""]
open('docs/pilot-notes/agarwal-2018-01.md','w').write('# agarwal-2018, Agarwal et al. 2018\n\n'+'\n\n'.join(textwrap.fill(p,78,break_long_words=False,break_on_hyphens=False) for p in P)+'\n')
s="""None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, the higher basal cAMP there, and the stronger effects of PDE2 and PDE4 inhibition near the membrane than in the cytosol. Of the paper's experiments the dataset holds only one supplementary set, 45 recordings with a low dose of isoproterenol. Its findings, including the smaller lipid raft responses after cholesterol depletion, could not be tested either, because the treated cells are not labelled. Two of the paper's example traces do match recordings in the dataset, so these are the authors' own data."""
open('summaries/agarwal-2018-01.md','w').write(s+'\n')
print(len(s.split()))
t=open('docs/pilot-notes/agarwal-2018-01.md').read()
print(len(t), re.findall(r'—|–|\brather\b|\*\*',t+s,re.I))
E
git status --short; cat docs/pilot-notes/agarwal-2018-01.md; tail -c 60 summaries/adams-2017-01.md | xxd | tail -1
```

```
115
7179 []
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
?? docs/pilot-notes/agarwal-2018-01.md
?? scripts
?? summaries/agarwal-2018-01.md
# agarwal-2018, Agarwal et al. 2018

No claim reproduced on the dataset, none partially, none not reproduced and 23
blocked, 20 for missing data and three for insufficient metadata; the three
cAMP concentration claims, which also use constants from Agarwal et al. 2014
[... 95 more lines not kept]
```

**Agent**

# agarwal-2018, Agarwal et al. 2018

No claim reproduced on the dataset, none partially, none not reproduced and 23 blocked, 20 for missing data and three for insufficient metadata; the three cAMP concentration claims, which also use constants from Agarwal et al. 2014 (`with_inputs`), are counted apart and are blocked for missing data as well. The link claim `link-figs3-example-traces`, which the author added after a first look at the match, is left out of these counts and reproduced. No outcome rests on an assumption. Both verification rounds agreed with all 27 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1, the only published version. The paper, Agarwal, Gratwohl, Cozad, Yang, Clancy and Harvey, "Compartmentalized cAMP Signaling Associated With Lipid Raft and Non-raft Membrane Domains in Adult Ventricular Myocytes" (Frontiers in Pharmacology, doi:10.3389/fphar.2018.00332), expresses three FRET biosensors in cultured rat ventricular myocytes, one in the cytosol (Epac2-camps), one in non-raft membrane (Epac2-CAAX) and one in lipid rafts (Epac2-MyrPalm), and reports that the responses to isoproterenol (Iso) are similar at all three, that those to PGE1, to the adenylyl cyclase inhibitor MDL12330A and to a low dose of forskolin are largest in non-raft membrane, that basal cAMP is higher there, and that PDE2 and PDE4 inhibition act more strongly near the membrane than in the cytosol. The claims were written from the full text and the supplement, and a check of the claims file against the figures corrected nine of the 26 before the attempt; the paper links no code. The dataset holds 116 FRET recordings, 45 of them from the 3 nM Iso experiment of Supplementary Figure 3 and 71 with acetylcholine, which the paper does not report, so only the three claims on that figure had recordings to test, and they are blocked because the cells treated with methyl-beta-cyclodextrin (MbCD) are not labelled. The link claim shows that the deposit is the paper's own data for that figure: the two example traces, read from the vector drawing in the supplement, match recordings 2017_05_25_0004 (control) and 2017_05_15_0005 (MbCD) with a correlation of at least 0.999999, and the next best recording leaves a residual over 100 times larger. Over all 45 cells the responses to 3 nM Iso do not differ across probes (p = 0.155 to 0.361), but this mixes treated and untreated cells and decides nothing. Round 1 found that the bars of Supplementary Figure 3C and 3D were an untried route to the labels, that the shares of label choices with p below 0.05 are close to what random labels give and support no claim of absence, that leaving out two Epac2-camps cells was not stated as an assumption and that the text search for the treatment was incomplete; in reply the bars were compared with every allowed choice of cells under 192 ways of reading a response, none of which gives them back within the precision of the drawing, and the search was extended to every byte of the 45 recordings, with no label found. Round 2 found that the 5 percent benchmark does not apply to the test across probes and that some statements had no printed output behind them, which were corrected; in reply the author also found that the word search had skipped the copy of the paper deposited with the dataset, which names the treatment but no recording, and corrected the statement that no document mentions it. The author asked a reader no questions. The author's session took about 25 minutes, and the notebook ran in 141 s at first and 133 s at the end. During development a check with ranged reads took nearly 7 minutes and two loads failed on a second image layout, both fixed, and `tools/claims_check.py` printed only its usage text, so the quote check was not run after the link claim, which has no quote, was added.

Cells treated with MbCD are in the 3 nM Iso group with no label (critical): the recording the paper shows as treated is described exactly as the one it shows as control, no text in the 45 recordings mentions the treatment, and an analysis that takes the group as one condition mixes the two. The counts of Epac2-camps and Epac2-CAAX recordings are consistent with more treated cells among the 45, but which they are cannot be told; a column giving the treatment of each recording would fix this. Most of the paper's experiments are not in the dataset (major): the confocal images, the FRAP recordings and the FRET recordings with 1 uM Iso alone, PGE1, MDL12330A, the two doses of forskolin and the PDE2, PDE3 and PDE4 inhibitors are missing, and so are at least 8 of the 23 Epac2-MyrPalm cells of Supplementary Figure 3. The other findings on the data are minor. Samples sam-2017_05_08_0001a and sam-2017_05_08_0001b hold the same images in the three frames compared, with measured regions that share no pixel, consistent with two cells of one field of view, which the dataset does not say. The manifest describes all 116 recordings as measuring cytosolic cAMP with the freely diffusible probe, while `samples.xlsx` gives a membrane probe for 67 of them, and ten more have the undefined probe label MPE. Sex is not given for 21 of the 48 subjects, including all 14 of the 3 nM Iso group, and eleven subjects of the acetylcholine groups are female, where the paper reports male rats only. 47 recordings store the bleed-through corrected ratio and 69 only the uncorrected one, the stored measures are not described, and the correction constant of 0.25 is stated in neither the dataset nor the paper. In the paper, the legend of Supplementary Figure 3 gives p < 0.001 for the effect of MbCD on Epac2-MyrPalm in Iso plus IBMX, while the means and SEMs drawn, with the legend's 8 and 15 cells, give 0.02; the baseline window and the moment at which a response is read are not stated. Three questions are put to the paper's authors: which recordings were treated with MbCD, which frames give the baseline ratio and whether a response is the peak or a steady level, and whether the asterisk of Supplementary Figure 3D means p < 0.05 or the bars or counts differ from the data tested.

The author's points on the protocol: it does not say what to do when labels are shown to be missing but most possible labellings agree with a claim, and the claims were blocked with the spread of results shown; neither the rule against reading figures from files nor the outside-data rules cover reading plotted points from the paper's PDF, which was listed under `inputs` and used only to identify recordings; link claims are described for matching outside data, not for showing that a deposit is the paper's own; only one of two blocking reasons can be recorded, so the other went in the notes; the severity guide lists one recording deposited as two as critical, but two cells from one field are a milder case, rated minor; 116 SHA-256 values do not fit in the notebook's header, so the first code cell prints them; reading only what is needed was much slower than reading whole files into memory, as the small data streams are scattered through each file; and the supplement's bucket gives no object version, so it was pinned by hash.

---

None of the paper's main findings could be tested in this data, because the dataset lacks the recordings behind them. That covers the larger cAMP responses to PGE1 and forskolin in non-raft membrane, the higher basal cAMP there, and the stronger effects of PDE2 and PDE4 inhibition near the membrane than in the cytosol. Of the paper's experiments the dataset holds only one supplementary set, 45 recordings with a low dose of isoproterenol. Its findings, including the smaller lipid raft responses after cholesterol depletion, could not be tested either, because the treated cells are not labelled. Two of the paper's example traces do match recordings in the dataset, so these are the authors' own data.

---

This dataset has no entry in `targets/dandisets.json`. I used its entry in `targets/sparc.json`, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

## End of run

14 turns, 1 minutes, $1.27 at API prices, result: success.
