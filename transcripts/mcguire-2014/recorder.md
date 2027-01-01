# mcguire-2014 · recorder · run 53129155745

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls transcripts/mcguire-2014 summaries; python tools/readme_row.py mcguire-2014; wc -c attempts/mcguire-2014-01.yaml claims/mcguire-2014.yaml transcripts/mcguire-2014/*; grep -n -B12 -A12 ds003772 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/mcguire-2014.yaml; for f in $(ls summaries/*.md | tail -n 4); do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (52.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4064f8ce-1bde-4e1e-ba89-e8741f5efb79/tool-results/b57gn0f40.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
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
Output too large (65KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4064f8ce-1bde-4e1e-ba89-e8741f5efb79/tool-results/b7k3wtaqh.txt

Preview (first 2KB):
# Claims for McGuire, Nassar, Gold & Kable (2014), "Functionally Dissociable Influences on Learning
# Rate in a Dynamic Environment", Neuron, doi:10.1016/j.neuron.2014.10.013, on OpenNeuro ds003772.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the accepted author manuscript as served by PubMed Central (PMC4437663, JATS XML
# flattened), with the main text, the Experimental procedures, Tables 1 and 2, and the legends of
# Figures S1 to S5, Table S1 and Movie S1. It is not the copyedited version of record. Not supplied:
# the contents of Table S1 (clusters of each single GLM term) and every figure image, including the
# regression equation printed inside Figure 2C. No PDF was supplied. The Results name in words the
# regions Table S1 lists, and the claims rest on those words; no claim gives a number from Table S1.
# Code: the paper links no analysis code. It links two display toolboxes (MGL, SnowDots) and names
# FSL, AFNI, Matlab, Freesurfer and Paraview, which are general tools. No open detail is settled by
# code.
# Seen of the dataset: no data and no file listing. The registry's record of the match between paper
# and dataset (papers/match/openneuro-ds003772.yaml) was read. It says the dataset holds the scans
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/mcguire-2014-01.yaml"
}
```

```
1	schema_version: 3
2	id: mcguire-2014-01
3	datasets:
4	- archive: openneuro
5	  id: ds003772
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds003772.v1.0.1
8	  relation: primary
9	paper: doi:10.1016/j.neuron.2014.10.013
10	date: 2026-12-31
11	entry: mcguire-2014
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1519 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/mcguire-2014/author-report.md"
}
```

```
1	The attempt on `mcguire-2014` is finished and handed over for verification, with nothing committed. Of 42 claims, 24 are reproduced, 11 partially reproduced, 4 not reproduced and 3 blocked. I haven't verified my own work, as instructed.
2	
3	## 1. Outcomes
4	
5	"(A)" marks the 20 outcomes that rest on an assumption about a detail the paper leaves open.
6	
7	| Claim | Outcome | Main numbers (paper in brackets) |
8	|---|---|---|
9	| fig2c-cpp-learning | Reproduced | 0.529 (0.53) |
10	| fig2c-ru-learning | Reproduced | 0.310 (0.32) |
11	| fig2c-fixed-learning-rate | Reproduced | 0.393 (0.39) |
12	| fig2c-reward-learning | Reproduced (A) | 0.021 (0.03); partial if invalid trials are kept |
13	| behavior-regression-fit | Reproduced | r2 0.969 (0.967) |
14	| behavior-bias-and-edge | Reproduced | intercept 0.305 (0.32) |
15	| behavior-variants-equivalent | Reproduced | all 16 readings |
16	| figs1a-trialwise-learning-rate | Reproduced | 0.52, 0.93, 0.48 (0.55, 0.94, 0.51) |
17	| figs1a-learning-rate-decays | Reproduced | rho -0.12 (-0.11) |
18	| figs1b-noise-sensitivity | Reproduced (A) | 0.46, 0.12, -0.20 (0.48, 0.11, -0.20) |
19	| behavior-cpp-ru-correlated | Reproduced (A) | r2 0.653 (0.64) |
20	| motor-amplitude-decoupled | Reproduced | r 0.014 (0.00) |
[... 82 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4064f8ce-1bde-4e1e-ba89-e8741f5efb79/tool-results/b57gn0f40.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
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
[... 1376 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4064f8ce-1bde-4e1e-ba89-e8741f5efb79/tool-results/b7k3wtaqh.txt"
}
```

```
1	# Claims for McGuire, Nassar, Gold & Kable (2014), "Functionally Dissociable Influences on Learning
2	# Rate in a Dynamic Environment", Neuron, doi:10.1016/j.neuron.2014.10.013, on OpenNeuro ds003772.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
4	# protocol as stated in docs/protocol.md.
5	#
6	# Text read: the accepted author manuscript as served by PubMed Central (PMC4437663, JATS XML
7	# flattened), with the main text, the Experimental procedures, Tables 1 and 2, and the legends of
8	# Figures S1 to S5, Table S1 and Movie S1. It is not the copyedited version of record. Not supplied:
9	# the contents of Table S1 (clusters of each single GLM term) and every figure image, including the
10	# regression equation printed inside Figure 2C. No PDF was supplied. The Results name in words the
11	# regions Table S1 lists, and the claims rest on those words; no claim gives a number from Table S1.
12	# Code: the paper links no analysis code. It links two display toolboxes (MGL, SnowDots) and names
13	# FSL, AFNI, Matlab, Freesurfer and Paraview, which are general tools. No open detail is settled by
14	# code.
15	# Seen of the dataset: no data and no file listing. The registry's record of the match between paper
16	# and dataset (papers/match/openneuro-ds003772.yaml) was read. It says the dataset holds the scans
17	# and task events of the 32 participants, four 120-trial runs each, and has no files of the
18	# follow-up eye-tracking session. No criterion was changed for that.
19	#
20	# Data the paper used (Experimental procedures).
[... 1009 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/mcguire-2014; cat author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md verifier-2-report.md
```

```
I've answered every point in the round-1 report and re-run the entry from clean: it passes in 41 minutes. All 39 tested outcomes match the record, and the entry check gives 0 errors. Nothing is committed.

## Outcomes
The tally is now 25 reproduced, 10 partially reproduced, 4 not reproduced and 3 blocked. One outcome changed:

- **`fig6b-residual-in-common-rois`: partially reproduced to reproduced.** I changed nothing in this analysis. The run the verifier saw gave p = 0.0078 for left parietal. This run, on a different type of processor, gives 0.0070, and the threshold is 0.0071.
- **Why I changed it:** the criterion is applied as written to the run of record. A new cell shifts the regions by a tenth of a voxel, and the criterion then holds in 5 of 7 positions. Round 2 should look at this one closely.

## Kept, but fragile
- **`fig2c-reward-learning` and `fig6a-residual-update-dmfc`:** both depend on my extra rule of also dropping the update that ends in an invalid placement. Under the plain rule the first would be partial and the second not reproduced. I kept the rule as a stated assumption, and the question to the authors now asks about it.
- **`figs5b-ppi-by-region`:** it passes only on the number of regions, with the fourth at p = 0.0498, and the regions are not the paper's.
- **`fig5c-individual-differences-reward`:** with the 6 mm spheres, it holds only with the BLOCK response shape.

## Added or corrected
- **New outputs:**
  - a comparison of the invalid-trial rules
  - outcomes of each map claim by response shape (HRF)
  - 9 mm spheres for every analysis of the common regions
  - the preprocessing checks that were computed but never printed
- **Inferior DMFC region (`fig6c`):** the search is now limited to rostral and inferior cingulate. The outcomes are the same, but it may still not be the paper's region.
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/mcguire-2014/verifier-1-report.md; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def walk(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds003772' in v for v in o.values()): print(json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'ds003772' in k: print(k,json.dumps(v)[:3000])
            walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
import yaml
a=yaml.safe_load(open('attempts/mcguire-2014-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in a['outcomes']), Counter(o['outcome'] for o in a['outcomes'] if o.get('assumed')))
E
cat summaries/README.md summaries/mcguire-2016-01.md
```

```
Exit code 2
cat: transcripts/mcguire-2014/verifier-1-report.md: No such file or directory
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'targets/dandisets.json'
cat: summaries/README.md: No such file or directory
cat: summaries/mcguire-2016-01.md: No such file or directory
```

**Agent calls Bash**

```bash
cd  cat transcripts/mcguire-2014/verifier-1-report.md; python3 - <<'E'
import json,yaml
from collections import Counter
d=json.load(open('targets/dandisets.json'))
def walk(o):
    if isinstance(o,dict):
        if any(isinstance(v,str) and 'ds003772' in v for v in o.values()): print(json.dumps(o,indent=1)[:3000])
        for k,v in o.items():
            if 'ds003772' in k: print(k,json.dumps(v)[:3000])
            walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
a=yaml.safe_load(open('attempts/mcguire-2014-01.yaml'))
print(Counter(o['outcome'] for o in a['outcomes']), Counter(o['outcome'] for o in a['outcomes'] if o.get('assumed')))
E
cat summaries/README.md summaries/mcguire-2016-01.md; git status --short
```

```
**Verifier report, round 1: McGuire et al. (2014), ds003772**

I did not re-run the notebook. Helper functions were tested on synthetic data only. While checking metadata I also printed the first ~900 characters of one `events.tsv`; no other data were opened.

## A. Outcomes

My tally over the 42 claims is 24 reproduced, 11 partially reproduced, 4 not reproduced and 3 blocked.

| Claim | Outcome | Reason |
|---|---|---|
| fig2c-cpp-learning | reproduced | Median 0.529, p = 5e-10; 16 of 16 readings pass (cell 14). |
| fig2c-ru-learning | reproduced | Median 0.310, p = 1.5e-6; 16 of 16 readings (cell 16). |
| fig2c-fixed-learning-rate | reproduced | Median 0.393, p = 1.5e-8; 16 of 16 readings (cell 18). |
| fig2c-reward-learning | reproduced | Median 0.021, p = 6e-4. It passes in 8 of 16 readings; with invalid trials kept (O4b), p is 0.002 to 0.005, which is only partial (see B6). |
| behavior-regression-fit | reproduced | Median r2 is 0.967 to 0.969 in all readings (cell 22). |
| behavior-bias-and-edge | reproduced | Intercept 0.305 (p = 0.005); edge term positive (p = 5e-8); 16 of 16 readings (cell 24). |
| behavior-variants-equivalent | reproduced | All four coefficients are positive at p < 0.05 in all four fits, in every reading (cell 26). |
| figs1a-trialwise-learning-rate | reproduced | Values are 0.519, 0.925, 0.485 and 0.398, p = 9e-10. All are within tolerance in 4 of 4 readings (cell 28). |
| figs1a-learning-rate-decays | reproduced | Median rho is -0.104 to -0.121, p < 1e-4, in 4 of 4 readings (cell 30). |
| figs1b-noise-sensitivity | reproduced | Medians 0.455, 0.117 and -0.202, all p < 0.001, when the other terms are kept. The reduced model fails in all 16 readings (cell 32). |
[... 125 more lines not kept]
```

**Agent**

The dataset's entry did not turn up under that id, so I'm checking how the targets file is keyed.

**Agent calls Bash**

```bash
grep -n -i "3772\|mcguire" targets/dandisets.json | cut -c1-600; ls targets; head -c 1500 targets/dandisets.json; grep -rln "ds003772" targets papers 2>/dev/null; grep -c catalystneuro targets/dandisets.json
```

```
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
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
 "source": "https://api.dandiarchive.org/api",
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
grep -lE "^- |ds00" docs/pilot-notes/*.md | wc -l; grep -l "OpenNeuro\|ds00" docs/pilot-notes/*.md | head -5; grep -n -A12 "verdict\|Third round\|third round" docs/agents/recorder.md | head -40
```

```
25
docs/pilot-notes/anjum-2024-01.md
docs/pilot-notes/bezmaternykh-2021-01.md
docs/pilot-notes/capurro-2026-01.md
docs/pilot-notes/dimakopoulos-2022-01.md
docs/pilot-notes/fedele-2020-01.md
7:   - Anything unusual about how the run went (a failed step, a third round) goes in a sentence where it fits.
8-
9-2. Write the attempt's summary in a new file, `summaries/{attempt}.md`: one paragraph of at most five short sentences and under 120 words, with no heading, shown at the top of the dataset's page on the site. Its reader knows the field but not this paper, and wants to know at a glance whether the paper's main findings hold up in this data. From the same sources as the notes:
10:   - Open with the verdict on the paper's main findings, in plain words: which held up in this data, which did not, which could not be tested.
11-   - Name the main findings in the paper's own terms, not as claim numbers. A claim on a main figure or in the abstract is central; one on a supplementary figure, a control or a methods detail is minor. Group the minor claims in one sentence, or leave them out when they do not change the picture.
12-   - For a central finding that did not reproduce or could not be tested, give the one most likely reason the records give (a method the paper does not describe, data missing from the dataset, a difference the verifiers confirmed), in a few words.
13-   - Give at most two numbers, and only where they make the point. Do not call the paper right or wrong; the agent's own limits count among the reasons.
14-   - The file holds the paragraph and nothing else: no note before or after it about the file, saving it, your tools or what you could not do. The site shows the file as it is.
15-
16-Write prose plainly: no em dashes, never the word "rather", no bold, no bullet lists. Add nothing that the sources do not state. Do not commit or push: the workflow commits your changes.
17-
18-Your final message is the subsection you wrote, then the summary.
19-
20-Run ever
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/mcguire-2014-01.md <<'E'
# mcguire-2014, McGuire et al. 2014

Twenty-four claims reproduced on the dataset, 11 partially and four not
reproduced, and three blocked for missing data. Twenty outcomes rest on an
assumption about a detail the paper leaves open, most often the HRF of the GLM.
The first verification round agreed with all 42 outcomes. The author then
changed `fig6b-residual-in-common-rois` from partially reproduced to
reproduced, because a run on another type of processor gave p = 0.0070 for left
parietal cortex in place of 0.0078, against a threshold of 0.0071; the second
round agreed with the other 41 outcomes and gave that one as partially
reproduced, which the author took. Nothing was proposed after it, so there was
no third round. It pins version 1.0.1. The paper, McGuire, Nassar, Gold and
Kable, "Functionally Dissociable Influences on Learning Rate in a Dynamic
Environment" (Neuron, doi:10.1016/j.neuron.2014.10.013), scans 32 participants
with fMRI while they predict where a bag will drop, and reports that they learn
more after surprising outcomes (change-point probability, CPP), under
uncertainty (relative uncertainty, RU) and, though it is irrelevant, with
reward, that each factor has selective BOLD effects in its own regions, and that
the three converge in seven common regions, among them dorsomedial frontal
cortex (DMFC), that relate to individual differences in learning. The claims
were written from the accepted author manuscript, without the figure images or
the contents of Table S1, and the paper links no analysis code. The behavioural
and imaging claims on the scanning session could be tested, except the rates of
invalid trials; the two claims on the follow-up session could not. The
behavioural coefficients come out close to the paper (CPP 0.529 against 0.53,
RU 0.310 against 0.32, fixed learning rate 0.393 against 0.39), and the reward
coefficient (0.021 against 0.03) reaches p < 0.001 only when updates that end in
an invalid placement are left out too, a rule the author added. The CPP-selective
effects in visual and posterior cingulate cortex and the reward-selective ones
in ventral striatum are found in all 36 readings, the RU-selective positive ones
in 23 of 36, and the responses after large change points peak at 5.0 and 10.0 s
as printed. No one HRF gives every printed result: with AFNI's BLOCK shape,
adopted for most imaging claims, the CPP map lacks the left insula, and its
outcome rests on GAM or the double gamma. The three-way conjunction keeps only
the two parietal regions, and the right insula in 8 of 36 readings. All three
effects are positive near every printed peak without cluster correction, but the
RU and reward clusters in DMFC have 20 voxels each and do not survive it. Spheres
of 6 mm at the printed peaks therefore stand in for the seven common regions. In
them the link with individual differences is not reproduced (r2 = 0.265, p = 0.32,
against 0.44; DMFC r = 0.220 against 0.47), which is a result about the spheres,
as the paper's clusters were not tested, and the two DMFC correlations are
compatible at this sample size. Of the two DMFC clusters for residual learning
only the superior one is found, and it shows an effect of CPP (p = 0.023
uncorrected, 0.14 corrected) where the paper reports none. Two reproduced
outcomes are fragile: `figs5b-ppi-by-region` holds by the count of regions only,
the fourth at p = 0.0498, and `fig5c-individual-differences-reward`, a claim of
absence, holds in the 6 mm spheres with BLOCK only. Round 1 found that the
results on the common regions should be worded as being about the spheres, that
the search for the inferior DMFC peak was unstable and that the rule for
dropping trials went beyond the claims file; in reply 9 mm spheres, a narrower
search and a comparison of the dropping rules were added. Round 2 found that the
text and the notebook came from different runs. NumPy chose its instructions
from the processor, and one near tie in the fieldmap of participant tq315 then
fell either way; the instruction set is now fixed and the phase taken in 64 bit,
a choice made after both p values were known, and the record shows both. FSL and
AFNI cannot be installed in the locked environment, so their steps were
replaced by other software, never compared with the originals, which remains a
possible reason for the missing weak clusters. The author asked a reader no
questions. During development a wrong image alignment and a reversed fieldmap
sign were fixed and all 32 participants reprocessed before any reported result.
The author's final run took 25 minutes, and the clean runs of the two revisions
41 and 40 minutes.

The events files do not record whether the bucket was collected from the home
position, one of the paper's two rules for an invalid trial, so its first-level
model cannot be repeated exactly (major); by the other rule alone 20
participants have no invalid trial, where the paper has 18. The follow-up
session of 13 participants outside the scanner, with eye tracking in 10, is not
in the dataset and the paper names no other archive, so Figure S3 and the
saccade analysis of Figure S4 cannot be tested (major). The other findings on
the data are minor. Noise levels do not alternate between runs in hu2138 (SD 25,
25, 10, 10) and ll2026 (25, 25, 10, 25), where the paper says they do, though the
labels agree with the spread of the outcomes in every run. Two of 128 runs have
119 trials in place of 120, bd484 run 1 and bh2044 run 3, with nothing in the
files to explain it. The functional images have 44 slices where the paper says
42. `task-changepoint_events.json` does not describe onset, duration or
trial_type: the onset is the time of the bag drop, not the start of the trial 3 s
before it, the duration is 1.6 s in every row and trial_type holds one value.
The questions put to the paper's authors are which HRF was used and with which
parameters; whether the residual update was multiplied by the sign of the
prediction error, divided by the error or used as it stands; whether single-trial
amplitudes came from one GLM per trial or one with a regressor per trial; whether
the amplitudes in the connectivity analysis of Figure S5 were z-scored and its
terms summed or averaged; which trials were dropped from the behavioural
regression; which other terms the Figure S1B model kept; and how values were
combined over the voxels of a region, which test was used for the regions of
Figure 6A and 6B, and how the inferior and superior DMFC peaks were told apart.

The author's points on the protocol: it gives two rules for several readings, a
match under any reading or the reading the paper best supports, and the best
outcome was taken and marked as assumed where readings disagree, which favours
"reproduced"; it covers claims that depend on a blocked claim but not on one that
is not reproduced, and the printed peaks were used for the nine claims that need
the common regions; it does not say how to judge a claim of absence on a region
that is not found, and a sphere tested in its place did not decide the outcome;
`not_runnable` could have blocked every imaging claim, as FSL and AFNI cannot be
installed, and the software was replaced and recorded as a deviation; it does not
say how five seeds combine with many readings, and all 36 map readings were run
under the claim's seed and three main ones under the other four; it asks for a
DOI or a commit for outside files, which TemplateFlow addresses lack, so they
were pinned by MD5; several hundred file ids do not fit in the notebook's header,
so the first code cell prints them; and the severity ratings have no place for a
harmless mismatch with the paper such as the slice count, which was rated minor.
E
cat > summaries/mcguire-2014-01.md <<'E'
The behavioural findings held up in this data, and the brain findings held up in part. People learned more after surprising outcomes, under uncertainty and, slightly, with irrelevant reward, and surprise, uncertainty and reward each had largely the selective brain effects reported. Their convergence in seven common regions did not reproduce: only the two parietal regions survived correction, possibly because substitute software replaced FSL and AFNI. The link between those regions' responses and individual differences in learning also failed (r2 = 0.27 against 0.44), but it was tested in spheres at the printed peaks, not the paper's clusters. Of two dorsomedial frontal clusters tracking residual learning, only the superior one appeared, and the follow-up eye-tracking session is not in the dataset.
E
wc -w summaries/mcguire-2014-01.md; awk 'length>81' docs/pilot-notes/mcguire-2014-01.md; grep -niE "—|rather|\*\*" docs/pilot-notes/mcguire-2014-01.md summaries/mcguire-2014-01.md; git status --short docs summaries
```

```
121 summaries/mcguire-2014-01.md
them the link with individual differences is not reproduced (r2 = 0.265, p = 0.32,
?? docs/pilot-notes/mcguire-2014-01.md
?? summaries/mcguire-2014-01.md
```

**Agent calls Bash**

```bash
cat > summaries/mcguire-2014-01.md <<'E'
The behavioural findings held up in this data, and the brain findings held up in part. People learned more after surprising outcomes, under uncertainty and, slightly, with irrelevant reward, and each factor had largely the selective brain effects reported. Their convergence in seven common regions did not reproduce: only the two parietal regions survived correction, possibly because other software replaced FSL and AFNI. The link between those regions' responses and individual differences in learning also did not reproduce (r2 = 0.265 against 0.44), but it was tested in spheres at the printed peaks, not the paper's clusters. Of two dorsomedial frontal clusters tracking residual learning, only the superior one appeared, and the follow-up session is not in the dataset.
E
python3 - <<'E'
p='docs/pilot-notes/mcguire-2014-01.md'
s=open(p).read()
a="""as printed. No one HRF"""
assert a in s
s=s.replace(a,"""as printed. The maps of RU and of reward are partial, as DMFC and the insula on
one or both sides are missing, and so is the RU-selective negative claim, which
lacks the posterior cingulate. No one HRF""")
a="them the link with individual differences is not reproduced (r2 = 0.265, p = 0.32,\nagainst 0.44;"
assert a in s
s=s.replace(a,"them the link with individual differences is not reproduced (r2 = 0.265, p =\n0.32, against 0.44;")
open(p,'w').write(s)
E
wc -w summaries/mcguire-2014-01.md; cat docs/pilot-notes/mcguire-2014-01.md
```

```
119 summaries/mcguire-2014-01.md
# mcguire-2014, McGuire et al. 2014

Twenty-four claims reproduced on the dataset, 11 partially and four not
reproduced, and three blocked for missing data. Twenty outcomes rest on an
assumption about a detail the paper leaves open, most often the HRF of the GLM.
The first verification round agreed with all 42 outcomes. The author then
changed `fig6b-residual-in-common-rois` from partially reproduced to
reproduced, because a run on another type of processor gave p = 0.0070 for left
parietal cortex in place of 0.0078, against a threshold of 0.0071; the second
round agreed with the other 41 outcomes and gave that one as partially
reproduced, which the author took. Nothing was proposed after it, so there was
no third round. It pins version 1.0.1. The paper, McGuire, Nassar, Gold and
Kable, "Functionally Dissociable Influences on Learning Rate in a Dynamic
Environment" (Neuron, doi:10.1016/j.neuron.2014.10.013), scans 32 participants
with fMRI while they predict where a bag will drop, and reports that they learn
more after surprising outcomes (change-point probability, CPP), under
uncertainty (relative uncertainty, RU) and, though it is irrelevant, with
reward, that each factor has selective BOLD effects in its own regions, and that
the three converge in seven common regions, among them dorsomedial frontal
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import textwrap
p='docs/pilot-notes/mcguire-2014-01.md'
b=open(p).read().strip().split('\n\n')
b=[b[0]]+[textwrap.fill(' '.join(x.split()),80,break_long_words=False,break_on_hyphens=False) for x in b[1:]]
open(p,'w').write('\n\n'.join(b)+'\n')
E
awk 'length>80' docs/pilot-notes/mcguire-2014-01.md; wc docs/pilot-notes/mcguire-2014-01.md; git diff --stat; git status --short docs summaries
```

```
107 1360 7892 docs/pilot-notes/mcguire-2014-01.md
?? docs/pilot-notes/mcguire-2014-01.md
?? summaries/mcguire-2014-01.md
```

**Agent**

I wrote `docs/pilot-notes/mcguire-2014-01.md` and `summaries/mcguire-2014-01.md`, changed no other file and committed nothing. `targets/dandisets.json` has no entry for ds003772 (it lists only DANDI datasets), so the notes don't mention a CatalystNeuro conversion.

# mcguire-2014, McGuire et al. 2014

Twenty-four claims reproduced on the dataset, 11 partially and four not reproduced, and three blocked for missing data. Twenty outcomes rest on an assumption about a detail the paper leaves open, most often the HRF of the GLM. The first verification round agreed with all 42 outcomes. The author then changed `fig6b-residual-in-common-rois` from partially reproduced to reproduced, because a run on another type of processor gave p = 0.0070 for left parietal cortex in place of 0.0078, against a threshold of 0.0071; the second round agreed with the other 41 outcomes and gave that one as partially reproduced, which the author took. Nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, McGuire, Nassar, Gold and Kable, "Functionally Dissociable Influences on Learning Rate in a Dynamic Environment" (Neuron, doi:10.1016/j.neuron.2014.10.013), scans 32 participants with fMRI while they predict where a bag will drop, and reports that they learn more after surprising outcomes (change-point probability, CPP), under uncertainty (relative uncertainty, RU) and, though it is irrelevant, with reward, that each factor has selective BOLD effects in its own regions, and that the three converge in seven common regions, among them dorsomedial frontal cortex (DMFC), that relate to individual differences in learning. The claims were written from the accepted author manuscript, without the figure images or the contents of Table S1, and the paper links no analysis code. The behavioural and imaging claims on the scanning session could be tested, except the rates of invalid trials; the two claims on the follow-up session could not. The behavioural coefficients come out close to the paper (CPP 0.529 against 0.53, RU 0.310 against 0.32, fixed learning rate 0.393 against 0.39), and the reward coefficient (0.021 against 0.03) reaches p < 0.001 only when updates that end in an invalid placement are left out too, a rule the author added. The CPP-selective effects in visual and posterior cingulate cortex and the reward-selective ones in ventral striatum are found in all 36 readings, the RU-selective positive ones in 23 of 36, and the responses after large change points peak at 5.0 and 10.0 s as printed. The maps of RU and of reward are partial, as DMFC and the insula on one or both sides are missing, and so is the RU-selective negative claim, which lacks the posterior cingulate. No one HRF gives every printed result: with AFNI's BLOCK shape, adopted for most imaging claims, the CPP map lacks the left insula, and its outcome rests on GAM or the double gamma. The three-way conjunction keeps only the two parietal regions, and the right insula in 8 of 36 readings. All three effects are positive near every printed peak without cluster correction, but the RU and reward clusters in DMFC have 20 voxels each and do not survive it. Spheres of 6 mm at the printed peaks therefore stand in for the seven common regions. In them the link with individual differences is not reproduced (r2 = 0.265, p = 0.32, against 0.44; DMFC r = 0.220 against 0.47), which is a result about the spheres, as the paper's clusters were not tested, and the two DMFC correlations are compatible at this sample size. Of the two DMFC clusters for residual learning only the superior one is found, and it shows an effect of CPP (p = 0.023 uncorrected, 0.14 corrected) where the paper reports none. Two reproduced outcomes are fragile: `figs5b-ppi-by-region` holds by the count of regions only, the fourth at p = 0.0498, and `fig5c-individual-differences-reward`, a claim of absence, holds in the 6 mm spheres with BLOCK only. Round 1 found that the results on the common regions should be worded as being about the spheres, that the search for the inferior DMFC peak was unstable and that the rule for dropping trials went beyond the claims file; in reply 9 mm spheres, a narrower search and a comparison of the dropping rules were added. Round 2 found that the text and the notebook came from different runs. NumPy chose its instructions from the processor, and one near tie in the fieldmap of participant tq315 then fell either way; the instruction set is now fixed and the phase taken in 64 bit, a choice made after both p values were known, and the record shows both. FSL and AFNI cannot be installed in the locked environment, so their steps were replaced by other software, never compared with the originals, which remains a possible reason for the missing weak clusters. The author asked a reader no questions. During development a wrong image alignment and a reversed fieldmap sign were fixed and all 32 participants reprocessed before any reported result. The author's final run took 25 minutes, and the clean runs of the two revisions 41 and 40 minutes.

The events files do not record whether the bucket was collected from the home position, one of the paper's two rules for an invalid trial, so its first-level model cannot be repeated exactly (major); by the other rule alone 20 participants have no invalid trial, where the paper has 18. The follow-up session of 13 participants outside the scanner, with eye tracking in 10, is not in the dataset and the paper names no other archive, so Figure S3 and the saccade analysis of Figure S4 cannot be tested (major). The other findings on the data are minor. Noise levels do not alternate between runs in hu2138 (SD 25, 25, 10, 10) and ll2026 (25, 25, 10, 25), where the paper says they do, though the labels agree with the spread of the outcomes in every run. Two of 128 runs have 119 trials in place of 120, bd484 run 1 and bh2044 run 3, with nothing in the files to explain it. The functional images have 44 slices where the paper says 42. `task-changepoint_events.json` does not describe onset, duration or trial_type: the onset is the time of the bag drop, not the start of the trial 3 s before it, the duration is 1.6 s in every row and trial_type holds one value. The questions put to the paper's authors are which HRF was used and with which parameters; whether the residual update was multiplied by the sign of the prediction error, divided by the error or used as it stands; whether single-trial amplitudes came from one GLM per trial or one with a regressor per trial; whether the amplitudes in the connectivity analysis of Figure S5 were z-scored and its terms summed or averaged; which trials were dropped from the behavioural regression; which other terms the Figure S1B model kept; and how values were combined over the voxels of a region, which test was used for the regions of Figure 6A and 6B, and how the inferior and superior DMFC peaks were told apart.

The author's points on the protocol: it gives two rules for several readings, a match under any reading or the reading the paper best supports, and the best outcome was taken and marked as assumed where readings disagree, which favours "reproduced"; it covers claims that depend on a blocked claim but not on one that is not reproduced, and the printed peaks were used for the nine claims that need the common regions; it does not say how to judge a claim of absence on a region that is not found, and a sphere tested in its place did not decide the outcome; `not_runnable` could have blocked every imaging claim, as FSL and AFNI cannot be installed, and the software was replaced and recorded as a deviation; it does not say how five seeds combine with many readings, and all 36 map readings were run under the claim's seed and three main ones under the other four; it asks for a DOI or a commit for outside files, which TemplateFlow addresses lack, so they were pinned by MD5; several hundred file ids do not fit in the notebook's header, so the first code cell prints them; and the severity ratings have no place for a harmless mismatch with the paper such as the slice count, which was rated minor.

Summary:

The behavioural findings held up in this data, and the brain findings held up in part. People learned more after surprising outcomes, under uncertainty and, slightly, with irrelevant reward, and each factor had largely the selective brain effects reported. Their convergence in seven common regions did not reproduce: only the two parietal regions survived correction, possibly because other software replaced FSL and AFNI. The link between those regions' responses and individual differences in learning also did not reproduce (r2 = 0.265 against 0.44), but it was tested in spheres at the printed peaks, not the paper's clusters. Of two dorsomedial frontal clusters tracking residual learning, only the superior one appeared, and the follow-up session is not in the dataset.

## End of run

15 turns, 1 minutes, $1.45 at API prices, result: success.
