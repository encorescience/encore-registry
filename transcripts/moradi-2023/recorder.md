# moradi-2023 · recorder · run 52896655385

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; python tools/readme_row.py moradi-2023; ls -la transcripts/moradi-2023 summaries | head -60; head -3 docs/pilot-notes/knierim-2000-02.md; wc attempts/moradi-2023-01.yaml claims/moradi-2023.yaml transcripts/moradi-2023/*report.md; grep -n -B15 -A25 ds004598 targets/dandisets.json
```

**Agent calls Read**

```json
{
 "file_path": "attempts/moradi-2023-01.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/moradi-2023.yaml"
}
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5916c4b2-c2b8-4488-92b9-c0192316259c/tool-results/bpch4nuhj.txt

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
1	schema_version: 3
2	id: moradi-2023-01
3	datasets:
4	- archive: openneuro
5	  id: ds004598
6	  version: 1.0.0
7	  doi: 10.18112/openneuro.ds004598.v1.0.0
8	  relation: primary
9	paper: doi:10.1016/j.isci.2023.107454
10	date: 2026-12-30
11	entry: moradi-2023
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1249 more lines not kept]
```

```
1	# Claims for Moradi, van den Berg, Mirjebreili, Kosten, Verhoye, Amiri & Keliris (2023), iScience
2	# 26, 107454, "Early classification of Alzheimer's disease phenotype based on hippocampal
3	# electrophysiology in the TgF344-AD rat model". Its data are in OpenNeuro ds004598; the paper
4	# cites version 1.0.0 (doi:10.18112/openneuro.ds004598.v1.0.0).
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
6	# 2026-12-30, protocol as stated in docs/protocol.md, reader role.
7	#
8	# Text read: the full text in PubMed Central (PMC10432721, open access JATS, flattened,
9	# paper/10.1016-j.isci.2023.107454.txt), with Results, Discussion, STAR Methods and legends, and
10	# the supplement (PDF, mmc1: Figures S1 to S6, Table S1, Data S1 and Data S2). No PDF of the main
11	# article was supplied, so Figures 1 to 8 were not seen. The bar heights of Figures 4 and 7 are
12	# printed nowhere in the text; those claims rest on the sentences and on Table 1.
13	#
14	# Code read: github.com/Research-lab-KUMS/AD-project at commit
15	# 6a903f192ea7570f01657c8eec7b14195d05e3df, with the outputs saved in its notebooks.
16	# - LFS/MATLAB: preprocessing.m, single_channel_spectrum.m, PSD.m, bar_plot_PSD.m, MI_index.m,
17	#   buz_coupling.m, chronux.m, HVS.m.
18	# - LFS/Python: classification.ipynb, statistics.ipynb, figure.ipynb. They read wt_final.csv and
19	#   tg_final.csv (one row per session), which are not in the repository.
20	# - HFS: Spike_sorting.ipynb, VRD.ipynb, ISI.ipynb. ISI.ipynb computes PySpike's
[... 767 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/moradi-2023/author-report.md"
}
```

```
1	# Moradi et al. 2023 on ds004598 (snapshot 1.0.0): author report
2	
3	All 28 claims were tested: 14 reproduced, 11 partially reproduced, 3 not reproduced, none blocked. The entry passes `check`, the final full run finished without errors, and the handover package is built. I have not verified my own work or committed anything.
4	
5	## 1. Outcomes
6	
7	| Claim | Outcome | Key result (paper in brackets) |
8	|---|---|---|
9	| fig1-gamma-separates-groups | reproduced | shared area: gamma 0.28 and 0.20, delta 0.33, theta 0.72 |
10	| fig2-broadband-trend | reproduced | TG lower in 4 of 4 bands |
11	| fig2-delta-no-difference | **not reproduced** | p = 0.044 (0.069) |
12	| fig2-theta-no-difference | reproduced | p = 0.246 (0.375) |
13	| fig2-slow-gamma-reduced | partial | TG lower, p = 0.00025; WT mean 0.159 (0.13) |
14	| fig2-fast-gamma-reduced | partial | TG lower, p = 0.00006; WT mean 0.058 (0.048) |
15	| fig3c-fast-gamma-mi-reduced | partial | WT 10.8, TG 5.3 (11.2, 6.1) |
16	| fig3c-slow-gamma-mi-reduced | partial | WT 9.6, TG 3.3 (9.4, 4.2) |
17	| fig3b-gamma-phase | partial, assumed | only fast gamma falls between theta peak and trough |
18	| figs2-channel-mi-higher-in-wt | reproduced | both bands |
19	| fig4-all-bands-best-gamma-removal-drops | reproduced | all three classifiers |
20	| disc-theta-delta-near-chance | reproduced | mean 46.3% |
[... 67 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5916c4b2-c2b8-4488-92b9-c0192316259c/tool-results/bpch4nuhj.txt"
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
[... 569 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la transcripts/moradi-2023; for f in transcripts/moradi-2023/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cat "$f";; esac; done
```

```
total 888
drwxr-xr-x   2 runner runner   4096 Dec 31 03:50 .
drwxr-xr-x 723 runner runner  24576 Dec 31 03:50 ..
-rw-r--r--   1 runner runner   6957 Dec 31 03:50 author-report.md
-rw-r--r--   1 runner runner   2396 Dec 31 03:50 author-revise-1-report.md
-rw-r--r--   1 runner runner 238432 Dec 31 03:50 author-revise-1.md
-rw-r--r--   1 runner runner   2293 Dec 31 03:50 author-revise-2-report.md
-rw-r--r--   1 runner runner 128126 Dec 31 03:50 author-revise-2.md
-rw-r--r--   1 runner runner 283691 Dec 31 03:50 author.md
-rw-r--r--   1 runner runner   2563 Dec 31 03:50 claims-check-report.md
-rw-r--r--   1 runner runner  27474 Dec 31 03:50 claims-check.md
-rw-r--r--   1 runner runner   3023 Dec 31 03:50 claims-report.md
-rw-r--r--   1 runner runner  65775 Dec 31 03:50 claims.md
-rw-r--r--   1 runner runner   9554 Dec 31 03:50 verifier-1-report.md
-rw-r--r--   1 runner runner  39881 Dec 31 03:50 verifier-1.md
-rw-r--r--   1 runner runner   7630 Dec 31 03:50 verifier-2-report.md
-rw-r--r--   1 runner runner  30173 Dec 31 03:50 verifier-2.md
=== transcripts/moradi-2023/author-revise-1-report.md
The round-1 revision of `moradi-2023-01` is done: no outcome changed, and the verifier agreed with all 28. The full re-run passed with no errors, its output matches the conclusions, and the entry's checks report 0 errors. Nothing is committed.

[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py moradi-2023; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,k=''):
    if isinstance(o,dict):
        if 'ds004598' in json.dumps({a:b for a,b in o.items() if not isinstance(b,(dict,list))}) or 'ds004598' in k: print(k,json.dumps(o,indent=1)[:4000]); return
        for a,b in o.items(): w(b,a)
    elif isinstance(o,list):
        for x in o: w(x)
w(d)
E
ls -t summaries | head; for f in $(git log --diff-filter=A --name-only --format= -- summaries | head -n 3); do echo "== $f"; cat $f; done
```

```
| [OPENNEURO:ds004598](https://openneuro.org/datasets/ds004598/versions/1.0.0) | [Moradi et al. 2023](https://doi.org/10.1016/j.isci.2023.107454) | 14 | 11 | 3 | 0 | [`moradi-2023`](entries/moradi-2023) |
zhang-2022-01.md
zheng-2026-01.md
zhai-2025-02.md
zhao-2024-01.md
zeydabadinezhad-2023-01.md
zhang-2021-01.md
zhai-2025-01.md
zhuang-2025-01.md
zhu-2023-02.md
zynudheen-2026-01.md
== summaries/README.md
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== summaries/abramson-2023-01.md
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
== summaries/adams-2017-01.md
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabili
[... 1 more lines not kept]
```

**Agent**

The target search printed nothing, so I'll look the entry up directly.

**Agent calls Bash**

```bash
grep -n -i "4598\|moradi" targets/dandisets.json | head; ls targets; grep -rn -i "ds004598" targets | cut -c1-600 | head; grep -c catalystneuro targets/dandisets.json; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:10] if isinstance(d,dict) else d[0])
E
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
targets/openneuro.json:29018:   "id": "ds004598",
targets/openneuro.json:29020:   "url": "https://openneuro.org/datasets/ds004598/versions/1.0.0",
targets/openneuro.json:29021:   "doi": "10.18112/openneuro.ds004598.v1.0.0",
460
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
grep -il "openneuro" docs/pilot-notes/*.md | head -8; grep -l "converted by CatalystNeuro" docs/pilot-notes/*.md | wc -l; grep -n "for a reader\|to a reader" -r docs/pilot-notes | head -3; cat questions/moradi-2023.yaml | head -60; git status --short
```

```
docs/pilot-notes/anjum-2024-01.md
docs/pilot-notes/capurro-2026-01.md
docs/pilot-notes/dimakopoulos-2022-01.md
docs/pilot-notes/fedele-2020-01.md
docs/pilot-notes/grootswagers-2024-01.md
docs/pilot-notes/hassall-2022-01.md
docs/pilot-notes/holtze-2021-01.md
docs/pilot-notes/jackson-2019-01.md
98
docs/pilot-notes/yemini-2021-01.md:51:fig4e to `other`; questions to a reader, on whether the median of 18 covers
docs/pilot-notes/yasar-2024-01.md:61:recommends a new attempt on it. Three questions went to a reader in
docs/pilot-notes/ammann-2025-01.md:44:added, the circular sentence was removed, and the point on age went to a reader
# Questions from attempt moradi-2023-01 (author revision after verifier round 1, 2026-12-30) about
# the claims file claims/moradi-2023.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: ds004598
paper: doi:10.1016/j.isci.2023.107454
questions:
- claim: methods-unit-counts
  asked: 2026-12-30
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 29010,29060p targets/openneuro.json; grep -c '"catalystneuro"' targets/openneuro.json
```

```
"preprint": false,
     "pmid": "42824387",
     "pmcid": "PMC13627375"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds004598",
   "name": "LFP during linear track in 6-month old TgF344-AD rats",
   "url": "https://openneuro.org/datasets/ds004598/versions/1.0.0",
   "doi": "10.18112/openneuro.ds004598.v1.0.0",
   "published_version": "1.0.0",
   "git_commit": "fd5adc214e00f82bf7f2f8f961ff15ea3bb0d6df",
   "versions": 1,
   "latest": true,
   "published": "2023-07-10",
   "license": "CC0",
   "bids_version": "1.2.0",
   "modalities": [
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 29060,29090p targets/openneuro.json
cat > docs/pilot-notes/moradi-2023-01.md <<'E'
# moradi-2023, Moradi et al. 2023

Fourteen claims reproduced on the dataset, 11 partially and three not
reproduced; none is blocked. Thirteen outcomes rest on an assumption: the 12 on
spikes, on the version, settings and peak detector of the Tridesclous sorter,
which the paper does not give in full, with `fig5-isi-es-similar` also on taking
pairs of units as the sample, and `fig3b-gamma-phase`, on averaging the phase
over channels. Ten are marked seed sensitive. Both verification rounds agreed
with all 28 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 1.0.0. The paper, Moradi, van den Berg,
Mirjebreili, Kosten, Verhoye, Amiri and Keliris, "Early classification of
Alzheimer's disease phenotype based on hippocampal electrophysiology in the
TgF344-AD rat model" (iScience 26, 107454), records the hippocampus of
6-month-old transgenic (TG) and wild-type (WT) rats on a linear track, and
reports that TG rats have less slow and fast gamma power and weaker theta-gamma
coupling, that a random forest on band power classifies 94.44% of sessions
correctly, that of three spike-train distances the van Rossum distance
classifies best, and that stacking both models gives 100%. The claims were
written from the full text, the supplement and the authors' code, without
Figures 1 to 8. Every claim could be tested, those on field potentials on the
paper's 18 sessions (11 TG from 5 rats, 7 WT from 3), but those on spikes only
on a new sorting, as the spike trains are not deposited. Gamma power is lower in
TG (slow 0.080 against 0.159, p = 0.00025; fast 0.025 against 0.058, p =
0.000063), and both claims are partial because the WT means are above the
paper's 0.13 and 0.048 by more than its SEM. Coupling is lower in TG for both
bands (p = 0.0028 for fast and 0.0012 for slow gamma), partial because the TG
means fall below tolerance. Delta power, which the paper finds not to differ (p
= 0.069), differs here at p = 0.044, a result at the threshold that becomes
0.104 with the median over channels. The random forest gives 94.44% with all four
bands, the paper's value, though the one session in error is WT where the paper
has a TG one, and 83.3% with whole rats left out. The sorting keeps 18 TG and 6
WT units against 29 and 18, so `methods-unit-counts` is not reproduced, and in
`fig7c-wt-accuracy` the SVM reaches 0% to 33.3% in WT against 100%. The record
calls all outcomes on spikes weak evidence, those reproduced included: 12 of the
24 units have more than 10% of their intervals under 2 ms, two units that fire
at 162 and 151 Hz are probably noise, and most of these outcomes change with the
sorter's seed. The stacked model reaches 90.9% when fitted and scored on the
same 11 sessions, no better than its parts, and 72.7% on sessions left out,
which is what answering TG every time gives. Round 1 found that the peak
detector was not the global one the Methods name, that probable noise units and
the separate PCA for each genotype may drive the van Rossum results, and that
the sort of one session was reused for every seed; in reply the global detector
was run on every session and seed, runs without the suspect units were added,
and the sorter, found not to repeat under a fixed seed, was kept to one process
and all spike numbers were made again. Round 2 found that crashes of the sorter
were part of the reason the global detector left too few units, and several
sentences the outputs did not support; the crash was traced to a fault in
Tridesclous and worked around, which left the adopted units unchanged, and the
sentences were corrected. Three questions went to a reader in
`questions/moradi-2023.yaml`, on the detector, the range of k and the averaging
over channels. The notebook ran in 41 minutes at first and 45 at the end; two
full runs of the first revision failed, one on a bug in handling sort errors and
one most likely from lack of memory, both fixed. An early test script saved one
recording to temporary disk against the no-download rule, and the file was
deleted.

In all three recordings of sub-07 (the paper's TG3) 7 of the 14 brain channels
have an SD above 1 mV (up to 8.5 mV), where no channel of any other recording is
above 0.65 mV, and in ses-1 one channel is at the converter's limit for 14.7% of
the samples; nothing in the files marks them, and the sorter finds no units in
ses-2 and ses-3 (major). In sub-06 ses-2 (TG2_D2) two hippocampal channels
become noisy about 360 s and 1020 s into the recording, after which the sorter
puts about 5000 events per s in its units against 41 to 53 before, also unmarked
(major). The files do not describe the channels: description and status are n/a
for all, there is no electrodes file or README, the three channels outside the
hippocampus and the depth order are known only from the authors' code, and
neither the link from subjects to the paper's rats, which the durations in Table
S1 recover, nor the two recordings the paper excluded are given (major). The
other findings on the data are minor. `channels.tsv` is not valid UTF-8, gives
uV where the values are in mV and lacks one of the 17 signals. Day 2 of sub-05
to sub-08 is four days after day 1, where the paper says consecutive days. No
positions, events or spike trains are deposited, though each session has a video
that no table names. In the paper, the PCA behind the spike features is fitted
to each genotype apart, so the genotype enters the features before any
classifier is trained: with genotypes dealt at random the random forest still
averages about 87% on the van Rossum distance (time constant 0.05 s or 10 s),
near the 91.70% of Table 1, and with one PCA for all units it gives 65% or less,
below the 72.7% of answering TG every time. The total accuracy on spikes is
80.23% in the Results and 91.70% in Table 1, the latter above both genotype
accuracies beside it, and the Methods give the unit counts of WT and TG the
wrong way round against Table S1. The code saves the absolute value of the
modulation index where the Methods define a signed one, and the printed means
match the absolute value; it also departs from Data S2 in the van Rossum and
event synchronization distances, and `Spike_sorting.ipynb` names no detector.
Its 0.1 to 300 Hz filter diverges in all 20 recordings in SciPy, so second-order
sections were used, and MATLAB was not available to test. The questions put to
the paper's authors are which version, detector and settings of Tridesclous were
used and whether the spike trains can be deposited, the unit of the van Rossum
time constant of 0.05, how the phase in Figure 3B was obtained and from which
rats, whether the stacked model was tested on sessions left out, which sessions
and k gave Figure S5, whether the ISI and event synchronization distances were
tested, on pairs or on units, and whether the band powers come from finite
signals and change with second-order sections.

The author's points on the protocol: it takes every seed from the claim, but the
criteria fix the random forest's state at 0, which was used for the outcome with
the protocol's five seeds for the spread; it does not cover several claims that
share one sorting or one set of forests, and the seeds of `methods-unit-counts`
and `fig7a-vrd-best-isi-worst` were shared; it does not cover software that
varies under a fixed seed, as Tridesclous did; it is unclear whether unstated
sorter settings mean blocked or assumed, and assumed was chosen because the
Methods fix part of the configuration; the rule against downloading files meets
a sorter that must write working files, which go to a temporary folder that is
deleted; the lock step defaults to a newer Python than the sorter can use, and
3.10 was set in `entry.yaml` first; and correcting one sentence in the notebook
forces a full re-run of 41 minutes, which fits poorly with the finish time.
E
cat > summaries/moradi-2023-01.md <<'E'
The paper's main field-potential findings largely held up in this data, while its spike-based findings could not be firmly tested. Hippocampal gamma power and theta-gamma coupling were lower in the Alzheimer's model rats, though some group means differed from the printed ones, and band power classified 94% of sessions correctly, as reported. Delta power, reported as not different, fell just past the significance threshold. The van Rossum spike-train distance often classified best, but this is weak evidence, because the spike trains are not deposited and a new sorting kept about half the paper's units. The perfect accuracy reported for combining both signals did not hold on left-out sessions (73%), and the paper does not say how that model was tested.
E
wc -w summaries/moradi-2023-01.md; wc docs/pilot-notes/moradi-2023-01.md
grep -nE "—|–|\brather\b|\*\*" docs/pilot-notes/moradi-2023-01.md summaries/moradi-2023-01.md; awk 'length>80' docs/pilot-notes/moradi-2023-01.md
git status --short docs summaries attempts claims entries
```

```
"events": 0,
   "derivatives": [],
   "layout": {
    "CHANGES": {
     "files": 1,
     "size": 38
    },
    "channels.tsv": {
     "files": 20,
     "size": 17540
    },
    "dataset_description.json": {
     "files": 1,
     "size": 674
    },
    "eeg.edf": {
     "files": 20,
     "size": 10672997282
    },
    "eeg.json": {
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
def f(o):
    if isinstance(o,dict):
        if o.get('id')=='ds004598': print('catalystneuro =',o.get('catalystneuro','absent'))
        for v in o.values(): f(v)
    elif isinstance(o,list):
        for v in o: f(v)
f(json.load(open('targets/openneuro.json')))
p='docs/pilot-notes/moradi-2023-01.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("""0.069), differs here at p = 0.044, a result at the threshold that becomes
0.104 with the median over channels. The random forest gives 94.44% with all four
bands, the paper's value,""","""0.069), is lower in TG here at p = 0.044, a result at the threshold that becomes
0.104 with the median over channels. The random forest gives 94.44% with all
four bands, the paper's value,""")
r("Its 0.1 to 300 Hz filter diverges in all 20 recordings in SciPy, so second-order\nsections were used,","The code's 0.1 to 300 Hz filter diverges in all 20 recordings in SciPy, so\nsecond-order sections were used,")
open(p,'w').write(s)
p='summaries/moradi-2023-01.md'; s=open(p).read()
r("Delta power, reported as not different, fell just past the significance threshold.","Delta power, reported as unchanged, was marginally lower.")
open(p,'w').write(s)
E
awk 'length>80' docs/pilot-notes/moradi-2023-01.md; wc -w summaries/moradi-2023-01.md
cat docs/pilot-notes/moradi-2023-01.md summaries/moradi-2023-01.md
```

```
catalystneuro = []
= 0.069), is lower in TG here at p = 0.044, a result at the threshold that becomes
four bands, the paper's value, though the one session in error is WT where the paper
second-order sections were used, and MATLAB was not available to test. The questions put to
116 summaries/moradi-2023-01.md
# moradi-2023, Moradi et al. 2023

Fourteen claims reproduced on the dataset, 11 partially and three not
reproduced; none is blocked. Thirteen outcomes rest on an assumption: the 12 on
spikes, on the version, settings and peak detector of the Tridesclous sorter,
which the paper does not give in full, with `fig5-isi-es-similar` also on taking
pairs of units as the sample, and `fig3b-gamma-phase`, on averaging the phase
over channels. Ten are marked seed sensitive. Both verification rounds agreed
with all 28 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 1.0.0. The paper, Moradi, van den Berg,
Mirjebreili, Kosten, Verhoye, Amiri and Keliris, "Early classification of
Alzheimer's disease phenotype based on hippocampal electrophysiology in the
TgF344-AD rat model" (iScience 26, 107454), records the hippocampus of
6-month-old transgenic (TG) and wild-type (WT) rats on a linear track, and
reports that TG rats have less slow and fast gamma power and weaker theta-gamma
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/moradi-2023-01.md'
b=open(p).read().strip().split('\n\n')
open(p,'w').write('\n\n'.join([b[0]]+[textwrap.fill(' '.join(x.split()),80,break_on_hyphens=False,break_long_words=False) for x in b[1:]])+'\n')
E
awk 'length>80' docs/pilot-notes/moradi-2023-01.md; grep -c '^$' docs/pilot-notes/moradi-2023-01.md; git status --short docs summaries attempts claims entries targets
```

```
3
?? docs/pilot-notes/moradi-2023-01.md
?? summaries/moradi-2023-01.md
```

**Agent**

I wrote the notes in `docs/pilot-notes/moradi-2023-01.md` and the summary in `summaries/moradi-2023-01.md`, and changed no other file. `ds004598` has no entry in `targets/dandisets.json`. Its entry is in `targets/openneuro.json`, where the `catalystneuro` field is empty, so the notes do not mention a conversion.

# moradi-2023, Moradi et al. 2023

Fourteen claims reproduced on the dataset, 11 partially and three not reproduced; none is blocked. Thirteen outcomes rest on an assumption: the 12 on spikes, on the version, settings and peak detector of the Tridesclous sorter, which the paper does not give in full, with `fig5-isi-es-similar` also on taking pairs of units as the sample, and `fig3b-gamma-phase`, on averaging the phase over channels. Ten are marked seed sensitive. Both verification rounds agreed with all 28 outcomes and nothing was proposed after the second, so there was no third round. It pins version 1.0.0. The paper, Moradi, van den Berg, Mirjebreili, Kosten, Verhoye, Amiri and Keliris, "Early classification of Alzheimer's disease phenotype based on hippocampal electrophysiology in the TgF344-AD rat model" (iScience 26, 107454), records the hippocampus of 6-month-old transgenic (TG) and wild-type (WT) rats on a linear track, and reports that TG rats have less slow and fast gamma power and weaker theta-gamma coupling, that a random forest on band power classifies 94.44% of sessions correctly, that of three spike-train distances the van Rossum distance classifies best, and that stacking both models gives 100%. The claims were written from the full text, the supplement and the authors' code, without Figures 1 to 8. Every claim could be tested, those on field potentials on the paper's 18 sessions (11 TG from 5 rats, 7 WT from 3), but those on spikes only on a new sorting, as the spike trains are not deposited. Gamma power is lower in TG (slow 0.080 against 0.159, p = 0.00025; fast 0.025 against 0.058, p = 0.000063), and both claims are partial because the WT means are above the paper's 0.13 and 0.048 by more than its SEM. Coupling is lower in TG for both bands (p = 0.0028 for fast and 0.0012 for slow gamma), partial because the TG means fall below tolerance. Delta power, which the paper finds not to differ (p = 0.069), is lower in TG here at p = 0.044, a result at the threshold that becomes 0.104 with the median over channels. The random forest gives 94.44% with all four bands, the paper's value, though the one session in error is WT where the paper has a TG one, and 83.3% with whole rats left out. The sorting keeps 18 TG and 6 WT units against 29 and 18, so `methods-unit-counts` is not reproduced, and in `fig7c-wt-accuracy` the SVM reaches 0% to 33.3% in WT against 100%. The record calls all outcomes on spikes weak evidence, those reproduced included: 12 of the 24 units have more than 10% of their intervals under 2 ms, two units that fire at 162 and 151 Hz are probably noise, and most of these outcomes change with the sorter's seed. The stacked model reaches 90.9% when fitted and scored on the same 11 sessions, no better than its parts, and 72.7% on sessions left out, which is what answering TG every time gives. Round 1 found that the peak detector was not the global one the Methods name, that probable noise units and the separate PCA for each genotype may drive the van Rossum results, and that the sort of one session was reused for every seed; in reply the global detector was run on every session and seed, runs without the suspect units were added, and the sorter, found not to repeat under a fixed seed, was kept to one process and all spike numbers were made again. Round 2 found that crashes of the sorter were part of the reason the global detector left too few units, and several sentences the outputs did not support; the crash was traced to a fault in Tridesclous and worked around, which left the adopted units unchanged, and the sentences were corrected. Three questions went to a reader in `questions/moradi-2023.yaml`, on the detector, the range of k and the averaging over channels. The notebook ran in 41 minutes at first and 45 at the end; two full runs of the first revision failed, one on a bug in handling sort errors and one most likely from lack of memory, both fixed. An early test script saved one recording to temporary disk against the no-download rule, and the file was deleted.

In all three recordings of sub-07 (the paper's TG3) 7 of the 14 brain channels have an SD above 1 mV (up to 8.5 mV), where no channel of any other recording is above 0.65 mV, and in ses-1 one channel is at the converter's limit for 14.7% of the samples; nothing in the files marks them, and the sorter finds no units in ses-2 and ses-3 (major). In sub-06 ses-2 (TG2_D2) two hippocampal channels become noisy about 360 s and 1020 s into the recording, after which the sorter puts about 5000 events per s in its units against 41 to 53 before, also unmarked (major). The files do not describe the channels: description and status are n/a for all, there is no electrodes file or README, the three channels outside the hippocampus and the depth order are known only from the authors' code, and neither the link from subjects to the paper's rats, which the durations in Table S1 recover, nor the two recordings the paper excluded are given (major). The other findings on the data are minor. `channels.tsv` is not valid UTF-8, gives uV where the values are in mV and lacks one of the 17 signals. Day 2 of sub-05 to sub-08 is four days after day 1, where the paper says consecutive days. No positions, events or spike trains are deposited, though each session has a video that no table names. In the paper, the PCA behind the spike features is fitted to each genotype apart, so the genotype enters the features before any classifier is trained: with genotypes dealt at random the random forest still averages about 87% on the van Rossum distance (time constant 0.05 s or 10 s), near the 91.70% of Table 1, and with one PCA for all units it gives 65% or less, below the 72.7% of answering TG every time. The total accuracy on spikes is 80.23% in the Results and 91.70% in Table 1, the latter above both genotype accuracies beside it, and the Methods give the unit counts of WT and TG the wrong way round against Table S1. The code saves the absolute value of the modulation index where the Methods define a signed one, and the printed means match the absolute value; it also departs from Data S2 in the van Rossum and event synchronization distances, and `Spike_sorting.ipynb` names no detector. The code's 0.1 to 300 Hz filter diverges in all 20 recordings in SciPy, so second-order sections were used, and MATLAB was not available to test. The questions put to the paper's authors are which version, detector and settings of Tridesclous were used and whether the spike trains can be deposited, the unit of the van Rossum time constant of 0.05, how the phase in Figure 3B was obtained and from which rats, whether the stacked model was tested on sessions left out, which sessions and k gave Figure S5, whether the ISI and event synchronization distances were tested, on pairs or on units, and whether the band powers come from finite signals and change with second-order sections.

The author's points on the protocol: it takes every seed from the claim, but the criteria fix the random forest's state at 0, which was used for the outcome with the protocol's five seeds for the spread; it does not cover several claims that share one sorting or one set of forests, and the seeds of `methods-unit-counts` and `fig7a-vrd-best-isi-worst` were shared; it does not cover software that varies under a fixed seed, as Tridesclous did; it is unclear whether unstated sorter settings mean blocked or assumed, and assumed was chosen because the Methods fix part of the configuration; the rule against downloading files meets a sorter that must write working files, which go to a temporary folder that is deleted; the lock step defaults to a newer Python than the sorter can use, and 3.10 was set in `entry.yaml` first; and correcting one sentence in the notebook forces a full re-run of 41 minutes, which fits poorly with the finish time.

**Summary**

The paper's main field-potential findings largely held up in this data, while its spike-based findings could not be firmly tested. Hippocampal gamma power and theta-gamma coupling were lower in the Alzheimer's model rats, though some group means differed from the printed ones, and band power classified 94% of sessions correctly, as reported. Delta power, reported as unchanged, was marginally lower. The van Rossum spike-train distance often classified best, but this is weak evidence, because the spike trains are not deposited and a new sorting kept about half the paper's units. The perfect accuracy reported for combining both signals did not hold on left-out sessions (73%), and the paper does not say how that model was tested.

## End of run

14 turns, 2 minutes, $1.22 at API prices, result: success.
