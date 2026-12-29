# jacobsen-2022 · claims · run 49945005465

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md | sed -n '/^## Reader/,/^## [A-Z]/p'; ls paper/; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/jacobsen-2022.yaml; echo ======; cat papers/datasets/jacobsen-2022.yaml; echo =====; head -c 3000 claims/fouke-2025.yaml
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fd78c70c-769c-43ac-ad6b-5ed2bb49bf14/tool-results/b96m1d05k.txt

Preview (first 2KB):
# Claims for Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022), "All-viral
# tracing of monosynaptic inputs to single birthdate-defined neurons in the intact brain",
# Cell Reports Methods 2, 100221, tested on DANDI:000230.
#
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-15, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read: the version of record (PDF supplied by a person, paper and supplement), as
# paper/10.1016-j.crmeth.2022.100221.txt: main text, figure legends, STAR Methods, and the
# supplement's Tables S1 and S2. The supplement's Figures S1 to S4 and their legends are images
# in the PDF and do not appear in the text; they were read from PDF pages 23 to 26. Values read
# from figures (pie charts of Figures 3 and 4, latency, fidelity and firing rates printed in
# Figures 5C, S3 and S4) were read from the PDF and are marked as such. The quote checker cannot
# find the p-values 0.0036 and 0.0317 (Figure S2A legend) because that legend is not in the
# text; both were confirmed by reading PDF page 24.
#
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fd78c70c-769c-43ac-ad6b-5ed2bb49bf14/tool-results/b96m1d05k.txt"
}
```

```
1	# Claims for Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022), "All-viral
2	# tracing of monosynaptic inputs to single birthdate-defined neurons in the intact brain",
3	# Cell Reports Methods 2, 100221, tested on DANDI:000230.
4	#
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
6	# 2026-11-15, protocol pilot-14 as stated in docs/protocol.md.
7	#
8	# Text read: the version of record (PDF supplied by a person, paper and supplement), as
9	# paper/10.1016-j.crmeth.2022.100221.txt: main text, figure legends, STAR Methods, and the
10	# supplement's Tables S1 and S2. The supplement's Figures S1 to S4 and their legends are images
11	# in the PDF and do not appear in the text; they were read from PDF pages 23 to 26. Values read
12	# from figures (pie charts of Figures 3 and 4, latency, fidelity and firing rates printed in
13	# Figures 5C, S3 and S4) were read from the PDF and are marked as such. The quote checker cannot
14	# find the p-values 0.0036 and 0.0317 (Figure S2A legend) because that legend is not in the
15	# text; both were confirmed by reading PDF page 24.
16	#
17	# Code: the paper reports no original code ("This paper does not report original code"). The
18	# STAR Methods say the electrophysiology was analysed "with custom Python code ... as reported
19	# in Rowland et al. (2018)" (eLife 7, doi:10.7554/eLife.36664), and that head direction score and
20	# mean vector length were calculated as described there. No repository is linked, so none was
[... 743 more lines not kept]
```

**Agent calls Bash**

```bash
ls; ls -d */000230* */ebrains-ph62-jrd* 2>/dev/null; grep -ril "ph62" --include=*.yaml --include=*.md --include=*.json . | grep -v '^./paper' | head -20; git log --oneline -5
```

```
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
paper
papers
pnpm-lock.yaml
protocol.lock
questions
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/match/ebrains-ph62-jrd/paper-match-report.md | head -80; grep -n -i -B2 -A20 "ph62" targets/ebrains_choices.yaml | head -60
```

```
I judged the one paper the archive names as **partial**, and wrote that verdict into `papers/match/ebrains-ph62-jrd.yaml`. The file passes validation.

