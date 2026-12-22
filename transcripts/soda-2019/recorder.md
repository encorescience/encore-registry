# soda-2019 · recorder · run 50993939855

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | tail -5; ls -la transcripts/soda-2019; python tools/readme_row.py soda-2019; head -5 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/545e951b-8f74-4143-b40c-14f8a47765cc/tool-results/b63s1g4ox.txt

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
cat attempts/soda-2019-01.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and '4B2J-MWG' in v for v in o.values()): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if '4B2J-MWG' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for x in o: w(x)
w(d)
E
```

```
<persisted-output>
Output too large (81.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/545e951b-8f74-4143-b40c-14f8a47765cc/tool-results/b0u60e42c.txt

Preview (first 2KB):
schema_version: 3
id: soda-2019-01
datasets:
- archive: ebrains
  id: 4b2j-mwg
  version: v1
  doi: 10.25493/4B2J-MWG
  relation: primary
paper: doi:10.1523/jneurosci.1985-18.2019
date: 2026-12-22
entry: soda-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/soda-2019.yaml
```

```
<persisted-output>
Output too large (60KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/545e951b-8f74-4143-b40c-14f8a47765cc/tool-results/buii8puic.txt

Preview (first 2KB):
# Claims for Soda, Mapelli, Locatelli, Botta, Goldfarb, Prestori & D'Angelo (2019), J Neurosci
# 39(13):2383-2397, "Hyperexcitability and Hyperplasticity Disrupt Cerebellar Signal Transfer in the
# IB2 KO Mouse Model of Autism", doi:10.1523/jneurosci.1985-18.2019, on EBRAINS 4B2J-MWG.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record, as text extracted from its PDF (main text, Methods, Table 1,
# legends of Figures 1 to 9). The paper mentions no supplement. The extraction turns the signs for
# plus-minus, equals, minus, less-than, micro and others into one glyph, so signs and numbers were
# read from the PDF pages, and quotes are cut with "..." at those glyphs. Figures 1 to 9 and Table 1
# were seen in the PDF. Values said below to be "read from the figure" are approximate.
#
# Code: the paper links none. It says VSDi maps were made with "custom-made routines written in
# MATLAB", and patch-clamp data analyzed with pClamp10 and Mini Analysis Program.
#
# The dataset: only its title and description on the archive were read ("Investigation of spatial
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
for f in transcripts/soda-2019/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/545e951b-8f74-4143-b40c-14f8a47765cc/tool-results/bharzzux6.txt

Preview (first 2KB):
== transcripts/soda-2019/author-report.md
# Soda et al. (2019) on EBRAINS 4B2J-MWG v1: attempt `soda-2019-01`

All 38 claims are blocked. The dataset holds 12 voltage-sensitive dye (VSD) recordings, and nothing says which genotype, drug or stimulation protocol each one had. The entry, attempt record and handover package are written, and the entry's checks pass with 0 errors. Nothing is committed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `table1-*`, `fig1*`, `fig2*`, `fig5*` to `fig8*` (24, patch clamp) | Blocked, `data_missing` |
| `fig3ab-wt-center-surround`, `fig3c-core-diameter`, `fig3-weaker-surround-inhibition`, `fig3c-excitation-area`, `fig3b-stovepipe-shift`, `fig4-nmda-component-larger`, `fig4c-nmda-core-diameter` (7) | Blocked, `metadata_insufficient` |
| `fig9*` (7, plasticity maps) | Blocked, `data_missing` |

## 2. The dataset

- **No condition labels (major).** The descriptor says the filename gives the protocol, but it doesn't. The only strain named is Sv129.
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/545e951b-8f74-4143-b40c-14f8a47765cc/tool-results/b63s1g4ox.txt"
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
[... 518 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/545e951b-8f74-4143-b40c-14f8a47765cc/tool-results/bharzzux6.txt"
}
```

```
1	== transcripts/soda-2019/author-report.md
2	# Soda et al. (2019) on EBRAINS 4B2J-MWG v1: attempt `soda-2019-01`
3	
4	All 38 claims are blocked. The dataset holds 12 voltage-sensitive dye (VSD) recordings, and nothing says which genotype, drug or stimulation protocol each one had. The entry, attempt record and handover package are written, and the entry's checks pass with 0 errors. Nothing is committed.
5	
6	## 1. Outcomes
7	
8	| Claims | Outcome |
9	|---|---|
10	| `table1-*`, `fig1*`, `fig2*`, `fig5*` to `fig8*` (24, patch clamp) | Blocked, `data_missing` |
11	| `fig3ab-wt-center-surround`, `fig3c-core-diameter`, `fig3-weaker-surround-inhibition`, `fig3c-excitation-area`, `fig3b-stovepipe-shift`, `fig4-nmda-component-larger`, `fig4c-nmda-core-diameter` (7) | Blocked, `metadata_insufficient` |
12	| `fig9*` (7, plasticity maps) | Blocked, `data_missing` |
13	
14	## 2. The dataset
15	
16	- **No condition labels (major).** The descriptor says the filename gives the protocol, but it doesn't. The only strain named is Sv129.
17	- **Most of the paper's data are absent (major).** There are no patch-clamp recordings and no documented before/after HFS recordings. The files come from four mice and at most five slices; Figures 3 and 4 each need ten.
18	- **Subject 03 "slice1" and "slice2" appear to be one slice (major).** Their background images correlate at 0.89 to 0.93 with at most a 1-pixel shift, against at most 0.61 between mice. The images do not prove it.
19	- **Undocumented file format (major).** I worked out the `.dml` layout from the bytes, but not the ΔF/F0 scale.
20	- **Stimulus time and filtering (minor).** A marker sits 66 to 74 ms before the response, unexplained. The stored values do not show the 3 x 3 spatial filter the descriptor states.
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/soda-2019-01.yaml'))
seen={}
for o in d['outcomes']:
    seen.setdefault((o['outcome'],o.get('blocked_by'),o.get('notes')),[]).append(o['claim'])
for k,v in seen.items(): print(v,k,'\n')
E
```

```
['table1-passive-properties', 'table1-resting-potential-similar', 'fig1b-higher-discharge-frequency', 'fig1b-leftward-shift', 'fig1c-larger-current-densities', 'fig1b-wt-blockers-no-effect', 'fig1b-ko-blockers-normalize', 'fig1c-blockers-outward-similar', 'fig2a-ampa-gaba-similar', 'fig2b-ampa-gaba-ratio-similar', 'fig2a-nmda-epsc-larger', 'fig2b-nmda-ratio-larger', 'fig5b-more-spikes-during-hfs', 'fig5d-larger-ltp', 'fig6b-current-threshold', 'fig6b-frequency-increase-smaller', 'fig6d-rin-high-increases', 'fig6d-rin-low-unchanged', 'fig7a-ltp-needs-nmda', 'fig7c-gabaa-prevents-ltp', 'fig8a-ppr', 'fig8a-cv', 'fig8b-quantal-plot', 'fig8d-mepsc'] ('blocked', 'data_missing', "The claim rests on patch-clamp recordings of granule cells. The dataset holds only voltage-sensitive dye recordings (twelve .dml files and two PDFs). The paper names no deposit. Searches of DataCite (cell datacite-search) found no other dataset related to the paper and none on IB2 mice. The other cerebellar datasets of the paper's authors on EBRAINS, some of them patch-clamp recordings, do not name IB2 or this paper in their DataCite records. Those descriptions are short, and the files were not examined for all of them, so shared cells cannot be excluded, but nothing identifies any.") 

['fig3ab-wt-center-surround'] ('blocked', 'metadata_insufficient', "The test needs maps before and after gabazine in the same slice of WT mice. The dataset holds two or three recordings per slice folder, but no file, header or document says which drug, if any, or which genotype a recording has. The descriptor says the file name gives the protocol, and it does not. With labels, this is the only claim of the seven on Figures 3 and 4 that the dataset might test in part, as it needs no IB2 KO recordings. Pairs of recordings of one slice were taken in both orders as control and gabazine (cell exploration-ei-balance) to see whether the maps could supply the labels. They cannot. With the largest frame per pixel, as in the
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/soda-2019-01.yaml'))
d.pop('outcomes')
print(yaml.safe_dump(d,sort_keys=False,width=200)[:29000])
E
```

```
schema_version: 3
id: soda-2019-01
datasets:
- archive: ebrains
  id: 4b2j-mwg
  version: v1
  doi: 10.25493/4B2J-MWG
  relation: primary
paper: doi:10.1523/jneurosci.1985-18.2019
date: 2026-12-22
entry: soda-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 359 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/soda-2019.yaml
```

```
# Claims for Soda, Mapelli, Locatelli, Botta, Goldfarb, Prestori & D'Angelo (2019), J Neurosci
# 39(13):2383-2397, "Hyperexcitability and Hyperplasticity Disrupt Cerebellar Signal Transfer in the
# IB2 KO Mouse Model of Autism", doi:10.1523/jneurosci.1985-18.2019, on EBRAINS 4B2J-MWG.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record, as text extracted from its PDF (main text, Methods, Table 1,
# legends of Figures 1 to 9). The paper mentions no supplement. The extraction turns the signs for
# plus-minus, equals, minus, less-than, micro and others into one glyph, so signs and numbers were
# read from the PDF pages, and quotes are cut with "..." at those glyphs. Figures 1 to 9 and Table 1
# were seen in the PDF. Values said below to be "read from the figure" are approximate.
#
# Code: the paper links none. It says VSDi maps were made with "custom-made routines written in
# MATLAB", and patch-clamp data analyzed with pClamp10 and Mini Analysis Program.
#
# The dataset: only its title and description on the archive were read ("Investigation of spatial
# distribution of excitation in cerebellar cortical slices"). They describe voltage-sensitive dye
# recordings of the spread of excitation in the granular layer after single-pulse mossy fiber
# stimulation in acute slices of the cerebellar vermis, as in this paper. They do not mention the
# patch-clamp recordings, the genotypes, the drugs or the plasticity induction. Which of the
[... 411 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/soda-2019.yaml | head -c 29000
```

```
O granular layer is driven by NMDA
    currents, paragraph 2; Figure 3B
  quote: the altered C/S organization in IB2 KO mice showed larger excitation cores with poor
    inhibitory surrounds, shifting from the Mexican hat shape to the so-called stovepipe hat shape
  criterion: The paper draws the shift from its core diameter and surround inhibition results and gives
    no test for the shape itself. Judged on the averaged profiles of Figure 3B, made as in
    fig3ab-wt-center-surround. Reproduced when the KO profile has a wider core than WT (readings of
    fig3c-core-diameter) and a less negative surround (readings of fig3-weaker-surround-inhibition)
    under all readings; partially reproduced when only one of the two holds, or when they hold under
    some readings only.
  depends_on:
  - fig3ab-wt-center-surround
  - fig3c-core-diameter
  - fig3-weaker-surround-inhibition
- id: fig4-nmda-component-larger
  statement: The NMDA receptor component of the VSDi signal is about twice as large in IB2 KO as in WT
    granular layers (KO/WT ratio 2.16).
  source: Results, Increased excitation in C/S structures of IB2 KO granular layer is driven by NMDA
    currents, paragraph 3; Figure 4B and 4C, left
  quote: component of the VSDi signal was larger in IB2 KO than WT granular layers
[... 441 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "4B2J-MWG",
 "path": "targets/dandisets.json",
 "-i": true,
 "output_mode": "content",
 "context": 25
}
```

```
No matches found
```

**Agent calls Bash**

```bash
for f in $(ls -t summaries/*.md | head -4); do echo "== $f"; cat $f; done; python tools/readme_row.py soda-2019
```

```
== summaries/zandvakili-2015-01.md
The paper's central finding, that V1 population coordination is stronger just before spikes of middle-layer V2 neurons, held in this data, though the increase is about twofold against the paper's threefold and some elevation also appears after V2 spikes. Narrow V1-V2 cross-correlation peaks were far more common than the paper reports, which may come from the five deposited sessions or from this attempt's method. In these pairs V2 spikes lag V1 spikes by less than the paper's delay, a measure limited by the files' 1 ms spike times. The lack of coordination before spikes outside the middle layers could not be tested, as the data hold no recording depths, and the network simulations were not attempted.
== summaries/zynudheen-2026-01.md
Most of the paper's findings on how honeybee mushroom body output neurons combine light and odour hold up in this data, but the sizes of the response classes do not. The recordings give 31 bimodal neurons of 140 against the paper's 15 to 18, most likely because the paper gives neither its kernel width nor its exact response test. Enhancement and suppression of compound responses, up and down modulation of unimodal neurons, and faster light than odour responses held, though light setting the compound latency in bimodal neurons held under few readings. More tonic activity with odours was not seen. The circuit model, simulated from the printed equations, behaved as described.
== summaries/zhuang-2025-01.md
Most of the behavioural findings held up, the firing findings could not be tested, and one correlation did not reproduce. Pramipexole and A77636 shifted parkinsonian mice toward smaller immediate rewards, and the chemogenetic shift held, though the K rise with hM4Di inhibition did not. Pramipexole lowered A and AUC, but the rise in K was not significant. The link between A and residual DMS dopamine did not reproduce (r = 0.32 against 0.51), and only 24 of the paper's 28 mice could be matched. All 14 dMSN
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rliE '4b2j|071117f4' targets | head; grep -icE 'soda|071117f4|10\.25493' targets/dandisets.json; grep -c '"catalystneuro"' targets/dandisets.json; for f in $(grep -rliE '4b2j|071117f4' targets | head -3); do grep -niE -B8 -A25 '4b2j|071117f4' $f | cut -c1-600 | head -60; done; grep -ril 'ebrains' docs/pilot-notes | head -3
```

```
targets/ebrains_choices.yaml
targets/ebrains.json
0
374
34-  - 10.25493/CHJG-7QC
35-  - 10.25493/M1AQ-3AC
36-  - 10.25493/12X0-NBY
37-  - 10.25493/2WE9-RYF
38-  - 10.25493/R6ZZ-400
39-  functional_imaging:
40-  - 10.25493/WQQ0-PSR
41-  - 10.25493/1CC5-0BE
42:  - 10.25493/4B2J-MWG
43-  - 10.25493/6B00-3N8
44-  - 10.25493/SKKX-4W3
45-  - 10.25493/C8P7-6X0
46-  - 10.25493/HT6M-VF
47-  - 10.25493/VKV1-X9C
48-  - 10.25493/74DX-JVC
49-  - 10.25493/QFZK-FXS
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='4b2j-mwg': print({k:v for k,v in o.items() if k not in('files','description')})
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for x in o: w(x)
w(d)
E
cat > docs/pilot-notes/soda-2019-01.md <<'E'
# soda-2019, Soda et al. 2019

No claim reproduced, none partially, none not reproduced and all 38 blocked, 31
for missing data and seven for insufficient metadata. Both verification rounds
agreed with all 38 outcomes, and nothing was proposed after the second, so there
was no third round. It pins version v1. The paper, Soda, Mapelli, Locatelli,
Botta, Goldfarb, Prestori and D'Angelo, "Hyperexcitability and Hyperplasticity
Disrupt Cerebellar Signal Transfer in the IB2 KO Mouse Model of Autism" (J
Neurosci 39(13):2383-2397), compares cerebellar granule cells and the granular
layer of IB2 KO and wild-type mice with patch clamp and voltage-sensitive dye
imaging in acute slices, and reports higher intrinsic excitability, NMDA currents
about 2.5 times larger, long-term potentiation about fivefold larger, and a
center/surround organization that shifts from a Mexican hat to a stovepipe hat
profile, with larger excitation and LTP cores and weaker surrounds. The claims
were written from the version of record with its figures; the paper mentions no
supplement and links no code. The 24 patch-clamp claims (Table 1, Figures 1, 2
and 5 to 8) are blocked as `data_missing`, as the dataset holds only dye
recordings, and so are the seven plasticity map claims of Figure 9, as no
recording is documented as before or after high-frequency stimulation (HFS). The
seven claims of Figures 3 and 4 are blocked as `metadata_insufficient`, as
nothing says which drug or genotype a recording has; for six of them the missing
IB2 KO recordings are given as an equal second reason, and only
`fig3ab-wt-center-surround` might be tested in part if labels were supplied. The
author also made the Figure 3 maps with each recording of a pair in turn taken as
the gabazine one, to see whether the maps could supply the labels, and they
cannot; no outcome rests on this. Round 1 found that this exploration had no
positive control and missed a surround that was there in synthetic data, that
"every assignment of the missing drug labels" overstated what was run, that the
missing KO animals were not weighed separately, and that the searches for labels
were narrow; in reply a positive control and a 40 ms mean map were added, the
searches were widened and found no label, and a sign error in the balance map
helper was fixed. In the control the paper's kind of map misses an invented
surround at a peak response of 2% or 3% and only just finds it at 5%, and the 40
ms mean map finds it on average but shows one in 6 of 18 pairs where none exists.
Round 2 found sentences that were too strong, among them that the two orders of a
pair look alike, when which order shows more surrounds depends on the time zero,
and these were corrected; the DataCite search the notes cited was added to the
notebook and found no other dataset linked to the paper. One question went to a
reader in `questions/soda-2019.yaml`, on the claims file's remark that the sign of
the balance is the same under two readings. The final run took 22 s at first and
113 s at the end. The EBRAINS Knowledge Graph page timed out on every try, so any
strain or protocol it lists is unseen, and the decoding of the recordings could
not be checked against another reader of the format.

No recording says what it is (major): the data descriptor states that the
protocol is indicated in the filename, but the names hold only a subject, a date
and a running number, and neither the names, the file headers, any text in the
files nor the descriptor gives the drug, the plasticity induction or a genotype
beyond Sv129 mice. DataCite records the dataset as documented by the paper, which
does not say whether these recordings are in its figures. The dataset holds a
small part of the paper's data at most (major): twelve dye recordings from four
mice and at most five slices, against ten recordings in each of Figures 3 and 4
and twelve in Figure 9, and no patch-clamp recordings. The folders
"Subject03a_13-11-14 slice1" and "Subject03b_13-11-14 slice2" appear to hold one
slice (major): their background images match with a shift of at most one pixel and
correlations of 0.89 to 0.93, against 0.96 to 0.99 within a folder and at most
0.61 between mice, where the descriptor says A and B mark different slices; the
images do not prove it, and the second verifier would reconsider `critical` if the
dataset's authors confirm it. The recordings are in the camera's .dml format,
whose layout is not described (major); it could be read off the bytes, but not the
scale to Delta F/F0, so amplitudes are in arbitrary units, and a user with the
Brain Vision software the descriptor names may not be blocked. The stimulus time
is not given (minor): a stored trace has an excursion at frame 50 of every
recording, 66 to 74 ms before the response starts, and what it marks is not
stated; in S01-004 the mean response is not above the values before it. The
descriptor states a 3 x 3 spatial filter, but the noise is correlated between
neighboring columns (0.62 to 0.66) and hardly between rows (0.06 to 0.08), so it
has not been applied to the stored values (minor). In the paper, two p-values
printed for Figure 9 do not follow from the printed means, SEMs and n: LTD
magnitude gives about 0.026, not 0.0026, and LTP area about 0.09, not 0.047. Two
questions are put to the dataset's authors: the genotype, drug and stimulation of
each file and whether it is one of the paper's recordings, and whether Subject 03
is one slice or two.

The author's points on the protocol: two block reasons can apply to one claim, and
`metadata_insufficient` was used for Figures 3 and 4 with the shortage of slices
in the notes; it does not say whether an entry is expected when every claim is
blocked, and one was written with the data checks and findings; exploratory
analysis of a blocked claim has no defined place, and it was given its own section
and tag; the severity of a probable but unproven mislabelling is unclear, and the
rule of at most `major` for unsettled problems was applied; questions about the
data have no field, as `methods_unavailable` covers only the paper's methods, and
they were put in the finding statements; and the protocol links the pilot notes
while the prompt says not to read them, and they were not read.
E
sed -i 's/^reader in `questions\/soda-2019.yaml`, on/reader in `questions\/soda-2019.yaml`, on/; s/The final run took 22 s at first/The clean run took 22 s at first/' docs/pilot-notes/soda-2019-01.md
cat > summaries/soda-2019-01.md <<'E'
None of the paper's main findings on cerebellar signalling in the IB2 KO mouse model of autism could be tested in this data, so it neither supports nor contradicts them. The higher excitability, larger NMDA currents and stronger long-term potentiation of IB2 KO granule cells rest on patch-clamp recordings, which the dataset does not hold. It has only 12 voltage-sensitive dye recordings, with no label for genotype or drug. The shift from a Mexican hat to a stovepipe hat profile, with a larger excitation core and weaker surround inhibition, therefore could not be checked. The broader potentiation and thinner depression seen in dye maps could not be tested either, as no recording is documented as before or after high-frequency stimulation.
E
wc -w summaries/soda-2019-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/soda-2019-01.md summaries/soda-2019-01.md; awk 'length>84' docs/pilot-notes/soda-2019-01.md; git status --short
```

```
{'id': '4b2j-mwg', 'kg_id': '071117f4-3d05-400b-8e2a-696adb93346f', 'name': 'Investigation of spatial distribution of excitation in cerebellar cortical slices', 'url': 'https://search.kg.ebrains.eu/instances/071117f4-3d05-400b-8e2a-696adb93346f', 'doi': '10.25493/4B2J-MWG', 'published_version': 'v1', 'latest': True, 'versions': ['10.25493/4B2J-MWG'], 'released': '2020-03-28', 'license': 'Creative Commons Attribution Non Commercial Share Alike 4.0 International', 'data_descriptor': 'https://data-proxy.ebrains.eu/api/v1/buckets/p63ea6-hbp-00811_VSD/HBP_DataDescriptor_VSD.pdf', 'asset_count': 20, 'size_gb': 0.1015, 'data_standards': ['dml', 'no extension'], 'species': [], 'approaches': ['cell population imaging', 'microscopy', 'neuroimaging'], 'techniques': ['voltage sensitive dye imaging'], 'keywords': ['Cerebellum granular layer', 'Optical imaging', 'excitation'], 'brain_regions': ['cerebellar vermis'], 'papers': [{'doi': '10.1523/jneurosci.1985-18.2019', 'title': 'Hyper-excitability and hyper-plasticity disrupt cerebellar signal transfer in the IB2 KO mouse model of autism', 'relation': 'IsDocumentedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
120 summaries/soda-2019-01.md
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
?? docs/pilot-notes/soda-2019-01.md
?? scripts
?? summaries/soda-2019-01.md
```

**Agent calls Bash**

```bash
sed -i 's/The broader potentiation and thinner depression seen in dye maps could not be tested either, as no recording is documented as before or after high-frequency stimulation\./The altered spatial pattern of plasticity was also untestable, as no recording is documented as before or after high-frequency stimulation./' summaries/soda-2019-01.md
wc -w summaries/soda-2019-01.md; cat docs/pilot-notes/soda-2019-01.md summaries/soda-2019-01.md
```

```
114 summaries/soda-2019-01.md
# soda-2019, Soda et al. 2019

No claim reproduced, none partially, none not reproduced and all 38 blocked, 31
for missing data and seven for insufficient metadata. Both verification rounds
agreed with all 38 outcomes, and nothing was proposed after the second, so there
was no third round. It pins version v1. The paper, Soda, Mapelli, Locatelli,
Botta, Goldfarb, Prestori and D'Angelo, "Hyperexcitability and Hyperplasticity
Disrupt Cerebellar Signal Transfer in the IB2 KO Mouse Model of Autism" (J
Neurosci 39(13):2383-2397), compares cerebellar granule cells and the granular
layer of IB2 KO and wild-type mice with patch clamp and voltage-sensitive dye
imaging in acute slices, and reports higher intrinsic excitability, NMDA currents
about 2.5 times larger, long-term potentiation about fivefold larger, and a
center/surround organization that shifts from a Mexican hat to a stovepipe hat
profile, with larger excitation and LTP cores and weaker surrounds. The claims
were written from the version of record with its figures; the paper mentions no
supplement and links no code. The 24 patch-clamp claims (Table 1, Figures 1, 2
and 5 to 8) are blocked as `data_missing`, as the dataset holds only dye
recordings, and so are the seven plasticity map claims of Figure 9, as no
recording is documented as before or after high-frequency stimulation (HFS). The
[... 66 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else. This dataset has no entry in `targets/dandisets.json`, so I took the `catalystneuro` field from its entry in `targets/ebrains.json`. The field is empty there, so the notes have no conversion sentence.

**`docs/pilot-notes/soda-2019-01.md`**

# soda-2019, Soda et al. 2019

No claim reproduced, none partially, none not reproduced and all 38 blocked, 31 for missing data and seven for insufficient metadata. Both verification rounds agreed with all 38 outcomes, and nothing was proposed after the second, so there was no third round. It pins version v1. The paper, Soda, Mapelli, Locatelli, Botta, Goldfarb, Prestori and D'Angelo, "Hyperexcitability and Hyperplasticity Disrupt Cerebellar Signal Transfer in the IB2 KO Mouse Model of Autism" (J Neurosci 39(13):2383-2397), compares cerebellar granule cells and the granular layer of IB2 KO and wild-type mice with patch clamp and voltage-sensitive dye imaging in acute slices, and reports higher intrinsic excitability, NMDA currents about 2.5 times larger, long-term potentiation about fivefold larger, and a center/surround organization that shifts from a Mexican hat to a stovepipe hat profile, with larger excitation and LTP cores and weaker surrounds. The claims were written from the version of record with its figures; the paper mentions no supplement and links no code. The 24 patch-clamp claims (Table 1, Figures 1, 2 and 5 to 8) are blocked as `data_missing`, as the dataset holds only dye recordings, and so are the seven plasticity map claims of Figure 9, as no recording is documented as before or after high-frequency stimulation (HFS). The seven claims of Figures 3 and 4 are blocked as `metadata_insufficient`, as nothing says which drug or genotype a recording has; for six of them the missing IB2 KO recordings are given as an equal second reason, and only `fig3ab-wt-center-surround` might be tested in part if labels were supplied. The author also made the Figure 3 maps with each recording of a pair in turn taken as the gabazine one, to see whether the maps could supply the labels, and they cannot; no outcome rests on this. Round 1 found that this exploration had no positive control and missed a surround that was there in synthetic data, that "every assignment of the missing drug labels" overstated what was run, that the missing KO animals were not weighed separately, and that the searches for labels were narrow; in reply a positive control and a 40 ms mean map were added, the searches were widened and found no label, and a sign error in the balance map helper was fixed. In the control the paper's kind of map misses an invented surround at a peak response of 2% or 3% and only just finds it at 5%, and the 40 ms mean map finds it on average but shows one in 6 of 18 pairs where none exists. Round 2 found sentences that were too strong, among them that the two orders of a pair look alike, when which order shows more surrounds depends on the time zero, and these were corrected; the DataCite search the notes cited was added to the notebook and found no other dataset linked to the paper. One question went to a reader in `questions/soda-2019.yaml`, on the claims file's remark that the sign of the balance is the same under two readings. The clean run took 22 s at first and 113 s at the end. The EBRAINS Knowledge Graph page timed out on every try, so any strain or protocol it lists is unseen, and the decoding of the recordings could not be checked against another reader of the format.

No recording says what it is (major): the data descriptor states that the protocol is indicated in the filename, but the names hold only a subject, a date and a running number, and neither the names, the file headers, any text in the files nor the descriptor gives the drug, the plasticity induction or a genotype beyond Sv129 mice. DataCite records the dataset as documented by the paper, which does not say whether these recordings are in its figures. The dataset holds a small part of the paper's data at most (major): twelve dye recordings from four mice and at most five slices, against ten recordings in each of Figures 3 and 4 and twelve in Figure 9, and no patch-clamp recordings. The folders "Subject03a_13-11-14 slice1" and "Subject03b_13-11-14 slice2" appear to hold one slice (major): their background images match with a shift of at most one pixel and correlations of 0.89 to 0.93, against 0.96 to 0.99 within a folder and at most 0.61 between mice, where the descriptor says A and B mark different slices; the images do not prove it, and the second verifier would reconsider `critical` if the dataset's authors confirm it. The recordings are in the camera's .dml format, whose layout is not described (major); it could be read off the bytes, but not the scale to Delta F/F0, so amplitudes are in arbitrary units, and a user with the Brain Vision software the descriptor names may not be blocked. The stimulus time is not given (minor): a stored trace has an excursion at frame 50 of every recording, 66 to 74 ms before the response starts, and what it marks is not stated; in S01-004 the mean response is not above the values before it. The descriptor states a 3 x 3 spatial filter, but the noise is correlated between neighboring columns (0.62 to 0.66) and hardly between rows (0.06 to 0.08), so it has not been applied to the stored values (minor). In the paper, two p-values printed for Figure 9 do not follow from the printed means, SEMs and n: LTD magnitude gives about 0.026, not 0.0026, and LTP area about 0.09, not 0.047. Two questions are put to the dataset's authors: the genotype, drug and stimulation of each file and whether it is one of the paper's recordings, and whether Subject 03 is one slice or two.

The author's points on the protocol: two block reasons can apply to one claim, and `metadata_insufficient` was used for Figures 3 and 4 with the shortage of slices in the notes; it does not say whether an entry is expected when every claim is blocked, and one was written with the data checks and findings; exploratory analysis of a blocked claim has no defined place, and it was given its own section and tag; the severity of a probable but unproven mislabelling is unclear, and the rule of at most `major` for unsettled problems was applied; questions about the data have no field, as `methods_unavailable` covers only the paper's methods, and they were put in the finding statements; and the protocol links the pilot notes while the prompt says not to read them, and they were not read.

**`summaries/soda-2019-01.md`**

None of the paper's main findings on cerebellar signalling in the IB2 KO mouse model of autism could be tested in this data, so it neither supports nor contradicts them. The higher excitability, larger NMDA currents and stronger long-term potentiation of IB2 KO granule cells rest on patch-clamp recordings, which the dataset does not hold. It has only 12 voltage-sensitive dye recordings, with no label for genotype or drug. The shift from a Mexican hat to a stovepipe hat profile, with a larger excitation core and weaker surround inhibition, therefore could not be checked. The altered spatial pattern of plasticity was also untestable, as no recording is documented as before or after high-frequency stimulation.

## End of run

16 turns, 1 minutes, $0.95 at API prices, result: success.
