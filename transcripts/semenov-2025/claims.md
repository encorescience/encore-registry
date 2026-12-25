# semenov-2025 · claims · run 51749949265

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
wc docs/protocol.md claims/fouke-2025.yaml claims/semenov-2025/* paper/*; grep -n '^#' docs/protocol.md; cat claims/fouke-2025.yaml | head -150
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

**Agent calls Bash**

```bash
cat claims/semenov-2025/*.yaml
```

```
<persisted-output>
Output too large (192.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6aeb48c2-909c-472a-8880-ec408fa3ecd7/tool-results/bxoe63e41.txt

Preview (first 2KB):
# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), Cell Reports Physical Science 6, 102660,
# on dandiset 001048.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
# docs/protocol.md version pilot-10, as the reader.
#
# Text read. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC: main
# text, figure legends and STAR Methods, with the supplement (NIHMS2098259-supplement-1.pdf, Figures
# S1 to S4 and Table S1, the Key Resource Table), all in paper/10.1016-j.xcrp.2025.102660.txt. The
# version of record was not read. There is no PDF of the main text, so Figures 1 to 6 were not seen;
# no claim needed a figure the text does not describe.
#
# Code. The paper states "This paper does not report original code". It names the software used:
# Fiji ImageJ 1.53C or MetaMorph 7.7 for soma emission, Grapher 16 for traces and linear regression,
# Origin 8.0 for exponential fits and their standard errors, Sim4Life 5.2 for the field, and RStudio
# in Table S1. No repository was read, so no method detail below is settled by code.
#
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.xcrp.2025.102660.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls paper papers/datasets | head -80; cat papers/datasets/semenov-2025.yaml; cat tools/claims_check.py; ls schema* docs; git log --oneline | head; grep -l 'datasets:' claims/*.yaml | head
```

```
paper:
10.1016-j.xcrp.2025.102660.supp.pdf
10.1016-j.xcrp.2025.102660.txt

papers/datasets:
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
anderson-2025.yaml
andreassen-2022.yaml
andrews-2024.yaml
arbabi-2023.yaml
armstrong-2026.yaml
arsenault-2019.yaml
asari-2009.yaml
[... 245 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/semenov-2025/001271.yaml",
 "allow_large": true
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), Cell Reports Physical Science 6, 102660,
2	# on dandiset 001271.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
4	# docs/protocol.md version pilot-10, as the reader.
5	#
6	# Text read. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with its
7	# main text, figure legends and STAR Methods, and the supplement (NIHMS2098259-supplement-1.pdf,
8	# Figures S1 to S4 and Table S1, the Key Resource Table), all in
9	# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. No main-text PDF was
10	# available, so Figures 1 to 6 could not be looked at. Page 3 of the supplement PDF (Figure S2) was
11	# looked at to read its layout, as its legend does not give it: three neurons, one vehicle
12	# control tested at 45, 63 and 72 V/cm and two TTX neurons tested at 90, 108 and 117 V/cm and at
13	# 54, 72 and 81 V/cm, each at the same fields before and after the solution change, with APs at
14	# the lower fields and a depolarization with small oscillations at the highest before the change.
15	# These values orient the author only; no claim rests on them.
16	#
17	# Code. The paper states "This paper does not report original code". It names the software used:
18	# Fiji ImageJ 1.53C or MetaMorph 7.7 for soma emission, Grapher 16 for traces and linear
19	# regression, Origin 8.0 for fits, Sim4Life 5.2 for the field, and RStudio in Table S1. No
20	# repository was read, so no method detail below is settled by code.
[... 541 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/semenov-2025/001273.yaml",
 "allow_large": true
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), Cell Reports Physical Science 6, 102660,
2	# on dandiset 001273.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
4	# docs/protocol.md version pilot-10, as the reader.
5	#
6	# Text read. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with its
7	# main text, figure legends and STAR Methods, and the supplement (NIHMS2098259-supplement-1.pdf,
8	# Figures S1 to S4 and Table S1, the Key Resource Table), all in
9	# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. No main-text PDF was
10	# available, so Figures 1 to 6 could not be looked at; values shown only in figures (the group
11	# means of Figures 4D and 4E, the n per group of Figure 2D) are not used.
12	#
13	# Code. The paper states that it does not report original code. Exponential fits and the standard
14	# errors of fitted constants were made with Origin 8.0; ROI intensities with MetaMorph; linear
15	# regression with Grapher 16 (STAR Methods, Quantification and statistical analysis).
16	#
17	# Data the paper used. E18 Sprague-Dawley rat hippocampal neurons (BrainBits), cultured about one
18	# week on coverslips, stained with FluoVolt (Di-8-ANEPPS in Figure S1). Two kinds of recording:
19	# (1) Fast imaging of the optical membrane potential (64 x 64 pixels, 3,130 or 3,086.4 frames/s,
20	# 1,200 images per session: 50 ms before, 250 ms during and about 90 ms after the stimulus) with
[... 501 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/semenov-2025/001274.yaml",
 "allow_large": true
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), Cell Reports Physical Science 6, 102660,
2	# on dandiset 001274.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
4	# docs/protocol.md version pilot-10, as the reader.
5	#
6	# Text read. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with
7	# its main text, figure legends and STAR Methods, and the supplement (NIHMS2098259-supplement-1.pdf,
8	# Figures S1 to S4 and Table S1, the Key Resource Table), all in
9	# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. No main-text PDF was
10	# available, so Figures 1 to 6 could not be looked at; numbers shown only in figures are not used.
11	#
12	# Code. The paper states that it does not report original code. Analyses were done with Fiji or
13	# MetaMorph (ROI intensities), Origin 8.0 (exponential fits), Grapher 16 (linear regression) and,
14	# per Table S1, RStudio 2024.04.2 (the LOESS fits are read here as R's loess, see below).
15	#
16	# Data the paper used. E18 Sprague-Dawley rat hippocampal neurons (BrainBits), cultured about one
17	# week on coverslips, stained with FluoVolt (Di-8-ANEPPS in Figure S1). Two kinds of recording:
18	# (1) Fast imaging of the optical membrane potential (64 x 64 pixels, 3,130 or 3,086.4 frames/s,
19	# 1,200 images per session, 50 ms before, 250 ms during and about 90 ms after the stimulus), with
20	# 250-ms unmodulated or 20-Hz amplitude-modulated sine waves at 2 and 20 kHz (Figures 1, 2), in
[... 635 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/semenov-2025/001272.yaml",
 "allow_large": true
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), Cell Reports Physical Science 6, 102660,
2	# on dandiset 001272.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
4	# docs/protocol.md version pilot-10, as the reader.
5	#
6	# Text read. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with its
7	# main text, figure legends and STAR Methods, and the supplement (NIHMS2098259-supplement-1.pdf,
8	# Figures S1 to S4 and Table S1, the Key Resource Table), all in
9	# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. No main-text PDF was
10	# available; the supplement's figures were read from their legends only. Values shown only in
11	# figures (the traces of Figure S1, the n per group of Figure 2D) are not used.
12	#
13	# Code. The paper states "This paper does not report original code". It names the software used:
14	# Fiji ImageJ 1.53C or MetaMorph 7.7 for soma emission, Grapher 16 for traces and linear
15	# regression, Origin 8.0 for fits, Sim4Life 5.2 for the field, and RStudio in Table S1. No
16	# repository was read, so no method detail below is settled by code.
17	#
18	# Data the paper used. E18 Sprague-Dawley rat hippocampal neurons (BrainBits), cultured about one
19	# week on 12-mm coverslips. A single neuron with no apparent somatic contact is centred in the
20	# field, with a bipolar tungsten electrode (two 100-um rods, 120-um gap, 45 degrees, tips 50 um
[... 502 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/semenov-2025/001048.yaml",
 "allow_large": true
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), Cell Reports Physical Science 6, 102660,
2	# on dandiset 001048.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-22, under
4	# docs/protocol.md version pilot-10, as the reader.
5	#
6	# Text read. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC: main
7	# text, figure legends and STAR Methods, with the supplement (NIHMS2098259-supplement-1.pdf, Figures
8	# S1 to S4 and Table S1, the Key Resource Table), all in paper/10.1016-j.xcrp.2025.102660.txt. The
9	# version of record was not read. There is no PDF of the main text, so Figures 1 to 6 were not seen;
10	# no claim needed a figure the text does not describe.
11	#
12	# Code. The paper states "This paper does not report original code". It names the software used:
13	# Fiji ImageJ 1.53C or MetaMorph 7.7 for soma emission, Grapher 16 for traces and linear regression,
14	# Origin 8.0 for exponential fits and their standard errors, Sim4Life 5.2 for the field, and RStudio
15	# in Table S1. No repository was read, so no method detail below is settled by code.
16	#
17	# This dandiset does not hold the paper's data. Its title and description on DANDI (version
18	# 0.250701.1624) are "Plasma membrane conductance changes in response to supraphysiological
19	# hyperpolarization", a study of membrane lesions made by hyperpolarization in HEK cells ("diffuse
20	# zonal electropermeabilization, focal pores, and high-conductance pores"), species Homo sapiens. The
[... 626 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls -d transcripts/semenov* questions/semenov* attempts/semenov* papers/author-notes/semenov* 2>/dev/null; grep -rl "00103[0-5]" --include=*.yaml --include=*.json . | head -20; sed -n 1,60p claims/gao-2018.yaml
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
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
for i in 001030 001031 001032 001033 001034 001035 001048 001271 001272 001273 001274; do echo "== $i"; curl -s -m 30 https://api.dandiarchive.org/api/dandisets/$i/ | python3 -c "
import sys,json
d=json.load(sys.stdin);v=d.get('most_recent_published_version') or d['draft_version'];print(v['version'],v['name'])"; v=$(curl -s https://api.dandiarchive.org/api/dandisets/$i/ | python3 -c "import sys,json;d=json.load(sys.stdin);print((d.get('most_recent_published_version') or d['draft_version'])['version'])"); curl -s https://api.dandiarchive.org/api/dandisets/$i/versions/$v/ | python3 -c "
import sys,json
d=json.load(sys.stdin);print(d.get('description'));print([ (r.get('identifier'),r.get('relation')) for r in d.get('relatedResource') or []])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
which pdftoppm; python3 -c "import fitz" ; echo $TMPDIR; pdftoppm -r 70 -f 2 -l 5 -png paper/*.supp.pdf $TMPDIR/s; ls $TMPDIR; python3 -c "
c=4.18e6
import math
for s,e in((1.64,6300),(.84,6300),(1.64,8100)):
  p=s*e*e*.25/c; print(p,p/2,p*2/math.pi)"; git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.xcrp.2025.102660.supp.pdf",
 "pages": "2-5"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/pm pymupdf 2>&1 | tail -2; mkdir -p $TMPDIR/s; PYTHONPATH=$TMPDIR/pm python3 -c "
import fitz,sys,glob
d=fitz.open(glob.glob('paper/*.supp.pdf')[0])
for i in range(1,5): d[i].get_pixmap(dpi=110).save(sys.argv[1]+f'/p{i+1}.png')
" $TMPDIR/s; ls $TMPDIR/s
```

Result: not kept, because it reads the paper's text.

**Agent**

The full text, Methods and supplement are all there. The supplement's figure pages now render, so I'm reading Figures S1 to S4 before writing the claims.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/p5.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/semenov-2025.yaml <<'EOF'
# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
# 001271 to 001274.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
# files used several ids for one finding, one of them was kept. The attempts, questions and
# transcripts made on those files were not read.
#
# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
# has no paragraph breaks, so sources name the section and the figure, and the place where needed.
#
# CODE. The paper says "This paper does not report original code" and links none, so nothing below is
# settled by code. Software named in it are Fiji ImageJ 1.53C or MetaMorph 7.7 (emission), Grapher 16
# (graphs, linear regression), Origin 8.0 (exponential fits), Sim4Life 5.2 (field) and, in Table S1,
# RStudio 2024.04.2.
#
# DATA THE PAPER USED. E18 Sprague-Dawley rat hippocampal neurons (BrainBits), about one week on
# coverslips.
# (1) Fast imaging of the optical membrane potential of one neuron per field of view, centred between
# the tips of a bipolar tungsten electrode (120-um gap). 64 x 64 pixels after 4 x 4 binning, 3,130 or
# 3,086.4 frames/s, 1,200 images per session (50 ms before, 250 ms during, about 90 ms after the
# stimulus), sessions 20 to 60 s apart, 20 to over 40 sessions per neuron. FluoVolt neurons with
# 250-ms sine waves of 2 or 20 kHz, unmodulated or modulated at 20 Hz (Figures 1, 2); unmodulated
# waves of 2 to 20 kHz in NaCl (16.4 mS/cm) or sodium gluconate (NaGlu, 8.4 mS/cm) solution (Figures
# 3A, 3B); 2-s, 2-kHz waves ramped up over 250 ms in NaGlu (Figure 3C); 2-kHz waves before and about 5
# min after 1 uM tetrodotoxin (TTX) or vehicle (Figure S2). Eight neurons with Di-8-ANEPPS and 2-kHz
# waves (Figure S1). Variables are the soma emission per frame and, per session, the field (V/cm),
# carrier, modulation, solution and order.
# (2) Pulsed laser strobe imaging of FluoVolt neurons (6-ns flashes, full sensor). Figure 4 has 2-us,
# 140 V/cm pulses in two orthogonal field directions from a three-electrode array, 50-ns steps, eight
# replicates, 19 experiments (elongated parallel n = 3, elongated perpendicular n = 6, random shape
# n = 10). Figures 5, 6 and S3 have nine neurons (C1 to C9; C7 is the Figure 5 cell, C8 the Figure S3
# cell), each with a 2-us, 257 V/cm pulse at 50-ns steps and single beats of a 2-kHz sine wave
# modulated at 100 Hz (10 ms) or 154 Hz (6.5 ms) at 20-us steps, 4 to 12 repeats, peak field 136 V/cm
# in Figure 5.
#
# THE DATASETS, from their titles and descriptions on DANDI alone. The paper lists ten dandisets (all
# but 001048) and does not say which figure is in which, nor cite versions.
#  - 001032, 001033, 001034, 001035 (parts 1 to 4 of one series; APs triggered by sine waves and
#    modulated sine waves "at varying frequencies", FluoVolt). Read as Figures 1, 2, 3A and 3B. How
#    the figures divide over the parts is not said, so claims on them list all four.
#  - 001030 (2-kHz sine waves of 2 s, amplitude raised over the first 0.25 s, starting at 25 ms). Read
#    as Figure 3C.
#  - 001031 (100-kHz rectangular bipolar pulses for 2 s). In the paper's list, but no finding of the
#    paper uses such pulses, so no claim rests on it.
#  - 001048 (membrane lesions by hyperpolarization in HEK cells). Not in the paper's list, and the
#    paper has no HEK cells, although the archive record names the paper. No claim rests on it.
#  - 001271 (TTX), Figure S2. 001272 (Di-8-ANEPPS), Figure S1.
#  - 001273 (2-us pulses, neuron shape and position), Figure 4.
#  - 001274 (2-kHz sine waves, also modulated at 100 or 154 Hz), Figures 5, 6 and S3. Its description
#    does not name the 2-us, 257 V/cm pulses on the same nine cells, so claims that need them list
#    001273 as well.
# The mapping is a reading of titles. The author uses whichever of the listed datasets hold the data.
#
# METHOD DETAILS THE PAPER FIXES, cited by the criteria as F1 to F9.
# (F1) F is the emission over the entire soma per frame, F0 its mean before the stimulus, dF = 100% x
#   (F - F0)/F0 (Methods, Recording of the optical APs). FluoVolt emission rises with depolarization.
#   Di-8-ANEPPS emission falls, so its traces are inverted (Figure S1 legend; the Methods say "Figure
#   S2" for this, read as a slip for S1, as S2 is the TTX figure).
# (F2) Traces are not filtered or modified, except those of Figure 3C, corrected for bleaching by
#   subtracting a trace without APs (Methods).
# (F3) The stimulus starts 50 ms into the session and lasts 250 ms (Results; Methods). The dataset's
#   own stimulus record comes first where it has one.
# (F4) A threshold is the lowest field that elicits at least 1 (or at least 5) APs during the 250-ms
#   stimulus (Figure 2D and 3B legends), searched in 5% to 10% steps (Methods).
# (F5) The maximum firing rate of a session is the inverse of the peak-to-peak interval of its first
#   two APs (Methods).
# (F6) Where the paper names no test, its general one is a two-sided Student's t test, paired or
#   unpaired as appropriate, at p < 0.05 (Methods, Quantification and statistical analysis).
# (F7) Strobe data (Methods, Pulsed laser fluorescence microscopy). ROIs lie over the most de- and
#   hyperpolarized membrane regions at the end of the 2-us pulse, seen in the RATIO image (mean of the
#   last 0.5 us of the pulse over the mean of images before and late after it, both low-pass filtered
#   at 12 x 12 pixels). F is the mean emission in the ROI. F0 is the mean before the pulse or, for
#   sine waves, over the first and the last carrier cycle. The same ROIs serve pulse and sine waves.
# (F8) Charging is fitted with dF = dFmax (1 - exp(-t/tau)), t from pulse onset, and discharging with
#   dF = dFmax exp(-t/tau), t from pulse end (Methods), on the mean of eight replicates (Figure 4
#   legend). dFmax is the asymptote (Figure 4D and 4E legend). The cathode-facing pole is the
#   depolarized one (Results). Magnitudes are compared.
# (F9) Pulse sensitivity is dF averaged from 1 to 2 us into the pulse (21 frames) per kV/cm (Results;
#   Figure 6B legend). Sine sensitivity is the regression coefficient between emission change and
#   field after subtraction of the LOESS fit of the whole-cell response, on the wave modulated at 100
#   Hz (Results; Figure 5H and 6C legends). Both are given as positive numbers.
#
# DETAILS THE PAPER LEAVES OPEN, with their readings, cited as O1 to O12. "Under the readings" in a
# criterion means every combination of the readings of the O items it names. The outcome is the one
# they all give. When they differ, the author adopts the reading marked "best supported", as an
# assumption, and shows the others (docs/protocol.md, Reader, step 3). ROIs, labels and fields stored
# in the dataset come before any reading.
# (O1) Soma outline. (a) the connected component nearest the image centre (the neuron is centred,
#   Methods) of an Otsu threshold of the mean pre-stimulus frame, best supported ("entire cell soma");
#   (b) that mask eroded by 2 pixels. Otsu and 2 pixels are standard choices.
# (O2) Length of the F0 interval ("a time interval preceding the electrical stimulation"). (a) all
#   frames before onset, best supported; (b) the last 20 ms before onset.
# (O3) AP detection, given only as "brief emission upticks" in neurons chosen for APs above 5% dF that
#   last about 10 ms. An AP is a local maximum with width at half height of 1 to 20 ms and at least 5
#   ms from a larger one (standard choices; 60 to 90 Hz gives intervals over 11 ms), and (a) a peak
#   above 5% dF over F0, or (b) a rise of at least 5% dF above the lowest point since the previous AP
#   (or since onset), best supported, as it separates upticks from a raised baseline. For
#   Di-8-ANEPPS the paper gives no level, only a lower sensitivity, and the APs drawn in Figure S1
#   reach about 4% to 5%. There the readings are (a) a peak above 5 SD of the pre-stimulus trace,
#   (b) a rise of at least half the median height of the neuron's first APs of each session found by
#   (a), best supported. The 5% level is shown as a variant.
# (O4) Sustained depolarization has no measure. The paper describes "low-amplitude oscillations on top
#   of a continuous depolarization" that may flatten. It is read as no AP by O3 (b) in the last 100 ms
#   of the stimulus while the mean dF there is raised by more than 1 SD of the pre-stimulus trace (a)
#   above F0, or (b) above the mean of the last 40 ms of the recording after the stimulus, best
#   supported, as it is not moved by bleaching. The window and the SD are standard choices. The level
#   is low because the plateaus drawn in Figures S1 and S2 are only about 1% to 3% dF, a third of the
#   AP height or less.
# (O5) Sustained firing has no measure. It is read as at least three APs with one in the last 50 ms of
#   the stimulus (a standard choice).
# (O6) Field strength. Whether V/cm is the peak or RMS field is not said for the 250-ms waves. It is
#   read as the peak (one polarity), as the Figure 5 legend ("the peak electric field was 136 V/cm")
#   and the description of 001030 have it; for modulated waves the peak of the beat. Where a session
#   gives volts only, 36 V/cm per V (description of 001030) is used for the bipolar electrode; the
#   fields printed in Figures S1 and S2 are all multiples of 9 V/cm, which fits it. The simulated
#   profile of Figure S4C peaks at about 42 V/cm per V; that conversion is shown as a variant.
# (O7) Neurons that enter a mean threshold. The Results say Figure 2D is "a separate experiment" but
#   nothing identifies its neurons. (a) every neuron tested with that stimulus in NaCl solution that
#   reaches the AP count; (b) only those whose threshold is bracketed by a session at most 10% lower
#   without that AP count (the 5% to 10% steps of the Methods), best supported.
# (O8) Debris scaling. The paper processed data "with and without scaling". (a) scaled, best
#   supported (the main description); (b) unscaled. Unscaled only, as a deviation, without a debris ROI.
# (O9) ROI size is not given. When the dataset holds no ROIs they are rebuilt from the RATIO image,
#   recorded as a deviation, as (a) a 12 x 12 pixel square centred on the extreme pixel of each sign
#   within the cell, (b) the pixels of the cell beyond half the extreme of each sign, best supported
#   ("over the most polarized membrane regions").
# (O10) Fits of F8. Weighting (a) none, best supported (none is mentioned), (b) 1/SEM^2 of the
#   replicates. Discharge amplitude (a) free, best supported (Origin's fit as written), (b) fixed at
#   the charging dFmax, as the Methods use one symbol.
# (O11) LOESS span, degree and software are not given. Local quadratic fits with span (a) 0.75 (the
#   default of R's loess; RStudio is in Table S1), best supported, (b) 0.5, (c) 0.25. All are wider
#   than a carrier cycle (25 frames).
# (O12) Form of the sine regression. (a) dF of each frame on the signed instantaneous field, best
#   supported ("between the emission change and the electric field strength"), (b) half the
#   peak-to-peak dF of each carrier cycle on the peak field of that cycle.
# Cell shape and orientation (Figure 4) were judged by eye, with no rule beyond "random" for cells
# whose long and short cross-sections could not be told apart. The labels must come from the dataset;
# without them a claim that needs the groups is blocked as metadata_insufficient. The same holds for
# finding which recordings are cells C7 and C8.
#
# WHERE THE PAPER DISAGREES WITH ITSELF. (i) Strobe images run to 6 us after the pulse, 1,440 per
# experiment (Results), or to 5 us after it, 160 per run (Methods); the files decide. (ii) Parallel
# against perpendicular cells is a paired test with p < 0.001 (Results) or an unpaired one with
# p < 0.01 (Figure 4 legend). (iii) The Figure 6D legend's "ratio of values in (D) and (C)" is read as
# (C) over (B). (iv) The temperature rises of fig3-not-heating follow from neither the peak nor the
# RMS field.
schema_version: 2
paper: doi:10.1016/j.xcrp.2025.102660
claims:
- id: ap-amplitude-duration
  statement: Neurons were selected for APs peaking above 5% dF and lasting about 10 ms; typical APs
    were 11.3% dF high and 8 ms long, excluding the afterhyperpolarization.
  source: Methods, Recording of the optical APs and data analyses
  quote: we selected neurons whose APs peaked at a more than 5% Δ F and lasted about 10 ms (typical
    values ... 11.3% ± 0.9% Δ F and 8 ± 0.7 ms duration, excluding afterhyperpolarization; mean ± SEM,
    n = 22)
  datasets: ['001032', '001033', '001034', '001035', '001271']
  expected:
  - quantity: mean AP peak over neurons
    value: 11.3
    tolerance: 0.9
    unit: percent dF
  - quantity: mean AP duration over neurons
    value: 8
    tolerance: 0.7
    unit: ms
  criterion: F1 to F3, under the readings O1 to O3, FluoVolt sessions in NaCl solution before any drug.
    Per neuron the mean peak dF and duration of its APs, then the mean over neurons. The paper does not
    say which 22 neurons these are, so all neurons with APs are used and their number is given. Which
    APs are measured is not given; readings (a) every AP, (b) the first AP of each session, which is
    not merged with others. The duration measure is not given; readings (a) from the start of the rise
    to the first return to F0, best supported, as it leaves out the afterhyperpolarization as the text
    does, (b) the width at half height. These two are reported numbers read in more than one way, so
    the claim is reproduced when both means are within the paper's SEM under one pair of them.
    Partially reproduced when one mean is.
- id: fig1-pure-sine-excites-all
  statement: Unmodulated 250-ms sine waves at 2 kHz and at 20 kHz excited every neuron tested.
  source: Results, Stimulation by 2- and 20-kHz unmodulated sine waves; Figures 1A to 1C
  quote: Pure sine waves at 2 and even 20 kHz excited 100% of neurons
  datasets: ['001032', '001033', '001034', '001035']
  expected:
  - quantity: neurons excited, at each of 2 and 20 kHz
    value: 100
    tolerance: 10
    unit: percent
  criterion: F1 to F3, under the readings O1 to O3. A neuron is excited at a carrier when at least one
    session with an unmodulated wave of it has an AP during the stimulus. Reproduced when at least 90%
    of the neurons tested at each carrier are excited. The highest field tested in any neuron without
    APs is given.
- id: fig1-onset-delay
  statement: Near threshold, isolated APs appeared 100 to 200 ms after the onset of the unmodulated
    sine wave; stronger fields shortened this delay and evoked sustained firing.
  source: Results, Stimulation by 2- and 20-kHz unmodulated sine waves; Figures 1A to 1C
  quote: at near-threshold electric field strengths, isolated APs emerged with a delay of 100-200 ms
    after the sine wave onset ... Increasing the field strength reduced this delay and evoked
    sustained firing
  datasets: ['001032', '001033', '001034', '001035']
  depends_on:
  - fig1-pure-sine-excites-all
  expected:
  - quantity: median first-AP latency at threshold (midpoint and half-width of 90 to 220 ms)
    value: 155
    tolerance: 65
    unit: ms
  criterion: F1 to F4, under the readings O1 to O3 and O5. The near-threshold session of a neuron and
    carrier is that at its 1-AP threshold. Reproduced when the median over them of the first-AP latency
    lies within 90 to 220 ms (the range widened by 10% of each bound), the latency falls with field
    (negative Spearman correlation in more than half of the neurons with APs at three or more fields),
    and more than half of the neurons tested above threshold show sustained firing (O5) at some
    field. The paper gives no test; the median, the Spearman sign and the majorities are standard
    choices.
- id: fig1-max-rate-ceiling
  statement: The maximum firing rate rose linearly with field strength until it reached a ceiling of 60
    to 90 Hz.
  source: Results, Stimulation by 2- and 20-kHz unmodulated sine waves; Figure 1, inset
  quote: The maximum firing rate increased linearly until reaching a ceiling of 60-90 Hz
  datasets: ['001032', '001033', '001034', '001035']
  depends_on:
  - fig1-pure-sine-excites-all
  expected:
  - quantity: ceiling of the maximum firing rate (midpoint and half-width of 54 to 99 Hz)
    value: 76.5
    tolerance: 22.5
    unit: Hz
  criterion: F1 to F3 and F5, under the readings O1 to O3, unmodulated waves. A neuron's ceiling is its
    highest maximum firing rate over sessions. Whether the range is meant for the typical neuron or
    for each is open (the inset shows three neurons); readings (a) the median ceiling over neurons
    lies within 54 to 99 Hz (60 to 90 Hz widened by 10% of each bound), (b) at least 75% of neurons
    have a ceiling in that range. Reproduced when either holds, and, in more than half of the neurons
    with three or more fields up to the ceiling, a straight line of rate on field has a positive slope.
    Linearity has no test in the paper; the r2 of the lines is reported, not judged. The 75% and the
    majority are standard choices.
- id: fig1-excitation-block
  statement: At the highest fields, APs coalesced into low-amplitude oscillations on a continuous
    depolarization, which could flatten and leave the membrane depolarized for the rest of the sine
    wave (an excitation block).
  source: Results, Stimulation by 2- and 20-kHz unmodulated sine waves; Figure 1
  quote: At the highest field strengths, multiple APs coalesced into low-amplitude oscillations on top
    of a continuous depolarization. These oscillations could flatten after several cycles, leaving
    the membrane depolarized for the rest of the sine wave
  datasets: ['001032', '001033', '001034', '001035']
  depends_on:
  - fig1-max-rate-ceiling
  criterion: F1 to F3, under the readings O1 to O4, unmodulated waves. The paper gives no fraction of
    neurons. Reproduced when more than half (a standard choice) of the neurons tested at a field above
    the one that gave their highest maximum firing rate show sustained depolarization (O4) at their
    highest field. Partially reproduced when some but not more than half do. The numbers are given per
    carrier.
- id: fig1-20khz-needs-twice-the-field
  statement: Responses to 20 kHz needed about 2-fold stronger fields than at 2 kHz; all excitation
    thresholds (1 and 5 APs, modulated and unmodulated) were about 2-fold higher.
  source: Results, Excitation thresholds are similar or lower for pure 2- and 20-kHz sine waves than
    those for modulated sine waves; Figure 2D
  quote: All thresholds at 20 kHz were about 2-fold higher than at 2 kHz ( p < 0.0001, two-tailed
    unpaired t test)
  statistics:
  - about: 20 kHz against 2 kHz, all thresholds
    test: two-tailed unpaired t test
    p: 0.0001
    p_relation: "<"
  datasets: ['001032', '001033', '001034', '001035']
  expected:
  - quantity: ratio of mean 20-kHz to mean 2-kHz threshold, for each of the four groups
    value: 2
    tolerance: 0.2
  criterion: F1 to F4, under the readings O1 to O3, O6 and O7. The four groups are unmodulated and
    modulated waves, each for 1 and 5 APs. The paper gives one p for "all thresholds"; readings (a) a
    two-tailed unpaired t test in each group, each with p < 0.0001, best supported, (b) one test over
    the four groups pooled. Reproduced when the four ratios are within tolerance and p < 0.0001.
    Partially reproduced when 20 kHz is higher at p < 0.05 in every group but a ratio or the p bound
    fails.
- id: fig2d-5ap-above-1ap
  statement: All thresholds to elicit 5 APs were higher than those for 1 AP.
  source: Results, Excitation thresholds are similar or lower for pure 2- and 20-kHz sine waves than
    those for modulated sine waves; Figure 2D
  quote: All thresholds to elicit 5 APs were expectedly higher than those for 1 AP
  datasets: ['001032', '001033', '001034', '001035']
  criterion: Thresholds and readings as in fig1-20khz-needs-twice-the-field. The paper reports no test.
    Reproduced when, for each of the four stimuli (2 and 20 kHz, modulated or not), the mean 5-AP
    threshold is above the mean 1-AP threshold. By F4 a neuron's 5-AP threshold cannot be below its
    1-AP threshold, so the number of neurons in which it is strictly higher is also given.
- id: fig2d-modulated-thresholds-higher
  statement: Thresholds for sine waves modulated at 20 Hz were significantly higher than for pure sine
    waves of the same carrier for 5 APs at 2 kHz and for 1 and 5 APs at 20 kHz, so modulation did not
    lower excitation thresholds.
  source: Results, Excitation thresholds are similar or lower for pure 2- and 20-kHz sine waves than
    those for modulated sine waves; Figure 2D and legend
  quote: thresholds for modulated sine waves, which emulate the TI stimulus at the target, were
    significantly higher than those for pure sine waves at the same frequency (for 2 kHz, 5 APs ...
    p = 0.0079; for 20 kHz, 1 and 5 APs, respectively ... p = 0.0142 and p = 0.0037). Thus, modulated
    sine waves were equally or less efficient than pure ones at eliciting APs
  statistics:
  - about: modulated against unmodulated, 2 kHz, 5 APs
    test: two-tailed unpaired t test
    p: 0.0079
  - about: modulated against unmodulated, 20 kHz, 1 AP
    test: two-tailed unpaired t test
    p: 0.0142
  - about: modulated against unmodulated, 20 kHz, 5 APs
    test: two-tailed unpaired t test
    p: 0.0037
  datasets: ['001032', '001033', '001034', '001035']
  criterion: Thresholds and readings as in fig1-20khz-needs-twice-the-field; two-tailed unpaired t
    tests, as the Figure 2D legend names them. Reproduced when the three modulated means are higher
    with p < 0.05 (the Methods' level; the legend marks p < 0.02) and the 2-kHz 1-AP threshold is not
    lower for modulated waves at p < 0.05. Partially reproduced when one or two of the three are
    significant and none goes the other way. A paired test over neurons with both stimuli is shown as
    a variant.
- id: threshold-2khz-unmodulated
  statement: The AP threshold for unmodulated 2-kHz sine waves was 57.7 V/cm (SEM 3.6).
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses,
    last paragraph, citing Figure 2D
  quote: the AP threshold of 57.7 ± 3.6 V/cm for unmodulated 2-kHz sine waves ( Figure 2D )
  datasets: ['001032', '001033', '001034', '001035']
  expected:
  - quantity: mean threshold, unmodulated 2 kHz, NaCl solution
    value: 57.7
    tolerance: 3.6
    unit: V/cm
  criterion: Thresholds as in fig1-20khz-needs-twice-the-field, under the readings O1 to O3, O6 and O7.
    The paper does not say whether this is the 1-AP or the 5-AP threshold; as a reported number read
    two ways, (a) 1 AP (the likelier, as the Figure 3B legend defines the threshold so), (b) 5 APs,
    it is reproduced when the mean over neurons is within the paper's SEM under either.
- id: fig2-modulated-locks-to-beats
  statement: With 20-Hz modulation, firing above threshold locked to the beats, with one AP near the
    peak of each of the five beats and at most two per beat (ten in all), and modulated waves triggered
    no sustained firing or sustained depolarization.
  source: Results, Stimulation by 2- and 20-kHz sinusoids modulated at 20 Hz; Figures 2A and 2B
  quote: single APs emerged near the peak of each beat, so the firing rate equaled the modulation rate
    ... each beat could elicit a pair of APs, so the maximum number of APs evoked by five beats was
    limited to ten. Unlike pure sine waves, modulated stimuli did not trigger sustained firing or
    sustained depolarization
  datasets: ['001032', '001033', '001034', '001035']
  criterion: F1 to F3, under the readings O1 to O4, sessions with 20-Hz modulated waves. The beat
    envelope is taken from the dataset. Where it is not there, the phase is open; readings (a) the wave
    starts at minimal amplitude, so that the five 50-ms beats of the Results peak at 25, 75, 125, 175
    and 225 ms, best supported (five whole beats fit the 250 ms, and the single-beat waves start so in
    the Methods), (b) it starts at maximal amplitude, with peaks at 0, 50, 100, 150, 200 and 250 ms.
    Reproduced when (i) no session has more than ten APs, (ii) over sessions with 5 APs or more, most
    APs fall within 12.5 ms of a beat peak, and (iii) no session shows sustained depolarization (O4).
    Partially reproduced when (ii) holds and (i) or (iii) fails in no more than 10% of sessions.
    Sustained firing by O5 is not used here, as one AP per beat would meet it; firing free of the
    beats is what (i) and (ii) test. The 12.5 ms, the majority and the 10% are standard choices, as
    "near the peak" has no number. The histogram of AP phase is given.
- id: fig2c-pure-more-aps
  statement: In the same neuron, the threshold was typically lower for unmodulated sine waves, and at
    the same field strength pure sine waves triggered more APs than modulated ones.
  source: Results, Stimulation by 2- and 20-kHz sinusoids modulated at 20 Hz, last paragraph; Figures 2A
    to 2C
  quote: the threshold was typically lower for unmodulated signals ( Figures 2A - 2C ). At the same
    field strengths, pure sine waves triggered a larger number of APs
  datasets: ['001032', '001033', '001034', '001035']
  criterion: F1 to F4, under the readings O1 to O3 and O6. Pairs are the modulated and unmodulated
    sessions of one neuron at the same carrier and field, with AP counts averaged over repeats, leaving
    out pairs without APs in either. The paper reports no test. Reproduced when the unmodulated count
    is larger in more pairs than the reverse and the unmodulated 1-AP threshold is lower in more
    neurons than the reverse ("typically"). Partially reproduced when one of the two holds. A
    two-sided paired t test (F6) of the counts is given. At fields where the pure wave causes an
    excitation block its AP count falls; the result without sessions showing sustained depolarization
    (O4) is shown as a variant.
- id: fig3b-low-conductivity-halves-threshold
  statement: Replacing NaCl with sodium gluconate, which lowered conductivity from 16.4 to 8.4 mS/cm,
    reversibly lowered excitation thresholds about 2-fold at all sine wave frequencies from 2 to 20
    kHz.
  source: Results, Decreased extracellular conductivity lowers excitation thresholds; Figures 3A and 3B
  quote: Switching to the NaGlu-based solution reversibly and reproducibly decreased excitation
    thresholds ~2-fold across all sine wave frequencies tested
  datasets: ['001032', '001033', '001034', '001035']
  expected:
  - quantity: ratio of mean NaCl to mean NaGlu 1-AP threshold, at each frequency
    value: 2
    tolerance: 0.2
  criterion: F1 to F4, under the readings O1 to O3, O6 and O7 (O7 applied in each solution). 1-AP
    thresholds for 250-ms unmodulated waves per frequency and solution, 4 to 8 neurons per point in the
    paper (Figure 3B legend). Reproduced when the ratio is within tolerance at every frequency tested in
    both solutions. Partially reproduced when it is above 1 at every one but outside tolerance at some.
    Reversal on return to NaCl is reported for the neurons that have it, as the paper gives no measure.
- id: fig3-extrapolated-threshold
  statement: Extrapolated to a 2 mS/cm solution, excitation by 2-kHz sine waves would be expected at
    about 7 V/cm.
  source: Results, Decreased extracellular conductivity lowers excitation thresholds
  quote: Extrapolating this trend to still lower conductivities, excitation by 2-kHz sine waves would be
    expected at ~7 V/cm in a 2 mS/cm solution
  datasets: ['001032', '001033', '001034', '001035']
  depends_on:
  - fig3b-low-conductivity-halves-threshold
  expected:
  - quantity: extrapolated 2-kHz threshold at 2 mS/cm
    value: 7
    tolerance: 0.7
    unit: V/cm
  criterion: From the mean 2-kHz 1-AP thresholds of fig3b-low-conductivity-halves-threshold. The paper
    does not name its extrapolation. "This trend" is a halving of the threshold for a halving of
    conductivity, which is proportionality, and with the paper's own 57.7 V/cm it gives 57.7 x 2/16.4 =
    7.0 V/cm. The value is therefore the NaCl mean times 2/16.4. Reproduced when it is within
    tolerance. A straight line through the two solutions' means, and the NaGlu mean times 2/8.4, are
    shown as variants.
- id: fig3-not-heating
  statement: Excitation by pure sine waves was not caused by heating. The calculated adiabatic rise was
    2.5 C after 250 ms at 63 V/cm in NaCl solution and at most 1.24 C for the same stimulus in the
    low-conductivity solution, where it evoked sustained firing like that at 81 V/cm in NaCl (4.1 C).
  source: Results, Decreased extracellular conductivity lowers excitation thresholds; Figure 3A
  quote: The same stimulation in the low-conductance solution elicited sustained neuron firing while the
    temperature rise would not exceed 1.24°C. This sustained firing response was similar to the effect
    of 81 V/cm in the NaCl solution, which would heat by 4.1°C in the adiabatic conditions. These
    observations prove that excitation by pure sine waves was not caused by heating
  datasets: ['001032', '001033', '001034', '001035']
  expected:
  - quantity: adiabatic rise, 63 V/cm, 250 ms, 16.4 mS/cm
    value: 2.5
    tolerance: 0.25
    unit: degrees C
  - quantity: adiabatic rise, 63 V/cm, 250 ms, 8.4 mS/cm
    value: 1.24
    tolerance: 0.124
    unit: degrees C
  - quantity: adiabatic rise, 81 V/cm, 250 ms, 16.4 mS/cm
    value: 4.1
    tolerance: 0.41
    unit: degrees C
  criterion: Two parts. (i) The rises are arithmetic on the paper's own values, conductivity x E^2 x
    duration over the volumetric heat capacity, with no dissipation. The heat capacity (that of water,
    4.18 J per cm3 per K, is a standard choice) and the E used for a sine wave are not given; readings
    (a) the peak (3.89, 1.99 and 6.44 C), (b) the RMS (1.95, 1.00 and 3.22 C), (c) E^2 scaled by 2/pi,
    the mean of a rectified sine (2.48, 1.27 and 4.10 C). Only (c) gives the paper's three numbers. It
    was found by matching them and is not stated in the paper, so this part shows only that the
    numbers agree with each other, and is reported, not judged. (ii) The dataset decides the claim.
    F1 to F3, under the readings O1 to O3, O5 and O6, for neurons tested with 250-ms, 2-kHz unmodulated
    waves in both solutions. The Figure 3A neuron is identified by its fields, 63 and 81 V/cm among
    them, and its repeated changes of solution. Reproduced when a neuron tested in both solutions shows
    sustained firing (O5) at 63 V/cm in NaGlu, more APs there than at 63 V/cm in NaCl, and sustained
    firing at 81 V/cm in NaCl. Partially reproduced when the first two hold and 81 V/cm in NaCl was not
    tested. Blocked (other) when no neuron was tested at 63 V/cm in both solutions.
- id: fig3c-sustained-firing-2s
  statement: In the low-conductivity solution, a 2-s unmodulated 2-kHz sine wave ramped up over 250 ms
    evoked firing for its whole duration; the rate rose with field until replaced by a firing block
    with sustained depolarization, which had developed before the end of the ramp.
  source: Results, Decreased extracellular conductivity lowers excitation thresholds, last paragraph;
    Figure 3C
  quote: we observed sustained firing for the entire duration of the sine wave ( Figure 3C ). The rate of
    firing increased with the electric field strength until it was replaced by a firing block and
    sustained depolarization. The block had already developed before the end of the 250-ms ramp-up
    period
  datasets: ['001030']
  criterion: F1 to F3 with the bleaching correction of F2, under the readings O1 to O4, with the onset
    from the dataset (its description gives 25 ms) and the windows below in place of those of O4. The
    trace without APs that is subtracted is the neuron's own session at the highest field without APs;
    where there is none, a straight line through the frames before the stimulus and after it, as a
    deviation. The paper gives no count of neurons and shows one. Reproduced when, in more than half
    of the neurons (a standard choice), (i) at some field APs occur in every 250-ms bin of the stimulus
    after the ramp, (ii) the AP count rises with field up to some field, and (iii) at the highest field
    there is no AP from 250 ms after onset to the end of the stimulus, with the mean dF there raised
    as in O4. Partially reproduced when (i) and (ii) hold but no block is seen. The solution is checked
    in the dataset, whose description does not name it.
- id: figs1-eight-neurons
  statement: The Di-8-ANEPPS control experiments were made on eight neurons, at field strengths tested in
    a random sequence.
  source: Results, Sensitivity to unmodulated sine waves was not caused by FluoVolt dye
  quote: Experiments were performed on eight neurons using different electric field strengths tested in a
    random sequence
  datasets: ['001272']
  expected:
  - quantity: neurons recorded with Di-8-ANEPPS
    value: 8
    tolerance: 0
    unit: neurons
  criterion: Neurons are counted from the dataset's subjects, sessions or cell identifiers, each
    recording once. The tolerance is 0, as the count is whole and 10% of 8 admits no other. The number
    of neurons whose fields do not simply rise with session order is reported, not judged.
- id: figs1-aps-as-emission-decrease
  statement: With Di-8-ANEPPS, APs appear as brief reductions of emission, opposite in sign to FluoVolt.
  source: Results, Sensitivity to unmodulated sine waves was not caused by FluoVolt dye; Methods, Recording
    of the optical APs and data analyses; Figure S1 legend
  quote: APs were identified by the reduction instead of the increase of emission
  datasets: ['001272']
  criterion: F1 to F3, under the readings O1 to O3. Detection is run on the trace as recorded and on the
    inverted trace, over all sessions. Reproduced when, in every neuron with APs, the inverted traces
    give more APs than the traces as recorded. The counts each way are given.
- id: figs1-near-threshold-delayed-aps
  statement: Near threshold, 2-kHz sine waves elicited one or a few delayed APs in Di-8-ANEPPS neurons.
  source: Results, Sensitivity to unmodulated sine waves was not caused by FluoVolt dye; Figure S1
  quote: Stimulation near the threshold elicited one or a few delayed APs
  datasets: ['001272']
  depends_on:
  - figs1-aps-as-emission-decrease
  criterion: F1 to F4, under the readings O1 to O3. The near-threshold session of a neuron is that at its
    1-AP threshold, the median being taken over repeats. "A few" is read as at most three (a standard
    choice). "Delayed" has no number here; it is read as a first-AP latency longer than the median
    latency of the neuron's sessions at higher fields. The 100 to 200 ms given for FluoVolt is not
    required, as the single near-threshold AP drawn in Figure S1 comes at about 70 ms; the latencies are
    reported beside it. Reproduced when more than half of the neurons with APs (a standard choice) have
    one to three delayed APs at threshold.
- id: figs1-stronger-field-shorter-delay-sustained-firing
  statement: In Di-8-ANEPPS neurons, increasing the field strength reduced the delay to the first AP and
    induced sustained firing.
  source: Results, Sensitivity to unmodulated sine waves was not caused by FluoVolt dye; Figure S1
  quote: Increasing the electric field strength reduced the delay and induced sustained firing
  datasets: ['001272']
  depends_on:
  - figs1-aps-as-emission-decrease
  criterion: F1 to F3, under the readings O1 to O3 and O5. The paper reports no test. Reproduced when the
    Spearman correlation of first-AP latency with field is negative in more than half of the neurons
    with APs at three or more fields, and more than half of all neurons show sustained firing (O5) at
    some field. The correlation and the majorities are standard choices.
- id: figs1-culminates-in-sustained-depolarization
  statement: In Di-8-ANEPPS neurons, sustained firing gave way to sustained depolarization at the
    strongest fields.
  source: Results, Sensitivity to unmodulated sine waves was not caused by FluoVolt dye; Figure S1
  quote: induced sustained firing that culminated in sustained depolarization
  datasets: ['001272']
  depends_on:
  - figs1-stronger-field-shorter-delay-sustained-firing
  criterion: F1 to F3, under the readings O1 to O5. The paper gives no fraction of neurons. Reproduced
    when more than half of the neurons (a standard choice) show sustained depolarization (O4) at their
    highest field and more APs at some lower field. Partially reproduced when some but not more than
    half do.
- id: figs1-noisier-than-fluovolt
  statement: Di-8-ANEPPS traces were noisier than FluoVolt traces, as the dye has a lower voltage
    sensitivity.
  source: Results, Sensitivity to unmodulated sine waves was not caused by FluoVolt dye
  quote: Compared to FluoVolt recordings, the traces were expectedly noisier (Di-8-ANEPSS has a lower
    voltage sensitivity)
  datasets: ['001272', '001032', '001033', '001034', '001035']
  depends_on:
  - figs1-aps-as-emission-decrease
  criterion: F1 to F3, under the readings O1 to O3. The FluoVolt side is the neurons stimulated with
    250-ms, 2-kHz unmodulated waves in NaCl solution. "Noisier" has no measure; readings (a) the median
    AP height over the SD of the pre-stimulus dF, best supported, as the text ties the noise to
    sensitivity, (b) the SD of the pre-stimulus dF alone. Reproduced when the median over neurons is
    worse for Di-8-ANEPPS (lower ratio, larger SD). A two-sided unpaired t test (F6) is reported.
- id: figs1-effects-same-as-fluovolt
  statement: Overall, the effects of 2-kHz sine waves in Di-8-ANEPPS neurons did not differ from those
    seen with FluoVolt, so excitation by unmodulated sine waves is not a sensitization by FluoVolt.
  source: Results, Sensitivity to unmodulated sine waves was not caused by FluoVolt dye; Discussion, second
    paragraph
  quote: Overall, stimulation effects were not different from those observed with FluoVolt dye
  datasets: ['001272', '001032', '001033', '001034', '001035']
  depends_on:
  - figs1-near-threshold-delayed-aps
  - figs1-stronger-field-shorter-delay-sustained-firing
  - figs1-culminates-in-sustained-depolarization
  criterion: A claim of absence for which the paper names no measure and no test. Its text compares the
    pattern of responses, so the claim is judged on that. Reproduced when the three claims it depends
    on are reproduced, partially reproduced when one or two are, not reproduced when none is. The
    concern the paper answers is a sensitization by FluoVolt (Discussion), which would lower FluoVolt
    thresholds, so the 1-AP thresholds (F4, O3, O6) of the two dyes are also compared, with a
    two-sided unpaired t test (F6) and the 95% interval of the difference. That comparison is
    reported, not judged, as the paper does not make it and the Di-8-ANEPPS fields were no threshold
    search.
- id: figs2-neurons-tested
  statement: The tetrodotoxin experiment was replicated in several neurons, with vehicle controls;
    representative traces come from at least 4 independent replications in different cells.
  source: Methods, Quantification and statistical analysis; Figure S2 legend
  quote: Representative traces of the optical membrane potentials were selected from at least 4 and
    usually 8-15 independent replications in different cells
  datasets: ['001271']
  expected:
  - quantity: neurons in the TTX experiment, at least
    value: 4
    tolerance: 0
    unit: neurons
  criterion: Neurons are counted from the dataset's subjects, sessions or cell identifiers, each once,
    and split into TTX and vehicle by its metadata. The sentence is a general one and gives no count for
    this experiment. Readings (a) at least 4 TTX neurons, (b) at least 4 neurons over TTX and vehicle;
    reproduced when either holds, with at least one vehicle neuron (Figure S2 shows one). The value is
    a lower bound, so the tolerance is 0.
- id: figs2-before-firing-then-depolarization
  statement: Before the drug, unmodulated 2-kHz sine waves evoked repetitive APs at lower fields and a
    sustained depolarization with small oscillations at the highest fields.
  source: Figure S2, traces before the change of solution; Results, Tetrodotoxin blocks sustained
    depolarization
  inferred: No sentence states this for the Figure S2 neurons. It is read from the traces of Figure S2
    recorded before TTX or vehicle (45 to 117 V/cm) and from its title, which says TTX abolishes "both
    firing and sustained depolarization"; the Results state the same pattern for Figures 1 and 3.
  datasets: ['001271']
  criterion: F1 to F3, under the readings O1 to O4, sessions before the change of solution. Reproduced
    when every neuron has APs in some session and more than half (a standard choice) show sustained
    depolarization (O4) at their highest field and more APs at a lower one. In the third neuron of
    Figure S2 the oscillations at the highest field last to the end of the stimulus, so the AP count
    and the mean dF of the last 100 ms are given per session.
- id: figs2-depolarization-reversible
  statement: The sustained depolarization induced by intense unmodulated sine waves reversed immediately
    when the stimulus ended, so it was not due to membrane electroporation, which would take seconds or
    longer to repair.
  source: Results, Tetrodotoxin blocks sustained depolarization, first sentences, citing Figures 1 and 3
  quote: The sustained depolarization induced by intense unmodulated sine waves ( Figures 1 and 3 ) was
    immediately reversible upon stimulus cessation. It was not related to membrane electroporation,
    which would take seconds or longer to repair
  datasets: ['001030', '001032', '001033', '001034', '001035', '001271']
  depends_on:
  - fig1-excitation-block
  criterion: F1 to F3, under the readings O1 to O3, all FluoVolt sessions with sustained depolarization by
    O4 (a), as O4 (b) already assumes the reversal. "Immediately" has no number; the contrast is with
    seconds, and about 90 ms are recorded after the stimulus. Reproduced when, in at least 90% of these
    sessions, the mean dF from 50 ms after the end of the stimulus to the end of the recording is
    below half the mean dF of the last 100 ms of the stimulus. The window, the half and the 90% are
    standard choices. The decay time to half is given. The result per dataset is given, and the
    sessions of 001032 to 001035 and 001030 (Figures 1 and 3, which the sentence cites) decide if they
    differ from 001271.
- id: figs2-ttx-abolishes-aps
  statement: Tetrodotoxin (1 uM) abolished the APs evoked by unmodulated 250-ms, 2-kHz sine waves.
  source: Results, Tetrodotoxin blocks sustained depolarization; Figure S2 and legend
  quote: the inhibition of sodium channels with 1 μM tetrodotoxin not only abolished the APs
  datasets: ['001271']
  depends_on:
  - figs2-before-firing-then-depolarization
  criterion: F1 to F3, under the readings O1 to O3. Per TTX neuron, sessions at the same field before and
    about 5 min after TTX, at every field tested both times (Figure S2 shows three per neuron). A third
    reading of O3, a peak above 5 SD of the pre-stimulus trace, is shown as a variant. Reproduced when
    no session after TTX has an AP at a field that evoked APs before. Partially reproduced when that
    holds in most TTX neurons but not all. AP counts per pair are given.
- id: figs2-ttx-blocks-sustained-depolarization
  statement: Tetrodotoxin also fully blocked the sustained depolarization caused by intense sine waves,
    consistent with its arising from repeated activation of voltage-gated sodium channels.
  source: Results, Tetrodotoxin blocks sustained depolarization; Figure S2 and legend
  quote: Consistent with this hypothesis, the inhibition of sodium channels with 1 μM tetrodotoxin not
    only abolished the APs but also fully blocked the sustained depolarization
  datasets: ['001271']
  depends_on:
  - figs2-before-firing-then-depolarization
  criterion: F1 to F3, under the readings O1, O2 and O4. Per TTX neuron, the fields tested before and
    after TTX at which sustained depolarization (O4) was present before. Reproduced when it is absent
    after TTX at all of them, that is, the mean dF of the last 100 ms of the stimulus is not raised
    above the O4 level ("fully"). Partially reproduced when that holds in most TTX neurons but not all.
    The means before and after are given per pair, with a two-sided paired t test (F6) reported.
    Blocked (other) when no TTX neuron has sustained depolarization before TTX.
- id: figs2-vehicle-keeps-response
  statement: In vehicle controls, recorded again about 5 min after replacement by the same solution
    without tetrodotoxin, firing and sustained depolarization persisted.
  source: Figure S2 and legend, vehicle control
  inferred: No sentence states the vehicle result. It is read from the traces of the vehicle neuron in
    Figure S2, alike before and after at 45, 63 and 72 V/cm, and from the legend, which describes the
    vehicle control.
  datasets: ['001271']
  depends_on:
  - figs2-before-firing-then-depolarization
  criterion: F1 to F3, under the readings O1 to O4. Per vehicle neuron, sessions at the same field before
    and after the change. Reproduced when every vehicle neuron still fires APs after the change at some
    field that evoked them before, and shows sustained depolarization after wherever it did before at
    its highest shared field. AP counts and maximum rates (F5) per pair are given; a decline is
    reported, not judged, as the paper describes a gradual rundown (Figure 3A legend). Blocked (other)
    when the dataset holds no vehicle neuron.
- id: fig4-polarized-poles-face-electrodes
  statement: In neurons of all shapes, a 2-us pulse polarized mainly the membrane facing the electrodes,
    while even large neurites showed little or no polarization.
  source: Results, Kinetics of membrane charging by pulsed electric fields, after the Figure 4 legend;
    Figures 4A to 4C
  quote: In neurons of all shapes, the electric field primarily polarized membrane portions facing the
    electrodes ... Unexpectedly, even large neurites showed little to no polarization
  datasets: ['001273']
  criterion: F7. The paper gives no measure. Per experiment, the RATIO image of the Methods and the field
    direction from the dataset. Reproduced when, in more than half of the experiments of each shape
    group (of all 19 when the labels are missing), the most depolarized and the most hyperpolarized
    pixel of the cell lie on opposite sides of its centroid along the field axis, with the
    depolarized one towards the cathode where the polarity is given. The majority, the extreme pixels
    and the centroid are standard choices. The part on neurites needs an outline of them that the paper
    does not give, and is reported, not judged. Blocked as metadata_insufficient when the field
    direction cannot be told from the dataset.
- id: fig4-orientation-time-constants
  statement: Aligning elongated cells with the field doubled the time constants of membrane charging
    compared with elongated cells perpendicular to it and with randomly shaped cells.
  source: Results, Kinetics of membrane charging by pulsed electric fields, after the Figure 4 legend;
    Figures 4A, 4D and 4E
  quote: Aligning elongated cells with the electric field doubled the time constants, as compared to either
    the same cells oriented perpendicular to the field ( p < 0.001, paired t test) or to randomly
    shaped cells ( p < 0.01, unpaired t test)
  statistics:
  - about: elongated cells, parallel against perpendicular (Results)
    test: paired t test
    p: 0.001
    p_relation: "<"
  - about: elongated cells, parallel against perpendicular (Figure 4D and 4E legend)
    test: unpaired two-tailed t test
    p: 0.01
    p_relation: "<"
    n: 3 parallel and 6 perpendicular experiments
  - about: elongated parallel against random cells
    test: unpaired t test
    p: 0.01
    p_relation: "<"
    n: 3 parallel and 10 random experiments
  datasets: ['001273']
  expected:
  - quantity: ratio of mean time constant, parallel to perpendicular
    value: 2
    tolerance: 0.2
  - quantity: ratio of mean time constant, parallel to random
    value: 2
    tolerance: 0.2
  criterion: F7 and F8, under the readings O8 to O10. Groups from the dataset's labels. Which time constant
    doubled is open; as a reported number read in more than one way, (a) charging, which the Results
    name just before ("charging was about 2-fold faster" across the long axis), (b) charging and
    discharging, each averaged over the two poles. The orientation test is open as the paper
    disagrees with itself; readings (a) unpaired on the legend's groups, best supported, as 3 and 6
    experiments cannot all be paired, (b) paired, on elongated cells imaged in both directions, with
    the pairs of a cell's poles and time constants pooled if p < 0.001 is out of reach with so few
    cells. Reproduced when, under (a) or (b) of the time constants, both ratios are within tolerance
    and both comparisons reach p < 0.01. Partially reproduced when the parallel mean is larger in both
    comparisons at p < 0.05 but a ratio is outside tolerance or a p above 0.01. Every ratio is given
    per pole.
- id: fig4-no-pole-difference
  statement: The maximum optical TMP and the charging and discharging time constants did not differ
    between the cathode- and anode-facing poles, indicating no rectification of the applied field.
  source: Results, Kinetics of membrane charging by pulsed electric fields, after the Figure 4 legend;
    Figures 4D and 4E
  quote: Δ F max did not differ at the cathodic and anodic cell poles, indicating the lack of
    rectification of the applied electric field. Charging and discharging time constants did not
    differ between the two poles either
  datasets: ['001273']
  criterion: A claim of absence. F7 and F8, under the readings O8 to O10. The paper names no test for it;
    by F6 it is a two-sided t test at p < 0.05, paired, as the two poles belong to one experiment, over
    all 19 experiments, for the size of dFmax, the charging and the discharging time constant.
    Reproduced when none of the three differs, not reproduced when any does. The mean differences and
    their 95% intervals are given either way, with the unpaired test as a variant.
- id: fig4-discharging-slower
  statement: Discharging time constants were larger than charging ones in the same cell, except in
    elongated cells aligned with the field.
  source: Results, Kinetics of membrane charging by pulsed electric fields, after the Figure 4 legend;
    Figures 4D and 4E
  quote: discharging time constants were always larger than the charging ones in the same cell ( p <
    0.001, paired t test), with the exception of elongated cells aligned with the field
  statistics:
  - about: discharging against charging (Results)
    test: paired t test
    p: 0.001
    p_relation: "<"
  - about: discharging against charging, groups marked in Figures 4D and 4E (legend)
    test: paired two-tailed t test
    p: 0.01
    p_relation: "<"
  datasets: ['001273']
  criterion: F7 and F8, under the readings O8 to O10. Two-sided paired t test of discharging against
    charging time constants. What was pooled for p < 0.001 is not given; readings (a) the experiments
    other than elongated parallel ones, both poles together, best supported by the exception the
    sentence makes, (b) the same, each pole alone, (c) all 19 experiments, both poles together.
    Reproduced when discharging is larger with p < 0.001 under one of them, and the elongated parallel
    group shows no larger discharging time constant at p < 0.05. Partially reproduced when it is larger
    at p < 0.05 only, or when the parallel group differs too or cannot be told apart. "Always" is
    reported as the number of experiments and poles in which discharging is larger.
- id: fig4-pooled-time-constants
  statement: Pooled over all 19 experiments, charging and discharging time constants averaged 0.7 and
    0.91 us at the cathodic pole and 0.65 and 0.8 us at the anodic pole.
  source: Results, Kinetics of membrane charging by pulsed electric fields, after the Figure 4 legend;
    Figures 4D and 4E (ALL)
  quote: The time constants pooled together for all cells averaged 0.7 ± 0.08 (charging) and 0.91 ± 0.08
    (discharging) μs for the cathodic cell pole and 0.65 ± 0.05 and 0.8 ± 0.07 μs for the anodic pole,
    respectively (mean ± SEM, n = 19)
  datasets: ['001273']
  expected:
  - quantity: charging time constant, cathodic pole
    value: 0.7
    tolerance: 0.08
    unit: us
  - quantity: discharging time constant, cathodic pole
    value: 0.91
    tolerance: 0.08
    unit: us
  - quantity: charging time constant, anodic pole
    value: 0.65
    tolerance: 0.05
    unit: us
  - quantity: discharging time constant, anodic pole
    value: 0.8
    tolerance: 0.07
    unit: us
  criterion: F7 and F8, under the readings O8 to O10. The mean over the 19 experiments (a cell in one field
    direction, as the groups of 3, 6 and 10 add up to 19). Tolerances are the paper's SEMs. Reproduced
    when all four are within tolerance, partially reproduced when two or three are. If the dataset
    holds a number of experiments other than 19, all are used and the difference is a deviation.
- id: fig4-full-charge-within-3us
  statement: Membranes exceed 95% of full charge in under 3 us, even in the largest neurons and with the
    least efficient alignment with the field.
  source: Results, Kinetics of membrane charging by pulsed electric fields, after the Figure 4 legend
  quote: It will take <3 μs to exceed 95% of the full charge, even in the largest neurons and with the
    least efficient cell alignment with the field
  datasets: ['001273']
  depends_on:
  - fig4-pooled-time-constants
  criterion: F8, under the readings O8 to O10. By the paper's exponential, 95% of full charge takes 3.0
    charging time constants (ln 20). Whether the bound is for each cell or for the least efficient
    group is open; readings (a) every experiment and pole is below 3 us, best supported ("even in the
    largest neurons"), (b) the mean of the elongated parallel group is, at both poles. Reproduced when
    (a) holds, partially reproduced when only (b) does. The paper's further inference, full
    polarization in each cycle at 100 to 200 kHz, is not tested.
- id: fig5-carrier-antiphasic
  statement: During a single beat of a 2-kHz sine wave, the optical TMP in ROIs 1 and 2 on opposite sides
    of the cell oscillated with the carrier in opposite phases, in proportion to the sine wave
    amplitude.
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses;
    Figures 5C, 5D and 5H
  quote: Optical TMP oscillated in synchrony with the carrier sine wave in the opposite phases ... These
    oscillations, proportional to the sine wave amplitude, were superimposed on the gradual
    depolarization of the entire cell
  datasets: ['001274']
  criterion: F7, under the readings O8, O9 and O11. Cell C7, waves modulated at 100 and 154 Hz, dF averaged
    over repeats, minus its LOESS fit. The paper gives no test. As standard choices, reproduced when, at
    both rates, (i) the largest spectral peak above 500 Hz in ROI 1 is at 2 kHz, within one bin, (ii)
    the subtracted traces of ROIs 1 and 2 have a negative Pearson correlation with p < 0.05, and (iii)
    half the peak-to-peak per carrier cycle in ROI 1 rises with the peak field of the cycle (positive
    slope, p < 0.05). ROI 2 is not used for (i) and (iii), as its oscillations are "paradoxically small"
    in this cell (Figure 5 legend). Partially reproduced when that holds at one rate. The same is
    given for the other cells.
- id: fig5-whole-cell-depolarization
  statement: During the beat the whole cell gradually depolarized as the sine wave amplitude increased.
  source: Figure 5C and 5D legend; Results, Asymmetric and less-efficient membrane charging by sine waves
    compared to pulses
  quote: These high-frequency oscillations superimpose a gradual whole-cell depolarization that develops as
    the sine wave amplitude increases
  datasets: ['001274']
  criterion: F7, under the readings O8, O9 and O11. Cell C7, waves modulated at 100 and 154 Hz. The
    whole-cell response is the LOESS fit (Figure 5 legend), made per repeat. The paper gives no measure
    or test; readings (a) the fit at the peak of the beat, best supported, (b) its mean over the beat,
    each against zero (F0) over repeats with a two-sided one-sample t test at p < 0.05 (F6).
    Reproduced when both ROIs are depolarized (positive dF) at both rates, partially reproduced when
    that holds for one rate or one ROI. The other cells are reported; in Figure S3 the fit of ROI 2 is
    raised at 100 Hz and close to flat at 154 Hz.
- id: fig5-sine-asymmetry-c7
  statement: In the cell of Figure 5, the 2-us pulse polarized the depolarized ROI 2 about 30% less than
    the hyperpolarized ROI 1, while sine wave oscillations in ROI 2 were up to 90% smaller than in ROI
    1.
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses;
    Figures 5B to 5D
  quote: Unexpectedly, in this cell, the oscillations in ROI 2 were up to 90% smaller than those in ROI 1
    (compared to just 30% smaller when the same cell was polarized with the 2-μs pulse)
  datasets: ['001273', '001274']
  expected:
  - quantity: pulse, ROI 2 smaller than ROI 1 by
    value: 30
    tolerance: 3
    unit: percent
  - quantity: sine wave, ROI 2 smaller than ROI 1 by up to
    value: 90
    tolerance: 9
    unit: percent
  criterion: F7 and F9, under the readings O8, O9 and O11. Cell C7. Both numbers are read in more than one
    way. Pulse (a) the largest value of the 5-point running average during the pulse ("maximum
    depolarization"; Figure 5B legend), (b) the mean from 1 to 2 us (Figure 6B legend). Sine, the
    larger reduction of the 100- and 154-Hz waves, from (a) half the peak-to-peak per carrier cycle
    after LOESS subtraction, the largest reduction over cycles whose ROI 1 amplitude is at least half
    its maximum (a standard choice), (b) the sine sensitivities of the two ROIs (O12). Reproduced when
    both values are within tolerance under one pulse and one sine reading. Partially reproduced when
    ROI 2 is the smaller with both stimuli, and more so with sine waves, but a value is outside
    tolerance.
- id: figs3-sine-asymmetry-c8
  statement: In a second neuron (Figure S3), polarization in the hyperpolarized ROI 1 was 20% smaller than
    in ROI 2 with the 2-us pulse and 40% smaller with sine waves, and the antiphasic oscillations did
    not migrate to a new area.
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses; Figures
    S3B to S3F
  quote: With the 2-μs pulse, polarization in ROI 1 was 20% smaller than in ROI 2 ( Figure S3B ); however,
    with sine waves, it became 40% smaller ( Figures S3C and S3D ), and the antiphasic oscillations did
    not migrate to a new area
  datasets: ['001273', '001274']
  expected:
  - quantity: pulse, ROI 1 smaller than ROI 2 by
    value: 20
    tolerance: 2
    unit: percent
  - quantity: sine wave, ROI 1 smaller than ROI 2 by
    value: 40
    tolerance: 4
    unit: percent
  criterion: Cell C8, measures and readings as in fig5-sine-asymmetry-c7, with ROIs 1 and 2 exchanged. The
    sine value is not given as "up to", so per-cycle reading (a) uses the median over cycles, and the
    100- and 154-Hz waves and their mean are each a reading. Reproduced when both values are within
    tolerance under one pulse and one sine reading. Partially reproduced when ROI 1 is the smaller with
    both stimuli, and more so with sine waves, but a value is outside tolerance. The part on migration
    rests on the 12 ROIs of Figure S3E (1 to 6 in S3F, 7 to 12 in S3G) and is reported, not judged,
    unless the dataset holds them.
- id: fig5fg-no-migration
  statement: Over 16 further ROIs around the cell of Figure 5, strong oscillations were found on one side
    only, and the relatively large oscillations of ROIs 12 to 14 on the other side were not antiphasic
    to them.
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses; Figures
    5E to 5G
  quote: strong oscillations were observed on one side only ( Figure 5F ), and the relatively large
    oscillations in ROIs 12-14 in Figure 5G were not antiphasic to those in Figure 5F
  datasets: ['001274']
  criterion: F7, under the readings O8, O11 and O12. Cell C7, the 154-Hz wave (the legend makes 5F and 5G
    "Same as (D)"). Needs the 16 ROIs of Figure 5E with their numbers, whose places are only in that
    figure; blocked as metadata_insufficient when the dataset does not hold them. The split is not in
    the text; ROIs 1 to 8 are read as Figure 5F and 9 to 16 as 5G, as the text puts 10 to 14 in 5G and
    Figure S3 divides its 12 ROIs in this way. Reproduced when the signed sine sensitivity (F9) of ROIs
    12, 13 and 14 has the sign of the median of the 5F ROIs, and the largest sensitivity in size is
    among the 5F ROIs.
- id: fig6b-pulse-sensitivity
  statement: Over nine cells, FluoVolt's sensitivity to 2-us pulses ranged from 15% to 47% per 1 kV/cm and
    averaged 28% (SEM 2.5%) over all ROIs.
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses; Figure
    6B
  quote: The electric field sensitivity of FluoVolt ranged between a 15% and 47% change per 1 kV/cm, with
    an average value of 28% ± 2.5% across all ROIs in all the cells
  datasets: ['001273', '001274']
  expected:
  - quantity: mean pulse sensitivity over the 18 ROIs
    value: 28
    tolerance: 2.5
    unit: percent per kV/cm
  criterion: F7 and F9, under the readings O8 and O9. Cells C1 to C9, ROIs 1 and 2, with the 257 V/cm of
    the Figure 6A legend or the field recorded for the cell. Reproduced when the mean is within the
    paper's SEM and every ROI lies within 13.5% to 51.7% (15% to 47% widened by 10% of each bound).
    Partially reproduced when only the mean is.
- id: fig6c-sine-sensitivity
  statement: Sine-wave-induced TMP oscillations correlated linearly with the electric field (p < 0.01% for
    both ROIs in eight cells), with sensitivities of 1.5% to 28.4% per 1 kV/cm.
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses; Figure
    6C
  quote: The oscillations displayed a robust linear correlation with the electric field ... the p value
    that it occurred by random chance was <0.01% for both ROIs in eight cells. The regression
    coefficient, which was the FluoVolt sensitivity to sine waves, varied from 1.5% to 28.4%
  statistics:
  - about: correlation of the emission oscillation with the electric field, both ROIs in eight cells
    test: linear regression
    p: 0.0001
    p_relation: "<"
  datasets: ['001274']
  criterion: F7 and F9, under the readings O8, O9, O11 and O12. Cells C1 to C9, ROIs 1 and 2, the 2-kHz wave
    modulated at 100 Hz (Figure 6C legend), dF averaged over repeats. Reproduced when both ROIs have
    p < 0.0001 in at least eight of the nine cells and every sensitivity lies within 1.35% to 31.2% per
    kV/cm (1.5% to 28.4% widened by 10% of each bound). Partially reproduced when only the first holds.
- id: fig6d-sine-less-than-pulse
  statement: In every ROI the sensitivity to sine waves was smaller than to the pulse; averaged over all
    ROIs it was 11.8% (SEM 1.7%) per 1 kV/cm, 42% of the pulse value.
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses; Figures
    6C and 6D
  quote: All numbers were invariably smaller than those measured for the same ROIs with the pulse ( Figure
    6D ). The electric field sensitivity averaged across all ROIs in all the cells was 11.8% ± 1.7% per
    1 kV/cm, just 42% of the value for the 2-μs pulses
  datasets: ['001273', '001274']
  depends_on:
  - fig6b-pulse-sensitivity
  - fig6c-sine-sensitivity
  expected:
  - quantity: mean sine wave sensitivity over the 18 ROIs
    value: 11.8
    tolerance: 1.7
    unit: percent per kV/cm
  - quantity: mean sine wave sensitivity over mean pulse sensitivity
    value: 42
    tolerance: 4.2
    unit: percent
  criterion: Sensitivities and readings as in fig6b-pulse-sensitivity and fig6c-sine-sensitivity, with the
    same scaling and ROIs for both. Reproduced when sine is smaller than pulse in all 18 ROIs and both
    values are within tolerance. Partially reproduced when sine is smaller in most ROIs and on average
    but not all of that holds.
- id: threshold-depolarization-estimate
  statement: The 2-kHz AP threshold of 57.7 V/cm times the sine wave sensitivity gives a 0.68% emission
    change, about 6.8 mV by FluoVolt's calibration, so the depolarization at threshold is estimated at
    5 to 15 mV, as with intracellular current injection.
  source: Results, Asymmetric and less-efficient membrane charging by sine waves compared to pulses, last
    paragraph
  quote: This threshold corresponds to a 0.68% ± 0.11% FluoVolt emission change (11.8 × 57.7/1,000) ...
    a 0.68% emission change corresponds to a 6.8-mV depolarization at the AP threshold
  datasets: ['001032', '001033', '001034', '001035', '001273', '001274']
  depends_on:
  - threshold-2khz-unmodulated
  - fig6d-sine-less-than-pulse
  expected:
  - quantity: emission change at the 2-kHz AP threshold
    value: 0.68
    tolerance: 0.11
    unit: percent
  - quantity: depolarization at the 2-kHz AP threshold
    value: 6.8
    tolerance: 1.1
    unit: mV
  criterion: The mean threshold of threshold-2khz-unmodulated (1-AP or 5-AP, as there) times the mean sine
    sensitivity of fig6d-sine-less-than-pulse, over 1,000, and that times 10 mV per 1%. The calibration,
    about 10% per 100 mV, is a constant the paper takes from its reference 47 (Beier et al. 2019).
    Tolerances are the paper's 0.11% and its equivalent in mV. Reproduced when both are within
    tolerance. The range of 5 to 15 mV is the paper's allowance for the calibration and is not tested.
EOF
python tools/claims_check.py claims/semenov-2025.yaml paper/10.1016-j.xcrp.2025.102660.txt
grep -nP '—|–|\brather\b' claims/semenov-2025.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/semenov-2025.yaml'));c=d['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),[ (x['id'],y) for x in c for y in x.get('depends_on',[]) if y not in ids])
for k in('quote','inferred','statistics','criterion','expected','datasets'):print(k,sum(k in x for x in c))
print(sum(len(x.get('statistics',[])) for x in c), sorted({z for x in c for z in x['datasets']}))
import glob
old={x['id'] for f in glob.glob('claims/semenov-2025/*.yaml') for x in yaml.safe_load(open(f))['claims']}
print('new',set(ids)-old);print('dropped',old-set(ids))
print([ (x['id'],k) for x in c for k,v in x.items() if isinstance(v,str) and ': ' in v])
E
rm -rf $TMPDIR/pm $TMPDIR/s; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
p='claims/semenov-2025.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""experiments cannot all be paired, (b) paired, on elongated cells imaged in both directions, with
    the pairs of a cell's poles and time constants pooled if p < 0.001 is out of reach with so few
    cells. Reproduced when, under (a) or (b) of the time constants, both ratios are within tolerance
    and both comparisons reach p < 0.01. Partially reproduced when the parallel mean is larger in both
    comparisons at p < 0.05 but a ratio is outside tolerance or a p above 0.01. Every ratio is given
    per pole.""","""experiments cannot all be paired, with p < 0.01, (b) paired, on elongated cells imaged in both
    directions, with p < 0.001. The unit of the tests is not given; it is read as the experiment, as in
    the legend's n, with its two poles averaged, and each pole alone is shown as a variant. Reproduced
    when, under (a) or (b) of the time constants, both ratios are within tolerance, the orientation
    test reaches its p and parallel against random reaches p < 0.01. Partially reproduced when the
    parallel mean is larger in both comparisons at p < 0.05 but a ratio or a p bound fails.""")
r("""charge amplitude (a) free, best supported (Origin's fit as written), (b) fixed at
#   the charging dFmax, as the Methods use one symbol.""","""charge amplitude (a) free, best supported (the Methods describe two separate fits),
#   (b) fixed at the charging dFmax, as the Methods use one symbol.""")
r("""  quote: The same stimulation in the low-conductance solution elicited""","""  quote: the maximum theoretical temperature rise (assuming no heat dissipation 43 ) was 2.5°C after 250
    ms of near-threshold stimulation at 2 kHz, 63 V/cm, in the NaCl-based solution ... The same
    stimulation in the low-conductance solution elicited""")
open(p,'w').write(s)
E
python $TMPDIR/fix.py && python tools/claims_check.py claims/semenov-2025.yaml paper/10.1016-j.xcrp.2025.102660.txt; grep -n 'Discharge amp\|charge amplitude' -A2 claims/semenov-2025.yaml; grep -nP '—|–|\brather\b' claims/semenov-2025.yaml; rm $TMPDIR/fix.py
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/semenov-2025.yaml` with 43 claims across the paper's datasets. The quote checker reports 0 problems. I haven't committed anything.

## Text read
- **Main text:** the NIH author manuscript (PMC12320893) with its Methods. I did not read the version of record.
- **Supplement:** Figures S1 to S4, which I also viewed as images, and Table S1.
- **Code:** the paper links none, so no method detail is settled by code.
- **Not opened:** the earlier attempts, questions and transcripts. From DANDI I read only titles, descriptions and the related-paper links.

## Claims

| | Count |
|---|---|
| Claims | 43 |
| With a quote | 41 |
| With an `inferred` note | 2 |
| With statistics | 5 (10 tests) |
| With expected values | 18 |
| With a criterion | 43 |

Every id comes from the earlier files. Eight old ids are gone, because their findings are covered by finer-grained or differently named claims.

## Datasets
The paper doesn't say which figure is in which dataset, so I assigned them from titles and descriptions:

| Datasets | Figures |
|---|---|
| `001032` to `001035` | 1, 2, 3A, 3B |
| `001030` | 3C |
| `001271` | S2 |
| `001272` | S1 |
| `001273` | 4 |
| `001274` | 5, 6, S3 |

- **`001048`:** no claim rests on it. It holds HEK cell recordings and is not in the paper's own list.
- **`001031`:** no claim rests on it. It is in the paper's list, but no finding uses its 100-kHz pulses.
- **Pulses for Figures 5 and 6:** claims that need them list both `001273` and `001274`, because `001274`'s description doesn't mention those pulses.

## Details the paper leaves open
The file header lists these with their readings and marks the best supported one for most of them.
- **Soma outline:** whole outline, or eroded by 2 pixels.
- **Baseline before the stimulus:** all frames, or the last 20 ms.
- **AP detection:** a peak above 5%, or a rise of at least 5%. Di-8-ANEPPS has its own levels.
- **Sustained depolarization:** raised above the baseline before the stimulus, or above the level after it.
- **Field strength:** read as the peak. Volts convert at 36 V/cm per V, with 42 as a variant.
- **Neurons in Figure 2D:** all of them, or only those with a bracketed threshold.
- **57.7 V/cm threshold:** for 1 AP or for 5 APs.
- **Beat phase:** the modulated wave starts at its minimum or its maximum.
- **Strobe data:** debris scaling, ROI size, fit weighting and amplitude, LOESS span (0.75, 0.5 or 0.25), and regression per frame or per cycle.
- **Figure 4 tests:** paired or unpaired (the Results and the legend disagree), which time constant doubled, and what was pooled.

Some thresholds have no basis in the paper, such as "more than half of the neurons". The file labels them as standard choices.

## Changes from the earlier files
- **Sustained depolarization and "delayed" APs:** two earlier readings would have rejected the paper's own traces in Figures S1 and S2, so I replaced them.
- **Heating claim:** the paper's temperatures match neither the peak nor the RMS field. Scaling E² by 2/π gives all three within tolerance, but I found that by matching the numbers, so it is reported and not judged.

## Missing from the paper
- **Figures 1 to 6:** there is no main-text PDF, so I could not see them. That leaves out the Figure 2D bars and n, the Figure 3B points, the group means in Figures 4D and 4E, and the ROI positions in Figure 5E.
- **`fig5fg-no-migration`:** this claim needs those ROI positions from the dataset, and is blocked without them.
- **Other gaps:** the paper gives no cell shape rule, no number of tetrodotoxin or vehicle neurons, and no dataset versions.

## End of run

22 turns, 6 minutes, $2.82 at API prices, result: success.