**doi:10.1016/j.crmeth.2022.100221** ("All-viral tracing of monosynaptic inputs…"):
- **What decided it:** the paper's data statement says "Electrophysiology data used in this manuscript have been deposited online (The DANDI Archive…" with the DOI for DANDI 000230. This EBRAINS dataset's file list is those same DANDI 000230 files: two mice (sub-58313, sub-70375), with open field and laser stimulation sessions recorded by tetrodes in the medial entorhinal cortex.
- **What can be tested:** the findings from the optogenetic tagging recordings (Figure 5C and Figures S3 and S4).
- **Why only partial:** the paper's main results do not rest on this dataset. These are the success rates for targeting single starter cells, the rabies tracing histology and the two-photon calcium imaging. The paper does not deposit those data anywhere, so I left `data_in` empty.
6-include:
7-  electrophysiology:
8:  - 10.25493/PH62-JRD
9-  - 10.25493/Q8R8-24V
10-  - 10.25493/A2KP-FKD
11-  - 10.25493/93YQ-6QM
12-  - 10.25493/GTVB-FQR
13-  - 10.25493/3NTS-Q0B
14-  - 10.25493/5GE0-6MF
15-  - 10.25493/MZE0-BH5
16-  - 10.25493/487V-4AQ
17-  - 10.25493/VAV5-BXU
18-  - 10.25493/YJFW-HPY
19-  - 10.25493/7NJQ-ANH
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
ls transcripts/000230 transcripts/match/ebrains-ph62-jrd; ls entries | grep -i -E "000230|ph62"; cat papers/match/ebrains-ph62-jrd.yaml 2>/dev/null; ls papers/match | grep -E "000230|ph62"; grep -rn "datasets:" claims/*.yaml | grep -v "^claims/[^:]*:[0-9]*:datasets:$" | head; grep -ln "^  datasets:\|^    datasets:\|^  - [0-9]" claims/*.yaml | head
```

```
transcripts/000230:
claims-check-report.md
claims-check.md
claims-report.md
claims.md

transcripts/match/ebrains-ph62-jrd:
paper-match-report.md
paper-match.md
# Whether each paper EBRAINS:ph62-jrd names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: ph62-jrd
date: '2026-12-17'
papers:
- doi: 10.1016/j.crmeth.2022.100221
  relation: IsDocumentedBy
  checks:
    text: true
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 220,260p claims/arbabi-2023.yaml; ls schemas; grep -n -A12 '"datasets"\|"data"' schemas/claims*.json | head -60; grep -rn "data_missing\|not_deposited\|data: none" claims/*.yaml | head
```

```
microglial contamination, with later recorded cells showing less microglial contamination than
    earlier recorded cells ( Figure 2 C; R = −0.33, p = 2.3 x 10 −7
  statistics:
  - test: correlation, not named (Pearson in the code)
    statistic: R = -0.33
    p: 2.3e-7
  data: with_inputs
  depends_on:
  - link-berg-dandi
  datasets:
  - "000209"
  expected:
    quantity: Pearson R, score against break-in time
    value: -0.33
    tolerance: 0.033
  criterion: Break-in time per cell is hours since the donor's first recorded cell, from each file's
    recording time (Methods; the NWB session start time is the standard choice). Pearson correlation
    with score over cells of donors with more than two cells (code, h7; the text gives R without
    naming the test, the code's stat_cor uses Pearson). Reproduced when R is within
    tolerance and p < 0.05; partially when R is negative with p < 0.05 but outside tolerance.
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,55p claims/gao-2018.yaml; grep -n -A2 "datasets:" claims/gao-2018.yaml | head -30
```

```
#    descriptor lists 34 sessions (9 mice) of ALM recording during fastigial or dentate
#    photo-activation and 20 sessions (4 mice) of ALM recording during CN photo-inhibition, with
#    photostimulation codes for fastigial or dentate photo-activation in the sample or delay (500
#    ms) and CN photo-inhibition in the delay (500 ms or 1.3 s). It lists no CN recordings.
#  Both are described as the ALM recordings of Figs. 2 to 4 and Extended Data Figs. 4, 5e, 9 and
#  10, and every claim on those lists both. Supplemental Table 1 shows that the 6 mice of the 0.5 s
#  fastigial photo-activation behavior (Fig. 1g, h) are the 6 mice of ALM recording during fastigial
#  photo-activation, and that the 4 mice of ALM recording during CN photo-inhibition are among the 7
#  mice of 0.5 s CN photo-inhibition (Fig. 1k), so their recording sessions may hold part of those
#  behavioral data (photostimulation was on 33% of trials during recordings and 25% in behavior
#  sessions, Methods). No description names the lesion experiments, the 1.3 s photostimulation
#  experiments, the CN recordings, the photo-inhibition characterization, the movement tests, the
#  VGAT-ChR2-EYFP behavior or the anatomy. Those claims list both datasets, as the paper's only
#  deposits; the author checks each and blocks the claim as data_missing when neither holds the
#  data. They are kept because they are the paper's findings.
#
# Data the paper used, as it reports them (Methods; Supplemental Table 1):
#  - Task. Head-fixed mice report the location of a pole (anterior or posterior) by licking left or
#    right. Sample epoch 1.3 s (pole movement onset to 0.1 s after retraction onset), delay epoch
#    1.3 s, auditory go cue (3.4 kHz, 0.1 s), then the response. Lick early trials (alarm, timeout)
[... 36 more lines not kept]
```

**Agent**

Both archives hold the same electrophysiology NWB files, so I'll list both on every claim, as gao-2018 does. Now I'm checking the full text against the existing claims.

**Agent calls Bash**

```bash
cd paper; head -30 10.1016-j.crmeth.2022.100221.txt; grep -n -i "^results\|^discussion\|^star\|^method\|^table s\|figure s1\b\|supplemental\|^key resources\|lead contact" 10.1016-j.crmeth.2022.100221.txt | head -40; wc -l 10.1016-j.crmeth.2022.100221.txt
```

```
DOI: 10.1016/j.crmeth.2022.100221
Version: as served by europe_pmc
Source: europe_pmc (PMC9142754, open access JATS)
Stored: 2026-12-08
Extracted: JATS XML flattened
------------------------------------------------------------------------
All-viral tracing of monosynaptic inputs to single birthdate-defined neurons in the intact brain

## Summary

Neuronal firing patterns are the result of inputs converging onto single cells. Identifying these inputs, anatomically and functionally, is essential to understand how neurons integrate information. Single-cell electroporation of helper genes and subsequent local injection of recombinant rabies viruses enable precise mapping of inputs to individual cells in superficial layers of the intact cortex. However, access to neurons in deeper structures requires more invasive procedures, including removal of overlying tissue. We developed a method that, through a combination of virus injections, allows us to target 4 or fewer hippocampal cells 48% of the time and a single cell 16% of the time in wild-type mice without use of electroporation or tissue aspiration. We identify local and distant monosynaptic inputs that can be functionally characterized in vivo . By expanding the toolbox for monosynaptic circuit tracing, this method will help further our understanding of neuronal integration at the level of single cells.

## Introduction

The firing properties of individual neurons are the result of a convergence of multiple inputs. Genetically engineered rabies viruses enable identification of monosynaptic inputs to populations of cells ( Wickersham et al., 2007 ; Reardon et al., 2016 ; Ciabatti et al., 2017 ; Chatterjee et al., 2018 ) and have had a significant impact on our ability to dissect neural circuits. However, to understand the input/output transformation in neurons, we need to map the inputs to individual cells, which is not easy to achieve in vivo . Currently, it is possible to target a single “starter cell” in superficial 
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n "^#####\|Figure S[1-4][^0-9]*$\|0.0036\|0.0317\|r = 0.54\|Spearman\|320\|mean vector" 10.1016-j.crmeth.2022.100221.txt | head -40
```

```
/bin/bash: line 1: cd: paper: No such file or directory
37:With this approach, we could unambiguously target four or fewer starter cells in 48% of animals (15 of 31) ( Figure 2 A). In this group, a single starter cell was labeled 33% of the time (5 of 15) ( Figure 2 A), resulting in an overall success rate of 16% (5 of 31) for targeting a single cell in the hippocampus. As expected, longer expression times of the RABV increased the number of rabies-positive cells ( Figure 2 B), the anatomical area over which they were found in the dorsal hippocampus ( Figure S2 A), as well as the number of input cells labeled in the more distant MEC ( Figure S2 B). Hence, we can identify local hippocampal and distant MEC inputs to single cells in the hippocampus ( Figure 3 , Figure 4 and 4 ). The identity of the inputs reflected the identity of the starter cell ( Figure 3 , Figure 4 and 4 ), which is an important indication that the RABV is indeed transsynaptic. For example, the constellation of inputs a single pyramidal neuron and a single interneuron received was very different despite them being located in neighboring regions (distal CA3 and CA2) in the hippocampus ( Figure 3 ). Figure 2 Success rate and number of rabies-positive cells in the dorsal hippocampus (A) The frequency of conclusive starter cells observed with our method. The pie chart inset indicates the proportion of animals in which starter cells could be conclusively identified based on unambiguous staining of helper virus proteins (n = 31 animals, 15 of which were conclusive). (B) Left: the total number of rabies-positive cells observed in the ipsilateral dorsal hippocampus increases as a function of days after the rabies injection (R = 0.58, p = 0.0014, Spearman’s rho, n = 27 animals not including control animals). Numbers next to diamonds indicate the number of starter cells in the “more than one starter cell” category. Right: the number of rabies-positive cells is larger in conclusive animals compared with contr
[... 24 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.crmeth.2022.100221.txt",
 "offset": 477,
 "limit": 60
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.crmeth.2022.100221.txt",
 "offset": 76,
 "limit": 80
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 340,434p paper/10.1016-j.crmeth.2022.100221.txt | grep -v '^$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "conclusive\|excluded\|exclusion\|suite2p\|hanning\|neuropil\|laser\|holding box\|KlustaKwik\|sessions\|40 \?μm\|sagittal" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fd78c70c-769c-43ac-ad6b-5ed2bb49bf14/tool-results/bsmy96i0s.txt | cut -c1-1500
```

```
22:Animals implanted with an optrode were recorded up to two times per day. Before each recording session the microdrive was connected to a digital acquisition system (Axona) to record spikes, and two LEDs were attached to the drive to enable tracking of position and head direction with a tracking system (Axona). Signals from the tetrodes were amplified 5 000-10 000 times and a 0.3-7 kHz bandpass filter was applied. Individual spikes were stored at 48 kHz (8 bits/sample and 50 samples per waveform) with a 32-bit time stamp (96 kHz clock rate). LED position data were recorded at 50 Hz. Each session consisted of two parts. First, the mouse explored an open field environment (1 × 1 × 0.5 m black box with a white, rectangular cue card fixed to one of its walls) for approximately 30 min. Cookie crumbs were thrown into the box throughout until (s)he was satisfied and stopped eating. Second, the mouse was placed in a plexiglass holding box (20 × 25 × 15 cm, lined with a cotton towel) outside and above the open field arena. In this second part, a 473 nm laser (Cobolt 06-MLD, output power max: 100 mW, Hübner Photonics) was connected to the implanted optic fibre via a patch cable (Doric Lenses, Canada) after the power had been adjusted to deliver 7.5-15.14 mW at the end of the patch cable. TTL pulses sent from an Arduino Uno Rev3 (Arduino, Italy) controlled the on/off state of the laser to deliver 1 ms light pulses at 10 Hz continuously. The same TTL was fed in parallel into a spare di
28:Mice were imaged with a custom two-photon benchtop microscope (Femtonics, Hungary) or two-photon miniscope ( Zong et al., 2017 , 2021 ; Obenhaus et al., 2022 ). In both cases, the mice were head-fixed via their head bar and allowed to run freely on a black styrofoam wheel (approximately 85 mm radius and 70 mm width) with a metal shaft fixed through the centre. Each end of the metal shaft was attached to a low friction ball bearing (HK 0608, Kulelager AS, Norway) that was held in place on the
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && which pdftoppm; pdftoppm -r 80 -f 2 -l 5 -png paper/10.1016-j.crmeth.2022.100221.supp-mmc1.pdf s && ls
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1016-j.crmeth.2022.100221.supp-mmc1.pdf')
print(len(d))
for i in [2,4]:
    d[i].get_pixmap(dpi=110).save(f's{i+1}.png')
" && ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.crmeth.2022.100221.supp-mmc1.pdf",
 "pages": "3"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && python tools/claims_check.py claims/jacobsen-2022.yaml paper/10.1016-j.crmeth.2022.100221.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  && sed -n 521,1000p paper/10.1016-j.crmeth.2022.100221.txt | sed 's/ *$//' | paste -sd'|' | sed 's/|\([0-9]\{5\}\)|/\n\1|/g' | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/jacobsen-2022.yaml'
s=open(p).read()
ins='  datasets:\n  - "000230"\n  - ebrains-ph62-jrd\n'
head,rest=s.split('claims:\n',1)
body,checks=rest.split('checks:\n',1)
parts=body.split('\n- id: ')
out=[]
for i,pt in enumerate(parts):
    pt=pt.rstrip('\n')+'\n'+ins.rstrip('\n')
    out.append(pt)
body='\n- id: '.join(out)+'\n'
open(p,'w').write(head+'claims:\n'+body+'checks:\n'+checks)
EOF
grep -c 'ebrains-ph62-jrd' claims/jacobsen-2022.yaml; sed -n 70,80p claims/jacobsen-2022.yaml
```

```
28
#   the open field session", read as spikes over session duration.
schema_version: 2
paper: doi:10.1016/j.crmeth.2022.100221
claims:
- id: fig2a-four-or-fewer-starters
  statement: With the single-cell protocol, starter cells could be identified conclusively in 15
    of 31 animals (48%), and each of these had four or fewer starter cells.
  source: Results, A virus-based method for targeting a single cell and identifying its inputs,
    paragraph 4; Figure 2A
  quote: With this approach, we could unambiguously target four or fewer starter cells in 48% of
    animals (15 of 31) (Figure 2A)
```

**Agent**

Datasets added to all 28 claims. Now the header.

**Agent calls Bash**

```bash
python - <<'EOF'
p='claims/jacobsen-2022.yaml'
s=open(p).read()
old_start=s.index('# Claims for')
old_end=s.index('# Code: the paper')
new='''# Claims for Jacobsen, Nair, Obenhaus, Donato, Slettmoen, Moser & Moser (2022), "All-viral
# tracing of monosynaptic inputs to single birthdate-defined neurons in the intact brain",
# Cell Reports Methods 2, 100221, tested on DANDI:000230 and EBRAINS:PH62-JRD.
#
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-17, protocol as stated in docs/protocol.md. Brought up to that protocol from the file
# of 2026-11-15 (pilot-14), keeping its claim ids.
#
# Text read: the version of record, as paper/10.1016-j.crmeth.2022.100221.txt, flattened from
# the open access JATS of PMC9142754 (Europe PMC): main text, figure legends and STAR Methods,
# followed by the text extracted from the supplement (Document S1, mmc1, with Tables S1 and S2)
# and from Document S2 (mmc2, the article plus supplement as typeset). The supplement's Figures
# S1 to S4 and their legends are images in mmc1 (pages 2 to 5) and do not appear in the text.
# PDF pages could not be rendered in this run, so the values from those legends and panels
# (Figure S2A statistics, values printed in Figures S3B and S4) and from the main figures (pie
# charts of Figures 3 and 4, values printed in Figure 5C) are carried over from the reading of the
# PDF recorded in the check of 2026-11-15, and are marked as read from figures. The quote checker
# cannot find the p-values 0.0036 and 0.0317 (Figure S2A legend) for that reason.
#
'''
s=s[:old_start]+new+s[old_end:]
o1=s.index('# The Data and code availability section')
o2=s.index('# Shared definitions')
new2='''# The Data and code availability section and the Key resources table name one deposit, the
# electrophysiology data on DANDI (000230, version 0.220506.1516). The DANDI archive's title and
# description name the paper and the photostimulation power set points (20 and 40 mW set, 7.5 and
# 15.1 mW actual). EBRAINS PH62-JRD is described as tetrode recordings from two mice foraging in
# an open field with subsequent laser stimulation trials, and its file list is the same NWB files
# as DANDI 000230 (sub-58313, sub-70375; papers/match/ebrains-ph62-jrd.yaml). The paper does not
# name the EBRAINS deposit. The two datasets are taken to hold the same recordings, and every
# claim lists both. Neither description names the histology or the imaging data, and the paper
# deposits them nowhere. Those claims list both datasets, as the paper's only deposits, and keep
# data from the paper's own recordings; the author checks each and blocks the claim as
# data_missing when neither holds the data. They are kept because they are the paper's findings.
# The counts of Table S1 are printed in the supplement.
#
'''
s=s[:o1]+new2+s[o2:]
open(p,'w').write(s)
EOF
sed -n 1,80p claims/jacobsen-2022.yaml | head -30
```

Result: not kept, because it reads the paper's text.

**Agent**

Header done. Adding the new Discussion claim on conclusive and inconclusive animals following a similar trend.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/jacobsen-2022.yaml",
 "old_string": "- id: controls-no-mec-spread",
 "new_string": "- id: fig2b-inconclusive-similar-trend\n  statement: The spread of rabies virus over time followed a similar trend in inconclusive and\n    conclusive animals, which the authors read as a sign that the two groups had similar numbers of\n    starter cells; the exception is a few inconclusive animals with few local rabies-positive cells\n    despite long survival, which overlap with the no-Cre controls.\n  source: Discussion, paragraph 4 (Fifth); Figures 2B and S2\n  quote: Fifth, the spread of the RABV over time followed a similar trend for the inconclusive and\n    conclusive cases\n  criterion: The paper reports no test for this comparison. Over the 27 animals of\n    fig2b-rabies-cells-increase-with-time, split by the conclusive/inconclusive classification of\n    Table S1 (11 conclusive animals with starter cells, 16 inconclusive), the count of\n    rabies-positive cells in the dorsal hippocampus, its spread (as in\n    figs2a-spread-increases-with-time) and the MEC count (Figure S2B) are each set against days\n    with rabies. The paper's word \"similar trend\" fixes no measure. Readings (a) Spearman's rho,\n    the test of the pooled panels, is positive in both groups for the hippocampal count; (b) the\n    same holds for the count, the spread and the MEC count together. No p-value is required\n    within a group, since the paper gives none and the groups are small. Reproduced when a\n    reading holds. The inconclusive animals with low counts at long survival, which the paper\n    names as background, are kept in, as the paper's figure keeps them; leaving them out is shown\n    as a variant.\n  depends_on:\n  - fig2b-rabies-cells-increase-with-time\n  - figs2a-spread-increases-with-time\n  datasets:\n  - \"000230\"\n  - ebrains-ph62-jrd\n- id: controls-no-mec-spread"
}
```

```
The file claims/jacobsen-2022.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/jacobsen-2022.yaml paper/10.1016-j.crmeth.2022.100221.txt; python -c "
import yaml,json,jsonschema
d=yaml.safe_load(open('claims/jacobsen-2022.yaml'));s=json.load(open('schemas/claims.schema.json'))
jsonschema.validate(d,s);print('schema ok',len(d['claims']))"; grep -n ': .*: ' claims/jacobsen-2022.yaml | grep -v '^\s*[0-9]*:#' | grep -v 'quantity\|statement\|quote\|criterion\|source\|inferred' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml,json,jsonschema
class L(yaml.SafeLoader): pass
L.yaml_implicit_resolvers={k:[r for r in v if r[0]!='tag:yaml.org,2002:timestamp'] for k,v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
d=yaml.load(open('claims/jacobsen-2022.yaml'),Loader=L);s=json.load(open('schemas/claims.schema.json'))
jsonschema.validate(d,s);print('schema ok',len(d['claims']), sum('criterion' in c for c in d['claims']), sum('statistics' in c for c in d['claims']), sum('inferred' in c for c in d['claims']))"; grep -c '—\|rather' claims/jacobsen-2022.yaml
```

```
schema ok 29 28 4 3
0
```

**Agent**

I've updated `claims/jacobsen-2022.yaml` to the current protocol. It has 29 claims; 26 have quotes and 3 rest on `inferred` notes. Four carry statistics and 28 have criteria. The quote checker passes except for two values it can't find (below). The file validates against the claims schema once YAML dates are read as strings.

**Text read.** The version of record, from the open-access JATS of PMC9142754, with the supplement's text appended: Document S1 (holding Tables S1 and S2) and Document S2 (the typeset article). Nothing the claims need is missing. Figures S1 to S4 and their legends are only images in the supplement PDF, and I couldn't open PDF pages in this run because no PDF renderer is installed. So these values are carried over from the previous reader's reading of the PDF (2026-11-15), and the opening comment says so:
- the Figure S2A statistics;
- the numbers printed in Figures 5C, S3B and S4;
- the pie-chart fractions in Figures 3 and 4.

For the same reason the checker can't find p = 0.0036 and p = 0.0317 (Figure S2A legend), as before. I checked the Table S1 counts in the new text against every claim, and they agree.

**Code.** The paper reports no original code and links no repository. The Methods point to Rowland et al. (2018) for the analysis code and the scores.

**What changed**
- **Datasets:** every claim now lists both `000230` and `ebrains-ph62-jrd`. The EBRAINS record holds the same electrophysiology files as DANDI:000230 (mice sub-58313 and sub-70375). Neither archive's description mentions the histology or imaging data, and the paper deposits them nowhere. Those claims list both datasets as the paper's only deposits, and the author blocks them as data_missing if neither holds the data.
- **Opening comment:** new provenance, the new source of the text, and a paragraph on the two deposits. The old prose noted that the paper doesn't name the EBRAINS deposit.
- **New claim:** `fig2b-inconclusive-similar-trend`, from Discussion paragraph 4: rabies spread over time followed a similar trend in conclusive and inconclusive animals.
- All existing ids, statements, quotes, expected values and criteria are kept; the new text gave no reason to change them.

**Details the paper leaves open, and the readings named**
- **Pulse time for latency:** (a) the start of the TTL pulse, or (b) its end, 1 ms later.
- **What counts as "responsive":** the paper gives no threshold. The reading is a latency of 2 to 4 ms (widened to 1.8 to 4.4) with fidelity of at least 11.64%, the lowest value among the Figure 5C example cells. A comparison with spikes before the pulse is shown as a variant only.
- **"Similar trend" (new claim):** (a) Spearman's rho is positive in both groups for the hippocampal count; (b) it is positive for the count, the spread and the MEC count together. Leaving out the low-count inconclusive animals is a variant.
- **No test reported for MEC inputs rising with time (Figure S2B):** (a) Spearman's rho is positive with p < 0.05; (b) no animal below 22 days has MEC cells.
- **Which session of the day** the Figure 5C example cells come from (there can be two per day): each is tried.
- **Matching the Figure S3 cell across sessions:** the same cluster label if the dataset keeps one, otherwise the best waveform match, marked as an assumption.
- **"Input cells detected from about 2 weeks":** read as detection by recording.
- **Spread measure (Figure S2A):** the number of sections times 40 µm.
- **Grid, head direction and border cells:** classified with Rowland et al. (2018), which neither reader has read; the author takes the definitions and thresholds from it.

**Missing from the paper.** No deposit for the histology counts or the imaging data. The paper also gives no counts for the background-control animals: the only background figure is "18 background cells", the highest control count, in the Results text.

## End of run

25 turns, 2 minutes, $1.15 at API prices, result: success.
