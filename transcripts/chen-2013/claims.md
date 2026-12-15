# chen-2013 · claims · run 49445913657

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ | head -50; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## \|^### " docs/protocol.md; ls paper/; ls claims | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; cat paper/cai-1.data-description.txt | head -80; cat papers/datasets/chen-2013.yaml; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature12354.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '{print NR": "length($0)": "substr($0,1,100)}' paper/10.1038-nature12354.txt | sed -n '155,400p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; grep -n "=== page" 10.1038-nature12354.txt | head -60; awk 'NR>258 && length($0)>20' 10.1038-nature12354.txt | wc -l; pdfinfo *.pdf 2>/dev/null | head; which pdftotext python3; python3 -c "import fitz; print(fitz.__doc__)"
```

```
Exit code 1
261:=== page 1 ===
1174:=== page 2 ===
1850:=== page 3 ===
2167:=== page 4 ===
2535:=== page 5 ===
2570:=== page 6 ===
2773:=== page 7 ===
2824:=== page 8 ===
2935:=== page 9 ===
2950:=== page 10 ===
3024:=== page 11 ===
3043:=== page 12 ===
3088:=== page 13 ===
3176:=== page 14 ===
3229:=== page 15 ===
3256:=== page 16 ===
3286:=== page 17 ===
3346:=== page 18 ===
3452:=== page 19 ===
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; awk 'NR>258 && length($0)>20 {print NR": "$0}' 10.1038-nature12354.txt | cut -c1-300 | head -440
```

```
<persisted-output>
Output too large (32.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd8afaa8-5485-4e87-bcab-f214fdadc7f5/tool-results/bbbef7qtm.txt

Preview (first 2KB):
259: ##### Supplement: NIHMS489004-supplement-supp_info_2_revised_20130705.pdf (supp_info_2_revised_20130705; from PubMed Central's open-data files of PMC3777791 (pmc-oa-opendata)), extracted with PyMuPDF (dehyphenated, NFKC)
1167: !"##$%&%'()*+,-./"*%,0,1,2%"*3')$,4"$("*%,54*%%'.'/,*%5"$(56
1168: !"#$%&#'()*+'&,"'-"$)*-.%'/$%&$)"'#/)""-0'1,"'2-3")#"'*('&,"'(%$*)"#/"-/"',.%('4"/.5'&2+"'6#&2+$%$#7'89'
1169: ����������������������������������������������9'6#&2+$%$#7'8'./&2*-':*&"-&2.%;'(*)'<=.>?@7'A<7'B#7'B+7'B(7'
1170: �������������������������������������������������������������������������������������������9'68'
1171: ./&2*-':*&"-&2.%;'6)"%.&23"'&*'<=.>?@;0'1,"'#5+C*%'.)".'2#':)*:*)&2*-.%'&*'&,"'-*)+.%2D"4'C.#.%'(%$*)"#E
1172: ��������9;'6)"%.&23"'&*'<=.>?@;0
1550: E6I&9&%,#>D"O9&%'">&,>789:;/G
1551: PI6Q"D>,5>A=&%,#>N,&"#&%9O$
1553: E6I&9&%,#>D"O9&%'">&,>789:;/G
1554: PI6Q"D>,5>A=&%,#>N,&"#&%9O$
1566: E6I&9&%,#>D"O9&%'">&,>789:;/G
1567: PI6Q"D>,5>A=&%,#>N,&"#&%9O$
1579: E6I&9&%,#>D"O9&%'">&,>789:;/G
1580: PI6Q"D>,5>A=&%,#>N,&"#&%9O$
1592: E6I&9&%,#>D"O9&%'">&,>789:;/G
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; python3 - <<'E'
import re
L=open('10.1038-nature12354.txt',encoding='utf-8').read().split('\n')
pages=[i for i,l in enumerate(L) if l.startswith('=== page')]
pages.append(len(L))
for a,b in zip(pages,pages[1:]):
    txt=' '.join(L[a:b])
    words=re.findall(r'\b(the|and|of|GCaMP\w*|neurons|spike\w*)\b',txt)
    print(L[a],len(txt),len(words), txt[:0])
E
```

```
=== page 1 === 4230 0 
=== page 2 === 6357 0 
=== page 3 === 2431 0 
=== page 4 === 1527 0 
=== page 5 === 2773 0 
=== page 6 === 4643 0 
=== page 7 === 1053 0 
=== page 8 === 1496 0 
=== page 9 === 273 0 
=== page 10 === 683 0 
=== page 11 === 663 0 
=== page 12 === 980 0 
=== page 13 === 1660 0 
=== page 14 === 1056 0 
=== page 15 === 674 0 
=== page 16 === 729 0 
=== page 17 === 595 9 
=== page 18 === 4012 54 
=== page 19 === 402 5 
=== page 20 === 522 5 
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '159,227p' 10.1038-nature12354.txt
```

```
We mapped the visual response along 104 interneuron dendrites (total imaged length 6.3 mm) with regions of interest placed every micrometer along the dendrite ( Fig. 6d ). Visually-evoked GCaMP6s responses were detected in 5.7 mm (90 %) of dendritic length, with 1.79 mm (28%) showing significant orientation-tuning (p < 0.01, ANOVA across 8 conditions). The majority of imaged dendrites (33/54; longer than 50 μm) had multiple domains preferring different orientations. The OSI (0.44 ± 0.15; mean ± s.d.) of tuned dendritic segments was higher than for interneuron somata (p < 0.005, Supplementary Fig. 12 ), but lower than for typical pyramidal neurons (p < 0.001, Supplementary Fig. 9 ). Back-propagation 44 of broadly tuned somatic action potentials probably lowers the OSI of the dendritic calcium signals. Consistent with this, both the dendritic OSI and the percentage of orientation selective sites increased with distance from the soma ( Supplementary Fig. 13a ).

The sizes of individual domains (12 ± 7 μm, mean ± s.d. FWHM, n=107 domains) were considerably larger than the spacing between excitatory synapses on interneuron dendrites (<1 μm) 45 ( Supplementary Fig. 13b, c ). Nearby domains with distinct preferred orientations often overlapped ( Supplementary Fig. 13b ). The large size of these domains might reflect spatially clustered input with shared orientation preference. Alternatively, individual domains might be dominated by a few sparse, randomly distributed strong inputs 46 , amplified by local postsynaptic mechanisms 47

## Conclusions

We developed a new class of genetically-encoded indicators of neuronal function with greatly improved properties. GCaMP6 indicators cross important performance thresholds. They have higher sensitivity than commonly used synthetic calcium dyes ( e.g. , OGB1) and detect individual action potentials with high reliability at reasonable microscope magnifications. These indicators can be used to image large groups of neurons as well as 
[... 62 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nature12354.supp-NIHMS489004-supplement-supp_info_2_revised_20130705.pdf",
 "pages": "17-25"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip download --help >/dev/null 2>&1; python3 -c "import pypdf" 2>&1; python3 -c "import pdfplumber" 2>&1; ls ~/.local/bin 2>/dev/null; pip install --quiet pymupdf 2>&1 | tail -2; python3 -c "import pymupdf; print(pymupdf.__version__)"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pymupdf; print(pymupdf.__version__)
    ^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pymupdf'
```

**Agent calls Bash**

```bash
pip install pymupdf 2>&1 | tail -3
```

```
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -c "
import pymupdf
d=pymupdf.open('paper/10.1038-nature12354.supp-NIHMS489004-supplement-supp_info_2_revised_20130705.pdf')
print(len(d))
for i in range(len(d)):
    d[i].get_pixmap(dpi=110).save(f'p{i+1}.png')
" ; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip install pymupdf 2>&1 | head -5; which pip python3; pip --version
```

```
Defaulting to user installation because normal site-packages is not writeable
Collecting pymupdf
  Using cached pymupdf-2.2-cp311-abi3-manylinux_2_28_x86_64.whl.metadata (26 kB)
Collecting networkx (from pymupdf)
  Using cached networkx-3.7-py3-none-any.whl.metadata (6.7 kB)
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
pip 26.3 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
```

**Agent calls Bash**

```bash
pip install --target $TMPDIR/py pymupdf 2>&1 | tail -2; PYTHONPATH=$TMPDIR/py python3 -c "import pymupdf; print(pymupdf.__version__)"
```

```
[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
2.2
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pg && cd $TMPDIR/pg && PYTHONPATH=$TMPDIR/py python3 -c "
import pymupdf
d=pymupdf.open('paper/10.1038-nature12354.supp-NIHMS489004-supplement-supp_info_2_revised_20130705.pdf')
print(len(d))
for i in range(len(d)):
    d[i].get_pixmap(dpi=100).save(f'p{i+1:02d}.png')
"; echo $TMPDIR/pg; ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p18.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p19.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p20.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p16.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p07.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p08.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p09.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p14.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -l "archive: crcns" claims/*.yaml | head -3; sed -n '1,60p' tools/claims_check.py; grep -n "kind:\|data:" claims/*.yaml | awk '{print $2,$3}' | sort | uniq -c | sort -rn | head
```

```
claims/bruno-2017.yaml
claims/deweese-2004.yaml
claims/eyherabide-2008.yaml
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
head -40 claims/bruno-2017.yaml; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
```

```
# Claims for Bruno, Frost & Humphries (2017), eLife 6:e27342, "A spiral attractor network drives
# rhythmic locomotion", doi:10.7554/elife.27342, on CRCNS data set apl-1 (doi:10.6080/K0SN074B).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-13.
#
# Text read: the version of record (PMC5546814, open access), as JATS XML flattened to text under
# paper/: main text, Materials and methods, and the legends of Figures 1 to 8 and of all twelve
# figure supplements. The paper has no other supplementary file. No PDF of the paper was supplied,
# and none was needed: no claim rests on a number shown only in a figure. The extraction garbles
# some formulas: the Gaussian width reads "σ = {median ISI in population}/12" (a square root may be
# lost) and the rotation period reads "ω = 2πbΔt"; the code settles the second (see below).
# The data set's description (paper/apl-1.data-description.txt) was read only to know what it
# holds; no claim comes from it.
#
# Code read: https://github.com/mdhumphries/AplysiaAttractorAnalysis, commit e5f28e98 (2018-07-11),
# MATLAB, linked from the paper's Data and code availability. Analysis/DataSet_Properties.m builds
# the spike-density functions and the PCA; Analysis/Classify_attractors/ holds the recurrence
# analysis (Analyse_by_Recurrence_Points.m, LocalLinearDynamics.m, recurrence_point_results_Viz.m),
# manifold comparisons (Are_sequential_attractors_the_same.m and _CommonAxes.m,
# Initial_Conditions.m), perturbations (Are_jumps_perturbations_or_transitions2.m), period change
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[5000:12000])"; grep -n "elsewhere" claims/deweese-2004.yaml | head -5; grep -n -B2 -A6 "data: elsewhere" claims/bruno-2017.yaml | head -30
```

```
`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
      "type": "string",
      "minLength": 1
     },
     "datasets": {
      "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
      "type": "array",
      "items": {
       "type": "string"
      },
      "minItems": 1
     }
    },
    "allOf": [
     {
      "not": {
       "required": [
        "quote",
        "inferred"
       ]
[... 187 more lines not kept]
```

**Agent**

Supplementary Tables 1 to 4 and the supplementary figure legends are readable from the rendered PDF pages. The paper links no analysis code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/chen-2013.yaml",
 "content": "# Claims for Chen, Wardill, Sun, Pulver, Renninger, Baohan, Schreiter, Kerr, Orger, Jayaraman,\n# Looger, Svoboda & Kim (2013), Nature 499:295-300, \"Ultrasensitive fluorescent proteins for imaging\n# neuronal activity\", doi:10.1038/nature12354, on CRCNS data set cai-1.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-15,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read: the version of record (PMC3777791, open access), as JATS XML flattened to text under\n# paper/: main text, figure legends and Methods. Supplementary Information (supp_info_2_revised_\n# 20130705.pdf, Supplementary Figures 1 to 15 and Tables 1 to 5): its extracted text is garbled\n# (font encoding), so its tables and legends were read from the rendered PDF pages. Claims that\n# rest on these tables have no quote from the supplement, as the checker cannot find text in it;\n# they quote the main text where a sentence states the finding, and use `inferred` otherwise.\n# Supplementary Table 5 (the 447 screened variants) was not needed for any claim.\n# The data set's description (paper/cai-1.data-description.txt) was read only to know what it\n# holds; no claim comes from it.\n#\n# Code read: none. The paper links no analysis code. Its Methods name software only (TurboReg in\n# ImageJ, MATLAB, ScanImage, Psychophysics Toolbox, Simple neurite tracer, MetaMorph, Ephus).\n#\n# Data the paper used, as it reports them. The data set holds only the Figure 3 experiments:\n# simultaneous two-photon imaging and loose-seal cell-attached recording of layer 2/3 neurons in\n# mouse V1 (anesthetized, 0.5% isoflurane and chlorprothixene), GCaMP6s (9 cells, 250 isolated\n# single spikes) and GCaMP6f (11 cells), with GCaMP5K (9 cells) from ref. 16 (Akerboom et al.\n# 2012); the paper's GCaMP6m cells (10) are not in it. Imaging for Figure 3 was at 60 Hz (256 x 256\n# pixels, 30 x 30 um); electrophysiology filtered at 5 kHz, digitized at 10 kHz, frames\n# synchronized through ScanImage frame triggers. The stimulus was the optimal drifting grating, 2 s\n# on and 4 s blank, with contrast adjusted online to keep spike rates moderate. Measured variables:\n# somatic fluorescence (ring-shaped cytosolic ROI, neuropil corrected with r = 0.7) and spike times.\n# The other experiments (dissociated culture screen, Figure 1; population imaging, Figure 2;\n# dendritic spines, Figures 4 and 5; GABAergic dendrites, Figure 6; Drosophila and zebrafish,\n# Supplementary Figures 3 to 5; purified protein, Supplementary Table 2) are not in the data set;\n# their claims are listed to cover the paper's main findings.\n#\n# Method of Figure 3, from the Methods (Image analysis, paragraphs 1 and 3): F_cell_true(t) =\n# F_cell_measured(t) - 0.7 F_neuropil(t), the neuropil being all pixels within 20 um of the cell\n# centre excluding selected cells; dF/F0 = (F - F0)/F0. Single-AP events are spikes with nearby APs\n# at least 1 s away; each event is a 70-frame vector (10 frames, 0.17 s, before and 60 frames, 1 s,\n# after the spike); noise vectors come from periods without APs; the template is the mean of all\n# 1 AP vectors, mean-subtracted and normalized to unit length; each event and noise vector is\n# projected on it; the threshold is the 99th percentile of the noise projections, and detection\n# efficiency is the percentage of event projections above it.\n#\n# Details the paper leaves open, with the readings named in the criteria:\n# - F0 for the Figure 3 dF/F0 (the Methods define F0 as the 2 s before visual stimulation, for\n#   the grating experiments): (a) the mean of the 10 frames (0.17 s) before each spike, the\n#   pre-spike part of the detection vector; (b) the mean of the 2 s before the onset of the\n#   grating in which the spike fell.\n# - The peak of a 1 AP response: (a) the maximum of the cell's average 1 AP trace within the 1 s\n#   after the spike; (b) the per-event maximum within that 1 s, then averaged; and how cells are\n#   summarized, per cell by mean or median (Figure 3d says \"Median\"), then the mean across cells.\n# - Rise and decay times in vivo (Supplementary Table 3) are not defined: rise is the time from the\n#   spike to the peak; half decay is (a) from the peak, or (b) from the spike, to half the peak,\n#   both on the cell's average 1 AP trace, then averaged across cells.\n# - Isolation of single APs: (a) no other AP within 1 s before or after; (b) no other AP within the\n#   70-frame window. Noise vectors: 70-frame segments with no AP in them and none within 1 s\n#   before, taken (a) non-overlapping, (b) at every frame offset. The threshold: (a) per cell, the\n#   efficiency averaged over cells; (b) pooled over cells of one sensor, on dF/F0 traces.\n# - The GCaMP5K data come from ref. 16; their frame rate is not given here, so the 10 and 60 frame\n#   windows are (a) kept as frame counts, or (b) kept as 0.17 s and 1 s.\n# - Figure 3e \"number of action potentials in a 250 ms bin\": (a) non-overlapping 250 ms bins\n#   tiling the recording; (b) bins starting at the first spike of a burst, with no spike in the\n#   preceding 250 ms (or 1 s, as for single APs).\n# - The temporal resolution of Supplementary Figure 10 is judged by eye in the paper.\nschema_version: 2\npaper: doi:10.1038/nature12354\nclaims:\n- id: fig3-single-ap-amplitude\n  statement: In mouse V1 in vivo, the somatic fluorescence change to one action potential is\n    23 +/- 3.2% for GCaMP6s, 19 +/- 2.8% for GCaMP6f and 3.6 +/- 1.9% for GCaMP5K.\n  source: Supplementary Table 3, column dF/F0 1 AP; Figure 3c, d; Results, Imaging neuronal\n    populations in the mouse visual cortex, paragraph 4\n  quote: GCaMP6s produced large fluorescence transients even in response to single action\n    potentials (> 6 times larger than for GCaMP5K\n  expected:\n  - quantity: GCaMP6s peak dF/F0 to 1 AP\n    value: 23\n    tolerance: 3.2\n    unit: percent\n  - quantity: GCaMP6f peak dF/F0 to 1 AP\n    value: 19\n    tolerance: 2.8\n    unit: percent\n  - quantity: GCaMP5K peak dF/F0 to 1 AP\n    value: 3.6\n    tolerance: 1.9\n    unit: percent\n  criterion: Tolerances are the spread Supplementary Table 3 gives (s.e.m., as in the Figure 3f\n    legend). Isolated single-AP events and neuropil-corrected dF/F0 as in the Methods (opening\n    comment). The paper does not fix F0, the peak, or the per-cell summary; the readings are F0\n    (a) or (b), peak (a) or (b), per-cell mean or median, then the mean across cells (9 GCaMP6s,\n    11 GCaMP6f, 9 GCaMP5K cells). Reproduced when, under one reading, all three values are within\n    tolerance; partially reproduced when two are.\n- id: fig3-6s-six-fold-5k\n  statement: The single-AP fluorescence change of GCaMP6s is more than 6 times that of GCaMP5K.\n  source: Results, Imaging neuronal populations in the mouse visual cortex, paragraph 4; Figure 3d\n  quote: GCaMP6s produced large fluorescence transients even in response to single action\n    potentials (> 6 times larger than for GCaMP5K\n  depends_on:\n  - fig3-single-ap-amplitude\n  expected:\n  - quantity: ratio of GCaMP6s to GCaMP5K mean 1 AP dF/F0\n    value: 6\n    unit: ratio\n  criterion: The ratio of the across-cell means from fig3-single-ap-amplitude, under the same\n    readings. Reproduced when the ratio exceeds 6 under the reading that reproduces that claim (or\n    under any reading if none does); partially reproduced when it exceeds 5.4 (6 less 10%).\n- id: fig3-detection-6s\n  statement: GCaMP6s detects isolated single spikes in vivo with 99 +/- 0.2% efficiency at a 1%\n    false-positive rate (9 cells, 250 spikes).\n  source: Results, Imaging neuronal populations in the mouse visual cortex, paragraph 4; Figure 3f\n    left; Supplementary Table 3\n  quote: yielding high detection rates for single spikes (99 ± 0.2%; at 1% false-positive rate,\n    n=9 cells, 250 spikes)\n  expected:\n  - quantity: GCaMP6s single-AP detection efficiency at 1% false positives\n    value: 99\n    tolerance: 0.2\n    unit: percent\n  - quantity: GCaMP6s isolated single spikes\n    value: 250\n    tolerance: 25\n    unit: spikes\n  - quantity: GCaMP6s cells\n    value: 9\n    unit: cells\n  criterion: The template-projection method of the Methods (Image analysis, paragraph 3; opening\n    comment). Open, with readings named in the opening comment, are the isolation of single APs,\n    the choice of noise segments, per-cell or pooled thresholds, and F0. Reproduced when, under\n    one reading, the efficiency is within tolerance (the paper's spread) and the spike count is\n    within 10%; partially reproduced when the efficiency is at least 95%.\n- id: fig3-detection-6f-5k\n  statement: Single-spike detection efficiency at 1% false positives is lower for GCaMP6f (84 +/-\n    6%) than for GCaMP6s, and much lower for GCaMP5K (19 +/- 12%).\n  source: Supplementary Table 3, column detection efficiency; Figure 3f left; Results, Imaging\n    neuronal populations in the mouse visual cortex, paragraph 4\n  quote: GCaMP6f and GCaMP6m showed slightly lower spike detection efficiencies, but with faster\n    kinetics\n  depends_on:\n  - fig3-detection-6s\n  expected:\n  - quantity: GCaMP6f single-AP detection efficiency at 1% false positives\n    value: 84\n    tolerance: 6\n    unit: percent\n  - quantity: GCaMP5K single-AP detection efficiency at 1% false positives\n    value: 19\n    tolerance: 12\n    unit: percent\n  criterion: Same method and readings as fig3-detection-6s, with the frame-window readings for\n    GCaMP5K named in the opening comment. Reproduced when, under one reading, both values are\n    within tolerance and GCaMP6s > GCaMP6f > GCaMP5K; partially reproduced when the order holds\n    but a value is outside tolerance.\n- id: fig3-kinetics-6s-6f-5k\n  statement: In vivo, the single-AP half decay time is 550 +/- 52 ms for GCaMP6s, 142 +/- 11 ms\n    for GCaMP6f and 268 +/- 20 ms for GCaMP5K, and the rise time to peak is 179 +/- 23, 45 +/- 4\n    and 60 +/- 20 ms.\n  source: Supplementary Table 3, columns decay and rise; Figure 3f middle and right\n  inferred: The numbers are only in Supplementary Table 3, whose text is garbled in the extraction\n    and was read from the PDF. The main text states only that GCaMP6f and GCaMP6m are faster.\n  expected:\n  - quantity: GCaMP6s half decay time, 1 AP\n    value: 550\n    tolerance: 52\n    unit: ms\n  - quantity: GCaMP6f half decay time, 1 AP\n    value: 142\n    tolerance: 11\n    unit: ms\n  - quantity: GCaMP5K half decay time, 1 AP\n    value: 268\n    tolerance: 20\n    unit: ms\n  - quantity: GCaMP6s rise time to peak, 1 AP\n    value: 179\n    tolerance: 23\n    unit: ms\n  - quantity: GCaMP6f rise time to peak, 1 AP\n    value: 45\n    tolerance: 4\n    unit: ms\n  - quantity: GCaMP5K rise time to peak, 1 AP\n    value: 60\n    tolerance: 20\n    unit: ms\n  criterion: The paper does not define rise and decay times in vivo. Readings (opening comment)\n    rise from the spike to the peak of the cell's average 1 AP trace; half decay from (a) the peak\n    or (b) the spike to half the peak; under each F0 reading; then mean across cells. At 60 Hz a\n    frame is 16.7 ms, so the GCaMP6f rise time cannot be resolved more finely than one frame; a\n    value within one frame of 45 ms counts as within tolerance. Reproduced when, under one reading,\n    all six values are within tolerance; partially reproduced when the order of each measure\n    (decay 6s > 5K > 6f; rise 6s > 5K > 6f) holds and at least four values are within tolerance.\n- id: fig3-6m-values\n  statement: For GCaMP6m in vivo (10 cells), the single-AP dF/F0 is 13 +/- 0.9%, half decay 270 +/-\n    23 ms, rise time 80 +/- 7 ms and detection efficiency 94 +/- 0.5%.\n  source: Supplementary Table 3, row GCaMP6m; Figure 3d, f\n  inferred: Numbers only in Supplementary Table 3, read from the PDF. The data set holds no GCaMP6m\n    cells.\n  expected:\n  - quantity: GCaMP6m peak dF/F0 to 1 AP\n    value: 13\n    tolerance: 0.9\n    unit: percent\n  - quantity: GCaMP6m half decay time, 1 AP\n    value: 270\n    tolerance: 23\n    unit: ms\n  - quantity: GCaMP6m rise time to peak, 1 AP\n    value: 80\n    tolerance: 7\n    unit: ms\n  - quantity: GCaMP6m detection efficiency\n    value: 94\n    tolerance: 0.5\n    unit: percent\n  criterion: Same methods and readings as the GCaMP6s and GCaMP6f claims of Figure 3.\n- id: fig3e-peak-vs-ap-count\n  statement: For each sensor the peak fluorescence change grows with the number of action\n    potentials in a 250 ms bin, from 1 to 5 APs (1 to 4 for GCaMP5K), over the event counts in the\n    legend.\n  source: Figure 3e and legend\n  quote: Peak fluorescence change as a function of number of action potentials in a 250 ms bin\n  expected:\n  - quantity: GCaMP6s events with 1, 2, 3, 4, 5 APs (1 AP count)\n    value: 250\n    tolerance: 25\n    unit: events\n  - quantity: GCaMP6s events with 2 APs\n    value: 60\n    tolerance: 6\n    unit: events\n  - quantity: GCaMP6s events with 3 APs\n    value: 20\n    tolerance: 2\n    unit: events\n  - quantity: GCaMP6f events with 1 AP\n    value: 366\n    tolerance: 36.6\n    unit: events\n  - quantity: GCaMP6f events with 2 APs\n    value: 120\n    tolerance: 12\n    unit: events\n  - quantity: GCaMP6f events with 3 APs\n    value: 50\n    tolerance: 5\n    unit: events\n  - quantity: GCaMP5K events with 1 AP\n    value: 161\n    tolerance: 16.1\n    unit: events\n  - quantity: GCaMP5K events with 2 APs\n    value: 65\n    tolerance: 6.5\n    unit: events\n  - quantity: GCaMP5K events with 3 APs\n    value: 22\n    tolerance: 2.2\n    unit: events\n  criterion: The legend also gives 5, 4 (GCaMP6s), 15, 7 (GCaMP6f) and 4 (GCaMP5K) events for the\n    higher counts; these small counts are reported but not used to judge. The paper does not say\n    how bins are placed; readings (a) and (b) of the opening comment, with peak and F0 readings as\n    in fig3-single-ap-amplitude. Reproduced when, under one reading, the mean peak dF/F0 rises\n    with each added AP from 1 to 3 for all three sensors and the 1 AP counts are within 10%;\n    partially reproduced when the rise holds and the counts do not match.\n- id: supfig10-burst-resolution\n  statement: Individual spikes within a burst give stepwise fluorescence increases, resolvable when\n    separated by about the sensor's rise time or more, 100 to 150 ms for GCaMP6s and 50 to 75 ms\n    for GCaMP6f.\n  source: Results, Imaging neuronal populations in the mouse visual cortex, paragraph 4; Figure 3b;\n    Supplementary Figure 10\n  quote: Individual spikes within a burst resulted in step-wise fluorescence increases ( Fig. 3b ),\n    which were resolvable if they were separated by an interval on the order of the rise time of\n    the sensor or more (100-150 ms, GCaMP6s; 75-100 ms, GCaMP6m; 50-75 ms, GCaMP6f\n  criterion: As in Supplementary Figure 10, 2 AP events are sorted by inter-spike interval into\n    bins of <25, 25-50, 50-75, 75-100, 100-150 and 150-200 ms, and their peak-normalized responses\n    averaged, aligned to the second spike. Isolation of the doublet from other spikes is open\n    (readings as for single APs). The paper judges resolution by eye; the averaged traces are\n    shown and judged the same way, a step being a visible rise after the first spike that levels\n    before a second rise at the second spike. Reproduced when the shortest ISI bin with a visible\n    step is 100-150 ms (GCaMP6s) and 50-75 ms (GCaMP6f), within one bin either way.\n- id: supfig15-neuropil-needed\n  statement: Neuropil subtraction is required for somatic fluorescence to reflect the cell's own\n    spikes; fluorescence changes not related to spikes are removed by it.\n  source: Supplementary Figure 15; Methods, Image analysis, paragraph 1\n  quote: Cell-attached recordings confirmed that neuropil-compensated fluorescence changes reflect\n    action potentials in single neurons\n  criterion: The paper shows one example cell. Tested as the paper's figure argues it, on the\n    GCaMP6s and GCaMP6f cells, with r = 0.7 and the neuropil region of the Methods. Reproduced\n    when, in most cells, the correlation between dF/F0 and the spike train smoothed with the\n    cell's average 1 AP response is higher after subtraction than before. The comparison measure\n    is not in the paper and is a standard choice; the outcome rests on it.\n- id: fig1-screen-improved-mutants\n  statement: In the neuronal culture screen, 43 of 348 point mutants had a larger response to one\n    action potential than GCaMP3 (p < 0.01, Wilcoxon rank sum test), and 447 variants were screened\n    in total.\n  source: Results, GCaMP protein engineering, paragraph 4; Figure 1c\n  quote: The assay revealed 43/348 point mutants with improved sensitivity compared to GCaMP3\n    (ΔF/F 0 in response to one action potential; p < 0.01; Wilcoxon rank sum test)\n  expected:\n  - quantity: point mutants improved over GCaMP3\n    value: 43\n    unit: variants\n  - quantity: point mutants screened\n    value: 348\n    unit: variants\n  - quantity: total variants screened\n    value: 447\n    unit: variants\n- id: fig1-6s-sensitivity-culture\n  statement: In cultured neurons, for small numbers of action potentials GCaMP6s gives 7-fold larger\n    signals than GCaMP5G and more than 10-fold larger than GCaMP3, and the GCaMP6 sensors have a\n    1.1 to 1.6 fold larger dynamic range than GCaMP5G with similar baseline brightness.\n  source: Results, GCaMP protein engineering, paragraph 5; Figure 1b-e; Supplementary Table 1\n  quote: Compared to GCaMP5G, the GCaMP6 sensors have similar baseline brightness and a 1.1-1.6\n    fold increase in dynamic range (ΔF/F0 at 160 action potentials). For small numbers of action\n    potentials the most sensitive sensor, GCaMP6s, produced 7-fold larger signals (>10-fold larger\n    than GCaMP3\n  expected:\n  - quantity: GCaMP6s over GCaMP5G signal for small AP numbers\n    value: 7\n    tolerance: 0.7\n    unit: fold\n  - quantity: dynamic range of GCaMP6 sensors over GCaMP5G, range\n    value: 1.35\n    tolerance: 0.36\n    unit: fold\n  criterion: The range 1.1 to 1.6 widened by 10% of each bound (0.99 to 1.76) is encoded as 1.35\n    +/- 0.36 (rounded). Supplementary Table 1 gives dynamic range 1085 +/- 66% (5G), 1680 +/- 48%\n    (6s), 1177 +/- 30% (6m), 1314 +/- 56% (6f), and baseline F0 relative to GCaMP3 of 72, 74, 54\n    and 67%.\n- id: fig1-6f-kinetics-culture\n  statement: In cultured neurons GCaMP6f has a 2-fold faster rise time and 1.7-fold faster decay\n    time than GCaMP5G, with sensitivity comparable to OGB1-AM.\n  source: Results, GCaMP protein engineering, paragraph 5; Figure 1f, g; Supplementary Table 1\n  quote: The fastest sensor, GCaMP6f, had 2-fold faster rise time and 1.7-fold faster decay time\n    than GCaMP5G ( Fig. 1f, g ) ( Supplementary Table 1 ). GCaMP6f is the fastest\n    genetically-encoded calcium indicator for cytoplasmic free calcium in neurons, with sensitivity\n    comparable to OGB1-AM\n  expected:\n  - quantity: GCaMP5G over GCaMP6f rise time, 10 AP\n    value: 2\n    tolerance: 0.2\n    unit: fold\n  - quantity: GCaMP5G over GCaMP6f half decay time, 10 AP\n    value: 1.7\n    tolerance: 0.17\n    unit: fold\n- id: suptable2-6s-affinity\n  statement: Purified GCaMP6s has 3-fold higher apparent calcium affinity and 1.3-fold higher\n    saturated fluorescence than GCaMP5G, with similar baseline fluorescence, and is 27% brighter\n    than EGFP when calcium-saturated.\n  source: Results, GCaMP protein engineering, paragraph 5; Supplementary Table 2\n  quote: Compared to GCaMP5G, GCaMP6s exhibited 3-fold higher apparent affinity for calcium and\n    1.3-fold higher saturated fluorescence, with similar baseline fluorescence. Calcium-saturated\n    GCaMP6s is 27% brighter than enhanced GFP (EGFP)\n  expected:\n  - quantity: GCaMP5G Kd over GCaMP6s Kd\n    value: 3\n    tolerance: 0.3\n    unit: fold\n  - quantity: GCaMP6s saturated fluorescence over GCaMP5G\n    value: 1.3\n    tolerance: 0.13\n    unit: fold\n  - quantity: GCaMP6s brightness over EGFP, calcium-saturated\n    value: 27\n    tolerance: 2.7\n    unit: percent\n- id: supfig3-5-other-systems\n  statement: GCaMP6 indicators were more sensitive or faster than other GCaMP variants at the\n    Drosophila larval neuromuscular junction, in Drosophila antennal lobe projection neurons and in\n    the zebrafish tectum.\n  source: Results, GCaMP protein engineering, paragraph 5; Supplementary Figures 3 to 5;\n    Supplementary Table 4\n  quote: GCaMP6 indicators were more sensitive and/or faster than other GCaMP variants in\n    presynaptic boutons of the Drosophila larval neuromuscular junction\n- id: fig2e-fraction-responding\n  statement: The fraction of V1 neurons scored as visually responsive is 3-fold higher with GCaMP6s\n    than with GCaMP5G and 5-fold higher than with GCaMP3, and higher with GCaMP6s and GCaMP6m than\n    with OGB1-AM.\n  source: Results, Imaging neuronal populations in the mouse visual cortex, paragraph 2; Figure 2e\n  quote: The fraction of responding neurons detected with GCaMP6s was 3-fold higher than for\n    GCaMP5G (5-fold higher than GCaMP3) ( Fig. 2e ). Notably, the fractions of active neurons\n    detected with GCaMP6s and GCaMP6m were also significantly higher than for OGB1-AM ( Fig. 2e, f ,\n    p<0.01, Wilcoxon rank sum test)\n  statistics:\n  - about: GCaMP6s and GCaMP6m against OGB1-AM, fraction of responding cells per FOV\n    test: Wilcoxon rank sum test\n    p: 0.01\n    p_relation: \"<\"\n    n: 38, 21, 34 and 23 FOVs for GCaMP6f, 6m, 6s and OGB1-AM\n  expected:\n  - quantity: GCaMP6s over GCaMP5G fraction responding\n    value: 3\n    tolerance: 0.3\n    unit: fold\n  - quantity: GCaMP6s over GCaMP3 fraction responding\n    value: 5\n    tolerance: 0.5\n    unit: fold\n- id: supfig9-orientation-tuning-similar\n  statement: Orientation tuning of V1 neurons is similar measured with GCaMP5G, GCaMP6f, GCaMP6m and\n    OGB1-AM.\n  source: Results, Imaging neuronal populations in the mouse visual cortex, paragraph 1;\n    Supplementary Figure 9\n  quote: Orientation tuning was similar for GCaMP5G, GCaMP6f, GCaMP6m, and bulk-loaded OGB1-AM\n- id: fig2d-6f-tracks-stimulus\n  statement: Fluorescence transients are faster with GCaMP6f than with other sensors and follow\n    the 1 Hz modulation of drifting gratings.\n  source: Results, Imaging neuronal populations in the mouse visual cortex, paragraph 1; Figure 2d\n  quote: Fluorescence transients were faster with GCaMP6f compared to other sensors and faithfully\n    tracked dynamic sensory stimuli\n- id: supfig6-chronic-stability\n  statement: Over weeks of chronic imaging with GCaMP6s, responses and orientation tuning are\n    largely stable, and the orientation preference of neurons responding in all sessions (about 56%\n    of first-session responders) is stable.\n  source: Results, Imaging neuronal populations in the mouse visual cortex, paragraph 3;\n    Supplementary Figure 6c-e\n  quote: The orientation preference of the neurons responding in all imaging sessions (∼56% of cells\n    that responded in the first session) was remarkably stable\n  expected:\n    quantity: fraction of first-session responders responding in all sessions\n    value: 56\n    tolerance: 5.6\n    unit: percent\n- id: supfig7-nuclear-filling\n  statement: Over months of expression a small fraction of highly expressing neurons acquire nuclear\n    fluorescence and eventually develop aberrant responses.\n  source: Results, Imaging neuronal populations in the mouse visual cortex, paragraph 3;\n    Supplementary Figure 7\n  quote: Over months of expression a small fraction of highly expressing neurons acquired nuclear\n    fluorescence; these neurons eventually also developed aberrant responses\n- id: fig4f-spines-responsive\n  statement: Of 228 dendritic spines (15 dendrites, 4 mice) imaged with GCaMP6s, 27% (62) were\n    visually responsive and close to 40% were active during the session.\n  source: Results, Calcium transients in dendritic spines, paragraph 1; Figure 4f\n  quote: Overall, 27% of spines (62/228, 15 dendrites, 4 mice) were visually responsive, and most\n    were orientation-tuned ( Fig. 4f, g ). Furthermore, close to 40% of spines were active at some\n    time during the imaging session\n  expected:\n  - quantity: visually responsive spines\n    value: 62\n    tolerance: 6.2\n    unit: spines\n  - quantity: active spines\n    value: 40\n    tolerance: 4\n    unit: percent of 228\n- id: fig4-spine-distance-tuning\n  statement: The correlation between the orientation tuning of spines and the distance between them\n    is weak and not significant.\n  source: Results, Calcium transients in dendritic spines, paragraph 1\n  quote: The correlation between orientation tuning and distance between spines was weak (R=0.08;\n    p>0.05)\n  statistics:\n  - test: correlation\n    statistic: R = 0.08\n    p: 0.05\n    p_relation: \">\"\n- id: fig4h-no-bleaching\n  statement: Bleaching of GCaMP6s in spines is negligible over 40 trials (320 s of continuous\n    imaging).\n  source: Results, Calcium transients in dendritic spines, paragraph 1; Figure 4h\n  quote: Bleaching of GCaMP6 was negligible over 40 imaging trials (320 s of continuous imaging\n- id: fig4ik-persistent-spines\n  statement: Among persistent spines the fraction responding was stable over a week (37/139 on day\n    1, 34/139 on day 8); 65% of responders responded again a week later, mostly with the same\n    orientation tuning.\n  source: Results, Calcium transients in dendritic spines, paragraph 2; Figure 4i-k\n  quote: The percentage of spines that responded to visual stimulation was stable over a week\n    (37/139 on day 1; 34/139 on day 8). Spines that responded during one imaging session were also\n    likely to respond a week later (65%)\n  expected:\n  - quantity: responsive persistent spines, day 1\n    value: 37\n    unit: spines of 139\n  - quantity: responsive persistent spines, day 8\n    value: 34\n    unit: spines of 139\n  - quantity: responders on one day responding a week later\n    value: 65\n    tolerance: 6.5\n    unit: percent\n- id: fig5-spine-tuning-predicts-soma\n  statement: For each of 5 tuned neurons (OSI 0.91 +/- 0.04), orientation tuning averaged over its\n    spines (mean 201 spines, range 120 to 298) is biased towards the neuron's own preferred\n    orientation, with smaller modulation depth than the soma.\n  source: Results, Calcium transients in dendritic spines, paragraph 3; Figure 5e, f\n  quote: For individual neurons, the orientation tuning averaged across all spines was biased\n    towards the orientation tuning of the parent neurons ( Fig. 5e, f ) (p < 0.01, Wilcoxon rank sum\n    test), although the modulation depth for spines was smaller (p < 0.01, Wilcoxon rank sum test)\n  statistics:\n  - about: spine-averaged tuning biased towards the parent's preferred orientation\n    test: Wilcoxon rank sum test\n    p: 0.01\n    p_relation: \"<\"\n    n: 5 neurons\n  - about: modulation depth, spines against soma\n    test: Wilcoxon rank sum test\n    p: 0.01\n    p_relation: \"<\"\n    n: 5 neurons\n  expected:\n  - quantity: somatic OSI of the 5 neurons\n    value: 0.91\n    tolerance: 0.04\n    unit: OSI\n  - quantity: mean spines per neuron\n    value: 201\n    tolerance: 20.1\n    unit: spines\n- id: methods-bap-removed-spine-osi\n  statement: After removal of back-propagating action potential signals, spines are sharply tuned\n    (OSI 0.84 +/- 0.14, n = 190), comparable to V1 excitatory neurons, including spines preferring\n    the orientation orthogonal to the soma (0.82 +/- 0.16, n = 24).\n  source: Methods, Image analysis, paragraph 6\n  quote: First, BAP removed spine signals showed sharp orientation tuning (OSI = 0.84 ± 0.14, mean ±\n    s.d., n=190 spines) comparable to V1 excitatory neurons ( Supplementary Fig. 9 , p>>0.05,\n    Wilcoxon rank sum)\n  statistics:\n  - about: spine OSI against V1 excitatory neuron OSI\n    test: Wilcoxon rank sum\n    p: 0.05\n    p_relation: \">\"\n    n: 190 spines\n  expected:\n  - quantity: OSI of BAP-removed spines\n    value: 0.84\n    tolerance: 0.084\n    unit: OSI\n  - quantity: OSI of spines preferring the orthogonal orientation\n    value: 0.82\n    tolerance: 0.082\n    unit: OSI\n  criterion: The paper reports means +/- s.d.; the tolerance is 10% of the mean, as the s.d. is a\n    spread of single spines and not an uncertainty of the mean.\n- id: fig6-interneuron-dendrite-domains\n  statement: Somata of GABAergic interneurons are broadly tuned, but their dendrites have\n    orientation-tuned domains; along 104 dendrites (6.3 mm), responses were found over 5.7 mm (90%)\n    and significant tuning over 1.79 mm (28%), and 33 of 54 dendrites longer than 50 um had\n    several domains with different preferences.\n  source: Results, Calcium transients in GABAergic dendrites, paragraphs 1 and 2; Figure 6\n  quote: Visually-evoked GCaMP6s responses were detected in 5.7 mm (90 %) of dendritic length, with\n    1.79 mm (28%) showing significant orientation-tuning (p < 0.01, ANOVA across 8 conditions). The\n    majority of imaged dendrites (33/54; longer than 50 μm) had multiple domains preferring\n    different orientations\n  expected:\n  - quantity: fraction of dendritic length with responses\n    value: 90\n    tolerance: 9\n    unit: percent\n  - quantity: fraction of dendritic length orientation tuned\n    value: 28\n    tolerance: 2.8\n    unit: percent\n  - quantity: dendrites with multiple domains\n    value: 33\n    unit: of 54 dendrites\n- id: fig6-dendrite-osi\n  statement: Tuned interneuron dendritic segments have OSI 0.44 +/- 0.15, higher than interneuron\n    somata and lower than typical pyramidal neurons, and dendritic OSI and the fraction of\n    selective sites increase with distance from the soma.\n  source: Results, Calcium transients in GABAergic dendrites, paragraph 2; Supplementary Figures 12\n    and 13a\n  quote: The OSI (0.44 ± 0.15; mean ± s.d.) of tuned dendritic segments was higher than for\n    interneuron somata (p < 0.005, Supplementary Fig. 12 ), but lower than for typical pyramidal\n    neurons (p < 0.001, Supplementary Fig. 9 )\n  statistics:\n  - about: dendritic segments against interneuron somata\n    p: 0.005\n    p_relation: \"<\"\n  - about: dendritic segments against pyramidal neurons\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n    quantity: OSI of tuned interneuron dendritic segments\n    value: 0.44\n    tolerance: 0.044\n    unit: OSI\n- id: supfig13-domain-size\n  statement: Interneuron dendritic domains are 12 +/- 7 um wide (FWHM, n = 107), much larger than\n    the spacing of excitatory synapses on these dendrites.\n  source: Results, Calcium transients in GABAergic dendrites, paragraph 3; Supplementary Figure 13b,\n    c\n  quote: The sizes of individual domains (12 ± 7 μm, mean ± s.d. FWHM, n=107 domains) were\n    considerably larger than the spacing between excitatory synapses on interneuron dendrites\n  expected:\n    quantity: mean domain size, FWHM\n    value: 12\n    tolerance: 1.2\n    unit: um\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/chen-2013.yaml",
 "old_string": "GCaMP6s events with 1, 2, 3, 4, 5 APs (1 AP count)",
 "new_string": "GCaMP6s events with 1 AP"
}
```

```
The file claims/chen-2013.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/chen-2013.yaml paper/10.1038-nature12354.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/chen-2013.yaml; grep -c "criterion:" claims/chen-2013.yaml; grep -c "statistics:" claims/chen-2013.yaml; git status --short
```

```
11
5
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
?? claims/chen-2013.yaml
?? scripts
```

**Agent**

I've written `claims/chen-2013.yaml`. The quote checker reports 28 claims, 26 quotes, 7 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record (PMC3777791): main text, figure legends and Methods. The supplement PDF's extracted text is garbled by its font encoding. So I rendered its pages and read Supplementary Tables 1 to 4 and the legends of Supplementary Figures 6 to 15 from them; Table 5 wasn't needed. Because the checker can't search that garbled text, claims resting on the supplement quote the main text, or use `inferred` where no sentence states them. The paper links no analysis code; its Methods only name software (ImageJ TurboReg, MATLAB, ScanImage).

**Claims:** 28 in total. 26 have quotes and 2 use `inferred`: the in-vivo rise and decay times, and the GCaMP6m row, both of which appear only in Supplementary Table 3. 5 claims carry statistics and 11 have criteria.

- **Testable on cai-1:** 9 claims on Figure 3 and Supplementary Figures 10 and 15 (GCaMP6s, GCaMP6f and GCaMP5K cells). They cover single-spike amplitude, the "more than 6 times GCaMP5K" ratio, detection efficiency, rise and decay times, the Fig. 3e event counts, temporal resolution and neuropil subtraction.
- **Not in the dataset:** GCaMP6m cells (one claim), plus the culture screen, protein biophysics, fly and fish experiments, population imaging, chronic imaging, spines and interneuron dendrites. These are included so the main findings are covered.

**Details the paper leaves open, with the readings named:**
- **F0 for single-spike ΔF/F0:** (a) the 10 frames before the spike; (b) the 2 s before the grating.
- **Peak:** (a) from the cell's average trace; (b) per event, then averaged. Per-cell summary is mean or median, since the Fig. 3d legend says "Median".
- **Rise and decay times in vivo:** not defined. Rise is spike to peak; half-decay is measured from (a) the peak or (b) the spike.
- **Isolating single spikes:** (a) no spike within 1 s on either side; (b) none within the 70-frame window.
- **Noise segments:** (a) non-overlapping; (b) at every frame offset. **Threshold:** (a) per cell; (b) pooled per sensor.
- **GCaMP5K frame rate** is not given (the data are from ref. 16). The detection windows are kept either as frame counts or as 0.17 s and 1 s.
- **Fig. 3e "250 ms bin":** (a) tiled bins; (b) bins starting at a burst's first spike, after a quiet period.
- **Supplementary Figure 10 resolution** is judged by eye in the paper, and the criterion keeps it that way.
- **Neuropil claim:** the paper shows only one example cell. The comparison measure in the criterion (correlation with the spike train) is a standard choice the paper doesn't make, and the outcome is marked as resting on it.

**Missing from the paper:** Supplementary Table 3 doesn't say whether its ± values are s.e.m. I used them as tolerances, reading them as s.e.m. from the Figure 3f legend. The paper also gives no per-row n beyond the Figure 3d cell counts.

## End of run

39 turns, 4 minutes, $1.54 at API prices, result: success.
