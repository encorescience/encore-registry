# gou-2024 · claims · run 48284284786

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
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

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c paper/*.txt; cat paper/10.1016-j.cub.2024.10.053.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2024.10.053.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2024.10.053.txt",
 "offset": 330,
 "limit": 550
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, STAR Methods and Supplemental Information (Figs S1 to S7) are all present. Next I'll read the linked code and the figure pages for significance marks.

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/ClarkLabCode/SparsityLNL && cd SparsityLNL && git log -1 --format='%H %ad' && find . -type f -not -path './.git/*' | head -50; curl -s https://api.dandiarchive.org/api/dandisets/001205/ | python -c "import sys,json;d=json.load(sys.stdin);print(d['draft_version']['name'])"; curl -s "https://api.dandiarchive.org/api/dandisets/001205/versions/draft/info/" | python -c "import sys,json;d=json.load(sys.stdin);print(d['metadata'].get('description'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s https://api.github.com/repos/ClarkLabCode/SparsityLNL | head -20; curl -s https://api.github.com/users/ClarkLabCode/repos?per_page=100 | grep -i '"name"' | grep -i spars; curl -sI "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.t1g1jwtbs" | head -3
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.t1g1jwtbs" | python -m json.tool | head -60; curl -s "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.t1g1jwtbs/versions" | python -c "import sys,json;d=json.load(sys.stdin);[print(v['_links']['self']['href'],v.get('versionNumber'),v.get('publicationDate')) for v in d['_embedded']['stash:versions']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://datadryad.org/api/v2/versions/402168" | python -c "import sys,json;d=json.load(sys.stdin);print(d.get('abstract'));print(d.get('usageNotes'));print(d.get('methods'))" | head -80; curl -s "https://datadryad.org/api/v2/versions/402168/files?per_page=100" | python -c "import sys,json;d=json.load(sys.stdin);[print(f['path'],f['size'],f['_links']['stash:download']['href']) for f in d['_embedded']['stash:files']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL "https://datadryad.org/api/v2/files/4404320/download" -o README.md && cat README.md; curl -sL "https://datadryad.org/api/v2/files/4404307/download" -o sp.zip; ls -la sp.zip; file sp.zip
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -o r.md -w "%{http_code}\n" "https://datadryad.org/downloads/file_stream/4404320"; head -c 600 r.md; echo; curl -sL -o z.zip -w "%{http_code}\n" "https://datadryad.org/stash/downloads/file_stream/4404307"; file z.zip
```

Result: the fetched text is not kept.

**Agent**

Neither linked code source can be read from here: the GitHub repo returns 404 and Dryad downloads need authentication. I'll record that and work from the paper and figures alone.

**Agent calls Bash**

```bash
cd paper && python -c "
import pypdf;r=pypdf.PdfReader('10.1016-j.cub.2024.10.053.supp-mmc4.pdf');print(len(r.pages))
for i,p in enumerate(r.pages):
  t=(p.extract_text() or '')[:80].replace('\n',' ');print(i+1,t)
" 2>&1 | head -50; which pdftoppm
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import pypdf;r=pypdf.PdfReader('10.1016-j.cub.2024.10.053.supp-mmc4.pdf');print(len(r.pages))
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pypdf'
```

**Agent calls Bash**

```bash
cd paper && which pdftoppm pdfinfo pdftotext mutool; pdfinfo *.pdf 2>/dev/null | grep Pages; python -c "import fitz" 2>&1
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.cub.2024.10.053.supp-mmc4.pdf",
 "pages": "3-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip install -q pypdf pymupdf 2>&1 | tail -2; python -c "
import fitz;d=fitz.open('paper/10.1016-j.cub.2024.10.053.supp-mmc4.pdf');print(len(d))
for i,p in enumerate(d): print(i+1,p.get_text()[:70].replace('\n',' '), len(p.get_images()))
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/py pymupdf 2>&1 | tail -2; PYTHONPATH=$TMPDIR/py python -c "
import fitz;d=fitz.open('paper/10.1016-j.cub.2024.10.053.supp-mmc4.pdf');print(len(d))
for i,p in enumerate(d): print(i+1,p.get_text()[:70].replace('\n',' '), len(p.get_images()))
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pg && PYTHONPATH=$TMPDIR/py python -W ignore -c "
import pymupdf;d=pymupdf.open('paper/10.1016-j.cub.2024.10.053.supp-mmc4.pdf')
import os
for i in [3,5,7,9,10,11,28,30,33,36,38]:
  d[i-1].get_pixmap(dpi=170).save(os.environ['TMPDIR']+f'/pg/p{i}.png')
"; ls $TMPDIR/pg
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
PYTHONPATH=$TMPDIR/py python -W ignore -c "
import pymupdf,os;d=pymupdf.open('paper/10.1016-j.cub.2024.10.053.supp-mmc4.pdf')
for i in [4,6,8,12]:
  d[i-1].get_pixmap(dpi=170).save(os.environ['TMPDIR']+f'/pg/p{i}.png')
for i in range(1,13):
  t=d[i-1].get_text(); print(i, [l for l in t.split('\n') if l.startswith('Figure ')][:3])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p9.png"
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
 "file_path": "/tmp/claude-1001/pg/p33.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p36.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p38.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
head -60 claims/bakker-2025.yaml; grep -h -o "^  [a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -30; grep -h -o "^    [a-z_]*:" claims/*.yaml | sort | uniq -c | sort -rn | head -30; sed -n 1,60p tools/claims_check.py
```

```
# Claims for Bakker, Lesage, Vanni et al. (2025), Neurophotonics 12(S1), S14606,
# doi:10.1117/1.nph.12.s1.s14606, on DANDI:001210.
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC11792086, JATS
# flattened to paper/10.1117-1.nph.12.s1.s14606.txt). Main text, Methods, Results, Discussion,
# figure legends and Appendices A to K, which hold the paper's supplementary figures and tables
# (Table 1 A and B, Table 2, the Table 3 and 4 legends). No PDF was supplied. The p- and q-values
# of Tables 3 and 4 are flattened into a long list in the text and were not used cell by cell;
# their legends and the Results state the outcome. Figures were not seen; the claims that rest
# on a figure quote its legend or the Results sentence that cites it.
#
# Code read: github.com/marl1bakker/CaCl_P2 at commit ebeb6fe0711dab42bd3fccc4dfdd55e50273c4e1
# (2024-11-11), the MATLAB code the Methods link. It holds the preprocessing (MarkMovedFrames,
# MakeOutlierMask, Coregistration, ClusterRois), seeds and timecourses (GetSeeds, GetTimecourses,
# CorrMatricesAllAcq), event detection and NVC parameters (GeneralFunctions/GetAverageCurves.m,
# GetSpecs inside it; NumberOfActivations.m), the statistics (NVC_in_RS_sham/StatsNVCinRS.m,
# Pipeline_CaCl_GCaMP/StatsNVCinCaClvsSham.m, CorrMatricesStats.m, CorrMatricesStatsA1A2A3.m,
# CombinedMovementPlot.m), the ultrasound GUI (USGui) and the NWB conversion for DANDI
[... 148 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:12000])"; cat papers/datasets/gou-2024.yaml 2>/dev/null
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 141 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^schema_version\|^dataset\|^paper:\|^claims:" claims/bakker-2025.yaml; grep -n "Methods fixed\|common method" claims/bakker-2025.yaml | head -5; sed -n '/^claims:/,/^- id/p' claims/bakker-2025.yaml | head; awk '/^claims:/{f=1} f' claims/bakker-2025.yaml | sed -n 2,40p
```

```
100:schema_version: 2
101:dataset:
104:paper: doi:10.1117/1.nph.12.s1.s14606
105:claims:
42:# Methods fixed by the paper and its code (cited in the criteria as "the common method"):
116:  criterion: Sham mice, A1, whole-brain event-locked curves by the common method (opening
152:  criterion: Sham mice, A1, group-average whole-brain curves (common method). "Around baseline"
164:  criterion: Sham mice, A1, whole-brain GCaMP event-locked curve (common method), values relative
240:  criterion: Sham mice, A1, the nine parameters per mouse and ROI (common method, GetSpecs), and
claims:
- id: fig2-nvc-present-rest
- id: fig2-nvc-present-rest
  statement: In the resting state, spontaneous GCaMP activations are followed by an increase in
    HbO and a decrease in HbR in the whole-brain average of Sham mice at the first acquisition,
    and all mice show similar dynamics.
  source: Results, Neurovascular Coupling in Sham, Spontaneous GCaMP Activation, paragraph 2;
    Figure 2A and 2B
  quote: As expected, we found neurovascular coupling to be present in the resting state, with a
    typical increase in HbO and a decrease in HbR after spontaneous GCaMP activity. As seen in Fig.
    2(a) [and Fig. 10(a) in Appendix E ], all mice show similar dynamics.
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "LNL\|simulat" claims/*.yaml | head; grep -h -B2 -A3 "^  where:" claims/*.yaml | grep -i -A3 -B3 "model\|simulat\|no data" | head -40
```

```
claims/alonso-2020.yaml
claims/andrews-2024.yaml
claims/athalye-2023.yaml
claims/bezaire-2016.yaml
claims/bianchi-2022.yaml
claims/bouchard-2013.yaml
claims/brudner-2026.yaml
claims/bruno-2017.yaml
claims/buccino-2020.yaml
claims/buccino-2024.yaml
    50% of the granule cell population ( Extended data Fig. 3 )
  data: elsewhere
  where: GitHub braingeneers/AndrewsGengVoitiukEtAl_SourceCode at commit 6865bf68cc3c8ea36a9b4f853b9248288fa1e52b,
    Simulation directory (model code, rerun)
  criterion: Run Simulation/simulation.py as published (NEST 3.4, NESTML, 1000 granule and 12
    basket cells, channel reversal -85 mV, 20 pS, decay 50 ms, first second discarded; Methods,
--
    microglia-specific markers that are not expected to be expressed in neurons.
--
--
[... 30 more lines not kept]
```

**Agent**

Now measuring the shaded analysis windows in Figs S4, S6B, S7C/D and 7G, which the Methods leave numerically unstated.

**Agent calls Bash**

```bash
PYTHONPATH=$TMPDIR/py python -W ignore -c "
import pymupdf,os;d=pymupdf.open('paper/10.1016-j.cub.2024.10.053.supp-mmc4.pdf')
p=d[32]; r=p.rect; print(r)
clip=pymupdf.Rect(r.x0, r.y0+r.height*0.40, r.x1, r.y0+r.height*0.73)
p.get_pixmap(dpi=300,clip=clip).save(os.environ['TMPDIR']+'/pg/s4win.png')
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/s4win.png"
}
```

Result: no output.

## Prompt

[Image: original 2550x1089, displayed at 2000x854. Multiply coordinates by 1.27 to map to original image.]

**Agent calls Write**

```json
{
 "file_path": "claims/gou-2024.yaml",
 "content": "# Claims for Gou, Matulis and Clark (2024), Current Biology 34, 5697-5713,\n# doi:10.1016/j.cub.2024.10.053, on DANDI:001205.\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-09, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the accepted author manuscript in PubMed Central (PMC11834764, JATS flattened to\n# paper/10.1016-j.cub.2024.10.053.txt): Summary, Results, Discussion, STAR Methods, figure\n# legends, and the Supplemental Information (Figures S1 to S7 legends, from mmc4.pdf). The PDF\n# paper/10.1016-j.cub.2024.10.053.supp-mmc4.pdf (Document S2, the version of record plus the\n# Supplemental Information) was opened only to read figure panels: the significance marks of\n# Figures 1H, 1M, 3C, 5D, 7B, S4D-L, S6B and S7C-D, the fill fraction and sparsity index legends,\n# and the shaded analysis windows of Figures 5B, 7G, S4D-L, S6B and S7C-D. Videos S1 and S2 were\n# not seen; their legends are in the text.\n#\n# Code: the paper links github.com/ClarkLabCode/SparsityLNL (the LNL model) and Dryad\n# doi:10.5061/dryad.t1g1jwtbs (MATLAB figure code and processed data). On 2026-12-09 the GitHub\n# repository returned 404 (not found) and the Dryad files (README.md, sparsity_Dryad_upload.zip,\n# version 4 of 2025-10-13) could not be downloaded without a login. No code was read, so every\n# method below comes from the paper alone, and details the code might settle are named as open.\n#\n# Data the paper used: female Drosophila melanogaster, 2 to 7 days after eclosion, two-photon\n# imaging (~13 Hz, ScanImage) of the right optic lobe while visual stimuli were projected on a\n# panoramic screen (180 Hz refresh; full-field stimuli updated at 30 Hz, moving stimuli at 180\n# Hz; mean ~80 cd/m2). Indicators and cell types (STAR Methods, genotype table): Mi1 with\n# GCaMP6f (Figures 1, 2, 5, 6C, S1K, S2A-E, S6), GCaMP7b (S2F-L), ArcLight (4A, S4D), iGluSnFR at\n# Mi1 dendrites (S4C, S4L), GACh3.0 at Mi1 axons (4C, S4F), GCaMP6f with ChrimsonR and a 690 nm\n# laser (Figure 3); L1 (4B, S4E), L3 (S4A, S4J), L5 (S4B, S4K), Tm1 (4E, S4H, S4M-N, 6E), Tm2 (4F,\n# S4I, 6F), Tm3 (4D, S4G, 6D) with GCaMP6f; T4 and T5 with sparse GCaMP6f (SPARC) (Figures 7, S7).\n# Fly counts are in each claim. Stimuli: full-field ternary noise at fill fractions 1/30, 2/30,\n# 4/30, 8/30, 15/30 and 30/30, 30 s epochs with 2 s gray between; the same with uniform noise\n# contrasts (S1I-K); ternary noise at fill fractions 1/30 and 30/30 with contrasts 0.1, 0.2, 0.4,\n# 0.8 and 1 (Figure 2A-E, S2A-E, S4M-N); dense binary noise with transition frequency 1 to 30 Hz\n# (Figure 2G-I); one-dimensional ternary noise of 5 degree vertical bars at 1/30 and 30/30\n# (Figure 5); moving bar arrays (5 degree bars, 60 deg/s, fill fractions 1/12 to 12/12; legends\n# list 1/12, 2/12, 4/12, 6/12, 8/12, 12/12) (Figures 6, 7C-H, S6A-B, S7); the same at 1/12 and\n# 12/12 and 30 to 240 deg/s (S6C); a single light or dark bar at 7.5 to 240 deg/s (Figure 7A-B).\n# Probe stimuli for ROI selection: full-field flashes (2 s period), wide and fast moving bars,\n# square wave gratings and moving edges. Measured variable: ROI fluorescence as dF/F. The natural\n# scenes of Figures 1A-B and S1A-C come from an outside database (Meyer et al., ref 49), not from\n# the paper's recordings. The dandiset's title and description are the paper's title and\n# abstract; it is meant to hold the raw imaging data. Which experiments it holds is the author's\n# to find.\n#\n# Common method (cited in the criteria as M1 to M8), from the STAR Methods unless said otherwise.\n#   M1 ROIs. Watershed ROIs, background subtraction, dF/F with F0 an exponential fitted to the\n#      gray interleave epochs (Imaging data analysis). Selection: full-field-flicker cells, the\n#      30% of ROIs per fly with the most positive (ON cells Mi1, Tm3, L5) or most negative (OFF\n#      cells L1, L3, Tm1, Tm2) light-minus-dark flash response, then responses above \"a predefined\n#      threshold\" to at least two moving bar directions; the threshold is not given (open; the\n#      author takes the ROIs as the dataset marks them if it does, and otherwise states the\n#      threshold chosen). Moving bar and receptive field cells, mean probe correlation above a\n#      threshold \"between 0.2 and 0.3\" (readings 0.2, 0.25, 0.3). T4 and T5, grating\n#      correlation > 0.3, |DSI| > 0.3, ESI > 0.3 (T4) or < -0.3 (T5).\n#   M2 Fly as unit. ROI responses averaged within each fly; flies are the independent samples\n#      (Quantification and statistical analysis).\n#   M3 Full-field filters. Per fill fraction epoch, OLS regression of the response on the\n#      preceding stimulus, 60 lags (2 s at 30 Hz), N usually 3600 pairs per condition. Open,\n#      how imaging frames (~13 Hz) are paired with 30 Hz stimulus frames; readings (a) response\n#      interpolated to the 30 Hz stimulus frames, (b) stimulus history taken at each imaging\n#      frame's time. N = 3600 per condition at 30 Hz suggests (a). Whether an intercept is fitted\n#      is not stated; fitting one is a standard choice that cannot change the shape.\n#   M4 Moving bar filters. Reverse correlation k(tau) = <s(t - tau) r(t)> / var(s), lags to 2 s,\n#      with s the contrast at the ROI's receptive field location, aligned from the probe\n#      response (Imaging data analysis). The time base of s is open (stimulus at 180 Hz, or the\n#      sequence of bars at 12 per second); report which is used.\n#   M5 Impulse responses. Mean response in the window after each light or dark frame (or bar\n#      reaching the receptive field), per epoch; \"baseline-subtracted\" is not defined; readings\n#      (a) minus the mean response before the flash (figures show -0.3 to 0 s), (b) minus the\n#      epoch's mean response. The figures plot -0.3 to 2 s.\n#   M6 Shape index (A - B)/(A + B), A and B the unsigned areas of the filter's first and second\n#      lobes (Assessing the degree of sparsity adaptation). Lobe bounds are open; readings (a)\n#      lobes bounded by zero crossings of the filter after time 0, B taken as 0 when there is\n#      no second lobe, (b) the total area of the filter with the sign of the first lobe against\n#      the total area of the opposite sign (\"the fraction of the filter area in the positive\n#      versus negative lobe\", Results, Mi1 calcium measurements, paragraph 2).\n#   M7 Window shape test (Figures S4, S6, S7). Each fly's filter divided by its first peak\n#      (figures show OFF cells' first lobe at -1, so readings (a) divided by the signed peak,\n#      (b) by its absolute value), then the mean over \"a defined time window following the\n#      initial peak\", sparse against dense. The windows are given only as shaded areas; their\n#      approximate bounds as read from the PDF figures are in each criterion and are a reading\n#      of the figure; the author reports the result for bounds 0.05 s wider and narrower too.\n#   M8 Tests. Wilcoxon signed-rank tests across flies, the test every legend names. The\n#      Quantification section reads \"Wilcoxon signed-rank tests (unpaired data) and Wilcoxon\n#      rank-sum tests (paired data)\", which swaps the usual use; for paired comparisons (same\n#      flies) the signed-rank test is used, for unpaired groups the rank-sum test. Two-sided,\n#      p < 0.05, with the paper's star levels reported (* 0.05, ** 0.01, *** 0.001).\nschema_version: 2\npaper: doi:10.1016/j.cub.2024.10.053\nclaims:\n- id: fig1b-natural-sparsity-varies\n  statement: The sparsity index of patches of natural scenes varies substantially across scenes\n    and spatial scales (5, 21 and 41 degree patches), and sparsity and contrast are distinct\n    properties of a patch.\n  source: Results, Sparsity varies within natural scenes, paragraph 1; Figures 1A, 1B, S1A-C\n  quote: The distribution of sparsity at different spatial scales over many images ( Figure 1B )\n    revealed substantial variability in sparsity across scenes.\n  data: elsewhere\n  where: The panoramic natural scene database of Meyer et al. (ref 49); the paper gives no\n    archive or version. 44 images, indoor and architectural scenes left out, not listed.\n  criterion: Natural scene characterization (STAR Methods), patches of 5, 21 and 41 degrees,\n    local contrast against the patch mean, contrasts below c0 = 0.01 set to 0, patches with all\n    zero contrasts left out, SI = 1 - mean|c| / sqrt(mean c^2). Reproduced when the SI\n    distributions span from near 0.1 to above 0.5 at every patch size and the SI is weakly\n    related to RMS contrast (|Spearman r| < 0.5 over patches). The paper gives no test; the\n    0.5 bound and the r bound are choices made here, as the figure shows a spread and no\n    number. The image selection is not reproducible exactly.\n- id: stim-sparsity-index-values\n  statement: The sparsity index of the ternary stimuli follows from the fill fraction F; the\n    sparsest full-field epoch (F = 1/30) has SI of about 0.82 and the sparsest moving bar epoch\n    (F = 1/12) has SI 0.71, and F = 1 gives SI 0.\n  source: STAR Methods, Natural scene characterization, paragraph 4; Results, Neurons adapt to\n    the sparsity of moving stimuli, paragraph 1; Figure 1G legend key\n  quote: For example, in the sparsest epoch of the full field ternary noise stimuli, the fill\n    fraction was set to 1/30, and the corresponding sparsity index would be ~0.82\n  expected:\n  - quantity: SI of the 1/30 full-field ternary epoch\n    value: 0.82\n    tolerance: 0.082\n  - quantity: SI of the 1/12 moving bar epoch\n    value: 0.71\n    tolerance: 0.071\n  criterion: SI computed from the stimulus contrasts of each epoch in the dataset, with the\n    Methods formula. The text prints the relation as \"SI = 1 - F\", which gives 0.97 for 1/30;\n    the printed values (0.82, 0.74, 0.63, 0.48, 0.29, 0 in the Figure 1G key; 0.71, 0.59, 0.42,\n    0.29, 0.18, 0 in Figure 7C) match 1 - sqrt(F), so the square root was lost in extraction.\n    Reproduced when both values are within tolerance.\n- id: fig1g-mi1-filter-shape-changes\n  statement: Mi1 calcium filters change shape with sparsity, acquiring a large negative lobe for\n    sparse stimuli and becoming monophasic for dense stimuli.\n  source: Results, Mi1 calcium measurements show strong sparsity adaptation, paragraph 2;\n    Figure 1G\n  quote: The filters changed shape substantially as the fill fraction decreased and the stimulus\n    became sparser, acquiring a large negative lobe under sparse conditions ( Figure 1G ).\n  depends_on:\n  - fig1h-mi1-shape-index\n  criterion: Mi1 GCaMP6f, full-field ternary noise, 16 flies (M1 to M3). Reproduced when the\n    across-fly mean filter at 1/30 has a negative lobe after the positive one whose minimum is\n    below -0.5 times the positive peak, and the 30/30 filter's minimum after its peak is above\n    -0.2 times the peak. These ratios are choices made here (Figure 1G shows about -1 and 0);\n    the shape index test is fig1h-mi1-shape-index.\n- id: fig1h-mi1-shape-index\n  statement: The Mi1 filter shape index is near -1 for sparse stimuli and approaches 1 for dense\n    stimuli, differing significantly between the 1/30 and 30/30 fill fractions.\n  source: Results, Mi1 calcium measurements show strong sparsity adaptation, paragraph 2;\n    Figure 1H\n  quote: When the input was sparse, the filter's prominent negative lobe led to a shape index\n    near −1. However, with denser stimuli, the filter became less biphasic and the shape index\n    approached 1.\n  statistics:\n  - about: shape index, 1/30 against 30/30 (bracket in Figure 1H)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.001\n    p_relation: \"<\"\n    n: 16 flies\n  criterion: Per fly shape index (M6) of the filters of M3, each fill fraction. Reproduced when,\n    under a reading of M3 and M6, the across-fly mean is negative at 1/30 and positive at\n    30/30, rises from 1/30 to 30/30 (Spearman correlation of the six means with fill fraction\n    above 0), and the signed-rank test (M8) of 1/30 against 30/30 gives p < 0.001; partially\n    reproduced when all hold but p is between 0.001 and 0.05.\n- id: fig1ij-mi1-baseline-rises\n  statement: The baseline Mi1 calcium signal increases with increasing fill fraction.\n  source: Results, Mi1 calcium measurements show strong sparsity adaptation, paragraph 3;\n    Figures 1I and 1J\n  quote: The baseline calcium signal increased with increasing fill fraction, indicating increased\n    calcium.\n  criterion: Per fly mean dF/F over each fill fraction epoch (M1, M2), 16 flies. The paper gives\n    no test; a signed-rank test (M8) of 30/30 against 1/30 and the Spearman correlation of the\n    six across-fly means with fill fraction are the choices made here. Reproduced when the\n    30/30 baseline is higher at p < 0.05 and the correlation is positive. The impulse response\n    pre-flash level (Figure 1I, J) is shown as a variant.\n- id: fig1kl-mi1-sparse-impulse-shapes\n  statement: For sparse stimuli, light flashes initially increase and then suppress Mi1 calcium,\n    while dark flashes cause a small initial suppression followed by a large activation.\n  source: Results, Mi1 calcium measurements show strong sparsity adaptation, paragraph 3;\n    Figures 1K, 1L and 1M left\n  quote: In the sparse condition, light impulses initially increased and subsequently suppressed\n    the calcium activity it in Mi1 cells, while dark impulses elicited a small initial suppression\n    followed by a large activation\n  criterion: Baseline-subtracted impulse responses (M5) at 1/30, across-fly mean, 16 flies.\n    Reproduced when, under a reading of M5, the light response has a positive peak within 0.5 s\n    followed by a negative minimum, and the dark response has a negative minimum before a\n    positive peak whose height exceeds the size of that minimum. Per fly, the dark positive\n    peak against zero by a signed-rank test (M8) is reported as support.\n- id: fig1m-dark-peak-lags\n  statement: In the sparsest condition, the Mi1 dark impulse response peaks far later than the\n    light impulse response, even after the light response is shifted by one frame to align it\n    with the luminance increment at the end of the dark flash.\n  source: Results, Mi1 calcium measurements show strong sparsity adaptation, paragraph 3;\n    Figure 1M\n  quote: However, the dark impulse response peak lagged far behind the light impulse response\n    peak, even after aligning the light impulse response with the trailing luminance increment (\n    Figure 1M ).\n  statistics:\n  - about: peak time, one-frame shifted light against dark impulse response, 1/30\n    test: Wilcoxon signed-rank test across flies\n    p: 0.001\n    p_relation: \"<\"\n    n: 16 flies\n  depends_on:\n  - fig1kl-mi1-sparse-impulse-shapes\n  criterion: Per fly baseline-subtracted impulse responses at 1/30 (M5); light response shifted\n    by one stimulus frame (1/30 s, Figure 1M legend); peak time the time of the maximum after 0.\n    Reproduced when the dark peak is later in the across-fly mean and the signed-rank test (M8)\n    gives p < 0.001; partially reproduced for p between 0.001 and 0.05. Figure 1M shows means\n    near 0.17 s and 0.55 s, read from the figure and not used as targets.\n- id: fig1n-mi1-dense-symmetric\n  statement: For dense stimuli the Mi1 light and dark impulse responses are symmetrical about the\n    baseline, light flashes increasing and dark flashes decreasing activity.\n  source: Results, Mi1 calcium measurements show strong sparsity adaptation, paragraph 3;\n    Figure 1N\n  quote: Conversely, in the dense condition, the impulse responses were symmetrical about the\n    baseline activity, with light and dark impulses resulting in more and less activity ( Figure\n    1N ).\n  criterion: Baseline-subtracted impulse responses (M5) at 30/30, across-fly mean. Reproduced\n    when the light response has a positive peak and the dark a negative one within 0.5 s, and\n    the correlation between the light response and the negated dark response over 0 to 2 s is\n    above 0.9. The paper notes that this symmetry is imposed by the dense binary stimulus (STAR\n    Methods, NL model), so the claim is mostly a check of the analysis.\n- id: figs1k-mi1-uniform-noise\n  statement: With contrasts drawn from a uniform distribution, which does not impose symmetry,\n    Mi1 responses to sparse and dense stimuli still differ markedly, and dense light and dark\n    impulse responses are close to equal and opposite.\n  source: Results, Mi1 calcium measurements show strong sparsity adaptation, paragraph 4;\n    Figure S1K\n  quote: However, when we changed the stimulus to a uniform distribution of luminance levels,\n    which does not impose the symmetry, responses to sparse and dense stimuli were still markedly\n    different and the responses to the dense stimulus were predominantly linear ( Figures S1I –\n    K ).\n  criterion: Mi1 GCaMP6f, full-field uniform noise sparsity sweep, 7 flies. Impulse responses\n    (M5) for contrast bins; the bins are not given in the paper (open; readings, four equal bins\n    on each side of 0, or bins of width 0.25 from -1 to 1). Reproduced when, under a reading,\n    at the densest epoch the response to the brightest bin and the negated response to the\n    darkest bin correlate above 0.8 over 0 to 2 s, and at the sparsest epoch the darkest bin's\n    response has a delayed positive peak (after 0.2 s) larger than any positive peak of the\n    dense darkest-bin response. The thresholds are choices made here.\n- id: fig2c-shape-independent-of-contrast\n  statement: Across contrasts from 0.1 to 1, Mi1 filters to sparse stimuli keep a prominent\n    negative lobe and filters to dense stimuli stay monophasic, so the two filter shapes are\n    independent of contrast.\n  source: Results, Sparsity adaptation is distinct from contrast adaptation, paragraph 1;\n    Figures 2A-C\n  quote: We plotted the shape index of the filters for sparse and dense stimuli, which revealed\n    two distinct shapes, consistent over contrast values ( Figure 2C ).\n  criterion: Mi1 GCaMP6f, ternary noise with contrast sweep, 7 flies; per fly filters (M3) and\n    shape index (M6) at each contrast and fill fraction. The paper gives no test. Reproduced\n    when, under a reading of M6, the across-fly mean shape index is below 0 for sparse and\n    above 0 for dense at all five contrasts; partially reproduced at four of five.\n- id: figs2b-dense-gain-varies-with-contrast\n  statement: For dense stimuli, the Mi1 filter amplitude varies with contrast, larger at lower\n    contrast, consistent with contrast adaptation.\n  source: Results, Sparsity adaptation is distinct from contrast adaptation, paragraph 1;\n    Figures 2B and S2B\n  quote: In dense stimuli, the filter amplitude varied with contrast, consistent with earlier\n    measures of contrast adaptation ( Figure S2B )\n  criterion: Dense filters of fig2c-shape-independent-of-contrast; amplitude the filter's peak\n    (the paper defines \"filter gain\" in S2A-B no further; reading (b), the L2 norm, is shown as\n    a variant). Reproduced when the across-fly mean amplitude falls with contrast (Spearman\n    correlation of the five means below 0) and the contrast 0.1 amplitude exceeds the contrast\n    1 amplitude by a signed-rank test (M8) at p < 0.05. The test is a choice made here.\n  depends_on:\n  - fig2c-shape-independent-of-contrast\n- id: fig2de-impulse-shapes-across-contrast\n  statement: Light and dark impulse responses of Mi1 keep consistent shapes across the tested\n    contrast range, for sparse and for dense stimuli.\n  source: Results, Sparsity adaptation is distinct from contrast adaptation, paragraph 1;\n    Figures 2D, 2E, S2D, S2E\n  quote: Like the filters, light and dark impulse responses to sparse and dense stimuli both had\n    consistent shapes across the tested contrast range\n  criterion: Baseline-subtracted impulse responses (M5), across-fly means, 7 flies. Reproduced\n    when, for each contrast from 0.2 to 1, the sparse dark response has a delayed positive peak\n    (after 0.2 s) and the dense dark response is negative at its extreme, and the sparse light\n    response is positive at its first extreme; contrast 0.1 is reported apart, as Figure 2D\n    shows it near noise. Partially reproduced when this holds at three of the four contrasts.\n- id: figs2-mi1-gcamp7b\n  statement: Mi1 responses measured with GCaMP7b align closely with the GCaMP6f results,\n    including the change of filter shape index with sparsity.\n  source: Results, Sparsity adaptation is distinct from contrast adaptation, paragraph 1;\n    Figures S2F-L\n  quote: Last, responses of Mi1 to the ternary noise stimulus using a different calcium\n    indicator, GCaMP7b 64 ( Figures S2F – L ) aligned closely with the earlier results ( Figure 1\n    ), indicating they do not depend strongly on the indicator.\n  criterion: Mi1 GCaMP7b, full-field ternary noise, 8 flies, analysed as fig1h-mi1-shape-index\n    and fig1ij-mi1-baseline-rises. Reproduced when the mean shape index is negative at 1/30 and\n    positive at 30/30 and rises with fill fraction, and the baseline rises with fill fraction;\n    the 1/30 against 30/30 signed-rank p is reported (the S2G legend shows no test).\n- id: fig2i-no-transition-frequency-adaptation\n  statement: Mi1 filters to dense binary stimuli whose contrast switches at 1 to 30 Hz do not\n    depend on the transition frequency, so Mi1 does not adapt to transition frequency.\n  source: Results, Sparsity adaptation depends on contrast excursions, not contrast transitions,\n    paragraph 1; Figure 2I\n  quote: We computed linear filters for the responses to these stimuli ( Figure 2I ) and found\n    that they did not depend on the transition frequencies tested, indicating that Mi1 did not\n    adapt to the transition frequency.\n  criterion: Mi1 GCaMP6f, dense noise with transition frequency sweep, 8 flies; OLS filters (M3),\n    which handle the correlated stimulus. A claim of absence for which the paper reports no\n    test; the test fixed here is the paper's signed-rank test (M8) on the per fly shape index\n    (M6) at 1 Hz against 30 Hz, p < 0.05. Reproduced when that test does not find a\n    difference and the mean shape index is positive at every frequency; the difference and the\n    shape index at every frequency are reported.\n- id: fig3b-chrimson-laser-drives-calcium\n  statement: In Mi1 neurons expressing ChrimsonR, the 690 nm laser drives a constitutive calcium\n    signal under gray stimulation that is absent without Chrimson.\n  source: Results, Optogenetic manipulation of Mi1 constrains mechanisms for adaptation,\n    paragraph 2; Figure 3B\n  quote: When neurons expressed Chrimson, the laser drove constitutive calcium signals that were\n    absent without Chrimson ( Figure 3B ).\n  criterion: Mean dF/F with the laser on during uniform gray, Mi1 > GC6f, ChrimsonR (6 flies)\n    against Mi1 > GC6f (6 flies). The paper gives no test; a rank-sum test (M8, unpaired) is\n    the choice made here. Reproduced when the Chrimson group is higher at p < 0.05 and the\n    control mean is within 0.2 dF/F of 0 (Figure 3B shows about 0); partially reproduced when\n    the Chrimson group is higher in mean but p >= 0.05.\n- id: fig3c-laser-raises-baseline\n  statement: Optogenetic activation raises the Mi1 calcium baseline for both sparse and dense\n    stimuli.\n  source: Figure 3C; Results, Optogenetic manipulation of Mi1 constrains mechanisms for\n    adaptation, paragraph 2\n  quote: We calibrated the laser intensity to match the fluorescent baseline to sparse stimuli\n    with the laser to the fluorescent baseline to dense stimuli without the laser ( Figures 3C ,\n    E and F ).\n  statistics:\n  - about: baseline, laser on against off, sparse\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: 6 flies\n  - about: baseline, laser on against off, dense\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: 6 flies\n  criterion: Per fly mean dF/F in sparse (1/30) and dense (30/30) epochs with and without the\n    laser, 6 Chrimson flies. Reproduced when the laser raises the baseline in both conditions\n    by signed-rank tests (M8) at p < 0.05 (with 6 flies the smallest two-sided p is 0.031, so\n    all six flies must agree); partially reproduced when one holds. The sparse-with-laser\n    against dense-without-laser difference, the calibration the text describes, is reported.\n- id: fig3dh-shapes-unchanged-by-laser\n  statement: With and without optogenetic activation, Mi1 filters are biphasic for sparse and\n    monophasic for dense stimuli, and the delayed positive response to sparse dark flashes\n    persists, arguing against rebound and calcium accumulation as mechanisms.\n  source: Results, Optogenetic manipulation of Mi1 constrains mechanisms for adaptation,\n    paragraph 2; Figures 3D-H\n  quote: These results demonstrate that constitutive optogenetic activation of Mi1 does not alter\n    the delayed positive responses to sparse dark flashes.\n  criterion: 6 Chrimson flies, filters (M3), shape index (M6) and baseline-subtracted impulse\n    responses (M5) at 1/30 and 30/30, laser on and off. Reproduced when, in both laser states,\n    the mean shape index is negative for sparse and positive for dense, and the sparse dark\n    response has a positive peak after 0.2 s; partially reproduced when this holds with the\n    laser off only. The laser-on against laser-off shape index, by signed-rank test, is\n    reported; the paper gives no test.\n- id: figs3-lnl-model\n  statement: A linear-nonlinear-linear model with fixed parameters reproduces the filter shape\n    change with sparsity, the baseline rise with density and the impulse response shapes, but\n    not the ordering of filter peak amplitudes nor filter shapes that hold across contrast.\n  source: Results, Optogenetic manipulation of Mi1 constrains mechanisms for adaptation,\n    paragraph 3; Figure S3; STAR Methods, Linear-nonlinear-linear (LNL) model\n  quote: The model successfully reproduces the filter shape changes with varying sparsity (\n    Figures S3B , C ); reproduces the baseline shift with denser stimuli ( Figure S3D ); and\n    reproduces the impulse response shapes with varying sparsity ( Figures S3E , F ).\n  data: elsewhere\n  where: A simulation of the model in the STAR Methods; its code, github.com/ClarkLabCode/SparsityLNL,\n    returned 404 on 2026-12-09.\n  criterion: The model as the STAR Methods give it (f1 high-pass, tau1 80 ms; rectification and\n    division by gamma 1/12; x/(1+x); f2 low-pass, tau2 150 ms; both filters unit L2 norm), run\n    on ternary noise at the six fill fractions and on the contrast sweep, analysed by M3, M5\n    and M6. The extracted text garbles the f1 and f2 formulas; the forms used are taken from\n    the LN and NL model formulas of the same section and stated. Reproduced when the shape\n    index rises from negative at 1/30 to positive at 30/30, the mean output rises with fill\n    fraction, and at 1/30 the light response is positive then negative and the dark response\n    negative then positive; the contrast sweep shows sparse filter shapes converging toward\n    dense ones at low contrast (Figure S3I legend).\n- id: figs1e-ln-model-no-change\n  statement: A simple linear-nonlinear model does not show filters that change with stimulus\n    sparsity.\n  source: Results, Mi1 calcium measurements show strong sparsity adaptation, paragraph 2; Figure\n    S1E\n  quote: A simple linear-nonlinear model does not show changing filters as stimulus sparsity\n    changes, as expected 60 ( Figure S1E ).\n  data: elsewhere\n  where: A simulation of the LN model in the STAR Methods (high-pass filter, tau 80 ms, positive\n    rectification); no code for it is linked.\n  criterion: Run the LN model on ternary noise at the six fill fractions and extract filters by\n    M3. Reproduced when the filters, each divided by its L2 norm, differ by less than 5% of\n    that norm across fill fractions (the legend says they \"fall exactly on top of one\n    another\"; 5% allows for finite stimulus length and is a choice made here).\n- id: fig4a-mi1-voltage-adapts\n  statement: Mi1 membrane voltage, measured with ArcLight, shows sparsity adaptation like its\n    calcium, with filters going from biphasic to monophasic from sparse to dense, and light and\n    dark impulse responses shaped like the calcium ones but faster.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 1; Figures 4A and S4D\n  quote: Interestingly, the voltage responses were similar to the calcium responses: they\n    transitioned from biphasic to monophasic as the stimulus changed from sparse to dense (\n    Figures 4Aii , S4D ).\n  statistics:\n  - about: post-peak window amplitude of normalized filters, sparse against dense (Figure S4D)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: 7 flies\n  criterion: Mi1 ArcLight, 7 flies, sparse (1/30) and dense (30/30). The filters were computed\n    with a method of higher temporal resolution than the frame rate (ref 73), which the paper\n    does not describe (open; readings, (a) M3 with each ROI's own line-scan time used to place\n    its samples, (b) M3 as for calcium). ArcLight fluorescence falls with depolarization, so\n    the sign is inverted to read voltage. Window test M7 over about 0.05 to 0.65 s (Figure S4D\n    shading). Reproduced when the sparse window mean is more opposite in sign to the first\n    peak than the dense one, at p < 0.05 by signed-rank test (M8), and the voltage impulse\n    responses peak earlier than the calcium ones of Figure 1 (peak times reported).\n- id: fig4b-l1-adapts\n  statement: L1 calcium shows strong sparsity adaptation, with filters changing from biphasic to\n    monophasic from sparse to dense and impulse responses like those of Mi1.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 2; Figures 4B and S4E\n  quote: L1 and L5 showed strong sparsity adaptation, since their filters changed from biphasic\n    to monophasic as the stimulus changed from sparse to dense ( Figures 4Bii , S4Bii , E , K ).\n  statistics:\n  - about: post-peak window amplitude, sparse against dense (Figure S4E)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.01\n    p_relation: \"<\"\n    n: 8 flies\n  criterion: L1 GCaMP6f, 8 flies, OFF cell selection (M1), filters M3, window test M7 over\n    about 0.2 to 0.9 s (Figure S4E shading). Reproduced when the sparse window mean (normalized\n    to a first lobe of -1) is positive and larger than the dense one, at p < 0.01 by signed-rank\n    test (M8); partially reproduced for p between 0.01 and 0.05.\n- id: figs4b-l5-adapts\n  statement: L5 calcium shows strong sparsity adaptation, with filters changing from biphasic to\n    monophasic from sparse to dense.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 2; Figures S4B and S4K\n  quote: L1 and L5 showed strong sparsity adaptation\n  statistics:\n  - about: post-peak window amplitude, sparse against dense (Figure S4K)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.01\n    p_relation: \"<\"\n    n: 10 flies\n  criterion: L5 GCaMP6f, 10 flies, ON cell selection (M1), filters M3, window test M7 over\n    about 0.1 to 1.05 s (Figure S4K shading). Reproduced when the sparse window mean is more\n    negative than the dense one at p < 0.01 by signed-rank test (M8); partially reproduced for\n    p between 0.01 and 0.05.\n- id: figs4a-l3-amplitude-not-shape\n  statement: L3 filters change their amplitude with sparsity but do not show the characteristic\n    biphasic-to-monophasic adaptation seen in the other cells.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 2; Figures S4A and S4J\n  quote: On the other hand, L3 filters changed their amplitude with sparsity changes, but did not\n    show the characteristic adaptation observed in other signals ( Figures S4Aii , S4J ).\n  statistics:\n  - about: post-peak window amplitude, sparse against dense (Figure S4J)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.01\n    p_relation: \"<\"\n    n: 8 flies\n  criterion: L3 GCaMP6f, 8 flies, filters M3. Figure S4J marks the window test (about 0.35 to\n    0.55 s) as p < 0.01, while the text says the characteristic adaptation is absent; the claim\n    is read as the absence of a second lobe of opposite sign to the first. Reproduced when the\n    sparse filter's peak magnitude exceeds the dense one's (signed-rank, M8, p < 0.05) and\n    neither the sparse nor the dense mean filter, normalized by M7, has a lobe of opposite sign\n    to the first lobe exceeding 0.2 of it. The window test of S4J is run and reported as the\n    paper's statistic; the 0.2 bound is a choice made here.\n- id: figs4c-glutamate-not-adapting\n  statement: Extracellular glutamate at Mi1 dendrites does not show the change to a biphasic\n    filter for sparse stimuli, suggesting that glutamate input to Mi1 does not adapt to\n    sparsity as Mi1 does.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 2; Figures S4C and S4L\n  quote: The glutamate signal did not show the characteristic change to a biphasic filter for\n    sparse stimuli ( Figures S4Cii – iv ), suggesting that the glutamate input to Mi1 is not\n    adapting to sparsity as Mi1 does.\n  statistics:\n  - about: post-peak window amplitude, sparse against dense (Figure S4L)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \">\"\n    n: 7 flies\n  criterion: A claim of absence. Mi1 iGluSnFR, 7 flies, filters M3, window test M7 over about\n    0.1 to 0.5 s (Figure S4L shading), signed-rank test (M8). Reproduced when the test gives p\n    >= 0.05, not reproduced when p < 0.05; the window means and their difference are reported\n    either way.\n- id: fig4c-ach-mirrors-mi1\n  statement: Acetylcholine release from Mi1 onto T4, measured with GACh3.0, shows filters and\n    impulse responses that largely mirror Mi1 calcium, so Mi1 passes its adaptation on through\n    transmitter release.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 3; Figures 4C and S4F\n  quote: The filters and impulse responses in the acetylcholine signals largely mirrored those in\n    Mi1 calcium signals.\n  statistics:\n  - about: post-peak window amplitude, sparse against dense (Figure S4F)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.01\n    p_relation: \"<\"\n    n: 9 flies\n  criterion: Mi1 GACh3.0, 9 flies, filters M3, window test M7 over about 0.15 to 0.55 s\n    (Figure S4F shading). Reproduced when the sparse window mean is negative and below the\n    dense one at p < 0.01 by signed-rank test (M8), and the sparse dark impulse response (M5)\n    has a positive peak after 0.2 s; partially reproduced when the window test holds at p <\n    0.05 only, or without the impulse response condition.\n- id: fig4d-tm3-adapts\n  statement: Tm3 neurons adapt to stimulus sparsity, though their filter shape change is less\n    pronounced than that of Mi1.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 4; Figures 4D and S4G\n  quote: Tm3 neurons adapt to stimulus sparsity, although the filter shape change is not as\n    pronounced as Mi1 ( Figure 4Dii ).\n  statistics:\n  - about: post-peak window amplitude, sparse against dense (Figure S4G)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: 11 flies\n  criterion: Tm3 GCaMP6f, 11 flies, filters M3, window test M7 over about 0.2 to 0.55 s\n    (Figure S4G shading). Reproduced when the sparse window mean is below the dense one at p <\n    0.05 by signed-rank test (M8), and the sparse-minus-dense difference of the Tm3 normalized\n    filter minimum is smaller than that of Mi1 (Figure 1 data, same normalization).\n- id: fig4ef-tm1-tm2-adapt\n  statement: In the OFF pathway, Tm1 and Tm2 both adapt to stimulus sparsity, Tm1 with stronger\n    filter shape changes than Tm2.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 4; Figures 4E, 4F, S4H, S4I\n  quote: In the OFF pathway, both Tm1 and Tm2 neurons adapt to stimulus sparsity, although Tm1\n    shows stronger filter shape changes than Tm2 ( Figures 4E , F ).\n  statistics:\n  - about: Tm1, post-peak window amplitude, sparse against dense (Figure S4H)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.01\n    p_relation: \"<\"\n    n: 9 flies\n  - about: Tm2, post-peak window amplitude, sparse against dense (Figure S4I)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: 8 flies\n  criterion: Tm1 (9 flies) and Tm2 (8 flies) GCaMP6f, filters M3, window test M7 over about\n    0.25 to 0.9 s (Tm1, S4H) and 0.1 to 0.55 s (Tm2, S4I). Reproduced when both cells' sparse\n    window means are positive and above the dense ones at p < 0.05 by signed-rank test (M8),\n    and the sparse-minus-dense window difference is larger for Tm1 than for Tm2; partially\n    reproduced when both adapt but Tm1 is not the larger.\n- id: fig4-delayed-nc-activation\n  statement: Tm1, Tm2 and Tm3 all show delayed activation to sparse impulses of their\n    non-preferred contrast.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 4; Figures 4Diii, 4Eiii, 4Fiii\n  quote: All three neurons showed delayed activation to non-preferred contrast impulses,\n    consistent with prior measurements 61 .\n  criterion: Baseline-subtracted sparse impulse responses (M5) per fly. Non-preferred contrast\n    is dark for Tm3 and light for Tm1 and Tm2. Reproduced when, for each cell type, the\n    across-fly mean non-preferred response has a positive peak later than the peak of the\n    preferred response, and the per fly peak value (maximum in 0.2 to 1.5 s) is above 0 by a\n    signed-rank test (M8) at p < 0.05; partially reproduced for two of the three.\n- id: figs4mn-tm1-contrast-sweep\n  statement: Tm1 responses to sparse and dense stimuli swept over contrast resemble those of\n    Mi1, so its sparsity adaptation is not due to the lower contrast of sparse stimuli.\n  source: Results, Sparsity adaptation occurs broadly across the motion detection circuit,\n    paragraph 4; Figures S4M and S4N\n  quote: When we swept stimulus contrast while measuring Tm1 calcium signals to sparse and dense\n    stimuli ( Figures S4M , N ), we found results similar to those in Mi1.\n  criterion: Tm1 GCaMP6f, contrast sweep, 7 flies, as fig2c-shape-independent-of-contrast with\n    the polarity inverted (first lobe negative). Reproduced when, under a reading of M6, the\n    shape index is negative for sparse and positive for dense at all five contrasts; partially\n    at four.\n- id: fig5d-rf-center-not-surround\n  statement: Sparsity strongly changes the Mi1 receptive field center from 0.5 to 1 s after the\n    stimulus, while the inhibitory surround does not differ between sparse and dense stimuli.\n  source: Results, Sparsity adaptation in Mi1 is localized to its receptive field center,\n    paragraph 1; Figure 5D\n  quote: The inhibitory surrounds were not significantly different between the two conditions (\n    Figure 5D left ), but the receptive field center from 0.5 to 1 second after the stimulus\n    depended strongly on the stimulus sparsity ( Figure 5D right ).\n  statistics:\n  - about: surround (magenta regions), sparse against dense\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \">\"\n    n: 14 flies\n  - about: center, 0.5 to 1 s (blue region), sparse against dense\n    test: Wilcoxon signed-rank test across flies\n    p: 0.001\n    p_relation: \"<\"\n    n: 14 flies\n  criterion: Mi1 GCaMP6f, one-dimensional ternary noise, 14 flies. Spatiotemporal receptive\n    fields by reverse correlation, aligned on each ROI's receptive field center, averaged\n    within fly and divided by the fly's maximum amplitude (Spatiotemporal receptive fields).\n    Center region 0.5 to 1 s (text) by about -5 to +5 degrees; surround regions about 10 to 20\n    degrees on each side by about 0.1 to 0.5 s (Figure 5B boxes, read from the figure; the\n    paper gives no numbers). Per fly mean in each region, signed-rank tests (M8). The center\n    part is reproduced when sparse is more negative than dense at p < 0.001 (partially for p\n    between 0.001 and 0.05). The surround part is a claim of absence, reproduced when its test\n    gives p >= 0.05. Both parts are needed for reproduced.\n- id: fig5c-center-biphasic-sparse\n  statement: The temporal filter at the Mi1 receptive field center is biphasic for sparse and\n    monophasic for dense one-dimensional noise, matching the full-field measurements.\n  source: Results, Sparsity adaptation in Mi1 is localized to its receptive field center,\n    paragraph 1; Figure 5C\n  quote: The temporal filters at the receptive field center closely matched the earlier calcium\n    measurements: they were biphasic under sparse conditions and monophasic under dense conditions.\n  depends_on:\n  - fig5d-rf-center-not-surround\n  criterion: The 0 degree slice of the receptive fields of fig5d-rf-center-not-surround.\n    Reproduced when the shape index (M6) of the across-fly mean slice is negative for sparse\n    and positive for dense, under a reading of M6.\n- id: fig6c-mi1-moving-bar-impulses\n  statement: With moving bars, Mi1 sparse light bars evoke transient activity that returns\n    quickly to baseline, dark bars evoke a brief negative response and a large delayed positive\n    peak, and dense light and dark bars evoke opposite responses.\n  source: Results, Neurons adapt to the sparsity of moving stimuli, paragraph 2; Figures 6Cii and\n    6Ciii\n  quote: Under sparse conditions, light and dark impulse responses looked very different, with\n    light bars evoking transient activity that returned quickly to baseline and dark bars evoking\n    brief negative responses with a large delayed positive peak. In comparison, under dense\n    conditions, the light and dark bars evoked opposite responses.\n  criterion: Mi1 GCaMP6f, moving bar sparsity sweep, 10 flies, ROI selection and alignment as M1\n    (moving bar cells), impulse responses (M5) triggered when each bar crosses the receptive\n    field center. Reproduced when at 1/12 the light response peaks positive within 0.5 s and\n    the dark response has a negative extreme before a positive peak larger than it, and at\n    12/12 the light and dark responses have extremes of opposite sign.\n- id: figs6b-moving-bar-filters-reversed\n  statement: With moving bars, filters of Mi1, Tm3, Tm1 and Tm2 change shape with fill fraction,\n    but in the reverse direction from full-field noise, denser stimuli giving more biphasic\n    filters.\n  source: Results, Neurons adapt to the sparsity of moving stimuli, paragraphs 2 and 3; Figures\n    6C-F, S6A, S6B\n  quote: Interestingly, for the filters, the trend in shape was reversed compared to earlier\n    measurements, so that denser stimuli elicited increasingly biphasic responses.\n  statistics:\n  - about: Mi1, post-peak window amplitude, 1/12 against 12/12 (Figure S6B)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: 10 flies\n  - about: Tm3, same (Figure S6B)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.05\n    p_relation: \"<\"\n    n: 6 flies\n  - about: Tm1, same (Figure S6B)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.01\n    p_relation: \"<\"\n    n: 8 flies\n  - about: Tm2, same (Figure S6B)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.001\n    p_relation: \"<\"\n    n: 12 flies\n  criterion: Moving bar filters (M4) per fly at 1/12 and 12/12, window test M7 over about 0.3 to\n    0.8 s for Mi1 and Tm3 and 0.3 to 0.75 s for Tm1 and Tm2 (Figure S6B shading). For each cell\n    type, reproduced when the dense window mean is of opposite sign to the first lobe and\n    larger in size than the sparse one, by signed-rank test (M8) at p < 0.05. The claim is\n    reproduced when all four cell types pass, partially when two or three do. Fly counts are\n    from the Figure 6 legend.\n- id: figs6c-speed-reverses-trend\n  statement: At slow bar speeds denser stimuli give more biphasic Mi1 filters, but at high speeds\n    sparser stimuli do, so bar speed combines with receptive field structure to set the filter\n    shape trend.\n  source: Results, Neurons adapt to the sparsity of moving stimuli, paragraph 2; Figure S6C\n  quote: At slow speeds, the denser stimuli yielded more biphasic filters, but at high speeds,\n    where a passing bar activates center and surround more synchronously\n  depends_on:\n  - figs6b-moving-bar-filters-reversed\n  criterion: Mi1 GCaMP6f, moving bars at 1/12 and 12/12 and 30, 60, 120 and 240 deg/s, 10\n    flies; filters M4 normalized to each fly's maximum. Measure the mean normalized filter in\n    the window after the first peak (M7; the S6C panels show no window, so 0.3 to 0.8 s as in\n    S6B, a choice made here). Reproduced when at 30 deg/s the dense mean is more negative than\n    the sparse one and at 240 deg/s the sparse mean is more negative than the dense one; per\n    fly signed-rank p values are reported (the paper gives no test).\n- id: fig7a-t4-t5-respond-to-nc\n  statement: T4 responds to isolated light bars (its preferred contrast) and also to dark bars,\n    and T5 to dark bars and also to light bars, with the non-preferred contrast responses\n    peaking later.\n  source: Results, Differential tuning to light and dark isolated moving bars, paragraph 1;\n    Figure 7A\n  quote: For both T4 and T5, the peak time in responses to NC stimuli was delayed compared to PC\n    stimuli\n  criterion: T4a and T5a (progressive, M1), single bar moving in the preferred direction at 7.5\n    to 240 deg/s, aligned on receptive field location; T4 10 flies, T5 9 flies (Figure 7A\n    legend). Reproduced when, for each cell type, the per fly maximum of the NC response at 30\n    deg/s and slower is above 0 by signed-rank test (M8) at p < 0.05, and the NC peak time is\n    later than the PC peak time at more than half of the six speeds in the across-fly mean.\n- id: fig7b-nc-tuned-slower\n  statement: In T4 and T5, maximum responses to preferred contrast bars are larger than to\n    non-preferred contrast bars, and the non-preferred contrast velocity tuning has a lower\n    center of mass, being tuned to slower velocities.\n  source: Results, Differential tuning to light and dark isolated moving bars, paragraph 1;\n    Figure 7B\n  quote: In those curves, the maximum responses to PC bars are larger than to NC bars. However,\n    the tuning to PC and NC bars differed also in their shape ( Figure 7B right ), indicating\n    that NC responses tended to be tuned to slower velocities.\n  statistics:\n  - about: T4 center of mass, PC against NC\n    test: Wilcoxon signed-rank test across flies\n    p: 0.01\n    p_relation: \"<\"\n    n: 11 flies\n  - about: T5 center of mass, PC against NC\n    test: Wilcoxon signed-rank test across flies\n    p: 0.01\n    p_relation: \"<\"\n    n: 9 flies\n  depends_on:\n  - fig7a-t4-t5-respond-to-nc\n  criterion: Tuning value per fly and speed, the mean of the response samples above 4/5 of the\n    trace's peak; center of mass log M = sum R(v) log v / sum R(v), negative R set to 0 (Tuning\n    curves and center of mass). Reproduced when, for T4 and for T5, the across-fly maximum of\n    the PC tuning curve exceeds that of NC, and the PC center of mass exceeds the NC one at p <\n    0.01 by signed-rank test (M8); partially reproduced for p between 0.01 and 0.05 or for one\n    cell type. The legends give 10 T4 flies for 7A and 11 for 7B; the author uses the flies\n    the dataset holds and reports the count.\n- id: fig7cd-t4-sparsity-adaptation\n  statement: T4 filters to moving bars change from monophasic to biphasic as fill fraction\n    increases, matching Mi1 and Tm3, and for sparse stimuli light bars activate T4 immediately\n    while dark bars first reduce activity and then activate it after a delay.\n  source: Results, Sparsity adaptation measured in T4 and T5 matches properties in upstream\n    neurons, paragraph 1; Figures 7C, 7D, S7A, S7C\n  quote: For sparse stimuli, the light bars elicited immediate activation of T4, while dark bars\n    initially reduced activity before delayed activation.\n  statistics:\n  - about: post-peak window amplitude, 1/12 against 12/12 (Figure S7C)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.001\n    p_relation: \"<\"\n    n: 11 flies\n  criterion: T4, moving bar sparsity sweep, preferred direction only, 11 flies; filters M4,\n    window test M7 over about 0.35 to 1.2 s (Figure S7C shading); impulse responses M5 at 1/12.\n    Reproduced when the dense window mean is more negative than the sparse one at p < 0.001 by\n    signed-rank test (M8), the sparse light response peaks positive within 0.5 s, and the\n    sparse dark response has a negative extreme before its positive peak; partially reproduced\n    when the window test holds at p < 0.05 only or one impulse condition fails.\n- id: fig7ef-t5-inverted-polarity\n  statement: T5 shows similar sparsity adaptation with inverted polarity, resembling Tm1 and Tm2.\n  source: Results, Sparsity adaptation measured in T4 and T5 matches properties in upstream\n    neurons, paragraph 1; Figures 7E, 7F, S7B, S7D\n  quote: T5 demonstrates similar sparsity adaptation properties with inverted polarity ( Figures\n    7E , F , S7 ), resembling responses in Tm1 and Tm2 to identical stimuli ( Figures 6E , F ).\n  statistics:\n  - about: post-peak window amplitude, 1/12 against 12/12 (Figure S7D)\n    test: Wilcoxon signed-rank test across flies\n    p: 0.001\n    p_relation: \"<\"\n    n: 12 flies\n  criterion: T5, as fig7cd-t4-sparsity-adaptation with polarities swapped, 12 flies, window\n    about 0.4 to 1.1 s (Figure S7D shading). Reproduced when the dense window mean is more\n    positive than the sparse one at p < 0.001 (M8), the sparse dark response peaks positive\n    within 0.5 s, and the sparse light response has a negative extreme before its positive\n    peak; partially reproduced as for T4.\n- id: figs7ij-t4-t5-baseline-rises\n  statement: The baseline response of T4 and T5 increases with fill fraction, as expected from\n    the stronger motion signal in denser stimuli.\n  source: Results, Sparsity adaptation measured in T4 and T5 matches properties in upstream\n    neurons, paragraph 1; Figures S7E-J\n  quote: As the density increased, the baseline response of T4 increased, as expected from the\n    stronger motion signal in the stimulus ( Figures S7E – J ) 54 .\n  criterion: Per fly mean dF/F over each moving bar epoch (preferred direction), T4 and T5. The\n    paper gives no test; Spearman correlation of the six across-fly means with fill fraction,\n    and 12/12 against 1/12 by signed-rank test (M8), are the choices made here. Reproduced when\n    both are positive and significant for T4 and for T5; partially reproduced for one.\n- id: fig7gh-t4-t5-sum\n  statement: When T4 and T5 responses are summed, as downstream neurons would, sparse bar\n    responses add to give a larger fluctuation than either cell alone, while dense light and\n    dark bar responses largely cancel, giving smaller fractional fluctuations than in T4 and T5\n    alone.\n  source: Results, Sparsity adaptation enhances responses to sparse stimuli, suppresses response\n    fluctuations to dense stimuli, paragraph 1; Figures 7G and 7H\n  quote: Since T4 and T5 are constitutively activated by dense stimuli in their preferred\n    direction, this cancellation creates smaller fluctuations in their sum than in T4 and T5\n    alone.\n  depends_on:\n  - fig7cd-t4-sparsity-adaptation\n  - fig7ef-t5-inverted-polarity\n  criterion: The across-fly mean impulse responses (not baseline-subtracted) of T4 and T5 at 1/12\n    and 12/12, and their sum. Fluctuation the mean of the response minus its pre-bar baseline\n    over about 0 to 1 s (sparse) and 0.1 to 0.5 s (dense), the Figure 7G shading; dense values\n    divided by the baseline (Figure 7H legend). Sparse part, for light and dark bars, the sum's\n    fluctuation exceeds each cell's. Dense part, readings (a) the sum's absolute fractional\n    fluctuation is below the larger of T4's and T5's, (b) below both (Figure 7H shows the\n    light bar sum near -0.055 against T4 near 0.045, so (b) fails in the figure itself). The\n    paper gives no test; the across-fly SEM of each value, by bootstrap over flies, is\n    reported. Reproduced when the sparse part holds for both polarities and the dense part\n    under a reading for both.\n- id: disc-sparse-recruits-on-and-off\n  statement: Dense light and dark stimuli give opposing responses in ON and OFF pathways, while\n    sparse light and dark stimuli recruit responses in both ON and OFF circuitry that can sum\n    constructively.\n  source: Discussion, paragraph 1\n  quote: Overall, our results show that dense light and dark stimuli lead to opposing responses in\n    the ON and OFF pathways, while sparse light and dark stimuli recruit responses in both ON and\n    OFF circuitry that can sum constructively, independent of the stimulus polarity.\n  depends_on:\n  - fig1kl-mi1-sparse-impulse-shapes\n  - fig1n-mi1-dense-symmetric\n  - fig4-delayed-nc-activation\n  - fig7cd-t4-sparsity-adaptation\n  - fig7ef-t5-inverted-polarity\n  - fig7gh-t4-t5-sum\n  criterion: A summary of the claims it depends on. Reproduced when those claims are\n    reproduced; partially reproduced when most are.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/gou-2024.yaml paper/10.1016-j.cub.2024.10.053.txt; grep -n "—\|rather\|–" claims/gou-2024.yaml | grep -v "^.*quote" | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "[^ ]: [^ ]" claims/gou-2024.yaml | grep -v "^[0-9]*:\s*#" | grep -v "^[0-9]*: *[a-z_-]*: " | grep -v "^[0-9]*: *- [a-z_]*: "
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -n ": [a-z]" claims/gou-2024.yaml | grep -v "^[0-9]*:#" | grep -vE "^[0-9]+: *(- )?[a-z_]+: "
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
awk '!/^ *#/ && !/^#/' claims/gou-2024.yaml | grep -nE "\S: " | grep -vE "^[0-9]+:\s*(- )?[a-z_]+: "
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python - <<'E'
import re
for i,l in enumerate(open('claims/gou-2024.yaml'),1):
    if l.lstrip().startswith('#'): continue
    body=re.sub(r'^\s*(- )?[a-z_]+: ','',l)
    if ': ' in body: print(i,l.rstrip())
E
```

```
391   quote: Interestingly, the voltage responses were similar to the calcium responses: they
```

**Agent calls Bash**

```bash
python - <<'E'
p='claims/gou-2024.yaml';s=open(p).read()
s=s.replace("""  quote: Interestingly, the voltage responses were similar to the calcium responses: they
    transitioned from biphasic to monophasic""","""  quote: Interestingly, the voltage responses were similar to the calcium responses ... they
    transitioned from biphasic to monophasic""")
s=s.replace("""  quote: The temporal filters at the receptive field center closely matched the earlier calcium
    measurements: they were biphasic""","""  quote: The temporal filters at the receptive field center closely matched the earlier calcium
    measurements ... they were biphasic""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/gou-2024.yaml paper/10.1016-j.cub.2024.10.053.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -c "—\|rather" claims/gou-2024.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/gou-2024.yaml'));c=d['claims'];print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c),[x['id'] for x in c if x.get('data')=='elsewhere'])"; git status --short
```

```
0
41 16 41 1 ['fig1b-natural-sparsity-varies', 'figs3-lnl-model', 'figs1e-ln-model-no-change']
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
?? claims/gou-2024.yaml
?? scripts
```

**Agent**

I wrote `claims/gou-2024.yaml` with 41 claims. The quote checker passes: 41 claims, 41 quotes, 23 statistical values, 0 problems. Nothing was committed.

**What I read:** the PubMed Central author manuscript (PMC11834764): main text, STAR Methods, figure legends, and the Supplemental Information legends for Figs S1 to S7. The supplement PDF also contains the version of record. I opened its figure pages only to read significance marks, sparsity-index keys and the shaded analysis windows.

**Code:** none could be read. The GitHub repo (ClarkLabCode/SparsityLNL) returned 404, and the Dryad deposit (doi:10.5061/dryad.t1g1jwtbs) needs a login to download. Every method comes from the paper alone, and the opening comment records this.

**Counts:**
- All 41 claims have a quote and a criterion; none needed `inferred`.
- 16 claims carry statistics. All are Wilcoxon signed-rank tests across flies, read from the stars in the figures, since the text prints no exact p-values.
- 1 claim has expected values: the stimulus sparsity indices 0.82 and 0.71.
- 3 claims are `data: elsewhere`: the natural-scene analysis (an outside database, Meyer et al., ref 49, with no archive given) and the LN and LNL model simulations.

**Details the paper leaves open, with the readings named.** The opening comment gathers the shared methods as M1 to M8, and each criterion cites them.
- **ROI selection:** the moving-bar threshold is not given, so the author uses the dataset's ROIs or states the threshold chosen. The probe-correlation cutoff is "between 0.2 and 0.3", so 0.2, 0.25 and 0.3.
- **Filter regression timing:** (a) responses interpolated to the 30 Hz stimulus frames, or (b) stimulus history taken at each imaging frame. For moving bars, the stimulus time base is either 180 Hz frames or 12 bars per second.
- **"Baseline-subtracted":** (a) minus the mean before the flash, or (b) minus the epoch mean.
- **Shape-index lobes:** (a) lobes bounded by zero crossings, or (b) total positive area against total negative area.
- **Normalizing for the window test:** by the signed first peak or by its absolute value.
- **Analysis windows** (Figs S4, S6B, S7C/D, 5D regions, 7G): shown only as shading. I give approximate bounds read from the figures, and the author also reports results with each bound shifted by 0.05 s.
- **ArcLight filters:** the paper cites a higher-resolution method (ref 73) without describing it, so (a) per-ROI line-scan timing, or (b) the standard regression.
- **Uniform-noise contrast bins:** not given; two binnings named.
- **Fig 7H dense summation:** the summed fluctuation is smaller than (a) the larger of T4 and T5, or (b) both. The figure itself fails (b) for light bars.
- **Tests the paper doesn't report:** for baselines, contrast gain, transition frequency, the Chrimson control, the speed sweep and the Fig 7H summation, I chose the paper's own Wilcoxon tests or a Spearman trend, and say so in each criterion.

**Inconsistencies in the paper, noted in the file:**
- The Methods print "SI = 1 − F", but the printed values match 1 − √F. The square root was probably lost in extraction.
- The statistics section swaps the two Wilcoxon tests ("signed-rank (unpaired)", "rank-sum (paired)"). I use signed-rank for the same flies and rank-sum for separate groups.
- Fig S4J marks the L3 window test p < 0.01, while the text says L3 lacks the characteristic adaptation. The criterion reads the claim as no opposite-sign second lobe and still reports the S4J test.
- The Fig 7A and 7B legends give different T4 fly counts (10 against 11).
- The LNL filter formulas are garbled in the text, so the criterion uses the forms given for the LN and NL models in the same section.

**Missing from the paper:** no exact p-values or test statistics anywhere, only stars. No numeric analysis windows or region bounds. And no readable code to settle any of the open details above.

## End of run

46 turns, 7 minutes, $2.84 at API prices, result: success.
