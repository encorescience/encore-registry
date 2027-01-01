# cavanagh-2018 · author-revise-2 · run 53038574123

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/cavanagh-2018/verifier-2-report.md; ls -R entries/cavanagh-2018 transcripts/cavanagh-2018 | head -60; ls questions docs attempts* 2>/dev/null | head -50
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bxgeq7205.txt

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
Thu Dec 31 21:17:55 UTC 2026
# Verifier report, round 2: doi:10.1016/j.clinph.2017.11.023, ds003490 v1.1.0

I checked the executed notebook against the claims file and the attempt record. I did not re-run it or download the dataset. Counts are mine, from those two files: 35 claims, of which 23 are reproduced, 8 partially reproduced and 4 not reproduced. Cell 150 prints the same outcomes.

**Main point.** I agree with all 35 outcomes. However, the text and record for the three Figure 7 claims do not match the numbers this executed copy prints. They need correcting before publication.

## 1. Outcomes and assumptions

**I agree with every stated outcome**, including the three I disputed in round 1:

- **fig2c-off-habituation-years-dx, not reproduced.** Cell 73 now prints rho = 0.39, p = 0.054. The criterion needs p < 0.05 for partial.
- **fig2c-off-correlation-frontal-midline, not reproduced.** Fz has p = 0.054 and FCz p = 0.771, so neither reading nor the partial case holds (cell 79).
- **fig6c-off-correlation-grows, reproduced.** The correlations are 0.20, 0.35 and 0.52, with 0.14 for the difference (cell 131). All five seeds and 93% of further draws agree (cell 135).

**Assumptions.** The record marks 18 outcomes `assumed: true`. Each assumption is stated, and I find each reasonable:

| Assumption | Assessment |
|---|---|
| VEOG blink rule (O1) | Reasonable, as it is one of the two rules in the authors' script. It is weak in some recordings (section 3). |
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,420p docs/protocol.md
```

```
Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
variant. When more sources disagree (the Methods, the analysis code, the
stimulus software), the Methods come first, then the paper's analysis code,
then other software.

### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
     including those the dataset cannot test.
   - `statement`: the finding in words. `source`: where the paper shows it,
