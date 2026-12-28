# boran-2019 · author-revise-2 · run 52260201967

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/boran-2019/verifier-2-report.md; ls -la entries/boran-2019 entries/boran-2019/* transcripts/boran-2019 paper questions 2>/dev/null | head -80
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Mon Dec 28 09:04:45 UTC 2026
# Verifier report, round 2: boran-2019-01

I read the saved outputs, the record, the claims file and the paper text. I also ran the revised helpers on synthetic data. I did not re-run any notebook. The claims file has 36 claims and the record has 36 outcomes: 18 reproduced, 10 partially reproduced, 7 not reproduced, 1 blocked.

**Main open problem.** The four dPCA outcomes (fig4a, fig4b, fig4c, figs3d) do not come from a completed run of the submitted notebook.
- The README and the record's responses say the numbers come from a development run on cached data. The final run was cut off, and cell 1 was edited afterwards.
- The dPCA notebook does not say this, and neither do the notes or deviations of those four outcomes.
- I can confirm only that the outcomes follow from the saved outputs. The notebook needs one complete run before they count as verified.

## 1. Outcomes and assumptions

I agree with all 36 stated outcomes, with these qualifications.

| Claim | Qualification |
|---|---|
| fig4a, fig4b, fig4c, figs3d | Conditional on a complete run, as above. |
| fig4b and fig4c | They rest on opposite z-score readings. fig4b is partial only with (b), and fig4c is reproduced only with (a). No single dPCA run gives both, and neither the notebook nor the record says so. |
| fig6-power-unchanged (not reproduced) | I said partially reproduced in round 1. The criterion has no partial outcome, so I accept the author's reading. It fails by one subject. |
| fig5-subject1-plv (partial) | The criterion gives "partial" when the Pz parts hold and Fz fails. Under the adopted averaged tapers, a Pz part (the maximal pair) fails. Only per-taper PLV meets the partial rule literally, and the record should say so. |
[... 150 more lines not kept]
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/87b5d993-79fd-419d-92f9-c8b1951fc0b4/tool-results/b7dk3lqpz.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-14`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-14`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](pilot-notes.md)); the reasons for the rules are there.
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
[... 628 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/boran-2019/README.md entries/boran-2019/entry.yaml questions/boran-2019.yaml; ls attempts | grep boran; ls attempts/*boran-2019* ; ls ~/data data 2>/dev/null | head; nproc; free -g; df -h .; env | grep -i -E 'data|cache|dir' | head -20
```

```
# Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019) from dandiset 000574

Tests the findings of [Boran et al. (2019)](https://doi.org/10.1126/sciadv.aav3687) on
[DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), which holds the trials,
sorted units, scalp EEG, macroelectrode iEEG and microwire LFP of nine epilepsy patients doing a
modified Sternberg task (37 sessions, 8 s stored per trial).

| Claim | Outcome |
|---|---|
| Behavior: accuracy by set size, capacity, RT and workload, RT of errors (4 claims) | Reproduced |
| Electrode labels match the G-Node deposit (link) | Reproduced |
| 1526 neurons, 676 / 449 / 401 by region, 51 per session | Partially reproduced |
| Spike sorting quality | Partially reproduced |
| Hippocampal maintenance neurons (Fig. 2B) and their load dependence (Fig. 2C) | Reproduced |
| Entorhinal probe neurons (Fig. 3E); probe-aligned peaks above button-aligned | Reproduced |
| Few probe neurons task specific | Partially reproduced |
| dPCA variance and set-size angles (Fig. 4A) | Not reproduced |
| Speed lowest in maintenance (Fig. 4B) | Partially reproduced (under one reading) |
| Distance largest in maintenance (Fig. 4C); hippocampal loadings (fig. S3d) | Reproduced |
| Encoding decodes later correctness (Fig. 4D) | Not reproduced |
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -150; grep -rl "boran-2019" --include=*.yaml --include=*.json --include=*.md . | head -20
```

```
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
tied to the data:

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la executed/boran-2019 executed/boran-2019/*; cat executed/boran-2019/.clean-run.json executed/boran-2019/result.json | head -c 5000; wc attempts/boran-2019-01.yaml; sed -n 150,700p tools/entry.py | grep -n "def \|timeout\|output-dir\|fresh\|only" | head -60
```

```
-rw-r--r-- 1 runner runner 254502 Dec 28 07:40 executed/boran-2019/reproduce_boran_2019.ipynb
-rw-r--r-- 1 runner runner  47364 Dec 28 08:06 executed/boran-2019/reproduce_boran_2019_decoding.ipynb
-rw-r--r-- 1 runner runner  78711 Dec 28 08:26 executed/boran-2019/reproduce_boran_2019_dpca.ipynb
-rw-r--r-- 1 runner runner  68779 Dec 28 08:28 executed/boran-2019/reproduce_boran_2019_plv.ipynb
-rw-r--r-- 1 runner runner  32309 Dec 28 08:37 executed/boran-2019/reproduce_boran_2019_sfc.ipynb
-rw-r--r-- 1 runner runner    612 Dec 28 08:37 executed/boran-2019/result.json

executed/boran-2019:
total 500
drwxr-xr-x 3 runner runner   4096 Dec 28 08:37 .
drwxr-xr-x 3 runner runner   4096 Dec 28 09:04 ..
-rw-r--r-- 1 runner runner   1010 Dec 28 08:37 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 28 07:26 .venv
-rw-r--r-- 1 runner runner 254502 Dec 28 07:40 reproduce_boran_2019.ipynb
-rw-r--r-- 1 runner runner  47364 Dec 28 08:06 reproduce_boran_2019_decoding.ipynb
-rw-r--r-- 1 runner runner  78711 Dec 28 08:26 reproduce_boran_2019_dpca.ipynb
-rw-r--r-- 1 runner runner  68779 Dec 28 08:28 reproduce_boran_2019_plv.ipynb
-rw-r--r-- 1 runner runner  32309 Dec 28 08:37 reproduce_boran_2019_sfc.ipynb
-rw-r--r-- 1 runner runner    612 Dec 28 08:37 result.json
{
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/boran-2019-01.yaml | head -c 60000 > $TMPDIR/a1; wc -c attempts/boran-2019-01.yaml; git diff --stat | tail -1; git log --oneline | head -3
```

```
80238 attempts/boran-2019-01.yaml
 41 files changed, 7004 insertions(+), 769 deletions(-)
5279d597 Agent run on boran-2019: verifier-2 (success)
```

**Agent calls Bash**

```bash
cat transcripts/boran-2019/author-revise-1-report.md; python - <<'E'
import nbformat
nb=nbformat.read('entries/boran-2019/reproduce_boran_2019_dpca.ipynb',4)
for i,c in enumerate(nb.cells): print('=====',i,c.cell_type,c.metadata.get('tags'));print(c.source)
E
```

```
The round-1 revision is written, but **the dPCA notebook has not completed a full run through `tools/entry.py`**. `tools/entry.py check` gives 0 errors, and nothing is committed or running.

**The run**
- **What happened:** `entry.py all` hit my time cap while in the dPCA notebook, after the main and decoding notebooks had finished. I ran the PLV and SFC notebooks separately with the same command it uses, and both finished.
- **Comparison:** those four notebooks match the numbers in the conclusions. The one difference is a cluster at P = 0.04995 in a side table, now excluded by rounding; no conclusion uses it.
- **dPCA cause:** its parallel workers each started several threads. In a small timing test, one thread per worker took 8 s, and the default had not finished after 100 s. The first cell now sets one thread.
- **What the dPCA conclusions rest on:** the numbers for Fig. 4A to 4C and fig. S3d come from a development run on cached data. A shortened run gave the same speed pattern for the added kernels. The README and the record's responses for these four claims say this.
- **Still to do:** `entry.py all` needs another run. `executed/` has no current dPCA copy and still holds an old `result.json` and regions_b copy. I did not build the handover folder.

**Outcomes**
- **Changed:** only `neurons-recorded`, from not reproduced to partially reproduced. The G-Node deposit holds 39 units that the dandiset lacks. With those, and fusiform units counted as entorhinal, the paper's counts come out exactly.
- **Kept, with the disagreement recorded:** `fig6-power-unchanged-individual-band` stays not reproduced; the verifier would say partially.
- **Fig. 4B:** still partially reproduced, but it now rests on an assumed kernel and one of the two z-score readings.

**Corrected and added**
- **Corrections:** dPCA smoothing at the trial edges, the spike-field coherence calculation, and the regularization choice for dPCA.
- **New analyses:** a PLV notebook covering the method details
[... 269 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py hash entries/boran-2019; date -u -d @1798447080
cat > $TMPDIR/show.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4); sel=set(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else None; mode=sys.argv[2]
for i,c in enumerate(nb.cells):
    if sel and i not in sel: continue
    print('=====',i,c.cell_type,c.metadata.get('tags'))
    if c.cell_type=='markdown' or 's' in mode: print(c.source)
    if c.cell_type=='code' and 'o' in mode:
        print('--- out')
        for o in c.outputs: print(o.get('text') or o.get('data',{}).get('text/plain',''))
E
python $TMPDIR/show.py executed/boran-2019/reproduce_boran_2019_dpca.ipynb o 1,2,3,4,6,7,9,10,13,17
```

**Agent calls Bash**

```bash
sed -n 1,520p attempts/boran-2019-01.yaml
```

```
<persisted-output>
Output too large (43.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/87b5d993-79fd-419d-92f9-c8b1951fc0b4/tool-results/blf500hb8.txt

Preview (first 2KB):
77032498915e8d94ca4d7a5479323af77b10a3443df0e069f502d53081252dc4
Mon Dec 28 08:38:00 UTC 2026
===== 1 code ['setup']
--- out
===== 2 code ['load']
--- out
37 assets read at version 0.250815.1108 ; G-Node contacts 502

===== 3 code ['sanity']
--- out
tip contacts flagged as manually entered in the G-Node deposit:
subject label                                     gin_location
     01  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
     05  PHR1                          Hipp, Right Hippocampus
     07  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
     09  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
[... 19 more lines not kept]
```

```
<persisted-output>
Output too large (29.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/87b5d993-79fd-419d-92f9-c8b1951fc0b4/tool-results/b9zqn4i95.txt

Preview (first 2KB):
schema_version: 3
id: boran-2019-01
datasets:
- archive: dandi
  id: '000574'
  version: 0.250815.1108
  doi: 10.48324/dandi.000574/0.250815.1108
  relation: primary
paper: doi:10.1126/sciadv.aav3687
date: '2026-10-30'
entry: boran-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,1349p attempts/boran-2019-01.yaml
```

```
<persisted-output>
Output too large (48.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/87b5d993-79fd-419d-92f9-c8b1951fc0b4/tool-results/bvnhrjnle.txt

Preview (first 2KB):
- claim: figs3d-hippocampus-loadings
  outcome: reproduced
  notebook: reproduce_boran_2019_dpca.ipynb
  output: claim:figs3d-hippocampus-loadings
  notes: >-
    For dPC2, a set-size component, the hippocampal top-200 loadings exceed the entorhinal and the amygdalar
    ones at all 200 ranks under every loading and both readings of the regions (Wilcoxon P = 1.4e-34 against
    entorhinal cortex). For dPC3, a time component, hippocampus is above entorhinal cortex at 158 of 200
    ranks (absolute loading, P = 3e-14) under reading (a) and at 77 under reading (b), and above amygdala
    at all. The exception the statement mentions, entorhinal neurons highest at the first three ranks,
    appears at ranks 2 and 3 for the absolute loadings of dPC3, not for the set-size components; the criterion
    does not judge it.
  deviations:
  - The dPCA of fig4a (z-score a, no regularization).
  - >-
    Regions of units from the tip contact of each unit's electrode, as the amended neurons-recorded criterion
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/boran-2019-01.yaml",
 "limit": 560
}
```

```
1	schema_version: 3
2	id: boran-2019-01
3	datasets:
4	- archive: dandi
5	  id: '000574'
6	  version: 0.250815.1108
7	  doi: 10.48324/dandi.000574/0.250815.1108
8	  relation: primary
9	paper: doi:10.1126/sciadv.aav3687
10	date: '2026-10-30'
11	entry: boran-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-12
20	  runner:
[... 540 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/boran-2019-01.yaml",
 "offset": 561,
 "limit": 420
}
```

```
561	- claim: fig5-subject1-hippocampal-power-workload
562	  outcome: reproduced
563	  notebook: reproduce_boran_2019.ipynb
564	  output: claim:fig5-subject1-hippocampal-power-workload
565	  notes: >-
566	    In subject 1 the left posterior hippocampal channel (PHL, the hippocampal channel of the maximal pair)
567	    has higher fixation-normalized power for set size 8 in 7.5 to 9.5 Hz (P = 0.033, correct trials, 4
568	    to 30 Hz) and 7.5 to 10 Hz with all trials (P = 0.010). With correct trials and 1 to 40 Hz the P of
569	    the same cluster is 0.061 and, in a second run, 0.046. Without normalization it is significant only
570	    with all trials and 4 to 30 Hz (P = 0.047).
571	  deviations:
572	  - >-
573	    Scalp EEG re-referenced here to the averaged mastoids (Methods, Recording setup); the deposited EEG
574	    is not re-referenced although its electrodes table says it is. iEEG decimated from 2 kHz to 200 Hz
575	    with a zero-phase filter before the spectra (standard choice; it cannot change spectra below 40 Hz).
576	    Trials pooled over each subject's sessions, artifact-marked trials left out.
577	  - >-
578	    Fixation power from the 1 s fixation epoch (3 tapers, +/- 2 Hz), interpolated to 0.5 Hz bins, per
579	    trial (standard choice; the legend says normalized to fixation).
580	  - The 49 trials of subject 8 session 5, whose EEG and iEEG hold only zeros, are left out.
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/boran-2019-01.yaml",
 "offset": 981
}
```

```
981	  statement: >-
982	    In the ttl_stage table the Probe stage of each trial carries the next trial's number, and seven files
983	    have no ttl_stage table at all.
984	- kind: metadata_error
985	  statement: >-
986	    The EEG and iEEG series are labelled volts but hold values of about +/- 150 and +/- 240 (1st to 99th
987	    percentile), consistent with microvolts.
988	- kind: metadata_error
989	  statement: >-
990	    The electrodes table gives the EEG reference as averaged mastoid channels, but A1 + A2 is not zero
991	    (its SD is 1.8 to 13.7 times that of A1 - A2 across subjects), so the deposited EEG is not re-referenced
992	    to the mastoids.
993	- kind: metadata_insufficient
994	  statement: >-
995	    Electrode coordinates are in a frame with +x posterior, +y inferior and +z right, not MNI as the paper
996	    uses, and the scalp electrode positions are template positions on a sphere; converting to MNI y needs
997	    an assumption.
998	- kind: metadata_error
999	  statement: >-
1000	    The subject description of subject 1 lists AHR among the seizure onset zone electrodes, but subject
[... 350 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/87b5d993-79fd-419d-92f9-c8b1951fc0b4/tool-results/blf500hb8.txt"
}
```

```
1	77032498915e8d94ca4d7a5479323af77b10a3443df0e069f502d53081252dc4
2	Mon Dec 28 08:38:00 UTC 2026
3	===== 1 code ['setup']
4	--- out
5	===== 2 code ['load']
6	--- out
7	37 assets read at version 0.250815.1108 ; G-Node contacts 502
8	
9	===== 3 code ['sanity']
10	--- out
11	tip contacts flagged as manually entered in the G-Node deposit:
12	subject label                                     gin_location
13	     01  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
14	     05  PHR1                          Hipp, Right Hippocampus
15	     07  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
16	     09  PHL1 Hipp, Left Hippocampus cHipp, caudal hippocampus
17	their location in the dandiset: {'01 PHL1': 'Hipp, Left Hippocampus cHipp, caudal hippocampus', '05 PHR1': 'Hipp, Right Hippocampus', '07 PHL1': 'Hipp, Left Hippocampus cHipp, caudal hippocampus', '09 PHL1': 'Hipp, Left Hippocampus cHipp, caudal hippocampus'}
18	
19	===== 4 code ['prep']
20	--- out
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/boran-2019; python $TMPDIR/show.py reproduce_boran_2019_plv.ipynb so > $TMPDIR/plv.txt; python $TMPDIR/show.py reproduce_boran_2019.ipynb so > $TMPDIR/main.txt;python $TMPDIR/show.py reproduce_boran_2019_sfc.ipynb so > $TMPDIR/sfc.txt; python $TMPDIR/show.py reproduce_boran_2019_decoding.ipynb so > $TMPDIR/dec.txt; wc $TMPDIR/*.txt; cd ../..; grep -n "^=====" $TMPDIR/main.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/plv.txt"
}
```

```
506   4232  32577 /tmp/claude-1001/dec.txt
  2731  26302 200165 /tmp/claude-1001/main.txt
   619   7577  55418 /tmp/claude-1001/plv.txt
   282   3452  25099 /tmp/claude-1001/sfc.txt
  4138  41563 313259 total
1:===== 0 markdown None
32:===== 1 markdown None
73:===== 2 code ['setup']
86:===== 3 code ['load']
93:===== 4 markdown None
98:===== 5 code ['sanity']
174:===== 6 code ['sanity']
231:===== 7 code ['sanity']
309:===== 8 code ['sanity']
361:===== 9 markdown None
378:===== 10 code ['claim:electrode-labels-gin']
416:===== 11 markdown None
418:===== 12 markdown None
432:===== 13 code ['claim:behavior-accuracy-set-size']
487:===== 14 markdown None
[... 78 more lines not kept]
```

```
1	===== 0 markdown None
2	# Phase locking under every open detail, Boran et al. (2019), dandiset 000574
3	
4	Fourth notebook of the entry. The first notebook tests the phase locking (PLV) claims with one set of
5	choices (its adopted reading); this one reruns them over the choices the paper leaves open, together:
6	
7	- Tapers: the cross-spectrum of a trial averaged over tapers and then normalized ("average", as in
8	  FieldTrip's `ft_connectivityanalysis`, adopted), or each taper normalized on its own ("per taper").
9	- Hippocampal channels: electrodes named AH or PH with contacts 1 and 2 (adopted; 31 channels), the
10	  same with subject 8's AHL from contacts 1 and 3 (32), or every electrode whose contact 1 is labelled
11	  hippocampus (36). The paper has 34.
12	- Trials (correct, or all without artifacts) and frequency range (4 to 30 Hz, or 1 to 40 Hz), as in the claims file.
13	- Individual band: the run of significant PLV bins around the peak (claims file, from the Results, "we used
14	  the frequency bins of significant PLV to define an individual frequency band"), or the workload band inside
15	  it, because the Methods (Phase-locking value) give that name to the band where the PLV differs between
16	  set sizes ("The edges of this individual frequency band ... are presented in table S1, and further
17	  analysis focused on this individual frequency band").
18	
19	It also gives the tip label of every depth electrode, the rate at which the tests are passed without
20	any phase locking, and the tests at the paper's own electrode pairs (table S1). Dataset version
[... 600 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/boran-2019; python $TMPDIR/show.py reproduce_boran_2019.ipynb x 2>/dev/null | head -c 200; python - <<'E'
import nbformat
nb=nbformat.read('reproduce_boran_2019.ipynb',4)
for i,c in enumerate(nb.cells):
    if c.cell_type=='markdown' and (c.source.startswith('**Result') or i in (0,1,55,91,92) ): print('==',i);print(c.source)
E
```

```
===== 0 markdown None
# Reproducing Boran et al. (2019) from dandiset 000574

Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
hippocampal neural firing and == 0
# Reproducing Boran et al. (2019) from dandiset 000574

Paper: Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), "Persistent
hippocampal neural firing and hippocampal-cortical coupling predict verbal working memory
load", Science Advances 5, eaav3687, doi:10.1126/sciadv.aav3687.

Dataset: [DANDI:000574](https://dandiarchive.org/dandiset/000574/0.250815.1108), version
0.250815.1108 (doi:10.48324/dandi.000574/0.250815.1108). The paper cites no version of the
dandiset (it predates it and points to the authors on request), so the most recent published
version is pinned. Version 0.250610.0938 holds the same 37 assets (identical asset ids). The
earlier version 0.231010.1809 held 45 files, with sessions of subjects 2, 5, 7 and 9 deposited
more than once under `obj-` names; it matches the claims file's description no better.

Claims file: `claims/boran-2019.yaml`, written from the version of record
(Europe PMC, PMC6436923) with its supplement, and the data descriptor (Boran et al. 2020,
[... 215 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 93,360p $TMPDIR/main.txt
```

```
===== 4 markdown None
## Data check

Counts by subject and session, trial fields, units and their regions, and the checks of the
description against the values.
===== 5 code ['sanity']
T = pd.concat([d["trials"].assign(subject=d["subject"], session=d["session"]) for d in D],
              ignore_index=True)
sess = pd.DataFrame([{"subject": d["subject"], "session": d["session"],
                      "start": d["meta"]["start_time"], "trials": len(d["trials"]),
                      "correct": int(d["trials"].correct.sum()),
                      "artifact": int(d["trials"].artifact.sum()), "units": len(d["units"]),
                      "eeg_ch": d["shapes"]["eeg"][1], "ieeg_ch": d["shapes"]["ieeg"][1],
                      "eeg_rate": d["shapes"]["eeg"][0] / (8 * len(d["trials"])),
                      "ieeg_rate": d["shapes"]["ieeg"][0] / (8 * len(d["trials"])),
                      "lfp_rate": d["shapes"]["lfp"][0] / (8 * len(d["trials"]))} for d in D])
print(sess.to_string())
print("\nsubjects", sess.subject.nunique(), "sessions", len(sess), "per subject",
      sess.groupby("subject").size().to_dict())
print("trials", len(T), "correct", int(T.correct.sum()), "artifact-marked", int(T.artifact.sum()))
[... 247 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 911,1034p $TMPDIR/main.txt; sed -n 1050,1140p $TMPDIR/main.txt; sed -n 1280,1396p $TMPDIR/main.txt; sed -n 1482,1556p $TMPDIR/main.txt
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/87b5d993-79fd-419d-92f9-c8b1951fc0b4/tool-results/biog3ekho.txt

Preview (first 2KB):
===== 38 code ['claim:fig2c-load-dependent-maintenance-neurons']
rng = np.random.default_rng(202)
R = 1000
res2c = {}
for k in ["paired", "unpaired"]:
    for reading in ["a_ttest", "b_cluster"]:
        obs_sel, null_s = [], []
        for i in np.where(UN["maint_" + k])[0]:
            u = units[i]
            c = u["correct"]
            g = u["set_size"][c] >= 6
            Gr = np.array([rng.permutation(g) for _ in range(R)])
            if reading == "a_ttest":
                x = win_rate(u, S.MAINT)[c][:, None]
                t_ref = S.t_groups(x, S.random_masks(int(g.sum()), len(g), 2000, rng))[:, 0]
                t0 = S.t_groups(x, g[None])[0, 0]
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/boran-2019.yaml'))
for x in c['claims']:
    if x['id'] in ('fig4a-dpca-workload-separation','fig4b-speed-lowest-maintenance','fig4c-distance-largest-maintenance','fig5-subject1-plv-hippocampus-pz','soz-plv-no-difference','fig6-power-unchanged-individual-band','fig2c-load-dependent-maintenance-neurons','fig3e-probe-neurons-entorhinal','fig6-plv-workload-eight-of-nine','sfc-maintenance-over-encoding','neurons-recorded'):
        print('##',x['id']);print(x.get('criterion'));print(x.get('expected'))
E
sed -n 2582,2632p $TMPDIR/main.txt
grep -n "ttl_stage\|zeros\|timestamps\|def gin_\|^def \|h5py" entries/boran-2019/sternberg.py
```

```
Exit code 2
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'claims/boran-2019.yaml'
===== 89 code ['claim:soz-plv-no-difference']
rng = np.random.default_rng(611)
for which, fr in READINGS:
    rows = []
    for sid, sj in SUBJ.items():
        b = PAIRS[(which, fr, sid)]
        m8, m4 = trial_mask(sj, which, (8,)), trial_mask(sj, which, (4,))
        Fi8, Fe8 = coeffs(sj, m8, I_LAST2)
        Fi4, Fe4 = coeffs(sj, m4, I_LAST2)
        FiE, FeE = coeffs(sj, m8, I_ENC)
        inb = (f40 >= b["band"][0]) & (f40 <= b["band"][1])
        for hi, h in enumerate(sj["hipp"]):
            a = lambda F, c: F[:, :, c][..., FK]
            p8 = S.plv(a(Fi8, hi), a(Fe8, b["ei"]))
            rows.append({"subject": sid, "hipp": h, "soz": sj["soz"][hi], "is_max": h == b["hipp"],
                         "inc_load": float((p8 - S.plv(a(Fi4, hi), a(Fe4, b["ei"])))[inb].max()),
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
c=yaml.safe_load(open('claims/boran-2019.yaml'))
for x in c['claims']:
    if x['id'] in ('fig4a-dpca-workload-separation','fig4b-speed-lowest-maintenance','fig4c-distance-largest-maintenance','fig5-subject1-plv-hippocampus-pz','soz-plv-no-difference','fig6-power-unchanged-individual-band','fig2c-load-dependent-maintenance-neurons','fig3e-probe-neurons-entorhinal','fig6-plv-workload-eight-of-nine','sfc-maintenance-over-encoding','neurons-recorded'):
        print('##',x['id']);print(x.get('criterion'));print(x.get('expected'))
E
grep -n "ttl_stage\|zeros\|timestamps\|^def \|h5py\|stage" entries/boran-2019/sternberg.py
```

```
## neurons-recorded
Counts of sorted units over all sessions, a unit seen in several sessions counted once per session (Results, same paragraph). The counts are exact, since they describe the deposited units; a difference is reported with its size. The region of a unit is the region assigned to the tip of its depth electrode, where the microwires protrude (Methods, Depth electrode localization; Fig. 1D legend). The Methods assign contacts to regions with the Brainnetome Atlas, verified by the neurosurgeon, and the data descriptor adds that a label outside the MTL structure was entered manually and deposits an "Anatomical label updated after visual inspection of MRI". Readings, (a) the updated anatomical label of the tip contact, (b) its Brainnetome label. The electrode name (AH and PH hippocampus, EC entorhinal cortex, A amygdala, data descriptor Table 1) names the implantation target and is shown as a variant. This region assignment holds for every claim that groups neurons by region. Open, the sessions in the per-session mean (1526 over 36 sessions is 42); readings (a) all 36 sessions, (b) sessions with at least one unit.
[{'quantity': 'neurons', 'value': 1526, 'tolerance': 0}, {'quantity': 'hippocampal neurons', 'value': 676, 'tolerance': 0}, {'quantity': 'entorhinal neurons', 'value': 449, 'tolerance': 0}, {'quantity': 'amygdala neurons', 'value': 401, 'tolerance': 0}, {'quantity': 'neurons per session, mean', 'value': 51, 'tolerance': 5.1}]
## fig2c-load-dependent-maintenance-neurons
Maintenance neurons from fig2b-maintenance-neurons-hippocampus, correct trials, maintenance -3 to 0 s. The test of load dependence is not named; readings (a) a permutation t test of per-trial maintenance rates, set size 4 against 6 and 8 (Methods, Statistics, for two distributions), (b) a cluster-based nonparametric permutation test on the firing rate over the maintenance period, 500 ms bins at 20 ms steps (Fig. 2A legend; Methods, Statistics, for firing rates), each at P < 0.05 wi
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 975,1034p $TMPDIR/main.txt; echo; sed -n 1095,1265p $TMPDIR/main.txt | cut -c1-260
```

```
amygdala           23               3 13.0435      0.786 0.0450  0.040
== maintenance neurons from the paired test, reading b_cluster, regions region_atlas_b
     region  maintenance  load_dependent     pct  null_mean      P  P_499
hippocampus          126              19 15.0794      3.930 0.0010  0.002
 entorhinal           42               2  4.7619      1.431 0.4146  0.420
   amygdala           23               3 13.0435      0.786 0.0450  0.040
== maintenance neurons from the paired test, reading b_cluster, regions region_fug
     region  maintenance  load_dependent     pct  null_mean      P  P_499
hippocampus          128              19 14.8438      4.025 0.0010  0.002
 entorhinal           46               2  4.3478      1.529 0.4535  0.474
   amygdala           23               3 13.0435      0.786 0.0450  0.040
== maintenance neurons from the paired test, reading b_cluster, regions region_bundle
     region  maintenance  load_dependent     pct  null_mean      P  P_499
hippocampus           99              16 16.1616      3.052 0.0010  0.002
 entorhinal           42               2  4.7619      1.431 0.4146  0.420
   amygdala           56               6 10.7143      1.857 0.0110  0.012

== maintenance neurons from the unpaired test, reading a_ttest, regions region_atlas
     region  maintenance  load_dependent     pct  null_mean      P  P_499
hippocampus          123              22 17.8862      3.409 0.0010  0.002
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1280,1396p $TMPDIR/main.txt; sed -n 1482,1556p $TMPDIR/main.txt; sed -n 650,726p $TMPDIR/main.txt
```

```
===== 44 code ['claim:fig3-probe-onset-not-movement']
rng = np.random.default_rng(302)


def peak_rates(u, lo, hi):
    c = u["correct"]
    cen = np.round(np.arange(lo, hi + 1e-9, 0.02), 4)
    X, _ = sliding(u, 0.2, lo, hi)
    probe_peak = X[c].mean(0).max()
    rows = []
    for s, r in zip([u["aligned"][i] for i in np.where(c)[0]], u["rt"][c]):
        rel = s - r
        v = []
        for cc in cen:
            a, b = cc - 0.1 + r, cc + 0.1 + r   # window in probe time
            v.append(np.sum((rel >= cc - 0.1) & (rel < cc + 0.1)) / 0.2 if (a >= -6 and b <= 2.0) else np.nan)
        rows.append(v)
    rows = np.array(rows)
    btn = np.nanmean(rows, 0)
    return probe_peak, np.nanmax(btn) if np.isfinite(btn).any() else np.nan, np.isfinite(rows).mean()
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/sfc.txt | cut -c1-600
```

```
===== 0 markdown None
# Spike-field coherence, Boran et al. (2019), dandiset 000574

Fifth notebook of the entry: the claim `sfc-maintenance-over-encoding`, kept apart because
it streams the microwire LFP (32 kHz). Dataset version 0.250815.1108 (see the first notebook's
header for why). It repeats the selection of maintenance neurons of the first
notebook (paired permutation t test, maintenance against fixation, correct trials) with its
own generator, in all three areas: the legend of fig. S6b counts "all maintenance neurons" (N = 94), and
the criterion names the maintenance neurons of fig2b, whose claim is on hippocampus. The hippocampal
neurons are shown as a second population. Regions are those of the tip contact of the unit's electrode (see the first notebook).
===== 1 code ['setup']
import time
import numpy as np
import pandas as pd
import sternberg as S
pd.set_option("display.width", 200)
pd.set_option("display.max_rows", 200)
--- out
===== 2 code ['load']
A = S.assets()
[... 262 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 115,300p entries/boran-2019/sternberg.py; echo -----; sed -n 685,712p entries/boran-2019/sternberg.py; sed -n 820,965p entries/boran-2019/sternberg.py; sed -n 503,560p entries/boran-2019/sternberg.py; date -u; ls -la questions/boran-2019.yaml; tail -5 .gitignore
```

```
if bundle.startswith("A"):
        return "amygdala"
    return "other"


ATLAS_REGION = {"Hipp": "hippocampus", "PhG": "entorhinal", "Amyg": "amygdala"}

# The G-Node deposit the data descriptor names (Data Records), pinned at a commit. Its NIX
# files hold, per contact, the anatomical label (the source of the dandiset's `location`) and
# a flag `iEEG_Electrode_Manual_Entry` marking labels entered by hand ("Anatomical label
# updated after visual inspection of MRI", data descriptor, Data Records). The server does not
# serve byte ranges, so a whole file is read into memory; the smallest session of each subject
# is used, since the electrodes of a subject are the same in all its sessions.
# The server answers 404 for any path that names a commit (seen 2026-12-27), so the files are
# read from `master`, after a check that `master` is still at the pinned commit (_gin_check).
GIN_REPO = "https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM"
GIN_COMMIT = "0b27b34ecd0da217e4403bdd080b4a0d78f155fd"
GIN = GIN_REPO + "/raw/master/data_nix/"
GIN_SESSIONS = {1: 4, 2: 7, 3: 3, 4: 2, 5: 3, 6: 7, 7: 4, 8: 5, 9: 2}

[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 577,860p <(python tools/entry.py -h >/dev/null; cat tools/entry.py) | head -120; grep -n '"--' tools/entry.py; python - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=1)[:5000])
E
```

```
old, new = before / nb["path"], output_dir / nb["path"]
        if not old.is_file():
            differ.append(f"{nb['path']}: no earlier executed copy in {before} to compare with")
            continue
        a, b = tagged_outputs(old), tagged_outputs(new)
        for tag in sorted(set(a) | set(b)):
            if a.get(tag) != b.get(tag):
                differ.append(f"{nb['path']} {tag}: the output differs")
    if differ:
        for f, text in saved.items():
            (entry_dir / f).write_text(text)
        print(f"Python {version} changes what the claims print; the entry stays where it was:", file=sys.stderr)
        for d in differ:
            print(f"  {d}", file=sys.stderr)
        return 1
    print(f"{entry_dir.name}: every claim prints the same on Python {version}; entry.yaml and the lock now use it")
    return 0


def file_hash(path: Path) -> str:
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/t1.py <<'E'
import sys; sys.path.insert(0,'entries/boran-2019')
import numpy as np, sternberg as S, io, h5py, collections, re, time
A=S.assets()
for p in ('sub-01/sub-01_ses-01.nwb','sub-02/sub-02_ses-05.nwb'):
    r=A[A.path==p].iloc[0]; d=S.load_session(r.path,r.asset_id)
    print(p,d['stages'].head(9)); print(d['stages'].tail(5)); print(d['stages'].tag.value_counts().to_dict())
r=A[A.path=='sub-02/sub-02_ses-05.nwb'].iloc[0]
with S.open_asset(r.asset_id) as f:
    lf=f['acquisition/ecephys.lfp']; print(dict(lf.attrs), lf['timestamps'].shape, lf['data'].shape)
    st=f['intervals/trials/start_time'][:]
    n=lf['timestamps'].shape[0]//256000
    print(n,len(st), max(abs(lf['timestamps'][k*256000]-st[k]) for k in range(n)), st[-3:], lf['timestamps'][-1])
t=time.time()
q=S._gin_request("GET",S.GIN+"Data_Subject_08_Session_05.h5",1800); print(len(q.content)/1e6,time.time()-t)
with h5py.File(io.BytesIO(q.content),'r') as f:
    da=f["data/Data_Subject_08_Session_05/data_arrays"]
    print(collections.Counter(re.sub(r'\d+','#',n) for n in da if not n.startswith('Spike')and not n.startswith('Wave')).most_common(20))
    for k in ('Scalp','iEEG','EEG'):
        for n in list(da):
            if n.startswith(k) and 'Trial_01' in n: print(n,da[n]['data'].shape, float(np.ptp(da[n]['data'][:])))
E
date -u; time executed/boran-2019/.venv/bin/python $TMPDIR/w/t1.py
```

```
Exit code 1
Mon Dec 28 09:05:49 UTC 2026
sub-01/sub-01_ses-01.nwb        start       stop  trial          tag
0   0.000000   1.000000      0     Fixation
1   1.000000   3.000000      0     Stimulus
2   3.000000   6.000000      0  Maintenance
3   6.000000  17.946711      1        Probe
4  17.946711  18.946711      1     Fixation
5  18.946711  20.946711      1     Stimulus
6  20.946711  23.946711      1  Maintenance
7  23.946711  33.087674      2        Probe
8  33.087674  34.087674      2     Fixation
          start        stop  trial          tag
195  560.472152  564.200898     49        Probe
196  564.200898  565.200898     49     Fixation
197  565.200898  567.200898     49     Stimulus
198  567.200898  570.200898     49  Maintenance
199  570.200898  572.200898     49        Probe
{'Fixation': 50, 'Stimulus': 50, 'Maintenance': 50, 'Probe': 50}
sub-02/sub-02_ses-05.nwb        start       stop  trial          tag
[... 31 more lines not kept]
```

**Agent**

The timestamp and stage-table findings can now be shown. The G-Node download returned 403, though, and the re-run depends on that server, so I'm checking what is refusing it.

**Agent calls Bash**

```bash
U=https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM
for u in "$U/info/refs?service=git-upload-pack" "$U/raw/master/data_nix/Data_Subject_08_Session_05.h5" "$U/raw/master/data_nix/Data_Subject_01_Session_01.h5" "$U/raw/master/README.md" "$U"; do echo "== $u"; curl -sS -I "$u" | head -12; done; curl -sS -r 0-300 "$U/raw/master/data_nix/Data_Subject_08_Session_05.h5" | head -c 400; env | grep -i proxy | sed 's/:[^:@]*@/:***@/'
```

```
== https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack
HTTP/1.1 403 Forbidden
Date: Mon, 28 Dec 2026 09:06:05 GMT
Server: Apache/2.4.68 (Debian)
content-length: 93
cache-control: no-cache
content-type: text/html

== https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/raw/master/data_nix/Data_Subject_08_Session_05.h5
HTTP/1.1 403 Forbidden
Date: Mon, 28 Dec 2026 09:06:06 GMT
Server: Apache/2.4.68 (Debian)
content-length: 93
cache-control: no-cache
content-type: text/html

== https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/raw/master/data_nix/Data_Subject_01_Session_01.h5
HTTP/1.1 403 Forbidden
Date: Mon, 28 Dec 2026 09:06:07 GMT
Server: Apache/2.4.68 (Debian)
[... 23 more lines not kept]
```

**Agent**

The refusal comes from the G-Node server ("Request forbidden by administrative rules"), not the sandbox. I won't try to get around it. I'll keep editing and send a plain retry later.

**Agent calls Bash**

```bash
ls transcripts/boran-2019; pdftotext -layout paper/*.supp.pdf $TMPDIR/supp.txt; grep -n -i "individual" $TMPDIR/supp.txt | head; grep -n -A25 -i "table S1" $TMPDIR/supp.txt | head -70; grep -n -i "individual frequency band\|N = 94\|94 " paper/*.txt | cut -c1-600 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat transcripts/boran-2019/verifier-1-report.md
```

```
## A. Outcomes

These are my own readings of the notebook outputs. "Provisional" means a problem in part B could change the outcome.

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-set-size | reproduced | IN 90.3, OUT 93.1, set sizes 98.4/90.5/85.1%. F(2,72) = 37.28 is inside 40.25 ± 4.03, P = 0.0002. There are 37 sessions, not 36. |
| behavior-capacity | reproduced | Reading (c) gives K = 6.67 (6.8 ± 0.68). The other three readings (5.53, 6.01, 4.71) miss. |
| behavior-rt-workload | reproduced | 1676 trials; slope 47.0 ms (i) and 48.7 ms (ii); P = 0.0002. |
| behavior-rt-correct-incorrect | reproduced | 1.361 against 1.894 s, P = 0.0005. The paired reading agrees. |
| electrode-labels-gin | reproduced | 502 of 502 contacts match, with identical labels and 0 mm coordinate difference. |
| neurons-recorded | partially_reproduced | All four exact counts fail (1487 total; 640/421/398). The per-session mean over sessions with units is 51.3 (paper 51). |
| spike-sorting-quality | partially_reproduced | Rate 2.57 Hz and ISI 1.75% are within tolerance. SNR 5.34 is outside 3.28 ± 1.56 in both readings, so the "all three" rule fails. |
| fig2b-maintenance-neurons-hippocampus | reproduced | Hippocampus 20.0% (a) or 20.5% (b), the highest area. Chi-square 45.6 or 47.9; count above null at P = 0.001. |
| fig2c-load-dependent-maintenance-neurons | reproduced | Unpaired selection with t test: 22 neurons, P = 0.001; entorhinal P = 0.32, amygdala P = 0.12. In the other three selection/test combinations amygdala is also significant. |
| fig3e-probe-neurons-entorhinal | reproduced | Window (b), unpaired: entorhinal highest, 44 neurons, chi-square P = 0.0002, above null. Chi-square is 13.8, not 23.2. |
| fig3-probe-onset-not-movement | reproduced (literal, fragile) | Holds only for probe neurons selected with window (a): 7.72 against 6.04 Hz, P = 0.0005. See B10. |
| fig3-probe-neurons-few-task-specific | partially_reproduced | IN/OUT count is 8 in one reading (b/paired
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "same zeros\|only zeros\|44 trials\|Data_Subject_08_Session_05" transcripts/boran-2019/*.md | cut -c1-400 | head -30
```

```
transcripts/boran-2019/author-revise-1.md:1450:r=S._gin_request("GET",S.GIN+"Data_Subject_08_Session_05.h5",1800)
transcripts/boran-2019/author-revise-1.md:2775:               ('left out (Methods, EEG preprocessing).','left out (Methods, EEG preprocessing), and so are the trials for which the files hold only zeros.')]),
transcripts/boran-2019/author-revise-1.md:4334:- Subject 8 session 5 holds only zeros in all EEG and iEEG channels (49 trials); those trials are left out.
transcripts/boran-2019/author-revise-1.md:4403:Differences from the paper's method: the window around each spike (3 or 5 cycles, Hanning) is not given by the paper; the LFP is decimated to 1 kHz; the scalp EEG channel is Pz or, where Pz was not recorded, O1 (assumption); 121 neurons where the paper has 94. Regions are those of the tip contact of each unit's electrode (contact 1), as the amended cl
transcripts/boran-2019/author-revise-1.md:4587:    if c.startswith(('fig5','fig6','tables1','soz')) and c!='fig5-subject1-neurons-workload': o.setdefault('deviations',[]).append('The 49 trials of subject 8 session 5, whose EEG and iEEG hold only zeros, are left out.')
transcripts/boran-2019/author-revise-1.md:4600:f('In subject 2 session 5 the microwire LFP',"In subject 2 session 5 the microwire LFP lacks the last two of the 46 trials: it holds 11,264,000 samples, 44 trials of 8 s at 32 kHz, and its timestamps match the first 44 trials. The EEG and iEEG of the same file hold all 46.")
transcripts/boran-2019/author-revise-1.md:4603:F.insert(1,{'kind':'data_missing','statement':'Subject 8 session 5 holds only zeros in every EEG and iEEG channel for all 49 trials; its units and LFP are present. The G-Node deposit holds the same zeros.'})
transcripts/boran-2019/author-revise-1.md:4645:v('fig6-power-unchanged-individual-band',PR,'iEEG holds in all four readings (5 to 8 of 9). EEG holds in one (6 of 9) and fails in three (4 of 9). The criterion has no partial outcome and does not say how to combine readings.','
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1435,1475p transcripts/boran-2019/author-revise-1.md | cut -c1-900; date -u; curl -sS -I "https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack" | head -1
python - <<'E'
try:
    import pypdf; print('pypdf')
except Exception as e: print(e)
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edge.py <<'E'
import os
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'entries/boran-2019')
import numpy as np, sternberg as S, time
A=S.assets(); D=S.load_all(A,workers=16)
E=np.round(np.arange(-6,2+1e-9,.02),4); units=[]
for d in D:
    tr=d['trials']
    for u in d['units']:
        al=S.aligned_spikes(u['spikes'],tr.probe.to_numpy())
        units.append({'bins':S.binned(al,E).astype(np.int16),'correct':tr.correct.to_numpy(),'set_size':tr.set_size.to_numpy()})
rng=np.random.default_rng(504)
flat=[{**u,'bins':rng.poisson(u['bins'].mean(),u['bins'].shape).astype(np.int16)} for u in units]
for kernel in S.DPCA_KERNELS:
    for scale in 'ab':
        t=time.time()
        X=S.dpca_input(S.dpca_rates(flat,kernel,scale))
        v=S.speed_distance(S.dpca(X,15,0.0025)[0])
        R=S.dpca_repeat('subsampled',X,None,0.0025,100,rng).mean()
        print(kernel,scale,*(f"{k} {v['V_'+k]/v['V_maintenance']:.2f}/{R['V_'+k]/R['V_maintenance']:.2f}" for k in S.DPCA_PERIODS), f"{time.time()-t:.0f}s",flush=True)
E
time executed/boran-2019/.venv/bin/python $TMPDIR/w/edge.py
```

```
SD 167 ms a fixation 0.99/0.93 fixation, kernel inside 1.31/1.05 encoding 0.88/0.96 maintenance 1.00/1.00 retrieval_a 0.89/0.97 retrieval_b 0.90/0.97 4s
SD 167 ms b fixation 1.00/0.97 fixation, kernel inside 1.23/1.08 encoding 0.97/0.98 maintenance 1.00/1.00 retrieval_a 0.88/0.96 retrieval_b 0.90/0.96 3s
SD 200 ms a fixation 0.97/0.93 fixation, kernel inside 1.33/1.09 encoding 0.92/0.96 maintenance 1.00/1.00 retrieval_a 0.94/1.00 retrieval_b 0.92/0.98 3s
SD 200 ms b fixation 0.99/0.97 fixation, kernel inside 1.31/1.11 encoding 0.99/0.98 maintenance 1.00/1.00 retrieval_a 0.97/0.98 retrieval_b 0.96/0.97 3s
SD 250 ms a fixation 0.93/0.93 fixation, kernel inside 1.29/1.13 encoding 0.96/0.96 maintenance 1.00/1.00 retrieval_a 0.96/0.98 retrieval_b 0.92/0.95 3s
SD 250 ms b fixation 0.95/0.96 fixation, kernel inside 1.28/1.14 encoding 1.01/0.98 maintenance 1.00/1.00 retrieval_a 1.02/0.97 retrieval_b 0.99/0.96 3s
FWHM 1000 ms a fixation 0.74/0.81 fixation, kernel inside 0.97/1.01 encoding 1.03/1.01 maintenance 1.00/1.00 retrieval_a 1.11/1.07 retrieval_b 0.89/0.91 4s
FWHM 1000 ms b fixation 0.78/0.85 fixation, kernel inside 1.02/1.04 encoding 1.05/1.03 maintenance 1.00/1.00 retrieval_a 1.06/1.04 retrieval_b 0.88/0.91 4s

real	1m18.787s
user	0m40.246s
sys	0m2.701s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/ydump.py <<'E'
import yaml
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
def rep(dumper,s):
    if len(s)>98 : return dumper.represent_scalar('tag:yaml.org,2002:str',s,style='>')
    return dumper.represent_scalar('tag:yaml.org,2002:str',s)
D.add_representer(str,rep)
def dump(o): return yaml.dump(o,Dumper=D,sort_keys=False,width=104,allow_unicode=True)
E
cd $TMPDIR/w; python - <<'E'
import yaml,difflib,ydump
p='attempts/boran-2019-01.yaml'
t=open(p).read(); o=yaml.safe_load(t); n=ydump.dump(o)
print(yaml.safe_load(n)==o)
d=[l for l in difflib.unified_diff(t.splitlines(),n.splitlines(),lineterm='',n=0)]
print(len(d)); print('\n'.join(d[:60]))
E
```

```
True
1303
--- 
+++ 
@@ -36,5 +36,5 @@
-    Over the 37 sessions the mean of per-session percentages is 90.26% for IN and 93.12% for OUT trials,
-    and 98.44%, 90.47% and 85.12% for set sizes 4, 6 and 8, all within tolerance; pooling trials gives
-    the same within 0.4 points. The repeated-measures ANOVA gives F(2, 72) = 37.28 (paper 40.25 +/- 4.03),
-    permutation P = 0.0002. The data hold 37 sessions where the paper has 36. With one session left out
-    in turn, F ranges from 34.41 to 41.81.
+    Over the 37 sessions the mean of per-session percentages is 90.26% for IN and 93.12% for OUT trials, and
+    98.44%, 90.47% and 85.12% for set sizes 4, 6 and 8, all within tolerance; pooling trials gives the same
+    within 0.4 points. The repeated-measures ANOVA gives F(2, 72) = 37.28 (paper 40.25 +/- 4.03), permutation
+    P = 0.0002. The data hold 37 sessions where the paper has 36. With one session left out in turn, F ranges
+    from 34.41 to 41.81.
@@ -44,2 +44,2 @@
-    The ANOVA's permutation scheme (set-size labels shuffled within session, 4999 permutations) is the
-    claims file's reading.
+    The ANOVA's permutation scheme (set-size labels shuffled within session, 4999 permutations) is the claims
+    file's reading.
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && python - <<'E'
import yaml,difflib,ydump
p='attempts/boran-2019-01.yaml'
t=open(p).read(); o=yaml.safe_load(t)
best=None
for w in range(94,104):
  for th in range(80,112,2):
    def rep(d,s,th=th): return d.represent_scalar('tag:yaml.org,2002:str',s,style='>') if len(s)>th else d.represent_scalar('tag:yaml.org,2002:str',s)
    ydump.D.add_representer(str,rep)
    n=yaml.dump(o,Dumper=ydump.D,sort_keys=False,width=w,allow_unicode=True)
    k=sum(1 for l in difflib.unified_diff(t.splitlines(),n.splitlines(),lineterm='',n=0))
    if best is None or k<best[0]: best=(k,w,th,n)
  if best[0]==0: break
print(best[:3]); print('\n'.join(list(difflib.unified_diff(t.splitlines(),best[3].splitlines(),lineterm='',n=0))[:40]))
E
```

```
(32, 100, 90)
--- 
+++ 
@@ -1160,4 +1160,4 @@
-      the plane of the first two set-size components. The outcome is unchanged: 34.4% and 67.9%, set
-      sizes 6 and 8 still not separated (P = 0.50). The dPCA numbers come from a development run on
-      cached data; the final run of this notebook through tools/entry.py was cut off, its thread setting
-      was then fixed, and it has not been run in full since.
+      the plane of the first two set-size components. The outcome is unchanged: 34.4% and 67.9%, set sizes
+      6 and 8 still not separated (P = 0.50). The dPCA numbers come from a development run on cached data;
+      the final run of this notebook through tools/entry.py was cut off, its thread setting was then fixed,
+      and it has not been run in full since.
@@ -1171,6 +1171,5 @@
-      Correct: with the edges corrected, fixation is slower than maintenance under the fixation-SD
-      z-score. Maintenance is lowest only under the criterion's other z-score reading, so the outcome
-      stays partially reproduced on that reading, and is marked as resting on the kernel assumption. The
-      dPCA numbers come from a development run on cached data; the final run of this notebook through
-      tools/entry.py was cut off, its thread setting was then fixed, and it has not been run in full
-      since.
+      Correct: with the edges corrected, fixation is slower than maintenance under the fixation-SD z-score.
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nbedit.py <<'E'
import subprocess, nbformat
R=''; E='entries/boran-2019/'
def get(p): return subprocess.run(['git','show','HEAD:'+E+p],cwd=R,capture_output=True,text=True,check=True).stdout
def load(n): return nbformat.reads(get(n),4)
def save(nb,n):
    for c in nb.cells:
        if c.cell_type=='code': c.outputs=[]; c.execution_count=None
    s=nbformat.writes(nb)
    open(R+E+n,'w').write(s if s.endswith('\n') else s+'\n')
def sub(c,a,b):
    assert c.source.count(a)==1,(c.source.count(a),a); c.source=c.source.replace(a,b)
def new(nb,i,src,tags,kind='code'):
    c=(nbformat.v4.new_code_cell if kind=='code' else nbformat.v4.new_markdown_cell)(src)
    if 'id' in c and 'id' not in nb.cells[0]: del c['id']
    if tags: c.metadata['tags']=tags
    nb.cells.insert(i,c)

# ---------------- helper
s=get('sternberg.py')
a='''def aligned_spikes(spk, probes, lo=-6.0, hi=2.0):'''
assert s.count(a)==1
s=s.replace(a,'''def lfp_trial_starts(asset_id):
    """Timestamp of the first sample of each 8 s block of the microwire LFP, and the number of samples."""
    with open_asset(asset_id) as f:
        ts = f["acquisition/ecephys.lfp/timestamps"]
        n_s = int(8 * LFP_FS)
        return np.array([ts[k * n_s] for k in range(ts.shape[0] // n_s)]), ts.shape[0]


'''+a)
open(R+E+'sternberg.py','w').write(s)

# ---------------- main
nb=load('reproduce_boran_2019.ipynb'); C=nb.cells
c=C[6]; c.source+='''
num = []
for d in D:
    st, n = d["stages"], len(d["trials"])
    if len(st):
        of = lambda tag: st[st.tag == tag].sort_values("start").trial.to_numpy()
        num.append({"trials": n, "Fixation, own number": int((of("Fixation") == np.arange(n)).sum()), "Probe, own number": int((of("Probe") == np.arange(n)).sum()),
                    "Probe, number of the next trial": int((of("Probe") == np.arange(n) + 1).sum())})
print(f"trial_number of the stages (from 0), summed over the {len(num)} files with the table:", pd.DataFrame(num).sum().to_dict())
short = [d for d in D if d["shapes"]["lfp"][0] != len(d["trials"]) * 8 * 32000]
for d in short:
    first, n = S.lfp_trial_starts(d["asset_id"])
    print(f"microwire LFP shorter than the trials: {d['subject']}-{d['session']}, {n} samples = {len(first)} trials of 8 s at 32 kHz, of {len(d['trials'])}; "
          f"largest difference between their first timestamps and the starts of the first {len(first)} trials: {np.abs(first - d['trials'].start.to_numpy()[:len(first)]).max():.6f} s")'''
sub(C[39],'With the paired selection, 20 of 128','The other three combinations of selection and test find amygdala significant too: the unpaired selection with the cluster test (22 hippocampal neurons; amygdala P = 0.045) and the paired selection with either test. With the paired selection and the t test, 20 of 128')
sub(C[39],'With the unpaired selection and reading (a),','With the unpaired selection and the t test (reading (a)), one of the four combinations of selection and test,')
sub(C[42],'The chi-square value is outside','The paired test with window (b) gives 46 entorhinal neurons, outside the tolerance, so the criterion is met with the unpaired test only. The chi-square value is outside')
sub(C[60],'With the PLV the Methods define, values are in the paper\'s range (0.47 to 0.88).','With averaged tapers (an assumption, since the Methods do not say how the tapers are combined) the PLV values run from 0.47 to 0.88, where table S1 has 0.40 to 0.85.')
sub(C[81],'so that reading is partial too.','so that reading is partial too. The criterion calls the claim partial when the Pz parts hold and the Fz part does not, and only per-taper PLV meets that rule literally. With averaged tapers it is one of the Pz parts (the maximal pair) that fails while the Fz part holds, a case the criterion does not name; it is called partial because the other parts hold.')
sub(C[90],'With per-taper PLV the outcome would change: some tests find a difference (`reproduce_boran_2019_plv.ipynb`).','The outcome rests on two choices: averaged tapers, and the individual band as the run of significant PLV bins (the claims file\'s definition). With per-taper PLV, or with averaged tapers and the workload band in the readings with all trials and 1 to 40 Hz, some tests find a difference (`reproduce_boran_2019_plv.ipynb`).')
sub(C[92],'about +/- 150 and +/- 240, consistent with\n  microvolts;','about -149 to 136 (EEG) and -223 to 205 (bipolar iEEG; 1st to\n  99th percentile), consistent with microvolts;')
sub(C[92],'- The trial-stage table numbers each Probe stage one trial late, and seven files lack it.','- The trial-stage table gives each Probe stage the number of the next trial (the last one keeps its own), and\n  seven files lack the table.')
sub(C[92],'- PLV follows FieldTrip\'s taper-averaged cross-spectra (assumption);','- PLV follows FieldTrip\'s taper-averaged cross-spectra (assumption), and the individual band is the run of\n  significant PLV bins, as in the claims file;')
save(nb,'reproduce_boran_2019.ipynb')

# ---------------- PLV
nb=load('reproduce_boran_2019_plv.ipynb'); C=nb.cells
C[15].source+='''
for tap, q in Q.groupby("tapers", sort=False):
    print(f"  {tap}: PLV band {int(((q.eeg_same >= 5) & (q.ieeg_same >= 5)).sum())} of {len(q)}, workload band {int(((q.eeg_same_w >= 5) & (q.ieeg_same_w >= 5)).sum())} of {len(q)}")
print("readings by the number of subjects with a workload difference:", Q.load.value_counts().sort_index().to_dict())'''
sub(C[16],'Workload: 5 to 9 subjects count, eight in several readings, but no reading has the paper\'s range (5.5 to 16.5 Hz), so the outcome is partial under all of them;','Workload: 5 to 9 subjects count, eight in several readings, but no reading has the paper\'s range (5.5 to 16.5 Hz), so none reproduces the claim; the readings with seven, eight or nine subjects are partial, and those with five or six do not meet the partial rule;')
sub(C[16],'so the adopted reading, which fails by one subject for the EEG, is one of a minority.','The adopted reading fails by one subject for the EEG. It is in the minority over all 24 readings, but in the majority among the 12 with the adopted averaged tapers, of which 9 fail with the PLV band. All 12 with per-taper PLV pass with that band.')
sub(C[16],'in 22 of 24 with the workload band, The adopted','in 22 of 24 with the workload band. The adopted')
C[18].source+='''
print("smallest P of the SOZ tests, by tapers and band:")
print(Y.groupby(["tapers", "band"], sort=False).min_P_soz.agg(smallest="min", below_005=lambda v: int((v < 0.05).sum()), readings="size").round(4).to_string())'''
sub(C[19],'For the SOZ, no test with averaged tapers and the PLV band is below 0.05, but with per-taper PLV at least one of the four is in most readings (smallest P 0.008), so the reproduced outcome of soz-plv-no-difference rests on the taper assumption.','For the SOZ, no test with averaged tapers and the PLV band is below 0.05. With averaged tapers and the workload band one is, with all trials and 1 to 40 Hz, for each of the three channel sets (smallest P 0.0385, 0.0215 and 0.0320), and with per-taper PLV at least one of the four is in most readings (smallest P 0.007). So the reproduced outcome of soz-plv-no-difference rests on the taper assumption and on the definition of the band.')
sub(C[25],'but the workload difference at Fz does not.','but the workload difference at Fz does not. The criterion\'s partial rule (the Pz parts hold, the Fz part does not) is met literally only per taper; averaged, it is a Pz part that fails.')
sub(C[26],'| not with per-taper PLV |','| not with per-taper PLV, nor with averaged tapers and the workload band for all trials, 1 to 40 Hz |')
sub(C[26],'| would be reproduced in 15 of 24 readings |','| would be reproduced in 15 of 24 readings (3 of 12 with averaged tapers) |')
sub(C[26],'| partial with per-taper PLV too |','| partial with per-taper PLV too, the only reading that meets the partial rule literally |')
save(nb,'reproduce_boran_2019_plv.ipynb')

# ---------------- dPCA
nb=load('reproduce_boran_2019_dpca.ipynb'); C=nb.cells
sub(C[11],'under every kernel, so the partial criterion','under every kernel with this z-score. With the other z-score only 4 and 8 are farther apart than in shuffled runs. So the partial criterion')
sub(C[12],'so the fixation speed is also given for -5.5 to -5 s.','so the fixation speed is also given for -5.5 to -5 s, where the\nwindow of the three narrower kernels lies inside the trial (that of the 1000 ms full width at half maximum reaches 1.27 s\nto each side, so no part of fixation is free of the edge for it).')
sub(C[14],'(not with SD 167 ms, P = 0.22)','(not with SD 167 ms, P = 0.22, nor with SD 200 ms without regularization, P = 0.20)')
sub(C[14],'With the whole-trial z-score the order is different: the distance is largest during fixation and maintenance is below encoding.','With the whole-trial z-score the order is different: the distance is largest during fixation and maintenance is below encoding. So this claim holds only with z-score reading (a), while the partial outcome of fig4b holds only with reading (b); no single dPCA run gives both.')
sub(C[15],'the fixation speed (0.45, or 0.52 for the part whose smoothing window lies inside the trial) is below maintenance (0.63) under every kernel. That part of the earlier result came from zero padding. The kernel is assumed (SD 200 ms); with a full width at half maximum of 1000 ms reading (b) puts the whole fixation period slightly below maintenance too.',
 'the fixation speed (0.45, or 0.52 for the part whose smoothing window lies inside the trial) is below maintenance (0.63). The whole fixation period is below maintenance under every kernel with this z-score, and its last 0.5 s under the three narrower ones (with a full width at half maximum of 1000 ms it is above, 0.352 against 0.334). fig4c is reproduced only with reading (a), so no single dPCA run gives this outcome and that of fig4c. The kernel is assumed (SD 200 ms). With a full width at half maximum of 1000 ms reading (b) puts the whole fixation period slightly below maintenance too (1.55 against 1.62, a ratio of 0.96), which can be an effect of the trial\'s edge: with neurons of constant rate the same kernel gives a ratio of @F@, against @S@ with SD 200 ms.')
sub(C[19],'the kernel is renormalized at the trial\'s edges;','the kernel is renormalized at the trial\'s edges, which still lowers the speed near them for the widest kernel;')
sub(C[19],'| fig4b-speed-lowest-maintenance | Partially reproduced under one reading, resting on an assumption |','| fig4b-speed-lowest-maintenance | Partially reproduced under one reading (z-score (b)), resting on an assumption |')
sub(C[19],'| fig4c-distance-largest-maintenance | Reproduced |','| fig4c-distance-largest-maintenance | Reproduced under one reading (z-score (a)) |')
new(nb,14,'''# The edge of the trial: neurons of constant rate (Poisson counts at each neuron's mean rate, same trials) through
# the same dPCA. Their speed differs between periods by noise and by the smoothing at the edges alone.
rng = np.random.default_rng(504)
flat = [{**units[i], "bins": rng.poisson(units[i]["bins"].mean(), units[i]["bins"].shape).astype(np.int16)} for i in usable[POPS["(a)"]]]
print("constant-rate neurons, 200 subsampled runs: speed of each period relative to maintenance")
for kernel in S.DPCA_KERNELS:
    for scale in ("a", "b"):
        V = S.dpca_repeat("subsampled", S.dpca_input(S.dpca_rates(flat, kernel, scale)), None, LAM[kernel, scale], 200, rng).mean()
        print(f"  {kernel}, z-score ({scale}): " + ", ".join(f"{p} {V['V_' + p] / V['V_maintenance']:.2f}" for p in S.DPCA_PERIODS if p != "maintenance"))''',['claim:fig4b-speed-lowest-maintenance'])
save(nb,'reproduce_boran_2019_dpca.ipynb')
E
python $TMPDIR/w/nbedit.py && git diff --stat -- entries; python tools/entry.py check entries/boran-2019; curl -sS -I "https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack" | head -1; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd entries/boran-2019; O=$TMPDIR/w/out; mkdir -p $O; V=$PWD/../../executed/boran-2019/.venv
cat > $TMPDIR/w/m6.py <<'E'
import sys; sys.path.insert(0,'.')
import nbformat, numpy as np, pandas as pd, sternberg as S
nb=nbformat.read('reproduce_boran_2019.ipynb',4)
A=S.assets(); D=S.load_all(A,workers=16)
exec(nb.cells[6].source)
E
(JUPYTER_PATH=$V/share/jupyter $V/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.kernel_name=registry-boran-2019 --output-dir $O --output plv.ipynb reproduce_boran_2019_plv.ipynb > $O/plv.log 2>&1; echo plv $? ) &
$V/bin/python $TMPDIR/w/m6.py | tail -4 & wait
python $TMPDIR/show.py $O/plv.ipynb o 15,18 | grep -A12 "readings with\|smallest P"; date -u; cd ../..
curl -sS -I "https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack" | head -1
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edge2.py <<'E'
import os
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys; sys.path.insert(0,'entries/boran-2019')
import numpy as np, nbformat, sternberg as S
A=S.assets(); D=S.load_all(A,workers=16)
E=np.round(np.arange(-6,2+1e-9,.02),4); units=[]
for d in D:
    tr=d['trials']; lab=dict(zip(d['electrodes'].label,d['electrodes'].location))
    for u in d['units']:
        if S.tip_regions(d['subject'],u['bundle'],lab,set())[0]=='other': continue
        units.append({'bins':S.binned(S.aligned_spikes(u['spikes'],tr.probe.to_numpy()),E).astype(np.int16),'correct':tr.correct.to_numpy(),'set_size':tr.set_size.to_numpy()})
usable=np.arange(len(units)); POPS={"(a)":usable}; print(len(units))
LAM={(k,s):S.LAMBDAS[-1] for k in S.DPCA_KERNELS for s in 'ab'}; print(S.LAMBDAS[-1])
nb=nbformat.read('entries/boran-2019/reproduce_boran_2019_dpca.ipynb',4)
exec(nb.cells[14].source)
E
date -u; executed/boran-2019/.venv/bin/python $TMPDIR/w/edge2.py; date -u
```

```
Mon Dec 28 09:11:40 UTC 2026
1459
0.002525116829404235
constant-rate neurons, 200 subsampled runs: speed of each period relative to maintenance
  SD 167 ms, z-score (a): fixation 0.90, fixation, kernel inside 0.98, encoding 0.95, retrieval_a 0.98, retrieval_b 0.97
  SD 167 ms, z-score (b): fixation 0.94, fixation, kernel inside 1.03, encoding 0.99, retrieval_a 1.01, retrieval_b 1.00
  SD 200 ms, z-score (a): fixation 0.88, fixation, kernel inside 1.01, encoding 0.94, retrieval_a 0.99, retrieval_b 0.97
  SD 200 ms, z-score (b): fixation 0.93, fixation, kernel inside 1.05, encoding 0.98, retrieval_a 0.99, retrieval_b 0.97
  SD 250 ms, z-score (a): fixation 0.87, fixation, kernel inside 1.03, encoding 0.94, retrieval_a 0.98, retrieval_b 0.94
  SD 250 ms, z-score (b): fixation 0.90, fixation, kernel inside 1.07, encoding 0.98, retrieval_a 1.00, retrieval_b 0.96
  FWHM 1000 ms, z-score (a): fixation 0.74, fixation, kernel inside 0.94, encoding 0.99, retrieval_a 1.04, retrieval_b 0.89
  FWHM 1000 ms, z-score (b): fixation 0.83, fixation, kernel inside 1.04, encoding 1.06, retrieval_a 1.07, retrieval_b 0.92
Mon Dec 28 09:12:56 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import subprocess, yaml, ydump, sys
R=''; P='attempts/boran-2019-01.yaml'
o=yaml.safe_load(subprocess.run(['git','show','HEAD:'+P],cwd=R,capture_output=True,text=True,check=True).stdout)
def rep(d,s): return d.represent_scalar('tag:yaml.org,2002:str',s,style='>') if len(s)>90 else d.represent_scalar('tag:yaml.org,2002:str',s)
ydump.D.add_representer(str,rep)
O={x['claim']:x for x in o['outcomes']}
def n(c,a,b):
    t=O[c]['notes']; assert t.count(a)==1,(c,t.count(a),a); O[c]['notes']=t.replace(a,b)
def dv(c,a,b):
    k=0
    for i,t in enumerate(O[c]['deviations']):
        if a in t: O[c]['deviations'][i]=t.replace(a,b); k+=1
    assert k==1,(c,k,a)
SRC=' The numbers come from a complete run of the notebook through tools/entry.py.'
n('fig2c-load-dependent-maintenance-neurons','With the unpaired selection and reading (a),','With the unpaired selection and the t test (reading (a)), one of the four combinations of selection and test,')
n('fig2c-load-dependent-maintenance-neurons','With the paired selection, 20 of 128','The other three combinations find amygdala significant too: the unpaired selection with the cluster test (22 hippocampal neurons; amygdala P = 0.045) and the paired selection with either test. With the paired selection and the t test, 20 of 128')
n('fig3e-probe-neurons-entorhinal','With window (b), the probe to the press,','With window (b), the probe to the press, and the unpaired test,')
n('fig3e-probe-neurons-entorhinal','The chi-square value is outside','The paired test with window (b) gives 46 entorhinal neurons, outside 41 +/- 4.1, so the criterion is met with the unpaired test only. The chi-square value is outside')
dv('fig3-probe-onset-not-movement','55 to 78%','55 to 77%')
n('fig4a-dpca-workload-separation','under every kernel, so the partial criterion is not met either.','under every kernel with this z-score. With the other z-score only 4 and 8 are farther apart than in shuffled runs. So the partial criterion is not met either.'+SRC)
n('fig4b-speed-lowest-maintenance','is below maintenance (0.63) under every kernel. That part of the earlier result came from zero padding. The kernel is assumed (SD 200 ms); with a full width at half maximum of 1000 ms reading (b) puts the whole fixation period slightly below maintenance too.',
 'is below maintenance (0.63). The whole fixation period is below maintenance under every kernel with this z-score, and its last 0.5 s under the three narrower ones (with a full width at half maximum of 1000 ms it is above, 0.352 against 0.334). fig4c is reproduced only with reading (a), so no single dPCA run gives this outcome and that of fig4c. The kernel is assumed (SD 200 ms). With a full width at half maximum of 1000 ms reading (b) puts the whole fixation period slightly below maintenance too (1.55 against 1.62, a ratio of 0.96), which can be an effect of the trial\'s edge: with neurons of constant rate the same kernel gives a ratio of 0.83, against 0.93 with SD 200 ms.'+SRC)
O['fig4b-speed-lowest-maintenance']['deviations'].append("Added as a check, not in the paper: neurons of constant rate through the same dPCA, to measure what the smoothing at the trial's edges does to the speed.")
n('fig4c-distance-largest-maintenance','(not with SD 167 ms, P = 0.22)','(not with SD 167 ms, P = 0.22, nor with SD 200 ms without regularization, P = 0.20)')
n('fig4c-distance-largest-maintenance','and maintenance is below encoding.','and maintenance is below encoding. So this claim holds only with z-score reading (a), while the partial outcome of fig4b holds only with reading (b); no single dPCA run gives both.'+SRC)
dv('fig4c-distance-largest-maintenance','The outcome is the same under all four kernels.','The outcome is the same under all four kernels, but not under the other z-score reading.')
dv('figs3d-hippocampus-loadings','(z-score a, no regularization)','(kernel SD 200 ms, z-score (a), cross-validated regularization)')
n('figs3d-hippocampus-loadings','the criterion does not judge it.','the criterion does not judge it.'+SRC)
n('fig5-subject1-plv-hippocampus-pz','so that reading is partial too.','so that reading is partial too. The criterion calls the claim partial when the Pz parts hold and the Fz part does not, and only per-taper PLV meets that rule literally. With averaged tapers it is one of the Pz parts (the maximal pair) that fails while the Fz part holds, a case the criterion does not name; it is called partial because the other parts hold.')
n('tables1-plv-per-subject',"With the PLV the Methods define, values are in the paper's range (0.47 to 0.88).",'With averaged tapers (an assumption, since the Methods do not say how the tapers are combined) the PLV values run from 0.47 to 0.88, where table S1 has 0.40 to 0.85.')
n('fig6-plv-workload-eight-of-nine','Under the other readings 5 to 7 subjects count.','Under the other readings 5 to 7 subjects count. Over the 24 readings of the PLV notebook none reproduces the claim; 14, with seven to nine subjects, are partial, and 10, with five or six, do not meet the partial rule.')
n('fig6-power-unchanged-individual-band','and in 22 with the workload band.','and in 22 with the workload band. Among the 12 with the adopted averaged tapers it is met in 3 with the PLV band and in all 12 with the workload band.')
n('soz-plv-no-difference','With per-taper PLV the outcome would change: some tests find a difference (`reproduce_boran_2019_plv.ipynb`).',"The outcome rests on two choices: averaged tapers, and the individual band as the run of significant PLV bins (the claims file's definition). With per-taper PLV some tests find a difference. With averaged tapers and the workload band, one does with all trials and 1 to 40 Hz, for each of the three channel sets (smallest P 0.0385, 0.0215 and 0.0320; `reproduce_boran_2019_plv.ipynb`).")
O['soz-plv-no-difference']['deviations'].append('The individual band is the run of significant PLV bins, as the claims file says (from the Results); the Methods give that name to the band in which the PLV differs between set sizes, and with it some tests find a difference, so the outcome rests on this too. A question is open on the band.')
# findings
def f(a,b):
    k=0
    for x in o['findings']:
        if a in x['statement']: x['statement']=x['statement'].replace(a,b); k+=1
    assert k==1,(k,a)
f("In the ttl_stage table the Probe stage of each trial carries the next trial's number, and seven files have no ttl_stage table at all.","In the ttl_stage table the Probe stage of each trial carries the number of the next trial, except that of the last trial, which keeps its own (1448 and 30 of 1478 Probe stages in 30 files); the Fixation stages carry their own trial's number. Seven files have no ttl_stage table at all.")
f('hold values of about +/- 150 and +/- 240 (1st to 99th percentile)','hold values of about -149 to 136 and, for the bipolar iEEG, -223 to 205 (1st to 99th percentile)')
f('its timestamps match the first 44 trials.','the timestamps of the 44 blocks equal the start times of the first 44 trials.')
GIN=sys.argv[1]=='gin'
if not GIN: f(' The G-Node deposit holds the same zeros.','')
f('these choices decide the outcomes of fig6-power-unchanged-individual-band, fig6-plv-maintenance-over-encoding and soz-plv-no-difference.','these choices decide the outcomes of fig6-power-unchanged-individual-band, fig6-plv-maintenance-over-encoding and soz-plv-no-difference. Which band was the individual frequency band of the later tests, the bins of significant PLV (Results) or the bins where the PLV differs between set sizes (Methods)? It decides soz-plv-no-difference and fig6-power-unchanged-individual-band.')
# round-1 reasons: the two omissions
V=o['verifications'][0]; r1={x['claim']:x for x in V['results']}
B15=' B15: the claims file defines the individual band as the significant PLV bins (Results), while the Methods give that name to the workload-difference band and say further analysis used it; this should be an open reading for the encoding, power and gradient claims.'
for c in ('fig6-plv-maintenance-over-encoding','fig6-power-unchanged-individual-band','fig6i-plv-posterior-gradient'): r1[c]['reason']+=B15
t=r1['fig3-probe-onset-not-movement']; a='P = 0.33 for window (a), and only'; assert a in t['reason']
t['reason']=t['reason'].replace(a,'P = 0.33 for window (a), and the button-aligned peak is higher for window (b) (P = 0.014); only')
# round 2
ALL='I agree with all 36 stated outcomes.'
COND=ALL[:-1]+', with these qualifications. Conditional on a complete run: the four dPCA outcomes do not come from a completed run of the submitted notebook, and I can confirm only that they follow from the saved outputs.'
RUN='The notebook has since run in full through tools/entry.py, first on the unchanged entry and again after this revision, and every number of the conclusions is confirmed. The README no longer says otherwise. '
Q=ALL[:-1]+', with these qualifications. '
S2={
'neurons-recorded':(Q+'The criterion does not define a partial outcome. The reason given is acceptable.','No change.'),
'fig2c-load-dependent-maintenance-neurons':(Q+'Holds in one of four selection/test combinations. The note omits that the unpaired selection with the cluster test also makes amygdala significant (P = 0.045). The 15% is still listed and not judged.','Both are now in the conclusion and the note. The question on the 15% was already asked.'),
'fig3e-probe-neurons-entorhinal':(ALL+' The note omits that the reproducing reading is the unpaired test. The paired test gives 46 neurons, outside 41 +/- 4.1.','Added to the conclusion and the note.'),
'fig3-probe-onset-not-movement':(ALL+' The deviation says "55 to 78%"; the highest printed value is 0.77. B10 is mostly resolved by the held-out test. For window (b), one half alone is not significant, and button-window coverage stays at 55 to 59%.','The deviation now says 55 to 77%. The part of the round-1 reason that had been left out, the higher button-aligned peak for window (b), was put back.'),
'fig4a-dpca-workload-separation':(COND,RUN+'The conclusion now says that the result on shuffled labels holds with the adopted z-score, and what the other gives.'),
'fig4b-speed-lowest-maintenance':(COND+' fig4b and fig4c rest on opposite z-score readings: fig4b is partial only with (b), fig4c is reproduced only with (a), no single dPCA run gives both, and neither the notebook nor the record says so. The kernel SD of 200 ms is stated and reasonable. The FWHM 1000 ms exception may be partly an edge effect: on constant-rate noise, the renormalized kernel gave a whole-fixation speed of about 0.79 of maintenance (0.95 at SD 200 ms), and the data give 0.96. "Under every kernel" fails for the inside part of fixation at FWHM 1000 ms, and no printed output shows the earlier result with zero padding.',
  RUN+'The opposite z-score readings are stated in both conclusions and notes. Constant-rate neurons were run through the same dPCA in the notebook (0.83 for the 1000 ms full width at half maximum, 0.93 for SD 200 ms, z-score (b)), and the conclusion says the exception can be an edge effect. The sentence on every kernel was corrected and the one on zero padding removed.'),
'fig4c-distance-largest-maintenance':(COND+' It rests on the z-score reading opposite to that of fig4b. "With 200 runs in most (not with SD 167 ms, P = 0.22)" also fails without regularization at SD 200 ms (P = 0.1999).',RUN+'Both points are now in the conclusion and the note.'),
'figs3d-hippocampus-loadings':(COND+' The deviation "no regularization" is wrong: cell 17 uses the adopted fit, which has cross-validated regularization.',RUN+'The deviation was corrected.'),
'fig5-subject1-plv-hippocampus-pz':(Q+'The criterion gives "partial" when the Pz parts hold and Fz fails. Under the adopted averaged tapers, a Pz part (the maximal pair) fails. Only per-taper PLV meets the partial rule literally, and the record should say so.','Stated in the conclusions of both notebooks and in the note.'),
'fig6-plv-all-subjects':(ALL+' The note is supported.','No change.'),
'tables1-plv-per-subject':(ALL+' "With the PLV the Methods define, values are in the paper\'s range (0.47 to 0.88)" is not supported: the Methods do not define the taper handling, and table S1 runs from 0.40 to 0.85.','The sentence was rewritten in the notebook and the note.'),
'fig6-plv-workload-eight-of-nine':(ALL+' "So the outcome is partial under all of them" (PLV notebook, cell 16) is not supported: readings with 5 or 6 subjects do not meet the partial rule (seven or nine). Cell 26 is correct.','Corrected. The PLV notebook prints how many readings give each count: 14 of 24 are partial and 10 do not meet the partial rule.'),
'fig6-plv-maintenance-over-encoding':(ALL+' The assumption of averaged tapers is stated and reasonable. The Results and the Methods define the individual band differently; table S1 labels the significant-PLV band "Individual PLV frequency band", which supports the claims file\'s reading, so my B15 is weaker than I put it.','No change to the outcome. The question on the band now cites the label in table S1, and B15 was added to the round-1 reason.'),
'fig6-power-unchanged-individual-band':(Q+"I said partially reproduced in round 1. The criterion has no partial outcome, so I accept the author's reading. It fails by one subject. The assumption of correct trials and 4 to 30 Hz is stated and reasonable. The adopted reading \"is one of a minority\" is true of all 24 readings; among the 12 with the adopted averaged tapers, 9 fail, so it is in the majority there.",'The sentence was corrected, the counts by tapers are printed in the PLV notebook, and they are in the note.'),
'fig6i-plv-posterior-gradient':(ALL,'No change to the outcome. B15 was added to the round-1 reason.'),
'soz-plv-no-difference':(ALL+' The assumption of averaged tapers is reasonable but incomplete. The outcome also rests on the band definition: with averaged tapers and the workload band, the smallest P is 0.0385, 0.0215 and 0.0320 for all trials, 1 to 40 Hz.','The band is now part of the assumption, in the conclusions of both notebooks, the note and a deviation, and the smallest P by tapers and band is printed. The question on the band names this claim.'),
'sfc-maintenance-over-encoding':(ALL+' The criterion lists N = 94 +/- 9.4 but does not judge it. The attempt has 121, outside tolerance.','No change to the outcome. A question on it was added for a reader.'),
}
res=[]
for x in o['outcomes']:
    a,b=S2.get(x['claim'],(ALL,'No change.'))
    res.append({'claim':x['claim'],'agrees':True,'outcome':x['outcome'],'reason':a,'response':b})
import datetime
o['verifications'].append({'date':V['date'],'kind':'agent','by':V['by'],
 'reviewed':"Round 2. The saved outputs of the executed notebooks with their conclusions and summaries, the README, this record, the claims file and the paper; the revised helpers were run on synthetic data and no notebook was rerun. Report in transcripts/boran-2019/verifier-2-report.md. Besides the points below it found sentences without support in the summary and the findings (the range of the iEEG values, the trial numbers of the Probe stages, the LFP timestamps of subject 2 session 5, the zeros in the G-Node deposit). "
 +("All are now printed in the first notebook." if GIN else "The first three are now printed in the first notebook or corrected. The statement on the G-Node deposit was removed from the finding, since its server refused requests during this revision and the output could not be added."),
 'results':res})
open(R+P,'w').write(yaml.dump(o,Dumper=ydump.D,sort_keys=False,width=100,allow_unicode=True))
E
cd $TMPDIR/w && python rec.py nogin && cd - >/dev/null; git diff --stat -- attempts; python tools/entry.py check entries/boran-2019
curl -sS -I "https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack" | head -1; date -u; grep -n "individual PLV\|Individual PLV" -r claims/boran-2019.yaml transcripts/boran-2019/*.md | cut -c1-300 | head
```

Result: the fetched text is not kept.

**Agent**

The G-Node server is still refusing requests, so I'll finish the README and questions while I wait.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/txt.py <<'E'
R=''
def ed(p,L):
    s=open(R+p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(R+p,'w').write(s)
ed('entries/boran-2019/README.md',[
('''About 21 minutes.
  Its numbers come from a development run of the same analysis code on cached data. The run through
  `tools/entry.py` was stopped after about 50 minutes in this notebook, because the parallel workers
  each started several threads. The first cell now limits them to one, and the notebook has not been
  run in full since that change.
''','''About 20 minutes.
'''),
('| Speed lowest in maintenance (Fig. 4B) | Partially reproduced (under one reading) |\n| Distance largest in maintenance (Fig. 4C); hippocampal loadings (fig. S3d) | Reproduced |',
 '| Speed lowest in maintenance (Fig. 4B) | Partially reproduced (with one reading of the z-score) |\n| Distance largest in maintenance (Fig. 4C) | Reproduced (with the other reading of the z-score) |\n| Hippocampal loadings (fig. S3d) | Reproduced |'),
('The phase locking outcomes rest on an assumption about the tapers; the PLV notebook shows which of\nthem depend on it.','The phase locking outcomes rest on an assumption about the tapers, and that of the SOZ claim also on the\ndefinition of the individual frequency band; the PLV notebook shows which of them depend on it.'),
])
ed('questions/boran-2019.yaml',[
('''further analysis focused on this individual frequency band" (Methods, Phase-locking value);
    "we used the frequency bins of significant PLV to define an individual frequency band" (Results).
''','''further analysis focused on this individual frequency band" (Methods, Phase-locking value);
    "we used the frequency bins of significant PLV to define an individual frequency band" (Results).
    Table S1 heads its column of the band of significant PLV "Individual PLV frequency band", which
    supports the reading of the claims file.
'''),
('''so the band can decide the outcome of the power claim. Found by the
    verifier in round 1.
''','''so the band can decide the outcome of the power claim. For
    soz-plv-no-difference (averaged tapers) no test is significant in the PLV band, and one is in the
    workload band with all trials and 1 to 40 Hz (P = 0.0385), so the band decides that outcome too.
    Found by the verifier in rounds 1 and 2.
'''),
])
s=open(R+'questions/boran-2019.yaml').read()
s=s.rstrip('\n')+'''
- claim: sfc-maintenance-over-encoding
  asked: 2026-12-28
  question: >-
    The claim lists 94 +/- 9.4 maintenance neurons with at least 100 spikes in both periods as an
    expected value, but the criterion judges only the percentages per frequency bin. Is the number
    meant to be judged?
  passage: >-
    N = 94, the number of maintenance neurons with at least 100 spikes during both maintenance and
    encoding (fig. S6b legend, as the criterion cites it).
  why: >-
    This attempt finds 121 such neurons, outside the tolerance. Found by the verifier in round 2; it
    does not change the outcome under the criterion as written.
'''
open(R+'questions/boran-2019.yaml','w').write(s)
E
python $TMPDIR/w/txt.py; python -c "
import yaml;[print(q['claim']) for q in yaml.safe_load(open('questions/boran-2019.yaml'))['questions']]"; python tools/entry.py check entries/boran-2019; grep -rn "—\|\brather\b" entries/boran-2019 attempts/boran-2019-01.yaml questions/boran-2019.yaml | cut -c1-200 | head; date -u
grep -n "Individual\|individual" claims/boran-2019.yaml | head -20; sed -i 's/@F@/0.83/; s/@S@/0.93/' $TMPDIR/w/nbedit.py; python $TMPDIR/w/nbedit.py; grep -c "@F@\|@S@" entries/boran-2019/*.ipynb
```

```
neurons-recorded
fig6-plv-maintenance-over-encoding
fig2c-load-dependent-maintenance-neurons
figs3d-hippocampus-loadings
sfc-maintenance-over-encoding
0 error(s)
Mon Dec 28 09:14:01 UTC 2026
11:# tissue SOZ or non-SOZ, scalp electrode with maximal PLV, PLV peak frequency, individual PLV
887:    8), with individual frequency bands whose lower bound lay in the theta-alpha range and which
893:    significant PLV indicated individual differences
918:    individual band is the contiguous run of significant bins around the peak. Open, the
971:    During maintenance, PLV in the individual frequency band was higher for set size 8 than
977:    individual frequency band (set size 4 versus set size 8; permutation test, P = 0.05; range,
1001:    individual band is significant. Table S1 lists subject 3 as not significant. Reproduced
1028:    the individual band is significant. Table S1 lists subject 4 as not significant. Reproduced
1030:- id: fig6-power-unchanged-individual-band
1032:    In the majority of subjects, iEEG and EEG power in the individual frequency band did not
1038:    individual frequency band during maintenance, which suggests that the differences in PLV were
1047:    individual band. Reproduced when at least five of nine subjects show no significant
1083:    bipolar channel; for each, the maximal PLV in the subject's individual band during
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1126-sciadv.aav3687.supp.pdf",
 "pages": "1-12"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for i in 1 2 3; do curl -sS -I "https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack" | head -1; curl -sS -I https://gin.g-node.org/ | head -1; sleep 15; done; date -u; grep -n "gin_" entries/boran-2019/*.ipynb | cut -c1-160
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv run --no-project --with pypdf python -I - paper/10.1126-sciadv.aav3687.supp.pdf <<'E' 2>&1 | tail -60
import sys,pypdf,re
r=pypdf.PdfReader(sys.argv[1])
for i,p in enumerate(r.pages):
    t=p.extract_text()
    if re.search(r'Table S1|frequency band|N ?= ?94',t): print('--- page',i+1); print(t[:2500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv run --no-project --with pypdf python -I - paper/10.1126-sciadv.aav3687.supp.pdf <<'E' 2>&1
import sys,pypdf,re
t=' '.join(p.extract_text() for p in pypdf.PdfReader(sys.argv[1]).pages); t=re.sub(r'\s+',' ',t)
for m in re.finditer(r'100 spikes|\b94\b',t): print(t[max(0,m.start()-250):m.end()+200]); print('--')
E
curl -sS -I https://gin.g-node.org/ | head -1; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python - <<'E'
p='questions/boran-2019.yaml'; s=open(p).read()
a='''    N = 94, the number of maintenance neurons with at least 100 spikes during both maintenance and
    encoding (fig. S6b legend, as the criterion cites it).
'''
assert a in s
s=s.replace(a,'''    "we included only neurons with at least 100 spikes during both maintenance and encoding (N = 94)
    to ensure convergence of the SFC estimate" (fig. S6b legend).
''')
s=s.replace('''Table S1 heads its column of the band of significant PLV "Individual PLV frequency band", which
    supports the reading of the claims file.''','''Table S1 heads the column of that band "Individual PLV frequency band" and the other column "PLV
    Workload dependence frequency band", which supports the reading of the claims file.''')
s=s.replace('For\n    soz-plv','For\n    soz-plv')
open(p,'w').write(s)
E
sed -n 35,75p questions/boran-2019.yaml; for i in $(seq 1 10); do c=$(curl -s -o /dev/null -w '%{http_code}' -I https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM); echo "$(date -u +%H:%M) $c"; [ "$c" != 403 ] && break; sleep 300; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dp.py <<'E'
import sys; sys.path.insert(0,'.')
import nbformat, pandas as pd, matplotlib; matplotlib.use('Agg')
import os
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, sternberg as S
# development check only: G-Node flags as printed by the earlier executed run; lambda search skipped; heavy cells 10 and 13 skipped
S.gin_electrodes=lambda: pd.DataFrame([(s,l,'','',True) for s,l in (('01','PHL1'),('05','PHR1'),('07','PHL1'),('09','PHL1'))],columns=['subject','label','gin_location','x','manual_entry'])
S.dpca_lambda=lambda *a,**k:(S.LAMBDAS[-1],S.LAMBDAS[::5],np.ones(6))
nb=nbformat.read('reproduce_boran_2019_dpca.ipynb',4)
for i in (1,2,3,4,6,7,9,14,18):
    print('#',i,flush=True); exec(nb.cells[i].source,globals())
E
cat > $TMPDIR/w/names.py <<'E'
import nbformat,ast,subprocess
for f,idx in (('reproduce_boran_2019.ipynb',6),('reproduce_boran_2019_plv.ipynb',15),('reproduce_boran_2019_dpca.ipynb',14)):
    nb=nbformat.read('entries/boran-2019/'+f,4)
    st=lambda src:{n.id for n in ast.walk(ast.parse(src)) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store)}
    old=set()
    try:
        h=nbformat.reads(subprocess.run(['git','show','HEAD:entries/boran-2019/'+f],capture_output=True,text=True).stdout,4); old=st(h.cells[idx].source) if h.cells[idx].cell_type=='code' else set()
    except Exception as e: print(e)
    new=st(nb.cells[idx].source)-old
    for j in range(idx+1,len(nb.cells)):
        c=nb.cells[j]
        if c.cell_type!='code': continue
        first={}
        for n in ast.walk(ast.parse(c.source)):
            if isinstance(n,ast.Name): first.setdefault(n.id,set()).add(type(n.ctx).__name__)
        for v in new&set(first):
            if first[v]=={'Load'}: print(f,'cell',j,'loads',v,'from new code or earlier')
        new-=st(c.source)
E
python $TMPDIR/w/names.py; date -u
( cd entries/boran-2019 && PYTHONDONTWRITEBYTECODE=1 ../../executed/boran-2019/.venv/bin/python $TMPDIR/w/dp.py > $TMPDIR/w/dp.log 2>&1; echo dp $? ) &
python tools/entry.py all entries/boran-2019 --output-dir $TMPDIR/w/run > $TMPDIR/w/run.log 2>&1 ; echo run $?; wait
grep -E "^(pass|FAIL)|HTTPError|error\(s\)" $TMPDIR/w/run.log | cut -c1-200; tail -25 $TMPDIR/w/dp.log | cut -c1-200; grep -A9 constant-rate $TMPDIR/w/dp.log | head -9; date -u
```

```
Mon Dec 28 10:05:46 UTC 2026
dp 0
run 1
[32m-> [39m[32m1167[39m     [38;5;28;01mraise[39;00m HTTPError(http_error_msg, response=[38;5;28mself[39m)
[31mHTTPError[39m: 403 Client Error: Forbidden for url: https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack
[32m-> [39m[32m1167[39m     [38;5;28;01mraise[39;00m HTTPError(http_error_msg, response=[38;5;28mself[39m)
[31mHTTPError[39m: 403 Client Error: Forbidden for url: https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack
[32m-> [39m[32m1167[39m     [38;5;28;01mraise[39;00m HTTPError(http_error_msg, response=[38;5;28mself[39m)
[31mHTTPError[39m: 403 Client Error: Forbidden for url: https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack
[32m-> [39m[32m1167[39m     [38;5;28;01mraise[39;00m HTTPError(http_error_msg, response=[38;5;28mself[39m)
[31mHTTPError[39m: 403 Client Error: Forbidden for url: https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM/info/refs?service=git-upload-pack
0 error(s)
FAIL  reproduce_boran_2019.ipynb  (57 s)
FAIL  reproduce_boran_2019_decoding.ipynb  (58 s)
FAIL  reproduce_boran_2019_dpca.ipynb  (75 s)
pass  reproduce_boran_2019_plv.ipynb  (127 s)
FAIL  reproduce_boran_2019_sfc.ipynb  (51 s)
SD 167 ms, regions (a), set-size component 2 (dPC6) [set size], signed, component flipped: hippocampus above entorhinal at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ra
SD 250 ms, regions (a), (a) dPC2 [set size], absolute: hippocampus above entorhinal at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus', 'hippoca
SD 250 ms, regions (a), (a) dPC2 [set size], signed: hippocampus above entorhinal at 200 of 200 ranks (Wilcoxon P = 1.4e-34), above amygdala at 200; highest at ranks 1 to 3: ['hippocampus
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cp -r entries/boran-2019/entry.yaml $TMPDIR/w/entry.orig.yaml
python - <<'E'
import os
p=os.environ['TMPDIR']+'/w/rec.py'; s=open(p).read()
a=s.index("RUN='"); b=s.index("\n",a)
s=s[:a]+'''RUN=("The notebook has since run in full through tools/entry.py, first on the unchanged entry and again after this revision, and every number of the conclusions is confirmed. " if FULL else
 "The entry as reviewed has completed a full run through tools/entry.py (all five notebooks, 2026-12-28, finished 08:38 UTC), and every dPCA number in the conclusions matches it. The revised entry could not be run in full, because the G-Node server that the notebook reads refused every request; the calculations reviewed are unchanged, and the one cell added here was run without the G-Node flags, which it does not use. ")+"The README was corrected. "'''+s[b:]
s=s.replace("import subprocess, yaml, ydump, sys\n","import subprocess, yaml, ydump, sys\nFULL=GIN=sys.argv[1]=='gin'\n").replace("GIN=sys.argv[1]=='gin'\nif not","if not")
s=s.replace("against 0.93 with SD 200 ms.'+SRC)","against 0.93 with SD 200 ms.'+SRC+('' if FULL else ' The constant-rate check was added after that run and run separately.'))")
open(p,'w').write(s)
R='entries/boran-2019/'
s=open(R+'README.md').read()
for a,b in [('phase locking. About 12 minutes.','phase locking. About 14 minutes.'),('(Fig. 4D to 4F). About 30 minutes.','(Fig. 4D to 4F). About 27 minutes.'),('electrode pairs. About 4 minutes.','electrode pairs. About 2 minutes.'),('LFP of 91 microwires. About\n  12 minutes.','LFP of 91 microwires. About\n  10 minutes.')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
n='''
All five notebooks completed a run through `tools/entry.py` on 2026-12-28, and the numbers in the
conclusions are from that run. The revision after it corrected text and added printed checks (the
stage numbers and LFP timestamps in the first notebook, neurons of constant rate in the dPCA one,
counts by taper reading in the PLV one). The PLV notebook has run in full since; the other four have not,
because the G-Node server they read refused all requests that day. The added checks were run on their own.
'''
open(R+'README.md','w').write(s.rstrip('\n')+'\n'+n)
s=open(R+'entry.yaml').read()
for f,o,m in (('.ipynb',12,14),('_decoding.ipynb',30,27),('_dpca.ipynb',21,20),('_plv.ipynb',4,2),('_sfc.ipynb',12,10)):
    i=s.index('reproduce_boran_2019'+f); j=s.index(f'runtime_minutes: {o}',i); s=s[:j]+f'runtime_minutes: {m}'+s[j+len(f'runtime_minutes: {o}'):]
open(R+'entry.yaml','w').write(s)
E
(cd $TMPDIR/w && python rec.py nogin); git diff entries/boran-2019/entry.yaml | grep "^[+-]"; python tools/entry.py check entries/boran-2019
git diff attempts | grep "^[-+]" | head -330 | cut -c1-210
```

**Agent calls Bash**

```bash
for i in $(seq 1 8); do c=$(curl -s -o /dev/null -w '%{http_code}' -I https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM); echo "$(date -u +%H:%M) $c"; [ "$c" != 403 ] && break; sleep 300; done
```

```
--- a/entries/boran-2019/entry.yaml
+++ b/entries/boran-2019/entry.yaml
-  runtime_minutes: 12
+  runtime_minutes: 14
-  runtime_minutes: 30
+  runtime_minutes: 27
-  runtime_minutes: 21
+  runtime_minutes: 20
-  runtime_minutes: 4
+  runtime_minutes: 2
-  runtime_minutes: 12
+  runtime_minutes: 10
0 error(s)
--- a/attempts/boran-2019-01.yaml
+++ b/attempts/boran-2019-01.yaml
-    With the unpaired selection and reading (a), 22 hippocampal maintenance neurons are load dependent
-    (paper 21 +/- 2.1), above the null (P = 0.001), and neither entorhinal cortex (P = 0.32) nor amygdala
-    (P = 0.12) is significant; their percentage, 17.9% of 123, is outside the 15 +/- 1.5% tolerance, which
-    the criterion does not judge. With the paired selection, 20 of 128 (15.6%) are within both tolerances
-    but amygdala is also significant (3 of 23, P = 0.031), which is partial under the criterion. Reading
[... 323 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

Still refused. While I wait, I'll check mechanically that every number in the result cells appears in the completed run's outputs, plus this session's outputs for the added checks.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nums.py <<'E'
import nbformat,re,os
T=os.environ['TMPDIR']; E='entries/boran-2019/'; X='executed/boran-2019/'
def outs(p): return '\n'.join((o.get('text') or o.get('data',{}).get('text/plain','')) for c in nbformat.read(p,4).cells if c.cell_type=='code' for o in c.outputs)
num=lambda s:[(m,float(m)) for m in re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?:e-\d+)?',s)]
allout={f:outs(X+f) for f in os.listdir(X) if f.endswith('.ipynb')}
allout['reproduce_boran_2019_plv.ipynb']+=outs(T+'/w/run/reproduce_boran_2019_plv.ipynb')
allout['reproduce_boran_2019_dpca.ipynb']+=open(T+'/w/dp.log').read()
for f in sorted(allout):
    vals=[v for _,v in num(allout[f])]; vs=set(vals)
    for i,c in enumerate(nbformat.read(E+f,4).cells):
        if c.cell_type!='markdown' or not c.source.lstrip().startswith('**Result'): continue
        miss=[]
        for m,v in num(c.source.replace(',','' ) if False else c.source):
            d=len(m.split('.')[1]) if '.' in m and 'e' not in m else 0
            tol=(0.5*10**-d+1e-9) if 'e' not in m else v*.1
            if not any(abs(v-x)<=tol or abs(v-100*x)<=tol for x in vs): miss.append(m)
        if miss: print(f[21:],i,miss)
E
python $TMPDIR/w/nums.py; curl -s -o /dev/null -w '%{http_code}\n' -I https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
for i in $(seq 1 9); do c=$(curl -s -o /dev/null -w '%{http_code}' -I https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM); echo "$(date -u +%H:%M) $c"; [ "$c" != 403 ] && break; sleep 290; done
```

Result: the fetched text is not kept.

**Agent**

The server never came back, so I'm finishing with the record as written. Final checks:

**Agent calls Bash**

```bash
python tools/entry.py check entries/boran-2019; python - <<'E'
import yaml,subprocess
a=yaml.safe_load(subprocess.run(['git','show','HEAD:attempts/boran-2019-01.yaml'],capture_output=True,text=True).stdout); b=yaml.safe_load(open('attempts/boran-2019-01.yaml'))
import collections
print([x['outcome'] for x in a['outcomes']]==[x['outcome'] for x in b['outcomes']], collections.Counter(x['outcome'] for x in b['outcomes']), any('proposed' in x for x in b['outcomes']), [len(v['results']) for v in b['verifications']])
E
git status --short | grep -v " tools/\| docs/\| schemas/"; grep -n "—\|\brather\b" entries/boran-2019/* attempts/boran-2019-01.yaml questions/boran-2019.yaml | head -3; tail -9 entries/boran-2019/README.md; git diff --stat -- claims; date -u
```

```
0 error(s)
True Counter({'reproduced': 18, 'partially_reproduced': 10, 'not_reproduced': 7, 'blocked': 1}) False [36, 36]
 M attempts/boran-2019-01.yaml
 M entries/boran-2019/README.md
 M entries/boran-2019/entry.yaml
 M entries/boran-2019/reproduce_boran_2019.ipynb
 M entries/boran-2019/reproduce_boran_2019_dpca.ipynb
 M entries/boran-2019/reproduce_boran_2019_plv.ipynb
 M entries/boran-2019/sternberg.py
 M questions/boran-2019.yaml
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
[... 12 more lines not kept]
```

**Agent**

The round-2 revision is written and no outcome changed, but **I couldn't re-run the full revised entry**. The G-Node server returned "403 Forbidden, administrative rules" to every request from 09:05 to 11:31 UTC, and four of the five notebooks read from it. I did not try to get around the block.

`entry.py check` gives 0 errors. Outcomes stay at 18 reproduced, 10 partially reproduced, 7 not reproduced and 1 blocked, with nothing under `proposed`, so no third round is needed.

**The verifier's main point (dPCA)**
- `executed/` holds a complete run of all five notebooks, finished at 08:38 UTC on the exact entry the verifier reviewed. Every dPCA number in the conclusions matches it, and so do the numbers in the other notebooks.
- On the revised entry, `entry.py all` passes only the PLV notebook. The other four stop at the G-Node request.
- The analysis code behind the existing results is unchanged. I ran the new checks separately, and they work.

**Corrected**
- **Fig. 4B and 4C:** both now say they need opposite z-score readings, so no single dPCA run gives both outcomes.
- **Seizure onset zone claim:** its assumption now includes the band definition as well as the tapers.
- **Subject 1 PLV:** the notes say only per-taper PLV meets the partial rule literally.
- **Section 2 of the report:** the unsupported sentences are fixed in the notebooks, README and record. The two omissions from the round-1 reasons are restored.

**Added**
- **Edge effect:** neurons with a constant firing rate were put through the same dPCA. The widest kernel alone lowers fixation speed to 0.83 of maintenance (0.93 with the adopted kernel). The Fig. 4B exception at that width (0.96) can therefore be an edge effect.
- **Printed checks:** Probe stage numbering, the LFP timestamps of subject 2 session 5, and power and SOZ counts by taper reading.
- **Questions for a reader:** a new one on whether N = 94 in the spike-field claim should be judged. The band question now cites the table S1 heading.

**Not done**
- **Full re-run:** `python tools/entry.py all entries/boran-2019` still has to be run once G-Node answers. The README and the record say so, and both need updating after it passes.
- **G-Node zeros:** I removed the statement that the deposit "holds the same zeros" for subject 8 session 5, because I couldn't add the output that would show it.

## End of run

53 turns, 152 minutes, $4.30 at API prices, result: success.
