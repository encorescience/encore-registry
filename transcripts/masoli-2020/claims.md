# masoli-2020 · claims · run 49754442356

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
wc -l paper/*.txt; head -30 paper/*.txt; cat papers/datasets/masoli-2020.yaml 2>/dev/null; ls targets 2>/dev/null | head; grep -rl "CHJG-7QC" --include=*.yaml . 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('targets',d)
import sys
s=json.dumps(d)
i=s.lower().find('chjg-7qc'); print(s[max(0,i-3000):i+3000])"; grep -n -i -B2 -A10 "chjg" targets/ebrains_choices.yaml
```

```
4_1_sec_109.02_metacarp_xy_coord.csv", "size": 1852, "etag": "24f1e11d520712eb60b36eafa0bea6fd"}, {"path": "gcamp39_1024_1/gcamp39_1024_1_rtg_metacarp_xy_coord/gcamp39_1024_1_sec_129.5_metacarp_xy_coord.csv", "size": 2385, "etag": "9937dd1a9992a6d18589f254ab455c01"}, {"path": "gcamp39_1024_1/gcamp39_1024_1_rtg_metacarp_xy_coord/gcamp39_1024_1_sec_69.81_metacarp_xy_coord.csv", "size": 2266, "etag": "cc14357f8549588435321aeb9558f8b9"}, {"path": "gcamp39_1024_2", "size": 0, "etag": "d41d8cd98f00b204e9800998ecf8427e"}, {"path": "gcamp39_1024_2/gcamp39_1024_2.stk.aln.dfof.npy", "size": 1640000128, "etag": "00bab19675b093eae0fe82c296e6fdc5-313"}, {"path": "gcamp39_1024_2/gcamp39_1024_2.stk.aln.npy", "size": 820000128, "etag": "ad1f5268d9517408eddb520eb4b312fa-157"}, {"path": "gcamp39_1024_2/gcamp39_1024_2.stk.aln.png", "size": 124134, "etag": "76e986d165e2b584bdd43c394348cff5"}, {"path": "gcamp39_1024_2/gcamp39_1024_2_behavior.avi", "size": 1944539856, "etag": "f66d5ec8ca7d978f4ade79997105669c-371"}, {"path": "gcamp39_1024_2/gcamp39_1024_2_dfof.csv", "size": 8186411, "etag": "531cdeee3c9646d72fdecbd490c42ae6"}, {"path": "gcamp39_1024_2/gcamp39_1024_2_rtg_metacarp_xy_coord", "size": 0, "etag": "d41d8cd98f00b204e9800998ecf8427e"}, {"path": "gcamp39_1024_2/gcamp39_1024_2_rtg_metacarp_xy_coord/gcamp39_1024_2_sec_130.81_metacarp_xy_coord.csv", "size": 2411, "etag": "bb1b1dee135152acb78df01acc030151"}, {"path": "gcamp39_1024_2/gcamp39_1024_2_rtg_metacarp_xy_coord/gcamp39_1024_2_sec_154.53_metacarp_xy_coord.csv", "size": 2812, "etag": "5534f5b87b3970cbbefa1d62930a6d74"}, {"path": "gcamp39_1024_2/gcamp39_1024_2_rtg_metacarp_xy_coord/gcamp39_1024_2_sec_256.75_metacarp_xy_coord.csv", "size": 2311, "etag": "9acbffe4c28bf47ac79bda2afafbdbc4"}, {"path": "gcamp39_1024_2/gcamp39_1024_2_rtg_metacarp_xy_coord/gcamp39_1024_2_sec_29.55_metacarp_xy_coord.csv", "size": 2414, "etag": "03efc456d1737d4e8783e00d375e828b"}, {"path": "gcamp39_1024_2/gcamp39_1024_2_rtg_metacarp_xy_coord/gcamp39_1024
[... 13 more lines not kept]
```

**Agent**

I have the dataset's title and description: whole-cell patch-clamp of rat granule cells, with IV, 2 s current-step and 5-pulse 50 Hz EPSP protocols. Next I'm reading the paper text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-0953-x.txt",
 "offset": 30,
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s42003-020-0953-x.txt",
 "offset": 360,
 "limit": 580
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 60 https://humanbrainproject.github.io/hbp-bsp-live-papers/2019/masoli_et_al_2019/masoli_et_al_2019.html -o lp.html; ls -la lp.html; python3 -c "
import re,html;s=open('lp.html').read();t=re.sub(r'<[^>]+>',' ',s);print(re.sub(r'\s+',' ',html.unescape(t))[:6000]); print(set(re.findall(r'href=\"([^\"]+)\"',s)))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && cat lp.html; echo; curl -sL -m 60 "https://api.github.com/repos/HumanBrainProject/hbp-bsp-live-papers/contents/2019/masoli_et_al_2019" | head -60; curl -sL -m 60 "https://api.github.com/repos/HumanBrainProject/hbp-bsp-live-papers/commits?per_page=1" | head -5
```

Result: the fetched text is not kept.

**Agent**

The live-paper page now redirects to nowhere. Checking its history for the original content.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 60 "https://api.github.com/repos/HumanBrainProject/hbp-bsp-live-papers/commits?path=2019/masoli_et_al_2019/masoli_et_al_2019.html" | python3 -c "import json,sys;[print(c['sha'],c['commit']['author']['date'],c['commit']['message'][:80]) for c in json.load(sys.stdin)]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 60 "https://raw.githubusercontent.com/HumanBrainProject/hbp-bsp-live-papers/ef2fd6a724594cac3afda6179a81139ee109bb07/2019/masoli_et_al_2019/masoli_et_al_2019.html" -o lp2.html; wc -c lp2.html; python3 -c "
import re,html;s=open('lp2.html').read();t=re.sub(r'<script.*?</script>|<style.*?</style>',' ',s,flags=re.S);t=re.sub(r'<[^>]+>',' ',t);print(re.sub(r'\s+',' ',html.unescape(t))[:5000]);
print([h for h in set(re.findall(r'href=\"([^\"]+)\"',s)) if 'http' in h])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sL -m 60 "https://api.github.com/repos/HumanBrainProject/hbp-bsp-live-papers/commits?path=2020/masoli_et_al_2020/masoli_et_al_2020.html" | python3 -c "import json,sys;[print(c['sha'],c['commit']['author']['date'],c['commit']['message'][:60]) for c in json.load(sys.stdin)]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i "with_inputs\|with_labels\|elsewhere" docs/protocol.md | head -30; grep -l "with_inputs" claims/*.yaml | head -3; python tools/claims_check.py --help 2>&1 | head -20
```

```
149:     `with_labels`, `with_inputs` or `elsewhere` (step 4, and author, step
156:     rests on it. A claim on data in none of them is `data: elsewhere`, or
161:     recordings of its own, or on other data, are `data: elsewhere` when they
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
246:     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247:     `with_inputs` and `elsewhere` claims are counted apart, each group on
249:   - `with_labels` is for outside sources that only name or map codes the
279:   - `elsewhere` is for a claim whose data the dataset does not hold at
288:   - The notes of a `with_inputs` claim say which side a difference comes
299:     `data: elsewhere` instead (step 4).
claims/adams-2017.yaml
claims/alasfour-2024.yaml
claims/amjad-2025.yaml
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 236,
 "limit": 65
}
```

```
236	   for someone who takes the dataset today.
237	4. Decide what comes from outside the dataset. Data from elsewhere may be
238	   used only when the claims file says the paper relies on it, it is public,
239	   and it is pinned: a DOI, or a repository at a commit. Record each under
240	   `inputs` in the attempt. A claim whose outside input is not public is
241	   blocked with `data_missing`, and its notes say where you looked.
242	
243	   The registry judges the dataset, so claims that use outside data are
244	   kept apart:
245	   - Each claim says what its test uses: `data: dataset` (the default),
246	     `data: with_labels`, `data: with_inputs` or `data: elsewhere`. The
247	     `with_inputs` and `elsewhere` claims are counted apart, each group on
248	     its own; the others count towards what is said about the dataset.
249	   - `with_labels` is for outside sources that only name or map codes the
250	     dataset already holds, such as stimulus names for its stimulus codes.
251	     They bring in no measurements. A link claim must confirm the names, and
252	     the missing names are recorded as a finding (`metadata_insufficient`).
253	   - When outside data has to be matched to the dataset's cells, sessions
254	     or subjects, a claim of its own (`kind: link`) tests the link. Link
255	     claims are the registry's checks, not findings of the paper, so the
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas/; python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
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
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:12000])"; grep -l "elsewhere" claims/*.yaml | head -3; grep -h -A2 "data: elsewhere" claims/*.yaml | head -20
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
[... 156 more lines not kept]
```

**Agent**

Code read. Now pulling the model-to-subtype mapping from the live page, then I'll write the file.

**Agent calls Bash**

```bash
cd $TMPDIR && grep -n -o -E "(model\.[0-9a-f-]+|Regular[^<]*|Mild adapting|Strong adapting|Accelerating|[0-9a-z]+_000[0-9] (CC step|IV -70))" lp2.html | head -60
```

```
163:Regular
166:Mild adapting
169:Strong adapting
172:Accelerating
181:200918_0001 CC step
191:200918_0000 IV -70
235:18gen16_0005 CC step
245:18gen16_0004 IV -70
262:111018_0001 CC step
272:111018_0000 IV -70
308:Regular
313:Mild adapting
318:Strong adapting
324:Accelerating
355:model.b5fd29e5-8ebe-41ec-bf03-b78a16e6eb3d
355:Regular firing
360:model.06b397c2-629a-47b9-81a3-a5948dd12dde
360:Mild adapting
365:model.17f396e1-8100-491c-8d85-07600923dc61
365:Strong adapting
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 175,275p lp2.html | grep -v "^\s*$" | sed 's/^\s*//' | cut -c1-200
```

```
</div>
</div>
<div id="int-bAC" class="col s12">
<div style="margin-left:25px; margin-right:25px;">
<ul class="collapsible" data-collapsible="expandable">
<li>
<div class="collapsible-header">200918_0001 CC step</div>
<div class="collapsible-body">
<span>
<visualizer-view
source="https://object.cscs.ch:443/v1/AUTH_c0a333ecf7c045809321ce9d9ecdfdea/cerebellum_circuits/BlueNaaS_models/live_paper_grc/trace/200918_0001%20CC%20step.abf"
height=300 downsamplefactor=4></visualizer-view>
</span>
</div>
</li>
<li>
<div class="collapsible-header">200918_0000 IV -70</div>
<div class="collapsible-body">
<span>
<visualizer-view
[... 82 more lines not kept]
```

**Agent**

Writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/masoli-2020.yaml",
 "content": "# Claims for Masoli, Tognolina, Laforenza, Moccia & D'Angelo (2020), Communications Biology,\n# doi:10.1038/s42003-020-0953-x, on EBRAINS dataset CHJG-7QC (doi:10.25493/CHJG-7QC).\n#\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-16, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access in Europe PMC (PMC7210112, JATS full text),\n# main text, figure legends and Methods; the Supplementary Information PDF (42003_2020_953_MOESM1,\n# supplementary notes, Supplementary Tables 1 to 3, Supplementary Figures 1 to 8) and the\n# description of additional files (MOESM3). The Supplementary Data workbook (source data of the\n# main figures, per MOESM3) is not under paper/ and was not read; no method rests on it.\n#\n# Code read: the paper's code link, the Brain Simulation Platform live paper\n# (github.com/HumanBrainProject/hbp-bsp-live-papers, 2019/masoli_et_al_2019/masoli_et_al_2019.html).\n# At the current commit (435e5c4) the page is an empty redirect; it was read at commit ef2fd6a\n# (2020-06-08). It holds no analysis code for the recordings: it links the GrC morphology, four\n# optimized models in the HBP Model Catalog (regular firing b5fd29e5-8ebe-41ec-bf03-b78a16e6eb3d,\n# mild adapting 06b397c2-629a-47b9-81a3-a5948dd12dde, strong adapting\n# 17f396e1-8100-491c-8d85-07600923dc61, accelerating aba7b853-e22b-4cd3-8e54-1496649bb2bd) and one\n# example recording per subtype, by file name: regular \"200918_0001 CC step\" with \"200918_0000\n# IV -70\", mild adapting \"101018_0012 CC step\" with \"101018_0011 IV -70\", strong adapting\n# \"18gen16_0005 CC step\" with \"18gen16_0004 IV -70\", accelerating \"111018_0001 CC step\" with\n# \"111018_0000 IV -70\". So every analysis method below comes from the Methods and legends, and\n# details they leave open are named in the criteria.\n#\n# Data the paper used: whole-cell patch-clamp recordings of cerebellar granule cells (GrCs,\n# n = 63) in acute parasagittal slices (230 um) of the vermis central lobe of 18 to 24 day old\n# Wistar rats of either sex, at 32 C. Passive properties from a 10 mV voltage-clamp step from a\n# holding potential of -70 mV (bi-exponential fit of the current relaxation). Intrinsic\n# excitability in current clamp, membrane held at -65 mV, 2 s current steps from -8 to 22 pA in\n# 2 pA increments; firing frequency in the windows 0 to 500 ms (f initial) and 1500 to 2000 ms\n# (f final). In a subset (n = 26), mossy fiber (MF) bundle stimulation, 1 s of background at 5,\n# 10, 20, 40, 60 or 80 Hz followed by 250 ms at 100 Hz, repeated twice, in current clamp from\n# -65 mV; in adapting and accelerating GrCs a voltage-clamp run of EPSC trains (5 to 100 Hz)\n# gave EPSC amplitudes and paired-pulse ratios. A separate set of voltage-clamp recordings used\n# a five-step depolarizing protocol (as in Purkinje cells, ref. 21) to elicit TRPM4-like (DISC)\n# currents, with and without 100 uM 9-Phenanthrol, followed by a 10 pA current-clamp step.\n# Immunofluorescence of TRPM4, PAX6 and Hoechst in 220 um slices; 150 of more than 600 optimized\n# NEURON models for the simulations.\n#\n# The dataset's title and description on EBRAINS (\"Whole cell patch-clamp recordings of\n# cerebellar granule cells\") name the IV protocol, the 2 s CC step protocol and an \"EPSP\n# protocol\" of MF stimulation described as 5 pulses at 50 Hz. The paper describes no 5-pulse\n# 50 Hz protocol; its MF protocol is the background-plus-burst train above. Whether the EPSP\n# files hold the paper's trains is the author's to find. The description does not mention the\n# TRPM4 voltage-clamp set, the images or the models.\n#\n# GrC subtypes, used by most claims, are defined as the paper defines them (claim\n# fig3a-kmeans-three-clusters): accelerating GrCs identified by their firing acceleration, and\n# the other GrCs split by k-means on IFC and f initial at 10 pA. IFC = (f final - f initial) /\n# f initial, in percent (Results, paragraph 4). Spike detection is not described; a standard\n# choice (upward crossing of 0 mV) is used and is one that should not change the outcome.\nschema_version: 2\npaper: doi:10.1038/s42003-020-0953-x\nclaims:\n- id: passive-properties\n  statement: GrCs had a membrane capacitance of 3.1 pF, a membrane resistance of 1.1 GOhm and a\n    series resistance of 22.8 MOhm, giving a cell plus electrode cutoff frequency of 2.6 kHz\n    (n = 63).\n  source: Methods, Experimental methods, Patch-clamp recordings and analysis, paragraph 2\n  quote: The transients were reliably fitted with a bi-exponential function yielding membrane\n    capacitance ( C m ) of 3.1 ± 0.1 pF, membrane resistance ( R m ) of 1.1 ± 0.1 GΩ, and series\n    resistance ( R s ) of 22.8 ± 1.1 MΩ. The –3 dB cell plus electrode cutoff frequency, f VC = (2\n    R s C m ) –1 , was 2.6 ± 0.1 kHz ( n = 63)\n  expected:\n  - quantity: mean membrane capacitance\n    value: 3.1\n    tolerance: 0.1\n    unit: pF\n  - quantity: mean membrane resistance\n    value: 1.1\n    tolerance: 0.1\n    unit: GOhm\n  - quantity: mean series resistance\n    value: 22.8\n    tolerance: 1.1\n    unit: MOhm\n  - quantity: mean cutoff frequency f VC\n    value: 2.6\n    tolerance: 0.1\n    unit: kHz\n  criterion: Tolerances are the SEMs the paper reports. From the IV recordings, the current\n    relaxation to the 10 mV step from -70 mV fitted with a bi-exponential function (Methods).\n    How Cm, Rm and Rs follow from the fit is not stated (refs. 9, 56, 57). Readings (a) Cm as\n    the charge under the fast component divided by the step, Rs as the fast time constant\n    divided by Cm, Rm as the step over the steady-state current minus Rs; (b) Rs as the step\n    over the fitted current at step onset, Cm as the fast time constant over Rs, Rm as in (a).\n    f VC = 1/(2 pi Rs Cm) is also computed as printed, 1/(2 Rs Cm), since the printed formula\n    lacks pi. Mean over cells. Reproduced when all four means are within tolerance under one\n    reading; partially when two or three are.\n- id: fig1-subtype-proportions\n  statement: Over 2 s current steps, 20.6% of GrCs were non-adapting, 66.7% adapting and 12.7%\n    accelerating.\n  source: Results, Different electroresponsive properties in cerebellar GrCs, paragraph 1;\n    Discussion, paragraph 1\n  quote: In some cells firing remained stable (non-adapting, 20.6%), in others it slowed-down or\n    even stopped (adapting, 66.7%), while yet in others it increased (accelerating, 12.7%).\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  expected:\n  - quantity: fraction of non-adapting GrCs\n    value: 20.6\n    tolerance: 2.06\n    unit: percent\n  - quantity: fraction of adapting GrCs (strong and mild adapting)\n    value: 66.7\n    tolerance: 6.67\n    unit: percent\n  - quantity: fraction of accelerating GrCs\n    value: 12.7\n    tolerance: 1.6\n    unit: percent\n  criterion: The fractions match the cluster counts of Figure 3a (13, 23 plus 19, and 8 of 63\n    cells), so the classes are those of fig3a-kmeans-three-clusters, adapting being strong plus\n    mild adapting. The denominator is the cells with a CC step recording that fire at 10 pA.\n    The tolerance of the accelerating fraction is one cell of the paper's 63 (1.6 points), as\n    10% of 12.7 is less than one cell. Reproduced when all three fractions are within tolerance;\n    partially when the ordering adapting > non-adapting > accelerating holds but a fraction is\n    outside tolerance.\n- id: fig1-early-stable-late-diverse\n  statement: All GrCs were silent at rest and their firing changed little over the first 500 ms\n    of a step (less than about 20%), while over 2000 ms the change could exceed 80%.\n  source: Results, Different electroresponsive properties in cerebellar GrCs, paragraph 1;\n    Figure 1a and 1b\n  quote: All recorded GrCs were silent at rest and their response frequency at 500 ms showed\n    little or no adaptation (Fig. 1a ). ... While changes in the initial 500 ms were less than\n    about ±20%, changes over the whole 2000 ms time-window could exceed ±80% (Fig. 1b ).\n  criterion: At the 10 pA step (the current of Figure 1a and 1b), per cell. Silent at rest means\n    no spike before the step. Delta f 0-500 and Delta f 0-2000 are \"the spike frequency %\n    changes after 500 ms and 2000 ms\" (Figure 1 legend); how the frequencies are taken is open.\n    Readings (a) the instantaneous frequency of the first interspike interval against that of\n    the last interval ending by 500 ms (or 2000 ms); (b) for Delta f 0-2000, the IFC windows\n    (0 to 500 ms against 1500 to 2000 ms), and for Delta f 0-500, the first 100 ms against 400\n    to 500 ms (a standard choice). Reproduced when, under one reading, no cell fires before the\n    step, |Delta f 0-500| is at most 22% (about 20%, widened by 10%) in every firing cell, and at\n    least one cell has |Delta f 0-2000| above 80%; partially when this holds except for at most\n    10% of cells on the 500 ms bound.\n- id: fig1c-finitial-linear\n  statement: In accelerating, adapting and non-adapting GrCs alike, the initial firing frequency\n    rises almost linearly with injected current (R2 = 0.90, p = 0.0007).\n  source: Figure 1c; Results, Different electroresponsive properties in cerebellar GrCs,\n    paragraph 2\n  quote: In f initial / I plots, spike frequency increases almost linearly with the injected\n    current intensity in both the accelerating, adapting, and non-adapting GrCs ( R 2 = 0.90, p =\n    0.0007).\n  statistics:\n  - test: linear regression\n    statistic: R2 = 0.90\n    p: 0.0007\n  expected:\n    quantity: R2 of the linear fit of f initial against current\n    value: 0.90\n    tolerance: 0.09\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: f initial is the firing frequency in 0 to 500 ms (Methods), against the step\n    current, over the steps that evoke firing. The data the fit was run on are not stated.\n    Readings (a) each of the three exemplar cells of Figure 1 (taken as the live paper's\n    regular, strong adapting and accelerating example recordings), separately; (b) the points of\n    those three cells pooled; (c) the subtype mean f initial at each current; (d) each cell of\n    the population, judged on the median R2. Reproduced when, under one reading, the slope is\n    positive with p < 0.05 and R2 is within tolerance for every fit the reading makes, in each\n    of the three classes; partially when R2 is at least 0.8 and the slope significant but R2 is\n    outside tolerance.\n- id: fig1d-accelerating-ifc-peak\n  statement: The accelerating exemplar GrC shows a positive IFC peak at 10 pA, while negative IFC\n    values prevail in the other GrCs.\n  source: Figure 1d; Results, Different electroresponsive properties in cerebellar GrCs,\n    paragraph 4\n  quote: Characteristically, the accelerating GrC showed an IFC-positive peak around 10 pA\n    current injection, while the other GrCs showed negative IFC values (see Fig. 1d ).\n  criterion: IFC from f initial (0 to 500 ms) and f final (1500 to 2000 ms), Methods and\n    Results. For the live paper's example recordings (accelerating 111018_0001, regular\n    200918_0001, mild adapting 101018_0012, strong adapting 18gen16_0005), IFC against current.\n    Reproduced when the accelerating cell's IFC is positive with its maximum at 8, 10 or 12 pA\n    and the other cells' IFC is negative at most currents that evoke firing. If the example\n    recordings are not in the dataset, the same test is run on every accelerating and\n    non-accelerating cell, judged on the subtype means (as in fig3b-ifc-by-subtype).\n- id: fig2-mf-sfc-sign\n  statement: Under MF stimulation the accelerating GrCs respond faster than the input (SFC > 0)\n    around 20 Hz, while the other GrCs respond slower than the input (SFC < 0) over the whole\n    frequency range.\n  source: Results, Different synaptic excitation properties at the MF-GrC relay, paragraph 1;\n    Figure 2a and 2b\n  quote: The accelerating GrCs showed SFC > 0 (enhanced output) around 20 Hz, while the other\n    GrCs showed SFC < 0 all over the frequency range.\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: SFC = (f resp - f stim)/f stim in percent (Results), from the MF trains of the\n    Methods (1 s background at 5, 10, 20, 40, 60 or 80 Hz, then 250 ms at 100 Hz, two\n    repetitions averaged as a standard choice). How f resp is measured is open. Readings (a)\n    spike count over the 1 s background divided by 1 s, and for 100 Hz the count in the 250 ms\n    burst divided by 0.25 s; (b) the mean instantaneous frequency (1/ISI) over the same windows.\n    Per cell, SFC against f stim; judged on subtype means. Reproduced when, under one reading,\n    the accelerating mean SFC is above zero at 20 Hz and the other three subtypes' means are\n    below zero at every frequency; partially when one of the two parts holds.\n- id: fig2-mf-sn-adapting\n  statement: Adapting GrCs suppress the 20 Hz background but transmit the 100 Hz burst, giving a\n    high signal-to-noise ratio; non-adapting and accelerating GrCs suppress the background less\n    and have lower S/N.\n  source: Results, Different synaptic excitation properties at the MF-GrC relay, paragraph 2;\n    Figure 2c\n  quote: The adapting GrCs suppressed the background efficiently but allowed high-frequency\n    burst transmission resulting in high S / N . The non-adapting and accelerating GrCs showed\n    less-efficient background suppression resulting in lower S / N .\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: S/N = fresp@100 Hz / fresp@20 Hz (Figure 2c legend), from the train with a 20 Hz\n    background, with f resp as in fig2-mf-sfc-sign (both readings). A cell with no spike in the\n    background has an undefined S/N; readings (i) such cells excluded; (ii) such cells kept,\n    ranked above all finite values, with medians compared. Reproduced when, under one pair of\n    readings, the median S/N of adapting GrCs (strong and mild) is higher than that of\n    non-adapting and of accelerating GrCs, and their background f resp is lower than both.\n    Partially when only the S/N ordering holds.\n- id: epsc-amplitude\n  statement: The average MF-evoked EPSC amplitude in GrCs was -39.5 pA (n = 24), about two\n    synapses.\n  source: Results, Different synaptic excitation properties at the MF-GrC relay, paragraph 3\n  quote: The average EPSC amplitude was –39.5 ± 4.8 pA ( n = 24), corresponding to activation of\n    ~2 synapses on average\n  expected:\n    quantity: mean EPSC amplitude\n    value: -39.5\n    tolerance: 4.8\n    unit: pA\n  criterion: Tolerance is the reported SEM. From the voltage-clamp EPSC trains in adapting and\n    accelerating GrCs; holding potential and the measure are not stated. Readings (a) the peak\n    of the first EPSC of each train, averaged per cell; (b) the peak of all EPSCs of the trains,\n    averaged per cell. Mean over cells. Reproduced when the mean is within tolerance under one\n    reading.\n- id: ppr-adapting-vs-accelerating\n  statement: The paired-pulse ratio in 5 to 100 Hz trains was higher in strong-adapting GrCs\n    (0.88) than in accelerating GrCs (0.53), suggesting a lower release probability at their\n    synapses (p = 0.0036).\n  source: Results, Different synaptic excitation properties at the MF-GrC relay, paragraph 3\n  quote: The paired-pulse ratio (PPR) in 5–100 Hz trains was 0.88 ± 0.05 in strong-adapting GrCs\n    ( n = 4 cells, 47 measures) and 0.53 ± 0.1 in accelerating GrCs ( n = 5 cells, 46 measures).\n    ... these estimates suggested that adapting GrCs were activated by synapses with lower\n    release probability than accelerating GrCs ( n = 93, p = 0.0036, unpaired t -test).\n  statistics:\n  - test: unpaired t-test\n    p: 0.0036\n    n: 93 measures (47 from 4 strong-adapting and 46 from 5 accelerating GrCs)\n  expected:\n  - quantity: mean PPR, strong-adapting GrCs\n    value: 0.88\n    tolerance: 0.05\n  - quantity: mean PPR, accelerating GrCs\n    value: 0.53\n    tolerance: 0.1\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: Tolerances are the reported SEMs. PPR is not defined in the paper beyond ref. 34;\n    the standard reading is the second EPSC peak over the first, one measure per train, pooled\n    over trains and frequencies (5 to 100 Hz) within each subtype, as the counts of measures\n    imply. Unpaired t-test across the pooled measures. Reproduced when both means are within\n    tolerance and the strong-adapting PPR is higher with p < 0.05; partially when the test\n    holds but a mean is outside tolerance.\n- id: fig3a-kmeans-three-clusters\n  statement: k-means on IFC and f initial at 10 pA divides the 55 non-accelerating GrCs into three\n    statistically different clusters, strong-adapting (23), mild-adapting (19) and non-adapting\n    (13).\n  source: Results, Average properties of GrC subtypes, paragraph 1; Figure 3a; Methods,\n    Statistics and reproducibility\n  quote: The k -means analysis identified three statistically different data clusters\n    corresponding to strong-adapting GrCs ( n = 23), mild-adapting GrCs ( n = 19), and\n    non-adapting GrCs ( n = 13) (the adapting GrCs were actually subdivided into two groups).\n  statistics:\n  - test: one-way ANOVA\n    p: 0.05\n    p_relation: \"<\"\n    n: 55 non-accelerating GrCs\n  expected:\n  - quantity: strong-adapting GrCs\n    value: 23\n    tolerance: 2.3\n    unit: cells\n  - quantity: mild-adapting GrCs\n    value: 19\n    tolerance: 1.9\n    unit: cells\n  - quantity: non-adapting GrCs\n    value: 13\n    tolerance: 1.3\n    unit: cells\n  criterion: Accelerating GrCs are set aside first. They are \"identified by their peculiar\n    electrophysiological behavior\" (Results), the positive IFC peak around 10 pA of Figure 1d;\n    readings (a) IFC at 10 pA above 0, (b) IFC above 0 at any of 8, 10 or 12 pA. On the other\n    cells, k-means on IFC and f initial at 10 pA, as in the Methods (Matlab kmeans, squared\n    Euclidean distance, data shuffled, 20 replicates with different initial centroids, number\n    of clusters chosen by the silhouette value). Open, with readings named - feature scaling,\n    (i) raw values, (ii) each feature z-scored; the range of k searched, 2 to 6 as a standard\n    choice; what the one-way ANOVA tests, (x) IFC and (y) f initial, each across clusters.\n    Clusters are named by IFC centroid, most negative = strong-adapting. If the dataset holds\n    fewer cells than the paper, the cluster fractions of the non-accelerating cells (41.8%,\n    34.5%, 23.6%) are compared with 10% relative tolerance. Reproduced when, under one reading,\n    the silhouette selects three clusters, the sizes (or fractions) are within tolerance and the\n    ANOVA gives p < 0.05; partially when three clusters ordered by IFC are found but the sizes\n    are outside tolerance or k = 3 has to be imposed.\n- id: fig3a-accelerating-own-cluster\n  statement: Including the 8 accelerating GrCs in the k-means analysis adds a separate cluster\n    without changing how the other GrCs are divided among the three subtypes.\n  source: Results, Average properties of GrC subtypes, paragraph 1; Figure 3a\n  quote: The accelerating GrCs ( n = 8) were already well indentified by their peculiar\n    electrophysiological behavior, and actually their inclusion into k -means resulted in a new\n    cluster without altering the distribution of GrCs among strong-adapting, mild-adapting, and\n    non-adapting subtypes.\n  expected:\n    quantity: accelerating GrCs\n    value: 8\n    tolerance: 1\n    unit: cells\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: Tolerance is one cell (10% of 8 is less than one). The k-means of\n    fig3a-kmeans-three-clusters, under the reading that reproduced it, run on all cells\n    including the accelerating ones. Reproduced when the silhouette selects four clusters, one\n    of them holds all the accelerating cells and no other, and every non-accelerating cell keeps\n    its subtype; partially when the accelerating cells form their own cluster but up to 10% of\n    the other cells change subtype, or four clusters have to be imposed.\n- id: fig3b-ifc-by-subtype\n  statement: Average IFC differs among non-, mild- and strong-adapting GrCs at low currents (below\n    14 pA) and converges at 20 pA; accelerating GrCs have raised IFC around 10 pA that falls to\n    the level of the others at 20 pA.\n  source: Results, Average properties of GrC subtypes, paragraph 2; Figure 3b\n  quote: In the average IFC /I plot (Fig. 3b ), non-adapting, mild-adapting and strong-adapting\n    GrCs showed differential adaptation at low-current injection (<14 pA) but converged toward a\n    similar adaptation level at high-current injection (20 pA). The accelerating GrCs showed\n    increased intrinsic electroresponsiveness at low-current injection (around 10 pA), but\n    decreased it to the level of the other GrCs at higher current injections (20 pA).\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: Mean IFC per subtype at each current (Figure 3b, average and SEM). Reproduced when\n    (i) at 10 pA the means are ordered strong-adapting < mild-adapting < non-adapting <\n    accelerating, with the accelerating mean above 0 and highest between 8 and 12 pA, and (ii)\n    at 20 pA the range of the four subtype means is smaller than at 10 pA and the accelerating\n    mean lies within the range of the other three means plus or minus their SEMs. Partially\n    when (i) holds and (ii) does not.\n- id: fig3c-sfc-by-subtype\n  statement: Average SFC differs among non-, mild- and strong-adapting GrCs at low stimulation\n    frequencies (below 50 Hz) and converges at 100 Hz; accelerating GrCs have raised SFC around\n    20 Hz that falls to the level of the others at 100 Hz.\n  source: Results, Average properties of GrC subtypes, paragraph 3; Figure 3c\n  quote: In the average SFC /f stim plot (Fig. 3c ), non-adapting, mild-adapting, and\n    strong-adapting GrCs showed differential response regimens at low-synaptic stimulation\n    frequencies (<50 Hz), but converged toward a similar response level at higher synaptic\n    stimulation frequencies (100 Hz). The accelerating GrCs showed increased synaptic\n    responsiveness at low-input frequencies (around 20 Hz), but decreased it to the level of the\n    other GrCs at higher input frequencies (100 Hz).\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: Mean SFC per subtype at each stimulation frequency, with f resp under the readings\n    of fig2-mf-sfc-sign. Reproduced when, under one reading, (i) at 20 Hz the means are ordered\n    strong-adapting < mild-adapting < non-adapting < accelerating with the accelerating mean\n    highest at 10, 20 or 40 Hz, and (ii) at 100 Hz the range of the four means is smaller than at\n    20 Hz and the accelerating mean lies within the range of the other three plus or minus their\n    SEMs. Partially when (i) holds and (ii) does not.\n- id: fig3d-ifc-sfc-correlation\n  statement: IFC at 10 pA and SFC at 20 Hz are linearly correlated (R2 = 0.70).\n  source: Results, Average properties of GrC subtypes, paragraph 4; Figure 3d\n  quote: The IFC@10 pA/SFC@20 Hz plot actually revealed a linear correlation ( R 2 = 0.70).\n  expected:\n    quantity: R2 of IFC at 10 pA against SFC at 20 Hz\n    value: 0.70\n    tolerance: 0.07\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: SFC at 20 Hz under the readings of fig2-mf-sfc-sign. The points of the fit are not\n    stated; the legend shows \"the average ± SEM ... for each cell custer\". Readings (a) the four\n    subtype means; (b) the individual cells with both measures (up to 26). Reproduced when,\n    under one reading, the slope is positive and R2 is within tolerance; partially when the\n    slope is positive and R2 is outside tolerance.\n- id: fig3e-sn-progressive\n  statement: S/N decreases progressively from strong-adapting to mild-adapting, non-adapting and\n    accelerating GrCs.\n  source: Results, Average properties of GrC subtypes, paragraph 5; Figure 3e\n  quote: This analysis revealed that S / N was indeed progressively lower when passing from\n    strong-adapting to mild-adapting, non-adapting, and accelerating GrCs.\n  depends_on:\n  - fig3a-kmeans-three-clusters\n  criterion: S/N per cell as in fig2-mf-sn-adapting, with its readings; Figure 3e shows box plots,\n    so subtypes are compared by median. No test is reported. Reproduced when, under one\n    reading, the medians are ordered strong-adapting > mild-adapting > non-adapting >\n    accelerating; partially when strong-adapting has the highest median but the other three\n    are not in order.\n- id: fig4-trpm4-currents-accelerating\n  statement: The five-step depolarizing protocol elicited TRPM4-like (DISC) currents in all 15\n    accelerating GrCs, after 1341.6 ms on average, burst-like, with a maximum charge transfer of\n    -23.3 pA*ms within 2 s of the train; DISC area rose after the protocol in accelerating GrCs\n    (p = 0.02) but not in strong-adapting GrCs.\n  source: Results, TRP current expression in accelerating GrCs, paragraph 1; Figure 4a and 4b\n  quote: which indeed elicited TRPM4-like currents in accelerating GrCs ( n = 15 out of 15).\n    These currents occurred after 1341.6 ± 245.9 ms and were typically burst-like with a maximum\n    charge transfer of –23.3 ± 5.8 pA*ms ( n = 15) within 2 s from the impulse train (Fig. 4b ).\n    ... The average area of DISC transients shows a significant increase after the depolarizing\n    protocol in accelerating GrCs (** p = 0.02, n = 15, paired t -test,) but not in\n    strong-adapting granule cells.\n  statistics:\n  - about: DISC area after against before the depolarizing protocol, accelerating GrCs\n    test: paired t-test\n    p: 0.02\n    n: 15 accelerating GrCs\n  expected:\n  - quantity: accelerating GrCs with TRPM4-like currents\n    value: 15\n    tolerance: 0\n    unit: cells of 15\n  - quantity: mean latency of the currents\n    value: 1341.6\n    tolerance: 245.9\n    unit: ms\n  - quantity: mean maximum charge transfer\n    value: -23.3\n    tolerance: 5.8\n    unit: pA*ms\n  criterion: Tolerances are the reported SEMs; the count is exact. From the separate\n    voltage-clamp set. The protocol is \"the same voltage-clamp protocol adopted in Purkinje\n    cells (PCs) 21\" and is not described further; currents low-pass filtered at 500 Hz (Figure\n    4a legend). How a DISC event is detected, where latency is measured from (end of the train,\n    as reading (a), or its start, (b)), and the windows for the before and after areas are not\n    stated; the area before is taken over the 2 s before the protocol and after over the 2 s\n    after its end, as the \"within 2 s\" of the text suggests. Reproduced when every accelerating\n    cell shows DISC events, the means are within tolerance under one latency reading, and the\n    paired t-test gives p < 0.05 with a larger area after, with no significant increase in\n    strong-adapting cells; partially when the count and the test hold but a mean is outside\n    tolerance.\n- id: fig4-trpm4-blocked\n  statement: 100 uM 9-Phenanthrol, a TRPM4 blocker, abolished the currents (9 of 9 cells).\n  source: Results, TRP current expression in accelerating GrCs, paragraph 1; Figure 4a\n  quote: the preparations were perfused with 100 μM 9-Phenanthrol, a specific TRPM4 channel\n    blocker 21 , 23 , which blocked the currents ( n = 9 out of 9).\n  expected:\n    quantity: accelerating GrCs whose DISC was blocked by 9-Phenanthrol\n    value: 9\n    tolerance: 0\n    unit: cells of 9\n  depends_on:\n  - fig4-trpm4-currents-accelerating\n  criterion: With the DISC detection of fig4-trpm4-currents-accelerating. Blocked means no DISC\n    event after the protocol under 9-Phenanthrol, and a DISC area not larger than before the\n    protocol. Reproduced when this holds in every cell recorded with 9-Phenanthrol.\n- id: fig4-trpm4-ifc-accelerating\n  statement: In the accelerating GrCs of the TRPM4 set, current-clamp firing increased in time\n    with the TRPM4 current, with IFC at 10 pA of 96.3%.\n  source: Results, TRP current expression in accelerating GrCs, paragraph 1; Figure 4a\n  quote: The spike discharge recorded after switching to current-clamp in these same\n    accelerating GrCs showed increased frequency in correspondence to the TRPM4 current, with\n    IFC@10 pA = 96.3 ± 10.2% (Fig. 4a ).\n  expected:\n    quantity: mean IFC at 10 pA, accelerating GrCs of the TRPM4 set\n    value: 96.3\n    tolerance: 10.2\n    unit: percent\n  criterion: Tolerance is the reported SEM. IFC from f initial (0 to 500 ms) and f final (1500\n    to 2000 ms) of the 10 pA step. Reproduced when the mean over the accelerating cells of the\n    TRPM4 set is within tolerance.\n- id: fig4-trpm4-absent-nonaccelerating\n  statement: Non-accelerating GrCs never showed TRPM4-like currents (0 of 27); in strong-adapting\n    GrCs no net current change was seen even 6 s after the train, while the average TRPM4\n    current of accelerating GrCs was still about -1 pA after 4 s.\n  source: Results, TRP current expression in accelerating GrCs, paragraph 1; Figure 4c\n  quote: Conversely, non-accelerating GrCs never showed any TRPM4-like current ( n = 27 out of\n    27). Indeed, no net current changes were visible in strong-adapting GrCs even after 6 s from\n    the impulse train, whereas the average TRPM4 current in the ten accelerating GrCs was still\n    about –1 pA after 4 s (Fig. 4c ).\n  expected:\n  - quantity: non-accelerating GrCs with TRPM4-like currents\n    value: 0\n    tolerance: 0\n    unit: cells of 27\n  - quantity: average current of accelerating GrCs 4 s after the train\n    value: -1\n    tolerance: 0.1\n    unit: pA\n  depends_on:\n  - fig4-trpm4-currents-accelerating\n  criterion: The count of accelerating cells averaged is printed as ten in the text and 15 in\n    the Figure 4c legend; both are read, (a) all 15 cells, (b) the ten the text names, which it\n    does not identify (any ten are not tested; reading (b) is reported only if the dataset marks\n    them). Baseline is the holding current before the protocol (standard choice), the average\n    current taken over 100 ms at 4 s (standard choice). Reproduced when no non-accelerating\n    cell shows DISC events by the detection of fig4-trpm4-currents-accelerating, the mean\n    strong-adapting current 6 s after the train is not different from baseline (one-sample\n    t-test, p > 0.05, the paper's default test family), and the accelerating mean at 4 s is\n    within tolerance (10% of the stated about -1 pA) under one reading; partially when the\n    count holds and a current criterion fails.\n- id: fig5-trpm4-protein\n  statement: Immunofluorescence shows TRPM4 protein in most GrCs, on the plasma membrane and in\n    the cytosol.\n  source: Results, TRP current expression in accelerating GrCs, paragraph 2; Figure 5a and 5b\n  quote: Confocal microscopy revealed that TRPM4 protein was expressed in most GrCs both on the\n    plasma membrane and within the cytosol (Fig. 5b ).\n  criterion: The paper reports no count. Reproduced when, in the confocal images, more than half\n    of the PAX6- and Hoechst-identified GrCs show TRPM4 staining around the nucleus. The images\n    are the paper's own data; the dataset's description does not mention them.\n- id: fig6b-models-late-adaptation\n  statement: GrC models optimized on the first 500 ms of a non-adapting GrC's firing all\n    reproduce stable firing in that window, but adaptation emerges at later times; coupling\n    TRPM4 to Ca2+ through calmodulin yields accelerating models.\n  source: Results, Modeling predicts parameter tuning in GrC subtypes, paragraph 2; Figure 6b\n  quote: All the models could faithfully reproduce the stable regular firing behavior typical of\n    the first 500 ms of discharge (Fig. 6b ) while, interestingly, adapting properties emerged at\n    later times. The coupling of TRPM4 channels to Ca 2+ through Calmodulin allowed to obtain\n    accelerating GrCs (Fig. 6b ).\n  data: elsewhere\n  where: HBP Model Catalog models linked from the live paper (hbp-bsp-live-papers commit\n    ef2fd6a) - b5fd29e5-8ebe-41ec-bf03-b78a16e6eb3d, 06b397c2-629a-47b9-81a3-a5948dd12dde,\n    17f396e1-8100-491c-8d85-07600923dc61, aba7b853-e22b-4cd3-8e54-1496649bb2bd. The 150-model\n    population is not deposited.\n  criterion: Simulations of 2.2 s at 32 C with 10, 16 and 22 pA steps (Methods), IFC as for the\n    recordings. Reproduced when the regular, mild and strong adapting catalog models have\n    |Delta f 0-500| at most 22% and IFC at 10 pA ordered regular > mild > strong, all at or\n    below 0, and the accelerating model has IFC at 10 pA above 0.\n- id: fig7a-cav22-ifc-correlation\n  statement: In 150 GrC models, IFC is negatively correlated with Cav2.2 maximum conductance (R2 =\n    0.88, p < 1e-4), adapting models having larger Cav2.2 conductance.\n  source: Figure 7a; Results, Mechanisms generating firing adaptation and acceleration,\n    paragraph 1\n  quote: The graph shows the distribution of IFC in GrC models with respect to the Cav2.2 maximum\n    conductance (mS/cm 2 ), revealing a negative correlation ( R 2 = 0.88, n = 150, p < 10 –4 ).\n  statistics:\n  - test: linear regression\n    statistic: R2 = 0.88\n    p: 0.0001\n    p_relation: \"<\"\n    n: 150 GrC models\n  expected:\n    quantity: R2 of IFC against Cav2.2 maximum conductance\n    value: 0.88\n    tolerance: 0.088\n  criterion: Needs the 150 optimized models, which are not deposited (only four are in the Model\n    Catalog). Reproduced when the regression over the models has a negative slope, p < 1e-4 and\n    R2 within tolerance.\n- id: fig7b-potassium-current-adaptation\n  statement: The models predict that larger Ca2+ currents in strong-adapting GrCs raise the spike\n    upstroke by 5 to 10 mV and increase K+ current in the interspike interval by about 8 pA,\n    explaining adaptation.\n  source: Results, Mechanisms generating firing adaptation and acceleration, paragraph 1; Figure\n    7b\n  quote: As a whole, the model predicted that a primary increased of Ca 2+ currents would cause a\n    subsequent increase of K + current by ~8 pA in the ISI capable of explaining firing\n    adaptation\n  data: elsewhere\n  where: HBP Model Catalog models 17f396e1-8100-491c-8d85-07600923dc61 (strong adapting) and\n    b5fd29e5-8ebe-41ec-bf03-b78a16e6eb3d (regular firing), linked from the live paper\n    (hbp-bsp-live-papers commit ef2fd6a)\n  expected:\n  - quantity: difference in total K+ current in the ISI, strong-adapting minus non-adapting\n      model, at 1700 ms of a 10 pA step\n    value: 8\n    tolerance: 0.8\n    unit: pA\n  - quantity: difference in spike upstroke, strong-adapting minus non-adapting model\n    value: 5 to 10\n    unit: mV\n  criterion: For the expected range of the upstroke, the claim holds within 4.5 to 11 mV (range\n    widened by 10% of each bound). Currents summed over the K+ channels at the soma at 1700 ms\n    of the 10 pA step (Figure 7b legend); the point in the ISI is not stated, (a) the minimum of\n    the AHP, (b) the mean over the ISI. Reproduced when, under one reading, both differences\n    are within tolerance and the Cav2.2 current is larger in the strong-adapting model.\n- id: fig8b-ppr-release-probability\n  statement: Projecting experimental PPRs through the model PPR/p curve gives release\n    probabilities of 0.43 for strong-adapting and 0.85 for accelerating GrCs.\n  source: Results, Mechanisms differentiating synaptic responsiveness, paragraph 1; Figure 8b\n  quote: A projection of experimental PPR values to corresponding p -values through the PPR/ p\n    plot yielded p = 0.43 ± 0.06 for strong-adapting GrCs and to p = 0.85 ± 0.12 for\n    accelerating GrCs.\n  data: with_inputs\n  depends_on:\n  - ppr-adapting-vs-accelerating\n  expected:\n  - quantity: mean release probability, strong-adapting GrCs\n    value: 0.43\n    tolerance: 0.06\n  - quantity: mean release probability, accelerating GrCs\n    value: 0.85\n    tolerance: 0.12\n  criterion: Tolerances are the reported SEMs. The PPR/p curve comes from simulated 100 Hz EPSC\n    trains at p = 0.1, 0.5 and 0.9 with two synapses (Figure 8a and 8b), points joined by\n    straight lines; this curve is the outside input (the MF-GrC synapse model of ref. 16 in the\n    catalog models). The dataset's PPR measures of ppr-adapting-vs-accelerating are mapped\n    through it one by one and averaged per subtype. Reproduced when both means are within\n    tolerance.\n- id: fig8cd-model-sfc-sn\n  statement: In the models, SFC at 20 Hz is larger in accelerating than strong-adapting GrCs for\n    any number of active synapses, and the high S/N (above 10) of strong-adapting GrCs occurs\n    only at low release probability (p = 0.1), the others having S/N below 5 at p = 0.5 to 0.9.\n  source: Results, Mechanisms differentiating synaptic responsiveness, paragraph 2; Figure 8c and\n    8d; Figure 6c\n  quote: Whatever the number of active synapses, SFC at 20 Hz was larger for accelerating than\n    strong-adapting GrCs. The low SFC and high S / N values (>10) typical of strong-adapting GrCs\n    were found at low release probability ( p = 0.1), while the high SFC and low S / N values\n    (<5) typical of all the other GrCs types were found at high release probabilities ( p =\n    0.5–0.9)\n  data: elsewhere\n  where: HBP Model Catalog models linked from the live paper (hbp-bsp-live-papers commit\n    ef2fd6a) - b5fd29e5-8ebe-41ec-bf03-b78a16e6eb3d, 06b397c2-629a-47b9-81a3-a5948dd12dde,\n    17f396e1-8100-491c-8d85-07600923dc61, aba7b853-e22b-4cd3-8e54-1496649bb2bd\n  criterion: The four catalog models stimulated with the experimental MF protocol, p = 0.1, 0.5\n    and 0.9 and 1 to 4 synapses (Results; Tsodyks and Markram synapse as in ref. 16). The\n    synapse parameters other than p are not given in the paper; they are taken from the\n    catalog models. Reproduced when the accelerating model's SFC at 20 Hz exceeds the\n    strong-adapting model's at every synapse number and p, the strong-adapting model at p = 0.1\n    has S/N above 9 (10 less 10%), and the other models at p = 0.5 and 0.9 have S/N below 5.5.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/masoli-2020.yaml",
 "old_string": "  expected:\n  - quantity: difference in total K+ current in the ISI, strong-adapting minus non-adapting\n      model, at 1700 ms of a 10 pA step\n    value: 8\n    tolerance: 0.8\n    unit: pA\n  - quantity: difference in spike upstroke, strong-adapting minus non-adapting model\n    value: 5 to 10\n    unit: mV\n  criterion: For the expected range of the upstroke, the claim holds within 4.5 to 11 mV (range\n    widened by 10% of each bound). Currents",
 "new_string": "  expected:\n    quantity: difference in total K+ current in the ISI, strong-adapting minus non-adapting\n      model, at 1700 ms of a 10 pA step\n    value: 8\n    tolerance: 0.8\n    unit: pA\n  criterion: The upstroke difference, strong-adapting minus non-adapting model, is reported as a\n    range of 5 to 10 mV and holds within 4.5 to 11 mV (range widened by 10% of each bound). Currents"
}
```

