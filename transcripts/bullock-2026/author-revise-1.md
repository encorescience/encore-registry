# bullock-2026 · author-revise-1 · run 51929891121

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/bullock-2026 paper questions transcripts/bullock-2026 | head -80; cat transcripts/bullock-2026/verifier-1-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17d2ce02-7065-4056-9b43-556f185fb815/tool-results/bcizh5488.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Sat Dec 26 09:58:02 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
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
[... 205 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17d2ce02-7065-4056-9b43-556f185fb815/tool-results/bcizh5488.txt"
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
ls attempts | grep bullock; ls claims questions executed targets transcripts/bullock-2026 | grep -i bullock; ls -la transcripts/bullock-2026 executed/*bullock* entries/bullock-2026; cat entries/bullock-2026/entry.yaml entries/bullock-2026/README.md entries/bullock-2026/requirements.in; wc entries/bullock-2026/*; nproc; free -g; df -h .
```

```
bullock-2026-01.yaml
bullock-2026.yaml
bullock-2026
transcripts/bullock-2026:
entries/bullock-2026:
total 276
drwxr-xr-x   2 runner runner   4096 Dec 26 09:44 .
drwxr-xr-x 571 runner runner  20480 Dec 26 09:44 ..
-rw-r--r--   1 runner runner   4476 Dec 26 09:44 README.md
-rw-r--r--   1 runner runner    815 Dec 26 09:44 entry.yaml
-rw-r--r--   1 runner runner  23260 Dec 26 09:44 lombard.py
-rw-r--r--   1 runner runner  90237 Dec 26 09:44 reproduce_bullock_2026.ipynb
-rw-r--r--   1 runner runner     53 Dec 26 09:44 requirements.in
-rw-r--r--   1 runner runner 118986 Dec 26 09:44 requirements.lock.txt

executed/bullock-2026:
total 364
drwxr-xr-x 3 runner runner   4096 Dec 26 09:22 .
drwxr-xr-x 3 runner runner   4096 Dec 26 09:57 ..
-rw-r--r-- 1 runner runner    317 Dec 26 09:22 .clean-run.json
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bullock-2026-01.yaml | head -c 60000; date -u
```

```
<persisted-output>
Output too large (35.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/17d2ce02-7065-4056-9b43-556f185fb815/tool-results/bvze7tck2.txt

Preview (first 2KB):
schema_version: 3
id: bullock-2026-01
datasets:
- archive: figshare
  id: '32209947'
  version: '1'
  doi: 10.6084/m9.figshare.32209947.v1
  relation: primary
paper: doi:10.1038/s41467-026-77937-8
date: 2026-12-26
entry: bullock-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/bullock-2026/lombard.py
```

```
"""Loading and measures for the figshare deposit of Bullock, Vissani, Bush et al. (2026), item 32209947, version 1.

The deposit holds six parquet files of three participants, DM1015, DM1033 and DM1037: one table of LFP broadband
gamma power per participant and one table of unit firing rates per participant and run, all at 100 Hz. Each table is
a stack of windows of 882 (LFP) or 900 (firing rate) samples around each stimulus onset, so neighbouring windows
overlap and one sample can be in the table twice. A trial is one such window here.

Where each parameter comes from. "Methods", "Results" and "legend" are the paper's (doi:10.1038/s41467-026-77937-8).
"A04v5" is A04v5_analyze_all_trials_bandpower_table.R and "A06" is A06_dpca.m, in the folder
20230524-subctx-lfp-group-PLB of github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. "Criterion" is the claim's criterion in claims/bullock-2026.yaml.
"""
import hashlib
import io
import json
import re
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
[... 446 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
d=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb'))
for i,c in enumerate(d['cells']):
    print(f"\n#### {i} {c['cell_type']} {c['metadata'].get('tags')} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
        print('--out--'); print(t)
E
wc $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
1598  17956 121616 /tmp/claude-1001/nb.txt

#### 0 markdown None id=0f5f89d6
# Reproducing Bullock, Vissani, Bush et al. (2026) from figshare 32209947

Paper. Bullock, Vissani, Bush et al. (2026). Independent basal ganglia neural populations encode speech production and ambient-noise levels. *Nature Communications*. [doi:10.1038/s41467-026-77937-8](https://doi.org/10.1038/s41467-026-77937-8). The claims file was written from the full text of the version of record (PubMed Central, PMC13710957), without the supplement.

Dataset. [figshare:32209947](https://doi.org/10.6084/m9.figshare.32209947.v1), version 1. The paper does not name this item, so it cites no version. Version 1 is the most recent published version and the only one seen.

What it holds. High-gamma power (BGA) of LFP contacts and firing rates of single units for 3 of the paper's 23 participants, with trial events, voice intensity and pitch. One participant had a GP target and two had STN. There are 10 LFP site-runs of the paper's 100, and 4 units with data of its 58, all in STN.

Outside input. The DBS target of each participant is not in the deposit. It is read from `A01_00_subject-metadata.tsv` in the paper's [code repository](https://github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN) at commit 5172e0b. Claims marked "with labels" use it and depend on the link claim.

Which claims are tested. With so small a part of the data, some tests can give only one answer. A claim is tested here when the deposited data could in principle give each outcome its criterion names as reproduced or not. It is blocked when something it needs is missing, or when no result could reach the paper's threshold or tolerance with the participants, sites or units deposited. This rule is this attempt's own, as the protocol has none. The section on blocked claims shows the limits.

Names. "A04v5" and "A06" are the paper's scripts `A04v5_analyze_all_trials_bandpower_table.R` and `A06_dpca.m`. The claims file names tw
[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 57500 $TMPDIR/nb.txt | tail -c +29000
```

**Agent calls Bash**

```bash
head -c 86500 $TMPDIR/nb.txt | tail -c +57500
```

```
004 to 0.008, so leaked babble does not account for the 0.049 to 0.089 found in speech.

#### 17 markdown None id=d4d5655d
## The effect in every participant

`fig1e-lombard-every-participant`. Every one of the 23 participants showed the increase in voice intensity in NOISE.

> All (23/23) participants showed the effect (unpaired t-test within participant, alpha = 0.05 threshold

(Results, Participants spoke louder in the presence of ambient noise, paragraph 2; Figure 1E)

Two-sided unpaired t-tests over trials, with runs pooled (a) or single (b).

#### 18 code ['claim:fig1e-lombard-every-participant'] id=13e8900a
for by in (["subject"], ["subject", "run"]):
    ok = []
    for k, g in beh.groupby(by):
        a, b = g.speech[g.noise == 1], g.speech[g.noise == 0]
        p = stats.ttest_ind(a, b).pvalue
        ok.append(p < 0.05 and a.mean() > b.mean())
[... 392 more lines not kept]
```

```
M.mean(0), color=col, lw=2, label=f"{r} ({len(M)} sites)")
        lo_y, hi_y = min(lo_y, M.mean(0).min()), max(hi_y, M.mean(0).max())
for v in (0, 2, 3):
    ax.axvline(v, color=INK, lw=0.8, ls="--")
ax.axhline(0, color=INK, lw=0.8)
ax.set(xlabel="warped time (s): stimulus on 0, off 2, speech on 3, off 5.3", ylabel="BGA minus baseline\n(log10 power)", title="INC task-active LFP sites, model (b), s2")
ax.legend(frameon=False); plt.tight_layout(); plt.show()
print(f"plotted range {lo_y:.3f} to {hi_y:.3f}")
--out--
model (a), s1, GP: n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap
model (a), s1, STN: n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s
model (a), s2, GP: n=1, no bootstrap | n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap | n=1, no bootstrap
model (a), s2, STN: n=4: 15 bins, longest run 5 from 0.25 s | n=4: 16 bins, longest run 5 from 0.25 s | n=4: 17 bins, longest run 6 from 0.20 s | n=4: 17 bins, longest run 6 from 0.20 s | n=4: 16 bins, longest run 6 from 0.20 s
model (b), s1, GP: n=1, no bootstrap | n=1, no bootstrap | n=0, no bootstrap | n=1, no bootstrap | n=1, no bootstrap
model (b), s1, STN: n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s
model (b), s2, GP: n=2: 5 bins, longest run 2 from 0.05 s | n=2: 5 bins, longest run 2 from 0.05 s | n=1, no bootstrap | n=3: 2 bins, longest run 1 from 0.10 s | n=3: 1 bins, longest run 1 from 0.65 s

--out--
model (b), s2, STN: n=5: 18 bins, longest run 6 from 0.20 s | n=5: 18 bins, longest run 6 from 0.20 s | n=5: 17 bins, longest run 6 from 0.20 s | n=5: 18 bins, longest run 6 from 0.20 s | n=5: 17 bins, longest run 6 from 0.20 
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +86500 $TMPDIR/nb.txt | head -c 29500;
```

```
bplots(figsize=(6.5, 2.6))
ax.plot(TIME, keep, color=BLUE, lw=2)
for v in (0, 2, 3):
    ax.axvline(v, color=INK, lw=0.8, ls="--")
ax.axhline(0, color=INK, lw=0.8)
ax.set(xlabel="warped time (s)", ylabel="projection minus\nits mean before 0", title="First condition-independent LFP component")
plt.tight_layout(); plt.show()
print(f"plotted range {keep.min():.3f} to {keep.max():.3f}")
--out--
drift methods 0      (1) stimulus mean -0.024 of peak; (2) last upward crossing 2.88 s; (3) peak 4.66 s; (4) middle 0.72, last 0.61 of peak; parts met [np.True_, np.False_, np.False_, np.True_]
drift methods 1000   (1) stimulus mean -0.024 of peak; (2) last upward crossing 2.88 s; (3) peak 4.66 s; (4) middle 0.72, last 0.61 of peak; parts met [np.True_, np.False_, np.False_, np.True_]
drift methods 2000   (1) stimulus mean -0.018 of peak; (2) last upward crossing 2.88 s; (3) peak 4.66 s; (4) middle 0.73, last 0.62 of peak; parts met [np.True_, np.False_, np.False_, np.True_]
drift methods 3000   (1) stimulus mean -0.018 of peak; (2) last upward crossing 2.88 s; (3) peak 4.66 s; (4) middle 0.73, last 0.62 of peak; parts met [np.True_, np.False_, np.False_, np.True_]
drift methods 4000   (1) stimulus mean -0.018 of peak; (2) last upward crossing 2.88 s; (3) peak 4.66 s; (4) middle 0.73, last 0.62 of peak; parts met [np.True_, np.False_, np.False_, np.True_]
drift methods paper  (1) stimulus mean -0.002 of peak; (2) last upward crossing 2.88 s; (3) peak 4.66 s; (4) middle 0.76, last 0.64 of peak; parts met [np.True_, np.False_, np.False_, np.True_]
drift code    0      (1) stimulus mean -0.024 of peak; (2) last upward crossing 2.88 s; (3) peak 4.66 s; (4) middle 0.72, last 0.61 of peak; parts met [np.True_, np.False_, np.False_, np.True_]
drift code    1000   (1) stimulus mean -0.024 of peak; (2) last upward crossing 2.88 s; (3) peak 4.66 s; (4) middle 0.72, last 0.61 of peak; parts met [np.True_, np.False_, np.False_, np.True_]
drift code    2000   (1) stimulus mean -0.019 of peak;
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +116000 $TMPDIR/nb.txt; tail -c +2000 attempts/bullock-2026-01.yaml | head -c 22000
```

```
`fig2d-stn-gp-divergence` in particular meet their criteria on one GP contact recorded in two runs.

| Claim | Outcome |
|---|---|
| fig1d-lombard-intensity | reproduced |
| fig1e-lombard-every-participant | reproduced |
| lombard-spl-increase | blocked: data missing |
| figs1-f0-increase | reproduced |
| figs1-vowel-duration-increase | blocked: data missing |
| figs1-vowel-space-expansion | blocked: data missing |
| figs2-respiration-depth | blocked: data missing |
| epoch-durations | reproduced |
| fig1f-warping-aligns-intensity | reproduced |
| figs4-updrs-off-no-correlation | blocked: data missing |
| figs4-updrs-medication-no-correlation | blocked: data missing |
| figs5-targets-similar-behavior | blocked: data missing |
| figs7-beta-desynchronization | blocked: data missing |
| fig2b-lfp-positive-only | reproduced |
| fig2c-su-inc-dec-counts | blocked: data missing |
| fig2d-lfp-speech-activation | partially reproduced |
[... 404 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24000 attempts/bullock-2026-01.yaml; grep -l verifications attempts/*.yaml | head -3; cat questions/bullock-2026.yaml 2>/dev/null
```

**Agent calls Bash**

```bash
wc claims/bullock-2026.yaml; head -c 29000 claims/bullock-2026.yaml
```

```
1131  9958 66714 claims/bullock-2026.yaml
# Claims for Bullock, Vissani, Bush et al. (2026), "Independent basal ganglia neural populations
# encode speech production and ambient-noise levels", Nature Communications,
# doi:10.1038/s41467-026-77937-8.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record, full text from PubMed Central (PMC13710957, JATS XML
# flattened), with the main text, figure legends and Methods. No PDF was supplied, so no figure was
# seen. The Supplementary Information (Supplementary Figs. 1 to 11, Supplementary Tables 1 and 2),
# the Source Data files and the peer review file are cited but were not supplied and were not read.
# Claims on supplementary figures rest on the sentences and p-values the main text prints for them.
# Findings whose numbers are only in the supplement (unit quality in GP against STN, and waveform
# shape of INC against DEC units, Supplementary Fig. 7) have no claim.
#
# CODE READ. github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
# 5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. It holds preprocessing and figure scripts. Those used
# below are "A04v5" (20230524-subctx-lfp-group-PLB/A04v5_analyze_all_trials_bandpower_table.R, for
# LFP and units), "A06" (A06_dpca.m in the same folder) and "B01"
[... 447 more lines not kept]
```

```
Exit code 1
nits
  outcome: blocked
  blocked_by: data_missing
  notes: Depends on fig3f-su-proportions, blocked. In the deposit 1 of 4 units and 0 of 10 LFP site-runs
    are NOISE-modulated under both readings, the paper's direction, resting on one unit. Looked for in
    the deposit the paper names (DABI U01NS117836), which gives an anonymous request an empty page, and
    in the paper's code repository, which does not hold these data.
- claim: figs9-su-noise-both-signs
  outcome: blocked
  blocked_by: data_missing
  notes: Depends on fig3f-su-proportions, blocked. One unit is NOISE-modulated (lower rate in NOISE),
    and two are needed. Looked for in the deposit the paper names (DABI U01NS117836), which gives an anonymous
    request an empty page, and in the paper's code repository, which does not hold these data.
- claim: fig3f-su-anticorrelated
  outcome: blocked
  blocked_by: data_missing
  notes: Depends on fig3f-su-proportions, blocked. 4 units are too few for the test. Looked for in the
    deposit the paper names (DABI U01NS117836), which gives an anonymous request an empty page, and in
    the paper's code repository, which does not hold these data.
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29000 claims/bullock-2026.yaml | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +58500 claims/bullock-2026.yaml | head -c 29500
```

```
s. Reproduced when at least one unit
    increases and at least one decreases, and the fraction of units modulated is above that of LFP
    sites. The fractions are reported, as the paper gives none.
- id: fig2e-su-peak-times
  statement: The firing-rate peak of increasing units coincided with speech onset in STN (0.33 s, interval
    including 0) and came after it in GP (0.64 s).
  source: Results, STN and GP are modulated by speech production, paragraph 6; Figure 2E, right
  quote: STN SU-FR time-to-peak was coincident with SPEECH onset (bootstrap across units, 95% CI [−0.11,
    0.77] s, mean 0.33 s). GP SU-FR time-to-peak was after SPEECH onset (Fig. 2E , right; bootstrap
    across units, 95% CI [0.29, 1.01] s, mean 0.64 s)
  data: with_labels
  depends_on:
  - participant-target-link
  - fig2c-su-inc-dec-counts
  statistics:
  - about: STN time of peak from speech onset
    test: bootstrap across units
    ci:
      level: 0.95
      low: -0.11
[... 526 more lines not kept]
```

```
on of single units, NOISE against QUIET could be decoded above chance through
    the whole trial, with a mean accuracy of 77%.
  source: Results, Population analysis demixes and decodes, paragraph 7; Figure 4, decoding accuracy panel
    for SU-FR
  quote: In SU-FR, decoding accuracy was higher and more consistent than for LFP-BGA, exceeding the
    significance threshold for the entire duration of the trial window (Fig. 4G ). Average decoding
    accuracy was 77% across the trial
  depends_on:
  - fig4-first-component-condition-independent
  expected:
    quantity: mean decoding accuracy over the trial, units
    value: 77
    tolerance: 7.7
    unit: percent
  criterion: The toolbox's dpca_classificationAccuracy on the first NOISE component, with held-out
    pseudo-trials, units not recorded simultaneously, 101 repetitions, and dpca_classificationShuffled
    with 123 shuffles (A06; the Methods say standard parameters). Two readings of the threshold, (a) the
    upper 95% confidence bound of the shuffles (Fig. 4 legend; the 97.5th percentile), and (b) A06's
    plot, their 95th percentile. Reproduced when the mean is within tolerance and accuracy is above the
    threshold in all 100 bins under one reading; partially reproduced when the mean is within tolerance
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import yaml,glob
n=0
for f in sorted(glob.glob('attempts/*.yaml')):
    t=open(f).read()
    if 'verifications:' in t and 'pilot-20' in t:
        i=t.index('\nverifications:'); print(f); print(t[i:i+3500]); n+=1
        if n==2: break
E
python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(d['properties'].get('verifications'),indent=1)[:5000])"; grep -n "depends\|blocked\|verif\|proposed" tools/entry.py tools/*.py | head -70; ls summaries | head; ls summaries | grep -i bullock
```

```
Sat Dec 26 09:59:05 UTC 2026
attempts/adams-2017-01.yaml

verifications:
- date: '2026-12-03'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The first executed notebook with the conclusion cells and the summary removed, the
    helper module tappy.py and the claims file, with the paper's full text. The verifier re-ran parts of
    the analysis (evaluate and welch_anova on pure-noise features, a hand-written Welch ANOVA, synthetic
    separable data) and checked the nqmitcsxpd file list. It had no attempt record. Its report is
    transcripts/adams-2017/verifier-1-report.md.
  results:
  - claim: table3-all-participants
    agrees: true
    outcome: reproduced
    reason: Cell 16 gives 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are
      within tolerance (Mild 64 against 68 +/- 6.8).
    response: No change.
  - claim: table3-analysis-subset
[... 278 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; cd $TMPDIR/code; B=https://raw.githubusercontent.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320/20230524-subctx-lfp-group-PLB; for f in A06_dpca.m A04v5_analyze_all_trials_bandpower_table.R; do curl -sS -m 60 -o $f $B/$f; done; wc *; cat A06_dpca.m | head -220; grep -n -i "bootstrap\|should be set\|n_bootstrap\|shuffle\|block" A04v5*.R | head -80; cd - >/dev/null; grep -n -i "source data\|data availab" paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/code; B=https://raw.githubusercontent.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320/20230524-subctx-lfp-group-PLB; for f in A06_dpca.m A04v5_analyze_all_trials_bandpower_table.R; do curl -sSf --retry 5 --retry-all-errors --retry-delay 5 -m 60 -o $f $B/$f; done; wc *; cat A06_dpca.m | head -230
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n -i "bootstrap\|should be set\|shuffle\|block\|find_first_sig\|noise_type_block" A04v5*.R | cut -c1-220 | head -120
```

**Agent calls Bash**

```bash
grep -n -i "bootstrap\|sliding\|cross-valid\|lambda\|blocks\|artifact" paper/*.txt | cut -c1-1800
```

```
Sat Dec 26 09:59:12 UTC 2026
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
   17    36   470 A04v5_analyze_all_trials_bandpower_table.R
  783  2928 31990 A06_dpca.m
  800  2964 32460 total
%% To do 
% - compare DLPFC with and without loudness
% - scan wider range of lambdas
% - for SU data--can we decode? 
%% Basic setup 
clc;
clear all;
close all;
tStart = tic;
[... 222 more lines not kept]
```

```
Shell cwd was reset to
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/code; grep -n -i "optimizeLambda\|numRep\|lambdas\|noiseCov\|NUM_S\|normal\|zscore" A06_dpca.m | cut -c1-200 | head -60
```

```
3:% - scan wider range of lambdas
217:NUM_SUBSAMPLES = 100;
218:NUM_SHUFFLES = 100;
467:    optimalLambdas_filename = fullfile(PATH_FIGUREOUTPUT, ['A06_optimalLambdas_' log_hash '.mat']); 
468:    if ~isfile(optimalLambdas_filename)
469:        optimalLambda = dpca_optimizeLambda(Xavg, X, trialNum_all, ...
472:            'lambdas', lams, ...
473:            'numRep', NUM_SUBSAMPLES, ...  % increase this number to ~10 for better accuracy
474:            'filename', optimalLambdas_filename);
476:        load(optimalLambdas_filename)
524:        'numRep', nrep, ...        % increase to 100
533:        'numRep', nrep, ...        % increase to 100
545:%         'numRep', NUM_SUBSAMPLES, ...        % increase to 100
552:%         'numRep', NUM_SUBSAMPLES, ...        % increase to 100
553:%         'numShuffles', NUM_SHUFFLES, ...
677:pd = fitdist(NeuronEncoding_Lombard,'Normal ');
686:pd = fitdist(NeuronEncoding_TimeCourse,'Normal ');
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; B=https://raw.githubusercontent.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320/20230524-subctx-lfp-group-PLB; curl -sSf --retry 4 --retry-all-errors --retry-delay 2 -m 20 --compressed -o A04.R $B/A04v5_analyze_all_trials_bandpower_table.R; wc A04.R; grep -n -i "bootstrap\|should be set\|shuffle\|block\|find_first_sig" A04.R | cut -c1-200 | head -90
```

**Agent calls Bash**

```bash
sed -n 240,330p tools/entry.py; ls -a executed/bullock-2026/.venv/bin | head -20; cat executed/bullock-2026/.clean-run.json; cat .gitignore | head -30; git status --short | head
```

```
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
curl: (22) The requested URL returned error: 503
  4752  19080 191393 A04.R
970:  mutate(block_id = ceiling((trial_id)/10)) %>%
971:  group_by(noise_type, block_id) %>%
1162:  # --this interferes with the blockwise shuffle algorithm
1257:    mutate(block_id = ceiling((trial_id)/10)) %>%
1258:    group_by(noise_type, block_id) %>%
1334:  # # alternatively, shuffle noise_type variable block-wise
1335:  # shuffle_blockwise <- function(df) {
1337:  #     mutate(block_id = floor((trial_id-1) / 10)) %>%
1339:  #   blocks_shuffled <- df %>%
1340:  #     select(noise_type, block_id) %>% 
1342:  #     mutate(block_id_shuffle = sample(block_id)) %>%
1347:  #     group_by(block_id) %>%
1348:  #     left_join(blocks_shuffled, by = join_by(block_id)) %>%
1349:  #     # turn noise_type_shuffle into noise_type
1350:  #     relocate(value_shuffle) %>% 
[... 45 more lines not kept]
```

```
report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
        code = code_of(path)
        for dandiset in dandisets:
            if dandiset not in code and dandiset not in helper_code:
                report.error(rel / name, f"neither the notebook nor a helper names dataset {dandiset}")
            version = versions[dandiset]
            if version and version not in code and version not in helper_code:
                report.error(rel / name, f"neither the notebook nor a helper names version {version} "
                                         f"of dataset {dandiset}, which entry.yaml pins")
        _derivation_checks(report, rel / name, code)
    for name in helpers:
        if (entry_dir / name).is_file():
            _derivation_checks(report, rel / name, (entry_dir / name).read_text())

    # Claims and attempts that go with this entry.
    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
    for path in claims_paths():
        data = validate(report, path, "claims") or {}
        ids = {c["id"] for c in data.get("claims", [])}
        claims_by_target[claims_target(data)] = ids
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 1150,1175p A04.R; sed -n 1330,1480p A04.R; sed -n 1895,2140p A04.R
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 2538,2575p A04.R; sed -n 2940,3060p A04.R; sed -n 440,556p A06_dpca.m; grep -n "loud3rd\|ntile\|low3rd" A04.R | cut -c1-200 | head -40
```

```
ggsave(filename=glue('{PATH_FIG}/A04v5_s1_DM1015-case-study_scatter_binwidth-{bin_width}_shift-{lag_bins}.pdf'), dpi=300, width=6, height=4, units='in', create.dir = TRUE)




# Fit conditions LM: here we take the residuals from the time LM ----
fit_lm_conditions <- function(df, is_quality_control=FALSE) {
  # df <- lmtime_results_channelwise$data[[39]] ℹ In group 27: `subject_id = "DM1015"`, `run_id = 3`, `channel = "micro_m_2"`.
  # browser()
  
  
  # we have to massage the df to ensure that trials don't have more than 2 samples
  # --this interferes with the blockwise shuffle algorithm
  # also ensure here that we have enough trials for statistics
  ngrp_trl <- df %>% group_by(trial_id) %>% summarize(ngrp_trl = n())
  df <- df %>% 
    left_join(ngrp_trl, by = join_by(trial_id)) # %>% 
    # filter(!(ngrp_trl==3 & row_number()==1 & epoch=="BSLN")) %>%
    # filter(!(ngrp_trl==1))
  ngrp_trlepoch <- df %>% group_by(trial_id, epoch) %>% summarize(ngrp_trlepoch = n())
[... 404 more lines not kept]
```

```
num_boot <- 100
alpha <- 0.05

bootstrap_diff <- function(df, nboot = num_boot) {
  replicate(nboot, {
    stn <- df %>% filter(region_clean == "STN") %>% pull(value) %>% sample(replace = TRUE)
    gp  <- df %>% filter(region_clean == "GP")  %>% pull(value) %>% sample(replace = TRUE)
    
    mean(gp, na.rm = TRUE) - mean(stn, na.rm = TRUE)
  })
}

df_boot_input <- tmp_plot3 %>%
  filter(region_clean %in% c("STN", "GP"), 
         time > twin[1], time < twin[2]) %>%
  group_by(time, subject_id, run_id, channel, region_clean) %>%
  summarize(value = mean(eeg_mean, na.rm = TRUE), .groups = "drop")

boot_results <- df_boot_input %>%
  group_by(time) %>%
[... 294 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; sed -n 372,415p A04.R; sed -n 2280,2330p A04.R; cd ~/work/encore-registry/encore-registry
cat > $TMPDIR/e1.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/bullock-2026")
import numpy as np,pandas as pd,lombard as L,warnings
warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
files,_=L.load_files(); T=L.load_targets(); sites=[s for s in L.load_sites(files,T) if s.usable]
W=pd.concat([L.windows(d).assign(f=n[:12]+n[-12:]) for n,d in files.items()])
print(W.groupby("f").bsln.describe().round(2)); 
for n,d in files.items():
    w=L.windows(d); m=w.n.iloc[0]
    sen=(d.beh_sentence==1).to_numpy(); itg=(d.beh_itg==1).to_numpy(); t=d.time_t0.to_numpy()[:m]
    nr=[]; share=[]; gap=[]
    for r in w.itertuples():
        rr=[(i,j) for i,j in L.runs_of(sen[r.start:r.start+m]) if t[i]>r.on+r.off-.5]
        nr.append(len(rr)); share.append(itg[r.start:r.start+m][(t>=r.on-1)&(t<r.on)].mean())
        if len(rr)>1: gap.append(round(t[rr[1][0]]-t[rr[0][1]],2))
    q=w.groupby("run").noise.apply(lambda x:"".join(map(str,x.to_numpy()[::10])))
    print(n[:45],"speech runs/trial",np.bincount(nr),"gaps",sorted(gap)[:5],"itg share",np.quantile(share,[0,.05,.5,1]).round(2),"blocks",q.to_dict(), [bool((w[w.run==k].noise.to_numpy().reshape(8,10).std(1)==0).all()) for k in q.index])
ends=np.round(np.arange(.3,2.01,.1),2)
def job(i):
    s=sites[i]; R=s.drift_free("methods"); ac=[]
    X=R-np.nanmean(R,1,keepdims=True)
    v=np.nanmean(X**2); a=[np.nanmean(X[:,k:]*X[:,:-k])/v for k in (1,2,5,10,20,50)]
    rng=np.random.default_rng(i); res={}
    mu={"speech":None}
    # residual after removing the locked mean, then sign flip per trial
    out=[]
    for lock,e,x in (("speech",L.CENTERS,s.ts),("stimulus",ends,s.t)):
        ed=np.arange(-3,7.01,.05); c=np.nanmean(L.binned(x,R,ed),0); k=np.clip(np.digitize(x,ed)-1,0,len(c)-1)
        Z=R-np.where(np.isfinite(c[k]),c[k],0)
        for q in("s1","s2"):
            h=[L.sliding(s,Z*rng.choice([-1,1],len(Z))[:,None],q,lock,e)["type"]!="ns" for _ in range(100)]
            out.append(np.mean(h))
    return s.id,np.round(a,2),out
t0=time.time()
with ProcessPoolExecutor(4) as p:
    for r in p.map(job,range(len(sites))): print(*r)
print(time.time()-t0)
E
date -u; time timeout 600 executed/bullock-2026/.venv/bin/python $TMPDIR/e1.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/bullock-2026")
import numpy as np,pandas as pd,lombard as L,warnings
warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
files,_=L.load_files(); T=L.load_targets(); sites=[s for s in L.load_sites(files,T) if s.usable]
LA=np.logspace(-7,2,28)
S={(k,h):L.tensor([s for s in sites if s.kind==k],h) for k in("LFP","unit") for h in("methods","code")}
def job(a):
    k,h,o,n=a; X,K,_=S[k,h]; lam,err=L.optimize_lambda(X,K,L.rng_for("fig4-first-component-condition-independent",o),LA,n)
    return a,lam,err
jobs=[(k,"methods",o,n) for k in("LFP","unit") for o in (0,1000,2000,3000,4000) for n in (1000,)]
t0=time.time()
with ProcessPoolExecutor(3) as p:
    for a,lam,err in p.map(job,jobs): print(a,round(lam,5),dict(zip(LA[16:22].round(3),err[16:22].round(5))), round(time.time()-t0),flush=True)
E
date -u; timeout 900 executed/bullock-2026/.venv/bin/python $TMPDIR/e2.py
```

```
Exit code 1
                                  epoch=="RT" ~       timewarp_t0_epoch + 2,
                                  epoch=="SPEECH" ~   timewarp_t0_epoch + 3), 
  ) %>%
  left_join(t0_epochwise) %>%
  left_join(t1_epochwise) %>%
  mutate(time_t0_SPEECH = time_t0 - time_t0_SPEECH, 
         time_t1_SPEECH = time_t0 - time_t1_SPEECH, 
         time_t0_STIMULUS = time_t0 - time_t0_STIMULUS, 
         time_t1_STIMULUS = time_t0 - time_t1_STIMULUS,
         time_t0_RT = time_t0 - time_t0_RT,
         time_t1_RT = time_t0 - time_t1_RT)

loudness <- # define start of epochs
  eeg %>%
  group_by(subject_id, run_id, trial_id) %>%
  filter((time_t0_SPEECH>0) & (time_t0_SPEECH<=1)) %>%
  summarise(acousticspectrum_intensity_trialwise = mean(acousticspectrum_intensity, na.rm=TRUE)) %>%
  group_by(subject_id, run_id) %>%
  mutate(perc = percent_rank(acousticspectrum_intensity_trialwise), 
[... 133 more lines not kept]
```

```
Exit code 1
Sat Dec 26 10:00:25 UTC 2026
Traceback (most recent call last):
  File "/tmp/claude-1001/e2.py", line 7, in <module>
    files,_=L.load_files(); T=L.load_targets(); sites=[s for s in L.load_sites(files,T) if s.usable]
                              ~~~~~~~~~~~~~~^^
  File "entries/bullock-2026/lombard.py", line 72, in load_targets
    return pd.read_csv(SUBJECT_TABLE, sep="\t").set_index("subject_id")
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/bullock-2026/.venv/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 1876, in read_csv
    return _read(filepath_or_buffer, kwds)
  File "executed/bullock-2026/.venv/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 425, in _read
    parser = TextFileReader(filepath_or_buffer, **kwds)
  File "executed/bullock-2026/.venv/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 2731, in __init__
    self._engine = self._make_engine(f, self.engine)
                   ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "executed/bullock-2026/.venv/lib/python3.13/site-packages/pandas/io/parsers/readers.py", line 2998, in _make_engine
    self.handles = get_handle(
                   ~~~~~~~~~~^
        f,
[... 34 more lines not kept]
```

**Agent**

The code host is intermittently returning 503, which would also break the entry's clean run. I'm adding retries to the helper, then running both explorations side by side.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bullock-2026/lombard.py'; s=open(p).read()
s=s.replace('''import re
import zlib
''','''import re
import time
import urllib.request
import zlib
''')
s=s.replace('''    return pd.read_csv(SUBJECT_TABLE, sep="\\t").set_index("subject_id")
''','''    for wait in (2, 4, 8, 16, 30, 60, 60, None):           # the host at times answers 503, so the request is repeated
        try:
            with urllib.request.urlopen(SUBJECT_TABLE, timeout=30) as h:
                return pd.read_csv(io.BytesIO(h.read()), sep="\\t").set_index("subject_id")
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)
''')
open(p,'w').write(s)
E
P=executed/bullock-2026/.venv/bin/python; date -u
sed -i 's/ProcessPoolExecutor(3)/ProcessPoolExecutor(2)/; s/(1000,)\]/(100,)]/' $TMPDIR/e2.py
sed -i 's/ProcessPoolExecutor(4)/ProcessPoolExecutor(2)/; s/range(100)\]/range(40)]/' $TMPDIR/e1.py
(timeout 900 $P $TMPDIR/e2.py > $TMPDIR/e2.out 2>&1 & timeout 900 $P $TMPDIR/e1.py > $TMPDIR/e1.out 2>&1 & wait)
cat $TMPDIR/e1.out $TMPDIR/e2.out; date -u
```

```
Sat Dec 26 10:00:38 UTC 2026
                          count  mean   std   min   25%   50%   75%   max
f                                                                        
sub-DM1015_s_TFR.parquet  158.0 -1.03  0.01 -1.05 -1.04 -1.03 -1.03 -1.02
sub-DM1015_ss_FR.parquet   80.0 -1.03  0.01 -1.06 -1.04 -1.03 -1.03 -1.01
sub-DM1033_s_TFR.parquet   79.0 -1.03  0.01 -1.05 -1.03 -1.03 -1.02 -1.01
sub-DM1033_ss_FR.parquet   80.0 -1.03  0.01 -1.05 -1.03 -1.03 -1.02 -1.01
sub-DM1037_s_TFR.parquet   79.0 -1.03  0.01 -1.05 -1.04 -1.03 -1.03 -1.02
sub-DM1037_ss_FR.parquet   80.0 -1.03  0.01 -1.06 -1.04 -1.03 -1.03 -1.02
sub-DM1015_ses-intraop_task-lombard_tlock-aud speech runs/trial [  0 160] gaps [] itg share [0.   0.99 0.99 1.  ] blocks {2: '01101001', 3: '01100101'} [True, True]
sub-DM1033_ses-intraop_task-lombard_tlock-aud speech runs/trial [ 1 79] gaps [] itg share [0.   0.99 0.99 1.  ] blocks {3: '01010110'} [True]
sub-DM1037_ses-intraop_task-lombard_tlock-aud speech runs/trial [ 0 80] gaps [] itg share [0.   0.99 0.99 1.  ] blocks {1: '01100101'} [True]
sub-DM1033_ses-intraop_task-lombard_run-3_tlo speech runs/trial [ 1 79] gaps [] itg share [0.98 0.99 0.99 1.  ] blocks {3: '01010110'} [True]
sub-DM1015_ses-intraop_task-lombard_run-2_tlo speech runs/trial [ 0 80] gaps [] itg share [0.98 0.99 0.99 1.  ] blocks {2: '01101001'} [True]
sub-DM1037_ses-intraop_task-lombard_run-1_tlo speech runs/trial [ 0 80] gaps [] itg share [0.98 0.99 0.99 1.  ] blocks {1: '01100101'} [True]
DM1015_2_macro_Lm [0.84 0.78 0.56 0.37 0.26 0.14] [np.float64(0.025), np.float64(0.65), np.float64(0.0), np.float64(0.35)]
DM1015_3_macro_Lm [0.87 0.77 0.49 0.24 0.16 0.06] [np.float64(0.0), np.float64(0.575), np.float64(0.0), np.float64(0.35)]
DM1015_2_macro_Lc [0.91 0.84 0.63 0.43 0.3  0.17] [np.float64(0.0), np.float64(0.725), np.float64(0.0), np.float64(0.225)]
DM1015_3_macro_Lc [0.86 0.77 0.49 0.24 0.17 0.06] [np.float64(0.0), np.float64(0.725), np.float64(0.0), np.float64(0.3)]
DM1033_3_macro_
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bullock-2026/lombard.py'; s=open(p).read()
s=s.replace('''def channel_model(s, rng, n_perm=1000, code=False):''','''def channel_model(s, rng, n_perm=1000, code=False, merge=False):''')
s=s.replace('''within noise blocks and then across blocks (Methods); code: all residuals
    at random.''','''within noise blocks and then across blocks (Methods); code: all residuals
    at random. A block is 10 consecutive trials (Methods, Speech task: "Each block consisted of 10 trials"; so too A04v5's
    blockwise shuffles). merge: neighbouring blocks of one condition are taken as one, a variant.''')
s=s.replace('''    # blocks of consecutive trials of one condition (10 trials in the task)
    tr = d[["trial", "noise"]].drop_duplicates().sort_values("trial")
    block = dict(zip(tr.trial, (tr.noise.diff().fillna(0) != 0).cumsum()))
    blk = d.trial.map(block).to_numpy()
''','''    blk = (d.trial.to_numpy() - 1) // 10
    if merge:
        tr = d[["trial", "noise"]].drop_duplicates().sort_values("trial")
        blk = d.trial.map(dict(zip(tr.trial, (tr.noise.diff().fillna(0) != 0).cumsum()))).to_numpy()
''')
open(p,'w').write(s)
E
sed -n 225,240p paper/*.txt | cut -c1-160
cat > $TMPDIR/pre.py <<'E'
import os,sys,time
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,"entries/bullock-2026")
import numpy as np,pandas as pd,lombard as L,warnings
from scipy import stats
warnings.filterwarnings("ignore"); pd.set_option("display.width",220,"display.max_columns",40)
from concurrent.futures import ProcessPoolExecutor
files,_=L.load_files(); T=L.load_targets(); sites=[s for s in L.load_sites(files,T) if s.usable]
lfp=[s for s in sites if s.kind=="LFP"]; units=[s for s in sites if s.kind=="unit"]
OFF=(0,1000,2000,3000,4000)
E
cat > $TMPDIR/a1.py <<'E'
from pre import *
R={(s.id,h):s.drift_free(h) for s in sites for h in("methods","code")}
for merge in(False,True):
    for o in OFF:
        rng=L.rng_for("fig3e-lfp-proportions",o); C=pd.DataFrame([L.channel_model(s,rng,merge=merge) for s in lfp])
        rng=L.rng_for("fig3f-su-proportions",o); U=pd.DataFrame([L.channel_model(s,rng,merge=merge) for s in units])
        inc={k:[s.id[:13]+s.id[-2:] for s in lfp if C.set_index("site").loc[s.id,"SPEECH_"+k] or C.set_index("site").loc[s.id,"NOISE_"+k]] for k in "ab"}
        print("merged" if merge else "10-trial",o,*[f"{k}: SP {C['SPEECH_'+k].sum()} NO {C['NOISE_'+k].sum()} units SP {U['SPEECH_'+k].sum()} NO {U['NOISE_'+k].sum()} GPact {[x for x in inc[k] if 'DM1015' in x]}" for k in "ab"])
        if o==0: print(C[["site","NOISE_pF","SPEECH_pF","NOISE_a","NOISE_b","SPEECH_a","SPEECH_b"]].round(3)); print(U[["site","NOISE_coef","NOISE_pF","SPEECH_pF","NOISE_a","NOISE_b","SPEECH_a","SPEECH_b"]].round(3))
E
cat > $TMPDIR/a2.py <<'E'
from pre import *
LA=np.logspace(-7,2,28)
S={(k,h):L.tensor(lfp if k=="LFP" else units,h) for k in("LFP","unit") for h in("methods",)}
def job(a):
    k,h,o,n=a; X,K,_=S[k,h]; lam,err=L.optimize_lambda(X,K,L.rng_for("fig4-first-component-condition-independent",o),LA,n); return a,lam,err
t0=time.time()
with ProcessPoolExecutor(2) as p:
    for a,lam,err in p.map(job,[("LFP","methods",o,2000) for o in OFF]): print(a,round(lam,3),err[17:22].round(5),round(time.time()-t0),flush=True)
E
P=executed/bullock-2026/.venv/bin/python; date -u
(timeout 600 $P $TMPDIR/a1.py >$TMPDIR/a1.out 2>&1 & timeout 600 $P $TMPDIR/a2.py >$TMPDIR/a2.out 2>&1 & wait); cat $TMPDIR/a1.out $TMPDIR/a2.out; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/bullock-2026/lombard.py'; s=open(p).read()
s=s.replace('''    beta, sig = np.full(len(ends), np.nan), np.zeros(len(ends))
''','''    beta, sig, tval = np.full(len(ends), np.nan), np.zeros(len(ends)), np.full(len(ends), np.nan)
''')
s=s.replace('''            ok = stats.ttest_ind(v, b).pvalue < 0.01
''','''            r = stats.ttest_ind(v, b)
            ok, tval[i] = r.pvalue < 0.01, r.statistic
''')
s=s.replace('beta=beta, sig=sig)','beta=beta, sig=sig, t=tval)')
s=s.replace('''# ---- time courses ------''','''def surrogate(s, R, x, rng):
    """A site with its own noise and no response: the mean time course along x (50 ms bins) is taken out and each trial's
    remainder is multiplied by +1 or -1 at random. What is left keeps each trial's autocorrelation and changes of
    variance, and its expected mean is 0 at every time. This check of the tests is the attempt's own, not the paper's."""
    edges = np.arange(-4, 9.001, 0.05)
    c = np.nanmean(binned(x, R, edges), 0)
    k = np.clip(np.digitize(np.nan_to_num(x, nan=-9), edges) - 1, 0, len(c) - 1)
    return (R - np.nan_to_num(c)[k]) * rng.choice([-1, 1], len(R))[:, None]


def autocorrelation(R, lags):
    """Correlation of samples lag steps of 10 ms apart within a trial, each trial's mean removed, pooled over trials."""
    Z = R - np.nanmean(R, 1, keepdims=True)
    return [np.nanmean(Z[:, k:] * Z[:, :-k]) / np.nanmean(Z ** 2) for k in lags]


# ---- time courses ------''',1)
open(p,'w').write(s)
E
cat > $TMPDIR/a3.py <<'E'
from pre import *
ends=np.round(np.arange(.3,2.01,.1),2)
def job(i):
    s=sites[i]; R=s.drift_free("methods"); out=[s.id]
    for lock,e,x in (("speech",L.CENTERS,s.ts),("stimulus",ends,s.t)):
        rng=np.random.default_rng([i,len(e)]); Z=[L.surrogate(s,R,x,rng) for _ in range(150)]
        for q in("s1","s2"):
            o=L.sliding(s,R,q,lock,e); n=[L.sliding(s,z,q,lock,e) for z in Z]
            m=np.array([np.nanmax(np.abs(v["t"])) for v in n]); mo=np.nanmax(np.abs(o["t"]))
            out.append(f"{lock[:4]} {q} {o['type']:3s} null-rate {np.mean([v['type']!='ns' for v in n]):.2f} maxT {mo:.1f} p {(1+(m>=mo).sum())/151:.3f}")
    return " | ".join(out)
t0=time.time()
with ProcessPoolExecutor(3) as p:
    for r in p.map(job,range(len(sites))): print(r,flush=True)
print(time.time()-t0)
E
cat > $TMPDIR/a4.py <<'E'
from pre import *
R={(s.id,h):s.drift_free(h) for s in sites for h in("methods","code")}
for h in("methods","code"):
    for q in("s1","s2"):
        for o in OFF:
            rng=L.rng_for("fig2c-su-inc-dec-counts",o); r=[L.sliding(s,R[s.id,h],q,boot=rng) for s in units]
            print("boot",h,q,o,[(x["type"],x["peak"]) for x in r])
# inverted U
I={}
for n,d in files.items():
    if "TFR" in n: I[d.subject_id.iloc[0]]=d.acousticspectrum_intensity.to_numpy()
rows=[]
for s in lfp:
    if s.region!="GP": continue
    A=np.stack([I[s.subject][a:a+882] for a in s.w.start]); loud=pd.Series(L.window_mean(A,(s.epoch==3)&(s.ts<=1)))
    pr=(loud.rank()-1)/(loud.notna().sum()-1); th=pd.cut(pr,3,labels=False).to_numpy()
    for h in("methods","code"):
        v=L.window_mean(R[s.id,h],(s.warp>=3)&(s.warp<3.5)); rows.append(dict(site=s.id,run=s.run,h=h,soft=np.nanmean(v[th==0]),mid=np.nanmean(v[th==1]),loud=np.nanmean(v[th==2]),n=np.bincount(th[np.isfinite(th)].astype(int)).tolist()))
D=pd.DataFrame(rows); print(D.round(4)); print(D.groupby("h")[["soft","mid","loud"]].mean()); print(D[D.site.str.contains("Lc")].groupby("h")[["soft","mid","loud"]].mean())
E
cp $TMPDIR/pre.py $TMPDIR/pre.bak; P=executed/bullock-2026/.venv/bin/python; date -u
(timeout 600 $P $TMPDIR/a3.py >$TMPDIR/a3.out 2>&1 & timeout 600 $P $TMPDIR/a4.py >$TMPDIR/a4.out 2>&1 & wait); cat $TMPDIR/a3.out $TMPDIR/a4.out; date -u
```

```
Sat Dec 26 10:03:04 UTC 2026
DM1015_2_macro_Lm | spee s1 INC null-rate 0.01 maxT 4.3 p 0.007 | spee s2 INC null-rate 0.78 maxT 21.2 p 0.007 | stim s1 ns  null-rate 0.00 maxT 1.0 p 0.768 | stim s2 ns  null-rate 0.34 maxT 4.0 p 0.821
DM1015_3_macro_Lm | spee s1 ns  null-rate 0.00 maxT 2.4 p 0.146 | spee s2 INC null-rate 0.69 maxT 9.3 p 0.159 | stim s1 ns  null-rate 0.00 maxT 1.6 p 0.351 | stim s2 ns  null-rate 0.29 maxT 6.3 p 0.351
DM1015_2_macro_Lc | spee s1 INC null-rate 0.00 maxT 4.7 p 0.007 | spee s2 INC null-rate 0.77 maxT 24.4 p 0.007 | stim s1 ns  null-rate 0.00 maxT 0.6 p 0.967 | stim s2 ns  null-rate 0.33 maxT 3.0 p 0.967
DM1015_3_macro_Lc | spee s1 ns  null-rate 0.00 maxT 2.3 p 0.159 | spee s2 INC null-rate 0.61 maxT 9.1 p 0.132 | stim s1 ns  null-rate 0.00 maxT 1.6 p 0.245 | stim s2 ns  null-rate 0.25 maxT 6.6 p 0.219
DM1033_3_macro_Ll | spee s1 INC null-rate 0.00 maxT 6.7 p 0.007 | spee s2 INC null-rate 0.16 maxT 16.4 p 0.007 | stim s1 ns  null-rate 0.00 maxT 2.1 p 0.391 | stim s2 ns  null-rate 0.12 maxT 5.4 p 0.298
DM1033_3_macro_Lc | spee s1 INC null-rate 0.01 maxT 6.7 p 0.007 | spee s2 INC null-rate 0.21 maxT 16.9 p 0.007 | stim s1 ns  null-rate 0.00 maxT 3.2 p 0.026 | stim s2 INC null-rate 0.07 maxT 7.8 p 0.026
DM1033_3_macro_Lp | spee s1 ns  null-rate 0.00 maxT 3.8 p 0.013 | spee s2 INC null-rate 0.20 maxT 8.6 p 0.013 | stim s1 ns  null-rate 0.00 maxT 2.0 p 0.477 | stim s2 ns  null-rate 0.09 maxT 4.8 p 0.550
DM1037_1_macro_Lm | spee s1 ns  null-rate 0.00 maxT 5.1 p 0.007 | spee s2 INC null-rate 0.30 maxT 16.3 p 0.007 | stim s1 ns  null-rate 0.00 maxT 2.0 p 0.364 | stim s2 ns  null-rate 0.09 maxT 5.0 p 0.397
DM1037_1_macro_Lc | spee s1 ns  null-rate 0.01 maxT 4.4 p 0.007 | spee s2 INC null-rate 0.27 maxT 12.2 p 0.007 | stim s1 ns  null-rate 0.00 maxT 1.8 p 0.523 | stim s2 ns  null-rate 0.15 maxT 4.4 p 0.543
DM1037_1_macro_Lp | spee s1 ns  null-rate 0.00 maxT 3.1 p 0.046 | spee s2 ns  null-rate 0.16 maxT 7.7 p 0.060 | stim s1 ns  null-rate 0.00 maxT 2.1
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 279,290p paper/*.txt | cut -c1-300
cat > $TMPDIR/edit1.py <<'E'
import json,uuid
p='entries/bullock-2026/reproduce_bullock_2026.ipynb'; nb=json.load(open(p)); C=nb['cells']
def find(tag=None,start=None):
    for i,c in enumerate(C):
        if tag and tag in (c['metadata'].get('tags') or []): return i
        if start and ''.join(c['source']).startswith(start): return i
    raise KeyError(tag or start)
def src(i): return ''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b,n=1):
    s=src(i); assert s.count(a)>=1,(i,a[:60]); put(i,s.replace(a,b) if n==0 else s.replace(a,b,n))
def ins(i,kind,s,tags=None):
    c=dict(cell_type=kind,id=uuid.uuid4().hex[:8],metadata={'tags':tags} if tags else {},source=s.splitlines(True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    C.insert(i,c)

# sanity additions
i=find('sanity')
put(i,src(i)+'''
print("\\nEvents by file. Gap start and share of the 1 s before the stimulus that is marked as gap; unbroken speech marks per trial;")
print("condition of each block of 10 trials, by run; and whether every such block holds one condition:")
for n, d in files.items():
    w = tables[n]
    m, t = w.n.iloc[0], d.time_t0.to_numpy()[: w.n.iloc[0]]
    itg, sen = ((d[c] == 1).to_numpy() for c in ("beh_itg", "beh_sentence"))
    share = np.array([itg[a:a + m][(t >= o - 1) & (t < o)].mean() for a, o in zip(w.start, w.on)])
    marks = [sum(t[k] > o + f - 0.5 for k, _ in L.runs_of(sen[a:a + m])) for a, o, f in zip(w.start, w.on, w.off)]
    blocks = {int(r): "".join("QN"[v] for v in g.noise.to_numpy()[::10]) for r, g in w.groupby("run")}
    same = all((g.noise.to_numpy().reshape(8, 10).std(1) == 0).all() for _, g in w.groupby("run"))
    print(f"  {w.subject.iloc[0]} {w.kind.iloc[0]:4s} gap starts {w.bsln.min():.2f} to {w.bsln.max():.2f} s ({w.bsln.isna().sum()} trials without a mark), "
          f"share marked median {np.median(share):.2f}, below 0.9 in {(share < 0.9).sum()} trials; speech marks per trial {dict(zip(*[x.tolist() for x in np.unique(marks, return_counts=True)]))}; blocks {blocks}, {same}")
print("Trials empty in the deposit, % by site:", {s.id: round(100 * s.dropped / 80) for s in sites})
''')
# fig3e
i=find('claim:fig3e-lfp-proportions')
rep(i,'''rng = L.rng_for("fig3e-lfp-proportions", 1)
''','''for off in OFFSETS:
    rng = L.rng_for("fig3e-lfp-proportions", off)
    v = pd.DataFrame([L.channel_model(s, rng, merge=True) for s in lfp])
    print(f"Variant, neighbouring blocks of one condition merged, seed +{off:<5d}", "; ".join(f"({k}) SPEECH {100 * v['SPEECH_' + k].mean():.0f}, NOISE {100 * v['NOISE_' + k].mean():.0f}" for k in "ab"))
rng = L.rng_for("fig3e-lfp-proportions", 1)
''')
# sliding calibration: after fig2b code
i=find('claim:fig2b-lfp-positive-only')
ins(i+2,'markdown','''### How often does the sliding-window test find a response that is not there?

The two readings of the test disagree at many sites, so both are run on data without a response. For each site the mean time course is taken out and each trial's remainder is given a random sign. This keeps the autocorrelation of the signal. The share of 150 such surrogates that a reading types as INC or DEC is its false alarm rate. The same surrogates give a calibrated p for the largest |t| over the windows of the real data. This check is the attempt's own, not the paper's.''')
ins(i+3,'code','''lags = (1, 2, 5, 10, 20, 50)
print("Autocorrelation of drift-corrected activity within trials, at lags of (ms):", [10 * k for k in lags])
for s in usable:
    print(f"  {s.id:34s}", np.round(L.autocorrelation(R[s.id, "methods"], lags), 2))

STIM_ENDS = np.round(np.arange(0.3, 2.01, 0.1), 2)    # windows of 250 ms lying within 0 to 2 s from stimulus onset
LOCKS = {"speech": (L.CENTERS, lambda s: s.ts), "stimulus": (STIM_ENDS, lambda s: s.t)}
def calibrate(job, n=150):
    i, lock = job
    s, (ends, x) = usable[i], LOCKS[lock]
    rng = np.random.default_rng([i, len(ends), int(L.rng_for("fig2b-lfp-positive-only").integers(2 ** 31))])   # one stream per site, from the claim's seed
    Z = [L.surrogate(s, R[s.id, "methods"], x(s), rng) for _ in range(n)]
    row = {"site": s.id, "kind": s.kind, "lock": lock}
    for q in ("s1", "s2"):
        real, null = L.sliding(s, R[s.id, "methods"], q, lock, ends), [L.sliding(s, z, q, lock, ends) for z in Z]
        top = np.array([np.nanmax(np.abs(v["t"])) for v in null])
        row |= {f"{q}_type": real["type"], f"{q}_false_alarm": np.mean([v["type"] != "ns" for v in null]),
                f"{q}_p_calibrated": (1 + (top >= np.nanmax(np.abs(real["t"]))).sum()) / (1 + n)}
    return row

import multiprocessing as mp
with ProcessPoolExecutor(4, mp_context=mp.get_context("fork")) as pool:
    CAL = pd.DataFrame(pool.map(calibrate, [(i, lock) for lock in LOCKS for i in range(len(usable))]))
for lock, g in CAL.groupby("lock"):
    print(f"\\nWindows locked to {lock} onset:")
    print(g.drop(columns="lock").round(3).to_string(index=False))
print("\\nMean false alarm rate, and sites found in the real data against the number expected from false alarms alone:")
for (lock, kind), g in CAL.groupby(["lock", "kind"]):
    print(f"  {lock:8s} {kind:4s} " + "; ".join(f"{q}: rate {g[q + '_false_alarm'].mean():.2f}, found {(g[q + '_type'] != 'ns').sum()} of {len(g)}, expected {g[q + '_false_alarm'].sum():.1f}, "
          f"calibrated p < 0.05 at {(g[q + '_p_calibrated'] < 0.05).sum()}" for q in ("s1", "s2")))
''',['check-sliding-test'])
# stimulus rule
i=find('claim:fig2d-stimulus-no-lfp-response')
rep(i,'''print("\\nMean over the STIMULUS''','''
def null_courses(ss, x, edges, rng, n):
    """Courses of the sites ss without a response: each trial's course, less the site's mean course, with a random sign that
    is shared by the sites of one run, so that what sites recorded together have in common is kept."""
    A = []
    for s in ss:
        r = R[s.id, "methods"]
        a = L.binned(x(s), r, edges) - L.window_mean(r, s.epoch == 0)[:, None]
        A.append(a - np.nanmean(a, 0))
    for _ in range(n):
        sign = {}
        yield np.array([np.nanmean(a * sign.setdefault((s.subject, s.run), rng.choice([-1, 1], 81))[s.w.trial.to_numpy()][:, None], 0) for a, s in zip(A, ss)])

print("\\nHow often the rule (5 bins in a row) is met without a response, 500 draws of random signs per trial, STN:")
for k, q in (("b", "s2"), ("a", "s2"), ("b", "s1")):
    ss, rng = inc(q, k)["STN"], L.rng_for("fig2d-stimulus-no-lfp-response", 1)
    seen = above(np.array([course(s, s.warp, EDGES) for s in ss]), L.rng_for("fig2d-stimulus-no-lfp-response"))[1]
    run = np.array([above(M, rng)[1] for M in null_courses(ss, lambda s: s.warp, EDGES, rng, 500)])
    print(f"  model ({k}), {q}, {len(ss)} sites: rule met in {100 * np.mean(run >= 5):.0f}% of draws; a run as long as the one seen ({seen}) in {100 * np.mean(run >= seen):.0f}%")
for p in ("DM1033", "DM1037"):
    ss = [s for s in inc("s2", "b")["STN"] if s.subject == p]
    up, longest = above(np.array([course(s, s.warp, EDGES) for s in ss]), L.rng_for("fig2d-stimulus-no-lfp-response"))
    print(f"  {p} alone, model (b), s2, {len(ss)} sites: {up.sum()} bins above 0, longest run {longest}")
print("\\nMean over the STIMULUS''')
# divergence null
i=find('claim:fig2d-stn-gp-divergence')
put(i,src(i)+'''
print("\\nHow often reading (b)'s criterion is met without a response (300 draws of random signs per trial), model (b), s2, sites of seed +0:")
g, rng = inc("s2", "b"), L.rng_for("fig2d-stn-gp-divergence", 1)
x = locks["stimulus offset"]
hits = []
for G, N in zip(null_courses(g["GP"], x, E2, rng, 300), null_courses(g["STN"], x, E2, rng, 300)):
    d = G[rng.integers(0, len(G), (500, len(G)))].mean(1) - N[rng.integers(0, len(N), (500, len(N)))].mean(1)
    w = np.flatnonzero((np.quantile(d, 0.975, 0) < 0) & first)
    hits.append((len(w) > 10 and E2[w[0]] <= 0.25, len(w)))
seen = int((diverge(g["GP"], g["STN"], x, 0, "b")[0] & first).sum())
print(f"  met in {100 * np.mean([h[0] for h in hits]):.0f}% of draws; as many bins as seen ({seen} of 20) in {100 * np.mean([h[1] >= seen for h in hits]):.0f}%")
print("  Calibrated p of the GP sites' response around speech (s2):", CAL[(CAL.lock == "speech")].set_index("site").s2_p_calibrated[[s.id for s in g["GP"]]].round(3).to_dict())
''')
# peaks
i=find('claim:fig2d-lfp-peak-times')
rep(i,'''    """(a) one site per sample (Methods). (b) the mean of 20 sites drawn with replacement (A04v5, as the criterion has it).
    (b_group), a variant: as many as the region has. A04v5 notes that its 20 "should be set according number of channels
    in each group"."""''','''    """(a) one site per sample (Methods). (b) the mean of as many sites as the region has, drawn with replacement: A04v5
    notes that its number "should be set according number of channels in each group". (b_20), A04v5's own number, 20,
    set for the paper's larger groups."""''')
rep(i,'''"b": lambda n: 20, "b_group": lambda n: n}''','''"b": lambda n: n, "b_20": lambda n: 20}''')
rep(i,'("a", "b", "b_group")','("a", "b", "b_20")')
# stim modulation
i=find('claim:fig2c-su-stimulus-modulation')
rep(i,'''ends = np.round(np.arange(0.3, 2.01, 0.1), 2)       # windows of 250 ms lying within 0 to 2 s
''','')
rep(i,'"stimulus", ends)','"stimulus", STIM_ENDS)')
put(i,src(i)+'''
print("\\nAgainst surrogates without a response (check above), drift methods:")
print(CAL[CAL.lock == "stimulus"].drop(columns="lock").round(3).to_string(index=False))
''')
ins(i+2,'markdown','''## Units that increase and decrease around speech

`fig2c-su-inc-dec-counts`. Of 58 single units, 26 increased and 12 decreased their firing rate around speech, and 20 were not significantly modulated.

> There were 26/58 INC SUs and 12/58 DEC SUs, leaving 20/58 SUs that were not significantly task-modulated

(Results, STN and GP are modulated by speech production, paragraph 6; Figure 2C and 2E)

With 4 units no share can be within tolerance, so the claim can be partially reproduced (both types occur and INC outnumbers DEC) or not reproduced. Reading (a) is the sliding-window t-test, (b) the bootstrapped mean differences of the Results.''')
ins(i+3,'code','''def tally(t):
    met = t.count("INC") > t.count("DEC") > 0
    return f"{t.count('INC')} INC, {t.count('DEC')} DEC, {t.count('ns')} ns; both types and more INC: {met}"
print("Units in order:", [s.id for s in units])
for h in ("methods", "code"):
    for q in ("s1", "s2"):
        t = [SL[s.id, h, q]["type"] for s in units]
        print(f"(a) t-test, {q}, drift {h}: {tally(t)}  {t}")
        for off in OFFSETS:
            rng = L.rng_for("fig2c-su-inc-dec-counts", off)
            t = [L.sliding(s, R[s.id, h], q, boot=rng)["type"] for s in units]
            print(f"    (b) bootstrap, {q}, drift {h}, seed +{off}: {tally(t)}  {t}")
print("Calibrated p around speech, by unit (s1, s2):", CAL[(CAL.lock == "speech") & (CAL.kind == "unit")][["s1_p_calibrated", "s2_p_calibrated"]].round(3).to_numpy().tolist())
rng, false = L.rng_for("fig2c-su-inc-dec-counts", 1), []
for s in units:
    Z = [L.surrogate(s, R[s.id, "methods"], s.ts, rng) for _ in range(40)]
    false.append(np.mean([L.sliding(s, z, "s1", boot=rng)["type"] != "ns" for z in Z]))
print("False alarm rate of (b) with one mean per trial (40 surrogates per unit):", np.round(false, 2))
pr = sum(stats.multinomial.pmf([i, d, 4 - i - d], 4, [26 / 58, 12 / 58, 20 / 58]) for i in range(5) for d in range(1, 5) if i > d and i + d <= 4)
print(f"If the paper's shares held, 4 units would show both types with more INC with probability {pr:.2f}")
''',['claim:fig2c-su-inc-dec-counts'])
ins(i+4,'markdown','CONC-incdec')
ins(i+5,'markdown','''## GP activity by loudness at speech onset

`fig3a-gp-inverted-u`. In GP, broadband gamma activity at speech onset was highest for middle loudness, then loud, then soft speech, with middle above soft.

> In LFP-BGA, we observed a middle > loud > soft trend in GP (Fig. 3A inset)

(Results, Distinct Speech- and ambient-noise-modulated neural populations, paragraph 1; Figure 3A inset)

One participant cannot give p < 0.05 here (see Blocked claims), so the claim can be partially reproduced (the order holds) or not reproduced. Trials are split into thirds within a run by the mean intensity of the first 1 s of speech, with A04v5's `percent_rank` cut into three equal parts.''')
ins(i+6,'code','''rows = []
for s in [s for s in lfp if s.region == "GP"]:
    d = files[next(n for n in files if s.subject in n and "TFR" in n)]
    I = np.stack([d.acousticspectrum_intensity.to_numpy()[a:a + 882] for a in s.w.start])
    loud = pd.Series(L.window_mean(I, (s.epoch == 3) & (s.ts <= 1)))
    third = pd.cut((loud.rank() - 1) / (loud.notna().sum() - 1), 3, labels=False).to_numpy()
    for h in ("methods", "code"):
        v = L.window_mean(R[s.id, h], (s.warp >= 3) & (s.warp < 3.5))
        rows.append({"drift": h, "site": s.id, "run": s.run, "active_b": bool(CM[0].loc[s.id, "SPEECH_b"]), **{n: np.nanmean(v[third == k]) for k, n in enumerate(("soft", "middle", "loud"))}})
U3 = pd.DataFrame(rows)
print(U3.round(4).to_string(index=False))
for h, g in U3.groupby("drift"):
    for label, x in (("all sites", g), ("task-active sites, model (b)", g[g.active_b])):
        for reading, y in (("(a) run averages", x.groupby("run")[["soft", "middle", "loud"]].mean()), ("(b) channels within runs", x[["soft", "middle", "loud"]])):
            m = y.mean()
            print(f"drift {h}, {label}, {reading}, n = {len(y)}: " + " > ".join(f"{k} {m[k]:+.4f}" for k in m.sort_values(ascending=False).index)
                  + f"; order middle, loud, soft: {m.middle > m.loud > m.soft}; middle against soft p = {stats.wilcoxon(y.middle, y.soft).pvalue:.3f}")
''',['claim:fig3a-gp-inverted-u'])
ins(i+7,'markdown','CONC-invU')
# dPCA
i=find('claim:fig4-first-component-condition-independent')
rep(i,'''D = {}
for kind, ss in (("LFP", lfp), ("units", units)):
    for how in ("methods", "code"):
        X, K, ids = L.tensor(ss, how)
        for off in OFFSETS:
            lam, err = L.optimize_lambda(X, K, L.rng_for("fig4-first-component-condition-independent", off), LAMBDAS)
''','''REPS = 2000                                        # A06 uses 100 and notes "increase this number ... for better accuracy"; 100 is shown as a variant
TEN = {(kind, how): L.tensor(ss, how) for kind, ss in (("LFP", lfp), ("units", units)) for how in ("methods", "code")}
def search(job):
    kind, how, off, reps = job
    X, K, _ = TEN[kind, how]
    return L.optimize_lambda(X, K, L.rng_for("fig4-first-component-condition-independent", off), LAMBDAS, reps)
jobs = [(kind, how, off, reps) for kind, how in TEN for off in OFFSETS for reps in (REPS, 100)]
with ProcessPoolExecutor(4, mp_context=mp.get_context("fork")) as pool:
    LAM = dict(zip(jobs, pool.map(search, jobs)))
print("Lambda chosen, seeds +0 to +4000:")
for kind, how in TEN:
    print(f"  {kind:5s} drift {how:7s}", "; ".join(f"{reps} repetitions {[float(f'{LAM[kind, how, off, reps][0]:.3g}') for off in OFFSETS]}" for reps in (REPS, 100)))
D = {}
for kind, ss in (("LFP", lfp), ("units", units)):
    for how in ("methods", "code"):
        X, K, ids = TEN[kind, how]
        for off in OFFSETS + ("100 reps",):
            lam, err = LAM[kind, how, off, REPS] if off in OFFSETS else LAM[kind, how, 0, 100]
''')
rep(i,"""{'paper lambda' if off == 'paper' else f'seed +{off}':12s}""","""{off if isinstance(off, str) else f'seed +{off}':12s}""")
rep(i,'''"; at 1e-7", e[0]''','''"; at 0.0464, 0.1, 0.215, 0.464, 1:", e[17:22].round(4), "; at 1e-7", e[0]''')
put(i,src(i)+'''
print("\\nShare of the units' total variance over conditions and time, and weights of the first two components of each kind (rates are not normalized, as in A06):")
d = D["units", "methods", 0]
f = np.nanmean(d["X"], 3).reshape(4, -1)
v = ((f - f.mean(1, keepdims=True)) ** 2).sum(1)
for j, u in enumerate(TEN["units", "methods"][2]):
    print(f"  {u:34s} {100 * v[j] / v.sum():.0f}%  first T {d['V'][j, d['which'] == CI][0]:+.2f}, first N {d['V'][j, d['which'] == NO][0]:+.2f}")
''')
for t in ('fig4-secondary-components','fig4a-lfp-component-time-course','fig4-noise-component-variance','fig4-noise-component-stable'):
    j=find('claim:'+t); rep(j,'OFFSETS + ("paper",)','OFFSETS + ("100 reps", "paper")',0); s=src(j); put(j,s.replace('{off!s:6s}','{off!s:8s}'))
j=find('claim:fig4e-lfp-encoding-independent'); rep(j,'OFFSETS + ("paper",)','OFFSETS + ("100 reps", "paper")'); put(j,src(j).replace('{off!s:6s}','{off!s:8s}'))
j=find('claim:fig4-noise-component-stable')
put(j,src(j)+'''
fig, ax = plt.subplots(1, 2, figsize=(8, 2.6))
for a, kind in zip(ax, ("LFP", "units")):
    z = project(D[kind, "methods", 0], NO)
    z = z - z.mean()
    for c, col, lab in ((0, BLUE, "QUIET"), (1, ORANGE, "NOISE")):
        a.plot(TIME, z[c], color=col, lw=2, label=lab)
    for v in (0, 2, 3):
        a.axvline(v, color=INK, lw=0.8, ls="--")
    a.set(title=f"First NOISE component, {kind}", xlabel="warped time (s)")
    d = z[1] - z[0]
    print(f"{kind}: plotted range {z.min():.3f} to {z.max():.3f}; NOISE minus QUIET by epoch (gap, stimulus, PREP, speech):",
          [round(float(d[(TIME >= a0) & (TIME < a1)].mean()), 3) for a0, a1 in ((-1, 0), (0, 2), (2, 3), (3, 5.31))])
ax[0].set_ylabel("projection"); ax[0].legend(frameon=False)
plt.tight_layout(); plt.show()
''')
i=find('claim:fig4-su-noise-decoding'); rep(i,'import multiprocessing as mp\n','')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/edit1.py && git diff --stat && (time python tools/entry.py all entries/bullock-2026) 2>&1 | tail -30; date -u
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
d=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb'))
for i,c in enumerate(d['cells']):
    tg=c['metadata'].get('tags') or []
    if c['cell_type']!='code' or not (set(tg)&set(sys.argv[1:])): continue
    print("\n####",i,tg)
    for o in c['outputs']:
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print(t.rstrip())
E
python3 $TMPDIR/show.py sanity claim:fig3e-lfp-proportions claim:fig2b-lfp-positive-only check-sliding-test claim:fig2d-lfp-speech-activation | sed -n '/Events by file/,$p' | grep -v "^DM10.*\["
```

```
Events by file. Gap start and share of the 1 s before the stimulus that is marked as gap; unbroken speech marks per trial;
condition of each block of 10 trials, by run; and whether every such block holds one condition:
  DM1015 LFP  gap starts -1.05 to -1.02 s (2 trials without a mark), share marked median 0.99, below 0.9 in 2 trials; speech marks per trial {1: 160}; blocks {2: 'QNNQNQQN', 3: 'QNNQQNQN'}, True
  DM1033 LFP  gap starts -1.05 to -1.01 s (1 trials without a mark), share marked median 0.99, below 0.9 in 1 trials; speech marks per trial {0: 1, 1: 79}; blocks {3: 'QNQNQNNQ'}, True
  DM1037 LFP  gap starts -1.05 to -1.02 s (1 trials without a mark), share marked median 0.99, below 0.9 in 1 trials; speech marks per trial {1: 80}; blocks {1: 'QNNQQNQN'}, True
  DM1033 rate gap starts -1.05 to -1.01 s (0 trials without a mark), share marked median 0.99, below 0.9 in 0 trials; speech marks per trial {0: 1, 1: 79}; blocks {3: 'QNQNQNNQ'}, True
  DM1015 rate gap starts -1.06 to -1.01 s (0 trials without a mark), share marked median 0.99, below 0.9 in 0 trials; speech marks per trial {1: 80}; blocks {2: 'QNNQNQQN'}, True
  DM1037 rate gap starts -1.06 to -1.02 s (0 trials without a mark), share marked median 0.99, below 0.9 in 0 trials; speech marks per trial {1: 80}; blocks {1: 'QNNQQNQN'}, True
Trials empty in the deposit, % by site: {'DM1015_2_macro_Lm': 11, 'DM1015_3_macro_Lm': 4, 'DM1015_2_macro_Lc': 11, 'DM1015_3_macro_Lc': 4, 'DM1033_3_macro_Ll': 4, 'DM1033_3_macro_Lc': 4, 'DM1033_3_macro_Lp': 4, 'DM1037_1_macro_Lm': 0, 'DM1037_1_macro_Lc': 0, 'DM1037_1_macro_Lp': 0, 'DM1033_3_micro_l_run03_unit3251': 52, 'DM1033_3_micro_l_run03_unit3217': 72, 'DM1015_2_micro_m_run03_unit1057': 100, 'DM1015_2_micro_m_run03_unit481': 100, 'DM1037_1_micro_c_run01_unit982': 75, 'DM1037_1_micro_m_run01_unit907': 40}

#### 4 ['sanity']

Correlation of activity with the speech annotation shifted by (s): [-1.5, -1.25, -1.0, -0.75, -0.5, -0.25, 0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py claim:fig2d-stimulus-no-lfp-response claim:fig2d-stn-gp-divergence claim:fig2d-lfp-peak-times claim:fig2d-gp-lfp-peaks-later claim:fig2c-su-stimulus-modulation claim:fig2c-su-inc-dec-counts claim:fig3a-gp-inverted-u | grep -v "no bootstrap | GP . STN .: no bootstrap | GP . STN .: no bootstrap | GP\|fewer than 2 GP sites | fewer than 2 GP sites | fewer"
```

```
#### 41 ['claim:fig2d-stimulus-no-lfp-response']
model (a), s1, GP: n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap
model (a), s1, STN: n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s
model (a), s2, GP: n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap | n=0, no bootstrap
model (a), s2, STN: n=4: 15 bins, longest run 5 from 0.25 s | n=4: 16 bins, longest run 5 from 0.25 s | n=4: 17 bins, longest run 6 from 0.20 s | n=4: 17 bins, longest run 6 from 0.20 s | n=4: 16 bins, longest run 6 from 0.20 s
model (b), s1, GP: n=1, no bootstrap | n=1, no bootstrap | n=1, no bootstrap | n=1, no bootstrap | n=1, no bootstrap
model (b), s1, STN: n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s | n=2: 26 bins, longest run 10 from 0.60 s
model (b), s2, GP: n=2: 5 bins, longest run 2 from 0.05 s | n=2: 5 bins, longest run 2 from 0.05 s | n=3: 1 bins, longest run 1 from 0.65 s | n=3: 2 bins, longest run 1 from 0.10 s | n=3: 1 bins, longest run 1 from 0.65 s
model (b), s2, STN: n=5: 18 bins, longest run 6 from 0.20 s | n=5: 18 bins, longest run 6 from 0.20 s | n=5: 17 bins, longest run 6 from 0.20 s | n=5: 18 bins, longest run 6 from 0.20 s | n=5: 17 bins, longest run 6 from 0.20 s

How often the rule (5 bins in a row) is met without a response, 500 draws of random signs per trial, STN:
  model (b), s2, 5 sites: rule met in 6% of draws; a run as long as the one seen (6) in 2%
  model (a), s2, 4 sites: rule met in 6% of draws; a run as long as the one seen (5) in 6%
  model (b), s1, 2 sites: rule met in 36% of draws; a run as long as the one seen (10) in 3%
  DM1033 alone, model (b), s2, 3 sites: 22 bins above 0, longest run 6
  D
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py claim:fig4-first-component-condition-independent claim:fig4-secondary-components claim:fig4a-lfp-component-time-course claim:fig4-noise-component-variance claim:fig4-noise-component-stable claim:fig4-su-noise-decoding claim:fig4c-lfp-noise-decoding-weak claim:fig4e-lfp-encoding-independent blocked-power blocked-descriptive
```

```
#### 62 ['claim:fig4-first-component-condition-independent']
Lambda chosen, seeds +0 to +4000:
  LFP   drift methods 2000 repetitions [0.215, 0.215, 0.215, 0.215, 0.215]; 100 repetitions [0.464, 0.464, 0.215, 0.215, 0.215]
  LFP   drift code    2000 repetitions [0.215, 0.215, 0.215, 0.215, 0.215]; 100 repetitions [0.464, 0.464, 0.215, 0.215, 0.215]
  units drift methods 2000 repetitions [0.00464, 0.00464, 0.00464, 0.00464, 0.00464]; 100 repetitions [0.00464, 0.00464, 0.00464, 0.00464, 0.00464]
  units drift code    2000 repetitions [0.00464, 0.00464, 0.00464, 0.00464, 0.00464]; 100 repetitions [0.00464, 0.00464, 0.00464, 0.00464, 0.00464]
LFP: 10 sites, trials per condition (QUIET, NOISE) [[34, 37], [37, 40], [34, 37], [37, 40], [37, 39], [37, 39], [37, 39], [40, 40], [40, 40], [40, 40]]
units: 4 sites, trials per condition (QUIET, NOISE) [[18, 19], [12, 10], [10, 10], [22, 26]]

Variance explained (%), components in order; T condition-independent, N NOISE. Paper: first component T, 26.3 (LFP) and 35.6 (units)
LFP   drift methods seed +0      lambda 0.215: T61.7 N15.1 T5.6 N3.5 T2.3 N2.0 T1.7 N1.3 T0.3 N0.3
LFP   drift methods seed +1000   lambda 0.215: T61.7 N15.1 T5.6 N3.5 T2.3 N2.0 T1.7 N1.3 T0.3 N0.3
LFP   drift methods seed +2000   lambda 0.215: T61.7 N15.1 T5.6 N3.5 T2.3 N2.0 T1.7 N1.3 T0.3 N0.3
LFP   drift methods seed +3000   lambda 0.215: T61.7 N15.1 T5.6 N3.5 T2.3 N2.0 T1.7 N1.3 T0.3 N0.3
LFP   drift methods seed +4000   lambda 0.215: T61.7 N15.1 T5.6 N3.5 T2.3 N2.0 T1.7 N1.3 T0.3 N0.3
LFP   drift methods 100 reps     lambda 0.464: T47.0 N9.9 T2.1 N1.2 T0.7 N0.6 T0.5 N0.4 T0.1 N0.1
LFP   drift methods paper        lambda 0.0483: T64.8 N15.5 T9.1 N6.4 T5.0 N4.2 T4.2 N3.7 N1.9 N1.5
LFP   drift code    seed +0      lambda 0.215: T61.6 N15.2 T5.6 N3.5 T2.3 N2.0 T1.7 N1.3 T0.3 N0.3
LFP   drift code    seed +1000   lambda 0.215: T61.6 N15.2 T5.6 N3.5 T2.3 N2.0 T1.7 N1.3 T0.3 N0.3
LFP   drift code    seed +2000   lambda 0.215: T61.6 N15.2 T5.6 N3.5 T2.3 N2.0 T1.7
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
exec(open(__import__('os').environ['TMPDIR']+'/edit1.py').read().split('# sanity additions')[0])
def conc(tag,s):
    i=find(tag)+1; assert C[i]['cell_type']=='markdown',tag; put(i,s)
CLK=" DM1037's neural clock could not be confirmed (Data check), and it gives 2 of the 5 STN sites here."
# code tweaks
i=find('check-sliding-test')
rep(i,'''    row = {"site": s.id, "kind": s.kind, "lock": lock}''','''    row = {"site": s.id, "kind": s.kind, "lock": lock}''')
rep(i,'''        row |= {f"{q}_type"''','''        t = real["t"]
        row |= {f"{q}_top_t": t[np.nanargmax(np.abs(t))], f"{q}_type"''')
i=find('claim:fig3a-gp-inverted-u')
rep(i,'''rows = []
for s in [s for s in lfp if s.region == "GP"]:
    d = files[next(n for n in files if s.subject in n and "TFR" in n)]
    I = np.stack([d.acousticspectrum_intensity.to_numpy()[a:a + 882] for a in s.w.start])
    loud = pd.Series(L.window_mean(I, (s.epoch == 3) & (s.ts <= 1)))
    third = pd.cut((loud.rank() - 1) / (loud.notna().sum() - 1), 3, labels=False).to_numpy()
''','''def loudness_thirds(s):
    """0 soft, 1 middle, 2 loud for each trial: percent_rank of the mean intensity over the first 1 s of speech, within the run."""
    d = files[next(n for n in files if s.subject in n and ("TFR" in n) == (s.kind == "LFP"))]
    I = np.stack([d.acousticspectrum_intensity.to_numpy()[a:a + s.w.n.iloc[0]] for a in s.w.start])
    loud = pd.Series(L.window_mean(I, (s.epoch == 3) & (s.ts <= 1)))
    return pd.cut((loud.rank() - 1) / (loud.notna().sum() - 1), 3, labels=False).to_numpy()

rows = []
for s in [s for s in lfp if s.region == "GP"]:
    third = loudness_thirds(s)
''')
i=find('blocked-descriptive')
rep(i,'''    d = files[next(n for n in files if s.subject in n and ("TFR" in n) == (s.kind == "LFP"))]
    I = np.stack([d.acousticspectrum_intensity.to_numpy()[a:a + s.w.n.iloc[0]] for a in s.w.start])
    loud = pd.Series(L.window_mean(I, (s.epoch == 3) & (s.ts < 1)))
    third = np.ceil(3 * loud.rank(pct=True)).to_numpy()
''','''    third = 1 + loudness_thirds(s)
''')
i=find('blocked-power')
put(i,src(i)+'''
print("Smallest one-sided Barnard p on any split of 4 units:", round(min(L.barnard(a, b, c, 4 - a - b - c)[0] for a in range(5) for b in range(5 - a) for c in range(5 - a - b)
      if 0 < a + b < 4 and 0 < a + c < 4), 4))
''')
# header
i=0
rep(i,"Which claims are tested. With so small a part of the data, some tests can give only one answer. A claim is tested here when the deposited data could in principle give each outcome its criterion names as reproduced or not. It is blocked when something it needs is missing, or when no result could reach the paper's threshold or tolerance with the participants, sites or units deposited. This rule is this attempt's own, as the protocol has none. The section on blocked claims shows the limits.",
"Which claims are tested. With so small a part of the data, some tests can give only one answer. A claim is tested here when the deposited data could in principle both meet its criterion, in full or for the partial outcome it names, and fail it. It is blocked when something it needs is missing, when no result could reach the paper's threshold or tolerance (or, for a claim of absence, fail it) with the participants, sites or units deposited, or when a claim it depends on is blocked (protocol, Author, step 1.5). The first two parts are this attempt's own rule, as the protocol has none. The section on blocked claims shows the limits.")
rep(i,'''Where they disagree, (b) and s2 are adopted as assumptions: the Results, the Fig. 3 legend and A04v5 use the F-statistic, and A04v5 settles what one observation is, which the Methods leave open. Every reading is printed.''',
'''Every reading is printed. Where the readings disagree, one is adopted as an assumption. For the channel model it is (b), as the Results, the Fig. 3 legend and A04v5 use the F-statistic. For the sliding-window test it is s1 where both readings give a result: it is the wording of the Methods ("average activity within a 250 ms window"), and s2 finds responses in data that have none (shown after `fig2b-lfp-positive-only`). Where s1 leaves fewer than two GP sites and so no comparison of STN with GP, s2, the reading of A04v5, is used, and the claim's result says what that costs.''')
for c in ('fig2c-su-inc-dec-counts','fig3a-gp-inverted-u'):
    s=src(0); l=[x for x in s.split('\n') if x.startswith(f'| {c} |')][0]; put(0,s.replace(l,l.replace('blocked: data missing','tested')))
i=find(start='## Data check')
put(i,'''## Data check

The first cell prints what was loaded. LFP channels are the monopolar macroelectrode contacts. The deposit also has bipolar and common-average versions of them, which are left out because the paper's channel counts are those of the monopolar ones. The LFP is taken to log10, as in the Methods and A04v5. Trials that are empty in the deposit are dropped, and a site needs 10 trials in each condition (Methods, Data selection). The Methods also leave out LFP channels with more than 30% of artifactual time bins. At most 11% of trials are empty at any LFP site, so none is left out. Of the units' trials 40% to 75% are empty. The Methods state the 30% rule for LFP only, and it is not applied to units.

The cell also checks the events. The marked gap starts 1.01 to 1.06 s before the stimulus, so -1 to 0 s is the silent gap in all but 4 LFP trials, whose gap is not marked. Speech is one unbroken mark in every trial that has one, so DM1015's shorter SPEECH is not a truncated segment. Every block of 10 trials holds one condition.

The second cell asks whether the signals share the clock of the annotations. The intensity trace of the two kinds of table agrees at lag 0 and not at 30 ms. Activity follows the annotated speech most closely near lag 0 for DM1015, for DM1033's LFP and for its unit3251. For DM1037 the correlations are at most about 0.1 in size, with no peak near 0, so its neural clock could not be established this way. DM1037 gives 3 of the 6 STN LFP sites and 2 of the 4 units, which bears on every claim about timing.''')
conc('claim:fig3e-lfp-proportions','''**Result: not reproduced.** Speech modulates 5 of 10 site-runs under reading (a) and 7 of 10 under (b), and noise none under either. Over the five seeds speech is 40% to 50% (a) and 70% to 80% (b), noise always 0%. Under the claim's seed neither percentage is within tolerance. At seed +2000 reading (a) gives 40%, inside the tolerance for speech, which would be a partial result. The sample is small: at the paper's rates, 10 sites would hold no noise site with probability 0.35, so this does not contradict the paper's rates. Merging neighbouring blocks of one condition in the permutation gives 50% to 60% (a) and 60% to 80% (b). With A04v5's own settings reading (b) gives 90% and 20%.''')
conc('claim:fig2b-lfp-positive-only','''**Result: reproduced.** No task-active site is of decreasing type under any reading or seed. Under model (b) and s2, 7 of 7 are increasing. Under s1 most active sites have no significant run of windows (4 of 7), so that reading tests the claim weakly. The most negative coefficient of any task-active site, significant or not, is -0.026 log10 units, against significant increases of 0.033 to 0.168.''')
i=find('check-sliding-test')
ins(i+1,'markdown','''Neighbouring 10 ms samples are strongly correlated (0.71 to 0.91 in LFP, 0.99 or more in units), and s2 treats them as independent. It types 41% of LFP surrogates and 69% of unit surrogates as responding around speech, and 19% and 28% during the stimulus. s1 does so in at most 1% at any site. During the stimulus s2 finds no more than such false alarms would give in LFP (2 sites, 1.9 expected) and about one more in units (2, 1.1 expected).

Judged against the surrogates, 7 of 10 LFP site-runs and 2 of 4 units respond around speech, so s1, which finds 4 and 1, misses some. The three LFP site-runs that do not reach 0.05 are both contacts of DM1015 in run 3 and DM1037 Lp.''')
conc('claim:fig2d-lfp-speech-activation','''**Result: partially reproduced.** Over all 10 site-runs (reading b) activity is above baseline in the middle (+0.047, p = 0.017) and last (+0.035, p = 0.030) thirds of speech and not in PREP (+0.003, p = 0.61). Over the increasing sites only (reading a, model b, s2, n = 7) no window but the first third reaches 0.05 (PREP p = 0.12, middle 0.060, last 0.099). By region, PREP is raised in STN (+0.013, p = 0.036) and lowered in GP (-0.013, p = 0.037). The 10 site-runs come from 3 participants and are not independent, which the test ignores. The later thirds are raised in DM1015 (+0.088 and +0.066) and DM1033 (+0.043 and +0.034) and not in DM1037 (-0.005 and -0.006), whose neural clock could not be confirmed.''')
conc('claim:fig2d-stimulus-no-lfp-response','''**Result: not reproduced.** The STN interval lies above 0 for 6 consecutive bins from 0.20 s under model (b) and s2 (18 of 40 bins, 5 sites), and for 5 to 10 bins under every other reading and seed, so the criterion's test finds a response. GP reaches at most 2 bins in a row where two or more sites allow a bootstrap.

This is weak evidence against the paper. The response is small, 0.004 to 0.012 log10 units over the epoch, against 0.034 in the first third of speech in STN. It rests on 2 to 5 sites of two participants. With random signs per trial in place of a response, the 5-bin rule is met in 6% of draws with 5 sites and in 36% with the 2 sites of s1, and a run of 6 bins with 5 sites in 2%. That covers noise from trial to trial, not differences between participants. The run length of 5 is the criterion's choice, not the paper's.'''+CLK)
conc('claim:fig2d-stn-gp-divergence','''**Result: reproduced.** Under reading (b), STN lies above GP in 15 of the 20 bins of the first second after stimulus offset, starting at 0.20 s, which meets the criterion. Every seed does (14 to 16 bins). With random signs per trial in place of a response the criterion is met in 5% of draws. Under reading (a) STN is above in 7 of 20.

Four points limit this. Only model (b) with s2 leaves two GP sites. At the claim's seed these are one contact of one participant in two runs, and against the surrogates its response in run 3 is not significant (p = 0.10). STN is also above GP in 3 of the 10 bins before the offset. Locked to speech onset, the variant, STN is above in 2 of 20 bins and GP in 10.'''+CLK)
conc('claim:fig2d-lfp-peak-times','''**Result: not reproduced.** Both times are earlier than printed and outside tolerance: STN 0.38 s [0.30, 0.46] against 0.85, GP 0.77 s [0.30, 1.30] against 1.3 under reading (b), 0.39 and 0.77 s under (a), and 0.38 and 0.80 s with A04v5's 20 draws. No seed brings either within tolerance (GP 0.62 to 0.81 s). Both intervals lie above 0, so the part of the sentence that says activity peaks after speech onset holds. The GP value is the mean of two runs of one contact that peaks at 1.3 s in one and 0.3 s in the other.'''+CLK)
conc('claim:fig2d-gp-lfp-peaks-later','''**Result: partially reproduced.** Under reading (b), drawing as many sites as each region has, GP peaks 0.39 s after STN, within tolerance of 0.52, and the interval [-0.12, 0.98] includes 0. Reading (a) gives 0.38 s [-0.20, 1.00]. All seeds give the same under both (means 0.24 to 0.42 s).

A04v5's own number of 20 draws gives 0.42 s [0.20, 0.66], which excludes 0 and would read as reproduced. It is not adopted, because the script says the number should follow the number of channels in each group. Drawing 20 from two values makes the interval narrower than two values support. The two GP values are one contact in two runs, 1.3 and 0.3 s.'''+CLK)
conc('claim:fig2c-su-stimulus-modulation','''**Result: not reproduced.** Under s1, the wording of the Methods, no unit and no LFP site changes during the stimulus. Under s2 one unit increases (DM1033 unit3217) and one decreases (DM1037 unit907), 2 of 4 units (50%) against 2 of 10 LFP site-runs (20%), which would meet the criterion. But s2 types 28% of unit surrogates without a response as responding, and against the surrogates neither unit reaches 0.05 under either reading (unit3217 p = 0.07 and 0.10, unit907 p = 0.20 and 0.27). So s1 is adopted. Four units with 20 to 48 trials each give little power, and this says little about the paper's 58.''')
i=find(start='CONC-incdec'); put(i,'''**Result: not reproduced.** Under s1, the reading adopted, one unit increases (DM1033 unit3251) and none decreases. The readings disagree. s2 with the Methods' drift removal gives 2 INC and 1 DEC, and the bootstrap (b) gives 2 or 3 INC and 1 DEC, which would be a partial result. With A04v5's drift removal the same tests give 1 INC and 2 DEC, or 2 and 2, which would not. DM1033 unit3217 changes sign with the drift removal, and against the surrogates it does not respond (p = 0.30 and 0.25). Judged that way there is one increasing unit (unit3251, p = 0.007) and one decreasing (DM1037 unit907, p = 0.007 and 0.026), and INC does not outnumber DEC. The bootstrap types 42% to 70% of surrogates as responding. At the paper's shares, 4 units would show both types with more INC with probability 0.25 only, so this does not contradict the paper.''')
i=find(start='CONC-invU'); put(i,'''**Result: not reproduced.** The order is middle, soft, loud under both readings of the pair, both drift removals, and with all or only the task-active sites (+0.038, +0.016 and +0.009 log10 units with the Methods' drift removal and all sites). Middle is above soft, as in the paper, and loud is not. The two runs differ: middle is highest in run 2 (+0.051 and +0.053) and soft in run 3 (+0.045 and +0.042). This is one participant with two contacts in two runs, against 8 participants in the paper.''')
conc('claim:fig4-first-component-condition-independent','''**Result: partially reproduced.** The first component is condition-independent in both modalities under every reading and seed. It explains more than in the paper: 61.7% in LFP against 26.3%, and 57.7% in units against 35.6%. With the paper's lambda values it is 64.8% and 71.2%. Fewer sites leave less variance for other components, so higher percentages are expected.

The LFP cross-validation error is almost flat in lambda (0.9162 at the minimum, 0.9170 at 1e-7). With A06's 100 repetitions the choice flips between 0.215 and 0.464 from seed to seed. With 2000 all five seeds give 0.215, and these are used here and below. A06's 100 repetitions under the claim's seed (lambda 0.464, 47.0%) are shown as a variant.

In units one unit, DM1033 unit3251, holds 68% of the variance and nearly all the weight of the first component (-0.96), and DM1037 unit982 that of the first NOISE component (+0.96). The unit components describe single units more than a population.''')
conc('claim:fig4-secondary-components','''**Result: not reproduced.** The second and third condition-independent components explain 5.6% and 2.3% in LFP and 2.5% and 1.2% in units, the reverse of the paper's order, at every seed and under both drift removals. With the paper's lambda values the units are higher in the second only (9.5% against 9.1%, then 4.4% against 5.0%). The one variant in which units are higher in both is A06's 100 repetitions under the claim's seed (LFP 2.1% and 0.7%), where the search picks a lambda of 0.464 that more repetitions do not support.''')
conc('claim:fig4a-lfp-component-time-course','''**Result: partially reproduced.** Two of the four parts hold at every seed and reading. The mean during the stimulus is below 0, though only by 1.8% of the peak, and the last third of speech is lower than the middle third (0.62 against 0.73 of the peak). The rise starts 0.12 s before speech and not about 0.5 s, and the peak falls at 4.66 s, just inside the last third (from 4.53 s).''')
conc('claim:fig4-noise-component-variance','''**Result: not reproduced.** The first NOISE component explains 15.1% in LFP and 4.7% in units, so the units' share is the lower one under every reading. Neither is within tolerance of 9.8% and 20.4%. LFP is at 9.9% only with A06's 100 repetitions under the claim's seed.''')
conc('claim:fig4-noise-component-stable','''**Result: not reproduced.** The NOISE minus QUIET difference changes sign over the trial in both modalities. The majority sign holds in 68 of 100 bins in LFP and 60 in units, and its standard deviation over time is 1.9 times its mean in LFP and more than 80 times in units. In LFP the mean difference has one sign in every epoch and is close to 0 in PREP. In units it is negative from the gap to PREP (-0.67, -0.43, -0.36) and positive in speech (+0.77), and it follows DM1037 unit982, which carries this component.''')
conc('claim:fig4c-lfp-noise-decoding-weak','''**Result: partially reproduced.** One of two parts holds. Few bins are significant: 6 of 100 pass the 97.5th percentile and 7 the 95th. Accuracy is above 50% in 69 bins (64 to 74 over the seeds) and not in the 90 asked for. The mean is 50.9%, close to chance.''')
conc('claim:fig4e-lfp-encoding-independent','''**Result: reproduced.** Kendall p = 0.073, above the paper's threshold of 0.001 and, unlike the paper's 0.01, also above 0.05. With A04v5's drift removal p = 0.047. This does not show independence. The two weight vectors lie at 156 degrees, or 24 from opposite, where the paper has 67 (or 113), so they are closer to parallel than in the paper. With 10 sites the test has little power.''')
# blocked
i=find('blocked-power')-1
assert C[i]['cell_type']=='markdown'; put(i,'''## Blocked claims

The first cell gives the smallest p-values and the possible percentages with what is deposited. The second prints what the deposit does say about some blocked claims. It decides no outcome.

The paper's Data availability section says that the plotted datapoints are in its Source Data files, on the publisher's site. They are not in this deposit, were not supplied with the text and were not used. They hold values the authors computed, not recordings, but they are a public route by which a later attempt could recompute some of the printed tests below.''')
i=find('blocked-descriptive')+1
s=src(i); L_=[]
for l in s.split('\n'):
    if l.startswith('| fig2c-su-inc-dec-counts |') or l.startswith('| fig3a-gp-inverted-u |'): continue
    if l.startswith('| fig3f-su-proportions |'): l="| fig3f-su-proportions | data missing | 51 of the paper's 55 units are not in the deposit. With 4, the shares can only be multiples of 25%, none within tolerance, so neither the full nor the partial outcome can be reached. SPEECH modulates 1 of the 4 units under reading (a) and 2 under (b), and NOISE 1 under both. |"
    if l.startswith('| noise-coding-more-common-in-units |'): l="| noise-coding-more-common-in-units | data missing | Depends on fig3f-su-proportions, blocked, and the protocol blocks a claim that depends on a blocked one. By its own criterion the data would meet it: 1 of 4 units and 0 of 10 LFP site-runs are NOISE-modulated under both readings. That rests on one unit (unit3217, p = 0.026). |"
    if l.startswith('| fig3f-su-anticorrelated |'): l="| fig3f-su-anticorrelated | data missing | Depends on fig3f-su-proportions, blocked. 4 units are too few: the smallest one-sided Barnard p is 0.0625. |"
    L_.append(l)
put(i,'\n'.join(L_))
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
cp entries/bullock-2026/reproduce_bullock_2026.ipynb $TMPDIR/nb1.ipynb
python3 $TMPDIR/edit2.py && python3 - <<'E'
import json
d=json.load(open('entries/bullock-2026/reproduce_bullock_2026.ipynb'))
print([ (i,''.join(c['source'])[:60]) for i,c in enumerate(d['cells']) if 'CONC-' in ''.join(c['source'])])
E
date -u
```

```
[]
Sat Dec 26 10:12:26 UTC 2026
```

**Agent**

Next come the attempt record with the verification round, plus the summary and README, both generated from the record so they can't drift apart.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import yaml,json,re,os
rp='attempts/bullock-2026-01.yaml'; import subprocess
R=yaml.safe_load(subprocess.run(['git','show','HEAD:'+rp],capture_output=True,text=True,check=True).stdout)
O={o['claim']:o for o in R['outcomes']}
CLOCK=" DM1037's neural clock could not be confirmed, and it gives 2 of the 5 STN sites."
D3=O['fig2d-stn-gp-divergence']['deviations'][0]
MODEL=lambda tail:"Assumption on the channel model that selects task-active sites. The Methods judge the coefficient (reading a), the Results, the Fig. 3 legend and A04v5 the F-statistic (reading b). Reading (b) is adopted. "+tail
S2='''Assumption on the sliding-window test. The Methods compare "average activity within a 250 ms window" and do not say what one observation is. s1 takes one mean per trial, s2 every 10 ms sample (A04v5). s1 is adopted elsewhere in this attempt, but it leaves one GP site at most and so no comparison of STN with GP. s2, the reading of the published code, is used here, although it types 41% of LFP surrogates without a response as responding.'''
S1='''Assumption on the sliding-window test. The Methods compare "average activity within a 250 ms window" and do not say what one observation is. s1, one mean per trial, is adopted, as the wording of the Methods and because s2, every 10 ms sample (A04v5), treats correlated samples as independent. On surrogates without a response s2 types %s of units as responding and s1 at most 1%%.'''
CAL="The false alarm rates come from 150 surrogates per site, the site's mean course removed and each trial's sign drawn at random. This check is the attempt's own, not the paper's."
BLK='Noise blocks in the permutation are 10 consecutive trials (Methods, Experimental paradigm, "Each block consisted of 10 trials"). The first version of the entry merged neighbouring blocks of one condition, now a variant.'
LAMD='The number of repetitions of the cross-validation is not in the Methods ("standard parameters"). A06 uses 100 and notes "increase this number to ~10 for better accuracy" beside it. 100 leave the choice for LFP to chance (0.215 or 0.464 by seed), so 2000 are used, at which all five seeds agree. 100 under the claim\'s seed is a variant.'
def dv(c,*new,drop=()):
    o=O[c]; o['deviations']=[d for d in o.get('deviations',[]) if not any(x in d for x in drop)]+list(new)
def flag(c,assumed=None,seed=None):
    o=O[c]
    for k,v in (('assumed',assumed),('seed_sensitive',seed)):
        if v: o[k]=True
        elif v is False: o.pop(k,None)
o=O['fig2b-lfp-positive-only']; o['notes']="0 DEC sites among 4 to 8 task-active ones, under both model readings, s1 and s2, and all five seeds. INC are 2 to 3 under s1 and 4 to 8 under s2. Most active sites have no significant window run under s1, which tests the claim weakly. The most negative coefficient is -0.026 log10 units."
dv('fig2b-lfp-positive-only',BLK)
o=O['fig2d-lfp-speech-activation']; o['notes']+=" By participant, middle and last are raised in DM1015 (+0.088, +0.066) and DM1033 (+0.043, +0.034) and not in DM1037 (-0.005, -0.006), whose neural clock could not be confirmed. The 10 site-runs come from 3 participants and are not independent, which the test ignores."
o=O['fig2d-stimulus-no-lfp-response']; o['notes']="STN interval above 0 for a longest run of 6 bins from 0.20 s (model b, s2, 5 sites, 18 of 40 bins), 5 to 6 bins (model a, s2, 4 sites), 10 bins (s1, 2 sites), under all seeds. The limit is 5. GP at most 2 bins in a row (2 to 3 sites), and too few sites for a bootstrap under the other readings. The evidence against the paper is weak. The mean STN rise over the epoch is 0.004 to 0.012 log10 units by site, from 2 to 5 sites of two participants. With random signs per trial in place of a response the rule is met in 6% of draws with 5 sites and 36% with 2, and a run of 6 with 5 sites in 2%. The run length is the criterion's, not the paper's."+CLOCK
dv('fig2d-stimulus-no-lfp-response',"How often the rule is met without a response is estimated by random signs per trial, shared by sites recorded together. This check is the attempt's own.")
c='fig2d-stn-gp-divergence'; o=O[c]; flag(c,seed=False)
o['deviations']=[D3,MODEL("Under (a) no GP site is INC and there is no test."),S2,CAL,"500 bootstrap samples (Methods for the peak times), A04v5 draws 100 here."]
o['notes']="Reading (b) STN above GP in 15 of 20 bins from 0 to 1 s, first at 0.20 s, GP never above. By seed 15, 14, 16, 16 and 16 of 20. Reading (a) 7 of 20, first at 0.25 s, a partial result. With random signs per trial in place of a response the criterion is met in 5% of draws. STN is above GP in 3 of 10 bins before the offset too. Locked to speech onset, STN is above in 2 of 20 bins and GP in 10. The two GP sites are one contact of one participant (DM1015 Lc) in two runs, against 5 STN sites of 2 participants, and in run 3 its response is not significant against the surrogates (p = 0.10)."+CLOCK
c='fig2d-lfp-peak-times'; o=O[c]; flag(c,seed=False); o['outcome']='not_reproduced'; o['measured']=[0.38,0.77]
SIZE='A sample of reading (b) is the mean of as many sites as the region has. A04v5 draws 20 and notes that the number "should be set according number of channels in each group". Its 20 is a variant.'
o['deviations']=[D3,MODEL("Under (a) no GP site is INC and there is no test."),S2,CAL,SIZE,"measured gives reading (b). Both readings fail on the same points."]
o['notes']="Reading (b) STN 0.38 [0.30, 0.46], GP 0.77 [0.30, 1.30] s. Reading (a) STN 0.39 [0.30, 0.50], GP 0.77 [0.30, 1.30] s. With 20 draws STN 0.38 [0.34, 0.42], GP 0.80 [0.60, 1.05] s. Tolerated are 0.57 to 1.13 and 1.12 to 1.48 s. GP means over seeds 0.77, 0.79, 0.63, 0.63, 0.63 (b), STN 0.38 in each. All intervals are above 0, so the part of the sentence that says both nuclei peak after speech onset holds. The criterion names no partial outcome. GP rests on one contact (DM1015 Lc) in two runs, with peaks at 1.3 and 0.3 s."+CLOCK
c='fig2d-gp-lfp-peaks-later'; o=O[c]; flag(c,seed=False); o['outcome']='partially_reproduced'; o['measured']=0.39
o['deviations']=[D3,MODEL("Under (a) no GP site is INC and there is no test."),S2,CAL,"Assumption on the size of a sample. "+SIZE]
o['notes']="Reading (b) 0.39 s [-0.12, 0.98], tolerated 0.17 to 0.87. Seeds +1000 to +4000 give 0.41 [-0.16, 0.96], 0.25 [-0.12, 0.67], 0.25 [-0.16, 0.92] and 0.26 [-0.16, 0.92]. Reading (a) 0.38 [-0.20, 1.00]. Both are partial, the mean within tolerance and 0 in the interval. The variant with 20 draws gives 0.42 [0.20, 0.66], above 0 at every seed, which would be reproduced, but it draws 20 from two values. The GP sites are one contact (DM1015 Lc) in two runs, peaking at 1.3 and 0.3 s."+CLOCK
c='fig2c-su-stimulus-modulation'; o=O[c]; o['outcome']='not_reproduced'
o['deviations']=[D3,S1%"28%",CAL,"Windows are those that lie within 0 to 2 s, ending every 100 ms from 0.3 to 2.0 s."]
o['notes']="s1 gives no unit and no LFP site. s2 gives 1 INC and 1 DEC of 4 units (50%) and 1 INC and 1 DEC of 10 LFP site-runs (20%), which would meet the criterion. Both drift removals agree. Against the surrogates neither unit reaches 0.05 (unit3217 p = 0.07 under s1 and 0.10 under s2, unit907 p = 0.20 and 0.27). From false alarms alone s2 would find 1.1 of 4 units and 1.9 of 10 LFP sites. Four units with 20 to 48 trials give little power. Question for the authors, what one observation of the t-test is (see findings). DM1037's neural clock, that of two of the units, could not be confirmed."
def tested(c,**k):
    o=O[c]; o.clear(); o.update(claim=c,outcome='not_reproduced',notebook='reproduce_bullock_2026.ipynb',output='claim:'+c,**k)
tested('fig2c-su-inc-dec-counts',measured=[25,0,75],assumed=True,deviations=[D3,S1%"69%",CAL,"The bootstrap of reading (b) is run with one mean per trial and with every sample, as the paper does not say which it resamples."],
 notes="s1 gives 1 INC, 0 DEC and 3 not modulated, neither full nor partial. The readings disagree. With the Methods' drift removal s2 gives 2 INC and 1 DEC, and the bootstrap 2 or 3 INC and 1 DEC at every seed, which would be partial. With A04v5's drift removal they give 1 INC and 2 DEC, or 2 and 2, which would not. unit3217 changes sign with the drift removal and does not respond against the surrogates (p = 0.30 and 0.25). Judged against them there is one INC (unit3251, p = 0.007) and one DEC (unit907, p = 0.007 and 0.026). The bootstrap types 42% to 70% of surrogates as responding. No share can be within tolerance with 4 units, and at the paper's shares 4 units would meet the partial outcome with probability 0.25, so the result says little about the paper's 58. Question for the authors, what one observation of the test is (see findings).")
tested('fig3a-gp-inverted-u',deviations=[D3,"Thirds are A04v5's percent_rank of the mean intensity over the first 1 s of speech, cut into three equal parts, within a run.","Task-active channels (A04v5) and all channels are both run and agree."],
 notes="GP means are middle 0.038, soft 0.016 and loud 0.009 log10 units (Methods' drift removal, 4 channel-runs), and the order middle, soft, loud is the same under both readings of the pair, both drift removals and both sets of channels. Middle against soft p = 0.63 over 4 channel-runs, 1.0 over 2 runs. p < 0.05 is out of reach with one participant, so only the partial outcome (order alone) could be met, and it is not. Middle is highest in run 2 and soft in run 3. One of the paper's 8 GP participants.")
c='fig3e-lfp-proportions'; o=O[c]; o['measured']=[50,0]; flag(c,seed=True); dv(c,BLK)
o['notes']="Reading (a) SPEECH 50%, NOISE 0%, reading (b) 70% and 0%, against 44 +/- 4.4 and 10 +/- 1. Over seeds (a) SPEECH 50, 50, 40, 50, 50 and (b) 70, 70, 80, 80, 80, NOISE 0 throughout. The 40% at seed +2000 is within tolerance and would be partial. Neighbouring blocks merged, (a) 60, 50, 50, 50, 60 and (b) 70, 70, 60, 80, 80. Code settings (a) 50% and 0%, (b) 90% and 20%. At the paper's rates, taking the sites as independent, 10 sites give no NOISE site with probability 0.35 and both percentages within tolerance with about 0.09, so the result says little about the cohort."
O['fig3f-su-proportions']['notes']=O['fig3f-su-proportions']['notes'].replace("none within tolerance. One of the 4 units is SPEECH-modulated and another NOISE-modulated, under both readings.","none within tolerance, so neither the full nor the partial outcome can be reached. SPEECH modulates 1 of the 4 units under reading (a) and 2 under (b), and NOISE 1 under both.")
O['noise-coding-more-common-in-units']['notes']=O['noise-coding-more-common-in-units']['notes'].replace("Depends on fig3f-su-proportions, blocked. In the deposit","Depends on fig3f-su-proportions, blocked, and the protocol blocks a claim that depends on a blocked one. By its own criterion the data would meet it. In the deposit").replace("the paper's direction, resting on one unit.","the paper's direction, resting on one unit (p = 0.026).")
O['fig3f-su-anticorrelated']['notes']=O['fig3f-su-anticorrelated']['notes'].replace("4 units are too few for the test.","4 units are too few for the test, whose smallest one-sided p is 0.0625.")
for c in ('fig3f-su-proportions','noise-coding-more-common-in-units'): assert ('neither the full' in O[c]['notes']) or ('would meet it' in O[c]['notes'])
for c in ('fig4-first-component-condition-independent','fig4-secondary-components','fig4a-lfp-component-time-course','fig4-noise-component-variance','fig4-noise-component-stable','fig4c-lfp-noise-decoding-weak','fig4e-lfp-encoding-independent'): dv(c,LAMD)
c='fig4-first-component-condition-independent'; O[c]['measured']=[61.7,57.7]
O[c]['notes']="LFP 61.7% (lambda 0.215) and units 57.7% (lambda 0.00464) at every seed. Code drift removal 61.6 and 55.9%. Paper's lambda 64.8 and 71.2%. 100 repetitions under the claim's seed, LFP 47.0% (lambda 0.464). The top component is condition-independent throughout. The LFP cross-validation error hardly depends on lambda (0.9162 at its minimum, 0.9170 at 1e-7). One unit (unit3251) holds 68% of the units' variance and most of the weight of their first component."
c='fig4-secondary-components'; O[c]['outcome']='not_reproduced'; O[c]['measured']=[5.6,2.3,2.5,1.2]; flag(c,assumed=True,seed=False)
O[c]['deviations'][-1]='Assumption. '+LAMD
O[c]['notes']="LFP 5.6 and 2.3, units 2.5 and 1.2% at every seed, the reverse of the paper's order. Paper 3.0, 2.1, 10.4 and 4.6. Code drift removal the same within 0.1. Paper's lambda LFP 9.1 and 5.0, units 9.5 and 4.4%. 100 repetitions under the claim's seed pick lambda 0.464 and give LFP 2.1 and 0.7%, which would be partial. More repetitions do not support that lambda."
c='fig4a-lfp-component-time-course'; O[c]['notes']=O[c]['notes'].replace("-0.024 of the peak","-0.018 of the peak").replace("last third 0.61 and middle third 0.72","last third 0.62 and middle third 0.73")
c='fig4-noise-component-variance'; O[c]['measured']=[15.1,4.7]
O[c]['notes']="LFP 15.1% and units 4.7% at every seed. Code drift removal 15.2 and 5.0%. Paper's lambda 15.5 and 12.9%. 100 repetitions under the claim's seed, LFP 9.9%. Units are never higher. Four STN units of two participants stand for the paper's 55 from both nuclei."
c='fig4-noise-component-stable'
O[c]['notes']="The majority sign holds in 68 of 100 bins in LFP and 60 in units at every seed (69 and 61 with the code's drift removal, 63 and 59 with the paper's lambda). Standard deviation over time divided by the mean 1.9 in LFP and 89 in units. NOISE minus QUIET in units is negative from the gap to PREP and positive in speech, and rests on unit982, which has nearly all the weight of this component."
c='fig4c-lfp-noise-decoding-weak'; print(O[c]['notes'], O[c].get('measured'))
O[c]['notes']="69 of 100 bins above 50% (66, 64, 65 and 74 at the other seeds), 90 needed. 6 bins above the shuffles' 97.5th percentile (3 to 6 over the seeds) and 7 above the 95th, fewer than half. Mean accuracy 50.9%, shuffles 49.9%. Code drift removal 63 to 73 bins above 50% and 2 to 6 significant."
c='fig4e-lfp-encoding-independent'; print(O[c].get('measured')); O[c]['measured']=156
O[c]['notes']="Tau -0.47, p = 0.073, angle 156 degrees at every seed. Code drift removal p = 0.047. Paper's lambda p = 0.60, angle 138. 100 repetitions under the claim's seed tau 0.64, p = 0.0091, angle 17. All are at or above 0.001. The angle is outside 67 +/- 6.7 and its mirror 113, nearer to parallel than the paper's, and does not decide. The criterion is met, and with 10 sites this does not show independence."
# findings
F=R['findings']
F[0]['statement']=F[0]['statement'].replace('29 of 51 findings','27 of 51 findings')
F[5]['statement']='''Question for the authors. In the sliding-window t-test, is one observation the mean of a trial's 250 ms window (the Methods' "average activity within a 250 ms window") or one 10 ms sample (A04v5)? The second types 9 of 10 LFP site-runs as increasing against 4 under the first. Under the first no unit changes during the stimulus. The first was assumed where both give a result, and the second for the comparisons of STN with GP, for which the first leaves too few sites.'''
F[6]['statement']=F[6]['statement'].replace('The two disagree on 3 of 10','The two disagree on 4 of 10')
F.append(dict(kind='other',about='paper',statement="A04v5's sliding-window t-test, fitted to every 10 ms sample of every trial, treats neighbouring samples as independent. In the deposited data their correlation is 0.71 to 0.91 in LFP and 0.99 or more in units. On surrogates with the response removed (random sign per trial) the test, with A04v5's threshold and run length, types 41% of LFP sites and 69% of units as responding around speech. Counts of INC and DEC sites and units made this way would be too high, if the printed ones were."))
# round
def r(c,ag,out,reason,resp='No change.'):
    d=dict(claim=c,agrees=ag)
    if out: d['outcome']=out
    d.update(reason=reason,response=resp); return d
Y,P,N,B='reproduced','partially_reproduced','not_reproduced','blocked'
LAMR=" (B4) Cross-validation flips between 0.215 and 0.464, two neighbouring grid values, and the error curve is almost flat. The write-up should not rest on seed +0 alone."
LAMX="The search now uses 2000 repetitions, at which all five seeds pick 0.215, and A06's 100 are a variant. "
V=[
r('participant-target-link',True,Y,"All three ids are in the table with a target. All LFP counts agree (trials 144, 77, 79). The DM1015 unit counts disagree (0 against 2 units) because those columns are empty."),
r('fig1d-lombard-intensity',True,Y,"One-sided paired t-test, p = 0.0138, n = 3. The NOISE increase in the silent gap (0.004-0.008) is far below the speech increase (0.049-0.089), so babble leakage does not explain it."),
r('fig1e-lombard-every-participant',True,Y,"3 of 3 participants and 4 of 4 runs pass. This covers 3 of the paper's 23."),
r('figs1-f0-increase',True,Y,"p = 0.018, n = 3. F0 is taken over all voiced speech samples, not vowels, and the notebook says so."),
r('epoch-durations',True,Y,"1.98, 1.00 and 1.97 s are all within tolerance. SPEECH is 0.33 s short against a tolerance of 0.38. (C) DM1015's SPEECH is short, and the number of speech runs per trial would rule out truncation.","Outcome unchanged. The number of speech marks per trial is now printed. It is 1 in every trial that has speech, so nothing is cut."),
r('fig1f-warping-aligns-intensity',True,Y,"Rise and fall are steeper after warping in both conditions, under all four variants."),
r('fig2b-lfp-positive-only',True,Y,'No task-active site is DEC under any reading or seed. Under s1 most active sites are "ns", so that reading is a weak test.',"Outcome unchanged. The result and notes now say that s1 tests the claim weakly."),
r('fig2d-lfp-speech-activation',True,P,"Reading (b) middle p = 0.017, last p = 0.030, PREP p = 0.61. No INC-site reading passes in full. (B7) The 10 site-runs come from 3 participants and are not independent. DM1037 alone shows no sustained activation (middle -0.005, last -0.006).","Outcome unchanged. The result now gives the effect by participant and says the site-runs are not independent."),
r('fig2d-stimulus-no-lfp-response',True,N,'STN has runs of 5 to 10 bins above 0 under every reading and seed. The evidence is weak. (B3) A percentile bootstrap over 2-5 sites is too narrow. On independent null sites with autocorrelation 0.95, a run of 5 or more bins occurred in 46% (n = 2), 20% (n = 3) and 13% (n = 5) of draws, at 0.8 in 23%, 3% and 1%. "not_reproduced" follows the criterion but should be worded as weak. The 5-bin run length is the claims file\'s choice, not the paper\'s.',"Outcome unchanged, now worded as weak. The rule is run on the real data with random signs per trial, shared by sites recorded together. It is met in 6% of draws with 5 sites and 36% with 2."),
r('fig2d-stn-gp-divergence',True,Y,"Model (b), s2, sample (b), STN is above GP in 14-16 of 20 bins, first at 0.20 s. It holds in 4 of 5 seeds. The fifth has one GP site and no test. Sample (a) gives 7 of 20. All GP sites are from one participant, and STN is already above GP in 3 of 10 bins before offset.","Outcome unchanged. With permutation blocks of 10 trials, as the Methods have them, every seed leaves 2 or 3 GP sites and gives the same outcome, so seed_sensitive is removed. Added how often the criterion is met without a response (5% of draws) and that the second GP site does not respond against the surrogates."),
r('fig2d-lfp-peak-times',False,N,"STN is about 0.38 s (range allowed 0.57-1.13). GP is 0.62-0.81 s (allowed 1.12-1.48).","Changed to not_reproduced. The criterion names no partial outcome and neither time is within tolerance. Reading (b) now draws as many sites as each region has (B2)."),
r('fig2d-gp-lfp-peaks-later',False,P,'The mean is 0.24-0.42 s, within tolerance. The interval excludes 0 only when 20 draws are taken from 2-3 GP sites. It includes 0 under sample (a) and b_group. (B2) This makes the interval too narrow. A04v5\'s own comment says 20 "should be set according number of channels in each group", so b_group is the faithful version here. The literal criterion would read "reproduced". I do not accept that.',"Changed to partially_reproduced. Reading (b) is now the version that draws as many sites as the region has, and 20 draws are a variant."),
r('fig2c-su-stimulus-modulation',False,P,"s2 meets the criterion (1 INC, 1 DEC, 50% against 20% for LFP). s1 finds nothing in units or LFP. The s2 result is not trustworthy. (B1) s2 treats every 10 ms sample as independent. With lag-1 autocorrelation of 0.8, 0.9 and 0.95 it called 18%, 32% and 55% of null sites modulated during the stimulus, and s1 0%. Adopting it as the deciding reading is not safe where s1 finds nothing.","Changed to not_reproduced, not to partial. The criterion names no partial outcome. The autocorrelation and the false alarm rate on the real data are now printed. s2 types 28% of unit surrogates as responding during the stimulus, and neither unit it finds reaches 0.05 against them (p = 0.07 to 0.27). So s1, the wording of the Methods, is adopted."),
r('fig3e-lfp-proportions',True,N,"SPEECH is 50-60% (a) or 60-80% (b), and NOISE is 0% in every seed. Neither is within tolerance and NOISE modulation does not occur. The notebook puts the chance of meeting both tolerances at about 0.09 even if the paper is right. (B9) channel_model merges adjacent blocks of the same condition, where A04v5's commented-out block shuffle uses fixed blocks of 10 trials.","Outcome unchanged. Blocks are now 10 trials, as in the Methods, with merged blocks as a variant. SPEECH is 40-50% (a) and 70-80% (b). One seed gives 40%, which would be partial, so seed_sensitive is set."),
r('fig4-first-component-condition-independent',True,P,"The first component is condition-independent in both modalities. Its variance is 47-62% (LFP) and 56-58% (units), against 26.3% and 35.6%."+LAMR+" (C) Encoder weights and variance per unit would show whether one unit dominates the unit dPCA.","Outcome unchanged. "+LAMX+"Added the variance and weights per unit. One unit holds 68% of the variance."),
r('fig4-secondary-components',False,N,'No reading has all four values in tolerance. "Units higher in both" holds in seeds +0 and +1000 only. It fails in the other three seeds and at the paper\'s lambda.'+LAMR,"Changed to not_reproduced. "+LAMX+"LFP is then higher in both components at every seed."),
r('fig4a-lfp-component-time-course',True,P,"Parts 1 and 4 hold. The upward crossing is at 2.88 s and the peak at 4.66 s, both outside their bounds, in every run.","Outcome unchanged. Numbers updated for the settled lambda."),
r('fig4-noise-component-variance',True,N,"Units are lower than LFP in every run (4.7-5.0% against 9.9-15.2%).","Outcome unchanged. Numbers updated for the settled lambda (15.1% and 4.7%)."),
r('fig4-noise-component-stable',True,N,"The majority sign holds in only 63-71 (LFP) and 59-62 (units) of 100 bins. (C) A plot of the NOISE and QUIET projections over time, for both modalities, would help show why the component is unstable.","Outcome unchanged. Added the plot and the difference by epoch. The unit component follows one unit."),
r('fig4-su-noise-decoding',True,N,"Mean accuracy is 52-53%, against 77 +/- 7.7. At most 8 bins exceed the 97.5th percentile and at most 18 the 95th. Shuffles average about 50%, as expected."),
r('fig4c-lfp-noise-decoding-weak',True,P,"Few bins are significant (2-6), but only 63-74 bins are above 50%, and 90 are needed. Mean accuracy of 51-52% is close to chance.","Outcome unchanged. Numbers updated for the settled lambda, and the result says the mean is close to chance."),
r('fig4e-lfp-encoding-independent',True,Y,"p is 0.0047-0.73, always at or above 0.001. The claim's own seed gives p = 0.009 and an angle of 17 degrees, meaning nearly parallel weights, against 67. The criterion passes, but independence is not supported.","Outcome unchanged. With the settled lambda p = 0.073 and the angle is 156 degrees. The result and notes now say that this does not show independence."),
]
SRC="Outcome unchanged. The notebook now names the paper's Source Data files as a public route not used here (B8)."
for cs,t in (("lombard-spl-increase figs1-vowel-duration-increase figs1-vowel-space-expansion figs2-respiration-depth figs7-beta-desynchronization","The columns printed hold no calibrated audio, vowel timing, formants, respiration or beta band."),
 ("fig2f-lfp-not-clustered fig2g-su-clustered fig2g-stn-su-centroid fig2g-gp-su-centroid","There are no coordinates in the deposit. The code repository's file list shows none for these three participants either."),
 ("figs4-updrs-off-no-correlation figs4-updrs-medication-no-correlation figs5-targets-similar-behavior",'With n = 3, only "reproduced" is possible.'),
 ("fig2e-su-peak-times fig2e-su-peak-no-region-difference fig3b-su-no-loudness-scaling fig3d-su-no-group-noise-effect","There is no GP unit."),
 ("fig3a-lfp-no-loudness-scaling figs10-gp-loudness-mid-sentence fig3c-gp-noise-baseline fig3c-gp-noise-speech fig3c-stn-no-noise-effect figs11-shuffled-labels-no-effect","p < 0.05 is out of reach with the pairs available."),
 ("fig3f-su-proportions fig4-su-encoding-independent","No multiple of 25% is within tolerance. The smallest Kendall p with 4 units is 0.083.")):
    V+=[r(c,True,B,t,SRC) for c in cs.split()]
V+=[r('fig3f-su-anticorrelated',True,B,"I computed a smallest one-sided Barnard p of 0.0625 with 4 units.","Outcome unchanged. The notebook now computes this bound."),
r('fig3e-lfp-independent',True,B,"Blocked (other). No NOISE site exists under the claim's model, so the table has an empty row."),
r('fig2c-su-inc-dec-counts',False,None,'Blocked (data_missing) for "reproduced". The partial outcome is testable. (B5) The blocking rule is applied unevenly. The criterion allows a partial outcome when both types occur and INC outnumbers DEC. s2 with the Methods drift gives 2 INC and 1 DEC, and s1 gives 1 INC and 0 DEC. With the code\'s drift, s2 gives 1 INC and 2 DEC. The bootstrap reading was never run. Either test these or state that partial outcomes do not count under the rule.',"Now tested, with the bootstrap reading, and not_reproduced. The rule in the notebook's header now counts a partial outcome the criterion names. s1, the adopted reading, has no DEC unit."),
r('fig3a-gp-inverted-u',False,None,'Blocked (data_missing) for "reproduced". The order part is testable, and it fails. (B5) Averaging the GP rows gives middle > soft > loud, not the paper\'s order.',"Now tested under both readings of the pair, and not_reproduced. The order is middle, soft, loud."),
r('noise-coding-more-common-in-units',True,B,'Blocked only through its dependency. It is testable by its own criterion. (B5) The result is 25% against 0% under both readings, which meets "reproduced", though it rests on one unit.',"Kept blocked. The protocol blocks a claim that depends on a blocked claim (Author, step 1.5), and fig3f-su-proportions cannot reach its full or partial outcome with 4 units. The notes now say that the data would meet this claim's own criterion."),
r('figs9-su-noise-both-signs',True,B,"Blocked through its dependency. Only one unit is NOISE-modulated, so the test would carry no information.")]
assert {v['claim'] for v in V}==set(O) and len(V)==52
R['verifications']=[dict(date='2026-12-26',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The first executed notebook with the conclusion cells and the summary removed, the helper module lombard.py and the claims file, with the paper's text. The verifier checked the figshare file list, tested helper functions on synthetic data, and did not download the dataset or re-run the notebook. It found no misreading in the claims file that changes a test. Its report is transcripts/bullock-2026/verifier-1-report.md. Other points of the report, with the reply. DM1037's clock (B6), the caveat now stands beside the timing claims. Unused or undocumented items (B9), the bootstrap option of sliding is now used, the start of the gap is checked, and the 30% artifact rule is stated. The outputs asked for under C are added.",results=V)]
R['outcomes']=[O[o['claim']] for o in R['outcomes']]
yaml.safe_dump(R,open(rp,'w'),sort_keys=False,width=100,allow_unicode=True)
from collections import Counter
cnt=Counter(o['outcome'] for o in R['outcomes']); print(cnt)
W={Y:'reproduced',P:'partially reproduced',N:'not reproduced'}
def lab(o):
    if o['outcome']==B: return 'blocked: '+o['blocked_by'].replace('_',' ')
    x=[t for k,t in (('assumed','rests on an assumption'),('seed_sensitive','depends on the seed')) if o.get(k)]
    return W[o['outcome']]+(f" ({', '.join(x)})" if x else '')
p='entries/bullock-2026/reproduce_bullock_2026.ipynb'; nb=json.load(open(p)); c=next(c for c in nb['cells'] if ''.join(c['source']).startswith('## Summary')); s=''.join(c['source'])
nt=52-cnt[B]
s=re.sub(r"22 of 52 claims.*?in two runs\.",f"{nt} of 52 claims were tested, one of them the registry's link claim: {cnt[Y]} reproduced, {cnt[P]} partially reproduced, {cnt[N]} not reproduced. {cnt[B]} are blocked. The behavioural findings hold in the deposited participants. The findings on LFP and units rest on so few sites that neither agreement nor disagreement says much about the cohort. `fig2d-stn-gp-divergence` in particular meets its criterion on one GP contact recorded in two runs.",s,flags=re.S)
s=re.sub(r"^\| ([a-z0-9-]+) \| (?!Outcome).*\|$",lambda m:f"| {m[1]} | {lab(O[m[1]])} |" if m[1] in O else m[0],s,flags=re.M)
a="- Reading (b) of the channel model and s2 of the sliding-window test are assumptions where the readings disagree. Four outcomes rest on one or both."
assert a in s
s=s.replace(a,'''- Where the readings of a test disagree, one is adopted as an assumption: the F-statistic for the channel model, one mean per trial (s1) for the sliding-window test, and every sample (s2, the published code) for the comparisons of STN with GP, where s1 leaves too few sites. s2 finds responses in 41% of LFP surrogates that have none.
- Lambda of the dPCA is searched with 2000 repetitions, not A06's 100, because 100 leave the choice to chance.
- Two checks are this attempt's own: surrogates with a random sign per trial for the sliding-window test, and the same for the bootstraps over sites.
- DM1037's neural clock could not be confirmed. It gives 3 of the 6 STN LFP sites and 2 of the 4 units.''')
s=s.replace('29 of 51 findings','27 of 51 findings'); c['source']=s.splitlines(True); json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
# README
q='entries/bullock-2026/README.md'; t=subprocess.run(['git','show','HEAD:'+q],capture_output=True,text=True,check=True).stdout
cap=lambda x:x[0].upper()+x[1:]
def row(label,c,new=None):
    global t
    n=len(re.findall(rf"^\| {re.escape(label)} \| .*\|$",t,flags=re.M)); assert n==1,(label,n)
    t=re.sub(rf"^\| {re.escape(label)} \| .*\|$",lambda m:f"| {label} | {cap(lab(O[c]))} |",t,flags=re.M)
for l,c in (("STN and GP diverged at stimulus offset for about 1 s","fig2d-stn-gp-divergence"),("LFP peaked after speech onset, STN 0.85 s, GP 1.3 s","fig2d-lfp-peak-times"),("LFP peaked 0.52 s later in GP than in STN","fig2d-gp-lfp-peaks-later"),("Unit rates rose or fell during the stimulus, unlike LFP","fig2c-su-stimulus-modulation"),("44% of LFP sites modulated by speech, 10% by noise","fig3e-lfp-proportions"),("Second and third such components explain more in units","fig4-secondary-components")): row(l,c)
k="| Unit rates rose or fell during the stimulus, unlike LFP |"; l=next(x for x in t.split('\n') if x.startswith(k))
t=t.replace(l,l+f"\n| 26 INC, 12 DEC, 20 other of 58 units | {cap(lab(O['fig2c-su-inc-dec-counts']))} |\n| GP highest for middle loudness, then loud, then soft | {cap(lab(O['fig3a-gp-inverted-u']))} |")
t=t.replace("| 29 other findings: ","| 27 other findings: ").replace(" 26 INC, 12 DEC, 20 other of 58 units; Unit peaks"," Unit peaks").replace(" GP highest for middle loudness; Units"," Units")
a='''GP is one participant here, and there is no GP unit. The two outcomes on GP timing that meet their
criteria rest on one contact recorded in two runs and are weak evidence.'''; assert a in t
t=t.replace(a,'''GP is one participant here, and there is no GP unit. The outcomes on GP timing rest on one contact
recorded in two runs and are weak evidence.

The published code's sliding-window test finds responses in 41% of LFP sites and 69% of units from
which the response was removed. The notebook measures this and uses a reading with few false alarms
where it can.''')
t=t.replace("It takes about one minute.","It takes about four minutes.")
open(q,'w').write(t)
e='entries/bullock-2026/entry.yaml'; x=open(e).read().replace('runtime_minutes: 2','runtime_minutes: 4'); open(e,'w').write(x)
E
python3 $TMPDIR/edit3.py && grep -n "—\|–\|rather" attempts/bullock-2026-01.yaml entries/bullock-2026/README.md entries/bullock-2026/lombard.py entries/bullock-2026/*.ipynb | cut -c1-160; grep -n "standard parameters\|to ~10 for better" $TMPDIR/code/A06_dpca.m; (time python tools/entry.py all entries/bullock-2026) 2>&1 | tail -12; date -u
```

```
Bins above 50% 70, 69, 64, 65, 74 of 100 over the seeds (the criterion asks for 90). Bins above the 97.5th percentile 4, 5, 4, 3, 4, above the 95th 5, 9, 9, 5, 10. Mean accuracy 51.1, 51.0, 51.0, 50.6, 52.0%. None
17
Counter({'blocked': 28, 'not_reproduced': 10, 'reproduced': 9, 'partially_reproduced': 5})
473:            'numRep', NUM_SUBSAMPLES, ...  % increase this number to ~10 for better accuracy
Installed kernelspec registry-bullock-2026 in executed/bullock-2026/.venv/share/jupyter/kernels/registry-bullock-2026
0 error(s)
pass  reproduce_bullock_2026.ipynb  (235 s)

real	4m10.217s
user	12m43.078s
sys	0m4.669s
Sat Dec 26 10:18:36 UTC 2026
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py check-sliding-test blocked-power blocked-descriptive claim:fig3a-gp-inverted-u | grep -v "^  DM10.*\[" ; grep -n "loud-soft\|Loud minus soft\|0.028 to 0.103\|At one\|merged" -r entries/bullock-2026/*.ipynb attempts/bullock-2026-01.yaml | cut -c1-240; git diff --stat; sed -n 1,45p entries/bullock-2026/README.md | cut -c1-150
```

```
#### 36 ['check-sliding-test']
Autocorrelation of drift-corrected activity within trials, at lags of (ms): [10, 20, 50, 100, 200, 500]

Windows locked to speech onset:
                           site kind  s1_top_t s1_type  s1_false_alarm  s1_p_calibrated  s2_top_t s2_type  s2_false_alarm  s2_p_calibrated
              DM1015_2_macro_Lm  LFP     4.268     INC           0.000            0.007    21.239     INC           0.673            0.007
              DM1015_3_macro_Lm  LFP     2.430      ns           0.000            0.086     9.290     INC           0.593            0.093
              DM1015_2_macro_Lc  LFP     4.709     INC           0.000            0.007    24.368     INC           0.760            0.007
              DM1015_3_macro_Lc  LFP     2.341      ns           0.000            0.106     9.144     INC           0.567            0.099
              DM1033_3_macro_Ll  LFP     6.667     INC           0.000            0.007    16.392     INC           0.187            0.007
              DM1033_3_macro_Lc  LFP     6.656     INC           0.007            0.007    16.916     INC           0.193            0.007
              DM1033_3_macro_Lp  LFP     3.774      ns           0.000            0.013     8.558     INC           0.220            0.020
              DM1037_1_macro_Lm  LFP     5.133      ns           0.000            0.007    16.305     INC           0.347            0.007
              DM1037_1_macro_Lc  LFP     4.425      ns           0.000            0.013    12.162     INC           0.340            0.013
              DM1037_1_macro_Lp  LFP     3.145      ns           0.000            0.060     7.661      ns           0.233            0.073
DM1033_3_micro_l_run03_unit3251 unit     6.854     INC           0.000            0.007    37.812     INC           0.720            0.007
DM1033_3_micro_l_run03_unit3217 unit    -2.348      ns           0.000            0.298    10.526     INC           0.607            0.245
 DM1037_1_micro_c_run01_u
[... 140 more lines not kept]
```

**Agent**

One stale number turned up (loud minus soft in the blocked table, from the corrected thirds), and I had shortened a quote from the paper's code too much. I'll fix both and do the final clean run.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml
p='entries/bullock-2026/reproduce_bullock_2026.ipynb'; s=open(p).read()
def R(s,a,b,n=1):
    assert s.count(a)==n,(a,s.count(a)); return s.replace(a,b)
s=R(s,"(0.028 to 0.103 log10 units) and mixed in STN (-0.011 to 0.012)","(0.020 to 0.125 log10 units) and mixed in STN (-0.007 to 0.013)")
s=R(s,'# A06 uses 100 and notes \\"increase this number ... for better accuracy\\"; 100 is shown as a variant','# A06 uses 100, which leave the LFP choice to the seed (printed below); 100 is shown as a variant')
json.loads(s); open(p,'w').write(s)
q='attempts/bullock-2026-01.yaml'; d=yaml.safe_load(open(q)); k=0
for o in d['outcomes']:
    if o['claim']=='figs10-gp-loudness-mid-sentence': o['notes']=R(o['notes'],"(0.028 to 0.103 log10 units) and mixed in STN (-0.011 to 0.012)","(0.020 to 0.125 log10 units) and mixed in STN (-0.007 to 0.013)")
    for i,x in enumerate(o.get('deviations',[])):
        a=' and notes "increase this number to ~10 for better accuracy" beside it'
        if a in x: o['deviations'][i]=x.replace(a,''); k+=1
print(k); yaml.safe_dump(d,open(q,'w'),sort_keys=False,width=100,allow_unicode=True)
E
python tools/entry.py all entries/bullock-2026 2>&1 | tail -4; date -u
python3 - <<'E'
import json,yaml,re
d=json.load(open('executed/bullock-2026/reproduce_bullock_2026.ipynb')); e=[o for c in d['cells'] for o in c.get('outputs',[]) if o['output_type']=='error']; print('errors',len(e))
tags={t for c in d['cells'] for t in c['metadata'].get('tags',[])}
r=yaml.safe_load(open('attempts/bullock-2026-01.yaml'))
print('missing tags',[o['output'] for o in r['outcomes'] if o.get('output') and o['output'] not in tags],[f.get('output') for f in r['findings'] if f.get('output') and f['output'] not in tags])
s=''.join(next(c for c in d['cells'] if ''.join(c['source']).startswith('## Summary'))['source']); print(s[:900]); print(re.findall(r'^\| (?:fig2d|fig2c|fig3a-gp|fig4-sec|fig3e).*',s,flags=re.M))
E
python3 $TMPDIR/show.py claim:fig3e-lfp-proportions claim:fig2d-stimulus-no-lfp-response claim:fig2d-gp-lfp-peaks-later claim:fig4e-lfp-encoding-independent blocked-descriptive | grep -i "seed +\|rule met\|sample (\|drift methods 0\|DM1015.*GP \|so far"; git status --short | grep -v '^??'
```

```
7
Installed kernelspec registry-bullock-2026 in executed/bullock-2026/.venv/share/jupyter/kernels/registry-bullock-2026
0 error(s)
pass  reproduce_bullock_2026.ipynb  (229 s)
Sat Dec 26 10:23:09 UTC 2026
errors 0
missing tags [] []
## Summary

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

24 of 52 claims were tested, one of them the registry's link claim: 9 reproduced, 5 partially reproduced, 10 not reproduced. 28 are blocked. The behavioural findings hold in the deposited participants. The findings on LFP and units rest on so few sites that neither agreement nor disagreement says much about the cohort. `fig2d-stn-gp-divergence` in particular meets its criterion on one GP contact recorded in two runs.

| Claim | Outcome |
|---|---|
| fig1d-lombard-intensity | reproduced |
| fig1e-lombard-every-participant | reproduced |
| lombard-spl-increase | blocked: data missing |
| figs1-f0-increase | reproduced |
| figs1-vowel-duration-increase | blocked: data missing |
[... 35 more lines not kept]
```

**Agent**

The round-1 revision of `bullock-2026-01` is finished. The entry re-ran clean (0 errors, about 4 minutes), and I updated the conclusions, summary, README and attempt record from the executed outputs. Of 52 claims, 24 are tested: 9 reproduced, 5 partially reproduced and 10 not reproduced. The other 28 are blocked. Nothing is committed.

## Outcomes that changed

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2d-lfp-peak-times` | partial | not reproduced | Neither peak time is within tolerance, and the criterion names no partial outcome. |
| `fig2d-gp-lfp-peaks-later` | reproduced | partial | Drawing as many sites as each region has gives an interval that includes 0. The earlier 20 draws came from only two values. |
| `fig2c-su-stimulus-modulation` | reproduced | not reproduced | The published code's test found the two units, but neither stands out from data with the response removed (p = 0.07 to 0.27). |
| `fig4-secondary-components` | partial | not reproduced | With enough cross-validation repetitions, all five seeds pick the same lambda, and LFP is then higher than units. |
| `fig2c-su-inc-dec-counts` | blocked | not reproduced | The partial outcome could be tested, so I tested it. |
| `fig3a-gp-inverted-u` | blocked | not reproduced | The order could be tested. It is middle, soft, loud, where the paper has middle, loud, soft. |

The first four now match or go beyond the verifier's view. For `fig2c-su-stimulus-modulation` the verifier would give partial, and I recorded that disagreement.

## Added or corrected
- **Sliding-window test:** on the real data with the response removed, the published code's version finds responses in 41% of LFP sites and 69% of units. It is now used only to compare STN with GP, where the stricter version leaves too few sites. I added this as a finding about the paper's code.
- **Noise blocks:** the permutation test now uses the 10-trial blocks the Methods describe. My first version merged neighbouring blocks. No outcome changed because of this, but `fig3e-lfp-proportions` is now marked as depending on the seed.
- **Outputs the verifier asked for:**
  - autocorrelation of each site
  - silent-gap and speech-mark checks
  - weights and variance per unit
  - a plot of the noise component
  - the bootstrap reading of unit types
- **Wording:** the stimulus-response result is now described as weak evidence. The caveat about DM1037's unconfirmed neural clock sits beside the timing claims.
- **Download retries:** the paper's code host kept returning 503 errors, so the helper now retries.

## Not done
- **`noise-coding-more-common-in-units` stays blocked.** The verifier noted it meets its own criterion, but the protocol blocks a claim that depends on a blocked one. The notes say so.
- **The paper's Source Data files were not used.** They were not supplied with the text. The notebook names them as a route for a later attempt.
- **No question for a reader was added**, because the verifier found no misreading in the claims file that changes a test.

## End of run

39 turns, 25 minutes, $4.32 at API prices, result: success.