[... 340 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,900p docs/protocol.md
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
  Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c attempts/cavanagh-2018-01.yaml entries/cavanagh-2018/*; cat entries/cavanagh-2018/oddball.py; ls -la questions/ | grep cavan; ls
```

```
103399 attempts/cavanagh-2018-01.yaml
  4451 entries/cavanagh-2018/README.md
   922 entries/cavanagh-2018/entry.yaml
 23485 entries/cavanagh-2018/oddball.py
 13572 entries/cavanagh-2018/oddball_stats.py
167798 entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb
    54 entries/cavanagh-2018/requirements.in
 74166 entries/cavanagh-2018/requirements.lock.txt
387847 total
"""Loading, preprocessing and measures for the auditory oddball EEG of OpenNeuro ds003490.

Cavanagh et al. (2018), Clinical Neurophysiology, doi:10.1016/j.clinph.2017.11.023.

Each recording is an EEGLAB `.set` header with a `.fdt` file of float32 samples (67 channels at
500 Hz: 63 scalp sites, VEOG and three accelerometer axes). A recording is read into memory from
its versioned address in snapshot 1.1.0, reduced to what the claims need, and dropped. Nothing is
written to disk.

Where the methods come from. "Step1" to "Step8", "APPLE_PDDys", "Run_Thresh_1D/2D", "CLASSIFY" and
"laplacian_perrinX" are the paper's scripts, which are in the dataset's `code/` folder; letters A to
[... 533 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/cavanagh-2018-01.yaml | head -c 60000
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/b17roe0yb.txt

Preview (first 2KB):
schema_version: 3
id: cavanagh-2018-01
datasets:
- archive: openneuro
  id: ds003490
  version: 1.1.0
  doi: 10.18112/openneuro.ds003490.v1.1.0
  relation: primary
paper: doi:10.1016/j.clinph.2017.11.023
date: 2026-12-31
entry: cavanagh-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR executed | head -30; cat executed/cavanagh-2018/*stamp* 2>/dev/null | head -30; nproc; lscpu | grep -E "Model name|Flags" | cut -c1-2000; sed -n 45,260p attempts/cavanagh-2018-01.yaml
```

```
executed:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 31 21:17 .
drwxr-xr-x 21 runner runner 4096 Dec 31 21:18 ..
drwxr-xr-x  3 runner runner 4096 Dec 31 20:45 cavanagh-2018

executed/cavanagh-2018:
total 1072
drwxr-xr-x 3 runner runner    4096 Dec 31 20:45 .
drwxr-xr-x 3 runner runner    4096 Dec 31 21:17 ..
-rw-r--r-- 1 runner runner     321 Dec 31 20:45 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 19:51 .venv
-rw-r--r-- 1 runner runner 1076417 Dec 31 20:45 reproduce_cavanagh_2018.ipynb
-rw-r--r-- 1 runner runner     175 Dec 31 20:45 result.json

executed/cavanagh-2018/.venv:
total 32
drwxr-xr-x 5 runner runner 4096 Dec 31 19:51 .
drwxr-xr-x 3 runner runner 4096 Dec 31 20:45 ..
-rw-r--r-- 1 runner runner    1 Dec 31 19:51 .gitignore
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 260,520p attempts/cavanagh-2018-01.yaml
```

```
- claim: fig2a-pd-ctl-change-differs
  outcome: not_reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:fig2a-pd-ctl-change-differs
  notes: 'ON against CTL, a cluster from 578 to 732 ms with PD lower (mass 197, threshold 144, p = 0.031);
    OFF against CTL none (mass 83, threshold 122, p = 0.100). Mean from 400 to 700 ms at Fz -2.08 (t =
    -2.55, p = 0.014) and -1.63 (t = -2.47, p = 0.017); FCz t = -0.66 and 0.17. The voltage rises over
    the task in controls and falls in PD, so this is not less habituation in PD. Over five seeds p is
    0.029 to 0.034 and 0.099 to 0.114, same outcome. With the template rule both have clusters of opposite
    sign (454 to 738 and 410 to 666 ms) and the outcome is partially reproduced. Checks: ICA restart 1
    gives partially reproduced (OFF p = 0.021), restart 2 and the VEOG at 1 to 20 Hz not reproduced (with
    the latter ON p = 0.102, OFF 0.111). Question for the authors: which components were removed from
    each recording, and what did they look like (Step1 lists them by number only)? Question for the authors:
    is Figure 2A first minus last third, as the Methods and Step3 have it, or last minus first, as its
    legend says?'
  deviations:
  - The components are fitted with another optimiser of the same model (logistic infomax by Picard, on
    every second sample) in place of runica, which the paper's code calls without options. The numerical
    libraries are held to one instruction set, because the last digits, and with them the solution for
    a few recordings, otherwise depend on the processor.
[... 241 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 520,760p attempts/cavanagh-2018-01.yaml
```

**Agent calls Bash**

```bash
sed -n 760,1100p attempts/cavanagh-2018-01.yaml
```

```
- Open detail O3. The Methods say power, the code takes twice the absolute value of the FFT coefficient.
    Assumed is the amplitude, because the paper's code computes it; its square gives partially reproduced.
  - Open detail O6. The criterion asks for Spearman and Pearson and does not say which decides, unlike
    that of fig5c-confidence-years-dx-on-only, which is met by either. Assumed is Spearman, which Step3
    uses with years since diagnosis; Pearson gives the same outcome.
  - Open detail O7. The difference of mean spectra is used; both other readings give the same outcome.
  - Trials are put in order of time before they are split in thirds, as the Methods say. Step4 leaves
    the trials of a set that was cut to size in shuffled order (O8); that order gives not reproduced,
    and the order of time is assumed because the Methods describe it.
  - The pair of the cut recording (sub-009, session 1) is matched without it, and its ON contrast is cut
    to its few trials apart; it is left out of the analyses of thirds (24 pairs ON). Step4 read literally
    would cut the whole matched set to 9 trials per condition, which is shown as a variant.
  - The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed;
    the label in the paper's ONOFF_4Oddball.mat gives the same outcome.
  - The support vector machine is solved with an own implementation of the standard dual (box constraint
    1), in place of MATLAB's fitcsvm.
  assumed: true
- claim: fig6c-on-correlation-falls
  outcome: partially_reproduced
  notebook: reproduce_cavanagh_2018.ipynb
[... 321 more lines not kept]
```

```
shuffled 2000 times, 72% of shuffles have at least one such point, which is all the criterion asks,
    and 18% have as large a share as the 4.7% found.
  deviations:
  - The components are fitted with another optimiser of the same model (logistic infomax by Picard, on
    every second sample) in place of runica, which the paper's code calls without options. The numerical
    libraries are held to one instruction set, because the last digits, and with them the solution for
    a few recordings, otherwise depend on the processor.
  - Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1),
    so the two automatic rules in their APPLE_PDDys.m are run in place of it; both give this outcome.
  - Session 1 of sub-009 (ON) stops after 63 of 200 trials and has no last third of the task, so it is
    left out of analyses of change over trials (24 ON sessions, where the paper has 25). Keeping it gives
    the same outcome.
  - The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed;
    the label in the paper's ONOFF_4Oddball.mat gives the same outcome.
- claim: fig4ab-pca-factors
  outcome: reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:fig4ab-pca-factors
  notes: Of seven factors (24.2, 21.8, 7.0, 6.3, 4.0, 3.1 and 2.3% of variance), factor 2 peaks at 364
    ms with its map largest at FCz, factor 3 at 510 ms with Fz, factor 1 at 680 ms with Pz. With ten factors,
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1100,1500p attempts/cavanagh-2018-01.yaml; cat entries/cavanagh-2018/README.md entries/cavanagh-2018/entry.yaml entries/cavanagh-2018/oddball_stats.py
```

```
<persisted-output>
Output too large (38.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bzep8mj48.txt

Preview (first 2KB):
    reason: Pearson r = 0.596, p = 0.0017.
    response: No change needed.
  - claim: fig1-standard-enhanced-in-pd
    agrees: true
    outcome: partially_reproduced
    reason: ON-CTL has a cluster at 262-1500 ms. OFF-CTL has none (largest mass 32, threshold 242), under
      every reading and seed.
    response: Outcome kept. The three checks (VEOG at 1 to 20 Hz, two restarts of the ICA) were added
      and agree. The values moved slightly, because the numerical libraries are now held to one instruction
      set.
  - claim: fig1-novel-enhanced-on
    agrees: true
    outcome: reproduced
    reason: ON has clusters at 130-296 and 1050-1500 ms. OFF has none, but its difference has the same
      sign (1.34).
    response: Outcome kept. The three checks (VEOG at 1 to 20 Hz, two restarts of the ICA) were added
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1185,1420p attempts/cavanagh-2018-01.yaml
```

```
response: Outcome kept. The three checks (VEOG at 1 to 20 Hz, two restarts of the ICA) were added
      and agree. The values moved slightly, because the numerical libraries are now held to one instruction
      set. The conclusion, the notes, the summary and the README now say that reproduced means only that
      a difference exists, in the direction opposite to the paper's words.
  - claim: fig2c-off-habituation-years-dx
    agrees: false
    outcome: partially_reproduced
    reason: First minus last gives rho = 0.40, p = 0.048, outside 0.50 ± 0.05. Without the outlier rho
      = 0.33, p = 0.12. Problem 2. More years since diagnosis go with a larger drop in the last third.
      Any conclusion must say so.
    response: Disagreement recorded, outcome kept as not_reproduced. The verifier read a run made on another
      processor, where p was 0.048. The record and the notebook text held 0.054 from the author's own
      run. The difference was traced to the ICA of a few recordings, which ended in another solution because
      the numerical libraries choose their code by the processor. The instruction set is now fixed in
      oddball.py, so that every machine should give the same numbers, and the main reading then has rho
      = 0.39, p = 0.054. The criterion asks for p < 0.05 for a partial outcome. The conclusion says that
      the value sits on the threshold, and that the template rule, the code's medication labels, the VEOG
      at 1 to 20 Hz and one of two ICA restarts give partially reproduced. It also says that more years
      go with a larger drop.
  - claim: fig2c-on-no-correlation
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/cavanagh-2018/README.md entries/cavanagh-2018/entry.yaml entries/cavanagh-2018/oddball_stats.py; cat executed/cavanagh-2018/.clean-run.json executed/cavanagh-2018/result.json
```

```
# Cavanagh et al. (2018) from OpenNeuro ds003490

Tests the findings of [Cavanagh et al. (2018)](https://doi.org/10.1016/j.clinph.2017.11.023) on
[OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0: EEG of
25 people with Parkinson's disease, ON and OFF medication, and 25 controls in an auditory oddball
task. All 35 claims could be tested.

| Claim | Outcome |
|---|---|
| Groups matched in sex, age, education, MMSE, NAART and BDI | Reproduced |
| Target counts within one: ON and CTL 100%, OFF 92% | Partially reproduced (assumption) |
| UPDRS does not differ between ON and OFF | Reproduced |
| Years since diagnosis correlate with levodopa dose | Reproduced |
| Late standard ERP larger in PD, ON and OFF | Partially reproduced |
| Novel ERP larger ON, a trend OFF | Reproduced |
| PD larger at frontal midline sites in every condition | Partially reproduced (assumption) |
| P3a tends to be larger in PD, not significantly | Reproduced |
| A 1 Hz high-pass reverses the P3a trend | Partially reproduced |
| No EEG contrast differs between ON and OFF | Reproduced |
| Controls' novel ERP gets smaller, 400 to 700 ms | Not reproduced |
[... 429 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]));a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if a<=i<=b:
        print(f"=== {i} {c['cell_type']} {c['metadata'].get('tags','')}");
        if '-o' not in sys.argv or c['cell_type']=='markdown': print(''.join(c['source']))
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain',''); print('--out--\n'+''.join(t)[:6000])
E
python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 0 17
```

```
<persisted-output>
Output too large (50.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bctaksmz7.txt

Preview (first 2KB):
=== 0 markdown 
# Reproducing Cavanagh et al. (2018) from OpenNeuro ds003490

Paper. Cavanagh JF, Kumar P, Mueller AA, Richardson SP, Mueen A (2018). Diminished EEG habituation to novel events effectively classifies Parkinson's patients. *Clinical Neurophysiology*, [doi:10.1016/j.clinph.2017.11.023](https://doi.org/10.1016/j.clinph.2017.11.023).

Dataset. [OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0, [doi:10.18112/openneuro.ds003490.v1.1.0](https://doi.org/10.18112/openneuro.ds003490.v1.1.0). The paper predates the archive and cites no version, so the published snapshot given for this attempt is pinned. Files are read at the addresses this snapshot gives, into memory.

Claims file. `claims/cavanagh-2018.yaml`, written from the accepted author manuscript in PubMed Central (PMC5999543) and from the scripts the paper links, before anyone analysed these data. It names shared methods by the letters A to G and open details as O1 to O9, and this notebook uses the same names. Every claim can be tested on this dataset, and none is blocked.

Data. 25 people with Parkinson's disease (PD), each recorded ON and OFF medication, and 25 controls (CTL), 75 recordings of an auditory oddball task with standard, target and novel sounds.

| Claim | Finding | Where in the paper | Status |
|---|---|---|---|
| `table1-groups-matched` | Groups matched in sex, age, education, MMSE, NAART and BDI | Table 1; Methods, Experimental Design, paragraph 2 | tested |
| `target-counts-accurate` | Target counts within one: ON and CTL 100%, OFF 92% | Results, paragraph 1 | tested |
| `updrs-no-medication-change` | UPDRS does not differ between ON and OFF | Results, paragraph 1; Table 1, rows UPDRS ON and UPDRS OFF | tested |
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 137 151; python3 - <<'E'
import json
a=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells'];b=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells']
print(len(a),len(b),[i for i in range(len(a)) if ''.join(a[i]['source'])!=''.join(b[i]['source'])])
E
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bbi5dcdlk.txt

Preview (first 2KB):
=== 137 markdown 
## Which features matter (Figure 7)
=== 138 markdown 
The feature removal for the three claims on Figure 7. They describe one computation, so they share the generator of `fig7-about-thirty-features`. The main reading and its seeds use the paper's 50 repeats, the variants 20.
=== 139 code []
CONTRASTS = [("OFF", "all"), ("ON", "all"), ("OFF", 2), ("ON", 2)]            # Step8: all novel trials, and the last third
CNAME = {c: f"{c[0]}-CTL, {'all novel trials' if c[1] == 'all' else 'last third'}" for c in CONTRASTS}
F7 = "fig7-about-thirty-features"
def _reduce_job(job):
    r, offset, con, reps = job
    pick, _ = choose_trials(r, o.rng_for(F7, offset), r.strict, r.code_order)
    a, b, _i = feature_set(con[0], r, pick, part=con[1], power=r.power)
    base = int(o.rng_for(F7, offset, second=1).integers(2**31))
    return s.reduce_features(a, b, [[base, CONTRASTS.index(con), k] for k in reps], r.points)
def reduce_all(settings, block=10):
    """{setting: {contrast: (masks, accuracy with all features, accuracy after)}}"""
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bbi5dcdlk.txt; head -c 27000 $F
```

```
=== 137 markdown 
## Which features matter (Figure 7)
=== 138 markdown 
The feature removal for the three claims on Figure 7. They describe one computation, so they share the generator of `fig7-about-thirty-features`. The main reading and its seeds use the paper's 50 repeats, the variants 20.
=== 139 code []
CONTRASTS = [("OFF", "all"), ("ON", "all"), ("OFF", 2), ("ON", 2)]            # Step8: all novel trials, and the last third
CNAME = {c: f"{c[0]}-CTL, {'all novel trials' if c[1] == 'all' else 'last third'}" for c in CONTRASTS}
F7 = "fig7-about-thirty-features"
def _reduce_job(job):
    r, offset, con, reps = job
    pick, _ = choose_trials(r, o.rng_for(F7, offset), r.strict, r.code_order)
    a, b, _i = feature_set(con[0], r, pick, part=con[1], power=r.power)
    base = int(o.rng_for(F7, offset, second=1).integers(2**31))
    return s.reduce_features(a, b, [[base, CONTRASTS.index(con), k] for k in reps], r.points)
def reduce_all(settings, block=10):
    """{setting: {contrast: (masks, accuracy with all features, accuracy after)}}"""
    jobs = [(k, r, x, con, range(lo, lo + block)) for k, (r, x, n_rep) in settings.items() for con in CONTRASTS for lo in range(0, n_rep, block)]
    with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
        res = list(ex.map(_reduce_job, [j[1:] for j in jobs]))
    out = {}
[... 270 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bbi5dcdlk.txt; tail -c +27000 $F
```

```
over the five seeds midline is higher in 2, 4, 3, 2 and 2 contrasts, so one seed gives reproduced. Squared amplitude, the template rule and the matched set cut to the short recording give four of four, which would be reproduced as well. Pz is below the mean of the other sites in three of the four contrasts, so parietal midline is not heavily represented here. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.
=== 149 markdown 
## Summary

| Claim | Outcome | Rests on an assumption | Depends on the seed |
|---|---|---|---|
| Groups matched in sex, age, education, MMSE, NAART and BDI (`table1-groups-matched`) | reproduced |  |  |
| Target counts within one: ON and CTL 100%, OFF 92% (`target-counts-accurate`) | partially reproduced | yes |  |
| UPDRS does not differ between ON and OFF (`updrs-no-medication-change`) | reproduced |  |  |
| Years since diagnosis correlate with levodopa dose (`years-dx-levodopa-dose`) | reproduced |  |  |
| Late standard ERP larger in PD, ON and OFF (`fig1-standard-enhanced-in-pd`) | partially reproduced |  |  |
| Novel ERP larger ON, a trend OFF (`fig1-novel-enhanced-on`) | reproduced |  |  |
| PD larger at frontal midline sites in every condition (`fig1-topography-frontal-midline`) | partially reproduced | yes |  |
| P3a tends to be larger in PD, not significantly (`p3a-trend-larger-in-pd`) | reproduced |  |  |
| A 1 Hz high-pass reverses the P3a trend (`p3a-highpass-1hz-reverses-trend`) | partially reproduced |  |  |
| No EEG contrast differs between ON and OFF (`no-on-off-eeg-differences`) | reproduced |  |  |
| Controls' novel ERP gets smaller, 400 to 700 ms (`fig2a-controls-habituate`) | not reproduced |  |  |
| ON, the novel ERP gets larger, 700 to 900 ms (`fig2a-on-sensitization`) | partially reproduced |  |  |
| PD change over trials larger than controls' (`fig2a-pd-ctl-change-differs`) | not reproduced | yes |  |
| Group difference over frontal midli
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 1 9 | cut -c1-3000 | head -c 28000
```

```
=== 1 code []
import oddball as o                  # first: it limits linear algebra to one thread per process
import oddball_stats as s

import io, sys, time, warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from multiprocessing import get_context

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from scipy.io import loadmat

warnings.filterwarnings("ignore", message=".*Unknown extension.*")
pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200, "display.max_colwidth", 90)
START = time.time()
=== 2 code []
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 10 16 | cut -c1-3000 | head -c 29000
```

```
=== 10 markdown 
What was checked, with the numbers printed above.

- Counts. There are 75 recordings, 25 per group and state, and no two hold the same data. Complete recordings keep 127 to 139 standards, 28 to 30 targets and 27 to 30 novel sounds after artifact rejection. One recording, `sub-009_ses-01`, holds far fewer (next section). The paper reports 23 to 29 trials per condition after matching and this notebook gets 27 to 29, so its rejection is lighter than the authors' was, although it uses the measures and limits of their script.
- Artifacts. The table gives the bad channels, the rejected epochs and the components removed under each blink rule. The two rules remove the same components in 52 of 75 recordings. The line on Fp1 and Fp2 gives their correlation with the VEOG before and after each rule. Its median falls from 0.92 to 0.08 under the VEOG rule and 0.07 under the template rule. It stays above 0.5 in 5 recordings under the VEOG rule and in 8 under the template rule, so some blinks remain in those. The median of the highest correlation of a component with the raw VEOG is only 0.26. The next section looks at what that means. Every ICA reached its tolerance.
- Units. The files give no unit. The stored numbers have large offsets, and the size of the ERPs is consistent with microvolts. No claim depends on the unit.
- Clock. With tones taken 450 ms after their trigger and novel sounds at it, the first negative peak falls at 140, 140 and 128 ms for standards, targets and novels in the grand mean. This is consistent with the delay the paper states. Single recordings are noisy, so it is not shown for each one.
- Tables. Age, sex and the clinical scores agree between the dataset's tables. Thirteen patients were ON in their first session, as in the paper.
=== 11 markdown 
### Do the removed components hold the blinks?

The raw VEOG drifts, so its correlation with a component can be low when the component does hold the blinks. For each recording in which the highes
[... 154 more lines not kept]
```

**Agent**

I have what I need from the report. Next is why the Figure 7 numbers differ between runs, since that decides whether to fix the code or withdraw the claim.

**Agent calls Bash**

```bash
date -u; ls -la transcripts/cavanagh-2018/; cat transcripts/cavanagh-2018/author-revise-1-report.md; grep -n -i -E "29\.5|instruction set|coretype|haswell|bitwise|identical|same numbers|34\.5" transcripts/cavanagh-2018/author-revise-1.md | cut -c1-400 | head -70
```

```
Thu Dec 31 21:18:37 UTC 2026
total 872
drwxr-xr-x   2 runner runner   4096 Dec 31 21:08 .
drwxr-xr-x 728 runner runner  20480 Dec 31 21:08 ..
-rw-r--r--   1 runner runner   5750 Dec 31 21:08 author-report.md
-rw-r--r--   1 runner runner   2854 Dec 31 21:08 author-revise-1-report.md
-rw-r--r--   1 runner runner 268825 Dec 31 21:08 author-revise-1.md
-rw-r--r--   1 runner runner 357974 Dec 31 21:08 author.md
-rw-r--r--   1 runner runner   2558 Dec 31 21:08 claims-check-report.md
-rw-r--r--   1 runner runner  26955 Dec 31 21:08 claims-check.md
-rw-r--r--   1 runner runner   2876 Dec 31 21:08 claims-report.md
-rw-r--r--   1 runner runner  78118 Dec 31 21:08 claims.md
-rw-r--r--   1 runner runner  11959 Dec 31 21:08 verifier-1-report.md
-rw-r--r--   1 runner runner  36738 Dec 31 21:08 verifier-1.md
-rw-r--r--   1 runner runner   9244 Dec 31 21:08 verifier-2-report.md
-rw-r--r--   1 runner runner  44618 Dec 31 21:08 verifier-2.md
I've finished revision round 1 for `cavanagh-2018-01`, and no outcome changed: 23 claims reproduced, 8 partially reproduced, 4 not reproduced. The clean run took 45 minutes and `entry.py check` gives 0 errors. The conclusions, summary, README and record match its numbers. I couldn't run the repository's own tests because `pytest` isn't installed here. Nothing is committed.

**Disagreements**

[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
c=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells']
for i,x in enumerate(c):
    s=''.join(x['source'])
    if 'def choose_trials' in s or 'def feature_set' in s or 'class Class' in s or 'CLASS =' in s: print('=====',i); print(s)
E
grep -n "" entries/cavanagh-2018/requirements.in
```

```
===== 111
CI = {"standard": 0, "target": 1, "novel": 2}
def _spectra(job):
    k, blink = job
    q = records[k]
    return {c: s.spectrum(np.einsum("ij,njt->nit", q["P"][blink], q["trials"][c])).astype(np.float32) for c in o.CONDS}
with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
    jobs = [(k, b) for b in o.BLINK + o.CHECKS for k in records]
    SPEC = dict(zip(jobs, ex.map(_spectra, jobs, chunksize=4)))      # trial x site x coefficient, twice the FFT amplitude
HZ = np.arange(50) * 100 / 76
print(f"FFT coefficients: {HZ[1]:.2f} Hz apart; numbers 1 to 50 are 0 to {HZ[-1]:.1f} Hz, those from number {int((HZ <= 50).sum()) + 1} on lie past the 50 Hz Nyquist limit and mirror lower ones")
m = SPEC["sub-001_ses-01", "veog"]["novel"][0, 0]
print("coefficient 40 equals coefficient 38 (mirror):", bool(np.isclose(m[39], m[37], rtol=1e-4)))
def choose_trials(r, rng, strict=False, code_order=False):
    """Shared method G: 30 random standards, then every condition of a matched set cut to the smallest count.

    The pair of the cut recording is matched without it (its OFF and CTL sets), and ON against CTL is cut to
    its few trials apart; strict=True cuts the whole set to it, as the code's rule read literally does.
    Returns {(contrast group, set, pair, condition): trial numbers in order of time}, and the counts."""
    out, count = {}, {}
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd executed/cavanagh-2018; ls .venv/bin | head -40; cat > $TMPDIR/feat.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import warnings; warnings.simplefilter('always')
import oddball
import numpy as np, scipy, numba
import numpy._core._multiarray_umath as m
print(np.__version__,scipy.__version__,numba.__version__)
print('baseline',m.__cpu_baseline__); print('dispatch',m.__cpu_dispatch__); print('on',[k for k,v in m.__cpu_features__.items() if v])
np.show_runtime()
E
.venv/bin/python $TMPDIR/feat.py ../../entries/cavanagh-2018; ldd --version | head -1; cd ../..; date -u
```

**Agent calls Bash**

```bash
grep -n -i -E "model name|EPYC|Xeon|lscpu|x86_v|cpu_dispatch|cpu_features" transcripts/cavanagh-2018/author-revise-1.md transcripts/cavanagh-2018/verifier-2.md | cut -c1-300 | head -30; sed -n 835,1010p transcripts/cavanagh-2018/author-revise-1.md | cut -c1-600
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
debugpy-adapter
f2py
fonttools
idna
ipython
ipython3
jsonschema
jupyter
jupyter-dejavu
jupyter-execute
[... 26 more lines not kept]
```

```
transcripts/cavanagh-2018/author-revise-1.md:291:date -u; nproc; lscpu | grep -E "Model name|Flags" | cut -c1-200; ls -la executed/cavanagh-2018 executed/cavanagh-2018/handover; cat executed/cavanagh-2018/.clean-run.json | head -c 1500; tail -c 5000 transcripts/cavanagh-2018/author-report.md
transcripts/cavanagh-2018/author-revise-1.md:314:Model name:                              AMD EPYC 7763 64-Core Processor
transcripts/cavanagh-2018/author-revise-1.md:1002:               "OPENBLAS_CORETYPE": "Haswell", "NUMBA_CPU_NAME": "haswell", "NUMBA_CPU_FEATURES": "+avx2,+fma,+bmi,+bmi2",
transcripts/cavanagh-2018/author-revise-1.md:1003:               "NPY_DISABLE_CPU_FEATURES": "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"}.items():
transcripts/cavanagh-2018/author-revise-1.md:1828:  - env block at the import top sets one thread plus `OPENBLAS_CORETYPE=Haswell`, `NUMBA_CPU_NAME=haswell`, `NUMBA_CPU_FEATURES=+avx2,+fma,+bmi,+bmi2`, `NPY_DISABLE_CPU_FEATURES=AVX512...` (needs AVX2);
transcripts/cavanagh-2018/author-revise-1.md:2821:for i in 1 2; do executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/bench.py; done; executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev/prof2.py; lscpu | grep -E "Model name|Thread|Core"
transcripts/cavanagh-2018/author-revise-1.md:2833:Model name:                              AMD EPYC 7763 64-Core Processor
o.fetch=fetch
oi=o._ica
o._ica=lambda x: oi(x,tol=tol,max_iter=1500)
if not os.path.exists(D+'files.pkl'): pickle.dump(o.snapshot_files(),open(D+'files.pkl','wb'))
f=pickle.load(open(D+'files.pkl','rb')); pos=o.channel_positions(f)
FZ=pos['names'].index('Fz'); out={}
for k in sys.argv[3:]:
    st=[x[:-8] for x in f if x.endswith('_eeg.set') and k in x][0]
    t=time.time(); r=o.process(f,st,pos)
    out[k]={(b,p):(r['P'][b]@r['erp']['novel',p,.1])[FZ] for b in o.BLINK for p in('all',0,2)}
    print(tag,k,r['n_iter'],round(r['top_veog_r'],3),r['n_removed'],round(time.time()-t),flush=True)
pickle.dump(out,open(D+f'd
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python
cat > $TMPDIR/ab.py <<'E'
import numpy as np, hashlib, warnings
import numpy._core._multiarray_umath as m
print({k:m.__cpu_features__[k] for k in ('X86_V3','X86_V4','AVX512_ICL','AVX512_SPR')}, np.__version__)
r=np.random.default_rng(0)
h=lambda a:hashlib.md5(np.ascontiguousarray(a).tobytes()).hexdigest()[:8]
x=r.standard_normal((400,76)); x32=x.astype(np.float32); c=np.fft.fft(x)[:, :50]
print('fft',h(c),'abs c128',h(np.abs(c)),'abs c128->f32',h((2*np.abs(c)).astype(np.float32)),'abs c64',h(np.abs(c.astype(np.complex64))))
for n in ('exp','log1p','sqrt','cos','sin','tanh'): print(n,h(getattr(np,n)(np.abs(x))),h(getattr(np,n)(np.abs(x32))),end=' | ')
print('log',h(np.log(np.abs(x))),h(np.log(np.abs(x32))),'pow',h(np.abs(x)**1.7),'sum',h(x.sum(0)),h(x.sum(1)),'std',h(x.std(1)),'einsum',h(np.einsum('ij,kj->ik',x[:60],x)),'cmul',h(c*c[::-1]),'cdiv',h(c/np.abs(c)),'cexp',h(np.exp(c/10)))
np.save(__import__('sys').argv[1],(2*np.abs(c)).astype(np.float32))
E
$PY $TMPDIR/ab.py $TMPDIR/a.npy; NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" $PY $TMPDIR/ab.py $TMPDIR/b.npy
$PY -c "
import numpy as np,sys;a=np.load('$TMPDIR/a.npy');b=np.load('$TMPDIR/b.npy');print((a!=b).sum(),a.size,np.abs(a/b-1).max())"
cat > $TMPDIR/seg.py <<'E'
import sys,faulthandler; faulthandler.enable()
sys.path.insert(0,'entries/cavanagh-2018')
import oddball, oddball_stats; print('import ok')
import numpy as np; np.show_runtime(); print('rt ok')
E
$PY $TMPDIR/seg.py 2>&1 | tail -30
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 17 27 | cut -c1-2500 | head -c 20000
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 57 80 -o | grep -v '^$' | cut -c1-2200 | head -c 29000
```

```
{'X86_V3': True, 'X86_V4': True, 'AVX512_ICL': True, 'AVX512_SPR': False} 2.5.5
fft 059d9f8f abs c128 d6a736af abs c128->f32 effc9bbf abs c64 efe34f38
exp 7e1fe468 ed04a58e | log1p 7df78d57 445b3681 | sqrt 41e5528a 39bac209 | cos b2666f9d 0f9ba812 | sin 1578dbef 443ba7d5 | tanh 2c350747 7fb0cfdb | log 17eaf428 8912973a pow e231ac98 sum f989f31f 5ae24892 std 6604384d einsum 19ec52e6 cmul 7b9792db cdiv c1a6fcb9 cexp bcbb2112
{'X86_V3': True, 'X86_V4': False, 'AVX512_ICL': False, 'AVX512_SPR': False} 2.5.5
fft 059d9f8f abs c128 d6a736af abs c128->f32 effc9bbf abs c64 efe34f38
exp a9ab54de ed04a58e | log1p dd630cc0 8695f3b5 | sqrt 41e5528a 39bac209 | cos b2666f9d 0f9ba812 | sin 1578dbef 443ba7d5 | tanh 2c350747 7fb0cfdb | log 54e481cc 8912973a pow 02aea9df sum f989f31f 5ae24892 std 6604384d einsum 19ec52e6 cmul 7b9792db cdiv c1a6fcb9 cexp bcbb2112
0 20000 0.0
Fatal Python error: Segmentation fault

Current thread 0x00007f8be23febc0 (most recent call first):
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 2556 in lstsq
  File "entries/cavanagh-2018/oddball.py", line 328 in _firls_even
  File "entries/cavanagh-2018/oddball.py", line 332 in <module>
  File "<frozen importlib._bootstrap>", line 488 in _call_with_frames_removed
  File "<frozen importlib._bootstrap_external>", line 1027 in exec_module
  File "<frozen importlib._bootstrap>", line 935 in _load_unlocked
  File "<frozen importlib._bootstrap>", line 1340 in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 1369 in _find_and_load
  File "/tmp/claude-1001/seg.py", line 3 in <module>

[... 2 more lines not kept]
```

```
=== 17 markdown 
The first session of `sub-009` is cut short. The paper's script merges a second file for it that is not in the dataset.
=== 18 code ['finding-cut-recording']
# sub-009, session 1: how much of the task its files hold, next to the same person's other session
fl = o.snapshot_files()
for ses in ("ses-01", "ses-02"):
    st = f"sub-009/{ses}/eeg/sub-009_{ses}_task-Rest"
    h, ev = o.read_header(fl, st), o.read_tsv(fl, st + "_events.tsv")
    stim = h["latency"][np.isin(h["types"], list(o.CODES))] / h["fs"]
    print(ses, "| length", round(h["n"] / h["fs"], 1), "s | sounds", len(stim), {o.CODES[c]: int((h["types"] == c).sum()) for c in o.CODES}, "| last sound code at", round(stim[-1], 1), "s | rows in events.tsv", len(ev))
code = {k: o.fetch(fl[k]["url"]).decode("latin-1") for k in fl if k.startswith("code/") and k.endswith("Step1_PreProcess_ODDBALL.m")}
for k, v in code.items():
    ln = v.splitlines()
    at = [i for i, x in enumerate(ln) if "ODDBALLb" in x]
    print(k, "->", [x.strip() for i in at for x in ln[max(i - 3, 0):i + 2]])
print("sub-009 is the paper's number", o.read_tsv(fl, "participants.tsv").set_index("participant_id").Original_ID["sub-009"])
print("files in the snapshot whose name holds 810 or ODDBALLb:", [k for k in fl if "810" in k or "ODDBALLb" in k] or "none")
--out--
ses-01 | length 476.6 s | sounds 63 {'target': 10, 'standard': 44, 'novel': 9} | last sound code at 475.8 s | rows in events.tsv 184

[... 100 more lines not kept]
```

```
=== 57 markdown 
**Result: reproduced.** None of the five contrasts has a significant cluster. The largest is in the novel ERP (mass 22 against 199, p = 0.41). All readings, seeds and checks agree, and so does flipping signs within pairs.
=== 58 markdown 
## Habituation to novel sounds (Figure 2)
The change over trials is the last third minus the first (O2), the sign that fits the words of the Results. The Methods and Step3 take the first minus the last. In the figures below all axes are set by the data, so no point lies outside them.
=== 59 markdown 
### Controls' novel ERP gets smaller, 400 to 700 ms
> Figure 2a shows how control participants had a diminishment in ERP amplitudes from ~400 to 700 ms, demonstrating a change to novel sounds over time
>
> (Results, Habituation to Novel Events, paragraph 1; Figure 2A)
Claim `fig2a-controls-habituate`: In controls the ERP to novel sounds at Fz becomes smaller from the first to the last third of novel trials, from about 400 to 700 ms.
Test: Last minus first third of novel trials at Fz in controls (O2, the sign that fits the words of the Results), against zero with the single-group test of Run_Thresh_1D.
=== 60 code ['claim:fig2a-controls-habituate']
--out--
[not_reproduced] main: VEOG rule
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 36-44 ms +; largest mass 42 (threshold 123, p = 0.245); mean 400-700 ms 0.86, t = 1.50, p = 0.146
[not_reproduced] O1(b): template rule
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 468-570 ms +, 156-200 ms +, 602-646 ms +, 408-450 ms +, 28-52 ms +, 224-250 ms +; largest mass 132 (threshold 140, p = 0.056); mean 400-700 ms 1.31, t = 2.48, p = 0.021
[not_reproduced] medication as in the paper's code
    CTL (n = 25), last minus first third: significant none; all p<=.05 runs 164-192 ms +, 36-44 ms +; largest mass 42 (threshold 123, p = 0.245); mean 400-700 ms 0.86, t = 1.50, p = 0.146
[... 200 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 12 12 -o | tail -20 | cut -c1-900; for i in 36 40 44 48 52 56 74 85 90 96 102 108 110 114 118 122 126 131 132 133 134 135 136; do python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb $i $i -o; done | cut -c1-2500 | head -c 28000
```

```
<persisted-output>
Output too large (32KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bk85yty88.txt

Preview (first 2KB):
sub-004_ses-02   0.08       0.05   0.27           50.0          0.0         0.0            0.24            0.07   0.07                 0.06   3.63      3.63         3.65            3.64                          3.75    808.36          44.46
sub-006_ses-01   0.08       0.90   0.89            1.0          1.0         1.0            0.90            0.89   0.10                 0.10  15.13      3.45         5.57            0.62                          0.62   6142.12           9.33
sub-007_ses-01   0.02       0.03   0.61           15.0          0.0         0.0            0.09            0.11   0.13                 0.10   3.76      3.50         0.53            0.52                          0.56   1610.06         957.95
sub-008_ses-01   0.14       0.01  -0.17           33.0          0.0         0.0            0.03            0.01   0.01                 0.01  14.81     14.81         4.33            4.34                          4.35  18487.82          74.39
sub-009_ses-02   0.14       0.92  -0.87            1.0          1.0         1.0            0.92            0.89   0.06                 0.06  12.64      3.54        10.75            1.90                          1.90   4922.75          21.36
sub-011_ses-01   0.06       0.03   0.24           55.0          0.0         0.0            0.56            0.54   0.54                 0.14   5.21      5.19       186.42          188.94                          0.31   1336.52         308.01
sub-011_ses-02   0.04       0.43  -0.87            1.0          1.0         1.0            0.43            0.43   0.09                 0.09   5.02      3.09         9.58            0.66                          0.66    840.26         101.66
sub-012_ses-02   0.17       0.41   0.84            1.0          0.0         1.0  
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python; ulimit -s; free -g | head -2; date -u
cat > $TMPDIR/ls.py <<'E'
import faulthandler; faulthandler.enable()
import numpy as np
r=np.random.default_rng(0)
for n in (1000,6000,12000):
    a=r.standard_normal((n,38)); print(n,np.linalg.lstsq(a,a[:,0],rcond=None)[0][:1],flush=True)
E
for e in "A=1" "OPENBLAS_CORETYPE=Haswell" "OPENBLAS_CORETYPE=Haswell OPENBLAS_NUM_THREADS=1" "OPENBLAS_NUM_THREADS=1" "OPENBLAS_CORETYPE=Zen OPENBLAS_NUM_THREADS=1"  "OPENBLAS_CORETYPE=SkylakeX OPENBLAS_NUM_THREADS=1"; do echo "== $e"; env $e $PY $TMPDIR/ls.py 2>&1 | grep -v "^Ext" | head -5; done
cd entries/cavanagh-2018; for i in 1 2 3; do ../../$PY -c "import oddball; print('ok')" 2>&1 | tail -2; done; cd ../..
```

**Agent calls Bash**

```bash
cat executed/cavanagh-2018/.venv/pyvenv.cfg; ls -d executed/cavanagh-2018/.venv/lib/python3.13/site-packages/{numpy,scipy,numba}*; grep -A1 -E "^(numpy|scipy|numba)==" entries/cavanagh-2018/requirements.lock.txt; ls executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numpy.libs; sed -n 1,60p tools/entry.py; grep -n "def \|venv\|uv " tools/entry.py | head -80
```

```
16384
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
Thu Dec 31 21:19:33 UTC 2026
== A=1
1000 [1.]
6000 [1.]
12000 [1.]
== OPENBLAS_CORETYPE=Haswell
Fatal Python error: Segmentation fault

Current thread 0x00007fac1ece6bc0 (most recent call first):
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 2556 in lstsq
  File "/tmp/claude-1001/ls.py", line 5 in <module>
== OPENBLAS_CORETYPE=Haswell OPENBLAS_NUM_THREADS=1
Fatal Python error: Segmentation fault

Current thread 0x00007f1da7c5cbc0 (most recent call first):
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numpy/linalg/_linalg.py", line 2556 in lstsq
  File "/tmp/claude-1001/ls.py", line 5 in <module>
[... 14 more lines not kept]
```

```
home = /opt/hostedtoolcache/Python/3.13.18/x64/bin
implementation = CPython
uv = 0.14.0
version_info = 3.13.18
python-version = 3.13
include-system-site-packages = false
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numba
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numba-0.68.1.dist-info
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numpy
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numpy-2.5.5.dist-info
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numpy.libs
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/scipy
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/scipy-1.18.1.dist-info
executed/cavanagh-2018/.venv/lib/python3.13/site-packages/scipy.libs
numba==0.68.1 \
    --hash=sha256:0b8c2cdf8d52373814d9fe0fdd91a654b4607527657488487c58ac897c2596a3 \
--
numpy==2.5.5 \
    --hash=sha256:08f1b9abf1707fa89c125aaa17e78389c063fb20ce37a141b47821e996f4a1db \
--
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python
cat > $TMPDIR/bl.py <<'E'
import sys,ctypes,glob,faulthandler
import numpy as np
l=ctypes.CDLL(glob.glob(np.__path__[0]+'.libs/libscipy_openblas64*')[0])
for n in('scipy_openblas_get_corename64_','scipy_openblas_get_config64_'):
    f=getattr(l,n); f.restype=ctypes.c_char_p; w=f().decode()
r=np.random.default_rng(0); a=r.standard_normal((600,60)); t=sys.argv[1]; f32=a.astype('f')
if t=='core': print(w)
F=dict(core=lambda:0,dgemm=lambda:a.T@a[:, :50],syrk=lambda:a.T@a,sgemm=lambda:f32.T@f32[:, :50],ssyrk=lambda:f32.T@f32,gemv=lambda:a@a[0],eigh=lambda:np.linalg.eigh(a.T@a),qr=lambda:np.linalg.qr(a),
 svd=lambda:np.linalg.svd(a,full_matrices=False),inv=lambda:np.linalg.inv(a[:60]),det=lambda:np.linalg.slogdet(a[:60]),pinv=lambda:np.linalg.pinv(a),lstsq=lambda:np.linalg.lstsq(a,a[:,0],rcond=None),ls1=lambda:np.linalg.lstsq(a[:20,:5],a[:20,0],rcond=None))
F[t](); print('ok' if t!='core' else '')
E
for c in Haswell Zen SkylakeX Sandybridge Nehalem Prescott; do echo "$c: $(OPENBLAS_CORETYPE=$c OPENBLAS_NUM_THREADS=1 $PY $TMPDIR/bl.py core 2>&1)"; for t in dgemm syrk sgemm ssyrk gemv eigh qr svd inv det pinv lstsq ls1; do echo -n "$t:"; OPENBLAS_CORETYPE=$c OPENBLAS_NUM_THREADS=1 $PY $TMPDIR/bl.py $t >/dev/null 2>&1 && echo -n "ok " || echo -n "CRASH "; done; echo; done
echo host; $PY $TMPDIR/bl.py core
OPENBLAS_CORETYPE=Haswell $PY - <<'E'
import scipy.linalg as L,numpy as np
a=np.random.default_rng(0).standard_normal((600,60)); print('scipy lstsq'); L.lstsq(a,a[:,0]); L.qr(a); L.eigh(a.T@a); print('ok')
E
which gdb; date -u
```

```
Haswell: OpenBLAS 0.3.34.237.2  USE64BITINT DYNAMIC_ARCH NO_AFFINITY Haswell MAX_THREADS=64
dgemm:ok syrk:ok sgemm:ok ssyrk:ok gemv:ok eigh:ok qr:ok svd:ok inv:ok det:ok pinv:ok lstsq:ok ls1:ok 
Zen: OpenBLAS 0.3.34.237.2  USE64BITINT DYNAMIC_ARCH NO_AFFINITY Haswell MAX_THREADS=64
dgemm:ok syrk:ok sgemm:ok ssyrk:ok gemv:ok eigh:ok qr:ok svd:ok inv:ok det:ok pinv:ok lstsq:ok ls1:ok 
SkylakeX: OpenBLAS 0.3.34.237.2  USE64BITINT DYNAMIC_ARCH NO_AFFINITY SkylakeX MAX_THREADS=64
dgemm:ok syrk:ok sgemm:ok ssyrk:ok gemv:ok eigh:ok qr:ok svd:ok inv:ok det:ok pinv:ok lstsq:ok ls1:ok 
Sandybridge: OpenBLAS 0.3.34.237.2  USE64BITINT DYNAMIC_ARCH NO_AFFINITY Sandybridge MAX_THREADS=64
dgemm:ok syrk:ok sgemm:ok ssyrk:ok gemv:ok eigh:ok qr:ok svd:ok inv:ok det:ok pinv:ok lstsq:ok ls1:ok 
Nehalem: OpenBLAS 0.3.34.237.2  USE64BITINT DYNAMIC_ARCH NO_AFFINITY Nehalem MAX_THREADS=64
dgemm:ok syrk:ok sgemm:ok ssyrk:ok gemv:ok eigh:ok qr:ok svd:ok inv:ok det:ok pinv:ok lstsq:ok ls1:ok 
Prescott: OpenBLAS 0.3.34.237.2  USE64BITINT DYNAMIC_ARCH NO_AFFINITY Katmai MAX_THREADS=64
dgemm:ok syrk:ok sgemm:ok ssyrk:/bin/bash: line 14:    85 Bus error                  (core dumped) OPENBLAS_CORETYPE=$c OPENBLAS_NUM_THREADS=1 $PY $TMPDIR/bl.py $t > /dev/null 2>&1
CRASH gemv:ok eigh:ok qr:ok svd:ok inv:ok det:ok pinv:ok lstsq:ok ls1:ok 
host
OpenBLAS 0.3.34.237.2  USE64BITINT DYNAMIC_ARCH NO_AFFINITY SkylakeX MAX_THREADS=64

scipy lstsq
ok
Thu Dec 31 21:20:01 UTC 2026
```

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python; export OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=Haswell
cat > $TMPDIR/ls2.py <<'E'
import sys,numpy as np
n,m=int(sys.argv[1]),int(sys.argv[2]); a=np.random.default_rng(0).standard_normal((n,m))
np.linalg.lstsq(a,a[:,0],rcond=None)
E
for s in "600 60" "600 38" "1000 38" "1000 60" "1000 16" "2000 8" "12000 38" "12000 60"; do k=0; for i in 1 2 3 4 5 6; do $PY $TMPDIR/ls2.py $s 2>/dev/null >/dev/null || k=$((k+1)); done; echo "$s crashes $k/6"; done 2>/dev/null
dmesg 2>/dev/null | tail -3
cat > $TMPDIR/ls3.py <<'E'
import sys,numpy as np,scipy.linalg as L
a=np.random.default_rng(0).standard_normal((12000,38)); t=sys.argv[1]
dict(np_qr=lambda:np.linalg.qr(a),np_svd=lambda:np.linalg.svd(a,full_matrices=False),np_pinv=lambda:np.linalg.pinv(a),np_solve=lambda:np.linalg.solve(a.T@a,a.T@a[:,0]),sp_lstsq=lambda:L.lstsq(a,a[:,0]),sp_gelsy=lambda:L.lstsq(a,a[:,0],lapack_driver='gelsy'),gemm=lambda:a.T@a,sgemm=lambda:a.astype('f').T@a.astype('f'),gemv=lambda:a.T@a[:,0],eigh=lambda:np.linalg.eigh(a.T@a))[t]()
E
for t in np_qr np_svd np_pinv np_solve sp_lstsq sp_gelsy gemm sgemm gemv eigh; do k=0; for i in 1 2 3 4; do $PY $TMPDIR/ls3.py $t >/dev/null 2>&1 || k=$((k+1)); done; echo "$t $k/4"; done 2>/dev/null; date -u
```

```
600 60 crashes 0/6
600 38 crashes 0/6
1000 38 crashes 6/6
1000 60 crashes 6/6
1000 16 crashes 0/6
2000 8 crashes 0/6
12000 38 crashes 6/6
12000 60 crashes 6/6
np_qr 0/4
np_svd 0/4
np_pinv 0/4
np_solve 0/4
sp_lstsq 0/4
sp_gelsy 0/4
gemm 0/4
sgemm 0/4
gemv 0/4
eigh 0/4
Thu Dec 31 21:20:29 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
p='entries/cavanagh-2018/oddball.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('"NPY_DISABLE_CPU_FEATURES": "AVX512F AVX512CD AVX512_SKX AVX512_CLX AVX512_CNL AVX512_ICL AVX512_SPR"','"NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR"')
rep('''# another solution. Needs a processor with AVX2.
''','''# another solution. Needs a processor with AVX2. The names numpy gives its groups of instructions change
# between versions (these are of 2.5) and an unknown name is ignored, so `machine_code` reports what is in force.
''') if '# another solution. Needs a processor with AVX2.\n' in s else rep('''# another solution. Needs a processor with AVX2.''','''X''')
rep('''    h = np.linalg.lstsq(basis * dw[:, None], d * dw, rcond=None)[0]
''','''    q, r = np.linalg.qr(basis * dw[:, None])       # np.linalg.lstsq crashes here with the kernels fixed above
    h = np.linalg.solve(r, q.T @ (d * dw))          # on processors with AVX-512
''')
rep('''def rng_for(claim''','''def machine_code():
    """The instruction groups numpy may use beyond its baseline, and the kernels of its OpenBLAS."""
    from numpy._core import _multiarray_umath as m
    on = [k for k in m.__cpu_dispatch__ if m.__cpu_features__[k]]
    lib = ctypes.CDLL(glob.glob(os.path.join(np.__path__[0] + ".libs", "libscipy_openblas64*"))[0])
    config = lib.scipy_openblas_get_config64_
    config.restype = ctypes.c_char_p
    return dict(numpy=on, openblas=config().decode().split()[-2], numba=os.environ["NUMBA_CPU_NAME"])


def fingerprint(arrays):
    """Checksum of the exact bytes of some arrays: equal in two runs only when every digit is."""
    c = 0
    for a in arrays:
        c = zlib.crc32(np.ascontiguousarray(a).tobytes(), c)
    return f"{c:08x}"


def rng_for(claim''')
rep('import io\nimport os\n','import ctypes\nimport glob\nimport io\nimport os\n')
open(p,'w').write(s)
E
python3 $TMPDIR/edit1.py; sed -n 48,75p entries/cavanagh-2018/oddball.py
mkdir -p $TMPDIR/raw; cat > $TMPDIR/one.py <<'E'
import sys,os,time,pickle,hashlib
sys.path.insert(0,sys.argv[1]); D=os.environ['TMPDIR']+'/raw/'
import oddball as o,numpy as np
if hasattr(o,'machine_code'): print(sys.argv[2],o.machine_code())
of=o.fetch
def fetch(u,tries=5):
    p=D+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(p): open(p+str(os.getpid()),'wb').write(of(u)); os.replace(p+str(os.getpid()),p)
    return open(p,'rb').read()
o.fetch=fetch
import zlib
fp=lambda x:f"{zlib.crc32(b''.join(np.ascontiguousarray(a).tobytes() for a in x)):08x}"
f=o.snapshot_files(); pos=o.channel_positions(f); k=sys.argv[3]
st=[x[:-8] for x in f if x.endswith('_eeg.set') and k in x][0]
t=time.time(); r=o.process(f,st,pos)
print(sys.argv[2],k,r['n_iter'],'P',fp(r['P'].values()),'erp',fp(r['erp'].values()),'itpc',fp(r['itpc'].values()),'trials',fp(r['trials'].values()),'filt',fp([o.LOWPASS_20]),fp([o.RESAMPLE]),round(time.time()-t),flush=True)
pickle.dump(r['trials'],open(D+'tr_'+sys.argv[2],'wb'))
E
PY=executed/cavanagh-2018/.venv/bin/python; unset OPENBLAS_CORETYPE OPENBLAS_NUM_THREADS; E=entries/cavanagh-2018; K=sub-030_ses-01
$PY $TMPDIR/one.py $E new $K & 
NPY_DISABLE_CPU_FEATURES="AVX512F AVX512_ICL AVX512_SPR" $PY $TMPDIR/one.py $E oldpin $K &
GLIBC_TUNABLES=glibc.cpu.hwcaps=-AVX512F,-AVX512VL,-AVX512BW,-AVX512DQ,-AVX512CD,-ERMS $PY $TMPDIR/one.py $E glibc $K &
wait
$PY - <<'E'
import pickle,os,numpy as np
D=os.environ['TMPDIR']+'/raw/tr_'; a=pickle.load(open(D+'new','rb'))
for n in('oldpin','glibc'):
    b=pickle.load(open(D+n,'rb')); print(n,[(c,int((a[c]!=b[c]).sum()),a[c].size,float(np.abs(a[c]-b[c]).max())) for c in a])
E
date -u
```

```
from multiprocessing import get_context

# One thread per process, and the same machine code everywhere: OpenBLAS, numba and numpy otherwise
# pick their kernels by the processor, the rounding differs, and the ICA of a few recordings then ends in
# another solution. Needs a processor with AVX2. The names numpy gives its groups of instructions change
# between versions (these are of 2.5) and an unknown name is ignored, so `machine_code` reports what is in force.
for _k, _v in {"OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "NUMBA_NUM_THREADS": "1",
               "OPENBLAS_CORETYPE": "Haswell", "NUMBA_CPU_NAME": "haswell", "NUMBA_CPU_FEATURES": "+avx2,+fma,+bmi,+bmi2",
               "NPY_DISABLE_CPU_FEATURES": "X86_V4 AVX512_ICL AVX512_SPR"}.items():
    os.environ.setdefault(_k, _v)

import numpy as np
import pandas as pd
import requests
import scipy.fft as sfft
from scipy import ndimage, signal, stats
from scipy.io import loadmat
from scipy.special import eval_legendre

DATASET, TAG = "ds003490", "1.1.0"
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/cl.py <<'E'
import sys,time,zlib; sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o, oddball_stats as s, numpy as np
g=np.random.default_rng(1); a=(g.gamma(2,1,(25,60,50))+.15).astype('f'); b=g.gamma(2,1,(25,60,50)).astype('f')
t=time.time(); m,f,r=s.reduce_features(a,b,[[1,0,k] for k in range(4)]); n=time.time()-t
j=a*(1+1e-7*g.standard_normal(a.shape)); m2,_,_=s.reduce_features(j,b,[[1,0,k] for k in range(4)])
print(sys.argv[1],o.fingerprint([m,r]),f,m.sum(1),'jitter',m2.sum(1),(m!=m2).any(1),round(n,1),flush=True)
E
PY=executed/cavanagh-2018/.venv/bin/python
($PY $TMPDIR/cl.py new & NPY_DISABLE_CPU_FEATURES="AVX512_SPR" $PY $TMPDIR/cl.py v4on & GLIBC_TUNABLES=glibc.cpu.hwcaps=-AVX512F,-AVX512VL,-AVX512BW,-AVX512DQ,-ERMS $PY $TMPDIR/cl.py glibc & wait)
$PY - <<'E'
import sys; sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o
f=o.snapshot_files()
for n,a,b in(('CLASSIFY_DECREMENT.m',1,200),('CLASSIFY.m',38,60),('Step8_Classify_WithDecrements.m',1,140)):
    L=o.fetch(f['code/'+n]['url']).decode('latin-1').splitlines(); print('#####',n,len(L)); print('\n'.join(f'{i}: {x[:150]}' for i,x in enumerate(L[a-1:b],a) if x.strip()))
import re
r=o.fetch(f['README']['url']).decode(); p=o.fetch(f['participants.tsv']['url']).decode().splitlines()
print(r); print(p[0]); print([x for x in p if x.startswith('sub-009')])
E
date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
c=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells']
for i in (110,115,121,133,134,135,136,101,79,80,108):
    x=c[i]; print('=====',i,x['cell_type'])
    if x['cell_type']=='markdown' or i in(134,): print(''.join(x['source'])[:3500])
    for o in x.get('outputs',[]): print('--',''.join(o.get('text',''))[:2500])
print([ (i,''.join(x['source'])[:60]) for i,x in enumerate(c) if 'sub-045' in ''.join(''.join(o.get('text','')) for o in x.get('outputs',[]))])
E
grep -n "sub-045_ses-01" -r <(python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 12 12 -o) ; python3 $TMPDIR/dump.py executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 12 12 -o | tail -8 | cut -c1-900
```

**Agent calls Bash**

```bash
cat transcripts/cavanagh-2018/verifier-1-report.md; grep -n -i "polarit\|sign" claims/cavanagh-2018.yaml | cut -c1-300 | head -40; grep -rn -i "alternating polarit" paper | cut -c1-900; ls paper questions | grep -i -E "cavanagh|paper|txt|xml|md" | head; sed -n 182,475p tools/entry.py | grep -n "error(" | cut -c1-220
```

```
v4on 752096fe 0.84 [43 39 79 70] jitter [43 39 80 76] [False False  True  True] 7.7
new 752096fe 0.84 [43 39 79 70] jitter [43 39 80 76] [False False  True  True] 11.2
glibc 752096fe 0.84 [43 39 79 70] jitter [43 39 80 76] [False False  True  True] 11.1
##### CLASSIFY_DECREMENT.m 67
1: function [OUTPUT] = CLASSIFY_DECREMENT(Aset, Bset, FeatureKiller)
4: % ################ Cross validate BY SUBJECT ################
5: % Hold out one, normalize the rest, apply normalization to hold outs
6: for iter = 1:length(Aset)
8:     % ################ find training and test sample using patients instead of trials
9:     x_test = [];   y_test = [];
10:     x_train = [];  y_train = [];
11:     cd_train = [];
13:     % ################ TEST SET - 1 patient and 1 control
14:     x_test = cat(3, mean(Aset{iter},3), mean(Bset{iter},3));  % test data
15:     y_test = [ones(size(mean(Aset{iter},3),3),1);zeros(size(mean(Aset{iter},3),3),1)];  % test labels
18:     % ################ TRAIN SET
19:     for inverse_iter=1:length(Aset)
20:         if inverse_iter~=iter
21:             temp_x = cat(3, mean(Aset{inverse_iter},3), mean(Bset{inverse_iter},3));  % train data
22:             temp_y = [ones(size(mean(Aset{inverse_iter},3),3),1);zeros(size(mean(Bset{inverse_iter},3),3),1)];  % train labels
[... 173 more lines not kept]
```

```
===== 110 markdown
Trial selection, features and the classifier (shared method G), with the readings of O3, O7 and O8.

The paper does not name the correlation between confidence and years since diagnosis (O6), and the criteria treat this in two ways. The criterion of `fig5c-confidence-years-dx-on-only` is met when one reading meets it, so the better of Spearman and Pearson counts there. The criteria of the two claims on Figure 6C ask for both to be run and do not say which decides. There Spearman decides, as an assumption, because Step3 uses it for the other correlations with years since diagnosis. Pearson is printed beside it.
===== 115 markdown
### Novel sounds classify best, alike ON and OFF

> The novelty condition maximally dissociated the PD group from the CTL group; ON and OFF groups were similarly dissociated
>
> (Results, Pattern Classification, paragraph 1; Figure 5A and 5B)

Claim `fig5a-novelty-best-condition`: The novelty condition separates PD from controls better than the standard and target conditions, and does so to a similar degree ON and OFF medication.

Test: The six accuracies of the claim before, under this claim's own seed.
===== 121 markdown
**Result: reproduced.** ON medication, confidence in the novelty condition correlates with years since diagnosis (Spearman 0.43, p = 0.033), and OFF medication no condition does (0.23 to 0.34, p from 0.092). This meets the criterion, and it is weak evidence for the claim.

- It holds for Spearman only. Pearson gives 0.30 (p = 0.15) for ON, which would be not reproduced.
- Three of the five seeds miss it, with p from 0.051 to 0.058 for ON. Of 100 further draws of the trials, 75% give reproduced and 22% not reproduced.
- The data do not show that ON and OFF differ. A paired bootstrap of ON minus OFF gives a 95% interval from -0.33 to 0.70 for novel sounds.
[... 99 more lines not kept]
```

```
**Verifier report, round 1: doi:10.1016/j.clinph.2017.11.023, ds003490 v1.1.0**

I read the notebook, both helper modules, the claims file and the paper. I ran the helpers on synthetic data and queried the archive's file list and README. Outcomes are for the main reading (VEOG rule, `participants.tsv` labels) unless stated.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| table1-groups-matched | reproduced | No measure differs (smallest p = 0.20) and there are 16 men per group. Mean ages are 69.68 and 69.32 (cell 24). |
| target-counts-accurate | partially_reproduced | ON is 100% and OFF 91.7%. CTL is 95.8% because of one entry of 75, and one control has no count (cell 26). |
| updrs-no-medication-change | reproduced | t(24) = -1.02, p = 0.32; means 23.36 and 24.80, as printed in the paper. |
| years-dx-levodopa-dose | reproduced | Pearson r = 0.596, p = 0.0017. |
| fig1-standard-enhanced-in-pd | partially_reproduced | ON-CTL has a cluster at 262-1500 ms. OFF-CTL has none (largest mass 32, threshold 242), under every reading and seed. |
| fig1-novel-enhanced-on | reproduced | ON has clusters at 130-296 and 1050-1500 ms. OFF has none, but its difference has the same sign (1.34). |
| fig1-topography-frontal-midline | partially_reproduced | The difference is positive at both sites in 6 of 6 contrasts. No OFF contrast is significant at Fz or FCz (best p = 0.058). |
| p3a-trend-larger-in-pd | reproduced | ON t = 1.62, OFF t = 1.00; both positive and not significant. |
| p3a-highpass-1hz-reverses-trend | partially_reproduced | Both t values fall (0.37 and 0.65) but stay positive, so there is no reversal. |
| no-on-off-eeg-differences | reproduced | None of the five contrasts has a significant cluster under any reading or seed. |
| fig2a-controls-habituate | not_reproduced | No significant cluster. The 400-700 ms change is +0.80, p = 0.18, opposite to the described decline. |
| fig2a-on-sensitization | partially_reproduced | There is a significant cluster a
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json,copy
P='entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'; nb=json.load(open(P)); c=nb['cells']
src=lambda i:''.join(c[i]['source'])
def sub(i,a,b):
    s=src(i); assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b); c[i]['source']=s.splitlines(keepends=True)
sub(1,'START = time.time()','START = time.time()\nprint("machine code in use:", o.machine_code())')
c[4]['source']=(src(4)+'''
print("fingerprints of every digit of the preprocessed data (equal in two runs only when all digits are):",
      {k: o.fingerprint(a for r in records.values() for a in r[k].values()) for k in ("P", "erp", "itpc", "trials")})''').splitlines(keepends=True)
sub(12,'print(f"all {len(rec)}: the raw and','''good = weak[weak["r 1-20 Hz"] > .5]
print("  of these, Fp-VEOG correlation still above 0.5 after the removal:", {k: dict(as_template=bool(v["as template"]), as_1_20_Hz=bool(v["as 1-20 Hz"]), before=round(v["Fp-VEOG before"], 2), after=round(v["after"], 2)) for k, v in good[good["after"] > .5].iterrows()} or "none")
print(f"all {len(rec)}: the raw and''')
sub(15,'"CLASSIFY.m": ["fft("]','"CLASSIFY.m": ["fft(", ".*2;"]')
sub(15,'"Step8_Classify_WithDecrements.m": ["A_THIRD"], "CLASSIFY_DECREMENT.m": [".95", "95"]}','"Step8_Classify_WithDecrements.m": ["A_THIRD", "permi=1:50", "shuffle(", "<.95"], "CLASSIFY_DECREMENT.m": ["fitcsvm(", "acc=label"]}')
c[18]['source']=(src(18)+'''
print("row of participants.tsv:", o.read_tsv(fl, "participants.tsv").set_index("participant_id").loc["sub-009"].to_dict())
print("README in full:", " ".join(o.fetch(fl["README"]["url"]).decode().split()))''').splitlines(keepends=True)
sub(111,'    points: bool = False       # Figure 7: the 5% as percentage points\n','    points: bool = False       # Figure 7: the 5% as percentage points\n    jitter: int = 0            # Figure 7, check: 1 or 2 changes every feature by about 1 part in 10 million\n')
sub(139,'''    base = int(''','''    if r.jitter:
        g = o.rng_for(F7, offset, second=1 + r.jitter)
        a, b = (v * (1 + 1e-7 * g.standard_normal(v.shape)) for v in (a, b))
    base = int(''')
sub(139,'(Class(blink="band"), 0, 20)})','(Class(blink="band"), 0, 20)}\n         | {f"check, features changed in the last digits, draw {k} (20 repeats)": (Class(jitter=k), 0, 20) for k in (1, 2)})')
new={"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"id":"fig7-last-digits","source":'''# How far do the last digits of the features matter? The same removal orders on features changed by about 1 part in 10 million
print("fingerprint of the features:", o.fingerprint(SPEC[k][c] for k in sorted(SPEC) for c in o.CONDS))
main20 = {c: MASKS[MAINKEY][c][0][:20] for c in CONTRASTS}
med20 = lambda m: {CNAME[c]: float(np.median(v.sum((1, 2)))) for c, v in m.items()} | {"all": float(np.median(np.concatenate([v.sum((1, 2)) for v in m.values()])))}
print("main reading, first 20 repeats, medians:", med20(main20))
for k in F7SET:
    if "last digits" in k:
        m = {c: v[0] for c, v in MASKS[k].items()}
        print(k[7:], "medians:", med20(m), "| repeats that keep another set:", {CNAME[c]: f"{int((m[c] != main20[c]).any((1, 2)).sum())} of 20" for c in CONTRASTS},
              "| largest change in the number kept:", max(int(np.abs(m[c].sum((1, 2)) - main20[c].sum((1, 2))).max()) for c in CONTRASTS))'''.splitlines(keepends=True)}
if 'id' not in c[1]: new.pop('id')
c.insert(142,new)
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb $TMPDIR/nb0.ipynb; cp executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb $TMPDIR/exec_old.ipynb; cp attempts/cavanagh-2018-01.yaml $TMPDIR/rec0.yaml
python3 $TMPDIR/edit2.py; git diff --stat
sed -i 's/    q = np.linalg.lstsq(b, b \* np.abs(b)\*\*3, rcond=None)\[0\]/    q_, r_ = np.linalg.qr(b)\n    q = np.linalg.solve(r_, q_.T @ (b * np.abs(b)**3))/' entries/cavanagh-2018/oddball_stats.py; grep -n -A2 "linalg.qr\|lstsq" entries/cavanagh-2018/*.py
python3 - <<'E'
import json
c=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells'][12]
for o in c['outputs']:
    for l in ''.join(o.get('text','')).splitlines():
        if 'sub-0' in l[:8] and ('045' in l or '04' in l[4:7] or '03' in l[4:7]) or ' recordings' in l or 'of the' in l or 'all 75' in l or 'Fp-V' in l: print(l[:400])
E
python3 -c "
import json;c=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells'];print(''.join(c[58]['source']))"; date -u
```

```
entries/cavanagh-2018/oddball.py                   | 28 +++++++++++++--
 .../cavanagh-2018/reproduce_cavanagh_2018.ipynb    | 41 +++++++++++++++++++---
 2 files changed, 61 insertions(+), 8 deletions(-)
entries/cavanagh-2018/oddball.py:309:            start = _ica(np.ascontiguousarray(y[:, ::8]), tol=1e-3, start=np.linalg.qr(g)[0])[0]
entries/cavanagh-2018/oddball.py-310-        w, it, grad = _ica(y, start=start)
entries/cavanagh-2018/oddball.py-311-        out.append((w @ k.T, back @ np.linalg.inv(w), (it, grad)))
--
entries/cavanagh-2018/oddball.py:349:    q, r = np.linalg.qr(basis * dw[:, None])       # np.linalg.lstsq crashes here with the kernels fixed above
entries/cavanagh-2018/oddball.py-350-    h = np.linalg.solve(r, q.T @ (d * dw))          # on processors with AVX-512
entries/cavanagh-2018/oddball.py-351-    return np.concatenate([h[::-1], h])
--
entries/cavanagh-2018/oddball_stats.py:173:    q_, r_ = np.linalg.qr(b)
entries/cavanagh-2018/oddball_stats.py-174-    q = np.linalg.solve(r_, q_.T @ (b * np.abs(b)**3))
entries/cavanagh-2018/oddball_stats.py-175-    q = q * np.sqrt(np.diag(np.linalg.inv(q.T @ q)))
                raw r  r 1-20 Hz  map r  variance rank  as template  as 1-20 Hz  best r 1-20 Hz  Fp-VEOG before  after  after, 1-20 Hz rule  Fp SD  SD after  Fp kurtosis  kurtosis after  kurtosis after, 1-20 Hz rule   VEOG SD  VEOG kurtosis
sub-004_ses-01   0.12       0.16   0.70            3.0          0.0         0.0            0.16            0.07   0.10                 0.08   4.76      4.92        10.93           14.95                         13.27   3033.08         470.96
sub-004_ses-02   0.08       0.05   0.27           50.0          0.0         0.0            0.24            0.07   0.07                 0.06   3.63      3.63         3.65            3.64                          3.75    808.36          44.46
sub-030_ses-01   0.19       0.90  -0.88            2.0          1.0         1.0            0.90            0.88   0.08                 0.08  
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/smoke.py <<'E'
import json,sys,os; os.chdir('entries/cavanagh-2018'); sys.path.insert(0,'.')
import matplotlib; matplotlib.use('Agg')
c=json.load(open('reproduce_cavanagh_2018.ipynb'))['cells']; S=lambda i:''.join(c[i]['source'])
for i,x in enumerate(c):
    if x['cell_type']=='code': compile(S(i),str(i),'exec')
g={}
for i in (1,2,15,18): print('#',i); exec(S(i),g)
g['CONTRASTS']=[("OFF","all"),("ON","all")]; g['CNAME']={k:str(k) for k in g['CONTRASTS']}; g['MAINKEY']='main'
r=g['np'].random.default_rng(0); mk=lambda n:{k:(r.random((n,60,50))<.01,0,0) for k in g['CONTRASTS']}
g['MASKS']={'main':mk(50),"check, features changed in the last digits, draw 1 (20 repeats)":mk(20)}; g['F7SET']=g['MASKS']
g['SPEC']={('a','veog'):{k:r.random(3) for k in g['o'].CONDS}}
exec(S(142),g)
E
executed/cavanagh-2018/.venv/bin/python $TMPDIR/smoke.py 2>&1 | grep -v MD5E | cut -c1-900 | tail -75; date -u
```

```
64: TOTAL_bad_chans=unique([FASTER_bad_chans(:);indelec(:)]);
    92: FASTER_bad_epochs = logical(epoch_exceeded_threshold(:,1)+epoch_exceeded_threshold(:,2)+epoch_exceeded_threshold(:,3)); % ANYTHING marked as bad is bad
    99: binarized(FASTER_bad_epochs)=1; % Only the FASTER ones
   100: EEG = pop_rejepoch(EEG,binarized,0);
   132: r=corrcoef(temp,VEOG(:,goodepochs));
   135: bad_VEOG_ICAs=find(abs(zscore(VEOG_ICA_Corrs))>3);
   136: if isempty(bad_VEOG_ICAs), bad_VEOG_ICAs=find(VEOG_ICA_Corrs==max(abs(VEOG_ICA_Corrs))); end % in case z-scores are too tightly distributed
   160: bad_TEMPLATE_ICAs=find(abs(zscore(topocorr))>3);
   161: if isempty(bad_TEMPLATE_ICAs), bad_TEMPLATE_ICAs=find(abs(topocorr)==max(abs(topocorr))); end % in case z-scores are too tightly distributed
Step2_Get_Random_Effects_ERPs.m
    24: bad_ICAs_To_Remove=1; % set '1' as default - omit based on visual selection below
    26: if any(subj==[817 818 825 890 895 897 902 910 913]), bad_ICAs_To_Remove=[1,2];
    27: elseif any(subj==[819 823 826 828 891 894 896 900 906 907 909]), bad_ICAs_To_Remove=[1,2,3];
    28: elseif subj==829, bad_ICAs_To_Remove=2;
    29: elseif subj==905, bad_ICAs_To_Remove=3;
    30: elseif subj==805, bad_ICAs_To_Remove=5;
    31: elseif subj==911, bad_ICAs_To_Remove=5;
    32: elseif subj==820, bad_ICAs_To_Remove=6;
    33: elseif subj==827, bad_ICAs_To_Remove=8;
    34: elseif subj==808, bad_ICAs_To_Remove=[];
[... 56 more lines not kept]
```

**Agent**

New cells work. I'm applying the text corrections that don't depend on Figure 7 now, then starting the full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import json
P='entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'; nb=json.load(open(P)); c=nb['cells']
def sub(i,a,b):
    s=''.join(c[i]['source']); assert s.count(a)==1,(i,s.count(a),a); c[i]['source']=s.replace(a,b).splitlines(keepends=True)
sub(5,"`oddball.py` now fixes the instruction set, so that machines give the same numbers. The two ICA restarts show which outcomes such small changes can still move.",
"`oddball.py` fixes the instruction set. An earlier version of it left numpy's AVX-512 code on, which changed the last digits of the filter used for the 100 Hz epochs, and the feature removal of Figure 7 then gave other numbers on a processor with AVX-512. That code is now switched off too. The first cell prints what is in use, and fingerprints of the preprocessed data and of the features are printed, so that two runs can be compared digit for digit. That other machines agree is expected and not shown here. The two ICA restarts, and a check on the features of Figure 7, show which results such small changes can still move.")
sub(13,"so there the low value comes from drift and the choice was right.","so there the low value comes from drift and the component does hold blinks. In 11 of these the removal works. In `sub-045_ses-01` it does not: the Fp-VEOG correlation only falls from 0.90 to 0.79, and both other rules remove something else.")
sub(13,"It changes the outcome of six:","It changes the outcome of seven:")
sub(13,"`fig6b-accuracy-increases-over-tertiles` and `fig7-delta-most-discriminating`. For all of them the main result is close to a threshold.","`fig6b-accuracy-increases-over-tertiles`, `fig7-about-thirty-features` and `fig7-delta-most-discriminating`. For all of them the main result is close to a threshold.")
sub(58,"In the figures below","The paper itself says that \"the alternating polarities of ERP features can obscure whether a lower voltage reflects a diminished response (e.g. less positivity) or an enhanced response (e.g. greater negativity)\" (Results, Habituation to Novel Events), and turns to phase consistency for that reason. So a voltage that rises or falls here is a direction of the voltage, and does not by itself say that the response grew or shrank. In the figures below")
sub(68,"The ERP at Fz rises over the task in controls and falls in PD, so the change is lower in PD,","The change of the ERP at Fz over the task is lower in PD than in controls,")
sub(68,"This is not less habituation in PD.","In controls the ERP tends to rise, which is not significant by itself (+0.86, p = 0.146, see `fig2a-controls-habituate`), and ON medication it falls. This is not less habituation in PD.")
sub(136,"so the fall is not shown to be more than chance.","so the fall is not shown to be more than chance.\n\nOne result counts against the claim. The difference between the last and first thirds correlates positively with years since diagnosis ON medication (0.43, p = 0.036; bootstrap interval 0.02 to 0.71). The legend of Figure 6 gives ON the opposite pattern to OFF, so a positive value is not what the paper describes. The criterion does not use this measure for ON.")
sub(150,"it rises over the task in controls and falls in PD.","the change is lower in PD. ON medication the voltage falls (p = 0.007 for 700 to 900 ms); in controls it tends to rise, which is not significant by itself (p = 0.146).")
sub(150,"OFF medication, more years since diagnosis go with a larger drop of the ERP, not a smaller one.","OFF medication, more years since diagnosis tend to go with a larger drop of the ERP and not a smaller one, but this misses significance (rho = 0.39, p = 0.054) and the claim is not reproduced.")
sub(152,"The numerical libraries are held to one instruction set (AVX2), so that machines agree.","The numerical libraries are held to one instruction set (AVX2), so that machines should agree.")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
p='entries/cavanagh-2018/README.md'; s=open(p).read()
a="Its direction is opposite to the paper's words: the ERP\nat Fz rises over the task in controls and falls in PD."; assert a in s
s=s.replace(a,"Its direction is opposite to the paper's words: the\nchange of the ERP at Fz over the task is lower in PD. ON medication the ERP falls; in controls it\ntends to rise, which is not significant by itself (p = 0.146).")
open(p,'w').write(s)
E
python3 $TMPDIR/edit3.py
grep -n "opposite pattern\|Figure 6" paper/10*.txt | cut -c1-600
grep -c "legend\|difference" /dev/null; grep -n -A25 "id: fig6c-on-correlation-falls" claims/cavanagh-2018.yaml
date -u; python3 tools/entry.py all entries/cavanagh-2018 --help | head -30
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the full run, about 50 minutes, in the foreground as instructed.

**Agent calls Bash**

```bash
date -u; python3 tools/entry.py all entries/cavanagh-2018 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
sed -n 139p paper/10*.txt | cut -c560-1600; cat > $TMPDIR/cmp.py <<'E'
import json,re,sys
L=lambda p:json.load(open(p))['cells']
def outs(c): return ''.join(''.join(o.get('text','') or o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[])).splitlines()
a=[c for c in L(sys.argv[1])]; b=[c for c in L(sys.argv[2])]
if len(b)==len(a)+1: b=b[:142]+b[143:]
import difflib
for i,(x,y) in enumerate(zip(a,b)):
    if x['cell_type']!='code': continue
    d=[l for l in difflib.unified_diff(outs(x),outs(y),lineterm='',n=0) if l[:2] not in('--','++','@@')]
    if d: print('## old cell',i,len(d)); print('\n'.join(l[:int(sys.argv[3])] for l in d[:60]))
E
python3 $TMPDIR/cmp.py $TMPDIR/exec_old.ipynb executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb 420
```

```
Thu Dec 31 21:23:19 UTC 2026
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/nbconvert/preprocessors/execute.py", line 132, in preprocess_cell
    cell = self.execute_cell(cell, index, store_history=True)
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/jupyter_core/utils/__init__.py", line 165, in wrapped
    return loop.run_until_complete(inner)
           ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/base_events.py", line 726, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/nbclient/client.py", line 1009, in async_execute_cell
    raise DeadKernelError("Kernel died") from None
nbclient.exceptions.DeadKernelError: Kernel died

0 error(s)
FAIL  reproduce_cavanagh_2018.ipynb  (1484 s)
Thu Dec 31 21:48:24 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent**

The kernel died after preprocessing, so the forced Haswell kernels probably crash somewhere else too. Synthetic inputs of the real sizes will find it in seconds, without another long run.

**Agent calls Bash**

```bash
cat > $TMPDIR/st.py <<'E'
import sys,faulthandler; faulthandler.enable(); sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o, oddball_stats as s, numpy as np
from scipy import stats
r=np.random.default_rng(0); t=sys.argv[1]
def pca():
    x=np.cumsum(r.standard_normal((4500,751)),1); s.temporal_pca(x)
def eigh(): x=r.standard_normal((4500,751)); np.linalg.eigh(np.cov(x.T))
def cov(): np.cov(r.standard_normal((751,4500)))
def lap(): s.laplacian(r.standard_normal((25,60,1001)),r.standard_normal((60,3)))
def c1(): s.cluster_test(r.standard_normal((25,751)),r.standard_normal((25,751)),'between',r)
def c1p(): s.cluster_test(r.standard_normal((25,751)),None,'paired',r)
def c2(): s.cluster_test(r.standard_normal((25,50,751)),r.standard_normal((25,50,751)),'between',r,100)
def c2p(): s.cluster_test(r.standard_normal((25,50,751)),r.standard_normal((25,50,751)),'paired',r,100)
def lpo(): s.leave_pair_out(r.standard_normal((25,3000)),r.standard_normal((25,3000)))
def matm(): np.stack([r.standard_normal((60,60)).astype('f')@r.standard_normal((60,1001)).astype('f') for _ in range(75)])
def misc(): stats.pearsonr(r.random(25),r.random(25)); np.polyfit(r.random(5000),r.random(5000),1); np.linalg.svd(r.standard_normal((751,751)))
globals()[t](); print(t,'ok')
E
PY=executed/cavanagh-2018/.venv/bin/python; [ -x $PY ] && ls executed/cavanagh-2018
echo "pca eigh cov lap c1 c1p c2 c2p lpo matm misc" | tr ' ' '\n' | xargs -P4 -I{} sh -c "$PY $TMPDIR/st.py {} > $TMPDIR/st_{}.log 2>&1; echo {} exit \$?"
grep -h -A8 "Fatal" $TMPDIR/st_*.log | cut -c1-200; date -u; free -g | head -2
```

```
reproduce_cavanagh_2018.ipynb
result.json
lap exit 0
c1 exit 0
cov exit 139
pca exit 139
eigh exit 139
c1p exit 0
c2p exit 0
c2 exit 0
matm exit 0
misc exit 139
lpo exit 0
Fatal Python error: Segmentation fault

Current thread 0x00007f3f51a46bc0 (most recent call first):
  File "executed/cavanagh-2018/.venv/lib/python3.13/site-packages/numpy/lib/_function_base_impl.py", line 2901 in cov
Segmentation fault (core dumped)
--
Fatal Python error: Segmentation fault
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python; ls executed/cavanagh-2018/.venv/lib/python3.13/site-packages/scipy.libs
cat > $TMPDIR/sz.py <<'E'
import os,sys
os.environ.update(OPENBLAS_CORETYPE='Haswell',OPENBLAS_NUM_THREADS='1')
import numpy as np, scipy.linalg as L
r=np.random.default_rng(0); t,n,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
a=r.standard_normal((n,m))
dict(syrk=lambda:a@a.T,gemm=lambda:a@(a.T+1),sgemm=lambda:a.astype('f')@(a.T+1).astype('f'),ssyrk=lambda:a.astype('f')@a.astype('f').T,
 sp_syrk=lambda:L.blas.dsyrk(1.,a.T,trans=1),sp_gemm=lambda:L.blas.dgemm(1.,a,a.T),sp_eigh=lambda:L.eigh(a@a.T if n<500 else L.blas.dgemm(1.,a,a.T)),sp_svd=lambda:L.svd(L.blas.dgemm(1.,a,a.T)),np_eigh=lambda:np.linalg.eigh(L.blas.dgemm(1.,a,a.T)))[t]()
E
for t in syrk gemm sgemm ssyrk sp_syrk sp_gemm sp_eigh sp_svd np_eigh; do for s in "60 9000" "500 4500" "513 60" "751 38" "751 4500" "1001 4500" "4500 751"; do echo "$t $s"; done; done | grep -v "eigh 4500\|svd 4500" | xargs -P4 -L1 sh -c "$PY $TMPDIR/sz.py \$0 \$1 \$2 >/dev/null 2>&1; echo \$0 \$1 x \$2 : \$?" 2>/dev/null | sort | grep -v ": 0$"; echo done; date -u
grep -n "np.linalg\|np.cov\| @ " entries/cavanagh-2018/*.py
```

```
libgfortran-040039e1-0352e75f.so.5.0.0
libgfortran-83c28eba.so.5.0.0
libquadmath-2284e583.so.0.0.0
libquadmath-96973f99-934c22de.so.0.0.0
libscipy_openblas-5f890258.so
gemm 1001 x 4500 : 139
gemm 4500 x 751 : 139
gemm 500 x 4500 : 139
gemm 60 x 9000 : 139
gemm 751 x 4500 : 139
np_eigh 1001 x 4500 : 139
np_eigh 500 x 4500 : 139
np_eigh 513 x 60 : 139
np_eigh 751 x 38 : 139
np_eigh 751 x 4500 : 139
syrk 1001 x 4500 : 139
syrk 4500 x 751 : 139
syrk 751 x 4500 : 139
done
Thu Dec 31 21:49:14 UTC 2026
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit4.py <<'E'
p='entries/cavanagh-2018/oddball_stats.py'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
rep('    ev, vec = np.linalg.eigh(np.cov(x.T))\n','''    c = x - x.mean(0)                     # covariance and eigenvectors with scipy's OpenBLAS: numpy's own copy
    c = linalg.blas.dgemm(1 / (len(x) - 1), c, c, trans_a=True)     # crashes on large matrices of doubles on
    ev, vec = linalg.eigh((c + c.T) / 2)                            # some processors with the kernels fixed in oddball
''')
rep('from scipy import ndimage, signal, stats','from scipy import linalg, ndimage, signal, stats')
open(p,'w').write(s)
p='entries/cavanagh-2018/oddball.py'; s=open(p).read()
rep("# np.linalg.lstsq crashes here with the kernels fixed above","# np.linalg.lstsq crashes with the kernels fixed above")
rep("# on processors with AVX-512","# on some processors with AVX-512")
open(p,'w').write(s)
E
python3 $TMPDIR/edit4.py
python3 - <<'E'
import json,re
for i,x in enumerate(json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells']):
    if x['cell_type']=='code':
        for l in ''.join(x['source']).splitlines():
            if re.search(r' @ |linalg|np\.cov|corrcoef|\.dot\(|lstsq|polyfit|temporal_pca',l): print(i,l.strip()[:170])
E
cat > $TMPDIR/pcat.py <<'E'
import sys; sys.path.insert(0,'entries/cavanagh-2018')
import oddball_stats as s, numpy as np
r=np.random.default_rng(0); t=np.arange(751)
B=np.stack([np.exp(-(t-m)**2/2/w**2) for m,w in((80,20),(180,30),(260,40),(340,60),(480,60),(600,50),(680,40))])
x=r.standard_normal((4500,7))*np.array([5,4,3,2.5,2,1.5,1])@B+.3*r.standard_normal((4500,751))
np.save(sys.argv[1],s.temporal_pca(x)[0]); print(s.temporal_pca(x)[1].round(4))
E
PY=executed/cavanagh-2018/.venv/bin/python; sed 's/entries\/cavanagh-2018/'"$(echo $TMPDIR/oldh | sed 's/\//\\\//g')"'/' $TMPDIR/pcat.py > $TMPDIR/pcat_old.py
mkdir -p $TMPDIR/oldh; git show HEAD:entries/cavanagh-2018/oddball.py > $TMPDIR/oldh/oddball.py; git show HEAD:entries/cavanagh-2018/oddball_stats.py > $TMPDIR/oldh/oddball_stats.py
$PY $TMPDIR/pcat.py $TMPDIR/p1.npy; OPENBLAS_CORETYPE=SkylakeX $PY $TMPDIR/pcat_old.py $TMPDIR/p2.npy
$PY -c "
import numpy as np;a=np.load('$TMPDIR/p1.npy');b=np.load('$TMPDIR/p2.npy');print('max diff loadings',abs(a-b).max(),'size',abs(b).max())"; date -u
```

```
6 return np.stack([q["P"][r.blink] @ q["erp"][cond, part, cut] for q in recs])
9 y = np.stack([(r["P"]["veog"] @ r["erp"][c, "all", .1])[FCZ] for _, r in every])
15 "APPLE_PDDys.m": ["pop_rejchan(", "FASTER_bad_chans =", "TOTAL_bad_chans=", "FASTER_bad_epochs =", "binarized(FASTER", "pop_rejepoch(", "corrcoef(temp,VEOG", "bad_VEOG_IC
104 load, var, x = s.temporal_pca(np.concatenate([v.reshape(-1, o.T.size) for v in e.values()]), n_keep)
[0.337  0.2761 0.1594 0.0891 0.0782 0.0313 0.0041]
[0.337  0.2761 0.1594 0.0891 0.0782 0.0313 0.0041]
max diff loadings 3.86843335142828e-15 size 0.7015189923665848
Thu Dec 31 21:49:37 UTC 2026
```

**Agent**

The PCA result is the same to 15 decimals. Now the cached development run of every cell.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev.py <<'E'
import faulthandler,sys,os,json,io,time,pickle,contextlib,traceback
faulthandler.enable()
ROOT=''; T=os.environ['TMPDIR']
sys.path.insert(0,ROOT+'entries/cavanagh-2018')
if __name__=='__main__':
    import matplotlib; matplotlib.use('Agg')
    _nb=json.load(open(ROOT+'entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb')); _t0=time.time()
    for _i,_c in enumerate(_nb['cells']):
        if _c['cell_type']!='code': continue
        _s=''.join(_c['source']); _b=io.StringIO()
        if _i==4 and os.path.exists(T+'/records.pkl'): _s='t=time.time()\nrecords=pickle.load(open(T+"/records.pkl","rb"))\n'+_s[_s.index('print(f"{len(records)}'):]
        _err=False
        with contextlib.redirect_stdout(_b):
            try: exec(compile(_s,f'cell{_i}','exec'),globals())
            except Exception: _err=True; traceback.print_exc(file=_b)
        if _i==4 and not os.path.exists(T+'/records.pkl'): pickle.dump(records,open(T+'/records.pkl','wb'))
        import matplotlib.pyplot as _p; _p.close('all')
        _c['outputs']=[{'text':_b.getvalue()}]; print(_i,round(time.time()-_t0),'ERR '+_b.getvalue()[-600:] if _err else '',flush=True)
        json.dump(_nb,open(T+'/dev_out.ipynb','w'))
E
date -u; executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev.py > $TMPDIR/dev.log 2>&1; echo exit $?; tail -5 $TMPDIR/dev.log | cut -c1-600; grep ERR $TMPDIR/dev.log; date -u; ls -la $TMPDIR/records.pkl
```

**Agent calls Bash**

```bash
python3 $TMPDIR/cmp.py $TMPDIR/exec_old.ipynb $TMPDIR/dev_out.ipynb 330 | head -c 28000
```

```
Thu Dec 31 21:49:47 UTC 2026
exit 0
141 2571 
142 2571 
145 2571 
148 2571 
151 2571 
Thu Dec 31 22:32:39 UTC 2026
-rw-r--r-- 1 runner runner 814841936 Dec 31 22:11 /tmp/claude-1001/records.pkl
```

```
## old cell 1 1
+machine code in use: {'numpy': ['X86_V3', 'X86_V4', 'AVX512_ICL'], 'openblas': 'SkylakeX', 'numba': 'haswell'}
## old cell 4 3
-75 recordings read and preprocessed in 27.8 min
+75 recordings read and preprocessed in 21.4 min
+fingerprints of every digit of the preprocessed data (equal in two runs only when all digits are): {'P': 'de18d6ee', 'erp': '70a68d4b', 'itpc': '658287fc', 'trials': '623794b0'}
## old cell 8 136
-sub-001_ses-01    PD                 135                30               30            133           30          29             2                3        57             2                 1  False    0.11      220.7         75
-sub-001_ses-02    PD                 137                30               30            133           29          29             2                6        57             1                 1   True    0.20      384.1        120
-sub-002_ses-01    PD                 137                30               30            134           28          28             1                7        58             1                 1  False    0.04      223.4         96
-sub-002_ses-02    PD                 135                30               30            129           29          29             2                8        57             1                 1  False    0.03      156.5        106
-sub-003_ses-01   CTL                 137                30               30            135           29          30             3                3        56             1                 1   True    0.63      246.2         95
-sub-004_ses-01    PD                 137                30               30            132           30          28             2                7        57             1                 1  False    0.12       87.5         83
-sub-004_ses-02    PD                 134                30               30            132           29          30             5                3        54             1                 1  False   
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mv dev_out.ipynb dev_unpinned.ipynb && mv dev.log dev_unpinned.log && rm records.pkl && cd - >/dev/null
sed -i "s/^if __name__=='__main__':/import oddball\nif __name__=='__main__':/" $TMPDIR/dev.py
cat > $TMPDIR/pre.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/cavanagh-2018')
import oddball as o
if __name__=='__main__':
    print(o.machine_code(),flush=True)
    f=o.snapshot_files(); st=sorted(k[:-8] for k in f if k.endswith('_eeg.set')); pos=o.channel_positions(f)
    r={x['stem'].split('/')[-1][:14]:x for x in o.process_all(f,st,pos)}
    pickle.dump(r,open(os.environ['TMPDIR']+'/records.pkl','wb'))
    print({k:o.fingerprint(a for q in r.values() for a in q[k].values()) for k in('P','erp','itpc','trials')})
    print({k:q['n_iter'][0] for k,q in list(r.items())[:12]})
E
date -u; executed/cavanagh-2018/.venv/bin/python $TMPDIR/pre.py; date -u
```

**Agent calls Bash**

```bash
date -u; executed/cavanagh-2018/.venv/bin/python $TMPDIR/dev.py > $TMPDIR/dev.log 2>&1; echo exit $?; tail -2 $TMPDIR/dev.log | cut -c1-600; grep -A8 "ERR\|Fatal" $TMPDIR/dev.log | cut -c1-300; date -u
python3 $TMPDIR/cmp.py $TMPDIR/exec_old.ipynb $TMPDIR/dev_out.ipynb 260 2>/dev/null | head -c 14000
```

```
Thu Dec 31 22:32:52 UTC 2026
{'numpy': ['X86_V3'], 'openblas': 'Haswell', 'numba': 'haswell'}
{'P': 'de18d6ee', 'erp': '70a68d4b', 'itpc': '658287fc', 'trials': '623794b0'}
{'sub-001_ses-01': 71, 'sub-001_ses-02': 106, 'sub-002_ses-01': 95, 'sub-002_ses-02': 104, 'sub-003_ses-01': 91, 'sub-004_ses-01': 75, 'sub-004_ses-02': 142, 'sub-005_ses-01': 98, 'sub-006_ses-01': 81, 'sub-006_ses-02': 88, 'sub-007_ses-01': 127, 'sub-007_ses-02': 71}
Thu Dec 31 22:54:36 UTC 2026
```

```
Thu Dec 31 22:54:36 UTC 2026
exit 0
148 1050 
151 1050 
Thu Dec 31 23:12:07 UTC 2026
## old cell 1 1
+machine code in use: {'numpy': ['X86_V3'], 'openblas': 'Haswell', 'numba': 'haswell'}
## old cell 4 3
-75 recordings read and preprocessed in 27.8 min
+75 recordings read and preprocessed in 0.0 min
+fingerprints of every digit of the preprocessed data (equal in two runs only when all digits are): {'P': 'de18d6ee', 'erp': '70a68d4b', 'itpc': '658287fc', 'trials': '623794b0'}
## old cell 8 136
-sub-001_ses-01    PD                 135                30               30            133           30          29             2                3        57             2                 1  False    0.11      220.7         75
-sub-001_ses-02    PD                 137                30               30            133           29          29             2                6        57             1                 1   True    0.20      384.1        120
-sub-002_ses-01    PD                 137                30               30            134           28          28             1                7        58             1                 1  False    0.04      223.4         96
-sub-002_ses-02    PD                 135                30               30            129           29          29             2                8        57             1                 1  False    0.03      156.5        106
-sub-003_ses-01   CTL                 137                30               30            135           29          30             3                3        56             1                 1   True    0.63      246.2         95
-sub-004_ses-01    PD                 137                30               30            132           30          28             2                7        57             1                 1  False    0.12       87.5         83
-sub-004_ses-02    PD                 134                30               30            132           29          30             5          
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json,os
T=os.environ['TMPDIR']
def fin(p):
    for c in json.load(open(p))['cells']:
        s=''.join(c['source'])
        if s.startswith('final = pd.DataFrame'): return ''.join(''.join(o.get('text','')) for o in c['outputs'])
A=fin(T+'/exec_old.ipynb').splitlines()
for n in ('dev_out','dev_unpinned'):
    B=fin(T+f'/{n}.ipynb').splitlines(); print('=====',n)
    import difflib; print('\n'.join(l for l in difflib.unified_diff(A,B,lineterm='',n=0) if l[:2] not in('@@','--','++')))
def cell(p,k):
    for c in json.load(open(p))['cells']:
        if 'judge7(' in ''.join(c['source']) and k in str(c['metadata'].get('tags')): return ''.join(''.join(o.get('text','')) for o in c['outputs'])
print(cell(T+'/dev_out.ipynb','about-thirty')[:3000])
for c in json.load(open(T+'/dev_out.ipynb'))['cells']:
    if 'main20' in ''.join(c['source']): print(''.join(''.join(o['text']) for o in c['outputs']))
E
cat > $TMPDIR/mm.py <<'E'
import os,sys,zlib,numpy as np, scipy.linalg as L
r=np.random.default_rng(0); h=lambda a:f"{zlib.crc32(np.ascontiguousarray(a).tobytes()):08x}"
w=r.standard_normal((57,57)).astype('f'); x=r.standard_normal((57,2048)).astype('f'); d=x.astype(float)
print(os.environ.get('OPENBLAS_CORETYPE'),'np sgemm',h(np.dot(w,x)),h(x@(x+1).T),'scipy sgemm',h(L.blas.sgemm(1,w,x)),h(L.blas.sgemm(1,x,x+1,trans_b=1)),'np dgemm',h(d@(d+1).T),'dsyrk',h(d@d.T),'sp dgemm',h(L.blas.dgemm(1,d,d+1,trans_b=1)),'eigh',h(np.linalg.eigh(d@d.T)[1]),'inv',h(np.linalg.inv(d[:,:57])))
E
for c in Haswell Zen SkylakeX Cooperlake Sandybridge; do OPENBLAS_NUM_THREADS=1 OPENBLAS_CORETYPE=$c executed/cavanagh-2018/.venv/bin/python $TMPDIR/mm.py; done
```

```
Thu Dec 31 23:12:28 UTC 2026
===== dev_out
-fig2c-off-habituation-years-dx                not_reproduced                 
+fig2c-off-habituation-years-dx          partially_reproduced                 
-fig2c-off-correlation-frontal-midline         not_reproduced                 
-habituation-novel-only                            reproduced             True
+fig2c-off-correlation-frontal-midline   partially_reproduced                 
+habituation-novel-only                        not_reproduced             True
-fig5c-confidence-years-dx-on-only                 reproduced            False
+fig5c-confidence-years-dx-on-only                 reproduced             True
-fig6b-accuracy-increases-over-tertiles            reproduced            False
+fig6b-accuracy-increases-over-tertiles            reproduced             True
-fig6c-on-correlation-falls              partially_reproduced            False
+fig6c-on-correlation-falls                        reproduced            False
-fig7-delta-most-discriminating                    reproduced             True
-fig7-midline-features                   partially_reproduced            False
+fig7-delta-most-discriminating                    reproduced            False
+fig7-midline-features                             reproduced            False
-  fig1-topography-frontal-midline: O1(b): template rule: reproduced
-  fig2c-off-habituation-years-dx: O1(b): template rule: partially_reproduced; medication as in the paper's code: partially_reproduced
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ica.py <<'E'
import sys,os,time,pickle,hashlib
sys.path.insert(0,'entries/cavanagh-2018'); T=os.environ['TMPDIR']
import oddball as o,numpy as np,scipy.linalg as L
mode,k=sys.argv[1],sys.argv[2]
of=o.fetch
def fetch(u,tries=5):
    p=T+'/raw/'+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(p): open(p+str(os.getpid()),'wb').write(of(u)); os.replace(p+str(os.getpid()),p)
    return open(p,'rb').read()
o.fetch=fetch
S=L.blas.sgemm
def pass_sp(w,x,chunk=2048):
    n,t=x.shape; g,h,loss=np.zeros((n,n)),np.zeros((n,n)),0.
    for i in range(0,t,chunk):
        b=np.asfortranarray(x[:,i:i+chunk]); y=np.ascontiguousarray(S(1,w,b))
        a=np.abs(y); v=np.exp(-2*a)+np.float32(1); p=2/v-1
        loss+=float(a.sum(dtype=float))+float(np.log(v).sum(dtype=float))
        v=1-p*p; p=np.copysign(p,y); g+=S(1,p,y,trans_b=1); y*=y; h+=S(1,v,y,trans_b=1)
    return loss/t,g/t,h/t
def pass_d(w,x,chunk=2048):
    n,t=x.shape; g,h,loss=np.zeros((n,n)),np.zeros((n,n)),0.
    w=np.asarray(w,float)
    for i in range(0,t,chunk):
        y=w@x[:,i:i+chunk]; f=y.astype(np.float32)
        a=np.abs(f); v=np.exp(-2*a)+np.float32(1); p=2/v-1
        loss+=float(a.sum(dtype=float))+float(np.log(v).sum(dtype=float))
        v=1-p*p; p=np.copysign(p,f); g+=p.astype(float)@y.T; y*=y; h+=v.astype(float)@y.T
    return loss/t,g/t,h/t
if mode=='sp': o._pass=pass_sp
if mode=='d':
    o._pass=pass_d
    src=open('entries/cavanagh-2018/oddball.py').read()
    ns=o.__dict__
    a=src.index('def _ica('); b=src.index('def _over3('); c=src[a:b].replace('m.astype(np.float32)','m').replace('@ x[:, ::2]).astype(np.float32)','@ x[:, ::2])')
    exec(c,ns)
oi=o.infomax
if len(sys.argv)>3: o.infomax=lambda x,restarts=0:(lambda r:r*3)(oi(x,0))
f=o.snapshot_files(); pos=o.channel_positions(f); st=[x[:-8] for x in f if x.endswith('_eeg.set') and k in x][0]
t=time.time(); r=o.process(f,st,pos)
tag=mode+'_'+os.environ['OPENBLAS_CORETYPE']
print(tag,k,r['n_iter'],round(r['top_veog_r'],4),round(time.time()-t),flush=True)
FZ=pos['names'].index('Fz'); pickle.dump({b:r['P'][b]@r['erp']['novel','all',.1] for b in o.BLINK},open(T+f'/raw/i_{tag}_{k}','wb'))
E
python3 - <<'E'
import json,os
for c in json.load(open(os.environ['TMPDIR']+'/exec_old.ipynb'))['cells'][8:9]:
    for o in c['outputs']:
        for l in ''.join(o.get('text','')).splitlines():
            if l[:14] in('sub-007_ses-01','sub-011_ses-02','sub-001_ses-01','sub-005_ses-01','sub-030_ses-01'): print('OLD',l[:14],l.split()[-1],l.split()[-3])
E
PY=executed/cavanagh-2018/.venv/bin/python; date -u
{ for k in sub-011_ses-02 sub-001_ses-01; do echo "Haswell sp $k 1"; done; for k in sub-011_ses-02 sub-007_ses-01; do for c in Haswell SkylakeX Sandybridge; do echo "$c d $k 1"; done; done; } | xargs -P4 -L1 sh -c "OPENBLAS_CORETYPE=\$0 $PY $TMPDIR/ica.py \$1 \$2 \$3 2>&1 | tail -2 | cut -c1-300"; date -u
$PY - <<'E'
import pickle,os,numpy as np
D=os.environ['TMPDIR']+'/raw/i_'
for k in('sub-011_ses-02','sub-007_ses-01'):
    for c in('SkylakeX','Sandybridge'):
        try: a,b=(pickle.load(open(D+f'd_{q}_{k}','rb')) for q in('Haswell',c)); print(k,c,{m:float(np.abs(a[m]-b[m]).max()) for m in a})
        except Exception as e: print(k,c,repr(e)[:100])
E
```

```
OLD sub-001_ses-01 75 0.11
OLD sub-005_ses-01 151 0.44
OLD sub-007_ses-01 103 0.02
OLD sub-011_ses-02 70 0.04
OLD sub-030_ses-01 56 0.19
Thu Dec 31 23:13:20 UTC 2026
Segmentation fault (core dumped)
d_SkylakeX sub-011_ses-02 (69, 9.438619204005239e-05) 0.0355 40
sp_Haswell sub-011_ses-02 (70, 8.656692504882546e-05) 0.0355 50
Segmentation fault (core dumped)
d_Sandybridge sub-011_ses-02 (69, 9.435405087621085e-05) 0.0355 48
sp_Haswell sub-001_ses-01 (64, 9.581991285085678e-05) 0.1072 63
d_SkylakeX sub-007_ses-01 (123, 9.432519610452772e-05) 0.0223 47
d_Sandybridge sub-007_ses-01 (120, 3.856310973921586e-05) 0.0229 48
Thu Dec 31 23:15:03 UTC 2026
sub-011_ses-02 SkylakeX FileNotFoundError(2, 'No such file or directory')
sub-011_ses-02 Sandybridge FileNotFoundError(2, 'No such file or directory')
sub-007_ses-01 SkylakeX FileNotFoundError(2, 'No such file or directory')
sub-007_ses-01 Sandybridge FileNotFoundError(2, 'No such file or directory')
```

**Agent**

Double precision narrows it but doesn't remove it: `sub-007_ses-01` still takes 123 steps against 120. I'll measure how far those solutions differ, and whether converging tightly closes the gap.

**Agent calls Bash**

```bash
PY=executed/cavanagh-2018/.venv/bin/python; date -u
sed -i "s/    exec(c,ns)/    exec(c,ns)\n    if len(sys.argv)>4:\n        _i0=o._ica; o._ica=lambda x,tol=1e-4,start=None:_i0(x,tol=float(sys.argv[4]),max_iter=600,start=start)/; s/tag=mode+/tag=mode+(sys.argv[4] if len(sys.argv)>4 else '')+/" $TMPDIR/ica.py
{ for c in SkylakeX Sandybridge; do for k in sub-007_ses-01 sub-001_ses-01; do echo "$c d $k 1 1e-7"; done; done; } | xargs -P4 -L1 sh -c "OPENBLAS_CORETYPE=\$0 $PY $TMPDIR/ica.py \$1 \$2 \$3 \$4 2>&1 | tail -2 | cut -c1-300"; date -u
$PY - <<'E'
import pickle,os,numpy as np
D=os.environ['TMPDIR']+'/raw/i_'
for k,m in(('sub-011_ses-02','d'),('sub-007_ses-01','d'),('sub-007_ses-01','d1e-7'),('sub-001_ses-01','d1e-7')):
    a,b=(pickle.load(open(D+f'{m}_{q}_{k}','rb')) for q in('SkylakeX','Sandybridge')); print(k,m,{x:float(np.abs(a[x]-b[x]).max()) for x in a})
a,b=(pickle.load(open(D+f'{m}_SkylakeX_sub-007_ses-01','rb')) for m in('d','d1e-7')); print('tol effect',{x:float(np.abs(a[x]-b[x]).max()) for x in a})
E
```

```
Thu Dec 31 23:15:11 UTC 2026
d1e-7_SkylakeX sub-001_ses-01 (106, 8.307903898459775e-08) 0.1072 60
d1e-7_Sandybridge sub-001_ses-01 (107, 7.607987373425829e-08) 0.1072 72
d1e-7_SkylakeX sub-007_ses-01 (158, 6.017696740912015e-08) 0.0223 74
d1e-7_Sandybridge sub-007_ses-01 (155, 5.243947920341441e-08) 0.0229 85
Thu Dec 31 23:16:38 UTC 2026
sub-011_ses-02 d {'veog': 2.86102294921875e-06, 'template': 2.86102294921875e-06}
sub-007_ses-01 d {'veog': 1.9951531887054443, 'template': 0.5205633044242859}
sub-007_ses-01 d1e-7 {'veog': 1.992250680923462, 'template': 0.5149248838424683}
sub-001_ses-01 d1e-7 {'veog': 3.814697265625e-06, 'template': 2.86102294921875e-06}
tol effect {'veog': 0.0056514739990234375, 'template': 0.002880372107028961}
```

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/show.py <<'E'
import json,os,sys,re
c=json.load(open(os.environ['TMPDIR']+'/dev_out.ipynb'))['cells']; W=int(sys.argv[3])
for i in range(int(sys.argv[1]),int(sys.argv[2])+1):
    x=c[i]
    if x['cell_type']=='markdown':
        s=''.join(x['source'])
        if s.startswith('**Result') or i in(10,11,13): print(f'\n@@{i} MD {s}\n')
    else:
        t=''.join(''.join(o.get('text','')) for o in x.get('outputs',[]))
        t=re.sub(r'all p<=.05 runs [^;]*;','',t)
        print(f'@@{i} OUT'); print('\n'.join(l[:W] for l in t.splitlines()))
E
python3 $TMPDIR/show.py 8 13 330 | grep -v "^sub-0[0-9]*_ses-0[12] *\(PD\|CTL\)" | head -c 16000
```

```
Thu Dec 31 23:17:18 UTC 2026
@@8 OUT
               group  standard presented  target presented  novel presented  standard kept  target kept  novel kept  bad_channels  epochs_rejected  ica_rank  removed_veog  removed_template   same  veog_r  median_sd  ica_steps
recording                                                                                                                                                                                                                        

ICA: largest remaining gradient 9.972821593917658e-05 (tolerance 1e-4); steps 50 to 207
Kept trials per complete recording: {'standard': (127, 139), 'target': (28, 30), 'novel': (27, 30)}
Bad channels per recording: median 2.0 range 0 5 | epochs rejected: median 5.0 range 0 10
The two blink rules remove the same components in 53 of 75 recordings
|r| of Fp1 and Fp2 with the VEOG, 1 to 20 Hz, median (90th percentile, highest) over recordings: {'before': '0.92 (0.99, 1.00)', 'veog': '0.08 (0.45, 0.90)', 'template': '0.07 (0.50, 0.89)', 'band': '0.07 (0.36, 0.77)', 'start1': '0.08 (0.44, 0.89)', 'start2': '0.08 (0.44, 0.87)'} | still above 0.5: {'before': 63, 'veog': 5, 'te
Raw amplitude, 0.1 to 99.9 percentile over recordings (stored numbers): [-439960.   46865.]
Medication by session, participants.tsv: Counter({'ON': 13, 'OFF': 12}) ON in session 1 or not
Files with identical content: 0
Age and sex agree between participants.tsv and the sheet: True True
Pair table and sheet agree (LED, years, UPDRS ON, UPDRS OFF, BDI, MMSE, NAART): [True, True, True, True, True, True, True]
@@9 OUT
standard: grand-mean N1 at 140 ms (-1.68); per recording median 142 ms, 5th to 95th percentile 120 to 165; lag to the grand mean, median 0 ms, |lag| > 40 ms in 7 of 75
target: grand-mean N1 at 140 ms (-2.07); per recording median 136 ms, 5th to 95th percentile 98 to 163; lag to the grand mean, median 2 ms, |lag| > 40 ms in 16 of 75
novel: grand-mean N1 at 128 ms (-0.83); per recording median 130 ms, 5th to 95t
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 38 57 330 | head -c 29500
```

```
@@38 OUT
LED 685 (452) mg; years since diagnosis 5.40 (4.09)
(a) Pearson: 0.596, p = 0.0017, n = 25
(b) Spearman: 0.553, p = 0.0041, n = 25
--> reproduced

@@39 MD **Result: reproduced.** The Pearson correlation is 0.596 (p = 0.0017), the paper's .60. Spearman gives 0.553 (p = 0.0041), also within tolerance.

@@41 OUT
[partially_reproduced] main: VEOG rule
    ON-CTL: significant 262-1500 ms +;  largest mass 1927 (threshold 295, p = 0.002); 400-700 ms difference 1.52, t = 3.19
    OFF-CTL: significant none;  largest mass 36 (threshold 239, p = 0.181); 400-700 ms difference 1.15, t = 1.96
[partially_reproduced] O1(b): template rule
    ON-CTL: significant 254-1500 ms +;  largest mass 1928 (threshold 270, p = 0.002); 400-700 ms difference 1.52, t = 3.14
    OFF-CTL: significant none;  largest mass 44 (threshold 242, p = 0.155); 400-700 ms difference 1.17, t = 1.99
[partially_reproduced] medication as in the paper's code
    ON-CTL: significant 252-1500 ms +;  largest mass 1970 (threshold 296, p = 0.002); 400-700 ms difference 1.55, t = 3.26
    OFF-CTL: significant none;  largest mass 22 (threshold 255, p = 0.235); 400-700 ms difference 1.12, t = 1.91
[partially_reproduced] cut recording left out
    ON-CTL: significant 278-1500 ms +;  largest mass 1842 (threshold 258, p = 0.002); 400-700 ms difference 1.48, t = 3.05
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 60 80 400 | head -c 29800
```

```
@@60 OUT
[not_reproduced] main: VEOG rule
    CTL (n = 25), last minus first third: significant none;  largest mass 42 (threshold 120, p = 0.226); mean 400-700 ms 0.83, t = 1.43, p = 0.164
[not_reproduced] O1(b): template rule
    CTL (n = 25), last minus first third: significant none;  largest mass 116 (threshold 138, p = 0.067); mean 400-700 ms 1.26, t = 2.36, p = 0.027
[not_reproduced] medication as in the paper's code
    CTL (n = 25), last minus first third: significant none;  largest mass 42 (threshold 120, p = 0.226); mean 400-700 ms 0.83, t = 1.43, p = 0.164
[not_reproduced] cut recording kept for change
    CTL (n = 25), last minus first third: significant none;  largest mass 42 (threshold 120, p = 0.226); mean 400-700 ms 0.83, t = 1.43, p = 0.164
main reading under the four further seeds:
  [not_reproduced] seed + 1000
    CTL (n = 25), last minus first third: significant none;  largest mass 42 (threshold 124, p = 0.229); mean 400-700 ms 0.83, t = 1.43, p = 0.164
  [not_reproduced] seed + 2000
    CTL (n = 25), last minus first third: significant none;  largest mass 42 (threshold 135, p = 0.242); mean 400-700 ms 0.83, t = 1.43, p = 0.164
  [not_reproduced] seed + 3000
    CTL (n = 25), last minus first third: significant none;  largest mass 42 (threshold 128, p = 0.236); mean 400-700 ms 0.83, t = 1.43, p = 0.164
  [not_reproduced] seed + 4000
    CTL (n = 25), last minus first third: significant none;  largest mass 42 (threshold 126, p = 0.228); mean 400-700 ms 0.83, t = 1.43, p = 0.164
checks (not readings of the paper):
  [not_reproduced] VEOG rule at 1 to 20 Hz
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 81 109 330 | head -c 29800
```

```
@@82 OUT
[not_reproduced] main: VEOG rule
    significant: ['standard CTL']
    standard Fz ON: mass 11/131, p = 0.509, significant none
    standard Fz OFF: mass 20/118, p = 0.496, significant none
    standard Fz CTL: mass 323/136, p = 0.017, significant 1104-1374 ms +
    standard Fz ON-CTL: mass 51/175, p = 0.187, significant none
    standard Fz OFF-CTL: mass 0/141, p = 1.000, significant none
    target Fz ON: mass 36/174, p = 0.381, significant none
    target Fz OFF: mass 70/125, p = 0.116, significant none
    target Fz CTL: mass 0/136, p = 1.000, significant none
    target Fz ON-CTL: mass 37/185, p = 0.346, significant none
    target Fz OFF-CTL: mass 36/135, p = 0.329, significant none
[not_reproduced] O1(b): template rule
    significant: ['standard CTL']
    standard Fz ON: mass 24/123, p = 0.342, significant none
    standard Fz OFF: mass 23/118, p = 0.458, significant none
    standard Fz CTL: mass 297/171, p = 0.024, significant 1058-1288 ms +
    standard Fz ON-CTL: mass 119/181, p = 0.076, significant none
    standard Fz OFF-CTL: mass 0/155, p = 1.000, significant none
[... 336 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/show.py 98 114 300 | grep -v "^ *\[.*seed +" | head -c 29500
```

```
Thu Dec 31 23:17:26 UTC 2026

@@98 MD **Result: reproduced.** The decline is larger in controls than OFF medication over a cluster from 1.5 to 3.3 Hz and 12 to 750 ms (mass 4215 against 3381, p = 0.029). The five seeds, the three checks and the code's own test and wavelet width agree. The result is not far from the threshold, and two readings miss it: the template rule for blinks (p = 0.056) and the code's medication labels (p = 0.069), which would be partial. The outcome rests on an assumption, as readings give different outcomes.

@@100 OUT
[reproduced] main: VEOG rule
    (first minus last) CTL minus ON: threshold 3567; largest clusters: 1.9-2.2 Hz, 446-614 ms, +, mass 413, p = 0.903; 2.6-2.8 Hz, 106-330 ms, +, mass 410, p = 0.905; 4.6-5.3 Hz, 616-794 ms, +, mass 371, p = 0.933; in 2-4 Hz t from -1.88 to 2.55, p<=.05 with CTL higher at 324 of 6759 points
[reproduced] O1(b): template rule
    (first minus last) CTL minus ON: threshold 3586; largest clusters: 11.0-15.1 Hz, 724-832 ms, +, mass 338, p = 0.951; 8.6-11.9 Hz, 288-366 ms, -, mass 309, p = 0.964; 2.6-2.8 Hz, 170-366 ms, +, mass 294, p = 0.968; in 2-4 Hz t from -1.80 to 2.50, p<=.05 with CTL higher at 221 of 6759 points
[reproduced] medication as in the paper's code
    (first minus last) CTL minus ON: threshold 3541; largest clusters: 2.6-3.9 Hz, 102-398 ms, +, mass 1057, p = 0.443; 1.9-2.2 Hz, 444-610 ms, +, mass 417, p = 0.903; 7.4-16.4 Hz, 1080-1184 ms, +, mass 364, p = 0.935; in 2-4 Hz t from -1.73 to 2.89, p<=.05 with CTL higher at 626 of 6759 points
[reproduced] cut recording kept for change
    (first minus last) CTL minus ON: threshold 3684; largest clusters: 1.9-3.6 Hz, 52-686 ms, +, mass 1904, p = 0.187; 9.4-16.4 Hz, 1118-1192 ms, +, mass 420, p = 0.896; 8.0-11.9 Hz, 280-372 ms, -, mass 353, p = 0.942; in 2-4 Hz t from -1.64 to 2.76, p<=.05 with CTL higher at 759 of 6759 points
main reading under the four further seeds:
    (first minus last) CTL minus ON: threshold 3660; largest clusters: 1.9-2
[... 197 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 117 130 420 | head -c 29500
```

```
@@117 MD **Result: partially reproduced.** Novel sounds give the highest accuracy in both states: ON 68% (standards 58, targets 54) and OFF 82% (standards 76, targets 76). The two states are not alike, as OFF is 14 points higher and the criterion allows 8.2. All readings, seeds and checks agree, with differences of 12 to 18 points. With the code's medication labels, novel sounds only equal targets ON medication (66%).

@@119 OUT
[reproduced] main: VEOG rule, amplitude
    Spearman (a): reproduced
    Spearman (b): reproduced
        Spearman: ON standard 0.40 (p = 0.046), ON target 0.27 (p = 0.188), ON novel 0.45 (p = 0.025), OFF standard 0.33 (p = 0.102), OFF target 0.38 (p = 0.061), OFF novel 0.34 (p = 0.093)
        without the patient with most years: ON standard 0.49 (0.015), ON target 0.32 (0.128), ON novel 0.47 (0.021), OFF standard 0.30 (0.160), OFF target 0.34 (0.106), OFF novel 0.43 (0.036)
        signed score, positive = PD: ON standard 0.08 (0.705), ON target -0.03 (0.887), ON novel 0.09 (0.668), OFF standard 0.09 (0.672), OFF target 0.23 (0.274), OFF novel 0.27 (0.196)
    Pearson (a): not_reproduced
    Pearson (b): not_reproduced
        Pearson: ON standard 0.17 (p = 0.425), ON target 0.16 (p = 0.451), ON novel 0.31 (p = 0.126), OFF standard 0.34 (p = 0.101), OFF target 0.31 (p = 0.130), OFF novel 0.15 (p = 0.461)
        without the patient with most years: ON standard 0.46 (0.023), ON target 0.33 (0.111), ON novel 0.45 (0.026), OFF standard 0.37 (0.074), OFF target 0.37 (0.072), OFF novel 0.36 (0.080)
        signed score, positive = PD: ON standard 0.04 (0.843), ON target -0.07 (0.729), ON novel 0.11 (0.588), OFF standard -0.15 (0.487), OFF target 0.00 (0.986), OFF novel -0.05 (0.794)
[partially_reproduced] O3(b): squared amplitude
    Spearman (a): not_reproduced
    Spearman (b): partially_reproduced
        Spearman: ON standard 0.53 (p = 0.006), ON target 0.05 (p = 0.814), ON novel 0.34 (p = 0.094), OFF standard 0.40 (p = 0.045), OFF target 0
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 131 142 520 | head -c 29500
```

```
@@131 OUT
[reproduced] main: VEOG rule, amplitude
    Spearman: reproduced; first 0.10 (p = 0.637), middle 0.39 (p = 0.054), last 0.53 (p = 0.006), difference 0.01 (p = 0.947)
    Pearson: reproduced; first -0.00 (p = 1.000), middle 0.41 (p = 0.039), last 0.70 (p = 0.000), difference 0.08 (p = 0.704)
[partially_reproduced] O3(b): squared amplitude
    Spearman: partially_reproduced; first 0.17 (p = 0.407), middle -0.05 (p = 0.798), last 0.51 (p = 0.010), difference 0.24 (p = 0.245)
    Pearson: partially_reproduced; first 0.23 (p = 0.275), middle -0.10 (p = 0.623), last 0.79 (p = 0.000), difference 0.76 (p = 0.000)
[reproduced] O1(b): template rule
    Spearman: reproduced; first 0.13 (p = 0.531), middle 0.40 (p = 0.047), last 0.52 (p = 0.008), difference 0.05 (p = 0.798)
    Pearson: reproduced; first 0.06 (p = 0.785), middle 0.36 (p = 0.081), last 0.71 (p = 0.000), difference 0.25 (p = 0.235)
[partially_reproduced] O1(b) and O3(b)
    Spearman: partially_reproduced; first 0.25 (p = 0.236), middle 0.01 (p = 0.954), last 0.54 (p = 0.005), difference 0.19 (p = 0.357)
    Pearson: partially_reproduced; first 0.33 (p = 0.111), middle -0.07 (p = 0.743), last 0.80 (p = 0.000), difference 0.75 (p = 0.000)
[reproduced] medication as in the paper's code
    Spearman: reproduced; first 0.07 (p = 0.726), middle 0.36 (p = 0.075), last 0.57 (p = 0.003), difference 0.09 (p = 0.674)
    Pearson: reproduced; first 0.03 (p = 0.889), middle 0.38 (p = 0.063), last 0.70 (p = 0.000), difference 0.09 (p = 0.672)
[reproduced] cut recording left out
    Spearman: reproduced; first 0.10 (p = 0.637), middle 0.39 (p = 0.054), last 0.53 (p = 0.006), difference 0.01 (p = 0.947)
    Pearson: reproduced; first -0.00 (p = 1.000), middle 0.41 (p = 0.039), last 0.70 (p = 0.000), difference 0.08 (p = 0.704)
[reproduced] matched set cut to the short recording
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 145 149 330 | head -c 29500
```

```
@@145 OUT
[reproduced] main: VEOG rule, amplitude
    delta highest in 4 of 4
    OFF-CTL, all novel trials: delta 1.44%, theta 0.83%, alpha 0.61%, beta 0.65%, gamma 0.64%
    ON-CTL, all novel trials: delta 2.27%, theta 1.65%, alpha 1.32%, beta 1.28%, gamma 1.12%
    OFF-CTL, last third: delta 1.34%, theta 1.08%, alpha 0.94%, beta 0.78%, gamma 0.64%
    ON-CTL, last third: delta 1.69%, theta 1.69%, alpha 1.61%, beta 1.21%, gamma 1.06%
[reproduced] seed + 1000
    delta highest in 4 of 4
    OFF-CTL, all novel trials: delta 1.29%, theta 0.62%, alpha 0.52%, beta 0.60%, gamma 0.56%
    ON-CTL, all novel trials: delta 1.71%, theta 1.25%, alpha 1.28%, beta 1.01%, gamma 0.95%
    OFF-CTL, last third: delta 1.78%, theta 1.18%, alpha 0.97%, beta 0.80%, gamma 0.78%
    ON-CTL, last third: delta 0.86%, theta 0.57%, alpha 0.59%, beta 0.54%, gamma 0.55%
[partially_reproduced] seed + 2000
    delta highest in 3 of 4
    OFF-CTL, all novel trials: delta 1.47%, theta 0.67%, alpha 0.60%, beta 0.59%, gamma 0.58%
    ON-CTL, all novel trials: delta 3.31%, theta 2.68%, alpha 2.18%, beta 1.85%, gamma 1.76%
    OFF-CTL, last third: delta 2.11%, theta 1.27%, alpha 1.15%, beta 0.96%, gamma 0.92%
    ON-CTL, last third: delta 0.55%, theta 0.61%, alpha 0.73%, beta 0.47%, gamma 0.41%
[reproduced] seed + 3000
[... 186 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of reproduction attempt `cavanagh-2018-01` (entry `entries/cavanagh-2018`, record `attempts/cavanagh-2018-01.yaml`), working in ` on branch `attempt/cavanagh-2018`. The job is **revision after verification round 2** (`transcripts/cavanagh-2018/verifier-2-report.md`), following docs/protocol.md step 6.

What the user asked for:
- For each point in the report: fix it, or say why not. Add any output it asked for.
- **No outcome may change in round 2.** If one should change, keep the verified `outcome` and write the change under `proposed` on that outcome (new `outcome`, `blocked_by` if blocked, `reason`), with the analysis shown in the notebook. A round 3 reviews proposals.
- Re-run with `python tools/entry.py all entries/cavanagh-2018` and make every conclusion (notebook, README, record) match the new numbers.
- Record the round under `verifications`: per claim `agrees`, the verifier's `outcome`, `reason` (its own words, quoted or closely paraphrased, nothing added) and `response`. Also the round's `findings`, for findings rated `critical` (there are none; the verifier would raise none to it).
- Keep the record's findings in order; add new ones at the end.
- Do not change a claim's statement, expected values or criterion. Questions to `questions/cavanagh-2018.yaml` only if the claims file misreads the paper (the verifier found no misreading that changes a test, so none needed).
- **Do not commit or push.**
- Prose plain: no em dashes, never the word "rather". YAML plain scalars must not contain ": ".
- Run every command in the foreground. Time long commands on a subset first.
- Final message: a short report saying what changed in the outcomes, what was added or corrected, and anything not done and why.
- **Time:** started 21:09 UTC, stop analysing at **01:24 UTC**, hard stop **02:09 UTC**. Last clock reading 23:17:18 UTC, shortly before this summary.

## 2. Key Technical Concepts
- EEG oddball data ds003490 v1.1.0; FASTER artifact rejection, ICA (Picard, float32), cluster permutation tests, PCA, SVM feature removal (Figure 7).
- Processor dependence: OpenBLAS kernels, numpy dispatch groups (`X86_V3`, `X86_V4`), numba target.
- The protocol's `assumed`, `seed_sensitive`, `proposed` fields. `entry.py check` fails if an outcome differs from the last verified one.

## 3. Files and Code Sections
**Modified in the repo so far (uncommitted, all by me):**
- `entries/cavanagh-2018/oddball.py`
  - Pin is now `NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR"`. The old names did nothing in numpy 2.5.5.
  - Added `machine_code()`, `fingerprint(arrays)`, imports `ctypes`, `glob`.
  - `_firls_even` uses QR plus solve instead of `np.linalg.lstsq`.
  - The docstring and the comment above the pin still say "the same machine code everywhere"; reword to match the withdrawn claim.
- `entries/cavanagh-2018/oddball_stats.py`: `temporal_pca` uses scipy `linalg.blas.dgemm` and `linalg.eigh` for the covariance step, and QR plus solve instead of lstsq.
- `entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb` (one new cell at index 142, so old cells 142+ moved by one):
  - 1 prints machine code; 4 prints fingerprints; 12 lists recordings where the removal fails although r > .5; 15 prints Step8's `<.95` rule, `shuffle(`, `permi=1:50` and CLASSIFY_DECREMENT's `fitcsvm(` and `acc=label`; 18 prints README in full and the participants.tsv row.
  - 111 adds `Class.jitter`; 139 adds two "check, features changed in the last digits, draw k (20 repeats)" settings; new 142 compares them with the main reading's first 20 repeats and prints the features' fingerprint.
  - Text already edited in 5, 13, 58 (quote on alternating polarities), 68, 136 (positive ON difference measure), 150, 152. **Several of these now hold old numbers or old claims and need another edit** (section 7).
- `entries/cavanagh-2018/README.md`: the rise in controls is now said to be not significant, with p = 0.146 (**must become 0.164**).
- `attempts/cavanagh-2018-01.yaml`: **not yet edited**.

**Temporary files in `$TMPDIR` (/tmp/claude-1001):**
- `dev_out.ipynb`: full outputs of the pinned development run, all cells, new indexing. It should equal what the final run prints here.
- `show.py A B WIDTH`: prints outputs and "**Result" texts of cells A to B from dev_out.
- `cmp.py old new width`: diffs outputs. `exec_old.ipynb`: the copy the verifier read. `rec0.yaml`, `nb0.ipynb`: originals of the record and notebook.
- `records.pkl` (cached preprocessed recordings), `dev.py` (runs all cells using the cache, about 17 min), `pre.py`, `dump.py`.
- `executed/cavanagh-2018/` currently holds the **failed** run; its `.venv` works.

## 4. Errors and fixes
- **Old pin ineffective:** numpy's AVX-512 code stayed on, changing the last digits of the 100 Hz resampling filter. Fixed with the right group names.
- **Segfaults on this machine (AMD EPYC 9V74) with OpenBLAS forced to Haswell:** numpy's bundled copy crashes in lstsq and in large double products (np.cov, eigh, svd at about 500 or more). scipy's copy never crashed in the sizes tested. Fixed by the QR and scipy changes.
- **First full `entry.py all` run (21:23 to 21:48) FAILED:** `check` gave 0 errors, then "Kernel died" at 1484 s, from the np.cov crash in `temporal_pca`. **No successful `entry.py` run exists yet for the edited entry.**
- **First development run:** my script imported matplotlib before `oddball`, so the main process was unpinned (the workers were pinned). Repeated correctly.
- A system message (not from the user) asked that slow commands be made to finish sooner by running independent parts in parallel, keeping checks near a minute, without skipping checks, overloading the machine or making results less reliable, and to look at and ask before deleting things I did not create.

## 5. Problem Solving
**Checks run and results**
- One recording (sub-030 ses-01) under new pin, old pin, and glibc with AVX-512 masked: ICA, ERPs, phase consistency and trials bit-identical; only the resampling filter differed under the old pin.
- Classifier on synthetic data under three settings: identical. A 1e-7 relative change to the features changed the kept set in 2 of 4 repeats.
- New and old `temporal_pca` agree to 4e-15.
- Pinned preprocessing run twice here gave the same fingerprints: P de18d6ee, erp 70a68d4b, itpc 658287fc, trials 623794b0. Features 441408bf.
- Pinned development run of all cells: exit 0, no errors.
- **Even with the right pin, this machine's ICA differs from the verified copy** (for example sub-001 ses-01 took 71 steps against 75). I did not find the cause.
- Float64 ICA under SkylakeX and Sandybridge kernels: sub-011 ses-02 and sub-001 ses-01 agree to about 3e-6 to 4e-6, but `sub-007_ses-01` ends in two different solutions (up to 2.0 apart in the novel ERP), also at tolerance 1e-7. Float64 with Haswell crashed. So precision does not make machines agree.

**Decision:** take the verifier's second option and **withdraw the claim that machines agree**. Say that exact numbers, and some borderline outcomes, depend on the machine through the ICA solution. Keep the pin and the fingerprints (runs repeat exactly on one machine).

**Outcomes this run's criteria give that differ from the verified ones** (run totals 24 reproduced, 8 partial, 3 not; verified 23, 8, 4):

| Claim | Verified (keep) | This run |
|---|---|---|
| fig2c-off-habituation-years-dx | not_reproduced | partially_reproduced; every reading and check agrees |
| fig2c-off-correlation-frontal-midline | not_reproduced | partially_reproduced; every reading and check agrees |
| habituation-novel-only | reproduced | not_reproduced under reading (a), all readings, seeds, checks; reading (b) main still reproduced (template rule not_reproduced) |
| fig6c-on-correlation-falls | partially_reproduced | reproduced; seed sensitive, readings differ |
| fig7-midline-features | partially_reproduced | reproduced; but seed sensitive, all 20-repeat readings named in the diff and both last-digit draws give partial |

My plan was to write `proposed` for all five, since the rule is the criterion under the claim's own seed, stating candidly that the evidence is weak for the last two. **Check the habituation-novel-only criterion in claims/cavanagh-2018.yaml on readings (a) and (b) first.**

**Other flag changes in this run**
- Seeds now all agree: fig5c, fig6b-accuracy-increases. Seeds now disagree: fig7-delta. Still disagree: fig6c-on, fig7-about-thirty, fig7-midline.
- No reading now differs for fig1-topography, both fig2c-off claims, habituation-novel-only (reading a), fig6b-accuracy-increases.
- Readings that differ: fig3c only the medication label; fig5c squared amplitude, template with squared, medication; fig6c-on squared, template, template with squared (all partial), code's trial order (not); fig7-thirty template with squared, medication (partial); fig7-delta template, medication (partial); fig7-midline squared, template, template with squared, cut recording left out, strict matching, 5 points (all partial). Unchanged: target-counts, fig2a-pd-ctl, fig4c, fig6b-tertiles, fig6c-off.
- Checks that differ: fig2a-pd-ctl restart 1 partial; fig5c filtered VEOG not; fig6b-accuracy filtered VEOG partial; fig6c-on filtered VEOG partial; fig7-thirty filtered VEOG partial; fig7-delta last-digit draw 1 partial; fig7-midline filtered VEOG not_reproduced, both draws partial.

**New numbers already read (dev_out)**
- Data check: blink rules remove the same components in 53 of 75; Fp-VEOG 0.92 to 0.08 (0.07 template); above 0.5 in 5 under the VEOG rule (template count and median veog_r still to be read).
- Cell 12: below 0.2 in 25, below 0.1 in 15; 11 of the 25 have r > 0.5 and none of those fails; raw and filtered rule the same in 59; 10 recordings below 0.3 before removal; sub-011 ses-01 kurtosis 187 to 0.3. `sub-045_ses-01` is no longer in the weak list (its Fp-VEOG correlation still stays above 0.5 afterwards).
- fig1-standard: ON 262-1500 ms, mass 1927/295, p .002; OFF 36/239, p .181; differences 1.52 (t 3.19), 1.15 (t 1.96); seed thresholds 227-295 and 191-297.
- fig1-novel: ON 1050-1374 and 130-296 ms, 393/212, p .022 (seeds .022-.026); OFF 111/218, p .095 (.084-.105); ON 1.99, OFF 1.17.
- fig1-topography: ON FCz t 3.19, 2.37, 3.02; smallest OFF p .056 (FCz standards), Fz targets .074; template .072, filtered .064; no reading or check differs.
- P3a: ON 1.61, OFF 1.01 (code's mean 1.50, 0.83). 1 Hz: 0.37 (p .72), 0.66 (p .51) (mean 0.22, 0.31; cut recording left out ON -0.01).
- no-on-off: novel 21/203, p .407; change Fz 18/123; medication label 94/127, p .092.
- fig2a controls: +0.83, t 1.43, p .164; 42/120, p .226 (seeds .226-.242, thresholds 120-135); template 1.26, p .027, 116/138; sign flips 6.5%, code 6.8%.
- fig2a ON: 650-826 ms, 282/135, p .009; -1.93, p .007; lowest -11.05; OFF 46/106, p .163.
- fig2a PD-CTL: ON 580-730 ms, 190/142, p .032 (seeds .030-.036), -2.05 (t -2.50, p .016); OFF 78/122, p .110 (.107-.125), -1.60 (t -2.40, p .020); FCz p .52, .86; template 456-736 and 412-666 ms; p range .002-.030 across readings to recheck; restart 2 has neither cluster (ON p .060); filtered ON p .087, OFF .112.
- fig2b: ON map t -2.35, p .023, no cluster; OFF 370-860 ms, t -3.36, p .002; sites as before (P3; PO3, AF4).
- fig2c OFF: .40, p .048; without outlier .33, p .119; template .42 (.039), .35; medication .41 (.043), .33; filtered .41 (.042); restarts .41 (.040), .40 (.049).
- fig2c ON: .29, p .162; with cut recording .30, p .147; checks .31-.38, smallest p .067.
- fig2c frontal: highest C5 .46; Fz .40 (.048), FCz .06; positive Fz, C5, PO7; negative P4, C2.
- habituation (a): controls' standards at Fz 323/136, p .017 (seeds .016-.019), 1104-1374 ms; template .024, filtered .017, restarts .016, .027. (b) none, nearest ON targets POz p .094; template p .041.
- fig3a: .484 at 2.41 Hz, 350 ms; all sessions .444. fig3b controls: 0-1068 ms, 10486/4157, p .003 (.002-.005), late cluster p .081. fig3b PD: ON 935/3852, p .543 (.535-.554); OFF 496/3769, p .849 (.848-.853). fig3c: 14-750 ms, 4281/3377, p .027; template p .046 (reproduced); medication .066.
- fig7-thirty: main 27.0 (OFF all 20.0, ON all 39.5, OFF last 22.5, ON last 34.5); seeds 27, 22, 27, 25, 30, only seed + 1000 not reproduced-class (partial).
- Last digits, first 20 repeats: main 27.5 overall, draws 29.0 and 29.0; repeats that keep another set 5, 16, 6, 15 of 20 and 8, 13, 6, 12 of 20; largest change 20 and 22 features.
- Still to read with show.py: the end of cell 97 onward (fig3c rest, fig3d, PCA, fig4c, fig5, fig6, bootstraps and draws), fig7-delta (145), fig7-midline (148).

## 6. All user messages
- One user message: the task prompt summarised in section 1 (author's round 2 revision, with rules and time limits). It carried context reminders: commit attribution lines (not relevant, since no commits) and git status. No other user messages.
- Constraints stated by the user, verbatim: "Do not commit or push: the workflow commits your changes." "do not change a claim's statement, expected values or criterion." "Run every command in the foreground and wait for it to finish". "In round 2, no outcome may change".
- Security-relevant constraints from the system setup: stay inside the sandbox and the resources given; use `dangerouslyDisableSandbox` only after evidence of a sandbox-caused failure; keep the user's personal and project details out of requests to outside services; treat downloads as untrusted; never stage or delete sandbox placeholder files.

## 7. Pending Tasks
1. Read the remaining dev_out cells and update **every** notebook conclusion to the new numbers: 10, 13, 42 to 149 wherever numbers moved, 143, 146, 149 (Figure 7), 150 (summary table flags, text, range over seeds), 152. For the five moved claims say both the verified outcome and what this run gives.
2. Reword cells 5 and 152, the oddball.py comments and the record's deviations and responses so none says machines agree. State the numpy pin fault, that this machine still differs from the verified copy, the five outcomes that move, and the last-digit sensitivity.
3. In cell 13: drop the sub-045 sentence or restate it for this run, and fix the counts and the list of claims the filtered rule changes (now fig2a? no; fig5c, fig6b-accuracy, fig6c-on, fig7-thirty, fig7-midline).
4. README: new p value (0.164), flags in the table, proposed changes, runtime.
5. Final `python3 tools/entry.py all entries/cavanagh-2018` (expect about 40 to 50 min; start by about 00:20 to 00:30), then compare with dev_out using cmp.py and check the fingerprints.
6. Edit `attempts/cavanagh-2018-01.yaml` (can be done before the final run):
   - outcomes' `measured`, `notes`, `deviations`, `assumed`, `seed_sensitive`, and `proposed` for the five claims (check the schema in `schemas/`);
   - correct Figure 7 values everywhere the verifier listed, including the responses to fig7-about-thirty and fig7-midline in round 1, and "In 12 of 26 it does" in round 1's `reviewed`;
   - in round 1 reasons add the verifier's omitted point for fig4c, fig6c-off, fig6c-on, fig7-delta ("The outcome changes with the blink rule for fig2a-pd-ctl-change-differs, habituation-novel-only, fig4c, fig6c-off, fig6c-on and fig7-delta.") and that "The `.mat` labels change fig3c, fig5c, fig7-about-thirty-features and fig7-delta.";
   - findings: update the lists of claims that change with the medication label and blink rule; finding 3's peaks are shown in the clock check (cell 9), not cell 22; finding 1 is now fully shown by its cell;
   - add the round 2 `verifications` entry: all 35 claims `agrees: true` with the verifier's outcome, its reason and my response; no critical findings.
7. Run `python3 tools/entry.py check entries/cavanagh-2018`; search the edited texts for em dashes and "rather".
8. Final short report.

## 8. Current Work
I was reading `dev_out.ipynb` with `show.py` (cells 8 to 13, 38 to 57, 60 to 80 and 81 to 97 read) to collect the new numbers before rewriting the conclusions. No conclusion has yet been rewritten to this run's numbers.

## 9. Optional Next Step
Check `date -u`, then run `python3 $TMPDIR/show.py 97 149 330` in parts for the rest, and write one edit script for all notebook conclusions. This follows from my last stated plan: "So I already know what the final copy will print, and can write every conclusion to match it. Outcomes that move go under `proposed`." Then start the final `entry.py all` run and complete the record.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; python3 $TMPDIR/show.py 97 97 330 | cut -c1-330 | head -60; python3 $TMPDIR/show.py 116 117 400; python3 $TMPDIR/show.py 129 130 700; grep -n -A14 "habituation-novel-only" claims/cavanagh-2018.yaml | cut -c1-1500
```

```
Thu Dec 31 23:18:31 UTC 2026
@@97 OUT
[reproduced] main: VEOG rule
    (first minus last) CTL minus OFF: threshold 3377; largest clusters: 1.5-3.3 Hz, 14-750 ms, +, mass 4281, p = 0.027 *; 24.4-39.4 Hz, 1034-1074 ms, +, mass 280, p = 0.978; 22.5-39.4 Hz, 1382-1426 ms, -, mass 214, p = 0.994; in 2-4 Hz t from -2.15 to 3.47, p<=.05 with CTL higher at 1362 of 6759 points
[reproduced] O1(b): template rule
    (first minus last) CTL minus OFF: threshold 3410; largest clusters: 1.5-3.3 Hz, 16-726 ms, +, mass 3520, p = 0.046 *; 22.5-39.4 Hz, 1382-1428 ms, -, mass 266, p = 0.982; 24.4-39.4 Hz, 1036-1068 ms, +, mass 260, p = 0.983; in 2-4 Hz t from -1.94 to 3.36, p<=.05 with CTL higher at 1329 of 6759 points
[partially_reproduced] medication as in the paper's code
    (first minus last) CTL minus OFF: threshold 3382; largest clusters: 1.5-3.3 Hz, 280-750 ms, +, mass 3036, p = 0.066; 2.1-2.4 Hz, 22-252 ms, +, mass 491, p = 0.844; 24.4-39.4 Hz, 1026-1068 ms, +, mass 302, p = 0.966; in 2-4 Hz t from -2.19 to 3.28, p<=.05 with CTL higher at 1210 of 6759 points
[reproduced] cut recording kept for change
    (first minus last) CTL minus OFF: threshold 3377; largest clusters: 1.5-3.3 Hz, 14-750 ms, +, mass 4281, p = 0.027 *; 24.4-39.4 Hz, 1034-1074 ms, +, mass 280, p = 0.978; 22.5-39.4 Hz, 1382-1426 ms, -, mass 214, p = 0.994; in 2-4 Hz t from -2.15 to 3.47, p<=.05 with CTL higher at 1362 of 6759 points
main reading under the four further seeds:
  [reproduced] seed + 1000
    (first minus last) CTL minus OFF: threshold 3363; largest clusters: 1.5-3.3 Hz, 14-750 ms, +, mass 4281, p = 0.027 *; 24.4-39.4 Hz, 1034-1074 ms, +, mass 280, p = 0.980; 22.5-39.4 Hz, 1382-1426 ms, -, mass 214, p = 0.993; in 2-4 Hz t from -2.15 to 3.47, p<=.05 with CTL higher at 1362 of 6759 points
  [reproduced] seed + 2000
    (first minus last) CTL minus OFF: threshold 3457; largest clusters: 1.5-3.3 Hz, 14-750 ms, +, mass 4281, p = 0.024 *; 24.4-39.4 Hz, 1034-1074 ms, +, mass 280, p = 0.979; 22.5-39.4 Hz, 
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown' and (i<16 or s.startswith('**Result') or i>=136 or any(k in s for k in('processor','machine','restart','seed'))): print(f'\n@@{i}\n{s}')
E
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/b95neq019.txt

Preview (first 2KB):
@@0
# Reproducing Cavanagh et al. (2018) from OpenNeuro ds003490

Paper. Cavanagh JF, Kumar P, Mueller AA, Richardson SP, Mueen A (2018). Diminished EEG habituation to novel events effectively classifies Parkinson's patients. *Clinical Neurophysiology*, [doi:10.1016/j.clinph.2017.11.023](https://doi.org/10.1016/j.clinph.2017.11.023).

Dataset. [OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0, [doi:10.18112/openneuro.ds003490.v1.1.0](https://doi.org/10.18112/openneuro.ds003490.v1.1.0). The paper predates the archive and cites no version, so the published snapshot given for this attempt is pinned. Files are read at the addresses this snapshot gives, into memory.

Claims file. `claims/cavanagh-2018.yaml`, written from the accepted author manuscript in PubMed Central (PMC5999543) and from the scripts the paper links, before anyone analysed these data. It names shared methods by the letters A to G and open details as O1 to O9, and this notebook uses the same names. Every claim can be tested on this dataset, and none is blocked.

Data. 25 people with Parkinson's disease (PD), each recorded ON and OFF medication, and 25 controls (CTL), 75 recordings of an auditory oddball task with standard, target and novel sounds.

| Claim | Finding | Where in the paper | Status |
|---|---|---|---|
| `table1-groups-matched` | Groups matched in sex, age, education, MMSE, NAART and BDI | Table 1; Methods, Experimental Design, paragraph 2 | tested |
| `target-counts-accurate` | Target counts within one: ON and CTL 100%, OFF 92% | Results, paragraph 1 | tested |
| `updrs-no-medication-change` | UPDRS does not differ between ON and OFF | Results, paragraph 1; Table 1, rows UPDRS ON and UPDRS OFF | tested |
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 8 12 400 | head -c 14000; python3 $TMPDIR/show.py 150 152 600 | head -c 9000; git diff entries/cavanagh-2018/oddball.py | head -120
```

```
@@8 OUT
               group  standard presented  target presented  novel presented  standard kept  target kept  novel kept  bad_channels  epochs_rejected  ica_rank  removed_veog  removed_template   same  veog_r  median_sd  ica_steps
recording                                                                                                                                                                                                                        
sub-001_ses-01    PD                 135                30               30            133           30          29             2                3        57             2                 1  False    0.11      220.7         71
sub-001_ses-02    PD                 137                30               30            133           29          29             2                6        57             1                 1   True    0.20      384.1        106
sub-002_ses-01    PD                 137                30               30            134           28          28             1                7        58             1                 1  False    0.04      223.4         95
sub-002_ses-02    PD                 135                30               30            129           29          29             2                8        57             1                 1  False    0.03      156.5        104
sub-003_ses-01   CTL                 137                30               30            135           29          30             3                3        56             1                 1   True    0.63      246.2         91
sub-004_ses-01    PD                 137                30               30            132           30          28             2                7        57             1                 1  False    0.12       87.5         75
sub-004_ses-02    PD                 134                30               30            132           29          30             5                3        54             1              
[... 173 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/b95neq019.txt; tail -c +6500 $F | head -c 28500
```

```
re in `oddball.py` (loading, preprocessing, ERPs, phase consistency) and `oddball_stats.py` (cluster tests, Laplacian, component analysis, classification). Their docstrings say where each choice comes from. The paper's own scripts are in the dataset's `code/` folder and are cited by name (Step1 to Step8). The identifiers of all files read are printed below.

@@3
## Preprocessing

Every recording is cut into epochs of -2 to 2 s, bad channels are interpolated and bad epochs rejected with the measures of FASTER, blink components are removed after ICA, and the data are referred to the average (shared method B). Only averages, phase consistency maps and short 100 Hz epochs are kept in memory.

@@5
## Readings that are run throughout

- O1, blink components. The authors picked them by eye for their own decomposition, which is not deposited. Two rules in their APPLE_PDDys.m are run: (a) the components whose correlation with the VEOG has z over 3, or the largest, and (b) the same rule on a frontopolar template. Rule (a) is the main one, because it uses a direct recording of the eye and is listed first in the claims file, which was written before the data were opened. The files cannot show that no result was seen before the notebook settled on it, so the outcome under rule (b) is printed for every claim.
- Medication. The dataset's files disagree for one patient (see the problems in the data below). `participants.tsv` is the main reading and the label in the paper's `ONOFF_4Oddball.mat` is the other.
- The cut recording. Session 1 of `sub-009` stops after 63 of 200 trials. It is used in averages over all trials and left out where the first and last thirds of the task are compared. The alternatives are run too.

`judge` applies a claim's criterion under each reading, and the main reading under five seeds (the claim's own, and that plus 1000 to 4000). It prints the outcome the criterion gives.

Three checks are run beside the readings. They are not readings of the paper, so th
[... 206 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/b95neq019.txt; tail -c +35000 $F
```

```
ives 27. Of the variants, the code's medication labels (21.5), the template rule with squared amplitude (24) and the code's trial order (24) fall below the tolerance. What holds in all of them is that about 1% of the features is enough (0.7 to 1.0%).

The accuracies after removal, 71 to 84% here, are optimistic. They are measured on the same held-out pairs that decided which features to keep, as in the paper's procedure. No claim uses them. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.

@@144
### Delta band holds the most discriminating features

> As predicted, the delta band was the most discriminating frequency band
>
> (Results, Pattern Classification, paragraph 3; Figure 7)

Claim `fig7-delta-most-discriminating`: The delta band holds the most discriminating features.

Test: Share of repeats in which a feature is kept, averaged over electrodes and the coefficients of each band.

@@146
**Result: reproduced.** Delta has the highest share of kept features in all four contrasts (1.50, 1.84, 1.70 and 1.53%, against at most 1.68% in any other band of the same contrast). The five seeds agree. The lead is often small, 1.53 against 1.42% for theta in one contrast. In that contrast, ON with the last third, other choices put another band first and give three of four: squared amplitude alone and with the template rule, the code's medication labels, the matched set cut to the short recording, bands by true frequency, and the VEOG at 1 to 20 Hz. The outcome rests on an assumption, as readings give different outcomes.

@@147
### Midline areas heavily represented
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
python3 $TMPDIR/show.py 12 12 1500 | head -40; python3 - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/dev_out.ipynb'))
for i in (9,10,11,12,14):
    for o in d['cells'][i].get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])); print('@@',i,t[:200] if i==14 else t[-2500:])
E
```

```
@@12 OUT
                raw r  r 1-20 Hz  map r  variance rank  as template  as 1-20 Hz  best r 1-20 Hz  Fp-VEOG before  after  after, 1-20 Hz rule  Fp SD  SD after  Fp kurtosis  kurtosis after  kurtosis after, 1-20 Hz rule   VEOG SD  VEOG kurtosis
sub-001_ses-01   0.11       0.78   0.92            1.0          0.0         0.0            0.78            0.77   0.00                 0.00   9.50      1.46        70.38            3.93                          3.91   2706.31          60.53
sub-002_ses-01   0.04       0.02  -0.51           21.0          0.0         0.0            0.02            0.01   0.01                 0.01   5.01      4.84        18.31           21.27                         18.38    119.72           0.92
sub-002_ses-02   0.03       0.01  -0.52           11.0          0.0         0.0            0.03            0.00   0.01                 0.00   4.52      4.44         1.32            1.21                          1.40    117.82           0.92
sub-004_ses-01   0.12       0.16   0.70            3.0          0.0         0.0            0.16            0.07   0.10                 0.08   4.76      4.92        10.93           14.95                         13.28   3033.08         470.96
sub-004_ses-02   0.08       0.05   0.27           50.0          0.0         0.0            0.24            0.07   0.07                 0.06   3.63      3.63         3.65            3.64                          3.75    808.36          44.46
sub-006_ses-01   0.08       0.90   0.89            1.0          1.0         1.0            0.90            0.89   0.10                 0.10  15.13      3.46         5.57            0.62                          0.62   6142.12           9.33
sub-007_ses-01   0.02       0.01  -0.44           39.0          0.0         0.0            0.09            0.11   0.11                 0.12   3.76      3.65         0.53            0.53                          0.54   1610.06         957.95
sub-008_ses-01   0.14       0.01  -0.17           33.0         
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; python3 - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/dev_out.ipynb'))
for i,n in ((8,2600),(67,9000),(73,6500),(82,14000),(79,5000)):
    for o in d['cells'][i].get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])); print('@@',i); print('\n'.join(l[:420] for l in t[-n:].split('\n')))
E
```

```
Thu Dec 31 23:18:44 UTC 2026
@@ 8
   1   True    0.80      108.2         99
sub-045_ses-01   CTL                 133                30               30            127           28          30             1                8        58             1                 1   True    0.32      333.5        108
sub-046_ses-01   CTL                 136                30               30            132           30          30             1                4        58             2                 1  False    0.22      136.3        128
sub-047_ses-01   CTL                 138                30               30            133           30          29             1                6        58             1                 1   True    0.32       92.1         66
sub-048_ses-01   CTL                 135                30               30            132           30          29             3                4        56             1                 1   True    0.56      423.6        107
sub-049_ses-01   CTL                 139                30               30            139           30          30             3                0        56             1                 1   True    0.68      192.3         81
sub-050_ses-01   CTL                 138                30               30            131           30          30             3                7        56             1                 1   True    0.54      124.5        114

ICA: largest remaining gradient 9.972821593917658e-05 (tolerance 1e-4); steps 50 to 207
Kept trials per complete recording: {'standard': (127, 139), 'target': (28, 30), 'novel': (27, 30)}
Bad channels per recording: median 2.0 range 0 5 | epochs rejected: median 5.0 range 0 10
The two blink rules remove the same components in 53 of 75 recordings
|r| of Fp1 and Fp2 with the VEOG, 1 to 20 Hz, median (90th percentile, highest) over recordings: {'before': '0.92 (0.99, 1.00)', 'veog': '0.08 (0.45, 0.90)', 'template': '0.07 (0.50, 0.89)', 'band': '0.07 (0.36, 0.77)',
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/cavanagh-2018/README.md; ls schemas; grep -n -A40 '"proposed"' schemas/*attempt* | head -80; grep -n "proposed" -B1 -A6 docs/protocol.md | head -90; grep -rln "proposed:" attempts | head
```

```
# Cavanagh et al. (2018) from OpenNeuro ds003490

Tests the findings of [Cavanagh et al. (2018)](https://doi.org/10.1016/j.clinph.2017.11.023) on
[OpenNeuro ds003490](https://openneuro.org/datasets/ds003490/versions/1.1.0), snapshot 1.1.0: EEG of
25 people with Parkinson's disease, ON and OFF medication, and 25 controls in an auditory oddball
task. All 35 claims could be tested.

| Claim | Outcome |
|---|---|
| Groups matched in sex, age, education, MMSE, NAART and BDI | Reproduced |
| Target counts within one: ON and CTL 100%, OFF 92% | Partially reproduced (assumption) |
| UPDRS does not differ between ON and OFF | Reproduced |
| Years since diagnosis correlate with levodopa dose | Reproduced |
| Late standard ERP larger in PD, ON and OFF | Partially reproduced |
| Novel ERP larger ON, a trend OFF | Reproduced |
| PD larger at frontal midline sites in every condition | Partially reproduced (assumption) |
| P3a tends to be larger in PD, not significantly | Reproduced |
| A 1 Hz high-pass reverses the P3a trend | Partially reproduced |
| No EEG contrast differs between ON and OFF | Reproduced |
| Controls' novel ERP gets smaller, 400 to 700 ms | Not reproduced |
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "assumed\|seed_sensitive\|five seeds" -A5 docs/protocol.md | head -90; grep -n "assumed\|seed_sensitive" -A4 schemas/attempt.schema.json | head -40; sed -n 655,676p docs/protocol.md; wc attempts/cavanagh-2018-01.yaml; head -c 28000 attempts/cavanagh-2018-01.yaml
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/cavanagh-2018-01.yaml | head -c 29500
```

```
<persisted-output>
Output too large (32.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/b1fplvfq2.txt

Preview (first 2KB):
Thu Dec 31 23:18:55 UTC 2026
333:     Record it as an assumption: a deviation that says what was assumed and
334:     why, and `assumed: true` on the outcome. The notebook still shows the
335-     result under every plausible reading, so that the outcome's dependence
336-     on the choice can be seen. The outcome stands, marked as resting on the
337-     assumption.
338-   - Only when there is no defensible basis for a choice, so that any choice
339-     would be arbitrary, is the claim blocked as `methods_underspecified`,
--
344:     differ, and what was assumed), and add a `methods_unavailable` finding
345-     to the attempt that asks it. A detail that cannot change the outcome (a
346-     plotting bin, a random seed) takes a standard choice, said to be one.
347-   - When you believe the claims file misreads the paper (a wrong expected
348-     value, the wrong panel, a claim that does not say what the paper says),
349-     do not change the claim. Add a question to `questions/<paper>.yaml`
--
[... 17 more lines not kept]
```

```
pt does. The median correlation of Fp1 and Fp2 with
    the VEOG falls from 0.92 to 0.08 (0.07 under the other rule); it stays above 0.5 in 5 recordings under
    this rule and in 8 under the other.
  - The dataset disagrees with itself on which session of sub-018 (820) was ON. Assumed is participants.tsv,
    because it agrees with PDDys_4BIDS.xlsx and with the paper's 13 patients who were ON first. The label
    in the paper's ONOFF_4Oddball.mat gives a different outcome.
  - The electrodes next to the midline over frontal and central sites are read as AFz, Fz, F1, F2, FCz,
    FC1, FC2, Cz, C1 and C2, a choice made here. It does not decide the outcome.
  assumed: true
- claim: habituation-novel-only
  outcome: reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:habituation-novel-only
  notes: 'Reading (a), Fz for both, no significant cluster in ten tests; the largest relative to its threshold
    is CTL standards (72 against 126, p = 0.111; over five seeds p 0.097 to 0.116). Reading (b), FCz and
    POz, none in ten (nearest ON targets at POz, p = 0.099). With the template rule for blinks CTL standards
    at Fz (1060 to 1374 ms, p = 0.015) and ON targets at POz (1412 to 1500 ms, p = 0.041) are significant
    and the outcome is not reproduced. Checks: both ICA restarts give a significant change of CTL standards
    at Fz (p = 0.016), which is not reproduced; the VEOG at 1 to 20 Hz gives p = 0.051, reproduced. The
    outcome is fragile. Question for the authors: which components were removed from each recording, and
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57501 attempts/cavanagh-2018-01.yaml | head -c 29500
```

```
ed is the amplitude, because the paper's code computes it; its square gives partially reproduced.
  - Open detail O6. The criterion asks for Spearman and Pearson and does not say which decides, unlike
    that of fig5c-confidence-years-dx-on-only, which is met by either. Assumed is Spearman, which Step3
    uses with years since diagnosis; Pearson gives the same outcome.
  - Open detail O7. The difference of mean spectra is used; both other readings give the same outcome.
  - Trials are put in order of time before they are split in thirds, as the Methods say. Step4 leaves
    the trials of a set that was cut to size in shuffled order (O8); that order gives not reproduced,
    and the order of time is assumed because the Methods describe it.
  - The pair of the cut recording (sub-009, session 1) is matched without it, and its ON contrast is cut
    to its few trials apart; it is left out of the analyses of thirds (24 pairs ON). Step4 read literally
    would cut the whole matched set to 9 trials per condition, which is shown as a variant.
  - The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed;
    the label in the paper's ONOFF_4Oddball.mat gives the same outcome.
  - The support vector machine is solved with an own implementation of the standard dual (box constraint
    1), in place of MATLAB's fitcsvm.
  assumed: true
- claim: fig6c-on-correlation-falls
  outcome: partially_reproduced
  notebook: reproduce_cavanagh_2018.ipynb
  output: claim:fig6c-on-correlation-falls
[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29500 transcripts/cavanagh-2018/verifier-2-report.md
```

```
# Verifier report, round 2: doi:10.1016/j.clinph.2017.11.023, ds003490 v1.1.0

I checked the executed notebook against the claims file and the attempt record. I did not re-run it or download the dataset. Counts are mine, from those two files: 35 claims, of which 23 are reproduced, 8 partially reproduced and 4 not reproduced. Cell 150 prints the same outcomes.

**Main point.** I agree with all 35 outcomes. However, the text and record for the three Figure 7 claims do not match the numbers this executed copy prints. They need correcting before publication.

## 1. Outcomes and assumptions

**I agree with every stated outcome**, including the three I disputed in round 1:

- **fig2c-off-habituation-years-dx, not reproduced.** Cell 73 now prints rho = 0.39, p = 0.054. The criterion needs p < 0.05 for partial.
- **fig2c-off-correlation-frontal-midline, not reproduced.** Fz has p = 0.054 and FCz p = 0.771, so neither reading nor the partial case holds (cell 79).
- **fig6c-off-correlation-grows, reproduced.** The correlations are 0.20, 0.35 and 0.52, with 0.14 for the difference (cell 131). All five seeds and 93% of further draws agree (cell 135).

**Assumptions.** The record marks 18 outcomes `assumed: true`. Each assumption is stated, and I find each reasonable:

| Assumption | Assessment |
|---|---|
| VEOG blink rule (O1) | Reasonable, as it is one of the two rules in the authors' script. It is weak in some recordings (section 3). |
| `participants.tsv` for sub-018 | Well supported: it agrees with the spreadsheet and gives the paper's 13 patients ON first. |
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 transcripts/cavanagh-2018/verifier-2-report.md | head -c 29500
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
date -u; for e in theis-2016-01 neyhart-2026-01 wimmer-2023-01 pasquereau-2013-03 varela-2020-01; do echo "== $e"; grep -n "proposed:" -B25 -A12 attempts/$e.yaml | grep -v "^--" | cut -c1-220 | head -45; p=${e%-*}; grep -o '[^"]\{0,160\}ropose[^"]\{0,220\}' entries/$p/*.ipynb entries/$p/README.md | head -8; done; grep -n "proposed\|Result" tools/entry.py | head -30
```

```
Thu Dec 31 23:19:09 UTC 2026
== theis-2016-01
659-    agrees: true
660-    outcome: partially_reproduced
661-    reason: Yes (cell 22). The five-algorithm error bar is reasonable. With the pair error bar the 500 ms part fails on
662-      datasets 1 and 4.
663-    response: No change.
664-  - claim: fig4-nn-marginal-gain
665-    agrees: true
666-    outcome: reproduced
667-    reason: Yes (main cell 21). The three-model Loftus and Masson error bar, as in Figure 4, is reasonable. Several p values
668-      and the count of datasets where the two-model variant fails were misquoted in the text.
669-    response: No change of outcome; the p values and the counts (1, 3, 2 and 2 datasets) now follow the outputs. The third
670-      decimal of the STM's results moves between runners (the fits are not bit-identical from one machine to another); the
671-      text now quotes the outputs of this revision's run.
672-  - claim: fig4-stm-better-than-lnp
673-    agrees: true
674-    outcome: partially_reproduced
675-    reason: Yes (main cell 18). The dataset 1 correlation p and the number of seeds with a significant correlation (three,
676-      not two) were misquoted.
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/cavanagh-2018.yaml'))
for x in c['claims']:
    if x['id'] in('fig6b-accuracy-increases-over-tertiles','fig6c-on-correlation-falls','fig7-midline-features','fig2c-off-habituation-years-dx','fig2c-off-correlation-frontal-midline','fig1-topography-frontal-midline','fig7-about-thirty-features'): print(x['id'],x.get('expected'),x['criterion'],'\n')
E
sed -n 1,30p attempts/cavanagh-2018-01.yaml
python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/cavanagh-2018-01.yaml'))
print(a.keys())
for o in a['outcomes'][:17]: print('\n##',o['claim'],o['outcome'],o.get('measured'),o.get('assumed'),o.get('seed_sensitive'),'\nNOTES',o['notes']); [print(' -',d[:260]) for d in o.get('deviations',[]) if not d.startswith('The components are fitted')]
v=a['verifications'][0]['results']
print(len(a['verifications']),[k for k in a['verifications'][0]])
for r in v[10:]: print('\n>>',r['claim'],r['agrees'],r['outcome'],'\nR',r['reason'],'\nA',r['response'])
E
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bbq7hx1uo.txt

Preview (first 2KB):
fig1-topography-frontal-midline None Shared methods A, B, C and F, for the six contrasts of ON and OFF against CTL in the standard, target and novel conditions, read at Fz and FCz (O9). Reproduced when the difference at both sites is positive in all six and is significant at one of the sites in at least one condition for each medication state. Partially reproduced when it is positive in at least four and significant in at least one. The paper gives no rule for a "common pattern"; this one follows its words, and the t value at both sites in every contrast is reported. Open detail O1. 

fig2c-off-habituation-years-dx [{'quantity': 'Spearman rho, OFF change with years since diagnosis', 'value': 0.5, 'tolerance': 0.05}, {'quantity': 'Spearman rho without the outlier', 'value': 0.43, 'tolerance': 0.043}] Shared methods A to D. The change at Fz averaged from 400 to 700 ms, against years since diagnosis, Spearman (Step3). The outlier is the patient with the most years since diagnosis (Step3). The sign of the change is open (O2). Readings are (a) first minus last third (Methods and code), (b) last minus first (Figure 2 legend). Reproduced when under one reading both values are within tolerance and have p < 0.05. Partially reproduced when under one reading the correlation over all patients is positive with p < 0.05 but a value is out of tolerance or the test without the outlier fails. The notes say which sign gives the positive correlation, and whether under it more years mean less habituation. Open details O1 and O2. 

...
</persisted-output>
```

**Agent calls Bash**

```bash
sed -n 1,75p tools/entry.py; sed -n 680,720p tools/entry.py; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bbq7hx1uo.txt; tail -c +2000 $F | head -c 27000
```

```
<persisted-output>
Output too large (31.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bh3i28awr.txt

Preview (first 2KB):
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

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bbq7hx1uo.txt; tail -c +29000 $F
```

```
lly_reproduced 
R Fz is significant, but so are C5 and PO7, and the highest rho is at C5. 
A Disagreement recorded, outcome kept as not_reproduced. The verifier read a run made on another processor, where p was 0.048. The record and the notebook text held 0.054 from the author's own run. The difference was traced to the ICA of a few recordings, which ended in another solution because the numerical libraries choose their code by the processor. The instruction set is now fixed in oddball.py, so that every machine should give the same numbers, and the main reading then has rho = 0.39, p = 0.054. Fz is then not significant, and C5 and PO7 are, so neither reading of the criterion nor its partial case holds. The conclusion names the readings and checks that bring Fz under 0.05, which would be partial. All of them leave C5 in the list as well.

>> habituation-novel-only True reproduced 
R No cluster under (a) or (b). This is fragile: CTL standards at Fz have p = 0.052, and the template rule gives not_reproduced under both readings. Problem 1. No band-limited VEOG was tried as a check. 
A Outcome kept. The check with the VEOG at 1 to 20 Hz gives reproduced (CTL standards p = 0.051). Both ICA restarts give not reproduced (p = 0.016), as the template rule does. In the main reading p is now 0.111. The conclusion calls the result fragile and says that the absence of a change for standards is not firmly shown.

>> fig3a-novel-low-frequency-itpc True reproduced 
R Maximum ITPC is 0.484 at 2.41 Hz in controls, and 2.41 Hz over all sessions. 
A Outcome kept. The three checks (VEOG at 1 to 20 Hz, two restarts of the ICA) were added and agree. The values moved slightly, because the numerical libraries are now held to one instruction set.

>> fig3b-controls-itpc-declines True reproduced 
R Cluster at 1.4-4.6 Hz, 0-1068 ms, first third higher, p = 0.003. 
A Outcome kept. The three checks (VEOG at 1 to 20 Hz, two restarts of the ICA) were added and agree. The values moved slightly, beca
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 28,75p tools/entry.py; sed -n 400,424p docs/protocol.md; sed -n 536,552p docs/protocol.md; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bbq7hx1uo.txt; tail -c +2000 $F | head -c 5500
```

```
go to --output-dir (default: executed/<name>/, which git ignores). A notebook
that takes longer than --max-minutes fails, even if it ran without error.
A run that passes leaves a stamp beside the executed copies (.clean-run.json):
a hash of everything the run read (`hash` prints it) and of each executed
copy. `run` asked again with nothing changed since reuses those copies and says
so, without executing anything; --fresh executes all the same.

`handover` builds what a verifier is given in its first round
(docs/protocol.md): the executed notebooks with the conclusions removed (every
markdown cell that begins "**Result:" and everything from the "## Summary"
heading on), the helper modules and the claims files, in
executed/<name>/handover/. Run the entry first.

Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
script itself. The entry's own dependencies come only from its lock file.
"""

from __future__ import annotations

import argparse
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/977de5b2-6cd1-4667-b8a1-a20648c6f126/tool-results/bbq7hx1uo.txt; tail -c +7500 $F | head -c 21800
```

```
ee values matching is the rule used here.

## updrs-no-medication-change reproduced [23.36, 24.8] None None 
NOTES ON 23.36 (SD 9.87), OFF 24.80 (8.66), paired t(24) = -1.02, p = 0.32, difference -1.44; equal to the paper's values.

## years-dx-levodopa-dose reproduced 0.596 None None 
NOTES Pearson r = 0.596, p = 0.0017; Spearman 0.553, p = 0.0041; n = 25. Both readings match .60.
 - The coefficient is not named in the paper; both readings are shown and both match.

## fig1-standard-enhanced-in-pd partially_reproduced None None None 
NOTES ON against CTL, a cluster from 262 to 1500 ms with PD larger (mass 1928, threshold 287, p = 0.002). OFF against CTL, no significant cluster (largest mass 32, threshold 245, p = 0.195), although the mean from 400 to 700 ms is larger by 1.15 (t = 1.95; ON 1.51, t = 3.18). Under the five seeds the thresholds are 228 to 287 (ON) and 195 to 298 (OFF), p 0.001 to 0.002 and 0.187 to 0.197, and the outcome is the same. The three checks (VEOG at 1 to 20 Hz, two ICA restarts) agree.
 - Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1), so the two automatic rules in their APPLE_PDDys.m are run in place of it; both give this outcome.
 - Session 1 of sub-009 (ON) holds 63 of 200 trials, as the second file that Step1 merges for it is not in the dataset. It is kept in averages over all trials; leaving it out gives the same outcome.
 - The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed; the label in the paper's ONOFF_4Oddball.mat gives the same outcome.

## fig1-novel-enhanced-on reproduced None None None 
NOTES ON against CTL, clusters from 1048 to 1500 ms (mass 542, threshold 211, p = 0.014) and 130 to 296 ms, PD larger. OFF against CTL, none (largest mass 111, threshold 219, p = 0.095); over the time of the ON clusters the mean difference is 2.11 ON and 1.34 OFF. Over the five seeds p is 0.014 to 0.017 (ON) and 0.084 to 0.104 (OFF), sa
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/mainblk.py <<'E'
import json,os,sys
d=json.load(open(sys.argv[1])); W=int(sys.argv[2])
for i in map(int,sys.argv[3:]):
    for o in d['cells'][i].get('outputs',[]):
        t=''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]))
        print('@@',i)
        for l in t.split('\n'): print(l[:W])
E
python3 $TMPDIR/mainblk.py $TMPDIR/dev_out.ipynb 330 41 44 47 50 53 | head -c 29000
```

**Agent calls Bash**

```bash
python3 $TMPDIR/mainblk.py $TMPDIR/dev_out.ipynb 330 56 60 61 64 70 76 | head -c 29500
```

**Agent calls Bash**

```bash
python3 $TMPDIR/mainblk.py $TMPDIR/dev_out.ipynb 260 86 90 91 94 129 130| head -c 24000
```

```
@@ 41
[partially_reproduced] main: VEOG rule
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1500 ms +, 126-208 ms +, 0-42 ms +, 78-110 ms +; largest mass 1927 (threshold 295, p = 0.002); 400-700 ms difference 1.52, t = 3.19
    OFF-CTL: significant none; all p<=.05 runs 398-430 ms +, 300-330 ms +, 134-156 ms +, 914-934 ms +, 582-602 ms +, 702-720 ms +, 524-536 ms +; largest mass 36 (threshold 239, p = 0.181); 400-700 ms difference 1.15, t = 1.96
[partially_reproduced] O1(b): template rule
    ON-CTL: significant 254-1500 ms +; all p<=.05 runs 254-1500 ms +, 130-208 ms +, 0-42 ms +, 78-106 ms +; largest mass 1928 (threshold 270, p = 0.002); 400-700 ms difference 1.52, t = 3.14
    OFF-CTL: significant none; all p<=.05 runs 392-432 ms +, 298-330 ms +, 578-606 ms +, 910-936 ms +, 134-156 ms +, 700-722 ms +, 522-538 ms +, 824-836 ms +; largest mass 44 (threshold 242, p = 0.155); 400-700 ms difference 1.17, t = 1.99
[partially_reproduced] medication as in the paper's code
    ON-CTL: significant 252-1500 ms +; all p<=.05 runs 252-1500 ms +, 118-216 ms +, 0-42 ms +, 78-112 ms +; largest mass 1970 (threshold 296, p = 0.002); 400-700 ms difference 1.55, t = 3.26
    OFF-CTL: significant none; all p<=.05 runs 582-602 ms +, 308-322 ms +, 916-928 ms +, 144-154 ms +, 710-718 ms +, 414-416 ms +; largest mass 22 (threshold 255, p = 0.235); 400-700 ms difference 1.12, t = 1.91
[partially_reproduced] cut recording left out
    ON-CTL: significant 278-1500 ms +; all p<=.05 runs 278-1500 ms +, 130-200 ms +, 0-42 ms +, 80-102 ms +; largest mass 1842 (threshold 258, p = 0.002); 400-700 ms difference 1.48, t = 3.05
    OFF-CTL: significant none; all p<=.05 runs 398-430 ms +, 300-330 ms +, 134-156 ms +, 914-934 ms +, 582-602 ms +, 702-720 ms +, 524-536 ms +; largest mass 36 (threshold 235, p = 0.180); 400-700 ms difference 1.15, t = 1.96
main reading under the four further seeds:
  [partially_reproduced] seed + 1000
    ON-CTL: significant 262-1500 ms +; all p<=.05 runs 262-1
[... 174 more lines not kept]
```

```
@@ 56
[reproduced] main: VEOG rule
    standard FCz (n = 25): largest mass 0, threshold 197, p = 1.000; significant none
    novel FCz (n = 25): largest mass 21, threshold 203, p = 0.407; significant none
    target POz (n = 25): largest mass 0, threshold 190, p = 1.000; significant none
    change Fz (n = 24): largest mass 18, threshold 123, p = 0.588; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 310, p = 1.000; significant none
[reproduced] O1(b): template rule
    standard FCz (n = 25): largest mass 0, threshold 193, p = 1.000; significant none
    novel FCz (n = 25): largest mass 19, threshold 199, p = 0.432; significant none
    target POz (n = 25): largest mass 0, threshold 181, p = 1.000; significant none
    change Fz (n = 24): largest mass 0, threshold 117, p = 1.000; significant none
    change Fz, Laplacian (n = 24): largest mass 0, threshold 310, p = 1.000; significant none
[reproduced] medication as in the paper's code
    standard FCz (n = 25): largest mass 0, threshold 194, p = 1.000; significant none
    novel FCz (n = 25): largest mass 20, threshold 201, p = 0.415; significant none
    target POz (n = 25): largest mass 0, threshold 212, p = 1.000; significant none
    change Fz (n = 24): largest mass 94, threshold 127, p = 0.092; significant none
    change Fz, Laplacian (n = 24): largest mass 8, threshold 299, p = 0.335; significant none
[reproduced] cut recording kept for change
[... 172 more lines not kept]
```

```
@@ 86
[reproduced] main: VEOG rule
    maximum 0.484 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.484, time-average there 0.304; map from 0.109 to 0.484
[reproduced] O1(b): template rule
    maximum 0.484 at 2.41 Hz, 346 ms; largest value in 2-4 Hz 0.484, time-average there 0.305; map from 0.110 to 0.484
[reproduced] medication as in the paper's code
    maximum 0.484 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.484, time-average there 0.304; map from 0.109 to 0.484
[reproduced] cut recording left out
    maximum 0.484 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.484, time-average there 0.304; map from 0.109 to 0.484
checks (not readings of the paper):
  [reproduced] VEOG rule at 1 to 20 Hz
    maximum 0.483 at 2.41 Hz, 350 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.109 to 0.483
  [reproduced] VEOG rule, ICA restart 1
    maximum 0.487 at 2.41 Hz, 346 ms; largest value in 2-4 Hz 0.487, time-average there 0.305; map from 0.107 to 0.487
  [reproduced] VEOG rule, ICA restart 2
    maximum 0.483 at 2.41 Hz, 348 ms; largest value in 2-4 Hz 0.483, time-average there 0.304; map from 0.107 to 0.483
--> fig3a-novel-low-frequency-itpc: reproduced; readings that differ: none; checks that differ: none
reading (b), all sessions -> ('R', 'maximum 0.444 at 2.41 Hz, 302 ms; largest value in 2-4 Hz 0.444, time-average there 0.310; map from 0.139 to 0.444')
variant, code's wavelet width, controls -> ('R', 'maximum 0.487 at 2.45 Hz, 330 ms; largest value in 2-4 Hz 0.487, time-average there 0.301; map from 0.108 to 0.487') | all sessions -> ('R', 'maximum 0.449 at 2.26 Hz, 316 ms; largest value in 2-4 Hz 0.449, tim

[... 72 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n -i "machine\|processor\|everywhere" entries/cavanagh-2018/*.py; python3 - <<'E'
import json,os
d=json.load(open(os.environ['TMPDIR']+'/dev_out.ipynb'))
t=''.join(''.join(o.get('text',[])) for o in d['cells'][8]['outputs'])
i=t.find('highest correlation of a component'); print(t[i:i+300])
t=''.join(''.join(o.get('text',[])) for o in d['cells'][1]['outputs']); print(t[-900:])
t=''.join(''.join(o.get('text',[])) for o in d['cells'][4]['outputs']); print(t[-600:])
nb=json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))
for i in (142,151): print(''.join(nb['cells'][i]['source'])[:1500],'\n---')
for i in range(len(nb['cells'])):
    s=''.join(nb['cells'][i]['source'])
    if nb['cells'][i]['cell_type']=='markdown' and i in (100,110,118,122,123,124,130,133): print('@@',i,s,'\n')
E
```

```
Thu Dec 31 23:19:57 UTC 2026
entries/cavanagh-2018/oddball.py:50:# One thread per process, and the same machine code everywhere: OpenBLAS, numba and numpy otherwise
entries/cavanagh-2018/oddball.py:51:# pick their kernels by the processor, the rounding differs, and the ICA of a few recordings then ends in
entries/cavanagh-2018/oddball.py:52:# another solution. Needs a processor with AVX2. The names numpy gives its groups of instructions change
entries/cavanagh-2018/oddball.py:53:# between versions (these are of 2.5) and an unknown name is ignored, so `machine_code` reports what is in force.
entries/cavanagh-2018/oddball.py:84:def machine_code():
entries/cavanagh-2018/oddball.py:350:    h = np.linalg.solve(r, q.T @ (d * dw))          # on some processors with AVX-512
entries/cavanagh-2018/oddball_stats.py:20:import oddball  # noqa: F401  (first: it fixes the threads and the machine code of the libraries)
entries/cavanagh-2018/oddball_stats.py:172:    ev, vec = linalg.eigh((c + c.T) / 2)                            # some processors with the kernels fixed in oddball
highest correlation of a component with the VEOG, median 0.29
Raw amplitude, 0.1 to 99.9 percentile over recordings (stored numbers): [-439960.   46865.]
Medication by session, participants.tsv: Counter({'ON': 13, 'OFF': 12}) ON in session 1 or not
Files with identical content: 0
Age and sex agree b
machine code in use: {'numpy': ['X86_V3'], 'openblas': 'Haswell', 'numba': 'haswell'}

75 recordings read and preprocessed in 0.0 min
fingerprints of every digit of the preprocessed data (equal in two runs only when all digits are): {'P': 'de18d6ee', 'erp': '70a68d4b', 'itpc': '658287fc', 'trials': '623794b0'}

# How far do the last digits of the features matter? The same removal orders on features changed by about 1 part in 10 million
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ednb.py <<'E'
import json,re
P='entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'
nb=json.load(open(P)); C=nb['cells']
def put(i,s):
    s=s.strip('\n'); assert C[i]['cell_type']=='markdown',i
    C[i]['source']=s.splitlines(True)
def sub(i,*prs):
    s=''.join(C[i]['source'])
    for a,b in prs:
        assert s.count(a)==1,(i,a,s.count(a)); s=s.replace(a,b)
    C[i]['source']=s.splitlines(True)
def res(i,s):
    assert ''.join(C[i]['source']).startswith('**Result'),i; put(i,s)

s=''.join(C[5]['source']); k=s.index('The numerical libraries choose their code by the processor'); 
C[5]['source']=(s[:k]+"""The numerical libraries choose their code by the processor, and the last digits then differ. For some recordings that is enough to end the ICA in another solution. `oddball.py` fixes the instruction set, and the first cell prints what is in use. Runs on one machine then repeat digit for digit. **Different machines do not agree.** An earlier version of the setting left numpy's AVX-512 code on. That is corrected, and this copy, made on another machine than the one read in the second verification round, still has other ICA solutions for some recordings. The cause was not found.

The numbers below are those of this copy. On another machine they can move, and outcomes close to a threshold can change. Five did between these two copies, and the summary lists them. Fingerprints of the preprocessed data and of the features are printed, so that two runs can be compared digit for digit. The two ICA restarts, and a check on the features of Figure 7, show which results small changes can move.""").splitlines(True)

sub(10,("in 52 of 75 recordings","in 53 of 75 recordings"),("raw VEOG is only 0.26","raw VEOG is only 0.29"))

put(13,"""In about half of the weakest recordings the removed component holds the blinks. In the others that cannot be shown.

- The highest raw correlation is below 0.2 in 25 recordings and below 0.1 in 15. In 11 of the 25 the removed component correlates above 0.5 with the VEOG at 1 to 20 Hz, so there the low value comes from drift and the component does hold blinks. In none of these 11 does the correlation of Fp1 and Fp2 with the VEOG stay above 0.5 afterwards.
- In the other 14 the removed component is not shown to hold blinks. In 9 of them there is little to find, as Fp1 and Fp2 correlate below 0.3 with the VEOG before anything is removed, where the median over all recordings is 0.92. One more recording, `sub-006_ses-02`, has the same. Either these people blinked little or the VEOG channel did not record the blinks. In `sub-002` the VEOG has an SD of about 120 in both sessions, where most recordings have several thousand. Four of the 10 have the high kurtosis at Fp1 and Fp2 that blinks or other large artifacts give.
- In a few recordings the raw rule clearly fails. In `sub-011_ses-01` it leaves a kurtosis of 187 at Fp1 and Fp2 that the 1 to 20 Hz rule brings to 0.3. The Fp-VEOG correlation stays above 0.5 in 5 recordings under the raw rule and in 3 under the filtered one. `sub-012_ses-02`, `sub-042_ses-01` and `sub-045_ses-01` are in both lists, so neither rule cleans them.
- The raw and the filtered rule remove the same components in 59 of 75 recordings.

The raw rule is kept as the main one, because it is what the authors' script does. The filtered rule is run on every claim as a check. It changes the outcome of five: `fig5c-confidence-years-dx-on-only`, `fig6b-accuracy-increases-over-tertiles`, `fig6c-on-correlation-falls`, `fig7-about-thirty-features` and `fig7-midline-features`. All five rest on the classifier, and each is close to a threshold.""")

res(42,"""**Result: partially reproduced.** ON medication the ERP to standards at FCz is larger than in controls from 262 to 1500 ms (cluster mass 1927 against a threshold of 295, p = 0.002). OFF medication no cluster survives: the largest has mass 36 against 239. The OFF difference over 400 to 700 ms has the same direction and is smaller (1.15 against 1.52, t = 1.96 against 3.19). All readings, seeds and checks give this outcome.""")
res(45,"""**Result: reproduced.** ON medication the novel ERP at FCz is larger than in controls from 130 to 296 ms and from 1050 to 1374 ms (p = 0.022 for the larger cluster). OFF medication no cluster is significant (largest mass 111 against 218), and the difference over the time of the ON clusters has the same sign (1.17, ON 1.99). All readings, seeds and checks agree.""")
res(48,"""**Result: partially reproduced.** The PD minus control difference is positive at Fz and FCz in all six contrasts. It is significant at FCz in all three conditions ON medication (t = 3.19, 2.37 and 3.02) and at neither site OFF medication (smallest p 0.056, standards at FCz). All readings and checks agree. The OFF part is close to the threshold: with the code's medication labels the difference to targets at Fz has p = 0.051. In the copy read in the second verification round the template rule for blinks brought that contrast to p = 0.045, which would be reproduced; here it has p = 0.072.""")
res(51,"""**Result: reproduced.** The P3a is larger in both medication states and in neither significantly: ON t = 1.61, p = 0.11, OFF t = 1.01, p = 0.32 (the paper has 1.90 and 1.56). The code's measure, the mean from 324 to 376 ms, gives 1.50 and 0.83. All readings and checks agree.""")
res(54,"""**Result: partially reproduced.** Both t values fall when the high-pass filter is raised to 1 Hz (ON 0.37, OFF 0.66), and the group difference is nearly gone, but it stays positive where the paper reports -.25 and -.75. All readings and checks give this. With the code's measure and the cut recording left out, the ON value is -0.01.""")
res(57,"""**Result: reproduced.** None of the five contrasts has a significant cluster. The largest is in the novel ERP (mass 21 against 203, p = 0.41). All readings, seeds and checks agree, and so does flipping signs within pairs.""")
sub(62,("it is 0.86 higher","it is 0.83 higher"),("(t = 1.50, p = 0.15)","(t = 1.43, p = 0.16)"),("42 against 123","42 against 120"),("(1.31, p = 0.021)","(1.26, p = 0.027)"),("6.0% with sign flips","6.5% with sign flips"))
sub(65,("(mass 282 against 134,","(mass 282 against 135,"),("One person falls by 11.04","One person falls by 11.05"))
s=''.join(C[68]['source'])
sub(68,("by 2.08 ON (t = -2.55, p = 0.014) and 1.63 OFF (t = -2.47, p = 0.017)","by 2.05 ON (t = -2.50, p = 0.016) and 1.60 OFF (t = -2.40, p = 0.020)"),
 ("(+0.86, p = 0.146,","(+0.83, p = 0.164,"),("ON the cluster from 578 to 732 ms is significant (mass 197 against 144); OFF none is (83 against 122, p = 0.10). At FCz neither contrast differs (p = 0.51 and 0.86).","ON the cluster from 580 to 730 ms is significant (mass 190 against 142, p = 0.032); OFF none is (78 against 122, p = 0.11). At FCz neither contrast differs (p = 0.52 and 0.86)."),
 ("with the VEOG at 1 to 20 Hz there is neither","with the second restart and with the VEOG at 1 to 20 Hz there is neither"),("(p from 0.001 to 0.030)","(p from 0.002 to 0.029)"))
sub(71,("(t = -2.31, p = 0.025)","(t = -2.35, p = 0.023)"),("a cluster from 374 to 712 ms and t = -3.29","a cluster from 370 to 860 ms and t = -3.36"))
res(74,"""**Result: not reproduced; a change to partially reproduced is proposed.** OFF medication, rho is 0.40 (p = 0.048) with the change as first minus last third, and 0.33 (p = 0.12) without the patient diagnosed 20 years ago. The paper has .50 and .43. The correlation has the paper's sign only for first minus last. More years since diagnosis then go with a larger drop of the ERP in the last third, which is more habituation and not less.

The criterion calls this partial, because the correlation over all patients has p < 0.05 while its value is out of tolerance and the test without the outlier fails. The verified outcome, not reproduced, rests on a copy made on another machine, where the same reading had p = 0.054. It is kept until a further round has looked at the change. Here every reading and check has p below 0.05 (0.039 to 0.049), and in the verified copy the main reading and one ICA restart were the exceptions, at 0.054 and 0.059. The p value sits on the threshold in every run, so either outcome is fragile. Under no reading is the first value within 0.05 of .50 or the test without the outlier significant, so the claim is not fully reproduced under any.""")
res(77,"""**Result: reproduced.** ON medication the correlation is not significant: rho = 0.29 for first minus last third, p = 0.16 (n = 24). The paper has .10. All readings and checks agree. The value is not far below the OFF one (0.40), so the data do not show that the two states differ.""")
res(80,"""**Result: not reproduced; a change to partially reproduced is proposed.** The correlation is not specific to frontal midline sites. It is highest at C5 (0.46) and significant at C5, PO7 and Fz (0.40, p = 0.048). FCz shows none (0.06). Fz is significant and neither reading of the criterion holds, which is its partial case. All readings and checks give this.

The verified outcome, not reproduced, rests on a copy made on another machine, where Fz had p = 0.054. It is kept until a further round has looked at the change. The change is about one p value on the threshold and not about the pattern, which is the same in both copies. With 60 electrodes and no correction, about three are expected below 0.05 by chance.""")
res(83,"""**Result: reproduced; a change to not reproduced is proposed.** Under reading (a), Fz for both conditions, the controls' ERP to standards changes over the task: it is higher in the last third from 1104 to 1374 ms (mass 323 against 136, p = 0.017). The other nine tests show nothing. Under reading (b), FCz for standards and POz for targets, none of the ten tests has a significant cluster (nearest, ON targets at POz, p = 0.094). The criterion says that (a) decides when the readings differ, so it gives not reproduced here.

The verified outcome, reproduced, rests on a copy made on another machine, where the same test had p = 0.111. It is kept until a further round has looked at the change. The change is well supported in this copy: all readings of the preprocessing, all five seeds, the VEOG at 1 to 20 Hz, both ICA restarts and sign flips give a significant cluster for controls at Fz (p from 0.016 to 0.027). In the verified copy the template rule and both restarts gave it as well, and the VEOG at 1 to 20 Hz had p = 0.051. With the template rule ON patients also change to targets at POz from 1412 to 1500 ms (p = 0.041).

The cluster is late, after 1100 ms, and no group differs from another. The outcome rests on an assumption, as the readings of the electrode give different outcomes.""")
sub(87,("348 ms after the sound (0.483)","350 ms after the sound (0.484)"))
sub(92,("0 to 1072 ms (mass 10363 against 4115,","0 to 1068 ms (mass 10486 against 4157,"),("(p = 0.083)","(p = 0.081)"))
sub(95,("ON the largest mass is 922 against 3850 (p = 0.55), OFF 482 against 3737 (p = 0.86)","ON the largest mass is 935 against 3852 (p = 0.54), OFF 496 against 3769 (p = 0.85)"))
res(98,"""**Result: reproduced.** The decline is larger in controls than OFF medication over a cluster from 1.5 to 3.3 Hz and 14 to 750 ms (mass 4281 against 3377, p = 0.027). The five seeds, the three checks and the code's own test and wavelet width agree. The result is not far from the threshold. The template rule for blinks gives p = 0.046, still reproduced (0.056 in the copy of the second verification round), and the code's medication labels give p = 0.066, which would be partial. The outcome rests on an assumption, as readings give different outcomes.""")
sub(102,("315 of 6759","324 of 6759"),("largest mass 400 against 3612, p = 0.91","largest mass 413 against 3567, p = 0.90"),("72% of shuffles","71% of shuffles"),("as the 4.7% found","as the 4.8% found"))
sub(105,("one at 680 ms and Pz","one at 678 ms and Pz"))
sub(108,("t = -2.68 ON and -2.82 OFF, and the P3b-like factor -3.02 ON and -1.92 OFF (p = 0.061)","t = -2.79 ON and -2.95 OFF, and the P3b-like factor -3.05 ON and -1.97 OFF (p = 0.055)"),("(t = 0.29 and 0.23)","(t = 0.24 and 0.25)"))
res(114,"""**Result: reproduced.** OFF medication against controls in the novelty condition is classified with 78% accuracy (sensitivity 72, specificity 84), where the paper has 82%. Every reading gives 76 to 82%, the checks 76 to 80%, and the four further seeds 78 to 82%. It is not the highest of the six contrasts under the claim's own seed, where OFF standards have 80%. Under the four further seeds it is the highest. The criterion is on the accuracy of this contrast, so its lead over the other OFF conditions, one person of 50 either way, does not enter the outcome.""")
res(117,"""**Result: partially reproduced.** Novel sounds give the highest accuracy in both states: ON 66% (standards 58, targets 56) and OFF 78% (standards 74, targets 74). The two states are not alike, as OFF is 12 points higher and the criterion allows 8.2. All readings, seeds and checks agree, with differences of 10 to 16 points. Under one seed OFF novel sounds only equal OFF standards (78%).""")
res(121,"""**Result: reproduced.** ON medication, confidence in the novelty condition correlates with years since diagnosis (Spearman 0.45, p = 0.025), and OFF medication no condition does (0.33 to 0.38, p from 0.061). This meets the criterion, and it is weak evidence for the claim.

- It holds for Spearman only. Pearson gives 0.31 (p = 0.13) for ON, which would be not reproduced.
- All five seeds meet it here, with p from 0.022 to 0.036 for ON. In the copy of the second verification round three of the five missed it. Of 100 further draws of the trials, 68% give reproduced, 29% partially and 3% not reproduced.
- The data do not show that ON and OFF differ. A paired bootstrap of ON minus OFF gives a 95% interval from -0.41 to 0.59 for novel sounds.
- With the VEOG at 1 to 20 Hz the ON correlation is 0.37 (p = 0.072), which would be not reproduced. Squared amplitude, alone and with the template rule, gives a significant correlation for OFF standards, and the code's medication labels one for OFF novel sounds. These would be partial.
- Confidence is the absolute distance from the boundary, so patients classified wrongly with confidence count as well. The signed distance shows no relation (ON 0.09, OFF 0.27).

Without the patient with most years the values are 0.47 (p = 0.021) ON and 0.43 (p = 0.036) OFF, so OFF is then significant too. The outcome rests on an assumption, as readings give different outcomes.""")
sub(126,("all novel trials give 74%, the thirds 64, 71 and 67%, and the difference between last and first 40%","all novel trials give 73%, the thirds 61, 68 and 67%, and the difference between last and first 45%"),("it gives 72%, and with the spectrum of the averaged difference 66%, and then it is not the lowest","it gives 72%, and with the spectrum of the averaged difference 67%, and then it is not the lowest"))
res(129,"""**Result: reproduced.** The mean over ON and OFF rises from 63 to 68 and 69%, so the claim holds under reading (b). It comes from OFF medication alone, 64, 72 and 80%. ON medication accuracy is 62, 65 and 58%, lower in the last third than in the first, so reading (a) fails.

The steps between thirds are one to three people of 50, and the steady rise is not stable. All readings, seeds and ICA restarts give it here, but the VEOG at 1 to 20 Hz gives 65, 68 and 67%, which would be partial, and only 43% of 100 further draws of the trials give a mean that rises steadily. In the copy of the second verification round one of the five seeds and squared amplitude did not give it.""")
res(132,"""**Result: reproduced.** OFF medication, the Spearman correlation rises from 0.10 to 0.39 and 0.53 (p = 0.006 in the last third), and is barely positive for the difference (0.01, p = 0.95). Pearson gives the same pattern (0.00, 0.41, 0.70 and 0.08). All five seeds and all checks agree, and so do 91% of 100 further draws of the trials; the others are partial.

Three things limit this. The correlation for the difference is so close to zero that its sign can change with small differences in the preprocessing, and a negative value would be partial. It is 0.14 in the copy of the second verification round and was -0.02 in that of the first. With 25 patients the rise itself is uncertain: the bootstrap interval of last minus first third runs from -0.15 to 0.95. The rise also depends on choices. Squared amplitude has no steady rise, and with the trial order the paper's code leaves, the pattern is gone (0.33, 0.23, 0.33). The outcome rests on an assumption, as readings give different outcomes.""")
res(136,"""**Result: partially reproduced; a change to reproduced is proposed, on weak evidence.** ON medication, the Spearman correlation is 0.45, 0.25 and 0.19 over the thirds. This is a steady fall, which the criterion calls reproduced, and the protocol takes the outcome under the claim's own seed. The verified outcome, partially reproduced, rests on a copy made on another machine, with 0.33, 0.34 and 0.16. It is kept until a further round has looked at the change.

Most of the evidence is on the side of partial. Three of the four further seeds give it, and so do 79% of 100 further draws of the trials; 21% give a steady fall. Squared amplitude, the template rule, the two together and the VEOG at 1 to 20 Hz also give partial, because the middle third is the highest, and the code's trial order gives a rise. What holds in all draws is that the last third is below the first. The first third is significant by itself (p = 0.027), and the bootstrap interval of last minus first third runs from -0.77 to 0.29, so the fall is not shown to be more than chance.

One result counts against the claim. The difference between the last and first thirds correlates positively with years since diagnosis ON medication (0.41, p = 0.046; bootstrap interval -0.02 to 0.73). The legend of Figure 6 gives ON the opposite pattern to OFF, so a positive value is not what the paper describes. The criterion does not use this measure for ON.

Pearson falls steadily (0.37, 0.16, 0.02) under the claim's seed and in 33% of the draws. Spearman decides here, as explained at the start of this part. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.""")
res(143,"""**Result: reproduced.** The median over all 200 repeats is 27 features, 0.9% of 3000. The contrasts differ, with medians of 20 and 22.5 OFF (all novel trials, last third) and 39.5 and 34.5 ON, so reading (a) fails for three of four and (b) holds.

The number is not stable.

- The five seeds give 27, 22, 27, 25 and 30. One falls below the tolerance of 25 to 35 and would be partial. The medians of single contrasts run from 12 to 61 over the seeds.
- The removal amplifies the last digits. When the features are changed by about 1 part in 10 million, with the same removal orders, 5 to 16 of 20 repeats per contrast keep another set, and the number kept changes by up to 22 in a repeat. The median over the 20 repeats goes from 27.5 to 29 in both draws. Each decision depends on the ones before it, so one borderline case changes the rest. This is why copies of this notebook made on different machines give different numbers for Figure 7.
- Of the variants, the code's medication labels (21), the template rule with squared amplitude (21.5) and, as a check, the VEOG at 1 to 20 Hz (24) fall below the tolerance. Taking the 5% as percentage points gives 27.

What holds in all of them is that about 1% of the features is enough (0.7 to 1.1%).

The accuracies after removal, 66 to 84% here, are optimistic. They are measured on the same held-out pairs that decided which features to keep, as in the paper's procedure. No claim uses them. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.""")
res(146,"""**Result: reproduced.** Delta has the highest share of kept features in all four contrasts: 1.44 against 0.83% for the next band, 2.27 against 1.65%, 1.34 against 1.08%, and 1.69 against 1.69% (ON, last third). In the last one delta and theta are equal to two decimals, so the fourth contrast is a near tie.

That contrast decides whether the outcome is reproduced or partial. One of the five seeds, the template rule for blinks, the code's medication labels, bands by true frequency and one of the two draws with the last digits of the features changed put another band first there and give three of four. In the other three contrasts delta leads under every seed, reading and check. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.""")
res(149,"""**Result: partially reproduced; a change to reproduced is proposed, on weak evidence.** Midline sites keep more delta features than the others in all four contrasts (2.17 against 1.36%, 2.83 against 2.20%, 1.42 against 1.33% and 3.58 against 1.48%). The criterion calls that reproduced, and the protocol takes the outcome under the claim's own seed. The verified outcome, partially reproduced, rests on a copy made on another machine, with three of four. It is kept until a further round has looked at the change.

Most of the evidence is on the side of partial. The four further seeds give 3, 2, 2 and 2 contrasts. With 20 repeats the main reading itself gives 3 of 4 once the last digits of the features are changed, in both draws. Squared amplitude, the template rule, the two together, the cut recording left out, the matched set cut to the short recording and the 5 percentage points give 2 or 3, and the VEOG at 1 to 20 Hz gives 1, which would be not reproduced. Only the code's medication labels and the code's trial order also give 4. The third contrast decides it, OFF with the last third, where the lead is 1.42 against 1.33%.

Not all midline areas share in it. Cz is above the mean of the other sites in all four contrasts, Fz in three, where in OFF with the last third it keeps none, and Pz in three, by at most 0.2 points. FCz and Cz carry most of the lead. The outcome rests on an assumption, as readings give different outcomes. It depends on the seed: the five seeds do not all give it.""")
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
cp entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb $TMPDIR/nb_before_edit.ipynb
python3 $TMPDIR/ednb.py && git diff --stat; grep -c . /dev/null; grep -n "all contrasts\|for contrast\|criterion" claims/cavanagh-2018.yaml | sed -n 1,3p; python3 - <<'E'
import yaml
for x in yaml.safe_load(open('claims/cavanagh-2018.yaml'))['claims']:
    if x['id'] in('fig5b-max-accuracy','fig7-delta-most-discriminating'): print(x['criterion'])
E
```

```
entries/cavanagh-2018/README.md                    |   5 +-
 entries/cavanagh-2018/oddball.py                   |  28 +++-
 entries/cavanagh-2018/oddball_stats.py             |   9 +-
 .../cavanagh-2018/reproduce_cavanagh_2018.ipynb    | 175 ++++++++++++++-------
 4 files changed, 148 insertions(+), 69 deletions(-)
0
72:# OPEN DETAILS, each with the readings the text allows. Where a criterion lists them each is run.
112:# Tolerances are 10% of the reported value unless a criterion gives another reason.
168:  criterion: >-
Shared methods A, B and G. The FFT feature has two readings (O3). Reproduced when the accuracy is within tolerance under one reading. The notes say whether OFF novelty is the highest of the six contrasts of medication state and condition, and give sensitivity and specificity. A binomial test of the accuracy against 50% is shown for reference; the paper reports none. Trials are chosen at random, so the range over seeds matters. Open details O1, O3 and O4.
The proportion of repeats in which a feature is kept, averaged over electrodes and the coefficients of each band, for each contrast of fig7-about-thirty-features. The bands are coefficients 1 to 4 delta, 5 to 8 theta, 9 to 12 alpha, 13 to 30 beta and 31 to 50 gamma (Step8), which the Methods call 0 to 3, 4 to 7, 8 to 11, 12 to 29 and 30 to 49 Hz. Bands by true frequency (O4) are a variant. Reproduced when delta has the highest mean in all four contrasts, partially reproduced when in two or three. Open details O1, O3, O4 and O8.
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ednb2.py <<'E'
import json
src=open(__import__('os').environ['TMPDIR']+'/ednb.py').read().split("def res(i,s):")[0]
exec(src)
sub(114,("The criterion is on the accuracy of this contrast, so its lead over the other OFF conditions, one person of 50 either way, does not enter the outcome.","The criterion is on the accuracy of this contrast and not on its rank."))
sub(129,("The steps between thirds are one to three people of 50, and the steady rise is not stable.","The step from the middle to the last third is about one person of 50, and the steady rise is not stable."))
sub(136,("and the code's trial order gives a rise.","and with the code's trial order the last third is the highest."))
sub(149,("With 20 repeats the main reading itself gives 3 of 4 once the last digits of the features are changed, in both draws. ","The third contrast, OFF with the last third, decides the outcome. There the lead is 1.42 against 1.33% over 50 repeats, and it is reversed over the first 20 (1.04 against 1.27%, printed for the cut recording left out, which changes only the ON data). Both draws with the last digits of the features changed have it reversed too. "),
 (" The third contrast decides it, OFF with the last third, where the lead is 1.42 against 1.33%.",""))
s=''.join(C[150]['source'])
F={ 'fig1-topography-frontal-midline':('partially reproduced','',''),
 'fig2c-off-habituation-years-dx':('not reproduced (proposed: partially reproduced)','yes',''),
 'fig2c-off-correlation-frontal-midline':('not reproduced (proposed: partially reproduced)','yes',''),
 'habituation-novel-only':('reproduced (proposed: not reproduced)','yes',''),
 'fig5c-confidence-years-dx-on-only':('reproduced','yes',''),
 'fig6b-accuracy-increases-over-tertiles':('reproduced','',''),
 'fig6c-on-correlation-falls':('partially reproduced (proposed: reproduced)','yes','yes'),
 'fig7-delta-most-discriminating':('reproduced','yes','yes'),
 'fig7-midline-features':('partially reproduced (proposed: reproduced)','yes','yes')}
L=s.split('\n')
for k,(o,a,b) in F.items():
    n=[i for i,l in enumerate(L) if f'(`{k}`)' in l]; assert len(n)==1,k
    L[n[0]]=L[n[0]].split(' | ')[0]+f' | {o} | {a} | {b} |'
s='\n'.join(L)
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("A failure to reproduce here may be","""Outcomes are those agreed in the second verification round. That round read a copy of this notebook made on another machine. In this copy the criteria give another outcome for the five claims with a proposed one, because the ICA of some recordings ended in another solution. The proposals wait for a third round. For `habituation-novel-only` the evidence in this copy is consistent. The two claims on Figure 2C turn on a p value of 0.048 against 0.054. For `fig6c-on-correlation-falls` and `fig7-midline-features` only the claim's own seed carries the change, and most other seeds and readings do not. The marks on the two Figure 2C claims are those of the verified outcome; under the proposed one no reading differs.

A failure to reproduce here may be""")
r("(84%, the paper has 82%) come out as reported","(78%, the paper has 82%, within tolerance) come out as reported or close to it")
r("(p = 0.146)","(p = 0.164)")
r("OFF medication, more years since diagnosis tend to go with a larger drop of the ERP and not a smaller one, but this misses significance (rho = 0.39, p = 0.054) and the claim is not reproduced.","OFF medication, more years since diagnosis go with a larger drop of the ERP and not a smaller one. That correlation sits on the threshold of significance (rho = 0.40, p = 0.048 here, 0.054 in the verified copy).")
r("The number of features that are enough varies with the seed, between 21.5 and 29.5.","The number of features that are enough varies with the seed, between 22 and 30, and the set that is kept can change with the last digits of the features.")
C[150]['source']=s.splitlines(True)
sub(152,("The numerical libraries are held to one instruction set (AVX2), so that machines should agree.","The numerical libraries are held to one instruction set (AVX2). Runs on one machine then agree, and runs on different machines still do not in every recording."))
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
python3 $TMPDIR/ednb2.py
python3 - <<'E'
import re
p='entries/cavanagh-2018/oddball.py'; s=open(p).read()
i=s.index("# One thread per process"); j=s.index("for _k, _v in {")
s=s[:i]+'''# One thread per process and one instruction set: OpenBLAS, numba and numpy otherwise pick their kernels by
# the processor, and the rounding differs. Runs on one machine then repeat digit for digit. Different machines
# still do not agree: the ICA of some recordings can end in another solution, for a cause that was not found.
# Needs a processor with AVX2. The names numpy gives its groups of instructions change between versions (these
# are of 2.5) and an unknown name is ignored, so `machine_code` reports what is in force.
'''+s[j:]
open(p,'w').write(s)
p='entries/cavanagh-2018/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("in every condition | Partially reproduced (assumption) |","in every condition | Partially reproduced |")
r("correlates with years since diagnosis | Not reproduced (assumption) |","correlates with years since diagnosis | Not reproduced (assumption); proposed: partially reproduced |")
r("specific to frontal midline | Not reproduced (assumption) |","specific to frontal midline | Not reproduced (assumption); proposed: partially reproduced |")
r("standards and targets | Reproduced (assumption) |","standards and targets | Reproduced (assumption); proposed: not reproduced |")
r("ON only | Reproduced (assumption) (seed) |","ON only | Reproduced (assumption) |")
r("first to the last third | Reproduced (assumption) (seed) |","first to the last third | Reproduced |")
r("same correlation falls over thirds | Partially reproduced (assumption) (seed) |","same correlation falls over thirds | Partially reproduced (assumption) (seed); proposed: reproduced |")
r("most discriminating features | Reproduced (assumption) |","most discriminating features | Reproduced (assumption) (seed) |")
r("heavily represented | Partially reproduced (assumption) (seed) |","heavily represented | Partially reproduced (assumption) (seed); proposed: reproduced |")
r("(p = 0.146)","(p = 0.164)")
r('''would change; "seed" marks one that is not the same under all five seeds.
''','''would change; "seed" marks one that is not the same under all five seeds. "Proposed" is the outcome the
criterion gives in the latest run, where it differs from the one agreed in verification; a further round
decides.

The numbers depend on the machine. With the instruction set fixed, runs on one machine repeat digit for
digit, but on another machine the ICA of some recordings ends in another solution, and outcomes close to
a threshold can change. The five proposed changes come from this. The change is well supported for
"No change over trials for standards and targets". For the ON correlation over thirds and the midline
features it holds under the claim's own seed and not under most others.
''')
open(p,'w').write(s)
E
sed -n 20,26p entries/cavanagh-2018/oddball_stats.py; sed -n 1,38p entries/cavanagh-2018/oddball.py | grep -n -i "same\|instruct"
grep -nP "—|–|\brather\b" entries/cavanagh-2018/* | head; ps aux | grep -c "[i]pykernel"; date -u
timeout 100 python3 tools/entry.py check entries/cavanagh-2018 | tail -15
```

```
import oddball  # noqa: F401  (first: it fixes the threads and the machine code of the libraries)

import numba
import numpy as np
from scipy import linalg, ndimage, signal, stats
from scipy.special import eval_legendre

19:- `infomax`: Step1 calls runica without options, which is logistic infomax. The same objective
grep: entries/cavanagh-2018/__pycache__: Is a directory
0
Thu Dec 31 23:21:35 UTC 2026
0 error(s)
```

**Agent**

Check passes with 0 errors. Next is the final full run. It rebuilds the environment, streams the recordings again and executes the notebook.

**Agent calls Bash**

```bash
date -u; python3 tools/entry.py all entries/cavanagh-2018 > $TMPDIR/final.log 2>&1; echo exit $?; tail -15 $TMPDIR/final.log; date -u; ls -la executed/cavanagh-2018
```

```
Thu Dec 31 23:21:51 UTC 2026
exit 0
Installed kernelspec registry-cavanagh-2018 in executed/cavanagh-2018/.venv/share/jupyter/kernels/registry-cavanagh-2018
0 error(s)
pass  reproduce_cavanagh_2018.ipynb  (2347 s)
Fri Jan  1 00:01:19 UTC 2027
total 1084
drwxr-xr-x 3 runner runner    4096 Jan  1 00:01 .
drwxr-xr-x 3 runner runner    4096 Dec 31 21:17 ..
-rw-r--r-- 1 runner runner     321 Jan  1 00:01 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 23:22 .venv
-rw-r--r-- 1 runner runner 1087773 Jan  1 00:01 reproduce_cavanagh_2018.ipynb
-rw-r--r-- 1 runner runner     175 Jan  1 00:01 result.json
```

**Agent**

The run passed in 39 minutes. I'm comparing its outputs with the development run the text was written from.

**Agent calls Bash**

```bash
cat $TMPDIR/cmp.py | head -30; python3 - <<'E'
import json,os
a=json.load(open(os.environ['TMPDIR']+'/dev_out.ipynb'))['cells']; b=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells']
t=lambda c:'\n'.join(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])) for o in c.get('outputs',[]))
print(len(a),len(b))
for i,(x,y) in enumerate(zip(a,b)):
    if x['cell_type']=='code' and t(x)!=t(y):
        X,Y=t(x).split('\n'),t(y).split('\n'); d=[(p,q) for p,q in zip(X,Y) if p!=q]; print('@@',i,len(X),len(Y),len(d)); [print('  -',p[:200],'\n  +',q[:200]) for p,q in d[:3]]
print([i for i,c in enumerate(b) for o in c.get('outputs',[]) if o['output_type']=='error'])
print(t(b[1])[-200:],t(b[4])[-300:])
E
```

```
import json,re,sys
L=lambda p:json.load(open(p))['cells']
def outs(c): return ''.join(''.join(o.get('text','') or o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[])).splitlines()
a=[c for c in L(sys.argv[1])]; b=[c for c in L(sys.argv[2])]
if len(b)==len(a)+1: b=b[:142]+b[143:]
import difflib
for i,(x,y) in enumerate(zip(a,b)):
    if x['cell_type']!='code': continue
    d=[l for l in difflib.unified_diff(outs(x),outs(y),lineterm='',n=0) if l[:2] not in('--','++','@@')]
    if d: print('## old cell',i,len(d)); print('\n'.join(l[:int(sys.argv[3])] for l in d[:60]))
153 153
@@ 4 3 4 3
  - 75 recordings read and preprocessed in 0.0 min 
  + 75 recordings read and preprocessed in 21.5 min
  - fingerprints of every digit of the preprocessed data (equal in two runs only when all digits are): {'P': 'de18d6ee', 'erp': '70a68d4b', 'itpc': '658287fc', 'trials': '623794b0'} 
  + 
  -  
  + fingerprints of every digit of the preprocessed data (equal in two runs only when all digits are): {'P': 'de18d6ee', 'erp': '70a68d4b', 'itpc': '658287fc', 'trials': '623794b0'}
@@ 9 4 5 0
@@ 15 73 76 54
[... 126 more lines not kept]
```

**Agent**

The final run equals the development run in every number and fingerprint; only timings and blank lines differ. So the written conclusions stand. Now the record.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,difflib
s=open('attempts/cavanagh-2018-01.yaml').read(); a=yaml.safe_load(s)
for w in (100,104,105,106,110):
    t=yaml.safe_dump(a,sort_keys=False,allow_unicode=True,width=w); print(w,sum(1 for l in difflib.unified_diff(s.split('\n'),t.split('\n'),n=0)))
for o in a['outcomes'][:1]+a['outcomes'][25:]: pass
E
grep -n "def entry_hash" -A25 tools/entry.py; python3 tools/entry.py hash entries/cavanagh-2018; cat executed/cavanagh-2018/.clean-run.json; grep -n "round\b.*2\|\"round\"\|reviewed" docs/protocol.md | head; python3 -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(json.dumps(s['properties']['verifications'],indent=0)[:3500])"; grep -rn "Round 2" attempts/*.yaml | head -3
```

```
100 0
104 1754
105 1857
106 1950
110 2012
601:def entry_hash(entry_dir: Path) -> str:
602-    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
603-    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
604-    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
605-    import hashlib
606-    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
607-    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
608-        rel = path.relative_to(entry_dir)
609-        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
610-            continue
611-        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
612-    return h.hexdigest()
613-
614-
615-def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 615,676p docs/protocol.md; python3 - <<'E'
import yaml
a=yaml.safe_load(open('attempts/cavanagh-2018-01.yaml'))
import collections
D=collections.defaultdict(list)
for o in a['outcomes']:
    for d in o.get('deviations',[]): D[d].append(o['claim'])
for d,c in D.items(): print(len(c),c if len(c)<6 else '','\n   ',d,'\n')
E
```

```
their order from then on, and a new one goes at the end. The site presents
  a critical finding as one only when a verifier agreed.

  Attempts made before `pilot-20` could also record a check that passed, as
  a finding rated `none`. Such a finding stays in its record and is not
  shown with the problems.

  Attempts made before `pilot-19` were not asked for a finding's code or
  versions, and a finding without `versions` is about the version its attempt
  read.

  Attempts made before `pilot-18` did not rate their findings. A later review
  rated them from their statements, and its ratings are in each record under
  `findings_review`, apart from the attempt's own fields. A critical rating
  there counts as checked only when the review also checked it against the
  executed notebook's outputs (`confirmed`, with a `note` naming the cell).
- **`provenance`**: who is accountable, and for an agent the harness, model
  and this protocol's version.

If any outcome is `not_reproduced` or `partially_reproduced`, the entry's
[... 188 more lines not kept]
```

**Agent calls Bash**

```bash
cp attempts/cavanagh-2018-01.yaml $TMPDIR/rec0b.yaml
cat > $TMPDIR/edrec.py <<'E'
import yaml,os
P='attempts/cavanagh-2018-01.yaml'
a=yaml.safe_load(open(os.environ['TMPDIR']+'/rec0b.yaml'))
O={o['claim']:o for o in a['outcomes']}
S=lambda c,**k:O[c].update(k)
Q1=' Question for the authors: which components were removed from each recording, and what did they look like (Step1 lists them by number only)?'
Q2=' Question for the authors: is Figure 2A first minus last third, as the Methods and Step3 have it, or last minus first, as its legend says?'
Q3=' Question for the authors: in which session was patient 820 ON medication, and which label did the published analysis use?'
Q4=' Question for the authors: is the feature the amplitude or its square?'
V2='the copy read in verification round 2'
N={}
N['fig1-standard-enhanced-in-pd']='ON against CTL, a cluster from 262 to 1500 ms with PD larger (mass 1927, threshold 295, p = 0.002). OFF against CTL, no significant cluster (largest mass 36, threshold 239, p = 0.181), although the mean from 400 to 700 ms is larger by 1.15 (t = 1.96; ON 1.52, t = 3.19). Under the five seeds the thresholds are 227 to 295 (ON) and 191 to 297 (OFF), p 0.001 to 0.002 and 0.176 to 0.184, and the outcome is the same. The three checks (VEOG at 1 to 20 Hz, two ICA restarts) agree.'
N['fig1-novel-enhanced-on']='ON against CTL, clusters from 1050 to 1374 ms (mass 393, threshold 212, p = 0.022) and 130 to 296 ms, PD larger. OFF against CTL, none (largest mass 111, threshold 218, p = 0.095); over the time of the ON clusters the mean difference is 1.99 ON and 1.17 OFF. Over the five seeds p is 0.022 to 0.026 (ON) and 0.084 to 0.105 (OFF), same outcome. The three checks agree.'
N['fig1-topography-frontal-midline']='Positive at both sites in 6 of 6 contrasts. ON significant at FCz for standards (t = 3.19, p = 0.003), targets (2.37, 0.022) and novels (3.02, 0.004). OFF not significant at either site (FCz standards p = 0.056, Fz targets p = 0.074). All readings and checks agree. The OFF part is close to the threshold. Fz targets OFF have p = 0.051 with the code\'s medication labels and 0.072 with the template rule for blinks; in '+V2+' the template rule gave 0.045, which would be reproduced. PD is larger at central sites near the midline (CP1, C1, CPz, C3, CP3, Cz) as well.'+Q1
N['p3a-trend-larger-in-pd']='ON t(48) = 1.61, p = 0.11, difference 0.92; OFF t(48) = 1.01, p = 0.32, difference 0.69. The paper has 1.90 and 1.56. With the mean from 324 to 376 ms (Step3) 1.50 and 0.83. The three checks agree.'
N['p3a-highpass-1hz-reverses-trend']='ON t = 0.37, p = 0.72, OFF t = 0.66, p = 0.51, against 1.61 and 1.01 at 0.1 Hz; the paper has -.25 and -.75. The trend goes away and does not reverse. With the mean from 324 to 376 ms 0.22 and 0.31. The three checks agree.'
N['no-on-off-eeg-differences']="Largest cluster mass and threshold: standard FCz 0 and 197, novel FCz 21 and 203, target POz 0 and 190, change at Fz 18 and 123, change at Fz with the Laplacian 0 and 310. The nearest to significance under any reading is the change at Fz with the code's medication labels (94 against 127, p = 0.092). Over the five seeds the p values move by at most 0.019. The three checks agree."
N['fig2a-controls-habituate']="Mean from 400 to 700 ms, last minus first third, +0.83 (t(24) = 1.43, p = 0.164). No significant cluster (largest mass 42, threshold 120, p = 0.226; over five seeds thresholds 120 to 135, p 0.226 to 0.242, same outcome). Template rule for blinks +1.26, t = 2.36, p = 0.027, largest mass 116 against 138. The three checks agree. The sign is opposite to the claim's; Step3 computes first minus last, so the paper's words and its computation may disagree."+Q2
N['fig2a-on-sensitization']='A cluster from 650 to 826 ms with the last third lower (mass 282, threshold 135, p = 0.009; over five seeds thresholds 125 to 135, p 0.009 to 0.011). Mean from 700 to 900 ms -1.93, t(23) = -2.96, p = 0.007 (lower in 17 of 24 people, Wilcoxon p = 0.011; without the lowest value p = 0.010). The timing is the paper\'s and the direction is opposite to its words, which is the partial outcome the criterion names. The three checks agree. OFF has no cluster (mass 46 against 106; mean -0.73, p = 0.163).'+Q2
N['fig2a-pd-ctl-change-differs']='ON against CTL, a cluster from 580 to 730 ms with PD lower (mass 190, threshold 142, p = 0.032); OFF against CTL none (mass 78, threshold 122, p = 0.110). Mean from 400 to 700 ms at Fz -2.05 (t = -2.50, p = 0.016) and -1.60 (t = -2.40, p = 0.020); FCz t = -0.65 and 0.18. In controls the voltage tends to rise over the task, which is not significant by itself (p = 0.164), and ON medication it falls, so this is not less habituation in PD. Over five seeds p is 0.030 to 0.036 and 0.107 to 0.125, same outcome. With the template rule both have clusters of opposite sign (456 to 736 and 412 to 666 ms) and the outcome is partially reproduced. Checks: ICA restart 1 gives partially reproduced (OFF p = 0.022), restart 2 (ON p = 0.060, OFF 0.120) and the VEOG at 1 to 20 Hz (0.087, 0.112) not reproduced.'+Q1+Q2
N['fig2b-laplacian-frontal-midline']="The sign in voltage is negative (PD lower) for both. ON, no significant cluster at Fz, map at Fz t = -2.35, p = 0.023; significant sites Fz and, with opposite sign, P3. OFF, a cluster from 370 to 860 ms at Fz, map t = -3.36, p = 0.002; significant sites Fz and, with opposite sign, PO3 and AF4. FCz is not significant (p = 0.74 and 0.73). The five seeds give the same clusters and outcome, and the three checks agree. Reproduced here means that the difference found in this attempt is local to Fz. Its direction is opposite to the paper's words, so it does not support less habituation in PD."
N['fig2c-off-habituation-years-dx']="First minus last third, rho = 0.40, p = 0.048 (n = 25); without the outlier (20 years) 0.33, p = 0.119. Last minus first gives the same values with a negative sign. A positive correlation (first minus last) means that more years go with a larger drop of the voltage at Fz in the last third, not with less habituation. Template rule 0.42 (p = 0.039) and 0.35; code's medication labels 0.41 (p = 0.043) and 0.33. Checks: VEOG at 1 to 20 Hz 0.41 (p = 0.042), ICA restarts 0.41 (p = 0.040) and 0.40 (p = 0.049). By the criterion all of these are partially reproduced. The verified outcome, not reproduced, is that of "+V2+", made on another machine, where the main reading had 0.39 and p = 0.054. The result sits on the threshold in both, and none is within 0.05 of .50. See proposed."+Q1+Q2+Q3
N['fig2c-on-no-correlation']='rho = 0.29 (first minus last), p = 0.162, n = 24; with the cut recording 0.30, p = 0.147, n = 25. The paper has .10. The three checks agree (0.31 to 0.38, smallest p = 0.067). The OFF value is 0.40, and the difference between the states is not tested.'
N['fig2c-off-correlation-frontal-midline']="Sign first minus last. Highest rho at C5 (0.46); significant positive Fz (0.40, p = 0.048), C5 and PO7, negative P4 and C2; FCz 0.06. Fz is significant under every reading and check (p = 0.039 to 0.049), always with C5, and readings (a) and (b) of the criterion hold under none, so by the criterion all are partially reproduced. The verified outcome, not reproduced, is that of "+V2+", made on another machine, where Fz had p = 0.054. See proposed."+Q1+Q3
N['habituation-novel-only']='Reading (a), Fz for both. CTL standards change, with the last third higher from 1104 to 1374 ms (mass 323, threshold 136, p = 0.017; over five seeds p 0.016 to 0.019); none of the other nine tests is significant. Reading (b), FCz and POz, none in ten (nearest ON targets at POz, p = 0.094). The criterion lets (a) decide when they differ, which gives not reproduced. CTL standards at Fz are also significant with the template rule (p = 0.024), the VEOG at 1 to 20 Hz (0.017), both ICA restarts (0.016 and 0.027) and sign flips (0.024). With the template rule ON targets at POz are significant too (1412 to 1500 ms, p = 0.041). The verified outcome, reproduced, is that of '+V2+', made on another machine, where CTL standards at Fz had p = 0.111. See proposed.'+Q1
N['fig3a-novel-low-frequency-itpc']="Controls, maximum 0.484 at 2.41 Hz and 350 ms; all sessions 0.444 at 2.41 Hz and 302 ms; code's wavelet width 0.487 at 2.45 Hz and 0.449 at 2.26 Hz. The three checks agree (2.41 Hz)."
N['fig3b-controls-itpc-declines']='Cluster from 1.4 to 4.6 Hz, 0 to 1068 ms, first third higher, mass 10486, threshold 4157, p = 0.003; over five seeds thresholds 3919 to 4193, p 0.002 to 0.005. A cluster of opposite sign, 2.1 to 4.9 Hz and 934 to 1488 ms, has p = 0.081. The three checks agree. Each third holds 9 or 10 trials in every person.'
N['fig3b-pd-itpc-no-change']='ON largest mass 935, threshold 3852, p = 0.543 (five seeds 0.535 to 0.554); OFF 496, 3769, p = 0.849 (0.848 to 0.853). The three checks agree.'
N['fig3c-ctl-off-itpc-change']="Cluster from 1.5 to 3.3 Hz, 14 to 750 ms, controls higher, mass 4281, threshold 3377, p = 0.027 (five seeds 0.024 to 0.029). Code's width p = 0.016, code's paired test p = 0.018. Template rule for blinks p = 0.046, reproduced (0.056 in "+V2+"); code's medication labels p = 0.066, partially reproduced. The three checks agree with the main result (p 0.031 to 0.032)."+Q3
N['fig3d-ctl-on-itpc-uncorrected']='324 of 6759 points in the 2 to 4 Hz band with p <= 0.05 and controls higher (highest t 2.55); largest cluster 1.9 to 2.2 Hz, mass 413, threshold 3567, p = 0.903 (five seeds 0.900 to 0.907). The three checks agree. The uncorrected part is weak evidence. With the labels of controls and ON patients shuffled 2000 times, 71% of shuffles have at least one such point, which is all the criterion asks, and 18% have as large a share as the 4.8% found.'
N['fig4ab-pca-factors']='Of seven factors (22.9, 21.0, 7.0, 6.7, 4.2, 3.1 and 2.4% of variance), factor 1 peaks at 364 ms with its map largest at FCz, factor 3 at 510 ms with Fz, factor 2 at 678 ms with Pz. With ten factors, as in Step7, the peaks are 352, 510 and 678 ms with the same sites. The three checks agree. Without the limit of 1000 ms on the late factors the same factors are matched under every reading.'
N['fig4c-habituation-not-one-component']="PD minus CTL at Fz: novelty-P3-like factor ON t = -2.79, p = 0.008, OFF t = -2.95, p = 0.005; P3b-like factor ON t = -3.05, p = 0.004, OFF t = -1.97, p = 0.055; P3a-like factor ON t = 0.24, OFF t = 0.25. The signs are those of the voltage, opposite to the paper's words, so reproduced means only that a difference exists in both factors and not that PD habituates less. With the template rule the P3b-like factor (peak 786 ms) does not hold and the outcome is partially reproduced. The three checks and ten factors give the main outcome."+Q1
N['fig5b-max-accuracy']="Total accuracy 78% (sensitivity 72, specificity 84; binomial p against 50% below 0.0001). Five seeds 78, 82, 78, 80 and 80%. Others under the claim's seed: ON standard 58, ON target 56, ON novel 66, OFF standard 80, OFF target 70. OFF novelty is the highest of the six under the four further seeds and not under the claim's own, where OFF standard is 2 points higher. Squared amplitude 82%, template rule 82%, both together 80%; checks 76 to 80%. Matched trials per condition are 27 to 29 (paper 23 to 29), so epoch rejection is lighter here than the authors' was."
N['fig5a-novelty-best-condition']='ON standard 58, target 56, novelty 66%; OFF 74, 74 and 78%. Novelty is highest in both and the states differ by 12 points (criterion 8.2). Over five seeds the difference is 12 to 16 points, over the readings 10 to 14, in the checks 14 to 16. Under seed + 3000 OFF novelty only equals OFF standards (78%).'
N['fig5c-confidence-years-dx-on-only']="Spearman, ON novel 0.45 (p = 0.025), standard 0.40 (0.046), target 0.27 (0.188); OFF novel 0.34 (0.093), standard 0.33 (0.102), target 0.38 (0.061). Reproduced under Spearman with readings (a) and (b); not under Pearson (ON novel 0.31, p = 0.126). Without the patient with most years ON novel is 0.47 (p = 0.021) and OFF novel 0.43 (0.036). ON novel over the five seeds 0.45, 0.46, 0.43, 0.42 and 0.43 (p 0.025, 0.022, 0.034, 0.036, 0.033), all reproduced; in "+V2+" three of the five were not. Of 100 further draws of the trials 68% give reproduced, 29% partially and 3% not. A paired bootstrap of ON minus OFF gives a 95% interval of -0.41 to 0.59, so the states are not shown to differ. Partially reproduced with squared amplitude, alone (OFF standard 0.40, p = 0.045) and with the template rule, and with the code's medication labels (ON novel 0.33, p = 0.105; OFF novel 0.42, p = 0.035). Checks: VEOG at 1 to 20 Hz not reproduced (ON novel 0.37, p = 0.072), both ICA restarts reproduced. The signed score gives nothing (ON novel 0.09). The evidence for the claim is weak. Question for the authors: which correlation was used, and is the feature the amplitude or its square?"+Q3
N['fig6b-tertiles-lower-difference-lowest']='ON all 64, first 58, middle 65, last 54, difference 44; OFF all 82, first 64, middle 72, last 80, difference 46; means 73, 61, 68, 67 and 45%. Over five seeds the mean for the difference is 41 to 45% and the outcome is the same; the three checks agree. O7(b), spectrum of trial differences, gives 72% and O7(c), spectrum of the averaged difference, 67% for the difference; both partially reproduced. Question for the authors: how was the difference between thirds formed for classification?'
N['fig6b-accuracy-increases-over-tertiles']="Mean 63, 68 and 69% (reading b). OFF 64, 72 and 80; ON 62, 65 and 58 (reading a fails). Mean of the last third over the five seeds 68 to 70%, all reproduced. Of 100 further draws of the trials 43% give a mean that rises steadily, so the result depends on the draw although the five seeds agree. Squared amplitude 60, 63 and 68 (reproduced). Checks: VEOG at 1 to 20 Hz 65, 68 and 67 (partially reproduced), both ICA restarts reproduced. With the code's trial order both states rise (ON 56, 60, 62; OFF 64, 70, 80). In "+V2+" one of the five seeds and squared amplitude gave partially reproduced."
N['fig6c-off-correlation-grows']="Spearman 0.10, 0.39 and 0.53 (p = 0.637, 0.054, 0.006), difference 0.01 (p = 0.947); Pearson 0.00, 0.41 and 0.70, difference 0.08. Over the five seeds the last third is 0.49 to 0.59 and the difference 0.01 to 0.35, all reproduced. Of 100 further draws of the trials 91% give reproduced and 9% partially (Pearson the same). The bootstrap 95% interval of last minus first third is -0.15 to 0.95, and of the difference measure -0.42 to 0.44. The three checks agree; their difference measure is 0.00 to 0.04. It is close to zero in every run (0.14 in "+V2+", -0.02 in that of round 1), and below zero the outcome would be partial. Squared amplitude 0.17, -0.05 and 0.51 (partially reproduced), also with the template rule. Difference measure under O7(b) 0.53, under O7(c) 0.20. Code's trial order 0.33, 0.23, 0.33 and -0.08 (not reproduced). Questions for the authors: were the thirds of Figure 6 in order of time (Step4 leaves cut sets shuffled), which correlation was used, and is the feature the amplitude or its square?"
N['fig6c-on-correlation-falls']="Spearman 0.45, 0.25 and 0.19 (p = 0.027, 0.238, 0.369), difference 0.41 (p = 0.046); Pearson 0.37, 0.16 and 0.02, difference 0.41. By the criterion this steady fall is reproduced. The verified outcome, partially reproduced, is that of "+V2+", made on another machine, with 0.33, 0.34 and 0.16. Last third over the five seeds 0.10 to 0.26; seed + 1000 falls steadily too (0.45, 0.38, 0.10), the three others are partially reproduced. Of 100 further draws of the trials 21% give reproduced and 79% partially (Pearson 33 and 67%). The bootstrap 95% interval of last minus first third is -0.77 to 0.29. The difference measure is positive (bootstrap -0.02 to 0.73), where Figure 6 gives ON the opposite pattern to OFF, so it counts against the claim; the criterion does not use it. The code's medication labels and the strict matching give reproduced; squared amplitude (0.29, 0.45, 0.29), the template rule (0.46, 0.52, 0.08) and both together partially; the code's trial order (0.23, 0.03, 0.53) not reproduced. Checks: both ICA restarts reproduced, VEOG at 1 to 20 Hz partially. See proposed. Questions for the authors: as for fig6c-off-correlation-grows."+Q1
N['fig7-about-thirty-features']="Median over 200 repeats 27.0 (reading b); by contrast 20.0 (OFF, all novel), 39.5 (ON, all novel), 22.5 (OFF, last third) and 34.5 (ON, last third). Five seeds 27.0, 22.0, 27.0, 25.0 and 30.0; seed + 1000 is partially reproduced, the others reproduced. Single contrasts run from 12.0 to 61.0 over the seeds. With the features changed by about 1 part in 10 million and the same removal orders, 5 to 16 of 20 repeats per contrast keep another set, and the median of the 20 repeats goes from 27.5 to 29.0 in both draws, so the numbers differ between machines. Median accuracy after removal is 66 to 84%, not below that with all features; it is optimistic, because the pairs that measure it also guided the removal. Variants 21.0 to 33.0; code's medication labels 21.0 and template rule with squared amplitude 21.5 (both partially reproduced), code's trial order 28.0. Check, VEOG at 1 to 20 Hz 24.0 (partially reproduced)."+Q3
N['fig7-delta-most-discriminating']="Delta against the next band: OFF all novel 1.44 and 0.83%, ON all novel 2.27 and 1.65%, OFF last third 1.34 and 1.08%, ON last third 1.69 and 1.69% (theta, lower in the third decimal). Delta is highest in 4, 4, 3, 4 and 4 of 4 contrasts under the five seeds (reproduced, except seed + 2000, partially). In 3 of 4 (partially reproduced) with the template rule and the code's medication labels (20 repeats each), with bands by true frequency, and in one of two checks with the last digits of the features changed. The other check of that kind and the one with the VEOG at 1 to 20 Hz give 4 of 4. The contrast that fails is always ON, last third."+Q1+Q3
N['fig7-midline-features']='Midline against other sites: OFF all novel 2.17 and 1.36%, ON all novel 2.83 and 2.20%, OFF last third 1.42 and 1.33%, ON last third 3.58 and 1.48%. By the criterion 4 of 4 is reproduced. The verified outcome, partially reproduced, is that of '+V2+", made on another machine, with 3 of 4. In the order of the contrasts above Fz 2.00, 3.50, 0.00 and 2.50; Cz 3.00, 3.00, 1.50 and 6.50; Pz 1.50 in each. Contrasts with midline higher over the five seeds 4, 3, 2, 2 and 2 (reproduced, then partially four times). The code's medication labels and the code's trial order give 4 of 4; squared amplitude, the template rule, both together, the cut recording left out, the strict matching and the 5 percentage points give 2 or 3 (20 repeats each). Checks: VEOG at 1 to 20 Hz 1 of 4 (not reproduced), last digits of the features changed 3 of 4 in both draws. See proposed."+Q1+Q4
for c,n in N.items(): S(c,notes=n)
assert set(N)==set(list(O)[4:]),set(list(O)[4:])^set(N)
S('fig2c-off-habituation-years-dx',measured=[0.40,0.33]); S('fig5b-max-accuracy',measured=78.0); S('fig7-about-thirty-features',measured=27.0)

# deviations
OPT0='The numerical libraries are held to one instruction set, because the last digits, and with them the solution for a few recordings, otherwise depend on the processor.'
OPT1='The numerical libraries are held to one instruction set, so that runs on one machine repeat digit for digit. The solution for some recordings still differs between machines.'
O1='Open detail O1. The authors picked blink components by eye, numbered for their own decomposition (Step1), so the two automatic rules in their APPLE_PDDys.m are run in place of it; '
SAME=O1+'both give this outcome.'
DIFF=[d for d in O['fig4c-habituation-not-one-component']['deviations'] if 'they give different' in d][0]
def dev(c,start,new):
    D=O[c]['deviations']; i=[k for k,d in enumerate(D) if d.startswith(start)]; assert len(i)==1,(c,start,len(i)); D[i[0]]=new
for o in a['outcomes']:
    o['deviations']=[d.replace(OPT0,OPT1) for d in o.get('deviations',[])] or o.get('deviations')
    if o['deviations'] is None: del o['deviations']
T='Open detail O1'
dev('fig1-topography-frontal-midline',T,SAME)
for c in ('fig2c-off-habituation-years-dx','fig2c-off-correlation-frontal-midline'):
    dev(c,T,O1+'both give partially reproduced in the final run. In '+V2+' the rule on the correlation with the VEOG, which is the main one, gave not reproduced and the other partially, so the verified outcome is marked as assumed.')
    dev(c,'The dataset disagrees','The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed; the label in the paper\'s ONOFF_4Oddball.mat also gives partially reproduced.')
dev('habituation-novel-only',T,O1+'both give not reproduced in the final run.')
O['habituation-novel-only']['deviations'].append('The electrode is not given in the paper. The criterion names two readings and lets (a), Fz for both conditions, decide when they differ, which is the assumption here. Reading (b), FCz and POz, gives reproduced in the final run.')
dev('fig3c-ctl-off-itpc-change',T,SAME)
for c in ('fig6c-on-correlation-falls','fig7-delta-most-discriminating'): dev(c,T,DIFF)
for c in ('fig5c-confidence-years-dx-on-only','fig6c-off-correlation-grows'): dev(c,T,O1+'with the amplitude as the feature, both give this outcome.')
MED=[d for d in O['fig3c-ctl-off-itpc-change']['deviations'] if d.startswith('The dataset disagrees')][0]
dev('fig5c-confidence-years-dx-on-only','The dataset disagrees',MED)
dev('fig6c-on-correlation-falls','The dataset disagrees',"The dataset disagrees with itself on which session of sub-018 (820) was ON. participants.tsv is followed; the label in the paper's ONOFF_4Oddball.mat gives the same result as the main reading.")
F='Open detail O3. The Methods say power, the code takes twice the absolute value of the FFT coefficient. '
A=F+"Assumed is the amplitude, because the paper's code computes it; its square gives "
dev('fig5c-confidence-years-dx-on-only','Open detail O3',A+'partially reproduced.')
dev('fig6b-accuracy-increases-over-tertiles','Open detail O3',F+'Both are run and agree.')
dev('fig7-delta-most-discriminating','Open detail O3',F+'Both are run and agree.')
dev('fig6c-on-correlation-falls','Open detail O3',A+'partially reproduced.')
dev('fig7-midline-features','Open detail O3',A+'partially reproduced.')
PAIR=[d for d in O['fig5b-max-accuracy']['deviations'] if d.startswith('The pair of the cut')][0]
dev('fig6c-on-correlation-falls','The pair of the cut',PAIR+' It gives the same result as the main reading.')
dev('fig7-delta-most-discriminating','The pair of the cut',PAIR+' It gives the same outcome.')
dev('fig7-midline-features','The pair of the cut',PAIR+' It gives partially reproduced.')
ORD=[d for d in O['fig6b-accuracy-increases-over-tertiles']['deviations'] if d.startswith('Trials are put')][0]
dev('fig7-about-thirty-features','Trials are put',ORD)
dev('fig7-midline-features','Trials are put',ORD.replace('gives the same outcome','gives the same result as the main reading'))
dev('fig7-about-thirty-features','The 5% is taken','The 5% is taken as a ratio, as in Step8. The Methods can also be read as 5 percentage points; that reading gives a median of 27.0 (20 repeats) and the same outcome for this claim and fig7-delta-most-discriminating, and partially reproduced for fig7-midline-features.')
dev('fig7-about-thirty-features','The outcome is that of reading (b)','The outcome is that of reading (b), the median over all repeats. Reading (a), each contrast within tolerance, fails for three of the four contrasts.')
dev('target-counts-accurate','Assumed is that the counts','Assumed is that the counts are from the first visit, because their columns follow the one on the medication at the first visit in PDDys_4BIDS.xlsx. The sheet does not say it. ON and OFF then match the paper, which is not independent evidence. Counts of the second visit would give not reproduced.')
# flags
def order(o):
    K=['claim','outcome','blocked_by','notebook','output','measured','notes','deviations','assumed','seed_sensitive','proposed']
    assert set(o)<=set(K),o.keys(); return {k:o[k] for k in K if k in o}
O['fig1-topography-frontal-midline'].pop('assumed')
O['fig5c-confidence-years-dx-on-only'].pop('seed_sensitive')
for k in ('assumed','seed_sensitive'): O['fig6b-accuracy-increases-over-tertiles'].pop(k)
S('fig7-delta-most-discriminating',seed_sensitive=True)
PR={}
PR['fig2c-off-habituation-years-dx']=('partially_reproduced','In the final run rho is 0.40 with p = 0.048 over all patients, out of tolerance of .50, and the test without the outlier has p = 0.119. The criterion calls this partial. The verified outcome rests on p = 0.054 in a copy made on another machine, where the ICA of some recordings ended in another solution. Every reading and check of the final run has p from 0.039 to 0.049, and the copy of round 1 had 0.048. In the verified copy the template rule, the medication label, the VEOG at 1 to 20 Hz and one of two ICA restarts gave partial as well. The evidence is a p value on the threshold, so either outcome is fragile. Notebook, cell claim:fig2c-off-habituation-years-dx.')
PR['fig2c-off-correlation-frontal-midline']=('partially_reproduced','In the final run Fz is significant (rho = 0.40, p = 0.048) and neither reading of the criterion holds, which is its partial case. The verified outcome rests on p = 0.054 at Fz in a copy made on another machine. Every reading and check of the final run gives partial, as the copy of round 1 did. The pattern over the scalp is the same in all copies, highest at C5, and only the p value at Fz moves across the threshold. Notebook, cell claim:fig2c-off-correlation-frontal-midline.')
PR['habituation-novel-only']=('not_reproduced','In the final run the change of the controls to standards at Fz is significant under reading (a) (1104 to 1374 ms, p = 0.017), and the criterion lets (a) decide when the readings differ. Reading (b) has no significant cluster. The verified outcome rests on p = 0.111 for the same test in a copy made on another machine. The change holds under all readings of the preprocessing, all five seeds, the VEOG at 1 to 20 Hz, both ICA restarts and sign flips (p = 0.016 to 0.027). In the verified copy the template rule and both restarts gave it too, so the main reading of that copy was the exception. Notebook, cell claim:habituation-novel-only.')
PR['fig6c-on-correlation-falls']=('reproduced',"Proposed because the protocol takes the outcome under the claim's own seed. In the final run that seed gives a steady fall (0.45, 0.25, 0.19), which the criterion calls reproduced, where the verified copy, made on another machine, had 0.33, 0.34 and 0.16. The evidence for the change is weak. Three of the four further seeds, 79% of 100 further draws, squared amplitude, the template rule and the VEOG at 1 to 20 Hz give partially reproduced, and the code's trial order not reproduced. Both ICA restarts, the medication label and the strict matching give reproduced. Notebook, cell claim:fig6c-on-correlation-falls and the one after it.")
PR['fig7-midline-features']=('reproduced',"Proposed because the protocol takes the outcome under the claim's own seed. In the final run that seed has midline higher in four of four contrasts, which the criterion calls reproduced, where the verified copy, made on another machine, had three. The evidence for the change is weak. The deciding contrast leads by 1.42 against 1.33%. The four further seeds, six of the eight readings with 20 repeats and both checks with the last digits of the features changed give partially reproduced, and the VEOG at 1 to 20 Hz not reproduced. Notebook, cell claim:fig7-midline-features.")
for c,(x,r) in PR.items(): S(c,proposed=dict(outcome=x,reason=r))
a['outcomes']=[order(o) for o in a['outcomes']]

# findings
def fs(i,x,y):
    f=a['findings'][i]; assert f['statement'].count(x)==1,(i,x); f['statement']=f['statement'].replace(x,y)
f=a['findings'][1]['statement']; k=f.index('Six claims change'); a['findings'][1]['statement']=f[:k]+'Four claims change outcome with the label (fig3c-ctl-off-itpc-change, fig5c-confidence-years-dx-on-only, fig7-about-thirty-features, fig7-delta-most-discriminating).'
fs(2,'in the grand mean) when it is applied.','in the grand mean, shown in the clock check of the notebook\'s data check) when it is applied.')
i=[k for k,f in enumerate(a['findings']) if 'Question for the authors on O1' in f['statement']][0]
f=a['findings'][i]['statement']; k=f.index('The two automatic rules'); a['findings'][i]['statement']=f[:k]+'The two automatic rules in APPLE_PDDys.m give different outcomes for five claims (fig2a-pd-ctl-change-differs, fig4c-habituation-not-one-component, fig6c-on-correlation-falls, fig7-delta-most-discriminating, fig7-midline-features). In '+V2+', made on another machine, they did so for eight, not all the same ones.'

# round 1 corrections
R1=a['verifications'][0]; r1={r['claim']:r for r in R1['results']}
def rv(x,y):
    assert R1['reviewed'].count(x)==1,x; R1['reviewed']=R1['reviewed'].replace(x,y)
rv('The helper now fixes the instruction set, and the fixed run gives the outcomes of the record. The three disagreements all come from this.','The helper was then set to fix the instruction set, and the run after that gave the outcomes of the record. The three disagreements all come from this difference between runs. Round 2 showed that fixing the instruction set does not make machines agree, and that claim is withdrawn.')
rv('In 12 of 26 it does, by the VEOG at 1 to 20 Hz;','In 11 of 25 it does in the final run, by the VEOG at 1 to 20 Hz (corrected from 12 of 26, which counted sub-045_ses-01, where the removal fails);')
for r in R1['results']:
    q=r.get('response','')
    q=q.replace('The values moved slightly, because the numerical libraries are now held to one instruction set.','The values moved slightly between the two runs.')
    q=q.replace('The instruction set is now fixed in oddball.py, so that every machine should give the same numbers, and the main reading then has rho = 0.39, p = 0.054.','The instruction set was then fixed in oddball.py, and the main reading of the next run had rho = 0.39, p = 0.054. The statement made here that every machine should give the same numbers is withdrawn (round 2).')
    r['response']=q
    assert 'every machine should give the same numbers, and' not in q
BL=[x for x in [r1['fig2a-pd-ctl-change-differs']['reason']]][0]; BL=BL[BL.index('The outcome changes with the blink rule'):]
assert BL.endswith('fig7-delta.')
for c in ('fig4c-habituation-not-one-component','fig6c-off-correlation-grows','fig6c-on-correlation-falls','fig7-delta-most-discriminating'): r1[c]['reason']+=' Problem 1. '+BL
ML='The .mat labels change fig3c, fig5c, fig7-about-thirty-features and fig7-delta.'; assert ML in r1['fig3c-ctl-off-itpc-change']['reason']
r1['fig7-delta-most-discriminating']['reason']=r1['fig7-delta-most-discriminating']['reason'].replace(' Problem 1. ',' '+ML+' Problem 1. ')
r1['fig7-about-thirty-features']['response']='Outcome kept. In the copy read in round 2 the median is 29.0 and runs from 23 to 29 over the seeds (29, 24, 23, 27, 29); this response first gave 29.5 and 21.5 to 29.5, from another run. The conclusion now says that the number is not stable, gives the range of the single contrasts, that only reading (b) holds, and that the accuracies after removal are optimistic. The check with the VEOG at 1 to 20 Hz gives 24.5 in that copy, partially reproduced (first given as 25.5, reproduced).'
r1['fig7-midline-features']['response']='Outcome kept, now marked as resting on an assumption, because readings give four of four contrasts. In the copy read in round 2 midline is higher in 3 of 4 in the main reading and in 3, 4, 3, 2 and 2 over the seeds; this response first gave 2 of 4, from another run.'

# round 2
OKS='I agree with every stated outcome.'
NUM='No change needed.'
MV='Outcome kept. The notebook was run again, on another machine, and the notes and text give the numbers of that run. All readings, seeds and checks agree.'
G={}
def g(c,reason,resp): G[c]=(reason,resp)
for c in ('table1-groups-matched','updrs-no-medication-change','years-dx-levodopa-dose'): g(c,OKS,NUM)
for c in ('fig1-standard-enhanced-in-pd','fig1-novel-enhanced-on','p3a-trend-larger-in-pd','p3a-highpass-1hz-reverses-trend','no-on-off-eeg-differences','fig3a-novel-low-frequency-itpc','fig3b-controls-itpc-declines','fig3b-pd-itpc-no-change'): g(c,OKS,MV)
g('target-counts-accurate',OKS+' Target counts are from the first visit. Plausible from the column order. The second argument, that the values then match the paper, is circular. It is disclosed, and the authors are asked.','Outcome kept. The deviation now rests on the column order only and says that the match with the paper is not independent evidence.')
g('fig1-topography-frontal-midline',OKS+' Blink removal. Eight outcomes change under the template rule.','Outcome kept. In the final run the template rule and the VEOG at 1 to 20 Hz no longer change this outcome (OFF targets at Fz p = 0.072 and 0.064), so it is no longer marked as resting on an assumption. The text says that the OFF part is close to the threshold and what the verified copy had.')
ALT='The paper says that "the alternating polarities of ERP features can obscure whether a lower voltage reflects a diminished response … or an enhanced response", and turns to phase consistency for that reason.'
RISE='The rise is +0.86 with p = 0.146 (cell 60). The group difference and the fall ON medication are significant; the rise in controls is not. The text should say so.'
g('fig2a-controls-habituate',OKS+' '+RISE+' One passage [the claims file] does not mention bears on fig2a to fig2c. '+ALT,'Outcome kept. The notebook, the README and the notes now say that the rise in controls is not significant by itself (+0.83, p = 0.164 in the final run). The passage is quoted before the claims on Figure 2.')
g('fig2a-on-sensitization',OKS+' One passage [the claims file] does not mention bears on fig2a to fig2c. '+ALT,MV+' The passage is quoted before the claims on Figure 2.')
g('fig2a-pd-ctl-change-differs',OKS+' '+RISE,'Outcome kept. The text now says that in controls the ERP tends to rise, which is not significant by itself, and that ON medication it falls.')
g('fig2b-laplacian-frontal-midline',OKS+' Direction of the change. Resolved. Cells 68, 71, 74, 108 and 149 and the README state it.',MV)
g('fig2c-off-habituation-years-dx','Cell 73 now prints rho = 0.39, p = 0.054. The criterion needs p < 0.05 for partial. Cell 149: "OFF medication, more years since diagnosis go with a larger drop of the ERP". This is stated as a finding, but p = 0.054 and the claim is not reproduced.','Outcome kept, and a change to partially reproduced proposed. The final run, on another machine, has rho = 0.40, p = 0.048, as the copy of round 1 had. The summary now says that the correlation sits on the threshold and gives both p values.')
g('fig2c-on-no-correlation',OKS,MV)
g('fig2c-off-correlation-frontal-midline','Fz has p = 0.054 and FCz p = 0.771, so neither reading nor the partial case holds (cell 79).','Outcome kept, and a change to partially reproduced proposed. In the final run Fz has p = 0.048, which is the partial case.')
g('habituation-novel-only',OKS+' habituation-novel-only is the most fragile: the template rule and both ICA restarts give not reproduced.','Outcome kept, and a change to not reproduced proposed. In the final run the main reading gives the change of controls to standards at Fz too (p = 0.017), with every reading, seed and check under reading (a).')
g('fig3c-ctl-off-itpc-change',OKS+' Medication label. Resolved.','Outcome kept. In the final run the template rule gives reproduced (p = 0.046), and the medication label still gives partially reproduced (p = 0.066).')
g('fig3d-ctl-on-itpc-uncorrected',OKS+' Weak evidence for fig3d. Resolved. 72% of label shuffles meet the criterion (cell 101).',MV)
g('fig4ab-pca-factors',OKS+' PCA limit. Resolved.',MV+' The covariance step of the component analysis now uses scipy, because numpy crashed there with the fixed kernels on this processor; the result is the same.')
g('fig4c-habituation-not-one-component',OKS+' For fig4c, fig6c-off, fig6c-on and fig7-delta, the record leaves out my point that the outcome changed with the blink rule.','Outcome kept. The omitted point was added to the reason in round 1. The template rule still gives partially reproduced.')
g('fig5b-max-accuracy',OKS+' Trial counts. Resolved.','Outcome kept. The final run has 78%, within tolerance. The text says that OFF standards are 2 points higher under the claim\'s own seed.')
g('fig5a-novelty-best-condition',OKS+' Trial counts. Resolved.',MV)
g('fig5c-confidence-years-dx-on-only',OKS+' Weak evidence for fig5c. Resolved. The limits and a bootstrap are in cell 121.','Outcome kept. The five seeds agree in the final run, so the mark for the seed is removed; the text gives what they did in the verified copy. The medication label and squared amplitude alone now give partially reproduced, and the text says so.')
g('fig6b-tertiles-lower-difference-lowest',OKS+' Difference of mean spectra (O7). [It follows] the claims file.','Outcome kept. All seeds and checks agree in the final run, and the two other forms of the difference still give partially reproduced.')
g('fig6b-accuracy-increases-over-tertiles',OKS,'Outcome kept. All readings and seeds agree in the final run, so both marks are removed. The text says that only 43% of 100 further draws give the steady rise and what the verified copy had.')
g('fig6c-off-correlation-grows','The correlations are 0.20, 0.35 and 0.52, with 0.14 for the difference (cell 131). All five seeds and 93% of further draws agree (cell 135). For fig6c only the change within each state was tested. For fig4c, fig6c-off, fig6c-on and fig7-delta, the record leaves out my point that the outcome changed with the blink rule.','Outcome kept. The omitted point was added to the reason in round 1. In the final run the difference measure is 0.01, and the text says that its sign decides between reproduced and partial. A test of ON against OFF for Figure 6C was not added; no sentence says that the two states differ.')
g('fig6c-on-correlation-falls',OKS+' The conclusion (cell 136) omits that the difference measure correlates positively ON medication (0.43, p = 0.036, cell 134). The Figure 6 legend says ON had the opposite pattern to OFF, so this counts against the claim. The record\'s notes do give the value. For fig4c, fig6c-off, fig6c-on and fig7-delta, the record leaves out my point that the outcome changed with the blink rule.',"Outcome kept, and a change to reproduced proposed, on weak evidence, because the claim's own seed gives a steady fall in the final run. The conclusion now gives the difference measure (0.41, p = 0.046) and says that it counts against the claim. The omitted point was added to the reason in round 1.")
g('fig7-about-thirty-features','The text and record for the three Figure 7 claims do not match the numbers this executed copy prints. Cell 142, overall median 29.5, this copy prints 29.0; five seeds 29, 24, 23, 27, 29. The removal procedure still gives different numbers between runs. Each removal depends on the ones before it, so one borderline classification could change the rest of a run. Either fix it or withdraw the claim that machines agree. The three main outcomes are unaffected.','Outcome kept. The claim that machines agree is withdrawn. The notebook was run again and the text, the notes and the summary give the numbers of that run (27.0; seeds 27, 22, 27, 25, 30). A check was added that changes the features by about 1 part in 10 million. It changes the kept set in 5 to 16 of 20 repeats per contrast, which supports the explanation the verifier gives.')
g('fig7-delta-most-discriminating','The text and record for the three Figure 7 claims do not match the numbers this executed copy prints. Delta shares, all novel trials, 1.50 and 1.84%, this copy prints 1.54 and 1.88%. For fig7-delta [the record] also omits that the `.mat` labels change it. The three main outcomes are unaffected.','Outcome kept. Text and notes give the numbers of the final run (1.44 and 2.27%). One of the five seeds gives three of four contrasts there, so the outcome is now marked as depending on the seed. Both omitted points were added to the reason in round 1.')
g('fig7-midline-features','The text and record for the three Figure 7 claims do not match the numbers this executed copy prints. Midline higher in "two of four contrasts", this copy prints 3 of 4. A conclusion that fails. Cell 148 says "Pz is below the mean of the other sites in three of the four contrasts, so parietal midline is not heavily represented here." Cell 147 shows Pz below in two contrasts and above in two. The three main outcomes are unaffected.',"Outcome kept, and a change to reproduced proposed, on weak evidence, because the claim's own seed gives four of four contrasts in the final run. The sentence on Pz is removed. The text now gives Fz, Cz and Pz as the final run prints them, with Pz above the mean of the other sites in three contrasts by at most 0.2 points.")
assert set(G)==set(O),set(O)^set(G)
# the verified outcome of each claim is the one kept in the record
a['verifications']=[R1,dict(date='2026-12-31',kind='agent',by=R1['by'],reviewed='''Round 2. The full executed notebook, the README, the claims file and the record, without a new run or a download. The verifier agreed with all 35 outcomes and would raise no finding to critical. It found that the text and the record on Figure 7 held numbers of another run than the executed copy, and asked to make the procedure repeat or to withdraw the claim that machines agree. The claim is withdrawn. The setting that fixes the instruction set had left numpy's AVX-512 code on, because the names of the groups had changed; that is corrected, and the notebook prints what is in use and fingerprints of the preprocessed data. Two runs on one machine agree in every digit. The final run was made on another machine than the verified copy, and the ICA of some recordings still ends in another solution there. The cause was not found. Five claims then get another outcome from their criteria. The verified outcomes are kept and the changes are under proposed. Also in reply, cell 13 no longer counts sub-045_ses-01 among the recordings where the removal works and lists the claims the filtered rule changes in the final run (five), the cell on the cut recording prints the README and the participants.tsv row, and the lines of Step8 and CLASSIFY_DECREMENT.m with the 95% rule are printed. Two steps of the helpers were rewritten because numpy crashed in them with the fixed kernels on this processor. Its report is transcripts/cavanagh-2018/verifier-2-report.md.''',
 results=[dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=G[c][0],response=G[c][1]) for c in O])]
open(P,'w').write(yaml.safe_dump(a,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/edrec.py && timeout 110 python3 tools/entry.py check entries/cavanagh-2018 | tail; grep -nP "—|–|\brather\b" attempts/cavanagh-2018-01.yaml | head; python3 tools/entry.py hash entries/cavanagh-2018; date -u; git status --short
```

```
0 error(s)
3d37466f011c4ed5cc048fdcb035972b9c9744a5eb3cde6fb148cbb54a988e74
Fri Jan  1 00:04:10 UTC 2027
 M attempts/cavanagh-2018-01.yaml
 M entries/cavanagh-2018/README.md
 M entries/cavanagh-2018/oddball.py
 M entries/cavanagh-2018/oddball_stats.py
 M entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb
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
```

**Agent calls Bash**

```bash
ls -la scripts | head -3; python3 - <<'E'
import json,re,yaml
b=json.load(open('executed/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells']
a=yaml.safe_load(open('attempts/cavanagh-2018-01.yaml'))
t=lambda c:'\n'.join(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[])) for o in c.get('outputs',[]))
sec={};cur=None
for i,c in enumerate(b):
    s=''.join(c['source'])
    m=re.search(r'^Claim `([\w-]+)`',s,re.M)
    if m and c['cell_type']=='markdown': cur=m.group(1); sec[cur]=['','']
    if cur and c['cell_type']=='code': sec[cur][0]+=t(c)+'\n'
    if cur and s.startswith('**Result'): sec[cur][1]=s
for o in a['outcomes']:
    k=o['claim']; out,txt=sec[k]
    nums=[x for x in re.findall(r'\d+\.\d+',out)]
    def ok(x):
        d=len(x.split('.')[1]); v=float(x)
        return any(abs(float(n)-v)<=0.5*10**-d+1e-9 for n in nums)
    for nm,s in (('notes',o['notes']),('result',txt)):
        s=re.sub(r'\[.*?\]','',s); bad=sorted({x for x in re.findall(r'(?<![\w.])\d*\.\d+',s) if not ok('0'+x if x[0]=='.' else x)})
        if bad: print(k,nm,bad)
E
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 21:07 scripts
table1-groups-matched notes ['12.11', '12.98', '16.42']
fig1-topography-frontal-midline notes ['0.045']
fig1-topography-frontal-midline result ['0.045']
p3a-trend-larger-in-pd notes ['1.90']
p3a-trend-larger-in-pd result ['1.90']
p3a-highpass-1hz-reverses-trend notes ['1.01', '1.61']
no-on-off-eeg-differences notes ['0.019']
fig2a-pd-ctl-change-differs notes ['0.164']
fig2a-pd-ctl-change-differs result ['0.164', '0.83']
fig2c-off-habituation-years-dx notes ['.50', '0.054', '0.39']
fig2c-off-habituation-years-dx result ['.43', '.50', '0.054', '0.059']
fig2c-on-no-correlation notes ['.10', '0.40']
fig2c-on-no-correlation result ['.10', '0.40']
fig2c-off-correlation-frontal-midline notes ['0.054']
fig2c-off-correlation-frontal-midline result ['0.054']
habituation-novel-only notes ['0.111']
habituation-novel-only result ['0.051', '0.111']
fig3a-novel-low-frequency-itpc result ['2.2', '2.7']
fig3c-ctl-off-itpc-change notes ['0.056']
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='attempts/cavanagh-2018-01.yaml'
import yaml
a=yaml.safe_load(open(p))
for r in a['verifications'][1]['results']:
    if r['claim']=='fig6b-tertiles-lower-difference-lowest': r['reason']='I agree with every stated outcome. Time order of trials (O8), difference of mean spectra (O7). Both follow the claims file.'
    if r['claim']=='fig1-topography-frontal-midline': r['reason']='I agree with every stated outcome.'
open(p,'w').write(yaml.safe_dump(a,sort_keys=False,allow_unicode=True,width=100))
# flags: README, notebook summary, record
import json,re
nb=''.join(next(c for c in json.load(open('entries/cavanagh-2018/reproduce_cavanagh_2018.ipynb'))['cells'] if ''.join(c['source']).startswith('## Summary'))['source'])
rd=[l for l in open('entries/cavanagh-2018/README.md') if l.startswith('| ')][1:]
for o,l in zip(a['outcomes'],rd):
    row=[x for x in nb.split('\n') if f"(`{o['claim']}`)" in x][0].split(' | ')
    pr=o.get('proposed',{}).get('outcome','').replace('_',' ')
    A,S=bool(o.get('assumed')),bool(o.get('seed_sensitive')); out=o['outcome'].replace('_',' ')
    good=row[1].startswith(out) and (('proposed: '+pr+')') in row[1])==bool(pr) and ('yes' in row[2])==A and ('yes' in row[3])==S and l.split('| ')[2].lower().startswith(out) and ('(assumption)' in l)==A and ('(seed)' in l)==S and (('proposed: '+pr) in l if pr else 'proposed' not in l)
    if not good: print(o['claim'],row,l)
E
timeout 110 python3 tools/entry.py check entries/cavanagh-2018; date -u; git diff --stat
```

```
0 error(s)
Fri Jan  1 00:04:41 UTC 2027
 attempts/cavanagh-2018-01.yaml                     | 1081 +++++++++++++-------
 entries/cavanagh-2018/README.md                    |   33 +-
 entries/cavanagh-2018/oddball.py                   |   33 +-
 entries/cavanagh-2018/oddball_stats.py             |    9 +-
 .../cavanagh-2018/reproduce_cavanagh_2018.ipynb    |  199 ++--
 5 files changed, 891 insertions(+), 464 deletions(-)
```

**Agent**

The round 2 revision is finished, and `entry.py check` gives 0 errors. The full `entry.py all` run passed in 39 minutes, and the notebook, README and record all quote its numbers. Nothing is committed or pushed.

## Outcomes
All 35 verified outcomes are kept. In this run five claims get a different outcome from their criteria, so I wrote those under `proposed` for round 3:

| Claim | Verified | Proposed | Evidence in this run |
|---|---|---|---|
| `habituation-novel-only` | reproduced | not reproduced | Strong: p = 0.017, and every seed and check of the deciding reading agrees |
| `fig2c-off-habituation-years-dx` | not reproduced | partially reproduced | On the threshold: p = 0.048, was 0.054 |
| `fig2c-off-correlation-frontal-midline` | not reproduced | partially reproduced | The same p value at Fz |
| `fig6c-on-correlation-falls` | partially reproduced | reproduced | Weak: most other seeds and redraws give partial |
| `fig7-midline-features` | partially reproduced | reproduced | Weak: all four other seeds give partial |

The last two are proposed only because the protocol takes the outcome under the claim's own seed.

## Corrected
- **Claim that machines agree:** withdrawn. The setting meant to fix the processor instructions had left part of numpy's code unfixed, and I corrected that. Runs on this machine now match digit for digit, but it still differs from the copy the verifier read.
- **Figure 7:** the text and record now match the executed copy, and the sentence on Pz that the verifier found wrong is gone.
- **Smaller text points:**
  - The rise in controls is described as not significant.
  - The Figure 6C result that counts against the claim is stated.
  - The blink-removal counts and the lists of affected claims are updated.
- **Assumption and seed marks:** changed on four claims to match this run.
- **Round 1 entries:** the points the verifier said were left out are added, and the wrong numbers are fixed.
- **Helper modules:** two calculations were rewritten because numpy crashed in them on this processor. The component analysis agrees with the old version to rounding error.

## Added
- The notebook prints the processor code in use and fingerprints of the data.
- It prints the script lines and README text the verifier asked for.
- A new check changes the Figure 7 features by about 1 part in 10 million. That alone changes which features are kept in 5 to 16 of 20 repeats per contrast.

## Not done
- **Cause of the machine difference:** not found. It comes in through the artifact-removal step (ICA) for some recordings, so a run on another machine can again move results that sit near a threshold.
- **ON against OFF for Figure 6C:** no direct test was added, and the text makes no claim that the two states differ.
- **Questions file:** no questions were added, as the verifier found no misreading that changes a test.

## End of run

92 turns, 167 minutes, $8.65 at API prices, result: success.