```
The file claims/masoli-2020.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/masoli-2020.yaml paper/10.1038-s42003-020-0953-x.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "—\|rather" claims/masoli-2020.yaml; grep -c "criterion:" claims/masoli-2020.yaml; grep -c "statistics:" claims/masoli-2020.yaml; git status --short
```

```
25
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
?? claims/masoli-2020.yaml
?? scripts
```

**Agent**

I wrote `claims/masoli-2020.yaml` and it passes the checker (`claims_check.py`) with 0 problems. Nothing was committed.

**Text read.** I read the version of record from Europe PMC (PMC7210112, open-access full text): main text, figure legends and Methods. I also read the Supplementary Information PDF (supplementary notes, Tables 1 to 3, Figures 1 to 8) and the description of additional files. The Supplementary Data workbook holds the source data for the figures. It is not under `paper/`, but no method rests on it.

**Code.** The paper links a live-paper page in the `HumanBrainProject/hbp-bsp-live-papers` repository. At the current commit (435e5c4) that page is an empty redirect, so I read it at commit ef2fd6a (2020-06-08). It has no analysis code for the recordings. It does link four optimized models in the HBP Model Catalog and one example recording per subtype, by file name. I recorded both in the file's opening comment.

**Claims.** There are 25, and all 25 have quotes. Five have statistics:
- the PPR t-test, p = 0.0036
- the k-means one-way ANOVA, p < 0.05
- the f initial/I regression, p = 0.0007
- the DISC paired t-test, p = 0.02
- the model Cav2.2 regression, p < 1e-4

