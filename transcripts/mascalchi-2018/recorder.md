# mascalchi-2018 · recorder · run 53126317381

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; python tools/readme_row.py mascalchi-2018; ls -la transcripts/mascalchi-2018 summaries | head -60; ls attempts/mascalchi*; git status --short
```

**Agent calls Bash**

```bash
cat attempts/mascalchi-2018-02.yaml; grep -n -B3 -A25 'ds001378' targets/dandisets.json
```

```
<persisted-output>
Output too large (42.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/00539351-b1a4-496e-983e-2422ae260481/tool-results/b395kcan0.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/00539351-b1a4-496e-983e-2422ae260481/tool-results/bxummyaig.txt

Preview (first 2KB):
schema_version: 3
id: mascalchi-2018-02
datasets:
- archive: openneuro
  id: ds001378
  version: '00003'
  doi: 10.18112/openneuro.ds001378.v00003
  relation: primary
paper: doi:10.1371/journal.pone.0200258
date: 2027-01-01
entry: mascalchi-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/mascalchi-2018.yaml; cat transcripts/mascalchi-2018/author-report.md
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/00539351-b1a4-496e-983e-2422ae260481/tool-results/br647vm6s.txt

Preview (first 2KB):
# Claims for Mascalchi et al. (2018), "Histogram analysis of DTI-derived indices reveals
# pontocerebellar degeneration and its progression in SCA2", PLOS ONE, doi:10.1371/journal.pone.0200258.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC6042729, JATS flattened to text), with
# the Methods, Table 1 and the legends, and the supplement S1 Appendix (gray and white matter
# segmentation). No PDF was supplied, so Figures 1, 2 and 3 were read as images on the publisher's
# site. S1 Fig (an example segmentation in one patient) was not supplied and not seen; no claim
# rests on it. The dataset was not looked at beyond its title and description on OpenNeuro
# ("SCA2 Diffusion Tensor Imaging", which repeats the subjects and the MRI protocol).
#
# Code: the paper links no code. It names FreeSurfer 5.3, FSL 5.0.8, CAMINO, DTI-TK 2.3.1 and
# "in-house Bash shell scripts", which are not shared. Nothing below is settled by code.
#
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/00539351-b1a4-496e-983e-2422ae260481/tool-results/b395kcan0.txt"
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 603 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/00539351-b1a4-496e-983e-2422ae260481/tool-results/bxummyaig.txt"
}
```

```
1	schema_version: 3
2	id: mascalchi-2018-02
3	datasets:
4	- archive: openneuro
5	  id: ds001378
6	  version: '00003'
7	  doi: 10.18112/openneuro.ds001378.v00003
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0200258
10	date: 2027-01-01
11	entry: mascalchi-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 512 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/00539351-b1a4-496e-983e-2422ae260481/tool-results/br647vm6s.txt"
}
```

```
1	# Claims for Mascalchi et al. (2018), "Histogram analysis of DTI-derived indices reveals
2	# pontocerebellar degeneration and its progression in SCA2", PLOS ONE, doi:10.1371/journal.pone.0200258.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC6042729, JATS flattened to text), with
8	# the Methods, Table 1 and the legends, and the supplement S1 Appendix (gray and white matter
9	# segmentation). No PDF was supplied, so Figures 1, 2 and 3 were read as images on the publisher's
10	# site. S1 Fig (an example segmentation in one patient) was not supplied and not seen; no claim
11	# rests on it. The dataset was not looked at beyond its title and description on OpenNeuro
12	# ("SCA2 Diffusion Tensor Imaging", which repeats the subjects and the MRI protocol).
13	#
14	# Code: the paper links no code. It names FreeSurfer 5.3, FSL 5.0.8, CAMINO, DTI-TK 2.3.1 and
15	# "in-house Bash shell scripts", which are not shared. Nothing below is settled by code.
16	#
17	# Data the paper used
18	# - 9 patients with genetically determined SCA2 (3 women, 6 men; 48.7 +/- 12.9 years) and 16 healthy
19	#   controls (7 women, 9 men; 50.3 +/- 18.8 years).
20	# - Each examined twice on one 1.5 T Philips Intera, patients 3.6 +/- 0.7 years apart (range 2.2 to
[... 507 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR transcripts/mascalchi-2018; grep -n -i 'ds001378\|mascalchi' -r targets docs/pilot-notes summaries questions 2>/dev/null | cut -c1-400 | head; git log --oneline -8 -- transcripts/mascalchi-2018 attempts/mascalchi-2018-02.yaml; grep -l "again\|repeat attempt" docs/pilot-notes/*-02.md | head -20
```

```
transcripts/mascalchi-2018:
total 748
drwxr-xr-x   2 runner runner   4096 Jan  1 10:34 .
drwxr-xr-x 752 runner runner  28672 Jan  1 10:34 ..
-rw-r--r--   1 runner runner   5238 Jan  1 10:34 author-report.md
-rw-r--r--   1 runner runner   3247 Jan  1 10:34 author-revise-1-report.md
-rw-r--r--   1 runner runner 129412 Jan  1 10:34 author-revise-1.md
-rw-r--r--   1 runner runner   2938 Jan  1 10:34 author-revise-2-report.md
-rw-r--r--   1 runner runner  21911 Jan  1 10:34 author-revise-2.md
-rw-r--r--   1 runner runner 268624 Jan  1 10:34 author.md
-rw-r--r--   1 runner runner   2708 Jan  1 10:34 claims-check-report.md
-rw-r--r--   1 runner runner  28384 Jan  1 10:34 claims-check.md
-rw-r--r--   1 runner runner   2963 Jan  1 10:34 claims-report.md
-rw-r--r--   1 runner runner  41775 Jan  1 10:34 claims.md
-rw-r--r--   1 runner runner   4203 Jan  1 10:34 reconcile-report.md
-rw-r--r--   1 runner runner 102775 Jan  1 10:34 reconcile.md
-rw-r--r--   1 runner runner   9428 Jan  1 10:34 verifier-1-report.md
-rw-r--r--   1 runner runner  27733 Jan  1 10:34 verifier-1.md
-rw-r--r--   1 runner runner   8813 Jan  1 10:34 verifier-2-report.md
-rw-r--r--   1 runner runner  33435 Jan  1 10:34 verifier-2.md
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/mascalchi-2018; for f in *-report.md; do [ $f = author-report.md ] || { echo "=== $f"; cat $f; }; done | head -c 28000
```

```
=== author-revise-1-report.md
The round 1 revision for `mascalchi-2018-01` is done, and no outcomes changed. The verifier agreed with all 16, and they stand at 10 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. The clean run passed in 36 minutes, `entry.py check` gives 0 errors, and every conclusion matches the new outputs. Nothing is committed.

## Problem I found while re-running
The numbers depended on the processor. OpenBLAS (the linear algebra library) picks different code for each CPU, which slightly shifts the brain mask and the registrations. I fixed that choice, so some numbers differ slightly from those the verifier saw.

The notebook now processes the patients a second time with another OpenBLAS setting to show the spread. Two results sit close enough to a limit to cross it:
- **MD rate under M5 (c):** 0.0241 in the main run and 0.0238 in the second, against a limit of 0.0240. The second value would make it reproduced.
- **SRM under M5 (a):** 1.34 in the main run and 1.29 in the second, which is inside the tolerance.

## What changed for the verifier's points
- **Choice of M5 (c):** it is now stated before the tests as a post-hoc departure from the claims file's main reading, and applied to every claim. A table gives every outcome under both readings; only the peak locations and the SRM differ. `sub-SCA203` is the patient whose peak falls at 0.
- **Masks:** raw and corrected p-values are added for three cuts for CSF. The MD rate claim would be partially reproduced, reproduced or not reproduced depending on the cut, so it is now called not robust. The extra AD and RD rates are described as not being evidence against the paper.
- **Excluded subjects:** with all four incompletely scanned subjects left out, the AD rate is not significant in any correction family. RD stays significant only in family (b) of the main reading.
- **SRM:** it is now called weak evidence, with resampling and leave-one-out ranges under both readings.
- **Differenc
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
cat summaries/README.md summaries/a*-02.md summaries/barzo-2025-02.md; head -n 12 docs/pilot-notes/{amjad-2025,arbabi-2023,asari-2009,azcorra-2023,bakker-2025,barzo-2025}-02.md; cat docs/pilot-notes/bakker-2025-02.md
```

```
Exit code 1
cat: summaries/README.md: No such file or directory
cat: 'summaries/a*-02.md': No such file or directory
cat: summaries/barzo-2025-02.md: No such file or directory
head: cannot open 'docs/pilot-notes/amjad-2025-02.md' for reading: No such file or directory
head: cannot open 'docs/pilot-notes/arbabi-2023-02.md' for reading: No such file or directory
head: cannot open 'docs/pilot-notes/asari-2009-02.md' for reading: No such file or directory
head: cannot open 'docs/pilot-notes/azcorra-2023-02.md' for reading: No such file or directory
head: cannot open 'docs/pilot-notes/bakker-2025-02.md' for reading: No such file or directory
head: cannot open 'docs/pilot-notes/barzo-2025-02.md' for reading: No such file or directory
cat: docs/pilot-notes/bakker-2025-02.md: No such file or directory
```

**Agent calls Bash**

```bash
cd  cat summaries/README.md summaries/{amjad-2025,arbabi-2023,asari-2009,azcorra-2023,bakker-2025,barzo-2025}-02.md; for f in amjad-2025 arbabi-2023 asari-2009 azcorra-2023 barzo-2025; do echo "== $f"; head -n 14 docs/pilot-notes/$f-02.md; done; grep -il "unverified\|no verif\|not been verified\|No verifier" docs/pilot-notes/*.md; grep -c . targets/dandisets.json; grep -n -i '1378\|mascalchi' targets/dandisets.json; sed -n 30870,30910p targets/openneuro.json; grep -n -i catalystneuro targets/openneuro.json | head -3
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's electrical findings held in this data, its dopamine findings only weakly or not at all, and its implant yield and longevity numbers could not be tested. LFP beta power was more suppressed after large-reward and contralateral cues, though reward and cue side change together across blocks, and a well-isolated sorted unit was found in monkey P. Dopamine was higher after large-reward cues, but weakly (p = 0.023), and the raw voltammetric current showed no dopamine redox signature. The yields and recording for over a year could not be tested without implant dates or sensor lists. The second dopamine channel is missing, and monkey P's event codes have no names, so its reward-related spiking could not be tested.
The paper's main findings on microglial contamination in Patch-seq neurons held up in this data, but its gene-expression analyses could not be tested. Human neurons were more contaminated than mouse neurons, contamination varied with donor, recording time and cell type, and more contaminated cells had lower input resistance and more depolarized action potential threshold and trough in both species. The marker, clustering and contamination-signature analyses need R packages that the agent's Python environment could not install. Under the t-type filter the Methods describe, which the paper's code does not apply, donor explained 18.0% of human variance against the paper's 20.3%. The human recordings are in DANDI:000023, not in DANDI:000209 as the paper states.
The paper's central finding held in this data: A1 responses depend on the preceding sound for seconds, the context-dependent power decaying with a time constant of about 1 s as reported, while in the thalamus (MGB) the effect fades fast. Fewer probes showed significant context dependence tha
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat docs/pilot-notes/bakker-2025-02.md; tail -n +40 transcripts/mascalchi-2018/verifier-2-report.md; grep -n "outcome:\|claim:" attempts/mascalchi-2018-01.yaml | head -40; grep -n -A12 "^verifications" attempts/mascalchi-2018-0*.yaml
```

```
# bakker-2025, Bakker et al. 2025, second attempt

Six claims reproduced and 21 blocked, 15 for missing data, the three Figure
6A network claims as `metadata_insufficient` and the three Figure 8 event
claims as `methods_underspecified`, though their analysis ran. All six
reproduced outcomes rest on an assumption: the dandiset holds raw frames, so
the whole preprocessing was rebuilt from the Methods, with the red camera
moved onto camera 1 by a translation, an assumed form of the hemodynamic
correction, 4th-order Butterworth filters applied forwards and backwards,
Prahl's extinction coefficients with assumed pathlengths of 0.04 and 0.4 cm,
a brain mask drawn here and every second pixel. The first verification round
agreed with all 27 outcomes but held that the three Figure 8 claims, then not
reproduced, might be judging the rebuilt pipeline more than the data, and that
`methods_underspecified` would be a defensible alternative; the author took
it. The second round agreed with all 27, and nothing was proposed after it, so
there was no third round. The attempt was made blind to the first
(bakker-2025-01), an author run marked as failed whose record has no
verification rounds; the reconciliation found all seven of its findings still
present and judged with high confidence for two claims and medium for the
third that the three Figure 8 outcomes changed by label, as both attempts
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/mascalchi-2018-02.md <<'E'
# mascalchi-2018, Mascalchi et al. 2018, second attempt

Ten claims reproduced on the dataset, two partially, two not reproduced and two
blocked, both for missing data. One outcome, `baseline-cerebrum-no-difference`,
rests on an assumption: that voxels without a diffusion value are counted, as 0.
No verifier has reviewed this attempt, so its outcomes are unverified and there
is no agreement to report. The transcripts of the first attempt were still at
the top of `transcripts/mascalchi-2018/`, so the second revision was given that
attempt's round 2 report; it noticed, changed nothing and recorded no round, and
the verifier reports in that folder are about mascalchi-2018-01. The author run
saw nothing of the first attempt, but that revision read its outcomes and
numbers, so the reconciliation records the attempt as not blind. It pins version
00003. The paper, "Histogram analysis of DTI-derived indices reveals
pontocerebellar degeneration and its progression in SCA2" (PLOS ONE,
doi:10.1371/journal.pone.0200258), examines 9 patients with SCA2 and 16 controls
twice with diffusion MRI, and reports that histogram metrics of MD, AD, RD, FA
and MO differ at baseline only in the brainstem-cerebellum and that there the MD
median rises faster in patients. The claims were written from the full text, S1
Appendix and the figures; the paper links no code. All claims on the images
could be tested, but with unedited SynthSeg 1.0 labels in place of FreeSurfer
5.3 with manual editing and with re-implementations of the FSL and CAMINO steps;
the correlation with clinical data and the comparison of response means with
the clinical scales could not. FA is lower in SCA2 (median 0.142 against 0.198,
corrected p 2.9e-05), and the MO median and the peak locations of MD, AD, RD and
FA also reproduce. The MD, AD and RD medians are all higher in SCA2, but only
two of six values are within tolerance (MD 1.246 in patients against 1.11 in the
paper), and the peak heights of MD, AD, RD and MO are all lower with three of
eight within tolerance, so both claims are partial. At follow-up all 14 metrics
differ in the paper's direction. In the cerebrum the smallest corrected p is
0.056, and 0.045 with only tensor voxels counted; in the reconciliation's run
both were 0.086, a shift whose cause was not tested and which the record's notes
do not yet reflect. The MD median rises by 0.0188 x 10^-3 mm2/s per year in
patients against -0.0035 in controls (corrected p 5.6e-04), but the AD and RD
medians also rise faster (0.0038 and 0.0013), so the claim that no other rate
differs fails; their rates correlate with that of MD at 0.963 and 0.984, one
change seen in three related indices. The standardised response mean is 1.56 on
the change and 1.53 on the yearly rate, against 1.2 +/- 0.12. The averaging over
the mirrored image was added to the segmentation after group results of a first
version had been seen, which the record states; without it the cerebrum claim
would fail (0.036) and the response mean would pass (1.26 on the rate). Two
outcomes differ from the first attempt, both put down to a choice of reading
with medium confidence: `rate-bc-md-median` went from partially reproduced to
reproduced, as the patients' rate was 0.0288 there with a limit of 0.024, and
`srm-bc-md-median` from reproduced to not reproduced, where exchanging the
region labels alone reverses each outcome and the value runs from 0.90 to 2.03
over all exchanges, so neither outcome is firm. The author asked a reader no
questions. The author's work ran from 03:47 to 08:04 UTC, and the final run took
2588 s on four cores; during development the T1-to-diffusion registration failed
in about 13 examinations, the tensor fit crashed on non-finite values, brain
extraction stalled and one step ran out of memory, all fixed.

No clinical data are shared: the number of triplets, disease duration, IACRS and
ICARS are in no file, which blocks two claims (major). The diffusion images of
the two visits differ in both groups and nothing documents it: at the first
visit a median of 11.1% of voxels in a central block are exactly zero in some
weighted volume, against 0.07% at the second, and the MD of CSF is higher in 23
of 25 subjects, by 0.21 x 10^-3 mm2/s on average, which matters for any
longitudinal use (major; found on prompt from the first attempt). The other
findings on the data are minor. The diffusion series of sub-SCA206 ses-02 has 11
of the 15 directions, which neither the README nor the paper mentions. The
follow-up diffusion images of two controls do not cover the bottom of the
cerebellum and miss 10.3% (sub-control07) and 3.6% (sub-control03) of the region
(found on prompt). The intervals between examinations are 1.64 to 4.61 years in
controls, where the paper gives 1.9 to 4.7, and 3.40 +/- 0.56 years in SCA2,
where it gives 3.6 +/- 0.7, and the controls' mean age is 49.8 against 50.3. The
T1 images are described as sagittal, but the files hold 160 slices along the
axis that runs foot to head. The diffusion images have no JSON sidecar, so the
phase-encoding direction and echo spacing are not given, and the 50 T1w.json
sidecars are one identical file that is not valid UTF-8, whose address the
archive answers with an error 500 (found on prompt). All ten findings of the
first attempt are still present, though the missing coverage it reported for
sub-control16 was not confirmed (0.3% against 4%). In the paper, the edited
segmentations and the in-house scripts are not shared, and the abstract gives
the peak heights of MD, AD and RD a unit of 10^-3 mm2/s/year where the height of
a normalized histogram is a fraction of voxels (found on prompt). The questions
put to the paper's authors are whether voxels without a diffusion value are
counted and as what value, which tests form the family of the Holm-Bonferroni
correction, whether the response mean is computed on the change or on the yearly
rate, and whether the edited masks and scripts can be shared.

The author's points on the protocol: it does not clearly separate substituting
software that cannot be locked (FreeSurfer, FSL, CAMINO) from `not_runnable`,
and the software was substituted with the deviations recorded; "the outcome all
readings give" and "reproduced under any reading" are not reconciled with step
1.6, and each claim's criterion was followed, with `assumed` set for the
cerebrum claim; it has no rule for changing a pipeline after seeing results,
which was disclosed with the old version kept as a variant; correcting a number
in the prose forces a full rerun, as the run stamp covers the whole entry; and
`entry.py check` flags `/data/` inside a URL as a local path, so the string was
reworded.
E
cat > summaries/mascalchi-2018-02.md <<'E'
The paper's central findings on SCA2 mostly held up in this data, though no independent verifier has reviewed this attempt. At baseline, diffusion histograms differed from controls in the brainstem and cerebellum in the reported directions, though several values fell outside the paper's range, and the lack of difference in the cerebrum was borderline. Median mean diffusivity there rose faster in patients, as reported, but so did axial and radial diffusivity, where the paper found no other change. Its sensitivity to change was higher than reported (1.56 against 1.2), a result that depends on brain masks the authors edited by hand and did not share. Links with clinical scores could not be tested, as the dataset holds no clinical data.
E
wc -w summaries/mascalchi-2018-02.md
grep -n -i "rather\|—\|\*\*" docs/pilot-notes/mascalchi-2018-02.md summaries/mascalchi-2018-02.md
python3 - <<'E'
import json
def w(o):
    if isinstance(o,dict):
        if o.get('id')=='ds001378': print('catalystneuro',o.get('catalystneuro'))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(json.load(open('targets/openneuro.json')))
E
git status --short docs summaries attempts entries claims
```

```
120 summaries/mascalchi-2018-02.md
catalystneuro []
?? docs/pilot-notes/mascalchi-2018-02.md
?? summaries/mascalchi-2018-02.md
```

**Agent**

The summary is 120 words, one over the limit, so I'm trimming it.

**Agent calls Bash**

```bash
cat > summaries/mascalchi-2018-02.md <<'E'
The paper's central findings on SCA2 mostly held up in this data, though no independent verifier has reviewed this attempt. At baseline, diffusion histograms differed from controls in the brainstem and cerebellum in the reported directions, though several values missed the paper's, and the lack of difference in the cerebrum was borderline. Median mean diffusivity there rose faster in patients, as reported, but so did axial and radial diffusivity, where the paper found no change. Its sensitivity to change was higher than reported (1.56 against 1.2), a result that depends on brain masks the authors edited by hand and did not share. Links with clinical scores could not be tested, as the dataset holds no clinical data.
E
sed -i 's/^The paper.s central findings on SCA2 mostly/The paper'"'"'s central findings on SCA2 mostly/; s/Median mean diffusivity there rose/Median mean diffusivity in the brainstem and cerebellum rose/; s/where the paper found no change/unlike in the paper/; s/a result that depends on brain masks the authors edited by hand and did not share/but this depends on brain masks, and the hand-edited originals are not shared/; s/, as the dataset holds no clinical data/ because the dataset has none/' summaries/mascalchi-2018-02.md
wc -w summaries/mascalchi-2018-02.md; cat summaries/mascalchi-2018-02.md docs/pilot-notes/mascalchi-2018-02.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^medians also rise faster (0.0038 and 0.0013), so/medians also rise faster (corrected p 0.0038 and 0.0013), so/' docs/pilot-notes/mascalchi-2018-02.md; grep -n "corrected p 0.0038" docs/pilot-notes/mascalchi-2018-02.md; git status --short docs summaries attempts entries claims transcripts targets
```

```
34:medians also rise faster (corrected p 0.0038 and 0.0013), so the claim that no other rate
?? docs/pilot-notes/mascalchi-2018-02.md
?? summaries/mascalchi-2018-02.md
```

**Agent**

**Before you merge:** both files are written, but `mascalchi-2018-02` has not been through its verification rounds.
- **No review of this attempt:** the verifier reports in `transcripts/mascalchi-2018/` are about `mascalchi-2018-01`. The `-02` record has no `verifications` block, and its second revision report and its reconciliation both say nobody has reviewed it. The notes and the summary say so too.
- **What the reports ask for:** move the `-01` transcripts to `attempt-01/`, then start `-02` at `verifier-1`.
- **Possible privacy problem:** `-01`'s revision report says the public image headers may contain people's names, and that its first author transcript prints some of them. I left this out of both public files. The reports don't say whether anyone has acted on it.
- **CatalystNeuro check:** `targets/dandisets.json` has no entry for this dataset. I used `targets/openneuro.json`, where the `catalystneuro` field is empty.

## `docs/pilot-notes/mascalchi-2018-02.md`

# mascalchi-2018, Mascalchi et al. 2018, second attempt

Ten claims reproduced on the dataset, two partially, two not reproduced and two blocked, both for missing data. One outcome, `baseline-cerebrum-no-difference`, rests on an assumption: that voxels without a diffusion value are counted, as 0. No verifier has reviewed this attempt, so its outcomes are unverified and there is no agreement to report. The transcripts of the first attempt were still at the top of `transcripts/mascalchi-2018/`, so the second revision was given that attempt's round 2 report; it noticed, changed nothing and recorded no round, and the verifier reports in that folder are about mascalchi-2018-01. The author run saw nothing of the first attempt, but that revision read its outcomes and numbers, so the reconciliation records the attempt as not blind. It pins version 00003. The paper, "Histogram analysis of DTI-derived indices reveals pontocerebellar degeneration and its progression in SCA2" (PLOS ONE, doi:10.1371/journal.pone.0200258), examines 9 patients with SCA2 and 16 controls twice with diffusion MRI, and reports that histogram metrics of MD, AD, RD, FA and MO differ at baseline only in the brainstem-cerebellum and that there the MD median rises faster in patients. The claims were written from the full text, S1 Appendix and the figures; the paper links no code. All claims on the images could be tested, but with unedited SynthSeg 1.0 labels in place of FreeSurfer 5.3 with manual editing and with re-implementations of the FSL and CAMINO steps; the correlation with clinical data and the comparison of response means with the clinical scales could not. FA is lower in SCA2 (median 0.142 against 0.198, corrected p 2.9e-05), and the MO median and the peak locations of MD, AD, RD and FA also reproduce. The MD, AD and RD medians are all higher in SCA2, but only two of six values are within tolerance (MD 1.246 in patients against 1.11 in the paper), and the peak heights of MD, AD, RD and MO are all lower with three of eight within tolerance, so both claims are partial. At follow-up all 14 metrics differ in the paper's direction. In the cerebrum the smallest corrected p is 0.056, and 0.045 with only tensor voxels counted; in the reconciliation's run both were 0.086, a shift whose cause was not tested and which the record's notes do not yet reflect. The MD median rises by 0.0188 x 10^-3 mm2/s per year in patients against -0.0035 in controls (corrected p 5.6e-04), but the AD and RD medians also rise faster (corrected p 0.0038 and 0.0013), so the claim that no other rate differs fails; their rates correlate with that of MD at 0.963 and 0.984, one change seen in three related indices. The standardised response mean is 1.56 on the change and 1.53 on the yearly rate, against 1.2 +/- 0.12. The averaging over the mirrored image was added to the segmentation after group results of a first version had been seen, which the record states; without it the cerebrum claim would fail (0.036) and the response mean would pass (1.26 on the rate). Two outcomes differ from the first attempt, both put down to a choice of reading with medium confidence: `rate-bc-md-median` went from partially reproduced to reproduced, as the patients' rate was 0.0288 there with a limit of 0.024, and `srm-bc-md-median` from reproduced to not reproduced, where exchanging the region labels alone reverses each outcome and the value runs from 0.90 to 2.03 over all exchanges, so neither outcome is firm. The author asked a reader no questions. The author's work ran from 03:47 to 08:04 UTC, and the final run took 2588 s on four cores; during development the T1-to-diffusion registration failed in about 13 examinations, the tensor fit crashed on non-finite values, brain extraction stalled and one step ran out of memory, all fixed.

No clinical data are shared: the number of triplets, disease duration, IACRS and ICARS are in no file, which blocks two claims (major). The diffusion images of the two visits differ in both groups and nothing documents it: at the first visit a median of 11.1% of voxels in a central block are exactly zero in some weighted volume, against 0.07% at the second, and the MD of CSF is higher in 23 of 25 subjects, by 0.21 x 10^-3 mm2/s on average, which matters for any longitudinal use (major; found on prompt from the first attempt). The other findings on the data are minor. The diffusion series of sub-SCA206 ses-02 has 11 of the 15 directions, which neither the README nor the paper mentions. The follow-up diffusion images of two controls do not cover the bottom of the cerebellum and miss 10.3% (sub-control07) and 3.6% (sub-control03) of the region (found on prompt). The intervals between examinations are 1.64 to 4.61 years in controls, where the paper gives 1.9 to 4.7, and 3.40 +/- 0.56 years in SCA2, where it gives 3.6 +/- 0.7, and the controls' mean age is 49.8 against 50.3. The T1 images are described as sagittal, but the files hold 160 slices along the axis that runs foot to head. The diffusion images have no JSON sidecar, so the phase-encoding direction and echo spacing are not given, and the 50 T1w.json sidecars are one identical file that is not valid UTF-8, whose address the archive answers with an error 500 (found on prompt). All ten findings of the first attempt are still present, though the missing coverage it reported for sub-control16 was not confirmed (0.3% against 4%). In the paper, the edited segmentations and the in-house scripts are not shared, and the abstract gives the peak heights of MD, AD and RD a unit of 10^-3 mm2/s/year where the height of a normalized histogram is a fraction of voxels (found on prompt). The questions put to the paper's authors are whether voxels without a diffusion value are counted and as what value, which tests form the family of the Holm-Bonferroni correction, whether the response mean is computed on the change or on the yearly rate, and whether the edited masks and scripts can be shared.

The author's points on the protocol: it does not clearly separate substituting software that cannot be locked (FreeSurfer, FSL, CAMINO) from `not_runnable`, and the software was substituted with the deviations recorded; "the outcome all readings give" and "reproduced under any reading" are not reconciled with step 1.6, and each claim's criterion was followed, with `assumed` set for the cerebrum claim; it has no rule for changing a pipeline after seeing results, which was disclosed with the old version kept as a variant; correcting a number in the prose forces a full rerun, as the run stamp covers the whole entry; and `entry.py check` flags `/data/` inside a URL as a local path, so the string was reworded.

## `summaries/mascalchi-2018-02.md`

The paper's central findings on SCA2 mostly held up in this data, though no independent verifier has reviewed this attempt. At baseline, diffusion histograms differed from controls in the brainstem and cerebellum in the reported directions, though several values missed the paper's, and the lack of difference in the cerebrum was borderline. Median mean diffusivity in the brainstem and cerebellum rose faster in patients, as reported, but so did axial and radial diffusivity, unlike in the paper. Its sensitivity to change was higher than reported (1.56 against 1.2), but this depends on brain masks, and the hand-edited originals are not shared. Links with clinical scores could not be tested because the dataset has none.

## End of run

15 turns, 1 minutes, $1.02 at API prices, result: success.
