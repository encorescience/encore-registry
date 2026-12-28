# pressler-2025 · recorder · run 51801077741

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py pressler-2025; ls -la transcripts/pressler-2025 claims/pressler-2025.yaml attempts/pressler-2025*; ls summaries | head; grep -n -B3 -A40 '001789' targets/dandisets.json | head -80
```

**Agent calls Bash**

```bash
cat claims/pressler-2025.yaml; ls entries/pressler-2025; f=$(ls -t summaries/*.md | head -3); tail -n +1 $f
```

```
<persisted-output>
Output too large (41.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cdb7879-e0fe-4833-9d33-1cc55273e297/tool-results/bnh4scovk.txt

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

```
<persisted-output>
Output too large (70.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cdb7879-e0fe-4833-9d33-1cc55273e297/tool-results/bnrl36wde.txt

Preview (first 2KB):
# Claims for Pressler & Strowbridge (2025), "Early and Late Phases of Sensory-Evoked Olfactory
# Bulb Inhibition Are Mediated by Parallel Local Circuits", on dandiset 001789.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1523-jneurosci.1198-25.2025.txt, the version of record (J Neurosci,
# doi:10.1523/jneurosci.1198-25.2025) from the PubMed Central web page, with Introduction,
# Materials and Methods, all figure legends, Results and Discussion. The text cites no supplement.
# No PDF was supplied, so the figures themselves were not seen; values shown only as bars or
# points in a figure are not given here. The 5 ms step result is "data not shown"; several others
# are given in the Results with no panel of their own (GC resting potential, preladenant, PSB-603,
# spontaneous EPSP amplitude, GCL-evoked latency, tufted share of spikes). The dataset's data and files were not looked at, only its title and description, which
# say it is the dataset of this paper and do not list the experiments it holds.
#
# Code. The only code the paper links is the two-photon imaging control software
# (github.com/StrowbridgeLab/Toronado-Laser-Scanning, commit 6f00193). Its file list and part of
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/pressler-2025-01.yaml"
}
```

```
1	schema_version: 3
2	id: pressler-2025-01
3	datasets:
4	- archive: dandi
5	  id: 001789
6	  version: 0.260423.1609
7	  doi: 10.48324/dandi.001789/0.260423.1609
8	  relation: primary
9	paper: doi:10.1523/jneurosci.1198-25.2025
10	date: '2026-12-25'
11	entry: pressler-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1628 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/pressler-2025/author-report.md
```

```
The Pressler 2025 attempt is written, run and handed over. Of 62 claims, 30 were tested: 24 reproduced, 5 partially reproduced and 1 not reproduced. The other 32 are blocked as `data_missing`. The final check gave 0 errors, and nothing is committed or verified.

**Judgement call for the verifier:** the adenosine rate claim (Figure 4B) depends on an event threshold I chose after seeing how the results vary with it. The paper checked every detected event by eye, which I can't repeat. In its place I used 0.25 mV, set on recordings with synapses blocked. At the published 0.1 mV alone the fall is not significant (p = 0.22) and the claim would be not reproduced. At 0.15 mV and above it is significant.

## 1. Outcomes

"Assumed" means the outcome rests on a method choice the paper leaves open.

| Claim | Outcome | Key result (paper) |
|---|---|---|
| fig1a-gc-epsp-latency | reproduced | 3.71 ms (3.49) |
| fig1c-ccpa-peak | partial | 64.3% of control (46.9) |
| fig1e-ccpa-initial-integral | reproduced | T = 4.65 (4.62) |
| fig1f-ccpa-initial-slope | partial, assumed | falls 21 to 36% (about 50) |
| fig1ef-apv-initial-unchanged | reproduced, assumed | fragile; slope p = 0.070 and 0.088 |
| fig1h-ccpa-attenuation-declines | reproduced | p = 0.024 (0.014) |
| fig1i-apv-attenuation-grows | reproduced | p = 0.0145 (0.014) |
| fig2c-ccpa-mc-no-change | reproduced | p = 0.57; cells range from 59 to 534% |
| fig2c-apv-mc-reduces | reproduced, assumed | T = 3.50 (3.53) |
| fig2d-calcium-current-unchanged | reproduced, assumed | smallest p = 0.11 without leak subtraction |
[... 75 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cdb7879-e0fe-4833-9d33-1cc55273e297/tool-results/bnh4scovk.txt",
 "allow_large": true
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
[... 607 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cdb7879-e0fe-4833-9d33-1cc55273e297/tool-results/bnrl36wde.txt",
 "allow_large": true
}
```

```
1	# Claims for Pressler & Strowbridge (2025), "Early and Late Phases of Sensory-Evoked Olfactory
2	# Bulb Inhibition Are Mediated by Parallel Local Circuits", on dandiset 001789.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read. paper/10.1523-jneurosci.1198-25.2025.txt, the version of record (J Neurosci,
7	# doi:10.1523/jneurosci.1198-25.2025) from the PubMed Central web page, with Introduction,
8	# Materials and Methods, all figure legends, Results and Discussion. The text cites no supplement.
9	# No PDF was supplied, so the figures themselves were not seen; values shown only as bars or
10	# points in a figure are not given here. The 5 ms step result is "data not shown"; several others
11	# are given in the Results with no panel of their own (GC resting potential, preladenant, PSB-603,
12	# spontaneous EPSP amplitude, GCL-evoked latency, tufted share of spikes). The dataset's data and files were not looked at, only its title and description, which
13	# say it is the dataset of this paper and do not list the experiments it holds.
14	#
15	# Code. The only code the paper links is the two-photon imaging control software
16	# (github.com/StrowbridgeLab/Toronado-Laser-Scanning, commit 6f00193). Its file list and part of
17	# its ReadMe were read: it operates the microscope and holds no electrophysiology analysis. The
18	# "custom Python programs" that detected EPSPs and computed the measures are not linked. The
19	# papers cited for the detection algorithm (Larimer and Strowbridge 2008, 2010; Hyde and
20	# Strowbridge 2012) were not read.
[... 1146 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/pressler-2025; ls -la; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; head -c 14000 $f; }; done
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cdb7879-e0fe-4833-9d33-1cc55273e297/tool-results/b12o9ubol.txt

Preview (first 2KB):
total 692
drwxr-xr-x   2 runner runner   4096 Dec 25 14:41 .
drwxr-xr-x 517 runner runner  20480 Dec 25 14:41 ..
-rw-r--r--   1 runner runner   7028 Dec 25 14:41 author-report.md
-rw-r--r--   1 runner runner   2696 Dec 25 14:41 author-revise-1-report.md
-rw-r--r--   1 runner runner 108565 Dec 25 14:41 author-revise-1.md
-rw-r--r--   1 runner runner   2408 Dec 25 14:41 author-revise-2-report.md
-rw-r--r--   1 runner runner  63110 Dec 25 14:41 author-revise-2.md
-rw-r--r--   1 runner runner 262918 Dec 25 14:41 author.md
-rw-r--r--   1 runner runner   2814 Dec 25 14:41 claims-check-report.md
-rw-r--r--   1 runner runner  20567 Dec 25 14:41 claims-check.md
-rw-r--r--   1 runner runner   3075 Dec 25 14:41 claims-report.md
-rw-r--r--   1 runner runner  79265 Dec 25 14:41 claims.md
-rw-r--r--   1 runner runner  12441 Dec 25 14:41 verifier-1-report.md
-rw-r--r--   1 runner runner  39870 Dec 25 14:41 verifier-1.md
-rw-r--r--   1 runner runner   8565 Dec 25 14:41 verifier-2-report.md
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0cdb7879-e0fe-4833-9d33-1cc55273e297/tool-results/b12o9ubol.txt"
}
```

```
1	total 692
2	drwxr-xr-x   2 runner runner   4096 Dec 25 14:41 .
3	drwxr-xr-x 517 runner runner  20480 Dec 25 14:41 ..
4	-rw-r--r--   1 runner runner   7028 Dec 25 14:41 author-report.md
5	-rw-r--r--   1 runner runner   2696 Dec 25 14:41 author-revise-1-report.md
6	-rw-r--r--   1 runner runner 108565 Dec 25 14:41 author-revise-1.md
7	-rw-r--r--   1 runner runner   2408 Dec 25 14:41 author-revise-2-report.md
8	-rw-r--r--   1 runner runner  63110 Dec 25 14:41 author-revise-2.md
9	-rw-r--r--   1 runner runner 262918 Dec 25 14:41 author.md
10	-rw-r--r--   1 runner runner   2814 Dec 25 14:41 claims-check-report.md
11	-rw-r--r--   1 runner runner  20567 Dec 25 14:41 claims-check.md
12	-rw-r--r--   1 runner runner   3075 Dec 25 14:41 claims-report.md
13	-rw-r--r--   1 runner runner  79265 Dec 25 14:41 claims.md
14	-rw-r--r--   1 runner runner  12441 Dec 25 14:41 verifier-1-report.md
15	-rw-r--r--   1 runner runner  39870 Dec 25 14:41 verifier-1.md
16	-rw-r--r--   1 runner runner   8565 Dec 25 14:41 verifier-2-report.md
17	-rw-r--r--   1 runner runner  37461 Dec 25 14:41 verifier-2.md
18	=== author-revise-1-report.md
19	The round 1 revision of `pressler-2025-01` is finished, and one outcome changed: Figure 4F went from reproduced to **partially reproduced**. Of 62 claims, 23 are now reproduced, 6 partially reproduced, 1 not reproduced and 32 blocked. The entry re-ran cleanly in 85 s and the final check gave 0 errors. Nothing is committed.
20	
[... 341 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git status --short; ls docs/pilot-notes/pressler* summaries/pressler* questions/pressler* 2>&1; wc -w $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5)
```

```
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
ls: cannot access 'docs/pilot-notes/pressler*': No such file or directory
ls: cannot access 'summaries/pressler*': No such file or directory
ls: cannot access 'questions/pressler*': No such file or directory
 1134 docs/pilot-notes/adams-2017-01.md
 1230 docs/pilot-notes/aimon-2019-01.md
 1255 docs/pilot-notes/alasfour-2024-01.md
 1196 docs/pilot-notes/allen-2026-01.md
 1459 docs/pilot-notes/alonso-2020-01.md
 6274 total
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/pressler-2025-01.md <<'EOF'
# pressler-2025, Pressler et al. 2025

Twenty-three claims reproduced on the dataset, six partially, one not
reproduced and 32 blocked, all 32 for missing data. Fifteen outcomes rest on an
assumption, among them the event threshold of Figure 4, the sweeps averaged for
Figures 1 and 9, and the time at which the potential is read in Figure 7C. The
first verification round agreed with all 62 outcomes, but noted that the event
threshold had been set without measuring granule cell noise; in reply the
author measured it, which moved the threshold from 0.25 to 0.30 mV and
`fig4f-ccpa-prefers-landd` from reproduced to partially reproduced. The second
round agreed with all 62, with a reservation on that claim, and nothing was
proposed after it, so there was no third round. It pins version
0.260423.1609, the only published version. The paper, Pressler and Strowbridge,
"Early and Late Phases of Sensory-Evoked Olfactory Bulb Inhibition Are Mediated
by Parallel Local Circuits: Attenuation of Fast Tufted Cell Axo-dendritic Inputs
to Granule Cells by Adenosine A1 Receptors" (J Neurosci,
doi:10.1523/jneurosci.1198-25.2025), records from granule, mitral and tufted
cells in rat olfactory bulb slices and reports that adenosine A1 receptors
weaken the early phase of granule cell excitation, that they act on fast,
large, nondendrodendritic (LANDD) EPSPs more than on dendrodendritic ones, that
tufted but not mitral cells form axon collaterals in the granule cell layer, and
that the A1 agonist CCPA reduces the early inhibition of mitral cells more than
the late. The claims were written from the version of record without its
figures; the text cites no supplement, and the only code it links runs the
microscope. The granule cell EPSPs, dendrodendritic self-inhibition,
spontaneous EPSPs, focal stimulation and resting potentials could be tested; the
axon reconstructions, the spikes evoked by sensory neuron stimulation, all of
the mitral cell inhibition of Figure 8 and the A2a and A2b antagonists could
not. CCPA lowers the initial EPSP integral by 52.8% (T = 4.65 against the
paper's 4.62), and by less at 50 to 70 ms than at 4 to 24 ms, while APV does the
opposite; the peak falls to 64.3% of control against 46.9 +/- 6.3%, and the slope
by 21.4 to 36.3% against about half, so both are partial. With sensory neuron
stimulation the integral falls to 24.8% of control against 26%. CCPA leaves
dendrodendritic inhibition of mitral and middle tufted cells unchanged and APV
added to it reduces it, but the mitral cells range from 59 to 534% of control in
CCPA, so a moderate change could be missed. The paper checked every detected
spontaneous EPSP by eye, which cannot be repeated, and the author chose the
stand-in threshold after seeing how Figure 4 depends on it. At 0.30 mV adenosine
lowers the rate from 18.5 to 8.6 events/s (p = 0.0005) and CCPA lowers it to
46.2% of control, but at the published 0.1 mV the first fall is not significant
(p = 0.22) and the second would be partial. LANDD EPSPs fall more than
dendrodendritic ones in adenosine (p = 0.036); in CCPA they do so in four of
four cells with p = 0.053, and at 0.25 mV, the threshold the Figure 4d cells
alone would give, p = 0.034. `fig4-adenosine-amplitude-ns` is not reproduced: the
amplitude falls by about as much as the paper reports, but significantly at
every threshold. `fig3c-truncated-gc-slopes`, `fig3e-landd-slope-larger` (3472
against 2236 +/- 417 mV/s, on six of 13 experiments) and
`fig5e-glomerular-probability` (77.9 to 41.4% against 73 to 25%) are partial.
Several reproduced outcomes are fragile: `fig1ef-apv-initial-unchanged` would not
be reproduced with the last half of the sweeps, and the larger
hyperpolarization of external tufted cells in CCPA has p = 0.046 and 0.047 and
is lost against mitral cells when the lowest 1 s is compared in both conditions
(p = 0.051). Round 1 also found a wrong leak scale in Figure 2D and an error in
one slope measure, both fixed without a change of outcome. Round 2 found
sentences the outputs did not support, among them a p-value given for the wrong
sweeps, which were corrected, and split the finding on duplicate sweeps. The
notebook ran in about 85 s. During the author's work slopes were doubled in one
5 kHz cell and one onset variant crashed, both fixed, and the PubMed Central
pages of the detector paper asked for a CAPTCHA, so its Methods were read
through NCBI's open-access service.

One granule cell of 06Jun16 is deposited as two: eleven identical sweeps are in
a file of Figure 3A and in one of Figure 3B, and nothing in the files says they
are the same cell (critical, a rating the verifier gave when this was part of
another finding, so its present wording is unreviewed). Five other granule cells
of Figure 3B share date and session letter with a pair of Figure 3A but no sweep.
In all 43 files of Figures 7F, 7G, 7I and 7J, 8F to 8H and 9F, the series stored
as the recorded response holds the command potential, so the spikes and IPSCs of
these figures are not in the dataset, which blocks 12 claims (major). Several
experiments have no files (major): the glutamate receptor block of Figure 1A,
adenosine and DPCPX of Figure 1B, the 5 ms step, the focal cells of Figure 3D and
3E beyond six, DPCPX, preladenant and PSB-603 with adenosine, granule cell layer
stimulation, the reconstructions of Figure 6, granule cells in CCPA, the current
steps of Figure 7D, and the gabazine and glutamate block of Figure 8. The five
cells of Figure 2E, middle tufted cells in the paper, are labelled MC, and the
files cannot say whether the label or the figure is wrong (major). The 29 control
EPSPs of the Figure 5E files have slopes of 59 to 748 mV/s, where the paper
selected cells with EPSPs steeper than 750 mV/s, so none is a LANDD EPSP by its
definition (major). 188 of 1420 stored sweeps are copies of another sweep in the
same file, stored once per figure panel (major). The files do not give the time,
site or strength of the extracellular stimuli, or say that some Figure 5E sweeps
have a second stimulus 400 ms after the first; every session starts at 12:00:00,
every sex is U and every age P14D/P21D, and six sweeps lack their stimulus
series; and two cells are stored at 5 kHz where the paper states 10 kHz (all
minor). In the paper, the legends of Figures 7C and 7G print paired t tests
between different cell types, the window of Figure 8H is 4 to 24 ms in the legend
and 24 to 200 ms in the Results, and the p of 0.015 for Figure 1B is one-sided.
Five questions are put to the paper's authors: the detector's threshold and what
the visual inspection rejected; which sweeps were averaged in Figures 1 and 9,
with the slope and peak measures; which groups and window the tests of Figure 2
use and whether leak was subtracted; when in CCPA the potential of Figure 7C was
read; and how a trial counted as an EPSP, with the cells and pulses that enter
Figure 3C.

The author's points on the protocol: it does not say what to do when a method
step was manual, such as checking events by eye, and a stand-in was used and
marked as assumed; it does not cover an assumption fixed after its effect was
seen, which was disclosed; its rule that the outcome is the one all readings give
conflicts with criteria that accept a match under one reading, and the criterion
was followed; the claims file defines the sweep readings but some criteria do not
name them, and all sweeps were assumed with the last half shown; no blocking
reason fits files that exist but hold the wrong signal, and `data_missing` was
used with a `format_error` finding; severity is unclear when the files and the
paper disagree and neither can be shown wrong, and `major` was used; it does not
say how to rate copies stored on purpose, once per figure panel; it does not say
what to do when the deposited cells fail the claim's own selection rule, as in
Figure 5E, and they were tested as filed; and it is unclear whether a paper read
only for its method belongs under `inputs`, where Larimer and Strowbridge 2008
was listed.
EOF
cat > summaries/pressler-2025-01.md <<'EOF'
The paper's findings on granule cell excitation largely held up in this data, but its findings on mitral cell inhibition and tufted cell axons could not be tested. Activating adenosine A1 receptors weakened evoked granule cell EPSPs, more in their early phase than later, and left dendrodendritic inhibition unchanged. Adenosine reduced fast, nondendrodendritic EPSPs more than dendrodendritic ones; the same preference with the agonist CCPA narrowly missed significance (p = 0.053), and depends on a detection threshold standing in for the authors' visual check. The separate early and late phases of mitral cell inhibition are untestable because the files hold the command voltage in place of the recorded currents. The axon reconstructions behind the tufted cell pathway are not in the dataset.
EOF
wc -w docs/pilot-notes/pressler-2025-01.md summaries/pressler-2025-01.md; grep -nP '—|–|\brather\b|\*\*' docs/pilot-notes/pressler-2025-01.md summaries/pressler-2025-01.md; awk 'length>82' docs/pilot-notes/pressler-2025-01.md; git status --short docs summaries; cat docs/pilot-notes/pressler-2025-01.md
```

```
1401 docs/pilot-notes/pressler-2025-01.md
 122 summaries/pressler-2025-01.md
1523 total
?? docs/pilot-notes/pressler-2025-01.md
?? summaries/pressler-2025-01.md
# pressler-2025, Pressler et al. 2025

Twenty-three claims reproduced on the dataset, six partially, one not
reproduced and 32 blocked, all 32 for missing data. Fifteen outcomes rest on an
assumption, among them the event threshold of Figure 4, the sweeps averaged for
Figures 1 and 9, and the time at which the potential is read in Figure 7C. The
first verification round agreed with all 62 outcomes, but noted that the event
threshold had been set without measuring granule cell noise; in reply the
author measured it, which moved the threshold from 0.25 to 0.30 mV and
`fig4f-ccpa-prefers-landd` from reproduced to partially reproduced. The second
round agreed with all 62, with a reservation on that claim, and nothing was
proposed after it, so there was no third round. It pins version
0.260423.1609, the only published version. The paper, Pressler and Strowbridge,
"Early and Late Phases of Sensory-Evoked Olfactory Bulb Inhibition Are Mediated
by Parallel Local Circuits: Attenuation of Fast Tufted Cell Axo-dendritic Inputs
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/pressler-2025-01.md <<'EOF'
The paper's findings on granule cell excitation largely held up in this data, but those on evoked mitral cell inhibition and tufted cell axons could not be tested. Activating adenosine A1 receptors weakened evoked granule cell EPSPs, more in their early phase than later, and left dendrodendritic inhibition unchanged. Adenosine reduced fast, nondendrodendritic EPSPs more than dendrodendritic ones; with the agonist CCPA this preference narrowly missed significance (p = 0.053), at a detection threshold standing in for the authors' visual check. The early and late phases of mitral cell inhibition are untestable because the files hold the command voltage in place of the recorded currents. The axon reconstructions are not in the dataset.
EOF
wc -w summaries/pressler-2025-01.md; git status --short docs summaries
```

```
113 summaries/pressler-2025-01.md
?? docs/pilot-notes/pressler-2025-01.md
?? summaries/pressler-2025-01.md
```

**Agent**

# pressler-2025, Pressler et al. 2025

Twenty-three claims reproduced on the dataset, six partially, one not reproduced and 32 blocked, all 32 for missing data. Fifteen outcomes rest on an assumption, among them the event threshold of Figure 4, the sweeps averaged for Figures 1 and 9, and the time at which the potential is read in Figure 7C. The first verification round agreed with all 62 outcomes, but noted that the event threshold had been set without measuring granule cell noise; in reply the author measured it, which moved the threshold from 0.25 to 0.30 mV and `fig4f-ccpa-prefers-landd` from reproduced to partially reproduced. The second round agreed with all 62, with a reservation on that claim, and nothing was proposed after it, so there was no third round. It pins version 0.260423.1609, the only published version. The paper, Pressler and Strowbridge, "Early and Late Phases of Sensory-Evoked Olfactory Bulb Inhibition Are Mediated by Parallel Local Circuits: Attenuation of Fast Tufted Cell Axo-dendritic Inputs to Granule Cells by Adenosine A1 Receptors" (J Neurosci, doi:10.1523/jneurosci.1198-25.2025), records from granule, mitral and tufted cells in rat olfactory bulb slices and reports that adenosine A1 receptors weaken the early phase of granule cell excitation, that they act on fast, large, nondendrodendritic (LANDD) EPSPs more than on dendrodendritic ones, that tufted but not mitral cells form axon collaterals in the granule cell layer, and that the A1 agonist CCPA reduces the early inhibition of mitral cells more than the late. The claims were written from the version of record without its figures; the text cites no supplement, and the only code it links runs the microscope. The granule cell EPSPs, dendrodendritic self-inhibition, spontaneous EPSPs, focal stimulation and resting potentials could be tested; the axon reconstructions, the spikes evoked by sensory neuron stimulation, all of the mitral cell inhibition of Figure 8 and the A2a and A2b antagonists could not. CCPA lowers the initial EPSP integral by 52.8% (T = 4.65 against the paper's 4.62), and by less at 50 to 70 ms than at 4 to 24 ms, while APV does the opposite; the peak falls to 64.3% of control against 46.9 +/- 6.3%, and the slope by 21.4 to 36.3% against about half, so both are partial. With sensory neuron stimulation the integral falls to 24.8% of control against 26%. CCPA leaves dendrodendritic inhibition of mitral and middle tufted cells unchanged and APV added to it reduces it, but the mitral cells range from 59 to 534% of control in CCPA, so a moderate change could be missed. The paper checked every detected spontaneous EPSP by eye, which cannot be repeated, and the author chose the stand-in threshold after seeing how Figure 4 depends on it. At 0.30 mV adenosine lowers the rate from 18.5 to 8.6 events/s (p = 0.0005) and CCPA lowers it to 46.2% of control, but at the published 0.1 mV the first fall is not significant (p = 0.22) and the second would be partial. LANDD EPSPs fall more than dendrodendritic ones in adenosine (p = 0.036); in CCPA they do so in four of four cells with p = 0.053, and at 0.25 mV, the threshold the Figure 4d cells alone would give, p = 0.034. `fig4-adenosine-amplitude-ns` is not reproduced: the amplitude falls by about as much as the paper reports, but significantly at every threshold. `fig3c-truncated-gc-slopes`, `fig3e-landd-slope-larger` (3472 against 2236 +/- 417 mV/s, on six of 13 experiments) and `fig5e-glomerular-probability` (77.9 to 41.4% against 73 to 25%) are partial. Several reproduced outcomes are fragile: `fig1ef-apv-initial-unchanged` would not be reproduced with the last half of the sweeps, and the larger hyperpolarization of external tufted cells in CCPA has p = 0.046 and 0.047 and is lost against mitral cells when the lowest 1 s is compared in both conditions (p = 0.051). Round 1 also found a wrong leak scale in Figure 2D and an error in one slope measure, both fixed without a change of outcome. Round 2 found sentences the outputs did not support, among them a p-value given for the wrong sweeps, which were corrected, and split the finding on duplicate sweeps. The notebook ran in about 85 s. During the author's work slopes were doubled in one 5 kHz cell and one onset variant crashed, both fixed, and the PubMed Central pages of the detector paper asked for a CAPTCHA, so its Methods were read through NCBI's open-access service.

One granule cell of 06Jun16 is deposited as two: eleven identical sweeps are in a file of Figure 3A and in one of Figure 3B, and nothing in the files says they are the same cell (critical, a rating the verifier gave when this was part of another finding, so its present wording is unreviewed). Five other granule cells of Figure 3B share date and session letter with a pair of Figure 3A but no sweep. In all 43 files of Figures 7F, 7G, 7I and 7J, 8F to 8H and 9F, the series stored as the recorded response holds the command potential, so the spikes and IPSCs of these figures are not in the dataset, which blocks 12 claims (major). Several experiments have no files (major): the glutamate receptor block of Figure 1A, adenosine and DPCPX of Figure 1B, the 5 ms step, the focal cells of Figure 3D and 3E beyond six, DPCPX, preladenant and PSB-603 with adenosine, granule cell layer stimulation, the reconstructions of Figure 6, granule cells in CCPA, the current steps of Figure 7D, and the gabazine and glutamate block of Figure 8. The five cells of Figure 2E, middle tufted cells in the paper, are labelled MC, and the files cannot say whether the label or the figure is wrong (major). The 29 control EPSPs of the Figure 5E files have slopes of 59 to 748 mV/s, where the paper selected cells with EPSPs steeper than 750 mV/s, so none is a LANDD EPSP by its definition (major). 188 of 1420 stored sweeps are copies of another sweep in the same file, stored once per figure panel (major). The files do not give the time, site or strength of the extracellular stimuli, or say that some Figure 5E sweeps have a second stimulus 400 ms after the first; every session starts at 12:00:00, every sex is U and every age P14D/P21D, and six sweeps lack their stimulus series; and two cells are stored at 5 kHz where the paper states 10 kHz (all minor). In the paper, the legends of Figures 7C and 7G print paired t tests between different cell types, the window of Figure 8H is 4 to 24 ms in the legend and 24 to 200 ms in the Results, and the p of 0.015 for Figure 1B is one-sided. Five questions are put to the paper's authors: the detector's threshold and what the visual inspection rejected; which sweeps were averaged in Figures 1 and 9, with the slope and peak measures; which groups and window the tests of Figure 2 use and whether leak was subtracted; when in CCPA the potential of Figure 7C was read; and how a trial counted as an EPSP, with the cells and pulses that enter Figure 3C.

The author's points on the protocol: it does not say what to do when a method step was manual, such as checking events by eye, and a stand-in was used and marked as assumed; it does not cover an assumption fixed after its effect was seen, which was disclosed; its rule that the outcome is the one all readings give conflicts with criteria that accept a match under one reading, and the criterion was followed; the claims file defines the sweep readings but some criteria do not name them, and all sweeps were assumed with the last half shown; no blocking reason fits files that exist but hold the wrong signal, and `data_missing` was used with a `format_error` finding; severity is unclear when the files and the paper disagree and neither can be shown wrong, and `major` was used; it does not say how to rate copies stored on purpose, once per figure panel; it does not say what to do when the deposited cells fail the claim's own selection rule, as in Figure 5E, and they were tested as filed; and it is unclear whether a paper read only for its method belongs under `inputs`, where Larimer and Strowbridge 2008 was listed.

---

The paper's findings on granule cell excitation largely held up in this data, but those on evoked mitral cell inhibition and tufted cell axons could not be tested. Activating adenosine A1 receptors weakened evoked granule cell EPSPs, more in their early phase than later, and left dendrodendritic inhibition unchanged. Adenosine reduced fast, nondendrodendritic EPSPs more than dendrodendritic ones; with the agonist CCPA this preference narrowly missed significance (p = 0.053), at a detection threshold standing in for the authors' visual check. The early and late phases of mitral cell inhibition are untestable because the files hold the command voltage in place of the recorded currents. The axon reconstructions are not in the dataset.

## End of run

12 turns, 1 minutes, $1.31 at API prices, result: success.