All 25 have criteria. Four claims are on the models: three use the catalog models (`data: elsewhere`), and one combines the dataset's PPR values with the model's PPR/p curve (`data: with_inputs`). Fig. 7a needs the 150-model population, which was never deposited, so it stays `dataset` and will be blocked.

**Details the paper leaves open, with the readings named:**
- **Passive properties:** how Cm, Rm and Rs come from the bi-exponential fit. (a) Cm from the charge of the fast component; (b) Rs from the fitted current at step onset. The printed formula for f VC lacks pi, so it is computed both ways.
- **Subtype classification:** how accelerating cells are picked: IFC above 0 at 10 pA, or at any of 8 to 12 pA. Also open: k-means feature scaling (raw or z-scored), the range of k searched (2 to 6 as a standard choice), and which variable the ANOVA tests (IFC or f initial).
- **Δf 0-500 and Δf 0-2000:** first against last interspike interval, or window means.
- **f initial/I fit:** which data were fitted. The three exemplar cells separately or pooled, the subtype means, or every cell.
- **f resp under MF stimulation:** spike count per window, or mean instantaneous frequency.
- **S/N when a cell fires no spike in the background:** exclude the cell, or rank it as highest.
- **IFC/SFC correlation (R² = 0.70):** four cluster means, or individual cells.
- **EPSC amplitude:** first EPSC of each train, or all EPSCs.
- **PPR:** the standard second-over-first reading, pooled per measure as the counts imply.
- **TRPM4 (DISC) currents:** detection, the before and after windows, and whether latency runs from the end or the start of the train. The five-step protocol is only cited to ref. 21.
- **Count inconsistency:** the text says "ten accelerating GrCs" for Fig. 4c, while the legend says n = 15.
- **Models:** the point in the interspike interval for the ~8 pA K+ current, and synapse parameters other than p.
- **Standard choices that should not change outcomes:** spike detection at 0 mV, and averaging the two repetitions of each train.

**Missing from the paper or the dataset description:**
- The dataset description names an EPSP protocol of "5 pulses at 50 Hz". The paper never describes such a protocol; its mossy-fiber stimulation is 1 s of background followed by 250 ms at 100 Hz. The criteria flag this mismatch for the author to resolve.
- The description does not mention the TRPM4 voltage-clamp set, the immunofluorescence images or the models.
- The 150-model population behind Fig. 7a is not public anywhere.

## End of run

24 turns, 5 minutes, $1.87 at API prices, result: success.
